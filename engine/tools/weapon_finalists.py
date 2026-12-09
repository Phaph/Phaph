"""Lodestone's cross-class ranking (NIGHT_TASKS 38): the search's scores can't be compared across weapon kinds (its
error is per skill, x0.41 Rapid Shot to x1.83 Bonestorm vs full builds), so for each weapon type the search
shortlists its best TOP skill + ascendancy pairs (any class may use the weapon: picking a weapon lifts the class
lock), and the finalists are ranked by full Uber Endgame builds. The answer to "what is the strongest build in the
game", with every weapon given a fair chance. Weekly (server free time or the PC). Resumable.

  python tools/weapon_finalists.py run [--only Bow,Staff] [--top 2] [--workers 6] [--builds 3] [--orders 3] [--normal] [--out data/breaker/finalists.json]
  python tools/weapon_finalists.py report data/breaker/finalists.json
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
OUT = ENGINE / "data" / "breaker" / "finalists.json"
WEAPONS = ["Bow", "Crossbow", "Spear", "Quarterstaff", "Staff", "Wand", "Sceptre", "Talisman", "One Hand Mace",
           "Two Hand Mace", "Claw", "Dagger", "One Hand Sword", "Two Hand Sword", "One Hand Axe", "Two Hand Axe", "Flail"]
ANY_WEAPON = 6   # a skill PoB allows on more weapon types than this is an any-weapon attack (Fragments Of The Past: 14)


def skill_weapons() -> dict[str, list[str]]:
    """Each skill's weapon types, from the catalog snapshot (tools/catalog_diff.py); empty when there is none."""
    try:
        snap = json.loads((ENGINE / "data" / "catalog_snapshot.json").read_text(encoding="utf-8"))
        return {k: v.get("weapons") or [] for k, v in snap.get("skills", {}).items()}
    except (OSError, ValueError):
        return {}


def built_on(skill: str, weapon: str, weapons_done: dict, sk_weapons: dict) -> str | None:
    """The earlier weapon type an any-weapon attack is already a finalist on, or None. Weapon types with no skills of
    their own (0.x swords, axes, daggers) all shortlist the same any-weapon attacks: finalists51 queued Fragments Of The
    Past and Voltaic Barrier on 5 weapons, 10 full builds for 2 skills. One build each (on the first weapon) answers
    "how strong is it"; skills tied to a few weapons (Bonestorm: Staff 13.6M vs Wand 7.5M) keep one per weapon."""
    if len(sk_weapons.get(skill) or []) <= ANY_WEAPON:
        return None
    for w in WEAPONS[:WEAPONS.index(weapon)] if weapon in WEAPONS else []:
        if any(f["skill"] == skill for f in (weapons_done.get(w) or {}).get("search") or []):
            return w
    return None


def pick_rows(ranked: list[dict], w: str, top: int) -> list[dict]:
    """The search's top `top` rows for weapon `w`: one per skill, skipping a row whose damage is mostly another
    picked row's skill (task 75 (A): Snap at 100% Bonestorm is the Bonestorm build again)."""
    pob_w = "Staff" if w == "Quarterstaff" else w
    rows, seen = [], set()
    for r in ranked:
        if pob_w == "Staff" and (r.get("weapon_subtype") == "Warstaff") != (w == "Quarterstaff"):
            continue
        if r.get("weapon_type") != pob_w:   # no skill uses this weapon: the search dropped the weapon (Claw)
            continue
        if r.get("own_share") is not None and r["own_share"] < 0.5 and r.get("top_source") in seen:
            continue
        if r["skill"] not in seen:   # different skills (each on its best ascendancy): two Rapid Shots waste a build
            seen.add(r["skill"])
            rows.append(r)
        if len(rows) >= top:
            break
    return rows


RESERVE = 3   # task 75 (A): spare search rows per weapon, built when a finalist turns out to be another's build


def without_above(res: dict, rows: list[dict], i: int) -> dict:
    """The search result with the skills of the picked rows above row i taken out, so plan_build can't add them as
    row i's boss / clear skill. finalists_1_0_reserve (12-09): every Staff row after Bonestorm got boss_skill Bonestorm
    and came out mostly Bonestorm damage (Snap, Flameblast, Coiling Bolts), every Crossbow row after Rapid Shot the same."""
    above = {r["skill"] for r in rows[:i]}
    return {**res, "ranked": [r for r in res["ranked"] if r["skill"] not in above]}


def duplicate_of(key: str, res: dict, skills: set[str]) -> str | None:
    """The other picked skill a full build's damage mostly comes from, else None. finalists_1_0: Snap's full build was
    100% Bonestorm (plan_build added Bonestorm as its clear skill), so Staff's second build was Bonestorm again."""
    me = key.split(" | ")[0]
    src = res.get("boss_sources") or []
    own = sum(x["share"] for x in src if x["name"] == me or x["name"].startswith("Best "))
    top = max((x for x in src if x["name"] != me and not x["name"].startswith("Best ")), key=lambda x: x["share"],
              default=None)
    if src and own < 0.5 and top and top["name"] in skills - {me}:
        return top["name"]
    return None


def run(only: set[str] | None, top: int, workers: int, out: Path, builds: int = 3, orders: int = 3,
        deep: bool = False) -> None:
    """Each weapon's search uses `workers` processes; its finalists' full builds (one process each, the slow part) go to
    a pool of `builds` and run beside the next weapon's search. `deep`: generate's deep search (round 1b re-scores 24
    skills with trees; task 75 (B): it found Flameblast Gemling and Hexblast on Staff, Shield Wall / Wind Serpent's Fury
    on Spear, all cut by the normal search)."""
    import threading
    from concurrent.futures import ThreadPoolExecutor
    from generate import generate, plan_build
    from path_luck import best_of
    done = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {"weapons": {}}
    game = {"patch_file": os.environ.get("PATCH_FILE") or None, "reveal_gems": os.environ.get("REVEAL_GEMS") == "1"}
    was = {"patch_file": done.get("patch_file"), "reveal_gems": bool(done.get("reveal_gems"))}   # files before 12-05: neither key
    if done["weapons"] and was != game:   # resuming must not mix patched and unpatched builds in one file
        sys.exit(f"{out} was built on {was}, this run is {game}: use another --out")
    from lead_builds import pob_version
    pob = pob_version()
    if done["weapons"] and bool(done.get("deep")) != deep:   # deep and normal searches rank differently
        sys.exit(f"{out} was searched with deep={bool(done.get('deep'))}, this run is deep={deep}: use another --out")
    if done["weapons"] and done.get("pob_version", pob) != pob:   # our own 1.0 export vs PoB's 1.0: never one file
        sys.exit(f"{out} was built on PoB {done.get('pob_version')}, this run is PoB {pob}: use another --out")
    done.update(game, pob_version=pob, deep=deep)
    lock = threading.Lock()

    def save():
        out.write_text(json.dumps(done, indent=1, ensure_ascii=False), encoding="utf-8")

    def build(w, rec, key, spec):
        """The same spec in several gear slot orders, the best kept: one order is luck (task 42, up to x4 between them)."""
        try:
            res = best_of(spec, orders)
        except Exception as e:  # noqa: BLE001
            res = {"error": f"{type(e).__name__}: {e}"}
        nxt = None
        with lock:
            rec["finalists"][key] = res
            dup = duplicate_of(key, res, {f["skill"] for f in rec["search"] + rec.get("from_reserve", [])})
            if dup:
                rec.setdefault("duplicates", {})[key] = dup
                if rec.get("reserve"):
                    nxt = rec["reserve"].pop(0)
                    rec.setdefault("from_reserve", []).append(nxt)   # not into "search": the main loop reads it
            save()
        print(f"  {w}: {key}: clear {res.get('clear')}, boss {res.get('boss_dps') or res.get('error')} ({res.get('seconds', 0)}s)"
              f"{f'  = the {dup} build: building the next search row instead' if dup else ''}", flush=True)
        if nxt:   # in this thread: the pool may already be shutting down
            build(w, rec, f"{nxt['skill']} | {nxt['ascendancy']}", nxt["spec"])

    pool = ThreadPoolExecutor(max_workers=builds)
    sk_weapons = skill_weapons()
    for w in WEAPONS:
        if only and w not in only:
            continue
        with lock:
            rec = done["weapons"].setdefault(w, {"finalists": {}})
        if "search" not in rec:
            t0 = time.time()
            found: dict = {}   # into rec under the lock: a build may be saving `done` meanwhile
            try:
                # PoB has no "Quarterstaff" type: it's a Staff with the Warstaff subtype. Search Staff, keep one kind.
                pob_w = "Staff" if w == "Quarterstaff" else w
                req = {"weapons": [pob_w], "_class_unlocked": True, **({"deep": True} if deep else {})}
                if w == "Quarterstaff":   # staff spells outscore every attack, so a plain Staff search ranked none
                    req["kinds"] = ["Attack"]
                res = generate(req, workers=workers, log=lambda *a: None)
                rows = pick_rows(res["ranked"], w, top + RESERVE)
                found["search"] = [{"skill": r["skill"], "ascendancy": r["ascendancy"], "score": round(r["score"]),
                                  "spec": plan_build(without_above(res, rows, i), ascendancy=r["ascendancy"],
                                                     skill=r["skill"])["spec"]}
                                 for i, r in enumerate(rows)]
                found["search"], found["reserve"] = found["search"][:top], found["search"][top:]
            except Exception as e:  # noqa: BLE001
                found["search"] = []
                found["error"] = f"{type(e).__name__}: {e}"
            found["search_seconds"] = round(time.time() - t0)
            with lock:
                rec.update(found)
                save()
            print(f"{w}: search {rec['search_seconds']}s -> {[(r['skill'], r['ascendancy']) for r in rec['search']]}"
                  f"{' ' + rec['error'] if rec.get('error') else ''}", flush=True)
        for f in rec["search"]:
            key = f"{f['skill']} | {f['ascendancy']}"
            if key in rec["finalists"]:
                continue
            with lock:
                first = built_on(f["skill"], w, done["weapons"], sk_weapons)
                if first:
                    rec.setdefault("same_as", {})[key] = first
                    save()
            if first:
                print(f"  {w}: {key}: any-weapon attack, already a finalist on {first}: not built again", flush=True)
                continue
            pool.submit(build, w, rec, key, f["spec"])
    pool.shutdown(wait=True)
    print(report(done), flush=True)


def report(d: dict) -> str:
    rows = []
    for w, rec in d["weapons"].items():
        for key, f in rec.get("finalists", {}).items():
            if f.get("boss_dps"):
                other = [x for x in f.get("boss_sources") or [] if x["name"] != key.split(" | ")[0]
                         and not x["name"].startswith("Best ") and x["share"] >= 0.1]
                # What the build's damage is: a skill that only carries another skill or an ailment isn't the find itself.
                own = sum(x["share"] for x in f.get("boss_sources") or [] if x["name"] == key.split(" | ")[0])
                dots = sum(x["share"] for x in f.get("boss_sources") or [] if x["name"].startswith("Best "))
                v = [x for x in (f.get("orders") or {}).values() if isinstance(x, int)]
                luck = f"  best of {len(v)} orders, worst {min(v):,}" if v else "  ONE order: luck up to x4"
                if f.get("boss_sources") and own < 0.5:
                    luck += f"  (own hits {own:.0%}, ailments {dots:.0%}: check what deals it)"
                if key in (rec.get("duplicates") or {}):
                    luck += f"  = the {rec['duplicates'][key]} build (next search row built instead)"
                rows.append((f.get("clear") or 0, f["boss_dps"], f["dps"], w, luck,
                             key + "".join(f" [{x['name']} {x['share']:.0%}]" for x in other)))
    # Ranked by mapping clear (Kyle 2026-12-05: broken AoE mapping first). Files built before 'clear' was saved have
    # none: those rank by boss DPS, and the header says so.
    by_clear = any(r[0] for r in rows)
    rows.sort(key=(lambda r: (r[0], r[1])) if by_clear else (lambda r: r[1]), reverse=True)
    out = ["Cross-class ranking: each weapon type's best search finalists as full Uber Endgame builds, ranked by "
           + ("mapping clear score (boss DPS, map DPS beside it):" if by_clear else
              "boss DPS (this file has no clear scores: built before 2026-12-05):")]
    for i, (c, b, m, w, luck, key) in enumerate(rows, 1):
        out.append(f"  {i:>2}. {key:<44} {w:<15} " + (f"clear {c:>12,}  " if by_clear else "")
                   + f"boss {b:>12,}  map {m:>12,}{luck}")
    same = [(w, k, first) for w, rec in d["weapons"].items() for k, first in (rec.get("same_as") or {}).items()]
    if same:
        out.append("Not built again (any-weapon attacks, one build on the first weapon): "
                   + "; ".join(f"{k} on {w} (see {first})" for w, k, first in same))
    out.append(f"Game: {d.get('patch_file') or 'unpatched'}{', REVEAL_GEMS' if d.get('reveal_gems') else ''}{', deep search' if d.get('deep') else ''}")
    return "\n".join(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "run":
        run(set(a[a.index("--only") + 1].split(",")) if "--only" in a else None,
            int(a[a.index("--top") + 1]) if "--top" in a else 2,
            int(a[a.index("--workers") + 1]) if "--workers" in a else 4,
            Path(a[a.index("--out") + 1]) if "--out" in a else OUT,
            int(a[a.index("--builds") + 1]) if "--builds" in a else 3,
            int(a[a.index("--orders") + 1]) if "--orders" in a else 3,
            "--normal" not in a)   # deep by default since task 75 (B), 12-09: better finalists on Spear and Staff
    elif a and a[0] == "report":
        print(report(json.loads(Path(a[1] if len(a) > 1 else OUT).read_text(encoding="utf-8"))))
    else:
        print(__doc__)
