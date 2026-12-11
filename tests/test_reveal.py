"""Provisional 1.0 gems (data/reveal_1_0/gems.json): off unless REVEAL_GEMS=1, and a clean clone when on."""
import json

import pytest

from pob import REVEAL_FILE, PoB, apply_reveal_gems


def test_off_by_default(pob, monkeypatch):
    monkeypatch.delenv("REVEAL_GEMS", raising=False)
    assert pob.revealed == [] and apply_reveal_gems(pob) == []
    names = {s["name"] for s in pob.send("skill_catalog")["skills"]}
    if "Cyclone" in names:
        pytest.skip("PoB has the real 1.0 gems: nothing to reveal")
    assert "Ethereal Knives" not in names


def test_reveal_gems_clone_numbers(monkeypatch):
    monkeypatch.setenv("REVEAL_GEMS", "1")
    spec = {g["name"]: g for g in json.loads(REVEAL_FILE.read_text())["gems"]}
    with PoB() as p:
        if not p.revealed and "Cyclone" in {s["name"] for s in p.send("skill_catalog")["skills"]}:
            pytest.skip("PoB has the real 1.0 gems: every provisional gem steps aside (test_real_gem_wins)")
        assert "Cyclone" in p.revealed and "Slicing Winds" not in p.revealed   # skip / no number: left out
        cat = {s["name"]: s for s in p.send("skill_catalog")["skills"]}
        assert sorted(cat["Ethereal Knives"]["weapons"]) == ["Dagger"]
        # The tooltip's number is PoB's multiplier at that gem level; a second add of the same gem is refused.
        d = p.send("gem_dump", keys=["Perforate", "Viper Strike"])["gems"]
        assert abs(d["Perforate"]["base_multiplier"][1] - 1.40) < 1e-9          # level 20 tooltip: 140%
        assert d["Perforate"]["attack_speed"][1] == 30                          # 130% of base
        c = d["Viper Strike"]["constant"]
        assert (c[0] if isinstance(c, list) else c["1"])["base_chance_to_poison_on_hit_%"] == 100
        try:
            p.send("reveal_gem", **{k: spec["Cyclone"][k] for k in ("name", "template", "level", "mult")})
            raise AssertionError("second add accepted")
        except Exception as e:  # noqa: BLE001
            assert "already added" in str(e)


def test_real_gem_wins(pob):
    """A provisional gem named like one PoB already has (PoB 1.0 data) steps aside."""
    r = pob.send("reveal_gem", name="Boneshatter", template="Boneshatter", level=20, mult=9.99)
    assert "skipped" in r
    d = pob.send("gem_dump", keys=["Boneshatter"])["gems"]["Boneshatter"]
    assert abs(d["base_multiplier"][1] - 3.12) < 1e-9
