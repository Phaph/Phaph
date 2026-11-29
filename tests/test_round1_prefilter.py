"""Round 1 prefilter (task 59): no-support scores for all, the full support search only for the best options."""
from concurrent.futures import ThreadPoolExecutor

import generate
from generate import Candidate


def _fake(calls):
    def evaluate(c, stage, req, tree, supports=None):
        calls.append((c.skill, supports))
        n = int(c.skill[1:]) + 1
        c.score = n * (10 if supports is None else 1)    # the full search scores higher than the no-support one
        c.boss = 1000 - n if n <= 5 else 0               # 5 boss specialists, low on the all-round score
        return c
    return evaluate


def _run(monkeypatch, n, req=None):
    calls = []
    monkeypatch.setattr(generate, "evaluate", _fake(calls))
    cands = [Candidate(f"s{i}", "Staff", None, None, "Witch") for i in range(n)]
    with ThreadPoolExecutor(2) as pool:
        out = generate._round1(req or {}, pool, None, cands, lambda c, r: c, lambda *a: None)
    return out, calls


def test_small_prompt_gets_the_full_search(monkeypatch):
    out, calls = _run(monkeypatch, 30)
    assert len(out) == 30 and all(s is None for _, s in calls)


def test_big_prompt_full_search_for_the_best_and_role_picks(monkeypatch):
    out, calls = _run(monkeypatch, 200)
    full = {k for k, s in calls if s is None}
    assert len([1 for _, s in calls if s is not None]) == 200
    assert {f"s{i}" for i in range(150, 200)} <= full          # best 25% (50) by the no-support score
    assert {f"s{i}" for i in range(5)} <= full                 # boss specialists too
    assert len(out) == 200 and len({c.skill for c in out}) == 200
    best = max(out, key=lambda c: c.score)
    assert best.skill == "s199" and best.score == 2000


def test_ailment_theme_keeps_its_support():
    assert generate.base_supports({"ailment": "bleed"})["candidates"][2] == "Bleed III"
    assert generate.base_supports({})["candidates"] == ["__none__"]
