"""Launch-day damage diff (condition_scan.diff): number changes the wording diff can't see."""
import condition_scan


def _scan(code, **dps):
    return {"code": code, "skills": {n: {"dps": v, "error": None, "gains": {}} for n, v in dps.items()}}


def test_moves_new_and_gone_skills_are_listed():
    out = condition_scan.diff(_scan("x", Arc=100, Comet=100, Spark=100), _scan("x", Arc=120, Comet=102, Rend=50))
    assert "WARNING" not in out
    assert "1 of 2 skills moved" in out and "+20%" in out and "Comet" not in out
    assert "New (or worked only now): Rend" in out and "Gone (or broken now): Spark" in out


def test_different_or_unknown_engine_code_is_called_out():
    assert "WARNING" in condition_scan.diff(_scan("x", Arc=100), _scan("y", Arc=100))
    assert "WARNING" in condition_scan.diff(_scan(None, Arc=100), _scan(None, Arc=100))


def test_grade_sorts_each_skill_by_how_our_patch_moved_it_against_pobs():
    before = _scan("x", Arc=100, Comet=100, Spark=100, Rend=100, Snipe=100, Volcano=100, Pounce=100)
    ours = _scan("x", Arc=150, Comet=130, Spark=100, Rend=80, Snipe=120, Volcano=101, Pounce=100)
    pobs = _scan("x", Arc=151, Comet=110, Spark=70, Rend=100, Snipe=90, Volcano=102)
    out = condition_scan.grade(before, ours, pobs)
    assert "WARNING" not in out
    assert "match 1, right way 1, wrong way 1, missed 1, false 1" in out
    assert "1 unmoved in both" in out and "Not in all three (error / 0 dps somewhere): Pounce" in out
    assert "match      " in out and "Arc" in out
