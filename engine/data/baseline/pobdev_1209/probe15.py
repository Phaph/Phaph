import re, sys
sys.path.insert(0, "/app/engine")
from pob import PoB
dev = open("/out/p11/dev_build.json.xml").read(); lat = open("/out/p11/latest_build.json.xml").read()
def blk(x, tag): return re.search(r"<%s\b.*?</%s>" % (tag, tag), x, re.S).group(0)
def put(x, tag, src): return x.replace(blk(x, tag), blk(src, tag), 1)
F = ["FullDPS", "IgniteDPS", "CritChance", "CritMultiplier"]
with PoB() as p:
    p.load_xml(lat); base = p.calc(F)["FullDPS"]
    for name, x in [("latest", lat), ("dev", dev), ("latest + dev Tree", put(lat, "Tree", dev)), ("latest + dev Skills", put(lat, "Skills", dev)),
                    ("latest + dev Tree+Skills", put(put(lat, "Tree", dev), "Skills", dev)),
                    ("latest + dev Tree+Skills+Items", put(put(put(lat, "Tree", dev), "Skills", dev), "Items", dev)),
                    ("latest + dev Config", put(lat, "Config", dev))]:
        p.load_xml(x); v = p.calc(F); print(f"{name:<32} x{v['FullDPS']/base:.3f}", {k: round(v[k], 2) for k in F}, flush=True)
