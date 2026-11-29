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
