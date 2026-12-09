"""Our Cast on Crit rate vs PoB's own (PoB dev, #2589), crafted mid gear, several crit attacks."""
import json, sys
sys.path.insert(0, "/app/engine")
from gear import craft_gear, make_stage
from generate import weapon_options
from optimize import MODE_CONFIG
from pob import PoB
from triggers import cast_on_crit
ATTACKS = [("Lightning Spear","Huntress"),("Fangs of Frost","Huntress"),("Rapid Shot","Mercenary"),("Lightning Arrow","Ranger"),
           ("Ice Shot","Ranger"),("Rake","Monk"),("Ice Strike","Monk"),("Falling Thunder","Monk"),("Boneshatter","Warrior"),
           ("Rolling Slam","Warrior"),("Twister","Huntress"),("Galvanic Shards","Mercenary")]
rows = []
with PoB() as p:
    st = make_stage("mid")
    cat = {x["name"]: x for x in p.send("skill_catalog")["skills"]}
    for atk, cls in ATTACKS:
        try:
            p.new(); p.set_class(cls, None); p.set_level(st.level)
            a = p.add_skill([atk])["group"]
            wt, ws, off = weapon_options(cat[atk], {})[0]
            p.set_config(**MODE_CONFIG["bossing"])
            craft_gear(p, st, wt, ws, offhand_type=off, uniques=False, metric="TotalDPS", log=lambda *x: None)
            g = p.add_skill(["Cast on Critical", "Comet"], main=False)["group"]
            row = {"attack": atk}
            for mode in ("bossing", "mapping"):
                p.set_config(**MODE_CONFIG[mode]); p.send("set_main", group=a); p.auto_config(mode)
                r = cast_on_crit(p, a, g, mode=mode)
                s = r["spells"][0]
                p.send("set_main", group=g, skill=2); o = p.calc(["TotalDPS", "SkillTriggerRate"])
                p.send("set_main", group=a)
                row[mode] = {"crit": round(r["attack"]["crit_chance"], 3), "ours_rate": s["casts_per_sec"],
                             "pob_rate": s["pob_casts_per_sec"], "ours_dps": round(s["dps"], 1), "pob_dps": round(o.get("TotalDPS") or 0, 1),
                             "attack_dps": round(r["attack"]["dps"])}
            rows.append(row)
        except Exception as e:
            rows.append({"attack": atk, "error": str(e)[:200]})
        print(json.dumps(rows[-1]), flush=True)
