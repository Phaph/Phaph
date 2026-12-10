import json, re, sys
sys.path.insert(0, "/app/engine")
from pob import PoB
F = ["FullDPS", "TotalDPS", "IgniteDPS", "CritChance", "CritMultiplier", "Speed", "AverageDamage", "IgniteChance", "Spirit", "SpiritUnreserved"]
dev = open("/out/p11/dev_build.json.xml").read(); lat = open("/out/p11/latest_build.json.xml").read()
def off(x, names):
    def f(m):
        s = m.group(0)
        return s.replace('enabled="true"', 'enabled="false"', 1) if any(n in s for n in names) else s
    return re.sub(r"<Skill .*?</Skill>", f, x, flags=re.S)
cases = {"latest": lat, "dev": dev, "dev -Spellslinger": off(dev, ["Spellslinger"]), "dev -DemonForm": off(dev, ["Demon Form"]),
         "dev -both": off(dev, ["Spellslinger", "Demon Form"])}
with PoB() as p:
    for k, x in cases.items():
        p.load_xml(x); c = p.calc(F)
        print(k, {a: round(c.get(a) or 0, 2) for a in F}, flush=True)
