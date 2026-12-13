"""Lodestone -> Whetstone handoff (task 82): the guide's Uber stage is exactly the one Lodestone built and tested."""
import dataclasses


def _stage(**kw):
    from guide import SlotPlan, StageGuide
    base = {f.name: None for f in dataclasses.fields(StageGuide) if f.default is dataclasses.MISSING
            and f.default_factory is dataclasses.MISSING}
    base.update(stage="end", name="Uber Endgame", level=95, supports=["Brutality"], notables=[], gear=[], stats={},
                dps=1234.0, code="eNrX")
    base.update(kw)
    g = StageGuide(**base)
    g.gear = [SlotPlan("Belt", "Utility Belt", [], "raw", "Mageblood", mods=["Legacy of Gold"])]
    g.boss_dps = 98765.0
    return g


def test_stage_round_trips_through_json():
    from guide import SlotPlan, stage_from_dict
    g = _stage()
    back = stage_from_dict(dataclasses.asdict(g))
    assert dataclasses.asdict(back) == dataclasses.asdict(g)
    assert isinstance(back.gear[0], SlotPlan) and back.gear[0].mods == ["Legacy of Gold"]


def test_run_guide_uses_the_handed_off_stage(monkeypatch):
    import api.app as A
    import guide
    built = []
    monkeypatch.delenv("LEVELING", raising=False)
    monkeypatch.setattr(guide, "build_stage", lambda spec, k, log=None, progress=None: built.append(k) or _stage(stage=k, dps=1.0))
    monkeypatch.setattr(A.writeup, "enabled", lambda: False)
    spec = {"class": "Monk", "ascendancy": "Invoker", "skill": "Tempest Flurry", "weapon_type": "Staff"}
    out = A.run_guide({"spec": spec, "stages": ["mid", "end"], "end_stage": dataclasses.asdict(_stage()),
                       "source": "Lodestone"})
    end = next(s for s in out["stages"] if s["stage"] == "end")
    assert built == ["mid"]                       # the Uber stage was not built again
    assert end["dps"] == 1234.0 and end["boss_dps"] == 98765.0 and end["code"] == "eNrX"
    assert any(n.startswith("Uber Endgame from Lodestone") for n in end["notes"])


def test_zero_support_stage_is_not_handed_off():
    """12-13: pre-2026-12-12.10 factory rows can have 0 supports on the main skill (skill-slot bug): never hand off."""
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine" / "tools"))
    from handoff import unusable
    assert unusable(dataclasses.asdict(_stage())) is None
    assert "0 supports" in unusable(dataclasses.asdict(_stage(supports=[])))
    assert unusable(None) == "no saved stage"
