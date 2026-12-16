"""Support gem optimiser: beam search over support gems for one skill, scored by PoB."""
from __future__ import annotations

import re

import time
from dataclasses import dataclass, field

from pob import PoB

METRICS = {
    "hit": "TotalDPS",       # hit DPS only
    "total": "total",        # hits plus ailments and DoTs
    "combined": "CombinedDPS",  # PoB's combined number (skips DoT for some skills, e.g. Rake)
}


METRICS["mapping"] = "mapping"   # clear score: hit-weighted DPS x sqrt(area) x sqrt(projectiles)
CLEAR_FIELDS = ["AreaOfEffectMod", "ProjectileCount"]
DPS_FIELDS = ["TotalDPS", "TotalDotDPS", "MinionDPS", "MinionDotDPS", "FullDPS", "FullDotDPS", "BleedDPS",
              "PoisonDPS", "IgniteDPS", "MinionBleedDPS", "MinionPoisonDPS", "MinionIgniteDPS"]

# PoB config for each mode. Bossing is PoB's default (pinnacle boss).
MODE_CONFIG = {
    "bossing": {"enemyIsBoss": "Pinnacle"},
    "mapping": {"enemyIsBoss": "None"},
}


# The guard against impossible numbers. When Path of Building's maths breaks (something divides by zero or grows
# without limit) a skill comes back infinite, not a number, or stuck at 2,147,483,647, the most a 32-bit counter
# holds; poe.ninja's "2 billion DPS" builds are this. No real build is near it, so such a number scores zero and
# can never win a search.
IMPOSSIBLE_DPS = 2.0e9
# One support gem multiplying damage by more than this is a calculation error, not a real interaction.
IMPOSSIBLE_SUPPORT_GAIN = 1000


def impossible(x) -> bool:
    try:
        x = float(x)
    except (TypeError, ValueError):
        return True
    return x != x or x in (float("inf"), float("-inf")) or abs(x) >= IMPOSSIBLE_DPS


def _sane(v: float) -> float:
    return 0.0 if impossible(v) else v


def broken_numbers(out: dict) -> list[str]:
    """The damage fields in a PoB output that are impossible (see IMPOSSIBLE_DPS)."""
    return [k for k, v in out.items() if ("DPS" in k or k.endswith("Dot")) and isinstance(v, (int, float)) and impossible(v)]


def total_dps(out: dict) -> float:
    """All damage the build deals per second. PoB's Full DPS when available (every included
    skill, minion counts, damage over time); otherwise the main skill's hit + DoT + minion."""
    if out.get("FullDPS", 0) > 0:
        return _sane(out["FullDPS"])
    return _sane(out.get("TotalDPS", 0) + out.get("TotalDotDPS", 0)
                 + out.get("MinionDPS", 0) + out.get("MinionDotDPS", 0))


def clear_score(out: dict) -> float:
    """Rough map clear value. PoB has no clear speed stat, so: hits count fully, damage over
    time half (it ramps up), and bigger area / more projectiles reach more of the pack."""
    if out.get("FullDPS", 0) > 0:
        dps = out["FullDPS"] - 0.5 * out.get("FullDotDPS", 0)
    else:
        dps = (out.get("TotalDPS", 0) + 0.5 * out.get("TotalDotDPS", 0)
               + out.get("MinionDPS", 0) + 0.5 * out.get("MinionDotDPS", 0))
    area = max(out.get("AreaOfEffectMod", 1) or 1, 0.1)
    projectiles = max(out.get("ProjectileCount", 1) or 1, 1)
    return _sane(dps * area ** 0.5 * projectiles ** 0.5)


AILMENT_FIELD = {"bleed": "BleedDPS", "poison": "PoisonDPS", "ignite": "IgniteDPS"}
# The same ailments dealt by minions: PoB keeps minion damage in its own output (runner.lua exposes it as Minion*).
MINION_AILMENT_FIELDS = ["Minion" + f for f in AILMENT_FIELD.values()]


def ailment_dps(out: dict, ailment: str) -> float:
    """An ailment's damage per second from the player and their minions together."""
    f = AILMENT_FIELD[ailment]
    return (out.get(f, 0) or 0) + (out.get("Minion" + f, 0) or 0)


def hit_dps(out: dict) -> float:
    """Hit damage per second from the player and their minions."""
    return (out.get("TotalDPS", 0) or 0) + (out.get("MinionDPS", 0) or 0)


AILMENT_TARGET = 0.4   # an ailment build gets at least this share of its damage from the ailment (themes.py)


def ailment_score(out: dict, ailment: str) -> float:
    """An ailment build's score: the ailment counts fully, hits a quarter, and below AILMENT_TARGET of the damage the
    score falls in proportion. Without that last part a big enough hit build wins with no ailment at all (a crossbow
    "bleed" build that buys elemental damage), and the tree, gear and supports all follow the score away from it."""
    a, h = max(ailment_dps(out, ailment), 0), max(hit_dps(out), 0)
    share = a / (a + h) if a + h > 0 else 0.0
    return (a + 0.25 * h) * min(1.0, share / AILMENT_TARGET)


def area_factor(out: dict) -> float:
    return max(out.get("AreaOfEffectMod", 1) or 1, 0.1) ** 0.5 * max(out.get("ProjectileCount", 1) or 1, 1) ** 0.5


def metric_for(mode: str, ailment: str | None = None, goals=None) -> str:
    """The metric string every optimiser understands:
    "total", "mapping", "<ailment>" or "<ailment>+mapping" (e.g. "bleed+mapping"), plus "+<focus>" for each stat
    focus the player asked for (goals.FOCUS, e.g. "bleed+crit+speed")."""
    from goals import FOCUS
    mapping = mode == "mapping"
    if ailment in AILMENT_FIELD:
        m = f"{ailment}+mapping" if mapping else ailment
    else:
        m = "mapping" if mapping else "total"
    return m + "".join(f"+{g}" for g in (goals or ()) if g in FOCUS)


ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}
ELEMENT_TYPES = {"Fire", "Cold", "Lightning", "Chaos"}


def damage_types(types, tags=None) -> set[str]:
    """A skill's damage types. Attacks with no element tag hit with the weapon's physical damage, so they count as
    physical (crossbow ammo, most bow and melee attacks carry no "Physical" tag in PoB).
    `tags`: the gem's tags (skill_catalog "tags"). PoB gives crossbow ammo skills no element TYPE even when the gem is
    an element skill (Galvanic Rounds, Stormblast Bolts, Plasma Blast: tag "lightning" only), so the gem's element
    tags count too (2026-12-16: "lightning crossbow" offered only the grenades)."""
    types = set(types)
    types |= {t.capitalize() for t in tags or () if t.capitalize() in ELEMENT_TYPES | {"Physical"}}
    if "Attack" in types and not types & ELEMENT_TYPES:
        types.add("Physical")
    return types


def seed_ailment(pob: PoB, group: int, active: str, ailment: str | None, keep_main: bool = False) -> str | None:
    """Put the strongest compatible ailment support (e.g. Bleed IV) on the skill before gear and passives are chosen.
    Without it the skill has no ailment chance, its ailment damage is zero, and gear and tree would chase hit damage
    of any element (a crossbow bleed build would buy lightning). The support search later re-picks freely."""
    if ailment not in AILMENT_FIELD:
        return None
    compatible = pob.send("compatible_supports", group=group).get("supports") or []
    pattern = re.compile(rf"{ailment.capitalize()} (I|II|III|IV|V)")
    # The tier that gives the most ailment chance (Bleed IV, for one, applies no bleed by itself in PoB); ties go to
    # the higher tier.
    chance_field = ailment.capitalize() + "Chance"
    tried = []
    for n in (n for n in compatible if pattern.fullmatch(n)):
        out = pob.try_skill(group, [active, n], [chance_field], keep_main=keep_main)["output"]
        tried.append(((out.get(chance_field) or 0), ROMAN[n.split()[-1]], n))
    best = max(tried, default=None)
    if best and best[0] > 0:
        pob.try_skill(group, [active, best[2]], ["TotalDPS"], keep_main=keep_main)
        return best[2]
    # No tier shows any chance: an attack before its weapon is equipped (seeded before gear) reads 0 on all of them.
    # Seed tier I then, so gear and passives are still chosen for the ailment (2026-11-29: unseeded "poison build"
    # bows crafted gear for a score of 0, Poisonburst Arrow ~150 hit dps on mid-game gear).
    first = next((n for _, r, n in sorted(tried, key=lambda t: t[1]) if r == 1), None)
    if first:
        pob.try_skill(group, [active, first], ["TotalDPS"], keep_main=keep_main)
        return first
    pob.try_skill(group, [active], ["TotalDPS"], keep_main=keep_main)
    return None


def split_focus(field_name: str) -> tuple[str, list[str]]:
    """("bleed+mapping+crit") -> ("bleed+mapping", ["crit"])."""
    from goals import FOCUS
    parts = field_name.split("+")
    keep = [p for p in parts if p not in FOCUS] or ["total"]
    return "+".join(keep), [p for p in parts if p in FOCUS]


def score_of(out: dict, field_name: str) -> float:
    return _sane(_score_of(out, field_name))


def _score_of(out: dict, field_name: str) -> float:
    if field_name == "movement":
        # A movement skill: more uses per second, and cheaper to use. Damage doesn't matter here. Paying in life
        # (Bloodletting-style supports) is a cost too, not a saving.
        cost = sum(max(out.get(k, 0) or 0, 0) for k in ("ManaCost", "LifeCost", "ESCost"))
        return (out.get("Speed", 0) or 0) * 100 / (100 + cost)
    if field_name == "per_cast":
        # Damage per cast, for a spell fired by Cast on X: cast speed doesn't matter there, only how hard it hits.
        speed = out.get("Speed") or 0
        return (out.get("TotalDPS") or 0) / speed if speed > 0 else 0.0
    rest, focus = split_focus(field_name)
    if focus:
        from goals import focus_factor
        return _score_of(out, rest) * focus_factor(out, focus)
    if field_name == "total":
        return total_dps(out)
    if field_name == "mapping":
        return clear_score(out)
    parts = field_name.split("+")
    ailment = next((p for p in parts if p in AILMENT_FIELD), None)
    if ailment:
        base = ailment_score(out, ailment)
        return base * area_factor(out) if "mapping" in parts else base
    return out.get(field_name, 0)


@dataclass
class Result:
    supports: list[str]
    score: float
    output: dict = field(default_factory=dict)


def _score_fields(field_name: str) -> list[str]:
    from goals import FOCUS_FIELDS
    return [*DPS_FIELDS, "CombinedDPS", "Life", "TotalEHP", "SpiritUnreserved", *CLEAR_FIELDS, *FOCUS_FIELDS] \
        + (["Speed", "ManaCost", "LifeCost", "ESCost"] if field_name == "movement" else ["Speed"] if field_name == "per_cast" else
           [] if field_name in ("total", "mapping") or "+" in field_name or field_name in AILMENT_FIELD else [field_name])


SIDE_LEVELS = (1, 20)


def reaching_supports(pob: PoB) -> list[str]:
    """Supports whose effect can reach skills besides the one they support (runner.lua reachesOthers): a buff, a
    debuff or exposure on the enemy. Cached on the PoB instance."""
    cached = getattr(pob, "_reaching", None)
    if cached is None:
        cached = [g["name"] for g in pob.list_gems("support") if g.get("reaches")]
        try:
            pob._reaching = cached
        except AttributeError:
            pass
    return cached


def side_skill_counts(pob: PoB, group: int, active: str, metric: str) -> bool:
    """Task 68 (2026-11-30): does a side skill's power reach the main skill's score at all? Scored with the skill at
    gem level 1 and 20 (main skill kept main). If both read the same, PoB counts nothing from it (a movement skill, a
    mark or remnant the calc ignores), so no support on it can score either: kit_out skips the ~100-call support
    screen and lets fit_supports fill the sockets. Leaves the group holding the bare skill at level 20."""
    field_name = METRICS.get(metric, metric)
    fields = _score_fields(field_name)
    lo, hi = (score_of(pob.try_skill(group, [active], fields, level=lv, keep_main=True)["output"], field_name)
              for lv in SIDE_LEVELS)
    return abs(hi - lo) > 1e-9 * max(abs(hi), abs(lo), 1.0)


def optimise_supports(
    pob: PoB,
    group: int,
    active: str,
    slots: int = 5,
    metric: str = "total",
    beam: int = 3,
    candidates: list[str] | None = None,
    min_gain: float = 0.005,
    top_k: int = 15,
    allow_conditional: bool = False,
    exclude: set[str] | None = None,
    shortlist: dict | None = None,
    keep_main: bool = False,
    keep_ehp: float = 0.0,
    log=print,
) -> list[Result]:
    """Find the support set that maximises `metric` for the skill in `group`.

    Rules respected: one gem per gem family (e.g. only one of Bleed I-IV),
    a support only counts if PoB says it actually supports the skill, and
    combos that trigger a PoB rule warning (e.g. lineage copy limit) are rejected.
    `exclude` holds supports already used elsewhere in the build.
    Conditional supports (Hit and Run, Glory gems, combo finishers...) are skipped
    unless allow_conditional, because PoB counts their bonus but not their downtime.
    Only the `top_k` best supports from screening go into the combination search.
    With keep_ehp (0.9), no support set may take the build's toughness below that share of what it is with the skill
    unsupported (Atziri's Communion on a herald reserves most of the life for a little damage).
    Pass the same `shortlist` dict to later calls for the same skill to skip the full screen
    and only re-check the 2 x top_k best supports from the first one.
    """
    field_name = METRICS.get(metric, metric)
    # An anchor support (the build is made around it): always in the main skill's set, the search fills the rest.
    anchors = getattr(pob, "anchors", None) or {}
    required = [anchors["support"]] if anchors.get("support") and anchors.get("main") == active else []
    if required:
        slots -= len(required)
        exclude = set(exclude or ()) | set(required)
    fields = _score_fields(field_name)
    gems = pob.list_gems("support")
    family = {g["name"]: g.get("family") or g["name"] for g in gems}
    skip = set(exclude or ())
    if not allow_conditional:
        skip |= {g["name"] for g in gems if g.get("conditional")}
    if getattr(pob, "no_lineage", False):
        skip |= {g["name"] for g in gems if g.get("lineage")}   # the acts: lineage supports are rare endgame drops
    pool = [n for n in (candidates or [g["name"] for g in gems]) if n not in skip]
    # PoB's own type rules rule out most supports for any given skill without a calculation.
    compatible = pob.send("compatible_supports", group=group).get("supports")
    if isinstance(compatible, list) and compatible:
        allowed = set(compatible)
        pool = [n for n in pool if n in allowed]
    shortlist_key = (active, metric)
    if shortlist is not None and shortlist_key in shortlist:
        pool = [n for n in shortlist[shortlist_key] if n not in skip]

    t0 = time.time()
    if required:
        res = pob.try_skill(group, [active, *required], fields, keep_main=keep_main)
        if not all(res["supported"].get(r) for r in required):
            raise ValueError(f"{', '.join(required)} can't support {active}")
        active_gems = [active, *required]
    else:
        active_gems = [active]
    base = pob.try_skill(group, active_gems, fields, keep_main=keep_main)
    base_score = score_of(base["output"], field_name)
    base_warn = list(base.get("warnings") or [])   # other groups' warnings: not this skill's supports' fault
    # Supports can raise a skill's spirit reservation ("Cost & Reservation Multiplier"): never one that overdraws spirit.
    # And never one that costs more toughness than keep_ehp allows.
    ehp_floor = (base["output"].get("TotalEHP") or 0) * keep_ehp
    spirit_ok = lambda out: ((base["output"].get("SpiritUnreserved") or 0) < 0 or (out.get("SpiritUnreserved") or 0) >= 0) \
        and (out.get("TotalEHP") or 0) >= ehp_floor
    log(f"Base {active}: {metric} DPS = {base_score:,.0f}")

    # Screen every support once on its own: drop ones that don't support the skill or add nothing.
    solo = {}
    for name in pool:
        res = pob.try_skill(group, [*active_gems, name], fields, keep_main=keep_main)
        if res["supported"].get(name) and spirit_ok(res["output"]):  # skip gems PoB says don't apply
            sc = score_of(res["output"], field_name)
            if base_score > 0 and sc > base_score * IMPOSSIBLE_SUPPORT_GAIN:
                log(f"  {name}: skipped, a {sc / base_score:,.0f}x jump is a calculation error")
                continue
            solo[name] = sc
    ranked = sorted((n for n, s in solo.items() if s > base_score * (1 + min_gain)), key=lambda n: -solo[n])
    if shortlist is not None and shortlist_key not in shortlist and ranked:
        shortlist[shortlist_key] = ranked[: top_k * 2]
    useful = ranked[:top_k]
    log(f"Screened {len(pool)} supports in {time.time() - t0:.1f}s, {len(useful)} add damage")
    for n in useful[:10]:
        log(f"  {n:<32} {solo[n] / max(base_score, 1e-9) - 1:+.0%}")

    frontier = [Result(list(required), base_score, base["output"])]
    best = frontier[0]
    for depth in range(slots):
        scored: dict[tuple, Result] = {}
        for state in frontier:
            used_families = {family[s] for s in state.supports}
            for name in useful:
                if name in state.supports or family[name] in used_families:
                    continue
                combo = tuple(sorted(s for s in state.supports + [name] if s not in required))
                if combo in scored:
                    continue
                res = pob.try_skill(group, [*active_gems, *combo], fields, keep_main=keep_main)
                if not all(res["supported"].get(s) for s in combo) or new_warning(res, base_warn, combo) \
                        or not spirit_ok(res["output"]):
                    continue
                scored[combo] = Result([*required, *combo], score_of(res["output"], field_name), res["output"])
        if not scored:
            break
        # Keep going to every depth even when this one is no better: a support that is strong alone (Uhtred's Exodus:
        # +3 levels, but only with no other supports) beats every pair, yet five other supports together beat it.
        frontier = sorted(scored.values(), key=lambda r: -r.score)[:beam]
        if frontier[0].score > best.score * (1 + min_gain):
            best = frontier[0]
        log(f"{depth + 1} supports: {frontier[0].score:,.0f} ({frontier[0].score / max(base_score, 1e-9):.2f}x) {frontier[0].supports}")

    # A player fills every socket: top the best set up with any support that still adds something, best first.
    if len(best.supports) < slots + len(required):
        best = _fill_sockets(pob, group, active_gems, best, required, [n for n in sorted(solo, key=lambda n: -solo[n]) if solo[n] > base_score], family,
                             slots + len(required), fields, field_name, keep_main, ehp_floor, base_warn)
    # Leave the build holding the winning setup, and return it first (callers read [0]).
    pob.try_skill(group, [active, *best.supports], fields, keep_main=keep_main)
    log(f"Best: {best.supports}. Done in {time.time() - t0:.1f}s")
    return [best, *[r for r in frontier if r.supports != best.supports]]


FILL_GAIN = 0.001   # a support fills an empty socket only if it adds at least 0.1% (no do-nothing filler)


LINEAGE_WARN = "lineageSupportGemLimitWarning: "


def new_warning(res: dict, base_warn: list[str], combo) -> bool:
    """A PoB rule warning this support combo causes. Warnings the build already had (another group's) don't veto the
    combo (12-13: two trigger setups each carrying Atalui's Bloodletting gave a lineage warning that vetoed every
    Bonestorm support, so Uber stages had 0 supports), but a combo may not add a lineage gem that is already over."""
    if set(res.get("warnings") or []) - set(base_warn):
        return True
    over = {w[len(LINEAGE_WARN):].rsplit(" ", 1)[0] for w in base_warn if w.startswith(LINEAGE_WARN)}
    return bool(over & set(combo))


def _fill_sockets(pob, group, active_gems, best, required, ranked, family, total, fields, field_name, keep_main, ehp_floor=0.0,
                  base_warn=()):
    """Add supports to `best` one at a time (the strongest that fits) while each still adds at least FILL_GAIN."""
    while len(best.supports) < total:
        used = {family.get(s, s) for s in best.supports}
        pick = None
        for name in ranked:
            if name in best.supports or family.get(name, name) in used:
                continue
            combo = [s for s in best.supports if s not in required] + [name]
            res = pob.try_skill(group, [*active_gems, *combo], fields, keep_main=keep_main)
            if not all(res["supported"].get(s) for s in combo) or new_warning(res, base_warn, combo) \
                    or (res["output"].get("TotalEHP") or 0) < ehp_floor \
                    or (res["output"].get("SpiritUnreserved") or 0) < 0 <= (best.output.get("SpiritUnreserved") or 0):
                continue
            sc = score_of(res["output"], field_name)
            if sc > best.score * (1 + FILL_GAIN) and (pick is None or sc > pick.score):
                pick = Result([*required, *combo], sc, res["output"])
        if pick is None:
            break
        best = pick
    return best
