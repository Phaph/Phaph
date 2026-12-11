# Smoke test for an own-export image (job 9d): Shadow / Duelist ascendancies calculate, incl. a gem only AUTO_TEMPLATES adds.
#   docker run --rm -v <this file>:/s.py:ro poe2-optimizer:own10 sh -c "cd /app/engine && python /s.py"
import sys
sys.path.insert(0, "/app/engine")
from pob import PoB
W = {"mace": "Rarity: Rare\nTest Mace\nPrecise Greathammer\nAdds 60 to 140 Physical Damage\n150% increased Physical Damage",
     "dagger": "Rarity: Rare\nTest Dagger\nCinquedea\nAdds 30 to 70 Physical Damage\n150% increased Physical Damage",
     "sword": "Rarity: Rare\nTest Sword\nRunic Shortsword\nAdds 30 to 70 Physical Damage\n150% increased Physical Damage"}
with PoB() as p:
    for cls, asc, wpn, gem in (("Shadow", "Infiltrator", "mace", "Spinning Inferno"), ("Shadow", "Assassin", "dagger", "Dagger Stab"),
                                ("Duelist", "Master at Arms", "sword", "Sword Slash"), ("Duelist", "Knight", "mace", "Boneshatter")):
        p.new(); p.set_class(cls, asc); p.set_level(90); p.add_item(W[wpn])
        r = p.add_skill([gem])
        print(cls, asc, gem, "unknown:", r.get("unknown_gems"), p.calc(["TotalDPS", "AverageHit", "Speed"]))
