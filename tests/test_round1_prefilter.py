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


def test_class_weapons_get_their_own_cut(monkeypatch):
    """The class-weapon rule keeps only some weapons after round 1: their best options get the full search too, even
    when other weapons fill the overall top (A/B 2026-11-29: "Deadeye build" had one bow in the top 62)."""
    calls = []
    monkeypatch.setattr(generate, "evaluate", _fake(calls))
    cands = [Candidate(f"s{i}", "Bow" if i < 60 else "Staff", None, None, "Ranger") for i in range(200)]
    with ThreadPoolExecutor(2) as pool:
        generate._round1({}, pool, None, cands, lambda c, r: c, lambda *a: None, allowed=lambda c: c.weapon_type == "Bow")
    full = {k for k, s in calls if s is None}
    assert {f"s{i}" for i in range(10, 60)} <= full     # the best 50 bows
    assert not any(cands[int(k[1:])].weapon_type == "Staff" for k in full)   # only the class's weapons (2026-12-09)


def test_crashed_pob_gets_one_retry(monkeypatch):
    """A PoB crash mid-build is retried once on a fresh process (2026-11-29: a crash under load dropped an option);
    a second crash keeps the error, so a build that always crashes costs only one extra try."""
    tries = []

    def once(c, stage, req, tree, supports):
        tries.append(c.skill)
        if c.skill == "always" or len(tries) == 1:
            c.error = generate.CRASHED
        else:
            c.score = 5.0
        return c
    monkeypatch.setattr(generate, "_evaluate_once", once)
    c = generate.evaluate(Candidate("flaky", "Staff", None, None, "Witch"), None, {}, False)
    assert c.error is None and c.score == 5.0 and tries == ["flaky", "flaky"]
    c = generate.evaluate(Candidate("always", "Staff", None, None, "Witch"), None, {}, False)
    assert c.error == generate.CRASHED and tries.count("always") == 2


def test_full_pass_reuses_the_prefilter_gear(monkeypatch):
    """Task 70: gear is crafted before supports with the same inputs in both passes, so the full pass equips the
    prefilter's gear instead of crafting it again; options without saved gear still craft their own."""
    seen = {}

    def evaluate(c, stage, req, tree, supports=None):
        n = int(c.skill[1:]) + 1
        if supports is not None:
            c._gear = [("Weapon 1", f"gear of {c.skill}")]
            c.score = n
        else:
            seen[c.skill] = getattr(c, "_gear", None)
            c.score = n * 10
        return c
    monkeypatch.setattr(generate, "evaluate", evaluate)
    cands = [Candidate(f"s{i}", "Staff", None, None, "Witch") for i in range(200)]
    with ThreadPoolExecutor(2) as pool:
        generate._round1({}, pool, None, cands, lambda c, r: c, lambda *a: None)
    assert seen and all(g == [("Weapon 1", f"gear of {k}")] for k, g in seen.items())
    assert "_gear" not in generate.asdict(cands[0])


def test_prefilter_shares_gear_by_key_and_full_pass_crafts_its_own(monkeypatch):
    """Task 71: in the prefilter, options with the same gear_key equip their leader's gear instead of crafting; in the
    full pass a borrower crafts its own, and a leader re-uses its own (task 70)."""
    crafted, full_gear = [], {}

    def evaluate(c, stage, req, tree, supports=None):
        n = int(c.skill[1:]) + 1
        if supports is not None:
            if not getattr(c, "_gear", None):
                crafted.append(c.skill)
                c._gear = [("Weapon 1", f"gear of {c.skill}")]
            c.score = n
        else:
            full_gear[c.skill] = getattr(c, "_gear", None)
            c.score = n * 10
        return c
    monkeypatch.setattr(generate, "evaluate", evaluate)
    cands = [Candidate(f"s{i}", "Staff", None, None, "Witch") for i in range(200)]
    for i, c in enumerate(cands):
        c._gkey = ("k", i % 10)          # 10 groups of 20; leaders are s0..s9
    with ThreadPoolExecutor(2) as pool:
        out = generate._round1({}, pool, None, cands, lambda c, r: c, lambda *a: None)
    assert sorted(crafted) == sorted(f"s{i}" for i in range(10))
    assert cands[150]._gear == [("Weapon 1", "gear of s0")]      # borrowed from its leader in the prefilter
    assert full_gear["s150"] is None                            # so the full pass crafts its own
    assert len(out) == 200
