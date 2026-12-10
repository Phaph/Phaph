"""Task 77: why Skyfall Infernalist ('cold spell build') is 2.36x on PoB dev. Build on this PoB, save code + sources."""
import json, sys, time
sys.path.insert(0, "/app/engine"); sys.path.insert(0, "/app/engine/tools")
from check_prompt import catalog
from generate import generate, plan_build
from guide import build_guide
from prompt import parse_prompt
from pob import PoB
mode = sys.argv[1]
if mode == "build":
    req = dict(parse_prompt("cold spell build", catalog())["request"])
    res = generate(req, workers=3, log=lambda *a: None)
    spec = plan_build(res)["spec"]
    g = build_guide(spec, ["end"], log=lambda *a: None)[0]
    out = {"spec": spec, "dps": g.dps, "boss_dps": g.boss_dps, "code": g.code, "sources": g.sources,
           "boss_sources": g.boss_sources, "setups": g.setups, "triggers": g.triggers, "notes": g.notes,
           "stats": {k: v for k, v in g.stats.items() if isinstance(v, (int, float, str))}}
    json.dump(out, open(sys.argv[2], "w"), indent=1, default=str)
else:  # load a saved code on this PoB and read raw calc + sources
    d = json.load(open(sys.argv[2]))
    with PoB() as p:
        p.load_code(d["code"])
        c = p.calc(["TotalDPS", "CombinedDPS", "FullDPS", "TotalDotDPS", "IgniteDPS", "Speed", "AverageDamage", "SkillTriggerRate", "CritChance", "IgniteChance"])
        json.dump({"calc": c, "sources": p.dps_sources()}, open(sys.argv[3], "w"), indent=1, default=str)
