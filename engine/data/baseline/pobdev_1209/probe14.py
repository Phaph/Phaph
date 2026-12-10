import re, sys
sys.path.insert(0, "/app/engine")
from pob import PoB
dev = open("/out/p11/dev_build.json.xml").read(); lat = open("/out/p11/latest_build.json.xml").read()
def items(x):
    it = {m.group(1): m.group(2) for m in re.finditer(r'<Item id="(\d+)"[^>]*>(.*?)</Item>', x, re.S)}
    slots = {}
    for m in re.finditer(r'<Slot [^>]*name="([^"]+)"[^>]*itemId="(\d+)"|<Slot [^>]*itemId="(\d+)"[^>]*name="([^"]+)"', x):
        name, iid = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
        if iid != "0" and iid in it: slots.setdefault(name, iid)
    return it, slots
di, ds = items(dev); li, ls = items(lat)
def swap(x, slot):
    iid = ls[slot]; body = di[ds[slot]]
    return re.sub(r'(<Item id="%s"[^>]*>).*?(</Item>)' % iid, lambda m: m.group(1) + body + m.group(2), x, count=1, flags=re.S)
F = ["FullDPS", "IgniteDPS", "CritChance"]
with PoB() as p:
    p.load_xml(lat); base = p.calc(F)["FullDPS"]; print("latest", round(base), flush=True)
    allx = lat
    for s in sorted(set(ls) & set(ds)):
        if di[ds[s]].strip() == li[ls[s]].strip(): continue
        p.load_xml(swap(lat, s)); v = p.calc(F)["FullDPS"]; print(f"{s:<28} x{v/base:.3f}", flush=True)
        allx = swap(allx, s)
    p.load_xml(allx); v = p.calc(F); print("all dev items", f"x{v['FullDPS']/base:.3f}", v, flush=True)
    print("slots only in dev:", sorted(set(ds) - set(ls)), "only in latest:", sorted(set(ls) - set(ds)))
