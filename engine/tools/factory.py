"""1.0 build factory (task 81, Kyle 2026-12-11): the strongest build of every ascendancy, fully built, ready to hand to
Whetstone as a guide page (tools/handoff.py).

Per ascendancy: one search with no class-weapon rule (Lodestone: any weapon, Kyle 2026-11-22), the top `top` skills
(one row per skill; a row whose damage is mostly another picked skill is skipped, as in weapon_finalists), each built
as a full Uber Endgame stage in `orders` gear-slot orders (best kept, task 42). Every built row keeps its whole stage +
spec, so it can become a Whetstone page exactly as built. Resumable: re-run the same command after a stop.

Split the ascendancies over several processes / machines with --only (comma list) and one --out each.

  python tools/factory.py run [--only Assassin,Infiltrator] [--top 2] [--orders 1] [--builds 2] [--workers 3]
                              [--deep] [--out data/breaker/factory_1_0.json] [--redo "Skill A,Skill B"]
                              [--weapons Crossbow]   (search only these weapon types)
                              [--damage lightning]   (only skills of these damage types, comma list: a theme search)
                              [--rank boss]          (pick skills by boss DPS, not the clear-weighted score)
      --redo: (part of a skill name, any case: --redo Bloodmoon) after an engine fix to those skills, a resume rebuilds their rows (old result kept as "before_redo")
              and also builds the next reserve skill of that ascendancy (the search ranked them on the old numbers).
              Done once per ascendancy and skill (rec["redone"]).
      --exclude: (parts of skill names, comma list) leave those skills out of the search picks, for a second
              round that finds the next-best skills (12-12: round 1 was nearly all Bloodmoon / Plasma Blast / Bonestorm)
      --rank boss: pick the skills by the search's boss DPS, not its clear-weighted score (12-18, task 75: the score put
              Rain of Arrows Bow #2 on every ascendancy, ~2.2x its dps from clear, but all 6 of its full builds were
              boss 250-415k vs Bonestorm 0.87-3.4M; Kyle ranks builds by Uber boss DPS). Default: score (unchanged).
  python tools/factory.py report FILE [FILE...]       every built row, strongest boss DPS first
"""
from __future__ import annotations

import json
import sys
import threading
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
OUT = ENGINE / "data" / "breaker" / "factory_1_0.json"
RESERVE = 2


def by_rank(ranked: list[dict], rank: str = "score") -> list[dict]:
    """The search rows in pick order: as ranked (score), or by boss DPS (dps when a row has no boss number). Stable."""
    if rank != "boss":
        return list(ranked)
    return sorted(ranked, key=lambda r: -(r.get("boss") or r.get("dps") or 0))


def pick(ranked: list[dict], top: int) -> list[dict]:
    rows, seen = [], set()
    for r in ranked:
        if r.get("own_share") is not None and r["own_share"] < 0.5 and r.get("top_source") in seen:
            continue
        if r["skill"] not in seen:
            seen.add(r["skill"])
            rows.append(r)
        if len(rows) >= top:
            break
    return rows


def run(only: set[str] | None, top: int, orders: int, builds: int, workers: int, deep: bool, out: Path,
        redo: set[str] | None = None, exclude: set[str] | None = None,
        weapons: list[str] | None = None, damage: list[str] | None = None, rank: str = "score") -> None:
    from generate import generate, plan_build
    from path_luck import best_of
    from pob import PoB
    from weapon_finalists import duplicate_of, without_above

    with PoB() as p:
        classes = p.list_classes()
        version = getattr(p, "version", None)
    done = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {"ascendancies": {}}
    done.update({"pob_version": version, "top": top, "orders": orders, "deep": deep})
    lock = threading.Lock()

    def save():
        done["updated"] = time.strftime("%Y-%m-%d %H:%M:%S")
        out.write_text(json.dumps(done, indent=1, ensure_ascii=False), encoding="utf-8")

    def build(asc, rec, key, spec):
        t0 = time.time()
        try:
            res = best_of(spec, orders)
        except Exception as e:  # noqa: BLE001
            res = {"error": f"{type(e).__name__}: {e}", "spec": spec}
        res["built_seconds"] = round(time.time() - t0)
        nxt = None
        with lock:
            rec["finalists"][key] = res
            dup = duplicate_of(key, res, {f["skill"] for f in rec["search"] + rec.get("from_reserve", [])}) \
                if not res.get("error") else None
            if dup:
                rec.setdefault("duplicates", {})[key] = dup
                if rec.get("reserve"):
                    nxt = rec["reserve"].pop(0)
                    rec.setdefault("from_reserve", []).append(nxt)
            save()
        print(f"  {asc}: {key}: boss {res.get('boss_dps') or res.get('error')}, clear {res.get('clear')} "
              f"({res['built_seconds']}s){f'  = the {dup} build' if dup else ''}", flush=True)
        if nxt:
            build(asc, rec, f"{nxt['skill']} | {nxt['weapon_type']}", nxt["spec"])

    pool = ThreadPoolExecutor(max_workers=builds)
    pairs = [(c["name"], a) for c in classes for a in c["ascendancies"] if not only or a in only]
    print(f"{len(pairs)} ascendancies; top {top}, {orders} order(s), {builds} builds at once, deep={deep}", flush=True)
    for cls, asc in pairs:
        with lock:
            rec = done["ascendancies"].setdefault(asc, {"class": cls, "finalists": {}})
        fresh = "search" not in rec   # a search made by this run already ranks on the fixed numbers: no redo
        if fresh:
            t0 = time.time()
            found: dict = {}
            try:
                req = {"class": cls, "ascendancy": asc, "_class_unlocked": True, **({"deep": True} if deep else {}),
                       **({"weapons": weapons} if weapons else {}), **({"damage": damage} if damage else {})}
                res = generate(req, workers=workers, log=lambda *a: None)
                rows = pick([r for r in by_rank(res["ranked"], rank) if r.get("ascendancy") == asc
                             and not any(x.lower() in r["skill"].lower() for x in exclude or ())], top + RESERVE)
                found["search"] = [{"skill": r["skill"], "weapon_type": r.get("weapon_type"), "score": round(r["score"]),
                                    "spec": plan_build(without_above(res, rows, i), ascendancy=asc, skill=r["skill"])["spec"]}
                                   for i, r in enumerate(rows)]
                found["search"], found["reserve"] = found["search"][:top], found["search"][top:]
                found["ranked"] = [{k: r.get(k) for k in ("skill", "weapon_type", "score", "dps", "boss", "clear")}
                                   for r in res["ranked"][:15]]
            except Exception as e:  # noqa: BLE001
                found["search"] = []
                found["error"] = f"{type(e).__name__}: {e}"
                found["trace"] = traceback.format_exc()[-1500:]
            found["search_seconds"] = round(time.time() - t0)
            with lock:
                rec.update(found)
                save()
            print(f"{asc}: search {rec['search_seconds']}s -> {[(r['skill'], r['weapon_type']) for r in rec['search']]}"
                  f"{' ' + rec['error'] if rec.get('error') else ''}", flush=True)
        with lock:
            for f in list(rec.get("search") or []):
                if redo and not fresh and any(x.lower() in f["skill"].lower() for x in redo) and f["skill"] not in rec.setdefault("redone", []):
                    key = f"{f['skill']} | {f['weapon_type']}"
                    old = rec["finalists"].pop(key, None)
                    if old:
                        rec.setdefault("before_redo", {})[key] = {k: old.get(k) for k in ("boss_dps", "dps", "clear", "code")}
                    rec["redone"].append(f["skill"])
                    if rec.get("reserve"):
                        nxt = rec["reserve"].pop(0)
                        rec.setdefault("from_reserve", []).append(nxt)
                        rec["search"].append(nxt)
                    save()
        for f in rec["search"]:
            key = f"{f['skill']} | {f['weapon_type']}"
            if key not in rec["finalists"] or rec["finalists"][key].get("error"):   # a resume retries failed builds
                pool.submit(build, asc, rec, key, f["spec"])
    pool.shutdown(wait=True)
    print(report([done]), flush=True)


def report(files: list[dict]) -> str:
    rows = []
    for d in files:
        for asc, rec in (d.get("ascendancies") or {}).items():
            for key, r in (rec.get("finalists") or {}).items():
                if r.get("boss_dps"):
                    rows.append((r["boss_dps"], r.get("clear") or 0, rec.get("class"), asc, key,
                                 "dup of " + rec["duplicates"][key] if key in rec.get("duplicates", {}) else ""))
    rows.sort(reverse=True)
    lines = [f"{'boss':>13} {'clear':>13}  class / ascendancy / skill | weapon"]
    lines += [f"{b:>13,} {c:>13,}  {cls} / {asc} / {key} {dup}" for b, c, cls, asc, key, dup in rows]
    return "\n".join(lines)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "run":
        run(set(a[a.index("--only") + 1].split(",")) if "--only" in a else None,
            int(a[a.index("--top") + 1]) if "--top" in a else 2,
            int(a[a.index("--orders") + 1]) if "--orders" in a else 1,
            int(a[a.index("--builds") + 1]) if "--builds" in a else 2,
            int(a[a.index("--workers") + 1]) if "--workers" in a else 3,
            "--deep" in a,
            Path(a[a.index("--out") + 1]) if "--out" in a else OUT,
            set(a[a.index("--redo") + 1].split(",")) if "--redo" in a else None,
            set(a[a.index("--exclude") + 1].split(",")) if "--exclude" in a else None,
            a[a.index("--weapons") + 1].split(",") if "--weapons" in a else None,
            a[a.index("--damage") + 1].split(",") if "--damage" in a else None,
            a[a.index("--rank") + 1] if "--rank" in a else "score")
    elif a and a[0] == "report":
        print(report([json.loads(Path(f).read_text(encoding="utf-8")) for f in a[1:]]))
    else:
        print(__doc__)
