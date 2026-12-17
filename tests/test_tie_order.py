"""Uber Endgame is built under both tie orders and the better kept (2026-12-17: tie order alone moved the Flameblast
Gemling Uber build 419,490 <-> 3,950,107 boss DPS). Stubbed stage builds: no PoB needed."""
import guide
from guide import StageGuide


def _g(boss, ehp):
    return StageGuide(stage="end", name="Uber Endgame", level=95, supports=[], notables=[], gear=[],
                      stats={"TotalEHP": ehp}, dps=boss, code="", boss_dps=boss)


def _run(monkeypatch, sorted_g, reversed_g, stage="end", spec=None):
    seen = []

    def fake(spec, key, log, progress):
        seen.append(spec.get("_tie_reverse"))
        return reversed_g if spec.get("_tie_reverse") else sorted_g
    monkeypatch.setattr(guide, "_build_stage", fake)
    monkeypatch.setattr(guide, "UBER_TIE_STARTS", 2)
    return guide.build_stage(spec or {"skill": "X"}, stage), seen


def test_keeps_the_better_order(monkeypatch):
    bad, good = _g(419_490, 30_956), _g(3_950_107, 54_744)
    assert _run(monkeypatch, bad, good)[0] is good
    assert _run(monkeypatch, good, bad)[0] is good


def test_damage_gain_does_not_buy_a_big_toughness_loss(monkeypatch):
    tough, glass = _g(1_000_000, 50_000), _g(1_050_000, 20_000)   # +5% damage for -60% EHP
    assert _run(monkeypatch, tough, glass)[0] is tough


def test_only_uber_and_not_light(monkeypatch):
    g = _g(1, 1)
    assert sorted(_run(monkeypatch, g, g)[1], key=str) == [False, True]
    assert _run(monkeypatch, g, g, stage="mid")[1] == [None]
    assert _run(monkeypatch, g, g, spec={"skill": "X", "_light": True})[1] == [None]
    assert _run(monkeypatch, g, g, spec={"skill": "X", "_tie_reverse": True})[1] == [True]
