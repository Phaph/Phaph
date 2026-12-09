"""weapon_finalists: an any-weapon attack is built once, on the first weapon type that shortlists it (finalists51
queued Fragments Of The Past and Voltaic Barrier on 5 weapon types); skills tied to a few weapons keep one per weapon."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "engine" / "tools"))

import weapon_finalists as wf  # noqa: E402

SK = {"Fragments Of The Past": ["Bow", "Claw", "Crossbow", "Dagger", "Flail", "None", "One Hand Axe", "One Hand Mace",
                                "One Hand Sword", "Spear", "Staff", "Two Hand Axe", "Two Hand Mace", "Two Hand Sword"],
      "Earthquake": ["One Hand Mace", "Two Hand Mace"], "Bonestorm": []}


def test_any_weapon_attack_is_built_once():
    done = {"Dagger": {"search": [{"skill": "Fragments Of The Past"}]}}
    assert wf.built_on("Fragments Of The Past", "One Hand Sword", done, SK) == "Dagger"
    assert wf.built_on("Fragments Of The Past", "Dagger", done, SK) is None   # the first weapon builds it


def test_weapon_skills_and_spells_keep_one_build_per_weapon():
    done = {"One Hand Mace": {"search": [{"skill": "Earthquake"}]}, "Staff": {"search": [{"skill": "Bonestorm"}]}}
    assert wf.built_on("Earthquake", "Two Hand Mace", done, SK) is None
    assert wf.built_on("Bonestorm", "Wand", done, SK) is None


def test_report_lists_what_was_not_built_again():
    d = {"weapons": {"Dagger": {"finalists": {}}, "Two Hand Axe": {"finalists": {}, "same_as": {"Voltaic Barrier | Invoker": "Dagger"}}}}
    assert "Voltaic Barrier | Invoker on Two Hand Axe (see Dagger)" in wf.report(d)


def test_pick_rows_skips_a_helper_skills_duplicate():
    """Task 75 (A): finalists_1_0 spent Staff's second build on Snap, whose damage was 100% Bonestorm."""
    ranked = [{"skill": "Bonestorm", "weapon_type": "Staff", "top_source": "Bonestorm", "own_share": 1.0},
              {"skill": "Snap", "weapon_type": "Staff", "top_source": "Bonestorm", "own_share": 0.0},
              {"skill": "Flameblast", "weapon_type": "Staff", "top_source": "Flameblast", "own_share": 0.9},
              {"skill": "Comet", "weapon_type": "Staff"}]
    assert [r["skill"] for r in wf.pick_rows(ranked, "Staff", 2)] == ["Bonestorm", "Flameblast"]
    # rows without source info (older engines) are kept as before
    assert [r["skill"] for r in wf.pick_rows(ranked[3:] + ranked[:1], "Staff", 2)] == ["Comet", "Bonestorm"]


def test_duplicate_of_spots_a_finalist_that_is_another_finalists_build():
    snap = {"boss_sources": [{"name": "Bonestorm", "share": 1.0}]}
    assert wf.duplicate_of("Snap | Infernalist", snap, {"Bonestorm", "Snap"}) == "Bonestorm"
    # its damage is a skill that isn't another finalist: kept (reported with 'check what deals it' as before)
    assert wf.duplicate_of("Snap | Infernalist", snap, {"Snap", "Flameblast"}) is None
    own = {"boss_sources": [{"name": "Flameblast", "share": 0.3}, {"name": "Best Ignite", "share": 0.6},
                            {"name": "Bonestorm", "share": 0.1}]}
    assert wf.duplicate_of("Flameblast | Infernalist", own, {"Bonestorm", "Flameblast"}) is None
    assert wf.duplicate_of("X | Y", {}, {"X"}) is None


def test_without_above_drops_higher_picked_skills():
    ranked = [{"skill": "Bonestorm"}, {"skill": "Snap"}, {"skill": "Bonestorm"}, {"skill": "Flameblast"}]
    rows = [ranked[0], ranked[1], ranked[3]]
    assert [r["skill"] for r in wf.without_above({"ranked": ranked}, rows, 0)["ranked"]] == \
        ["Bonestorm", "Snap", "Bonestorm", "Flameblast"]
    assert [r["skill"] for r in wf.without_above({"ranked": ranked}, rows, 2)["ranked"]] == ["Flameblast"]
