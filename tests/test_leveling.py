"""Leveling rule (leveling.choose): endgame skill as soon as it's close, swaps only when clearly better, max 3."""
from leveling import choose


def test_endgame_skill_from_act1_when_it_is_fine():
    sc = {"act1": {"Bonestorm": 90, "Spark": 100}, "act2": {"Bonestorm": 95, "Spark": 100}}
    plan, why = choose(sc, "Bonestorm")
    assert plan == {}                      # no leveling skill needed


def test_one_leveling_skill_then_the_endgame_skill():
    sc = {"act1": {"Spark": 100}, "act2": {"Spark": 100, "Arc": 110}, "act34": {"Spark": 100, "Arc": 120, "Comet": 115}}
    plan, why = choose(sc, "Comet")
    assert plan == {"act1": "Spark", "act2": "Spark"}   # Arc +10% / +20%: not worth a swap; Comet within 20% at act34



def test_current_skill_missing_at_a_later_stage():
    # prov10 2026-12-12: the leveling skill scored 0 at a later stage (dropped from scores) -> KeyError 'Flash Grenade'
    sc = {"act1": {"Flash Grenade": 100}, "act2": {"Plasma Blast": 50}}
    plan, why = choose(sc, "Galvanic Rounds")
    assert plan == {"act1": "Flash Grenade", "act2": "Plasma Blast"}
    assert "scores nothing" in why[-1]

def test_swap_when_much_better_and_never_more_than_three():
    sc = {"act1": {"A": 100}, "act2": {"A": 100, "B": 140}, "act34": {"A": 100, "B": 140, "C": 300},
          "interludes": {"A": 100, "B": 140, "C": 300, "E": 200}}
    plan, why = choose(sc, "E")
    assert plan["act1"] == "A" and plan["act2"] == "B"
    assert len(set(plan.values()) | {"E"}) <= 3


def test_candidates_share_a_damage_type_not_just_spell():
    """A fire spell levels with fire skills: a physical spell (Bonestorm) is not a candidate for Firestorm."""
    from leveling import candidates
    cat = [{"name": "Firestorm", "types": ["Spell", "Area", "Fire", "Damage"], "weapons": []},
           {"name": "Bonestorm", "types": ["Spell", "Area", "Physical", "Projectile", "Damage"], "weapons": []},
           {"name": "Fireball", "types": ["Spell", "Area", "Fire", "Projectile", "Damage"], "weapons": []}]
    import generate
    names = {s["name"] for s in candidates(cat, {"skill": "Firestorm", "weapon_type": "Staff", "weapon_subtype": "none"})}
    assert "Fireball" in names and "Bonestorm" not in names


def test_plan_leveling_closes_its_pob_processes(monkeypatch):
    """Each scoring thread opens its own PoB (generate._pob). plan_leveling now closes them all: before, every guide
    left PoB processes running (~700 MB each; prov10 on 2026-12-12 had 8 left over and ran out of memory)."""
    import generate
    import leveling
    opened = []

    class FakePoB:
        def __init__(self):
            self.closed = False
            opened.append(self)

        def close(self):
            self.closed = True

    monkeypatch.setattr(generate, "PoB", FakePoB)

    def fake_evaluate(c, stage, req, tree=False):
        generate._pob()
        c.score = 1.0
        return c

    monkeypatch.setattr(generate, "evaluate", fake_evaluate)
    cat = [{"name": n, "types": ["Spell", "Fire", "Damage"], "weapons": [], "tags": {}} for n in ("A", "B", "C")]
    monkeypatch.setattr(leveling, "candidates", lambda catalog, spec: cat)
    monkeypatch.setattr(leveling, "choose", lambda scores, skill: ({}, []))
    leveling.plan_leveling({"skill": "A", "class": "Witch", "weapon_type": "Staff"}, catalog=cat, workers=3)
    assert opened and all(p.closed for p in opened)
