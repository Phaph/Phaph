# PC job 9d: Uber Endgame stage of generate()'s pick (gen_<asc>.json), on own10 (1.0 data, PROVISIONAL).
import json, sys, time
sys.path.insert(0, "/app/engine"); sys.path.insert(0, "/app/engine/tools")
from path_luck import build
g = json.load(open(sys.argv[1]))
plan = g["plan"]
spec = {k: plan.get(k) for k in ("class", "ascendancy", "skill", "weapon_type", "weapon_subtype", "offhand_type")
        if plan.get(k) is not None}
spec.update({k: v for k, v in (plan.get("spec") or {}).items() if v is not None})
print("spec", spec, flush=True)
t0 = time.time()
r = build(spec, "as is", "end")
json.dump({"PROVISIONAL": "own10 = PoB 0.24.0 code + own export of the 1.0 game files (build 27312575); see "
           "engine/data/preload_1_0/README.txt", "spec": spec, "generate": g, "uber_endgame": r},
          open(sys.argv[2], "w"), indent=1, default=str)
print("DONE", spec.get("ascendancy"), r["boss_dps"], r["dps"], r["clear"], round(time.time() - t0), "s", flush=True)
