"""Skills used instead of each other (main / boss / clear / combo setup) are never summed in Full DPS."""
import pytest

from guide import score_combo
from optimize import total_dps

F = ["TotalDPS", "TotalDotDPS", "FullDPS", "MinionDPS", "MinionDotDPS"]
MACE = "Rarity: Rare\nTest Mace\nMarauding Mace\nAdds 100 to 200 Physical Damage"


@pytest.fixture
def two(pob):
    pob.new()
    pob.set_class("Warrior", "Titan")
    pob.set_level(90)
    pob.add_item(MACE)
    main = pob.add_skill(["Boneshatter"])["group"]
    setup = pob.add_skill(["Armour Breaker"], main=False)["group"]
    alone = {}
    for g in (main, setup):
        pob.send("set_main", group=g)
        alone[g] = total_dps(pob.calc(F))
    pob.send("set_main", group=main)
    return main, setup, alone


def test_only_the_played_skill_counts(pob, two):
    main, setup, alone = two
    pob.use_full_dps()   # optimise_spirit does this on every build
    for g in (main, setup, main):
        pob.send("set_main", group=g)
        assert total_dps(pob.calc(F)) == pytest.approx(alone[g], rel=0.01)


def test_combo_setup_dps_is_the_setups_own(pob, two):
    main, setup, alone = two
    pob.use_full_dps()
    combo, _ = score_combo(pob, main, setup, {"setup": "Armour Breaker"}, False)
    assert combo["alone"] == pytest.approx(alone[main], rel=0.01)
    if "setup_dps" in combo:
        assert combo["setup_dps"] == pytest.approx(alone[setup], rel=0.01)


def test_heralds_and_minions_add(pob, two):
    main, setup, alone = two
    pob.add_skill(["Raging Spirits"], main=False, full_dps=True)
    pob.use_full_dps()
    assert total_dps(pob.calc(F)) > alone[main] * 1.05


def test_boss_skill_never_adds_to_the_main_skill(pob, two):
    main, setup, alone = two
    boss = pob.add_skill(["Rolling Slam"], main=False, full_dps=True)["group"]
    pob.use_full_dps()
    assert total_dps(pob.calc(F)) == pytest.approx(alone[main], rel=0.01)
    pob.send("set_main", group=boss)
    pob.use_full_dps()
    own = total_dps(pob.calc(F))
    pob.send("set_main", group=main)
    assert own > 0 and total_dps(pob.calc(F)) == pytest.approx(alone[main], rel=0.01)


def test_sources_add_up_to_the_total(pob, two):
    pob.add_skill(["Raging Spirits"], main=False, full_dps=True)
    pob.use_full_dps()
    src = pob.dps_sources()
    assert {"Boneshatter", "Raging Spirits"} <= {x["name"] for x in src}
    assert sum(x["dps"] for x in src) == pytest.approx(total_dps(pob.calc(F)), rel=0.02)


def test_on_death_explosions_are_not_dps(pob, two):
    pob.new()
    pob.set_class("Witch", "Lich")
    pob.set_level(90)
    pob.add_skill(["Skeletal Sniper", "Fiery Death"], full_dps=True)
    pob.use_full_dps()
    assert "Fiery Death" not in {x["name"] for x in pob.dps_sources()}


def test_voltaic_barrier_beam_is_not_dps(pob, two):
    # Its hidden chain lightning (PoB name "") fires only on projectiles shot through the wall: runner.lua zeroes it.
    # It costs Runic Ward (no Ward = no casts since 2026-12-11), so the build gets Ward: 5% base regen of 5000 = 250/s.
    pob.send("set_custom_mods", text="+5000 to maximum Runic Ward")
    pob.add_skill(["Voltaic Barrier"], full_dps=True)
    pob.use_full_dps()
    names = {x["name"] for x in pob.dps_sources()}
    pob.send("set_custom_mods", text="")
    assert "Voltaic Barrier" in names and "" not in names


def test_gale_force_is_not_dps(pob, two):
    # Wind Dancer's Gale Force fires only when you are hit: runner.lua zeroes it (its evasion buff still counts).
    pob.add_skill(["Wind Dancer"], main=False, full_dps=True)
    pob.use_full_dps()
    assert "Gale Force" not in {x["name"] for x in pob.dps_sources()}


def test_magma_spray_is_not_dps(pob, two):
    # Magma Barrier's Magma Spray fires only when you block with the shield fully imbued: runner.lua zeroes it
    # (its block chance still counts).
    pob.add_item("Rarity: Rare\nTest Shield\nBraced Tower Shield\n+100 to Armour")
    pob.add_skill(["Magma Barrier"], main=False, full_dps=True)
    pob.use_full_dps()
    assert "Magma Spray" not in {x["name"] for x in pob.dps_sources()}


def test_armour_explosion_is_not_dps(pob, two):
    # Armour Explosion fires only on a Full Armour Break (at most ~1 per 12 s on a boss); PoB counted it on every hit.
    main = two[0]
    pob.try_skill(main, ["Boneshatter", "Armour Explosion"], ["TotalDPS"])
    pob.use_full_dps()
    # PoB names the triggered skill "Fiery Explosion" (checking "Armour Explosion" here passed without testing).
    assert not {"Armour Explosion", "Fiery Explosion"} & {x["name"] for x in pob.dps_sources()}


def test_armour_implosion_is_not_dps(pob, two):
    # 1.0's Armour Implosion: fires on hits against a Fully Broken enemy and consumes the break; PoB counted every hit.
    main = two[0]
    res = pob.try_skill(main, ["Boneshatter", "Armour Implosion"], ["TotalDPS"])
    if "Armour Implosion" not in res["supported"]:
        pytest.skip("this PoB has no Armour Implosion (pre-1.0 data)")
    pob.use_full_dps()
    assert "Implosion" not in {x["name"] for x in pob.dps_sources()}



def test_deadly_resolve_is_not_dps(pob, two):
    # 1.0's Deadly Resolve spends a stage when a target hits you: being hit isn't kept up, so runner.lua zeroes it.
    main = two[0]
    res = pob.try_skill(main, ["Flameblast", "Deadly Resolve"], ["TotalDPS"])
    if not res["supported"].get("Deadly Resolve"):
        pytest.skip("this PoB has no Deadly Resolve for Flameblast")
    pob.use_full_dps()
    assert "Deadly Resolve" not in {x["name"] for x in pob.dps_sources()}


def test_dismember_is_not_dps(pob, two):
    # 1.0's Dismember: Flesh Chunks only from a killing blow (game files), so no steady damage: runner.lua zeroes it.
    main = two[0]
    res = pob.try_skill(main, ["Boneshatter", "Dismember I"], ["TotalDPS"])
    if not res["supported"].get("Dismember I"):
        pytest.skip("this PoB has no Dismember I")
    pob.use_full_dps()
    assert "Flesh Chunks" not in {x["name"] for x in pob.dps_sources()}


def test_crossbow_load_skill_is_not_dps(pob):
    # "Load Galvanic Rounds" is the reload; the bolts are Galvanic Rounds itself (which keeps its own damage).
    pob.new()
    pob.set_class("Mercenary")
    pob.set_level(90)
    pob.add_item("Rarity: Rare\nTest Crossbow\nMakeshift Crossbow\nAdds 50 to 100 Physical Damage")
    pob.add_skill(["Galvanic Rounds"], full_dps=True)
    pob.use_full_dps()
    names = {x["name"]: x["dps"] for x in pob.dps_sources()}
    assert not [n for n in names if n.startswith("Load ")]
    assert names.get("Galvanic Rounds", 0) > 0


def test_skill_slot_limit_is_kept(pob):
    # PoB 1.0: too many skill groups is a warning that used to veto every support choice; the guide now switches off
    # the extra skills worth least until the build fits, never the ones it must keep.
    from guide import fit_skill_slots
    pob.new()
    pob.set_class("Warrior", "Titan")
    pob.set_level(90)
    pob.add_item(MACE)
    main = pob.add_skill(["Boneshatter"])["group"]
    for name in ["Armour Breaker", "Earthquake", "Sunder", "Leap Slam", "Shield Charge", "Rolling Slam",
                 "Perfect Strike", "Infernal Cry", "Seismic Cry", "Herald of Ash", "Hammer of the Gods"]:
        pob.add_skill([name], main=False)
    s = pob.send("skill_slots")
    if not s.get("allowed") or s["used"] <= s["allowed"]:
        pytest.skip("this PoB has no skill-slot limit, or the build already fits")
    assert not [w for w in pob.try_skill(main, ["Boneshatter", "Brutality I"], ["TotalDPS"])["warnings"]
                if w.startswith("gemGroupCount")]
    off = fit_skill_slots(pob, {"Boneshatter", "Earthquake"}, "total")
    s = pob.send("skill_slots")
    assert s["used"] <= s["allowed"] and off
    assert {"Boneshatter", "Earthquake"} <= {g["gems"][0] for g in s["groups"]}


@pytest.mark.parametrize("support,source", [("Runeforged Blades", "Runeforged Blades")])
def test_consume_broken_armour_triggers_are_not_dps(pob, two, support, source):
    # 1.0 supports that fire only by consuming a Fully Broken enemy's armour (and stop the skill breaking it).
    main = two[0]
    res = pob.try_skill(main, ["Boneshatter", support], ["TotalDPS"])
    if not res["supported"].get(support):
        pytest.skip(f"this PoB has no {support}")
    pob.use_full_dps()
    assert source not in {x["name"] for x in pob.dps_sources()}


def test_elemental_discharge_is_not_dps(pob):
    # 1.0: the supported spell never ignites / shocks / freezes itself, so it has nothing of its own to consume.
    # PoB fired the Discharge on every hit (12-13: 44% of Candlemaker's Incinerate Infernalist's Full DPS).
    pob.new()
    pob.set_class("Witch", None)
    pob.set_level(70)
    pob.clear_skills()
    if not pob.send("has_gem", name="Elemental Discharge").get("found"):
        pytest.skip("this PoB has no Elemental Discharge")
    pob.add_skill(["Fireball", "Elemental Discharge"])
    pob.use_full_dps()
    names = {x["name"] for x in pob.dps_sources()}
    assert "Fireball" in names and "Elemental Discharge" not in names


def test_exploit_weakness_adds_nothing_on_broken_armour(pob, two):
    main = two[0]
    plain = pob.try_skill(main, ["Boneshatter"], ["TotalDPS"])
    pob.set_config(conditionEnemyArmourBroken=True)
    try:
        base = pob.try_skill(main, ["Boneshatter"], ["TotalDPS"])["output"]["TotalDPS"]
        res = pob.try_skill(main, ["Boneshatter", "Exploit Weakness"], ["TotalDPS"])
        if not res["supported"].get("Exploit Weakness"):
            pytest.skip("this PoB has no Exploit Weakness")
        assert res["output"]["TotalDPS"] <= base * 1.001
    finally:
        pob.set_config(conditionEnemyArmourBroken=False)
    assert plain["output"]["TotalDPS"] > 0

def test_skeletons_fill_the_spirit(pob, two):
    pob.new()
    pob.set_class("Witch", "Lich")
    pob.set_level(90)
    pob.add_skill(["Skeletal Sniper"], full_dps=True)
    one = total_dps(pob.calc(F))
    pob.use_full_dps()
    out = pob.calc(F + ["SpiritUnreserved"])
    assert total_dps(out) > 1.5 * one, "several skeletons, not none"
    assert 0 <= out["SpiritUnreserved"] < 100


def test_rotation_fills_the_time_a_cooldown_skill_leaves(pob):
    """runner.lua rotation (task 83): a cooldown skill takes Speed / CastRate of the time at its own DPS, the filler
    the rest. Naked Stormweaver, wand: Frost Bomb (6 s cooldown) deals more per second of casting than Spark."""
    pob.new()
    pob.set_class("Sorceress", "Stormweaver")
    pob.set_level(90)
    pob.add_item("Rarity: Rare\nTest Wand\nWithered Wand\nGain 30% of Damage as Extra Cold Damage")
    spark = pob.add_skill(["Spark"])["group"]
    bomb = pob.add_skill(["Frost Bomb"], main=False)["group"]
    r = pob.rotation()
    by = {s["name"]: s for s in r["skills"]}
    assert by["Spark"]["share"] == pytest.approx(1) and 0 < by["Frost Bomb"]["share"] < 0.5
    assert by["Frost Bomb"]["share"] == pytest.approx(by["Frost Bomb"]["speed"] / by["Frost Bomb"]["cast_rate"])
    assert r["filler"] == "Spark" and sum(x["share"] for x in r["rotation"]) == pytest.approx(1)
    assert r["total"] == pytest.approx(sum(x["dps"] for x in r["rotation"]))
    assert r["total"] >= r["filler_dps"]
    if by["Frost Bomb"]["density"] > by["Spark"]["dps"]:
        assert r["gain"] > 1 and [x["name"] for x in r["rotation"]] == ["Frost Bomb", "Spark"]
    assert pob.calc(["TotalDPS"]) and pob.send("calc", fields=["TotalDPS"])["main_skill"] == "Spark"   # main put back
    alone = pob.rotation([spark])
    assert alone["gain"] == pytest.approx(1) and alone["total"] == pytest.approx(by["Spark"]["dps"])


def _src(pob):
    return {x["name"]: x["dps"] for x in pob.dps_sources()}


def test_mana_burst_is_not_dps(pob, two):
    # 1.0's Mana Burst: a Mana Flare only when cast at FULL mana, and each Flare spends 25% of current mana; every copy
    # shares one pool, so it is not a steady 1-per-second hit per supported skill (PoB: 32% of /Phaph/ on 12-13).
    main = two[0]
    res = pob.try_skill(main, ["Boneshatter", "Mana Burst"], ["TotalDPS"])
    if not res["supported"].get("Mana Burst"):
        pytest.skip("this PoB has no Mana Burst")
    pob.use_full_dps()
    assert not [n for n, d in _src(pob).items() if n.startswith("Mana Flare") and d > 0]


def test_herald_of_blood_explosion_is_not_dps(pob, two):
    # Herald of Blood explodes enemies killed by Blood Loss: on kill only, so nothing against a boss.
    if "Herald of Blood" not in {g["name"] for g in pob.list_gems("active")}:
        pytest.skip("this PoB has no Herald of Blood")
    pob.add_skill(["Herald of Blood"], main=False, full_dps=True)
    pob.add_item("Rarity: Rare\nTest Ring\nIron Ring\n50% chance to inflict Bleeding on Hit")
    pob.use_full_dps()
    assert _src(pob).get("Herald of Blood", 0) == 0


def test_gouge_flesh_chunks_need_bleeding(pob, two):
    # Gouge carves Flesh Chunks "when inflicting Bleeding": none without a bleed chance, kept with one.
    main = two[0]
    res = pob.try_skill(main, ["Boneshatter", "Gouge"], ["TotalDPS"])
    if not res["supported"].get("Gouge"):
        pytest.skip("this PoB has no Gouge")
    pob.use_full_dps()
    assert _src(pob).get("Flesh Chunks", 0) == 0
    pob.add_item("Rarity: Rare\nTest Ring\nIron Ring\n50% chance to inflict Bleeding on Hit")
    assert _src(pob).get("Flesh Chunks", 0) > 0
