"""seed_ailment puts the ailment support on before gear is chosen (optimize.py)."""
import optimize


class FakePoB:
    def __init__(self, chances):
        self.chances, self.gems = chances, None

    def send(self, cmd, **k):
        assert cmd == "compatible_supports"
        return {"supports": ["Poison I", "Poison II", "Poison III", "Deadly Poison II", "Chaos Mastery"]}

    def try_skill(self, group, gems, fields, keep_main=False):
        self.gems = gems
        sup = gems[1] if len(gems) > 1 else None
        return {"output": {"PoisonChance": self.chances.get(sup)}}


def test_the_tier_with_the_most_chance_is_seeded():
    p = FakePoB({"Poison I": 40, "Poison II": 60, "Poison III": 60})
    assert optimize.seed_ailment(p, 1, "Gas Arrow", "poison") == "Poison III"   # ties go to the higher tier
    assert p.gems == ["Gas Arrow", "Poison III"]


def test_an_attack_with_no_weapon_yet_still_gets_tier_one():
    """Before gear an attack has no weapon, so every tier reads 0 chance. 2026-11-29: nothing was seeded, gear was crafted
    for a poison score of 0 and Poisonburst Arrow had ~150 hit dps on mid-game gear (4,305 with the seed)."""
    p = FakePoB({})
    assert optimize.seed_ailment(p, 1, "Poisonburst Arrow", "poison") == "Poison I"
    assert p.gems == ["Poisonburst Arrow", "Poison I"]


def test_no_ailment_no_seed():
    assert optimize.seed_ailment(FakePoB({}), 1, "Spark", None) is None
