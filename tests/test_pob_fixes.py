"""Fixes runner.lua makes to Path of Building's own calculations (lines PoB doesn't support)."""
import pytest
from pob import PoBError


def test_maligaros_stops_inevitable_crits(pob):
    """Maligaro's Virtuosity: "Your Critical Hit Chance cannot be Rerolled" turns off Inevitable Critical Hits (the
    Oracle's Forced Outcome); PoB ignored the line and gave 100% crit with a 250% bonus (Fireball Oracle x2.73)."""
    pob.new()
    pob.set_class("Druid", "Oracle")
    pob.set_level(90)
    pob.add_skill(["Fireball"])
    pob.send("set_custom_mods", text="Inevitable Critical Hits")
    assert pob.calc(["CritChance"])["CritChance"] == 100
    pob.send("set_custom_mods", text="Inevitable Critical Hits\nYour Critical Hit Chance cannot be Rerolled")
    assert pob.calc(["CritChance"])["CritChance"] < 50
    pob.send("set_custom_mods", text="")


def test_item_lines_lists_unreadable_lines(pob):
    """item_lines names the lines PoB can't read (Lodestone tags scan results on those uniques)."""
    raw = ("Rarity: UNIQUE\nScold's Bridle\nMagus Tiara\n+30 to Intelligence\n"
           "Take 100% of Mana Costs you pay for Skills as Physical Damage")
    lines = pob.send("item_lines", raw=raw)
    assert any("Mana Costs you pay" in l for l in lines["unsupported"])
    assert not any("Intelligence" in l for l in lines["unsupported"])


def test_megalomaniac_lists_its_chosen_notables(pob):
    """Megalomaniac's only mods are "Allocates <notable>" enchants for its 3 chosen variants. item_lines left them
    out, so the guide card showed the first 12 notables in the alphabet instead (sweep 2026-11-27)."""
    import gear
    u = next(x for x in pob.list_uniques() if x["name"].startswith("Megalomaniac"))
    lines = pob.send("item_lines", raw=u["raw"])
    if not lines["variants"] and "\nVariant:" not in u["raw"]:
        pytest.skip("this PoB lists no Megalomaniac variants (PoB dev 1.0 data, 2026-12-11: the jewel has no mods)")
    assert len(lines["enchants"]) == 3
    assert lines["enchants"] == ["Allocates " + v for v in lines["variants"]]
    mods, _ = gear.unique_lines(pob, u["raw"])
    assert mods == lines["enchants"]


def test_stage_rules_channel_flameblast_full(pob):
    """Flameblast is used at its full stages (runner STAGE_RULES), also after try_skill swaps its supports; PoB's
    default of 1 stage read it at a fifth of its damage. Detonating Arrow keeps PoB's default."""
    pob.new()
    pob.set_class("Sorceress", None)
    pob.set_level(70)
    g = pob.add_skill(["Flameblast"])["group"]
    r = pob.send("set_stages", group=g)
    assert r["max"] >= 5 and r["count"] == 99
    F = ["TotalDPS", "AverageHit", "HitSpeed"]
    full = pob.calc(F)
    pob.send("set_stages", group=g, count=1)
    one = pob.calc(F)
    if not full.get("HitSpeed"):          # 0.5 data: the 10 s cooldown sets the rate, so full stages win outright
        assert one["TotalDPS"] < full["TotalDPS"] / 2
    else:                                 # 1.0 data: no cooldown, a blast takes its channel; each blast hits far harder
        assert one["AverageHit"] < full["AverageHit"] / 4
    pob.try_skill(g, ["Flameblast"], ["TotalDPS"])          # rebuilt gems get the rule again
    assert pob.send("set_stages", group=g)["count"] == 99
    pob.new()
    pob.set_class("Ranger", None)
    pob.set_level(70)
    g = pob.add_skill(["Detonating Arrow"])["group"]
    assert pob.send("set_stages", group=g)["count"] == 1


def test_flameblast_without_cooldown_blasts_once_per_channel(pob):
    """1.0 removes Flameblast's cooldown (patch file: cooldown 0). PoB then counted a full-stage blast every cast;
    runner makes one blast take its whole channel (hit time = stages x cast time). With the cooldown: unchanged."""
    pob.new()
    pob.set_class("Sorceress", None)
    pob.set_level(70)
    pob.add_skill(["Flameblast"])
    F = ["TotalDPS", "HitSpeed", "ChannelTime", "Speed"]
    before = pob.calc(F)
    if before.get("HitSpeed"):            # 1.0 data: no cooldown already; put the old 10 s one back to compare
        # a blast = its channel + the 0.6 s release, scaled by cast speed like the 0.25 s cast (2026-12-12)
        assert abs(1 / before["HitSpeed"] - (before["ChannelTime"] + 2.4 / before["Speed"])) < 1e-6
        pob.send("patch_gem", skill="Flameblast", level={"cooldown": 10})
        cd = pob.calc(F)
        assert not cd.get("HitSpeed")                     # cooldown sets the rate, as PoB has it
        assert before["TotalDPS"] < before["Speed"] * before["ChannelTime"] * cd["TotalDPS"]
        pob.send("patch_reset")
        assert abs(pob.calc(["TotalDPS"])["TotalDPS"] - before["TotalDPS"]) < 1e-6
        return
    assert not before.get("HitSpeed")                     # cooldown sets the rate, as PoB has it
    pob.send("patch_gem", skill="Flameblast", level={"cooldown": 0})
    after = pob.calc(F)
    extra = 1 / after["HitSpeed"] - after["ChannelTime"]   # the release, if this data has one (0.5: none)
    assert after["HitSpeed"] and (abs(extra) < 1e-6 or abs(extra - 2.4 / after["Speed"]) < 1e-6)
    assert after["TotalDPS"] < after["Speed"] * after["ChannelTime"] * before["TotalDPS"]
    pob.send("patch_reset")
    assert abs(pob.calc(["TotalDPS"])["TotalDPS"] - before["TotalDPS"]) < 1e-6


def test_supercharged_slam_counts_its_release(pob):
    """1.0 data gives Supercharged Slam a 1 s release (channel_skill_end_animation_duration_override_ms 1000) that PoB
    leaves out of its hit time; runner adds 1 s x the weapon's base attack rate in attack times (2026-12-15)."""
    pob.new()
    pob.set_class("Warrior", None)
    pob.set_level(70)
    pob.add_item("Rarity: Rare\nTest Mace\nMarauding Mace\nAdds 100 to 200 Physical Damage")
    g = pob.add_skill(["Supercharged Slam"])["group"]
    r = pob.send("set_stages", group=g)
    out = pob.calc(["TotalDPS", "HitSpeed", "Speed"])
    if not out.get("HitSpeed"):
        pytest.skip("this PoB reports no Supercharged Slam hit rate")
    extra = out["Speed"] / out["HitSpeed"] - min(r["max"], r["count"])   # attack times beyond the stages
    sets = pob.send("gem_dump", keys=["SuperchargedSlamPlayer"])["gems"]["SuperchargedSlamPlayer"]["constant"]
    sets = sets.values() if isinstance(sets, dict) else sets
    has_release = any((cs or {}).get("channel_skill_end_animation_duration_override_ms") for cs in sets)
    if not has_release:
        assert abs(extra) < 1e-6
    else:
        assert 0.7 < extra < 1.8          # 1 s at a mace's base 0.7-1.8 attacks per second


def test_wolf_pack_counts_the_pack(pob):
    """Wolf Pack's pack size maps to its wolf limit (PoB had no mapping: one wolf counted)."""
    pob.new()
    pob.set_class("Druid", None)
    pob.set_level(90)
    pob.add_skill(["Wolf Pack"], full_dps=True)
    assert pob.calc(["ActiveMinionLimit"])["ActiveMinionLimit"] >= 5
    counts = pob.send("sync_minion_counts")["counts"]
    assert counts and max(counts.values()) >= 5


def test_oil_barrage_without_power_charges_only_spits(pob):
    """Oil Barrage's fast barrage needs Power Charges; without a source it is limited to the spit's rate (x1/4.5)."""
    pob.new()
    pob.set_class("Druid", None)
    pob.set_level(70)
    pob.add_item("Rarity: NORMAL\nChangeling Talisman\nChangeling Talisman")
    pob.add_skill(["Oil Barrage"])
    pob.set_config(usePowerCharges=False)
    out = pob.calc(["Speed", "UsageLimit", "UncappedSpeed"])
    assert out.get("UsageLimit") and abs(out["Speed"] - out["UncappedSpeed"] / 4.5) < 1e-6


def test_patch_gem_changes_and_resets(pob):
    """Patch-notes mode: a gem's damage multiplier scaled in PoB's data, then put back."""
    pob.new()
    pob.set_class("Warrior", None)
    pob.set_level(60)
    pob.add_item("Rarity: NORMAL\nWooden Club\nWooden Club")
    pob.add_skill(["Earthquake"])
    before = pob.calc(["TotalDPS"])["TotalDPS"]
    r = pob.send("patch_gem", skill="Earthquake", base_multiplier=1.5)
    assert r["changed"]
    after = pob.calc(["TotalDPS"])["TotalDPS"]
    assert abs(after / before - 1.5) < 0.05
    pob.send("patch_reset")
    assert abs(pob.calc(["TotalDPS"])["TotalDPS"] - before) < 1e-6


def test_patch_file_applies_on_start(tmp_path, monkeypatch):
    """PATCH_FILE: a new PoB process starts with the changes applied."""
    import json
    from pob import PoB
    f = tmp_path / "p.json"
    f.write_text(json.dumps({"changes": [{"gem": "Earthquake", "base_multiplier": 2.0}]}))
    monkeypatch.setenv("PATCH_FILE", str(f))
    with PoB() as p:
        assert p.patched and "Earthquake" in p.patched[0]


def test_patch_check_validate_lists_every_bad_line(tmp_path, monkeypatch):
    """patch_check validate (notes-day dry run, 12-05): every line that can't apply is listed, not only the first,
    and good lines after a bad one still apply."""
    import json
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine" / "tools"))
    import patch_check
    f = tmp_path / "p.json"
    f.write_text(json.dumps({"changes": [
        {"unique": "Leopold's Applause", "replace": [["no such line anywhere", "x"]]},
        {"gem": "Earthquake", "base_multiplier": 2.0},
        {"unique": "No Such Unique Anywhere", "add": ["+1 to Strength"]}]}))
    monkeypatch.delenv("PATCH_FILE", raising=False)
    rep, bad = patch_check.validate(str(f))
    assert bad == 2, rep
    assert "FAIL   1" in rep and "ok     2 Earthquake" in rep and "FAIL   3" in rep


def test_patch_unique_changes_text_and_resets(pob):
    """Patch-notes mode: a unique's line changed in PoB's unique database, then put back."""
    raw0 = next(u["raw"] for u in pob.list_uniques() if u["name"].startswith("Leopold's Applause"))
    line = next(l for l in raw0.split("\n") if "-50%" in l)
    r = pob.send("patch_unique", name="Leopold's Applause", replace=[[line, line.replace("-50%", "-30%")]])
    assert r["changed"]
    raw1 = next(u["raw"] for u in pob.list_uniques() if u["name"].startswith("Leopold's Applause"))
    assert "-30%" in raw1 and "-50%" not in raw1
    pob.send("patch_reset")
    assert next(u["raw"] for u in pob.list_uniques() if u["name"].startswith("Leopold's Applause")) == raw0


def test_armour_broken_needs_a_fast_break(pob):
    """auto_config turns on Armour Broken only when the build fully breaks the boss's armour fast enough to keep it
    broken 90% of the time, with the break time in its reason (not for any armour break on hit)."""
    from optimize import MODE_CONFIG
    pob.new()
    pob.set_class("Warrior", None)
    pob.set_level(60)
    pob.add_item("Rarity: NORMAL\nWooden Club\nWooden Club")
    pob.add_skill(["Armour Breaker"])
    pob.set_config(**MODE_CONFIG["bossing"])
    applied = {a["var"]: a["why"] for a in pob.auto_config("bossing")}
    ab = pob.send("armour_break")
    if "conditionEnemyArmourBroken" in applied:
        assert "s, Fully Broken" in applied["conditionEnemyArmourBroken"]
    else:
        assert ab["enemy_armour"] > 0     # a slow break: left off


def test_patch_gem_level_field_and_support_types(pob):
    """Patch-notes mode: a per-level field (crit chance) and a support's required skill types, changed and reset."""
    pob.new()
    pob.set_class("Sorceress", None)
    pob.set_level(60)
    pob.add_item("Rarity: NORMAL\nAshen Staff\nAshen Staff")
    pob.add_skill(["Fireball"])
    c0 = pob.calc(["CritChance"])["CritChance"]
    r = pob.send("patch_gem", skill="Fireball", level={"critChance": 50})
    assert r["changed"] and pob.calc(["CritChance"])["CritChance"] > c0
    r = pob.send("patch_gem", id="SupportIceBitePlayer", require_types=["Damage"])
    assert "supports: Damage" in r["changed"][0]
    pob.send("patch_reset")
    assert abs(pob.calc(["CritChance"])["CritChance"] - c0) < 1e-9


def test_patch_gem_rescale_shift_and_set_stats(pob):
    """Notes' "now X-Y at gem levels A-B" (rescale: ratio interpolated between A and B), "+1 chain at every level"
    (shift) and a per-level stat set at every level; all undone by patch_reset (task 66)."""
    def sets(name):
        g = pob.send("gem_dump", keys=[name])["gems"][name]["sets"]
        return {s["label"]: s["levels"] for s in (g.values() if isinstance(g, dict) else g)}
    before = sets("Earthquake")["Aftershock"]
    a1, a20 = before["1"]["baseMultiplier"], before["20"]["baseMultiplier"]
    pob.send("patch_gem", skill="Earthquake", set="Aftershock", rescale={"baseMultiplier": [1, a1 * 2, 20, a20 * 3]})
    after = sets("Earthquake")
    assert abs(after["Aftershock"]["1"]["baseMultiplier"] - a1 * 2) < 1e-6
    assert abs(after["Aftershock"]["20"]["baseMultiplier"] - a20 * 3) < 1e-6
    rm = sets("Rolling Magma")["Rolling Magma"]["20"]["number_of_chains"]
    pob.send("patch_gem", skill="Rolling Magma", shift={"number_of_chains": 1})
    assert sets("Rolling Magma")["Rolling Magma"]["20"]["number_of_chains"] == rm + 1
    pob.send("patch_gem", skill="Rolling Magma", level={"number_of_chains": 7})
    assert sets("Rolling Magma")["Rolling Magma"]["1"]["number_of_chains"] == 7
    pob.send("patch_reset")
    assert sets("Earthquake")["Aftershock"] == before
    assert sets("Rolling Magma")["Rolling Magma"]["20"]["number_of_chains"] == rm


def test_patch_gem_add_remove_rename_stats(pob):
    """Patch-notes mode: constant stats added, removed and renamed on a gem, then reset."""
    pob.new()
    r = pob.send("patch_gem", skill="Cold Attunement", rename={"non_skill_base_all_damage_%_to_gain_as_cold": "x_renamed"})
    r2 = pob.send("patch_gem", skill="Fireball", add={"base_number_of_projectiles": 2}, remove=["no_such_stat"])
    assert any("+ base_number_of_projectiles" in c for c in r2["changed"])
    pob.send("patch_reset")


def test_patch_node_rewords_a_passive(pob):
    """Patch-notes mode: a notable's line reworded changes the numbers (re-parsed like PoB's load), then put back.
    (Keystones: test_patched_keystone_changes_the_numbers.)"""
    pob.new()
    pob.set_class("Sorceress", None)
    pob.set_level(70)
    pob.add_skill(["Fireball"])
    pob.send("set_custom_mods", text="", nodes=["Forbidden Path"])
    life0 = pob.calc(["Life"])["Life"]
    r = pob.send("patch_node", name="Forbidden Path", replace=[["5% reduced maximum Life", "50% reduced maximum Life"]])
    assert r["changed"]
    pob.send("set_custom_mods", text="", nodes=["Forbidden Path"])
    assert pob.calc(["Life"])["Life"] < life0 * 0.7
    pob.send("patch_reset")
    pob.send("set_custom_mods", text="", nodes=["Forbidden Path"])
    assert pob.calc(["Life"])["Life"] == life0
    pob.send("set_custom_mods", text="")


def test_temporary_minions_not_counted_at_their_limit(pob):
    """Wolf Pack (persistent) counts its pack; Unearth's corpse constructs (temporary) are left at 1."""
    pob.new()
    pob.set_class("Witch", None)
    pob.set_level(90)
    pob.add_skill(["Unearth"], full_dps=True)
    assert not pob.send("sync_minion_counts")["counts"]
    pob.use_full_dps()   # the guide's final pass: counted 30 constructs until 2026-11-24.6
    assert all(s.get("count", 1) <= 1 for s in pob.dps_sources())
    assert max(pob.send("sync_minion_counts", all=True)["counts"].values()) > 1   # Breaker limit scans still can


def test_patch_base_changes_item_numbers(pob):
    """Patch-notes mode: a base item's armour changed in PoB's data (new items use it), then put back."""
    raw = "Rarity: NORMAL\nRusted Cuirass\nRusted Cuirass"

    def armour():
        pob.new()
        pob.set_class("Warrior", None)
        pob.set_level(60)
        pob.add_item(raw)
        return pob.calc(["Armour"])["Armour"]
    a0 = armour()
    r = pob.send("patch_base", name="Rusted Cuirass", armour={"Armour": 450})
    assert r["changed"]
    assert armour() > a0 * 3
    pob.send("patch_reset")
    assert abs(armour() - a0) < 1e-6


def test_auto_config_turns_off_free_purple_flames(pob):
    """auto_config sets Acolyte's Purple Flames to 0 (PoB's own default is 10: a free 1.7x boost). Checked on the
    saved Rapid Shot Acolyte finalist build (tests/data: it takes the notable that uses them)."""
    from pathlib import Path
    from optimize import MODE_CONFIG
    code = (Path(__file__).resolve().parent / "data" / "rapid_shot_acolyte.txt").read_text().strip()
    pob.load_code(code)
    pob.set_config(**MODE_CONFIG["bossing"])
    pob.set_config(purpleFlameStacks=10)
    with_flames = pob.calc(["TotalDPS"])["TotalDPS"]
    pob.auto_config("bossing")
    assert pob.calc(["TotalDPS"])["TotalDPS"] < 0.8 * with_flames


def test_inexorable_critical_uses_time_between_crits(pob):
    """auto_config sets Inexorable Critical's 'seconds since crit' from the build's own crit rate, not PoB's 10 s."""
    from optimize import MODE_CONFIG
    pob.new()
    pob.set_class("Sorceress", None)
    pob.set_level(80)
    pob.add_item("Rarity: NORMAL\nAshen Staff\nAshen Staff")
    pob.add_skill(["Fireball", "Inexorable Critical I"])
    pob.set_config(**MODE_CONFIG["bossing"])
    pob.set_config(SecondsSinceInevitableCrit=10)
    at_cap = pob.calc(["CritChance"])["CritChance"]
    applied = {a["var"]: a["why"] for a in pob.auto_config("bossing")}
    assert pob.calc(["CritChance"])["CritChance"] <= at_cap
    assert "SecondsSinceInevitableCrit" in applied or at_cap == pob.calc(["CritChance"])["CritChance"]


def test_patched_passive_and_unique_show_in_the_text_scan(pob, tmp_path, monkeypatch):
    """The launch-day diff reads patched passives too (the tree file on disk is the unpatched game), and every unique
    that shares a name is read in full, so two scans of one game never differ."""
    import json
    import text_scan
    from pob import PoB
    f = tmp_path / "p.json"
    line = "10% more Damage per Power Charge"
    f.write_text(json.dumps({"patch": "t", "changes": [{"passive": "Ice Storm", "add": [line]},
                                                       {"unique": "Leopold's Applause", "add": [line]}]}))
    key = lambda p: {(x["source"], x["name"], x["line"]) for x in text_scan.collect(p)}
    monkeypatch.delenv("PATCH_FILE", raising=False)
    with PoB() as p:   # a fresh PoB: the shared one may carry other tests' patches (seen 2026-11-26: Mace Strike)
        before = key(p)
    monkeypatch.setenv("PATCH_FILE", str(f))
    with PoB() as p:
        after = key(p)
    assert after - before == {("notable", "Ice Storm", line), ("unique", "Leopold's Applause", line)}
    assert not before - after


def test_patch_lines_the_game_already_has_are_not_added_twice(pob):
    pob.new()
    r = pob.send("patch_node", name="Ice Storm", add=["15% REDUCED Effect of Chill on you"])
    assert r["changed"] and all(c.startswith("already there") for c in r["changed"])
    r = pob.send("patch_unique", name="Leopold's Applause", add=["A new line"])
    assert r["changed"] == ["+ A new line"]
    r = pob.send("patch_unique", name="Leopold's Applause", add=["A new line"])
    assert r["changed"] == ["already there: A new line"]
    pob.send("patch_reset")


def test_patched_keystone_changes_the_numbers(pob):
    """A keystone granted by an item line (PoB's keystone table) uses the patched lines, and the reset undoes it."""
    pob.new()
    pob.set_class("Sorceress", None)
    pob.set_level(70)
    pob.send("set_custom_mods", text="Pain Attunement")
    life0 = pob.calc(["Life"])["Life"]
    pob.send("patch_node", name="Pain Attunement", add=["50% more maximum Life"])
    pob.send("set_custom_mods", text="Pain Attunement")
    assert pob.calc(["Life"])["Life"] > life0 * 1.4
    pob.send("patch_reset")
    pob.send("set_custom_mods", text="Pain Attunement")
    assert pob.calc(["Life"])["Life"] == life0
    pob.send("set_custom_mods", text="")


def test_mapping_culls_at_the_rare_threshold(pob):
    """Mapping (normal monster) counts Culling Strike at 10%, not PoB's normal 35% (x1.54): Deathblow was worn in 8 of 9
    Act 3-4 sweep builds for it (2026-11-27). Bosses keep the unique threshold (5%)."""
    raw = "Rarity: UNIQUE\nDeathblow\nDoubled Gauntlets\nCulling Strike"
    for boss, cull in [("None", 10), ("Pinnacle", 5)]:
        pob.new()
        pob.set_class("Sorceress", None)
        pob.set_level(40)
        pob.add_skill(["Spark"])
        pob.set_config(enemyIsBoss=boss)
        pob.add_item(raw)
        assert pob.calc(["CullPercent"])["CullPercent"] == cull


def test_gems_with_a_comma_paste(pob):
    """The Disciple of Varashta's djinns have a comma in their names, which PoB's paste pattern can't read: add_skill
    and try_skill failed with "no gems recognised" (sweep 2026-11-27). runner.pasteGroup pastes them with a colon."""
    pob.new()
    pob.set_class("Sorceress", None)
    pob.set_level(80)
    g = pob.add_skill(["Kelari, the Tainted Sands"])["group"]
    pob.try_skill(g, ["Navira, the Last Mirage"], ["TotalDPS"])
    gems = {grp["group"]: grp["gems"] for grp in pob.send("groups")["groups"]}
    assert gems[g][0] == "Navira, the Last Mirage"
    g2 = pob.add_skill(["Ruzhan, the Blazing Sword"])["group"]
    assert pob.send("groups")["groups"][g2 - 1]["gems"][0] == "Ruzhan, the Blazing Sword"


def test_gems_with_a_hyphen_paste(pob):
    """1.0's "Future-Past" has a hyphen, which PoB's paste pattern can't read either: the Stampede Invoker guide died
    on try_skill after 55 min (prov10, 12-12). runner.pasteGroup pastes it with a colon. Skips on data without it."""
    pob.new()
    pob.set_class("Monk", None)
    pob.set_level(80)
    g = pob.add_skill(["Falling Thunder"])["group"]
    try:
        pob.try_skill(g, ["Future-Past"], ["TotalDPS"])
    except Exception as e:  # noqa: BLE001
        if "no gems recognised" in str(e) and not pob.send("has_gem", name="Future-Past").get("found"):
            pytest.skip("this PoB has no Future-Past")
        raise
    gems = {grp["group"]: grp["gems"] for grp in pob.send("groups")["groups"]}
    assert gems[g][0] == "Future-Past"


def test_gems_with_a_comma_are_level_capped(pob):
    """The djinn gems skipped the character-level cap: capGemLevels ran while the pasted gem (colon name) had no
    gem data yet, so a level 72 Disciple kept Kelari at level 20, which needs level 90 (Saturday sweep 2026-11-28)."""
    pob.new()
    pob.set_class("Sorceress", None)
    pob.set_level(72)
    g = pob.add_skill(["Kelari, the Tainted Sands"])["group"]
    for lv in pob.send("groups")["groups"][g - 1]["levels"]:
        assert lv["req"] <= 72, lv


def test_patch_misc_changes_bleed_base_then_resets(pob):
    """Patch-notes mode (1.0: "base Magnitude of Bleeding ... 30% ... (previously 15%)"): a game constant in data.misc
    is changed, the bleed numbers follow, and patch_reset puts it back."""
    from conftest import SPEAR
    pob.new()
    pob.set_class("Huntress", "Amazon")
    pob.set_level(90)
    pob.add_item(SPEAR)
    g = pob.add_skill(["Rake"])["group"]
    before = pob.try_skill(g, ["Rake"], ["BleedDPS"])["output"]["BleedDPS"]
    assert before > 0
    try:
        r, x = pob.send("patch_misc", values={"BleedPercentBase": 0.30}), 2      # 0.5 data: 15% -> 30%
    except PoBError as e:                                                        # 1.0 data: already 30%
        assert "nothing changed" in str(e)
        r, x = pob.send("patch_misc", values={"BleedPercentBase": 0.60}), 2
    assert r["changed"]
    after = pob.try_skill(g, ["Rake"], ["BleedDPS"])["output"]["BleedDPS"]
    pob.send("patch_reset")
    assert after == pytest.approx(before * x, rel=0.01)
    assert pob.try_skill(g, ["Rake"], ["BleedDPS"])["output"]["BleedDPS"] == pytest.approx(before)


def test_every_unique_shows_its_stats(pob):
    """Kyle 2026-12-11: no guide item without stats. Old guides (before 2026-11-18) showed uniques like Mageblood with
    no lines at all. Every unique PoB lists must come out of gear.unique_lines with at least one line to show."""
    import gear
    empty = []
    for u in pob.list_uniques():
        mods, _ = gear.unique_lines(pob, u["raw"])
        if not [m for m in mods if m.strip()]:
            empty.append(u["name"])
    assert not empty, f"uniques with no lines to show: {empty[:20]}"


def test_bloodmoon_one_impact_per_moon(pob):
    """Arohongui's Bloodmoon: one moon at a time, launched after its duration; recasts only grow it. PoB priced every
    cast as an impact (967 vs 293 DPS naked, level 70, PoB dev 591a6aab). runner caps the hit rate at 1 / duration."""
    pob.new()
    pob.set_class("Witch", None)
    pob.set_level(70)
    if "Arohongui's Bloodmoon" not in {s["name"] for s in pob.send("skill_catalog")["skills"]}:
        pytest.skip("this PoB has no Arohongui's Bloodmoon")
    pob.add_skill(["Arohongui's Bloodmoon"])
    o = pob.calc(["TotalDPS", "HitSpeed", "Speed", "Duration", "AverageHit"])
    assert o["Duration"] > 0 and abs(o["HitSpeed"] - 1 / o["Duration"]) < 1e-6
    assert o["HitSpeed"] < o["Speed"]
    # Duration cut below the cast time: one impact per cast (PoB's own rate), never more (factory Blood Mage
    # 2026-12-12: Compressed Duration gave a 0.132 s moon priced 7.6 impacts/s at 2.1 casts/s).
    pob.send("set_custom_mods", text="95% reduced Skill Effect Duration")
    o2 = pob.calc(["HitSpeed", "Speed", "Duration"])
    pob.send("set_custom_mods", text="")
    assert o2["Duration"] < 1 / o2["Speed"]
    assert not o2.get("HitSpeed") or o2["HitSpeed"] <= o2["Speed"] + 1e-6


def test_channel_end_duration_use_time_alias(pob):
    """1.0 data names the stat channel_end_duration_as_%_of_use_time; PoB maps only ..._of_attack_time, so Perfect
    Strike's hit time (0.35 x attack time in the data) fell back to 1 x. runner maps the new name too."""
    pob.new()
    pob.set_class("Warrior", None)
    pob.set_level(70)
    pob.add_item("Rarity: NORMAL\nWooden Club\nWooden Club")
    if "Perfect Strike" not in {s["name"] for s in pob.send("skill_catalog")["skills"]}:
        pytest.skip("this PoB has no Perfect Strike")
    pob.add_skill(["Perfect Strike"])
    o = pob.calc(["HitTime", "Time"])
    assert o.get("Time") and o.get("HitTime")
    assert abs(o["HitTime"] / o["Time"] - 0.35) < 0.01


def test_plasma_blast_added_attack_time(pob):
    """Plasma Blast's charge: the in-game tooltip (Kyle 2026-12-14) says "Added Attack Time: +2.00s"; PoB's 1.0 data
    leaves it out and fired it at plain crossbow speed. runner adds 2 s to the base attack time."""
    pob.new()
    pob.set_class("Mercenary", None)
    pob.set_level(70)
    if "Plasma Blast" not in {s["name"] for s in pob.send("skill_catalog")["skills"]}:
        pytest.skip("this PoB has no Plasma Blast")
    pob.add_item("Rarity: NORMAL\nMakeshift Crossbow\nMakeshift Crossbow")
    pob.add_skill(["Plasma Blast"])
    o = pob.calc(["Speed", "Time", "TotalDPS"])
    # naked level 70, Makeshift Crossbow: 3.425 s with ONE 2 s charge (PoB 0.26.0 native, or runner's patch on older
    # PoB); 5.425 s was the double count (runner's patch on top of PoB's own additionalAttackTime, 12-14 to 12-16)
    assert o["Speed"] > 0 and 2.0 <= 1 / o["Speed"] < 4.0


def test_crossbow_builds_count_as_moving(pob):
    """Kyle 2026-12-14: bow / crossbow builds are treated as always moving (auto_config sets conditionMoving)."""
    pob.new()
    pob.set_class("Mercenary", None)
    pob.set_level(70)
    pob.add_item("Rarity: NORMAL\nMakeshift Crossbow\nMakeshift Crossbow")
    pob.add_skill(["Galvanic Rounds"])
    assert "conditionMoving" in {a["var"] for a in pob.auto_config("bossing")}
    pob.new()
    pob.set_class("Warrior", None)
    pob.set_level(70)
    pob.add_item("Rarity: NORMAL\nWooden Club\nWooden Club")
    pob.add_skill(["Boneshatter"])
    assert "conditionMoving" not in {a["var"] for a in pob.auto_config("bossing")}


def test_shockburst_pulse_needs_a_shock_opener(pob):
    """Kyle 2026-12-14: 1.0 Shockburst Shards never shocks; its Pulse (stat set 2) goes off only on shocked enemies.
    partners.apply_gated_sets counts it only when a Galvanic Rounds group opens; set_part reaches the bolts' parts."""
    from partners import apply_gated_sets
    pob.new()
    pob.set_class("Mercenary", None)
    pob.set_level(70)
    if "Shockburst Shards" not in {s["name"] for s in pob.send("skill_catalog")["skills"]}:
        pytest.skip("this PoB has no Shockburst Shards")
    pob.add_item("Rarity: NORMAL\nMakeshift Crossbow\nMakeshift Crossbow")
    g = pob.add_skill(["Shockburst Shards"])["group"]
    assert "Pulse" in (pob.send("set_part", group=g, part=1).get("parts") or [])
    out = pob.calc(["TotalDPS", "Speed"])
    assert apply_gated_sets(pob, "Shockburst Shards", g, out, ["TotalDPS"])[1] is None   # no opener: bolts only
    pob.add_skill(["Galvanic Rounds"], main=False)
    pob.send("set_main", group=g)
    pob.send("set_custom_mods", text="Adds 20000 to 40000 Lightning Damage to Attacks")   # naked level 70 hits too weakly to shock
    out = pob.calc(["TotalDPS", "Speed"])
    scaled, note = apply_gated_sets(pob, "Shockburst Shards", g, out, ["TotalDPS"])
    assert note and note["setup"] == "Galvanic Rounds" and note["pulse"] > 0
    assert scaled["TotalDPS"] > out["TotalDPS"]
    assert not (pob.send("get_config", keys=["conditionEnemyShocked"])["values"].get("conditionEnemyShocked"))
    pob.send("set_custom_mods", text="")
