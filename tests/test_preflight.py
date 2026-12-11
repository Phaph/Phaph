"""Every name and stat the engine relies on exists in the installed PoB (engine/tools/preflight.py).
Fails after a PoB update (e.g. 1.0) that renames an ailment support, skill tag, weapon type or output stat."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "engine" / "tools"))

import preflight  # noqa: E402


def test_game_data_preflight(pob):
    errors, _warns = preflight.check(preflight.load_game(pob))
    assert errors == []


def test_tree_and_class_warnings_flag_1_0_renames():
    """A new class with no weapon rule, a removed ascendancy / weapon type / keystone each give a warning."""
    rules = {"classes": {"Warrior": {"intended": ["Two Hand Mace"]}, "Monk": {"intended": ["Quarterstaff"]},
                         "Witch": {"intended": ["Wand", "Old Wand"]}},
             "ascendancies": {"Gone One": {"extra": ["Sceptre"]}}}
    game = {"classes": {"Warrior": {"Titan"}, "Monk": {"Invoker"}, "Witch": {"Lich"}, "Shadow": {"Assassin"}},
            "bases": {"a": {"type": "Two Hand Mace"}, "b": {"type": "Wand"}, "c": {"type": "Sceptre"}},
            "keystones": {"Chaos Inoculation"}}
    warns = " | ".join(preflight.tree_and_class_warnings(game, rules))
    assert "no weapon rule for Shadow" in warns
    assert "ascendancies PoB doesn't have: Gone One" in warns
    assert "weapon types PoB doesn't have: Old Wand" in warns   # Quarterstaff is ours (PoB: Warstaff), not flagged
    assert "Mind Over Matter" in warns and "Chaos Inoculation" not in warns.split("doesn't have:")[1].split("(")[0]


def test_tree_and_class_warnings_quiet_when_all_names_exist():
    rules = {"classes": {"Monk": {"intended": ["Quarterstaff"], "close": ["Dagger"]}}, "ascendancies": {}}
    keystones = set(preflight.prompt.KEYSTONE_ALIASES.values()) | set(preflight.prompt.KEYSTONE_GOALS)
    game = {"classes": {"Monk": {"Invoker"}}, "bases": {"d": {"type": "Dagger"}}, "keystones": keystones}
    assert preflight.tree_and_class_warnings(game, rules) == []


def test_asc_parse_warns_on_mostly_unparsed_ascendancies():
    w = preflight.asc_parse_warnings({"Assassin": {"lines": 24, "parsed": 9}, "Invoker": {"lines": 27, "parsed": 27}})
    assert len(w) == 1 and "Assassin 9/24" in w[0] and "Invoker" not in w[0]
    assert preflight.asc_parse_warnings({"Invoker": {"lines": 27, "parsed": 27}}) == []
