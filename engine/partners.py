"""Partner combos: a skill whose damage depends on another skill being used first, scored as the player plays it.

Path of Building can show the payoff (a config box such as "# of Whirlwind Stages") but never sets it, so the payoff
skill was scored as if used alone and ranked far below where the ladder plays it (blind test, 2026-11-21: Twister
6.4k alone, ~4x that through a 3-stage whirlwind; Whirling Slash + Twister is the ladder's top Huntress pair).

A rule: the payoff skill, the setup skill (same weapon, added to the build only while measuring), the PoB config
var that holds the setup's stages, and the most stages one setup builds. One cycle = n setup uses, then one payoff
use that consumes them:

    cycle DPS = (n x setup damage per use + payoff damage per use at n stages) / (n / setup speed + 1 / payoff speed)

The best n (0 = payoff alone) wins; the payoff's DPS fields are scaled by cycle DPS / alone DPS. Conservative: the
setup gets the payoff's supports (no search of its own), only one payoff use per setup cycle, no elemental ground (Twister's
cold/fire/lightning bonus needs ground the build makes).
"""
from __future__ import annotations

PARTNERS = {
    # Whirling Slash: each slash adds a stage to its whirlwind, up to 3 (sandstorm_swipe_max_stages). Twister passing
    # through consumes it: Damage MORE per WhirlwindStages (PoB config whirlwindStages).
    "Twister": {"setup": "Whirling Slash", "var": "whirlwindStages", "max": 3},
}
DPS_FIELDS = ("TotalDPS", "CombinedDPS", "TotalDotDPS", "FullDPS", "FullDotDPS", "WithBleedDPS", "WithPoisonDPS",
              "WithIgniteDPS", "BleedDPS", "PoisonDPS", "IgniteDPS")


def _dps(out: dict) -> float:
    from optimize import total_dps
    return total_dps(out)


def cycle_dps(n: int, setup_dps: float, setup_speed: float, payoff_dps: float, payoff_speed: float) -> float:
    """DPS of n setup uses then one payoff use (payoff_dps measured at n stages)."""
    if n == 0:
        return payoff_dps
    if setup_speed <= 0 or payoff_speed <= 0:
        return 0.0
    damage = n * setup_dps / setup_speed + payoff_dps / payoff_speed
    return damage / (n / setup_speed + 1 / payoff_speed)


def apply_partner(p, skill: str, group: int, out: dict, fields: list[str],
                  supports: list[str] | None = None) -> tuple[dict, dict | None]:
    """(out with the payoff's DPS fields scaled to the best cycle, the partner note or None).

    supports: the payoff's own supports, also put on the setup (both use the same weapon; PoB ignores the ones that
    can't support it). Players support their setup skill too (attack speed), so a bare setup skill read far too slow.
    Leaves the build as it found it: the setup group is removed and the config var cleared."""
    rule = PARTNERS.get(skill)
    if not rule:
        return out, None
    alone = _dps(out)
    speed = out.get("Speed") or 0
    if alone <= 0 or speed <= 0:
        return out, None
    staged = {}
    try:
        for n in range(1, rule["max"] + 1):
            p.set_config(**{rule["var"]: n})
            staged[n] = _dps(p.calc(fields))
    finally:
        p.set_config(**{rule["var"]: 0})
    sg = p.add_skill([rule["setup"], *(supports or [])], main=False)["group"]
    try:
        p.send("set_main", group=sg)
        so = p.calc(fields)
        s_dps, s_speed = _dps(so), so.get("Speed") or 0
    finally:
        p.send("set_main", group=group)
        p.remove_skill(sg)
    import os
    if os.environ.get("PARTNER_DEBUG"):
        print(f"partner {skill}: alone {alone:.0f} @ {speed:.2f}/s, staged {staged}, setup {s_dps:.0f} @ {s_speed:.2f}/s")
    best_n, best = 0, alone
    for n, d in staged.items():
        c = cycle_dps(n, s_dps, s_speed, d, speed)
        if c > best:
            best_n, best = n, c
    if best_n == 0:
        return out, None
    f = best / alone
    scaled = dict(out)
    for k in DPS_FIELDS:
        if isinstance(scaled.get(k), (int, float)):
            scaled[k] = scaled[k] * f
    note = {"setup": rule["setup"], "stages": best_n, "factor": round(f, 3),
            "why": f"{best_n} {rule['setup']} use(s) build the whirlwind, then {skill} consumes it "
                   f"(x{staged[best_n] / alone:.2f} per use; x{f:.2f} DPS over the whole cycle)"}
    return scaled, note


# Infusions (task 21, 2026-11-21). Some spells have an infused version (a PoB stat set such as Ice Nova's
# "Cold-Infused", or Arc's config box) that needs an Infusion of their element, which a generator skill leaves behind:
# Frost Bomb one Cold Infusion per use (6 s cooldown), Orb of Storms one Lightning Infusion when the orb expires
# (12 s). One cycle of T seconds (the generator's cooldown or duration): one generator cast, one infused cast, plain
# casts the rest of the time:
#     cycle DPS = (infused damage per cast + (T - 2 / cast rate) x cast rate x plain damage per cast) / T
# Conservative: the generator's own damage and Frost Bomb's Exposure count as nothing here; one infusion per period.
# Fire infusions (Comet, Ball Lightning) come from Living Bomb / Siphon Elements / Verisium, which need kills,
# ailments or Ward: not modelled yet.
INFUSIONS = {
    "Ice Nova": {"element": "cold", "part": 2},
    "Arc": {"element": "lightning", "config": "arcLightningInfused"},
}
GENERATORS = {"cold": ["Frost Bomb"], "lightning": ["Orb of Storms"]}


def infusion_cycle(infused_dps: float, plain_dps: float, speed: float, period: float) -> float:
    if speed <= 0 or period <= 0:
        return plain_dps
    plain_casts = max(period - 2 / speed, 0) * speed
    return (infused_dps / speed + plain_casts * plain_dps / speed) / period


def apply_infusion(p, skill: str, group: int, out: dict, fields: list[str]) -> tuple[dict, dict | None]:
    rule = INFUSIONS.get(skill)
    if not rule:
        return out, None
    alone, speed = _dps(out), out.get("Speed") or 0
    if alone <= 0 or speed <= 0:
        return out, None
    try:
        if rule.get("part"):
            p.send("set_part", group=group, part=rule["part"])
        else:
            p.set_config(**{rule["config"]: True})
        infused = _dps(p.calc(fields))
    finally:
        if rule.get("part"):
            p.send("set_part", group=group, part=1)
        else:
            p.set_config(**{rule["config"]: False})
    best, best_gen, best_T = alone, None, None
    for gen in GENERATORS.get(rule["element"], []):
        gg = p.add_skill([gen], main=False)["group"]
        try:
            p.send("set_main", group=gg)
            go = p.calc(["Cooldown", "Duration"])
        finally:
            p.send("set_main", group=group)
            p.remove_skill(gg)
        period = go.get("Cooldown") or go.get("Duration") or 0
        c = infusion_cycle(infused, alone, speed, period)
        if c > best:
            best, best_gen, best_T = c, gen, period
    if not best_gen:
        return out, None
    f = best / alone
    scaled = {k: (v * f if k in DPS_FIELDS and isinstance(v, (int, float)) else v) for k, v in out.items()}
    return scaled, {"setup": best_gen, "factor": round(f, 3), "infused": round(infused / alone, 2),
                    "why": f"{best_gen} leaves a {rule['element'].title()} Infusion every {best_T:.1f} s; one "
                           f"{skill} cast in each cycle is infused (x{infused / alone:.2f}), x{f:.2f} DPS overall"}


# Extra damage stat sets (task 26, 2026-11-21). In PoE 2's PoB a skill's damage parts are separate stat sets and the
# engine scored only set 1, so skills whose second part lands on every use were under-rated in every search
# (Earthquake: impact 1.5k, Aftershock 17.8k). Only parts that hit the same single target on every use, from each
# gem's own text: "explodes on impact" (Fireball), "followed by Aftershocks" (Supercharged Slam), "erupts in a
# powerful Aftershock" (Earthquake), "simultaneously fires a Physical and a Chaos Projectile" (Coiling Bolts), the
# DoT debuff of Essence Drain, Glacial Cascade's final spike, Stampede's end Slam, Bonestorm's explosion, Entangle's
# vines, Gas Grenade's cloud, Cluster Grenade's mini grenades, Poisonburst Arrow's burst. Left out (need an
# infusion, a charge, a detonator, a parry, other enemies, or terrain): Frost Darts' explosion, Frostbolt, Lightning
# Spear's bolts, Explosive Spear, Glacial Lance, Volcano's spray, Sunder's shockwaves and others.
EXTRA_SETS = {
    "Fireball": [2], "Bonestorm": [2], "Earthquake": [2], "Supercharged Slam": [2], "Stampede": [2],
    "Coiling Bolts": [2], "Entangle": [2], "Cluster Grenade": [2], "Gas Grenade": [2], "Glacial Cascade": [2],
    "Essence Drain": [2], "Poisonburst Arrow": [2],
}


def apply_extra_sets(p, skill: str, group: int, out: dict, fields: list[str]) -> tuple[dict, dict | None]:
    sets = EXTRA_SETS.get(skill)
    if not sets:
        return out, None
    base = _dps(out)
    if base <= 0:
        return out, None
    # Only the skill's own damage: Full DPS also holds heralds and minions, which a second part must not add again
    # (2026-11-24). A part marked "no hit" (Poisonburst Arrow's burst, Gas Grenade's cloud) adds its damage over time
    # only: PoB repeats the skill's hit for it, which read as x2.03 instead of x1.03. Ailments both parts share are one.
    own = ["TotalDPS", "TotalDotDPS"]
    extra, labels, capped = 0.0, [], None
    first = p.calc(own + ["Speed", "Duration"])
    try:
        for k in sets:
            r = p.send("set_part", group=group, part=k)
            o = p.calc(own)
            no_hit = (r.get("no_hit") or [])[k - 1:k] == [True]
            add = (0 if no_hit else o.get("TotalDPS") or 0)
            add += max((o.get("TotalDotDPS") or 0) - (first.get("TotalDotDPS") or 0), 0)
            # Task 67 (2026-11-30): Earthquake's Aftershock needs its own Jagged Ground patch, at most `limit` at once,
            # each erupting after Duration; PoB counts one per slam. Cap at limit / Duration per second (an upper
            # bound: on one boss the patches also can't overlap). Titan Earthquake read 13.0M boss, ~5.5M capped.
            lim, dur, speed = r.get("limit"), first.get("Duration") or 0, first.get("Speed") or 0
            if lim and dur > 0 and speed > 0 and lim / dur < speed:
                capped = {"limit": lim, "duration": round(dur, 2), "per_second": round(lim / dur, 2),
                          "uses_per_second": round(speed, 2)}
                add *= (lim / dur) / speed
            extra += add
            labels.append(r["parts"][k - 1] if k - 1 < len(r["parts"]) else str(k))
    finally:
        p.send("set_part", group=group, part=1)
    if extra <= 0:
        return out, None
    f = (base + extra) / base
    scaled = {k: (v * f if k in DPS_FIELDS and isinstance(v, (int, float)) else v) for k, v in out.items()}
    if capped:
        why = (f"{skill}'s {', '.join(labels)} lands at most {capped['limit']} times per {capped['duration']} s "
               f"({capped['per_second']}/s of {capped['uses_per_second']} uses/s): x{f:.2f} DPS")
    else:
        why = f"{skill}'s {', '.join(labels)} also lands on every use: x{f:.2f} DPS"
    note = {"extra_sets": labels, "factor": round(f, 3), "why": why}
    if capped:
        note["capped"] = capped
    return scaled, note


# Exposure setups (task 27, 2026-11-21). Frost Bomb, the ladder's most played "main skill" (16.8%), inflicts
# Elemental Exposure (-20% to all elemental resistances; PoB applies it as a debuff from any active skill in the
# build) with 100% uptime: it pulses for 4 s, the Exposure lasts 8 s after the last pulse, and it has a 6 s
# cooldown. Its cost is the cast: 0.8 s (base cast time) of every 6 s not spent on the main skill. Conservative:
# base -20% only (it compounds +2% per pulse up to 50 in game), no cast speed on the 0.8 s, its own damage ignored.
# Exposure doesn't apply to enemies above a level set by the gem (100 at gem level 20, 52 at 10): fine at endgame.
EXPOSURE_SETUPS = {"Frost Bomb": {"cast": 0.8, "cooldown": 6.0}}


def apply_exposure(p, skill: str, group: int, out: dict, fields: list[str],
                   supports: list[str] | None = None) -> tuple[dict, dict | None]:
    """supports: the main skill's supports. Penetration (Rakiata's Flow...) and negative resistance don't stack in
    PoE 2 (PoB follows it), so with Exposure on, a build drops its penetration support: when the setup doesn't pay
    as is, each support is also tried left out (a 4-support build: conservative) and the best is kept."""
    if skill in EXPOSURE_SETUPS:
        return out, None
    base = _dps(out)
    if base <= 0:
        return out, None
    best, best_setup = base, None
    for setup, rule in EXPOSURE_SETUPS.items():
        sg = p.add_skill([setup], main=False)["group"]
        dropped = None
        try:
            p.send("set_main", group=group)
            with_it = _dps(p.calc(fields))
            if with_it < base * 1.15 and supports:
                for s in supports:
                    rest = [x for x in supports if x != s]
                    d = _dps(p.try_skill(group, [skill, *rest], fields)["output"])
                    if d > with_it:
                        with_it, dropped = d, s
                p.try_skill(group, [skill, *supports], fields)
        finally:
            p.remove_skill(sg)
            p.send("set_main", group=group)
        cycle = with_it * (1 - rule["cast"] / rule["cooldown"])
        import os
        if os.environ.get("PARTNER_DEBUG"):
            print(f"exposure {skill}: base {base:.0f} with {setup} {with_it:.0f} cycle {cycle:.0f}")
        if cycle > best * 1.02:          # worth a button only if it gains more than 2%
            best, best_setup = cycle, (setup, with_it / base, dropped)
    if not best_setup:
        return out, None
    f = best / base
    scaled = {k: (v * f if k in DPS_FIELDS and isinstance(v, (int, float)) else v) for k, v in out.items()}
    setup, raw, dropped = best_setup
    why = (f"{setup} keeps Elemental Exposure on the target (x{raw:.2f} damage"
           + (f", with {dropped} left out: penetration and Exposure don't stack" if dropped else "")
           + f"); casting it every {EXPOSURE_SETUPS[setup]['cooldown']:.0f} s costs time: x{f:.2f} DPS overall")
    return scaled, {"setup": setup, "factor": round(f, 3), "drop_support": dropped, "why": why}


# Ailment-gated parts (Kyle 2026-12-14, Shockburst Shards for mapping). 1.0's Shockburst Shards never shocks
# ("never_shock" in PoB's data; GGG's 1.0 notes per a guide: "can no longer Shock"), and its Pulse part (stat set 2,
# 1.5 m area) only goes off when a bolt hits an enemy that already has a lightning ailment. So the engine scored its
# bolts alone, unshocked, and it lost to Galvanic Rounds every time. Players open with a shock skill: Galvanic Rounds
# (1.0: "400% more chance to shock", per the same guide; not checked in game). One cycle per shock duration D: k opener
# shots (enough for a 90% chance to shock), then Shockburst Shards for the rest of D on shocked enemies, bolts plus
# one pulse per use:
#     cycle DPS = (k x opener damage per shot + (D - k / opener speed) x (bolts + pulse, shocked)) / D
# Conservative: one pulse per use (in game each bolt that hits a shocked enemy pulses; PoB counts one), the pulse's
# area growth per hit count ignored, the opener's DPS is its own single-target number.
GATED_SETS = {"Shockburst Shards": {"part": 2, "ailment": "Shock", "var": "conditionEnemyShocked",
                                    "openers": ["Galvanic Rounds"]}}


def apply_gated_sets(p, skill: str, group: int, out: dict, fields: list[str]) -> tuple[dict, dict | None]:
    import math
    rule = GATED_SETS.get(skill)
    if not rule:
        return out, None
    base = _dps(out)
    if base <= 0:
        return out, None
    groups = p.send("groups")["groups"]
    opener = next((g for g in groups if g["gems"] and g["group"] != group
                   and any(g["gems"][0].startswith(o) for o in rule["openers"])), None)
    if not opener:
        return out, None
    was = (p.send("get_config", keys=[rule["var"]]).get("values") or {}).get(rule["var"])
    try:
        p.send("set_main", group=opener["group"])
        rates = p.send("ailment_rates")
        o_out = p.calc(["TotalDPS", "Speed"])
        a = (rates.get("ailments") or {}).get(rule["ailment"]) or {}
        c, dur, o_speed = min((a.get("chance") or 0) / 100, 1), a.get("duration") or 0, o_out.get("Speed") or 0
        o_dps = _dps(o_out)
        p.send("set_main", group=group)
        p.set_config(**{rule["var"]: True})
        bolts = _dps(p.calc(["TotalDPS", "TotalDotDPS"]))
        r = p.send("set_part", group=group, part=rule["part"])
        pulse = p.calc(["TotalDPS"]).get("TotalDPS") or 0
    finally:
        p.send("set_part", group=group, part=1)
        p.set_config(**{rule["var"]: bool(was)})
        p.send("set_main", group=group)
    if c <= 0 or dur <= 0 or o_speed <= 0:
        return out, None
    k = 1 if c >= 1 else math.ceil(math.log(0.1) / math.log(1 - c))
    t_open = k / o_speed
    if t_open >= dur:
        return out, None
    cycle = (k * o_dps / o_speed + (dur - t_open) * (bolts + pulse)) / dur
    if cycle <= base:
        return out, None
    f = cycle / base
    scaled = {kk: (v * f if kk in DPS_FIELDS and isinstance(v, (int, float)) else v) for kk, v in out.items()}
    label = (r.get("parts") or [None, "Pulse"])[rule["part"] - 1] if r.get("parts") else "Pulse"
    why = (f"{opener['gems'][0]} shocks the pack first ({k} shot{'s' if k > 1 else ''} every {dur:.1f} s, "
           f"{c * 100:.0f}% shock chance per hit); then {skill} hits Shocked enemies and its {label} goes off: "
           f"x{f:.2f} DPS")
    return scaled, {"setup": opener["gems"][0], "factor": round(f, 3), "shots": k, "shock_duration": round(dur, 2),
                    "bolts_shocked": round(bolts), "pulse": round(pulse), "opener_dps": round(o_dps), "why": why}


def apply_all(p, skill: str, group: int, out: dict, fields: list[str], supports: list[str] | None = None,
              setups: bool = True) -> tuple[dict, dict | None]:
    """Every rule above in one place (search rounds and the finished guide): a partner setup or an infusion, the
    extra stat sets, Exposure. setups=False: extra stat sets only (mapping numbers: setups are a bossing routine)."""
    note: dict = {}
    if setups:
        out, n = apply_partner(p, skill, group, out, fields, supports)
        if not n:
            out, n = apply_infusion(p, skill, group, out, fields)
        if n:
            note.update(n)
    out, gated = apply_gated_sets(p, skill, group, out, fields)
    if gated:
        note["gated"] = gated
    out, extra = apply_extra_sets(p, skill, group, out, fields)
    if extra:
        note["extra"] = extra
    if setups:
        out, expo = apply_exposure(p, skill, group, out, fields, supports)
        if expo:
            note["exposure"] = expo
    return out, (note or None)


def notes_for(skill: str, note: dict | None) -> list[str]:
    """Plain-English lines for the build page."""
    if not note:
        return []
    lines = []
    if note.get("why"):
        lines.append(f"Boss routine: {note['why']}. Use {note['setup']} before {skill}.")
    if note.get("extra"):
        lines.append(f"Damage counts {note['extra']['why']} (Path of Building shows each part on its own: pick the "
                     f"part in its skill dropdown).")
    if note.get("exposure"):
        lines.append(f"Boss routine: {note['exposure']['why']}.")
    if note.get("gated"):
        lines.append(f"Routine: {note['gated']['why']}. Fire {note['gated']['setup']} at each pack before {skill}.")
    return lines
