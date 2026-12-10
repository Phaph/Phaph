import json, sys
sys.path.insert(0, "/app/engine")
from pob import PoB
for f in ("dev", "latest"):
    x = open(f"/out/p11/{f}_build.json.xml").read()
    with PoB() as p:
        p.load_xml(x)
        ap = p.auto_config("bossing")
        r = p.send("ailment_rates")
        print(f, "| shock:", r["ailments"]["Shock"], "speed", round(r["speed"], 3), "| applied:", [(a["var"], a["why"]) for a in ap if "Shock" in a["var"] or "Ignit" in a["var"]], "| FullDPS", round(p.calc(["FullDPS"])["FullDPS"]), flush=True)
