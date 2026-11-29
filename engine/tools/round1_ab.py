"""Task 59: does a lighter round-1 support search rank skills the same? Scores every round-1 option of a prompt.
  python tools/round1_ab.py "Deadeye build" full|light out.json      (WORKERS threads)
  python tools/round1_ab.py compare full.json light.json"""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LIGHT = {"beam": 1, "top_k": 5}


def run(prompt: str, mode: str, out: str) -> None:
    from check_prompt import catalog
    from prompt import parse_prompt
    from generate import (Candidate, DEFAULT_CLASS, _bind, _close_all, evaluate, main_skills, weapon_options)
    from gear import make_stage
    from pob import PoB
    req = dict(parse_prompt(prompt, catalog())["request"])
    with PoB() as p:
        cat = p.send("skill_catalog")["skills"]
        classes = p.list_classes()
    # The requested class, as generate's round 1 uses it (base_class); else the neutral default per skill kind.
    base_class = next((c["name"] for c in classes if req.get("ascendancy") in c["ascendancies"]
                       or (req.get("class") or "").lower() == c["name"].lower()), None)
    stage = make_stage("mid")
    cands = []
    for s in main_skills(cat, req):
        cls = base_class or DEFAULT_CLASS.get("Minion" if "Minion" in s["types"] else "Spell" if "Spell" in s["types"] else "", "Mercenary")
        for wtype, wsub, off in weapon_options(s, req):
            cands.append(Candidate(s["name"], wtype, wsub, off, cls, is_minion="Minion" in s["types"], totem=s.get("totem")))
    # base: no supports, except the theme's ailment support (Bleed I-V): without it a bleed skill scores 0 (task 59,
    # "bleed build": 100 of 102 options off theme with no supports at all).
    ail = (req.get("ailment") or "").capitalize()
    base = [f"{ail} {t}" for t in ("I", "II", "III", "IV", "V")] if ail else ["__none__"]
    sup = None if mode == "full" else {"candidates": base} if mode == "base" else {**LIGHT, "shortlist": {}}
    mine, t0 = [], time.time()
    try:
        with ThreadPoolExecutor(int(os.environ.get("WORKERS", "2")), initializer=_bind, initargs=(mine,)) as pool:
            res = list(pool.map(lambda c: evaluate(c, stage, req, tree=False, supports=sup), cands))
    finally:
        _close_all(mine)
    rows = [{"skill": c.skill, "weapon": c.weapon_type, "sub": c.weapon_subtype, "score": c.score, "error": c.error,
             "supports": c.supports} for c in res]
    json.dump({"prompt": prompt, "mode": mode, "seconds": round(time.time() - t0), "rows": rows}, open(out, "w"), indent=1)
    print(f"{mode}: {len(rows)} options in {time.time() - t0:.0f}s")


def compare(a_path: str, b_path: str) -> None:
    a, b = json.load(open(a_path)), json.load(open(b_path))
    key = lambda r: (r["skill"], r["weapon"], r["sub"])
    A = {key(r): r["score"] for r in a["rows"] if not r["error"] and r["score"] > 0}
    B = {key(r): r["score"] for r in b["rows"] if not r["error"] and r["score"] > 0}
    print(f"time: {a['mode']} {a['seconds']} s, {b['mode']} {b['seconds']} s ({b['seconds'] / max(a['seconds'], 1) - 1:+.0%})")
    def per_skill(d):   # best weapon per skill, ranked (what round 1 hands on: one finalist per skill)
        best = {}
        for k, v in d.items():
            if k[0] not in best or v > best[k[0]][1]:
                best[k[0]] = (k, v)
        return [k for k, _ in sorted(best.values(), key=lambda x: -x[1])]
    ra, rb = per_skill(A), per_skill(B)
    for n in (4, 8, 12):
        print(f"top {n} skills: {len(set(x[0] for x in ra[:n]) & set(x[0] for x in rb[:n]))} of {n} shared")
    print("full top 12 -> rank in light:")
    pos = {k[0]: i + 1 for i, k in enumerate(rb)}
    for i, k in enumerate(ra[:12], 1):
        print(f"  {i:2} {k[0]:<26} {k[1]:<12} light rank {pos.get(k[0])}  score {A[k]:>12,.0f} -> {B.get(k, 0):>12,.0f}")
    ratios = sorted(B[k] / A[k] for k in A if k in B)
    print(f"score ratio light/full: min {ratios[0]:.2f}, median {ratios[len(ratios) // 2]:.2f}, max {ratios[-1]:.2f} ({len(ratios)} options)")


def prefilter(full_path: str, base_path: str) -> None:
    """Could round 1 search supports only for the best options by their unsupported score? Where each of the full
    search's top 12 skills (its best option) ranks among all options by the base score."""
    a, b = json.load(open(full_path)), json.load(open(base_path))
    key = lambda r: (r["skill"], r["weapon"], r["sub"])
    A = {key(r): r["score"] for r in a["rows"] if not r["error"] and r["score"] > 0}
    B = {key(r): r["score"] for r in b["rows"] if not r["error"] and r["score"] > 0}
    border = {k: i + 1 for i, k in enumerate(sorted(B, key=lambda k: -B[k]))}
    best = {}
    for k, v in A.items():
        if k[0] not in best or v > A[best[k[0]]]:
            best[k[0]] = k
    top = sorted(best.values(), key=lambda k: -A[k])[:12]
    print(f"time: base {b['seconds']} s vs full {a['seconds']} s; {len(B)} options scored")
    for i, k in enumerate(top, 1):
        print(f"  {i:2} {k[0]:<26} {k[1]:<14} base rank {border.get(k)} of {len(B)}")
    worst = max(border.get(k, 999) for k in top[:8])
    print(f"keeping the base top {worst} options keeps the full top 8 skills")


if __name__ == "__main__":
    if sys.argv[1] == "prefilter":
        prefilter(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "compare":
        compare(sys.argv[2], sys.argv[3])
    else:
        run(sys.argv[1], sys.argv[2], sys.argv[3])
