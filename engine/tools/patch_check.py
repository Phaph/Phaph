"""Patch-notes practice: grade a changes file against PoB's real update.

  PATCH_FILE=data/patches/0_5_1.json POB_VENDOR=<old PoB> python tools/patch_check.py dump --file data/patches/0_5_1.json --out a.json
  POB_VENDOR=<new PoB> python tools/patch_check.py dump --file data/patches/0_5_1.json --out b.json
  python tools/patch_check.py compare a.json b.json
Each gem in the file: its supported skill types, constant stats, crit / cooldown / damage multiplier at levels 1 and
20, in the patched old game (a) and the real new one (b). Same = we read that note line the way PoB did.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE))


def dump(file: str, out: str) -> None:
    from pob import PoB
    keys = [c.get("id") or c.get("gem") for c in json.loads(Path(file).read_text(encoding="utf-8"))["changes"]
            if c.get("id") or c.get("gem")]
    with PoB() as p:
        d = p.send("gem_dump", keys=keys)["gems"]
        Path(out).write_text(json.dumps({"version": p.version, "patched": p.patched, "gems": d}, indent=1), encoding="utf-8")


TOL = 0.01   # numbers within 1%: notes round, and rescale fills the levels between the two the notes give


def close(x, y) -> bool:
    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
        return x == y or abs(x - y) <= TOL * max(abs(x), abs(y))
    if isinstance(x, (list, dict)) and isinstance(y, type(x)) and len(x) == len(y):
        if isinstance(x, dict):
            return x.keys() == y.keys() and all(close(x[k], y[k]) for k in x)
        return all(close(p, q) for p, q in zip(x, y))
    return x == y


def const_diffs(ca, cb) -> list[str]:
    """Constant stats per stat set, only the stats that differ (one side only: None)."""
    ca = list(ca.values()) if isinstance(ca, dict) else list(ca or [])
    cb = list(cb.values()) if isinstance(cb, dict) else list(cb or [])
    out = []
    for i in range(max(len(ca), len(cb))):
        a = (ca[i] if i < len(ca) else None) or {}
        b = (cb[i] if i < len(cb) else None) or {}
        for name in sorted(set(a) | set(b)):
            if a.get(name) != b.get(name):
                out.append(f"set {i + 1} {name}: ours {a.get(name)} vs PoB {b.get(name)}")
    return out


def set_diffs(sa, sb) -> list[str]:
    """Per stat set (matched by label): damage multiplier and per-level stats at levels 1 and 20, within TOL. Stats
    only one side has are listed (PoB renamed or reworked them)."""
    if not sa or not sb:
        return []
    sa = sa.values() if isinstance(sa, dict) else sa
    sb = {s.get("label"): s for s in (sb.values() if isinstance(sb, dict) else sb)}
    out = []
    for s in sa:
        t = sb.get(s.get("label"))
        if t is None:
            out.append(f"set {s.get('label')}: not in the new PoB")
            continue
        for lvl in ("1", "20"):
            a, b = s["levels"].get(lvl) or {}, t["levels"].get(lvl) or {}   # an empty Lua table comes as []
            for name in sorted(set(a) | set(b)):
                if not close(a.get(name), b.get(name)):
                    out.append(f"{s.get('label')} L{lvl} {name}: ours {a.get(name)} vs PoB {b.get(name)}")
    return out


def compare(a: str, b: str) -> str:
    A, B = json.loads(Path(a).read_text()), json.loads(Path(b).read_text())
    lines = [f"Patched PoB {A['version']} ({len(A['patched'])} changes applied) vs real PoB {B['version']}:"]
    same = 0
    for k in A["gems"]:
        ga, gb = A["gems"][k], B["gems"].get(k)
        if not gb:
            lines.append(f"  {k}: not in the new PoB")
            continue
        diffs = [f for f in ("require",) if ga.get(f) != gb.get(f)]
        diffs += [f for f in ("crit", "cooldown", "base_multiplier", "attack_speed") if not close(ga.get(f), gb.get(f))]
        sd = const_diffs(ga.get("constant"), gb.get("constant")) + set_diffs(ga.get("sets"), gb.get("sets"))
        if diffs or sd:
            lines.append(f"  DIFF {k}: " + "; ".join([f"{f}: ours {ga.get(f)} vs PoB {gb.get(f)}" for f in diffs] + sd))
        else:
            same += 1
            lines.append(f"  same {k}")
    lines.insert(1, f"  {same} of {len(A['gems'])} gems match (numbers within 1%)")
    return "\n".join(lines)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "dump":
        dump(a[a.index("--file") + 1], a[a.index("--out") + 1])
    elif a and a[0] == "compare":
        print(compare(a[1], a[2]))
    else:
        print(__doc__)
