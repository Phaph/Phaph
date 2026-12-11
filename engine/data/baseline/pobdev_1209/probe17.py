"""Effect of the ailment uptime fix on saved builds: conditions the old c x n >= 0.9 rule turned on and the new one doesn't."""
import json, sys, glob
sys.path.insert(0, "/app/engine")
from pob import PoB
VARS = {"Bleed": ["conditionEnemyBleeding"], "Poison": ["conditionEnemyPoisoned"], "Ignite": ["conditionEnemyIgnited", "conditionEnemyBurning"],
        "Shock": ["conditionEnemyShocked"], "Chill": ["conditionEnemyChilled"]}
builds, seen = [], set()
def walk(o, f):
    if isinstance(o, dict):
        if isinstance(o.get("code"), str) and len(o["code"]) > 100 and o["code"] not in seen:
            seen.add(o["code"]); builds.append((f, " ".join(str(o.get(k) or (o.get("spec") or {}).get(k) or "") for k in ("skill", "ascendancy", "weapon_type")), o["code"]))
        for v in o.values(): walk(v, f)
    elif isinstance(o, list):
        for v in o: walk(v, f)
for f in sys.argv[1:]:
    walk(json.load(open(f)), f.split("/")[-1])
print(len(builds), "builds", flush=True)
F = ["FullDPS", "TotalDPS", "TotalDotDPS"]
def dps(c): return max(c.get("FullDPS") or 0, (c.get("TotalDPS") or 0) + (c.get("TotalDotDPS") or 0))
p = PoB()
for f, label, code in builds:
        try:
            p.load_code(code); p.auto_config("bossing")
            new = dps(p.calc(F)); r = p.send("ailment_rates")
            lost = [a for a, x in r["ailments"].items() if x["chance"] / 100 * r["speed"] * x["duration"] >= 0.9 and x["uptime"] < 0.9]
            gained = [a for a, x in r["ailments"].items() if x["chance"] / 100 * r["speed"] * x["duration"] < 0.9 and x["uptime"] >= 0.9]
            if gained: print(f"GAIN  {f:<28} {label} {gained}", flush=True)
            if not lost:
                print(f"same  {f:<28} {label}", flush=True); continue
            p.set_config(**{v: True for a in lost for v in VARS[a]})
            old = dps(p.calc(F))
            print(f"LOST  {f:<28} {label:<45} {lost} old {old:,.0f} new {new:,.0f} x{new/max(old,1):.3f}", flush=True)
        except Exception as e:
            print(f"ERR   {f} {label} {e}", flush=True)
            try: p.close()
            except Exception: pass
            p = PoB()
