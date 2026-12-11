"""PC job 9d: rebuild PoB's Export/spec.lua for a new game version from the community dat-schema.

PoB's exporter reads .datc64 tables with its own column layout (src/Export/spec.lua) and its own column names.
When the game changes a table, that layout no longer fits. The community schema
(poe-tool-dev/dat-schema) is updated faster but names columns differently, so it can't be dropped in.
This script keeps PoB's names: for every table whose row size changed, it lines up PoB's old columns (read from the old
game's file) with the community's new columns (read from the new file) by type, name and data, and writes PoB's names
onto the new layout. New columns keep the community name (or none).

  python respec.py <pob spec dump: table|idx|name|type|list|refTo|width> <community schema.min.json>
                   <old balance dir> <new balance dir> <out spec.lua> <report.txt>
The spec dump comes from parse_spec.lua (run with LuaJIT on PoB's spec.lua). PROVISIONAL: a guessed alignment.
"""
import json, struct, sys, collections

SIZES = {"Bool": 1, "Int": 4, "UInt": 4, "Float": 4, "Enum": 4, "UInt16": 2, "String": 8, "ShortKey": 8, "Key": 16,
         "Interval": 8}
COM2POB = {"bool": "Bool", "i32": "Int", "u32": "UInt", "f32": "Float", "enumrow": "Enum", "u16": "UInt16",
           "i16": "UInt16", "string": "String", "row": "ShortKey", "foreignrow": "Key"}
SAMPLE = 1000


def load_dat(path):
    try:
        b = open(path, "rb").read()
    except OSError:
        return None
    n = struct.unpack_from("<I", b, 0)[0]
    m = b.find(b"\xbb" * 8)
    if m < 0 or n == 0:
        return {"n": n, "rowsize": 0, "b": b, "var": m}
    return {"n": n, "rowsize": (m - 4) // n, "b": b, "var": m}


def col_size(typ, lst):
    return 16 if lst else SIZES[typ]


def read_vals(dat, off, typ, lst):
    b, n, rs, var = dat["b"], dat["n"], dat["rowsize"], dat["var"]
    out = []
    for r in range(min(n, SAMPLE)):
        o = 4 + r * rs + off
        if lst:
            cnt, lo = struct.unpack_from("<QQ", b, o)
            v = ("L", cnt)
            if 0 < cnt < 64 and typ in ("Int", "UInt", "Key", "ShortKey", "Enum") and var + lo + cnt * 4 <= len(b):
                step = col_size(typ, False)
                try:
                    v = ("L", cnt) + tuple(struct.unpack_from("<I", b, var + lo + i * step)[0] for i in range(cnt))
                except struct.error:
                    pass
            out.append(v)
        elif typ == "String":
            so = struct.unpack_from("<Q", b, o)[0]
            s = var + so
            if s >= len(b):
                out.append(None)
                continue
            e = s
            while e + 1 < len(b) and b[e:e + 2] != b"\0\0":
                e += 2
            out.append(b[s:e][:200])
        elif typ in ("Key", "ShortKey"):
            out.append(struct.unpack_from("<Q", b, o)[0])
        elif typ == "Bool":
            out.append(b[o])
        elif typ == "UInt16":
            out.append(struct.unpack_from("<H", b, o)[0])
        elif typ == "Interval":
            out.append(struct.unpack_from("<ii", b, o))
        elif typ == "Float":
            out.append(round(struct.unpack_from("<f", b, o)[0], 3))
        else:
            out.append(struct.unpack_from("<I", b, o)[0])
    return out


def sim(a, b):
    if not a or not b:
        return 0.0
    sa, sb = set(a), set(b)
    j = len(sa & sb) / max(1, len(sa | sb))
    if isinstance(a[0], tuple) and a[0] and a[0][0] == "L":
        la, lb = collections.Counter(v[1] for v in a), collections.Counter(v[1] for v in b)
        # list lengths: compare the share of rows with each length (row indices inside may have moved)
        ta, tb = sum(la.values()), sum(lb.values())
        jl = sum(min(la[k] / ta, lb[k] / tb) for k in la)
        j = max(j, 0.8 * jl if len(la) > 1 or len(lb) > 1 else 0.2 * jl)
    if len(sa) == 1 and len(sb) == 1:
        j *= 0.3  # constant columns say little
    return j


def compat(p, c):
    if p["list"] != c["list"]:
        return False
    if p["type"] == c["type"]:
        return True
    return {p["type"], c["type"]} <= {"Int", "UInt", "Enum"}


def align(pcols, ccols):
    P, C = len(pcols), len(ccols)
    S = [[0.0] * (C + 1) for _ in range(P + 1)]
    back = [[None] * (C + 1) for _ in range(P + 1)]
    for i in range(P + 1):
        for j in range(C + 1):
            best, bk = -1.0, None
            if i and S[i - 1][j] > best:
                best, bk = S[i - 1][j], "p"
            if j and S[i][j - 1] > best:
                best, bk = S[i][j - 1], "c"
            if i and j and compat(pcols[i - 1], ccols[j - 1]):
                p, c = pcols[i - 1], ccols[j - 1]
                sc = 0.1 + 2 * sim(p["vals"], c["vals"]) + (0.3 if p["name"] and p["name"] == c["cname"] else 0)
                if S[i - 1][j - 1] + sc > best:
                    best, bk = S[i - 1][j - 1] + sc, "m"
            if i or j:
                S[i][j], back[i][j] = best, bk
    pairs, i, j = {}, P, C
    while i or j:
        k = back[i][j]
        if k == "m":
            pairs[j - 1] = i - 1
            i, j = i - 1, j - 1
        elif k == "p":
            i -= 1
        else:
            j -= 1
    return pairs


def byte_align(pcols, old, new):
    """No usable community layout: place PoB's old columns into the new row by data, leaving unknown bytes as
    1-byte filler columns. Columns may move right (inserted bytes) or vanish."""
    R, d = new["rowsize"], new["rowsize"] - old["rowsize"]
    win = max(24, abs(d) + 16)
    off, sims = 0, []
    for c in pcols:
        size = col_size(c["type"], c["list"])
        s = {}
        for pos in range(max(0, off - win), min(R - size, off + win) + 1):
            s[pos] = sim(c["vals"], read_vals(new, pos, c["type"], c["list"]))
        sims.append((size, s))
        off += size
    P = len(pcols)
    NEG = float("-inf")
    best = [[NEG] * (R + 1) for _ in range(P + 1)]
    back = [[None] * (R + 1) for _ in range(P + 1)]
    best[0][0] = 0.0
    for i in range(P + 1):
        for pos in range(R + 1):
            v = best[i][pos]
            if v == NEG:
                continue
            if pos < R and v > best[i][pos + 1]:  # filler byte
                best[i][pos + 1], back[i][pos + 1] = v, ("g", i, pos)
            if i < P:
                if v - 0.5 > best[i + 1][pos]:  # column dropped
                    best[i + 1][pos], back[i + 1][pos] = v - 0.5, ("d", i, pos)
                size, s = sims[i]
                if pos in s and pos + size <= R and v + 0.2 + s[pos] > best[i + 1][pos + size]:
                    best[i + 1][pos + size], back[i + 1][pos + size] = v + 0.2 + s[pos], ("m", i, pos)
    if best[P][R] == NEG:
        return None, None
    steps, i, pos = [], P, R
    while (i, pos) != (0, 0):
        k, pi, ppos = back[i][pos]
        steps.append((k, pi, ppos))
        i, pos = pi, ppos
    steps.reverse()
    cols, lost, gap = [], [], 0
    for k, i, pos in steps:
        if k == "g":
            cols.append({"name": "", "type": "Bool", "list": False, "refTo": "", "width": 30})
            gap += 1
        elif k == "d":
            lost.append(pcols[i]["name"] or f"#{i + 1}")
        else:
            p = pcols[i]
            cols.append({k2: p[k2] for k2 in ("name", "type", "list", "refTo", "width")})
            cols[-1]["sim"] = round(sims[i][1][pos], 2)
    return cols, (lost, gap)


def lua_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main(dump, schema_p, old_dir, new_dir, out_p, rep_p):
    pob = collections.OrderedDict()
    for line in open(dump, encoding="utf-8"):
        t, i, n, ty, li, ref, w = line.rstrip("\n").split("|")
        pob.setdefault(t, []).append({"i": int(i), "name": n, "type": ty, "list": li == "true", "refTo": ref,
                                      "width": int(float(w)) if w not in ("", "nil") else 100})
    for t in pob:
        pob[t].sort(key=lambda c: c["i"])
    schema = json.load(open(schema_p, encoding="utf-8"))
    com = {}
    for t in schema["tables"]:
        if t["validFor"] & 2 or t["name"].lower() not in com:
            com[t["name"].lower()] = t
    rep, new_spec, stats = [], {}, collections.Counter()
    for t, pcols in pob.items():
        new = load_dat(f"{new_dir}/{t}.datc64")
        if new is None:
            stats["no new file"] += 1
            continue
        prow = sum(col_size(c["type"], c["list"]) for c in pcols)
        if new["n"] == 0 or prow == new["rowsize"]:
            stats["unchanged size"] += 1
            continue
        ct = com.get(t)
        if not ct:
            rep.append(f"{t}: row size {prow} -> {new['rowsize']}, no community schema: left as is (BROKEN)")
            stats["broken"] += 1
            continue
        ccols, off = [], 0
        for c in ct["columns"]:
            ty = "Interval" if c["interval"] else COM2POB.get(c["type"])
            if ty is None:
                ccols = None
                break
            ref = (c["references"] or {}).get("table", "") if c["type"] in ("foreignrow", "enumrow") else ""
            if c["type"] == "row":
                ref = ct["name"]
            ccols.append({"cname": c["name"] or "", "type": ty, "list": c["array"], "refTo": ref, "off": off})
            off += col_size(ty, c["array"])
        old = load_dat(f"{old_dir}/{t}.datc64")
        poff = 0
        for c in pcols:
            c["vals"] = read_vals(old, poff, c["type"], c["list"]) if old and old["rowsize"] == prow else []
            poff += col_size(c["type"], c["list"])
        if ccols is None or off != new["rowsize"]:
            why = f"community schema gives {off if ccols else 'unknown type'}"
            if not (old and old["rowsize"] == prow and old["n"]):
                rep.append(f"{t}: row size {prow} -> {new['rowsize']}, {why}, no old file: left as is (BROKEN)")
                stats["broken"] += 1
                continue
            cols, info = byte_align(pcols, old, new)
            if cols is None:
                rep.append(f"{t}: row size {prow} -> {new['rowsize']}, {why}, byte alignment failed (BROKEN)")
                stats["broken"] += 1
                continue
            new_spec[t] = cols
            stats["byte-aligned"] += 1
            weak = [f"{c['name']}={c['sim']}" for c in cols if c.get("sim", 1) < 0.5 and c["name"]]
            rep.append(f"{t}: row size {prow} -> {new['rowsize']}, {why}; BYTE-ALIGNED: PoB columns dropped "
                       f"{info[0] or 'none'}, {info[1]} unknown new bytes; weak matches {weak or 'none'}")
            continue
        for c in ccols:
            c["vals"] = read_vals(new, c["off"], c["type"], c["list"])
        pairs = align(pcols, ccols)
        cols, lost = [], []
        matched = set(pairs.values())
        for j, c in enumerate(ccols):
            if j in pairs:
                p = pcols[pairs[j]]
                cols.append({"name": p["name"] or c["cname"], "type": c["type"], "list": c["list"],
                             "refTo": p["refTo"] if p["refTo"] else c["refTo"], "width": p["width"]})
            else:
                cols.append({"name": c["cname"], "type": c["type"], "list": c["list"], "refTo": c["refTo"],
                             "width": 100})
        for i, p in enumerate(pcols):
            if i not in matched and p["name"]:
                lost.append(p["name"])
        names = [c["name"] for c in cols if c["name"]]
        dup = sorted({n for n in names if names.count(n) > 1})
        new_spec[t] = cols
        stats["respecced"] += 1
        rep.append(f"{t}: row size {prow} -> {new['rowsize']}, {len(pcols)} -> {len(cols)} columns; "
                   f"PoB names not placed: {lost or 'none'}" + (f"; DUPLICATE names {dup}" if dup else ""))
    # write spec.lua: PoB's old entries, with changed tables replaced
    with open(out_p, "w", encoding="utf-8", newline="\n") as f:
        f.write("-- This file is automatically generated, do not edit!\n-- Rebuilt for a new game version by "
                "engine/tools/preload/respec.py (PROVISIONAL)\nreturn {\n")
        for t, pcols in pob.items():
            cols = new_spec.get(t, pcols)
            f.write(f"\t{t}={{\n")
            for k, c in enumerate(cols, 1):
                f.write(f"\t\t[{k}]={{\n\t\t\tlist={'true' if c['list'] else 'false'},\n\t\t\tname={lua_str(c['name'])},"
                        f"\n\t\t\trefTo={lua_str(c['refTo'])},\n\t\t\ttype={lua_str(c['type'])},\n\t\t\twidth={c['width']}\n\t\t}},\n")
            f.write("\t},\n")
        f.write("}\n")
    with open(rep_p, "w", encoding="utf-8") as f:
        f.write(f"{dict(stats)}\n" + "\n".join(sorted(rep)) + "\n")
    print(dict(stats))


if __name__ == "__main__":
    main(*sys.argv[1:7])
