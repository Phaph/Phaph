"""Full build guide: one build spec -> seven stages, as a player meets them:
Act 1, Act 2, Acts 3-4, Acts 5-6 (key "interludes"; 1.0 removed the Interludes), Early Endgame, Mid Endgame, Uber Endgame (gear.STAGE_DEFS).

Each stage gets its own level, passive points, gear, support gems and passives, from what a player realistically has
there: found rares, common uniques and few sockets in the acts, easy gear when maps start, best-in-slot uniques for the pinnacle
bosses. Endgame stages:
    supports (bare) -> gear -> passive tree (jewel sockets valued with a stand-in jewel) -> supports again
    -> gear again -> a jewel for every socket taken
Act stages are light: one tree pass, no jewels, no boss or trigger setups.
Uber Endgame builds gear and passives for bossing first, with more weight on toughness and chaos resistance.
Stages run side by side, one PoB process each.

Spec:
    {"name": "Tempest Flurry Invoker", "class": "Monk", "ascendancy": "Invoker",
     "skill": "Tempest Flurry", "weapon_type": "Staff", "weapon_subtype": "Warstaff",
     "dual_wield": false, "stages": ["act1", "early", "end"]}

CLI:  python3 guide.py spec.json [--stages early,end] [--json]
"""
from __future__ import annotations

import argparse
import math
import os
import json
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field

from anchors import find_unique, stage_notes
from gear import STAGE_DEFS, Scorer, SlotPlan, add_trade_info, craft_gear, craft_swap, make_stage
from jewels import craft_jewels, proxy_jewel
from weaponsets import specialise_set2
from triggers import best_triggers, cast_on_crit, find_groups
from generate import add_helpers, best_helper
from partners import apply_all, apply_gated_sets, notes_for
from optimize import (CLEAR_FIELDS, MINION_AILMENT_FIELDS, MODE_CONFIG, clear_score, metric_for, optimise_supports,
                      seed_ailment, side_skill_counts, reaching_supports,
                      score_of, total_dps)
from goals import GOAL_FIELDS, GOAL_LABELS, mobility_skills
from pob import PoB, PoBError
from rating import rate
from ascendancy import final_passives, respend
from defence import fill_spare_spirit, optimise_defence
from goals import weights as goal_weights
from spirit import optimise_spirit
from themes import check as theme_check
from utility import optimise_utility

STAT_FIELDS = ["TotalDPS", "TotalDotDPS", "MinionDPS", "MinionDotDPS", "FullDPS", "FullDotDPS", "Spirit",
               "SpiritUnreserved", "Speed", "CritChance", "HitChance", "Life", "EnergyShield", "Mana",
               "Armour", "Evasion", "TotalEHP", "FireResist", "ColdResist", "LightningResist", "ChaosResist"]
DAMAGE_TYPES = ["Physical", "Fire", "Cold", "Lightning", "Chaos"]
# Per-type hit size and skill DoT, so the website can colour damage by what it is.
SPLIT_FIELDS = [f"{t}HitAverage" for t in DAMAGE_TYPES] + [f"{t}Dot" for t in DAMAGE_TYPES]
AILMENT_TYPE = {"BleedDPS": "physical", "IgniteDPS": "fire", "PoisonDPS": "chaos"}


def damage_split(stats: dict) -> dict[str, float]:
    """Damage per second by type: hits split by each type's share of the average hit, skill DoT by
    type, ailments by their element, and minions as one block (PoB doesn't split their damage)."""
    out = {t.lower(): 0.0 for t in DAMAGE_TYPES}
    hit = stats.get("TotalDPS", 0) or 0
    avgs = {t: max(stats.get(f"{t}HitAverage", 0) or 0, 0) for t in DAMAGE_TYPES}
    total_avg = sum(avgs.values())
    if hit > 0 and total_avg > 0:
        for t, a in avgs.items():
            out[t.lower()] += hit * a / total_avg
    for t in DAMAGE_TYPES:
        out[t.lower()] += max(stats.get(f"{t}Dot", 0) or 0, 0)
    for field_name, t in AILMENT_TYPE.items():
        out[t] += max(stats.get(field_name, 0) or 0, 0)
    minion = (stats.get("MinionDPS", 0) or 0) + (stats.get("MinionDotDPS", 0) or 0)
    if minion > 0:
        out["minion"] = minion
    return {k: round(v, 1) for k, v in out.items() if v > 0}


@dataclass
class StageGuide:
    stage: str
    name: str
    level: int
    supports: list[str]
    notables: list[str]
    gear: list[SlotPlan]
    stats: dict
    dps: float
    code: str
    boss_supports: list[str] = field(default_factory=list)
    boss_dps: float = 0.0   # single target vs a pinnacle boss, with the boss setup
    boss_skill: str | None = None      # a second skill used for bosses, if the build has one
    clear_skill: str | None = None     # a second skill for clearing packs, if the build has one
    clear_supports: list[str] = field(default_factory=list)
    clear_dps: float = 0.0
    boss_weapon_set: int = 1           # 2 when the boss skill is on the weapon swap
    spirit: list[str] = field(default_factory=list)       # auras, heralds, buffs, extra minions
    conditions: list[dict] = field(default_factory=list)  # bonuses assumed up, and why
    notes: list[str] = field(default_factory=list)
    ailment: str | None = None   # the build's theme ailment, e.g. "bleed"
    goals: list[str] = field(default_factory=list)          # movement / rarity / tanky
    mobility: list[str] = field(default_factory=list)       # recommended movement skills
    theme_issues: list[str] = field(default_factory=list)   # empty when the build matches the request
    clear: float = 0.0                                      # mapping clear score
    combo: dict | None = None   # setup + payoff (style "combo"): setup skill, time to break, uptime, boss damage
    rating: dict | None = None                              # 1-10, endgame stage only
    utility: list[dict] = field(default_factory=list)       # curses, marks, banners, warcries kept
    # Cast on Critical setup when it pays: {"gem", "spell", "supports", "mapping": estimate, "bossing": estimate}.
    # Whetstone's estimate (engine/triggers.py), not Path of Building's; not part of dps / boss_dps.
    trigger: dict | None = None
    triggers: list = field(default_factory=list)
    weapon_sets: dict | None = None   # set-specific passives when the build swaps weapons (weaponsets.py)   # every Cast on X setup (trigger is the first, kept for old pages)
    # Supports for every other skill in the build: [{"skill", "role": spirit/utility/movement, "supports"}]
    setups: list[dict] = field(default_factory=list)
    sources: list[dict] = field(default_factory=list)       # what the map dps is made of (pob.dps_sources)
    boss_sources: list[dict] = field(default_factory=list)  # same for the boss dps, before setups / extra stat sets
    damage_split: dict = field(default_factory=dict)        # dps by type: physical, fire, ..., minion
    skill: str | None = None   # this stage's skill when it isn't the build's (a leveling skill, leveling.py)
    sockets: int = 5                                         # support sockets per skill at this stage
    tree_nodes: list[int] = field(default_factory=list)      # allocated passive ids, for the tree viewer
    # The order to take passives: each pick (most value per point first) with the path that reaches it.
    tree_order: list[dict] = field(default_factory=list)
    tree_version: str | None = None
    jewels: list[SlotPlan] = field(default_factory=list)    # one per jewel socket taken, slot "Jewel <node id>"


def condition_label(var: str) -> str:
    """conditionEnemyBleeding -> 'enemy bleeding', usePowerCharges -> 'power charges'."""
    import re
    name = re.sub(r"^(condition|use)", "", var)
    return re.sub(r"(?<!^)([A-Z])", r" \1", name).lower()


STAGE_SOCKETS = {k: st.sockets for k, st in STAGE_DEFS.items()}
SOCKET_ORB = {3: "a Lesser Jeweller's Orb", 4: "a Greater Jeweller's Orb", 5: "a Perfect Jeweller's Orb"}


# Uber Endgame is built under both tie orders (pob.tie_reverse) and the better kept: the gear search breaks score ties by
# list order and one tie can send the whole stage elsewhere (2026-12-17, same spec, same code: Flameblast Gemling
# 419,490 vs 3,950,107 boss DPS; Titan Galvanic Rounds 1,390,800 vs 1,561,719). UBER_TIE_STARTS=1 turns it off.
UBER_TIE_STARTS = int(os.environ.get("UBER_TIE_STARTS") or 2)


def tie_score(g: "StageGuide", def_weight: float) -> float:
    """Which of two builds of one stage is better: boss DPS, and toughness at the stage's defence weight."""
    ehp = (g.stats or {}).get("TotalEHP") or 1
    return math.log(max(g.boss_dps or g.dps or 0, 1)) + def_weight * math.log(max(ehp, 1))


def build_stage(spec: dict, stage_key: str, log=lambda *a: None, progress=None) -> StageGuide:
    if (stage_key == "end" and UBER_TIE_STARTS > 1 and "_tie_reverse" not in spec
            and not spec.get("_light", make_stage(stage_key).light)):
        with ThreadPoolExecutor(max_workers=2) as ex:
            a = ex.submit(_build_stage, {**spec, "_tie_reverse": False}, stage_key, log, progress)
            b = ex.submit(_build_stage, {**spec, "_tie_reverse": True}, stage_key, lambda *x: None, None)
            ga, gb = a.result(), b.result()
        dw = spec.get("defence_weight", 0.4) * make_stage(stage_key).def_mult
        sa, sb = tie_score(ga, dw), tie_score(gb, dw)
        log(f"Uber tie orders: sorted boss {ga.boss_dps:,.0f} / reversed boss {gb.boss_dps:,.0f}: "
            f"{'reversed' if sb > sa else 'sorted'} kept")
        return gb if sb > sa else ga
    return _build_stage(spec, stage_key, log, progress)


def _build_stage(spec: dict, stage_key: str, log=lambda *a: None, progress=None) -> StageGuide:
    """One stage of a guide. Gear and passives are built for mapping (where players spend most
    of their time); then a bossing setup is picked: a support swap, or a separate boss skill
    (on weapon set 2 when it needs a different weapon).

    Order: conditions -> gear -> passives -> supports -> spirit -> gear again -> final supports.
    Conditions (auto_config) are re-checked whenever the build changes enough to affect them.

    progress, if given, receives one dict per real step ({"stage", "step", "label", "dps"}) so the
    website can show the work as it happens.
    """
    stage = make_stage(stage_key)
    # campaign: fewer passes, no jewels, no boss or trigger setups. spec["_light"] forces it (a quick end-stage
    # build to rank finalists: the endgame-first pick, task 36)
    light = spec.get("_light", stage.light)
    weapon = dict(weapon_type=spec["weapon_type"], weapon_subtype=spec.get("weapon_subtype"),
                  dual_wield=spec.get("dual_wield", False), offhand_type=spec.get("offhand_type"))
    dw_gear = spec.get("defence_weight", 0.4) * stage.def_mult
    dw_tree = spec.get("defence_weight", 0.25) * stage.def_mult
    boss_skill = spec.get("boss_skill") if not light else None
    boss_swap = bool(boss_skill and spec.get("boss_weapon_type")
                     and (spec.get("boss_weapon_type"), spec.get("boss_weapon_subtype"))
                     != (spec["weapon_type"], spec.get("weapon_subtype")))
    quiet = lambda *a: None
    # Support sockets a player has by this stage: every skill gem starts with 2; a Lesser Jeweller's Orb (campaign) sets
    # it to 3, a Greater (early endgame) to 4, a Perfect to 5. The same limit applies to every skill in the build.
    slots = min(spec.get("support_slots", 5), stage.sockets)
    # The build's goal: e.g. a bleed build optimises bleed damage everywhere, not raw hits.
    map_metric = metric_for("mapping", spec.get("ailment"), spec.get("goals"))
    boss_metric = metric_for("bossing", spec.get("ailment"), spec.get("goals"))
    goals = list(spec.get("goals") or [])
    # What gear and passives are built for first: mapping, or the pinnacle bosses (Uber Endgame).
    focus = stage.focus
    focus_metric = boss_metric if focus == "bossing" else map_metric
    with PoB() as pob:
        if "_tie_reverse" in spec:
            pob.tie_reverse = bool(spec["_tie_reverse"])
        catalog = pob.send("skill_catalog")["skills"]
        minion_build = any(s["name"] == spec["skill"] and "Minion" in s["types"] for s in catalog)
        pob.new()
        pob.set_class(spec["class"], spec.get("ascendancy"))
        pob.set_level(stage.level)
        # Leveling (leveling.py, Kyle 2026-11-22): a campaign stage may use the planned leveling skill instead.
        leveling = spec.get("leveling") or {}
        skill = leveling.get(stage_key) or spec["skill"]
        pob.totem_for = dict(spec.get("totems") or {}) or None   # Spell Totem + Fireball: the gem goes in front
        # What the build is made around (anchors.py): the unique is always worn, the keystone always taken, the
        # support always on the main skill. Popular uniques score lower when the player chose off-meta.
        anchors = {"main": skill}
        if spec.get("anchor_item"):
            # The player's own item ({"name", "raw", "slot", "level", "base"}; Kyle 2026-12-22, his Rapture Needle):
            # worn like an anchor unique from its level on, every other slot crafted around it.
            anchors["unique"] = dict(spec["anchor_item"])
        if spec.get("anchor_items"):   # several own items (two-handed swords dual wielded with Treefingers)
            anchors["items"] = [dict(x) for x in spec["anchor_items"]]
        if spec.get("anchor_unique") and not spec.get("anchor_item"):
            anchors["unique"] = find_unique(pob.list_uniques(), spec["anchor_unique"])
        for key in ("keystone", "support"):
            if spec.get(f"anchor_{key}"):
                anchors[key] = spec[f"anchor_{key}"]
        pob.anchors = anchors if len(anchors) > 1 else None
        pob.off_meta = bool(spec.get("off_meta"))
        pob.no_lineage = stage.campaign   # lineage supports (Uhtred's Exodus...) are rare endgame drops
        pob.anchor_notes = []
        group = pob.add_skill([skill], full_dps=minion_build)["group"]
        if minion_build:
            pob.send("sync_minion_counts")   # every persistent minion (gem count = limit)
        seed_ailment(pob, group, skill, spec.get("ailment"))   # so gear and tree chase the ailment from the start
        helpers = list(spec.get("with_skills") or [])   # skills the player asked for (Charged Staff, Cast on X)
        picked_helpers = []
        metas = {s["name"] for s in catalog if "Meta" in s["types"]} & set(helpers)
        add_helpers(pob, {"with_skills": helpers}, skill, metas=metas)
        # Meta gems with their own socketed skills, as a guide sets them up (Kyle 12-12, BigDaddy's crossbow build:
        # Mortar Cannon + Oil Grenade, Projected Mirage + Explosive Shot): added as given, never re-supported.
        helper_groups = [list(g) for g in spec.get("helper_groups") or [] if g]
        for g in helper_groups:
            pob.add_skill(g, main=False)
        # Kinds of helper the player asked for ("with warcries"): the best skill of each kind for this build.
        for kind in spec.get("with_types") or []:
            pick = best_helper(pob, catalog, kind, map_metric, spec["weapon_type"], spec.get("offhand_type"), skip=helpers)
            if pick:
                pob.add_skill([pick], main=False)
                helpers.append(pick)
                picked_helpers.append((kind, pick))
        clear_skill = spec.get("clear_skill") if not light else None
        clear_group = pob.add_skill([clear_skill], main=False)["group"] if clear_skill else None
        boss_group = None
        if boss_skill:
            boss_group = pob.add_skill([boss_skill], main=False, full_dps=True)["group"]
            pob.use_full_dps()
            if boss_swap:
                pob.send("set_weapon_set", group=boss_group, set=2)
        # Combo setup (generate.plan_build style "combo"): a skill that breaks the boss's armour, then the main skill.
        combo = dict(spec["combo"]) if spec.get("combo") and not light else None
        setup_group, combo_swap = None, False
        if combo and combo.get("setup"):
            setup_group = pob.add_skill(list(combo["setup_gems"]), main=False)["group"]
            combo_swap = bool(combo.get("weapon_type")) and not boss_swap
            if combo_swap:
                pob.send("set_weapon_set", group=setup_group, set=2)
        shortlist: dict = {}

        def report(step: str, label: str = "", **extra):
            if progress:
                progress({"stage": stage_key, "step": step, "label": label,
                          "dps": round(total_dps(pob.calc(STAT_FIELDS)), 1), **extra})

        report("start", f"{stage.name}: level {stage.level}")

        def boss_weapon():
            # The swap weapon is scored with the boss skill as the main skill.
            pob.send("set_main", group=boss_group)
            plan = craft_swap(pob, stage, spec["boss_weapon_type"], spec.get("boss_weapon_subtype"),
                              mode="bossing", metric=boss_metric, log=quiet)
            pob.send("set_main", group=group)
            return plan

        def combo_weapon():
            # The armour breaker's weapon on set 2, scored with it as the main skill.
            pob.send("set_main", group=setup_group)
            plan = craft_swap(pob, stage, combo["weapon_type"], combo.get("weapon_subtype"),
                              mode="bossing", metric=boss_metric, log=quiet)
            pob.send("set_main", group=group)
            return plan

        pob.set_config(**MODE_CONFIG[focus])
        pob.auto_config(focus)
        craft_gear(pob, stage, **weapon, def_weight=dw_gear, mode=focus, metric=focus_metric, goals=goals, log=quiet)
        if boss_swap:
            boss_weapon()
        if combo_swap:
            combo_weapon()
        report("gear", "First gear pass")
        # The best jewel this build could socket: the tree weighs every socket as its path plus this jewel.
        # (No jewels in the acts: few sockets are in reach and a player has no jewels to put in them yet.)
        jewel_score = Scorer(def_weight=dw_gear, mode=focus, metric=focus_metric, goals=goals)
        stand_in = None if light else proxy_jewel(pob, stage, jewel_score)
        def tree_live(ev):
            if progress:
                progress({"stage": stage_key, "step": "tree_live", "chosen": ev.get("chosen"), "name": ev.get("name"),
                          "type": ev.get("type"), "path": ev.get("path") or [], "considered": ev.get("considered") or [],
                          "scanned": ev.get("scanned", 0), "evals": ev.get("evals", 0),
                          "ascendancy": bool(ev.get("ascendancy")), "score": round(ev.get("score") or 0, 1),
                          "removed": ev.get("removed") or [], "added": ev.get("added") or []})

        tree = pob.optimise_tree(def_weight=dw_tree, metric=focus_metric, goals=goals, jewel=stand_in,
                                 points=stage.points, ascendancy_points=stage.ascendancy_points, refine=not light,
                                 on_step=tree_live if progress else None)
        if progress:
            for s in tree["steps"]:
                if s["type"] != "Normal":
                    progress({"stage": stage_key, "step": "passive", "label": s["node"],
                              "ascendancy": bool(s.get("ascendancy")), "gain": round(s.get("gain_per_point", 0), 4)})
        report("tree", f"{sum(s['cost'] for s in tree['steps'])} passive points spent")
        pob.send("balance_attributes")   # "+5 any attribute" passives go where the gear and gems need them
        pob.set_config(**MODE_CONFIG["mapping"])
        pob.auto_config("mapping")
        first = optimise_supports(pob, group, skill, slots=slots, metric=map_metric, log=quiet, shortlist=shortlist)
        report("supports", ", ".join(first[0].supports) if first else "")
        # Cast on X meta gems reserve 100 spirit each, so they compete with spirit buffs: fill spirit both ways, keep
        # the better. Cast on Critical and Cast on Elemental Ailment can both run (each fills from the same hits).
        triggers: list[dict] = []
        before_spirit = pob.save_xml()
        spirit = optimise_spirit(pob, catalog, mode="mapping", minion_build=minion_build, metric=map_metric, log=quiet)
        if not minion_build and not light:
            plain_score, plain_xml = score_of(pob.calc(STAT_FIELDS + CLEAR_FIELDS), map_metric), pob.save_xml()
            pob.load_xml(before_spirit)
            triggers = best_triggers(pob, group, catalog, mode="mapping", slots=slots, log=quiet)
            if triggers:
                spirit_t = optimise_spirit(pob, catalog, mode="mapping", minion_build=minion_build, metric=map_metric, log=quiet)
                ests = [cast_on_crit(pob, group, find_groups(pob, t["gem"])[0], mode="mapping", gem=t["gem"]) for t in triggers]
                extra = sum(e["trigger_dps"] for e in ests) / max(ests[0]["attack"]["dps"], 1)
                with_t = score_of(pob.calc(STAT_FIELDS + CLEAR_FIELDS), map_metric) * (1 + extra)
                if with_t > plain_score:
                    spirit = spirit_t
                    report("spirit", "; ".join(f"{t['gem']} + {', '.join(t['spells'])}" for t in triggers) + " (estimate)")
                else:
                    triggers = []
            if not triggers:
                pob.load_xml(plain_xml)
        # Defensive buffs (Wind Dancer, Scavenged Plating...): kept when the EHP is worth the damage they cost.
        spirit, defence = optimise_defence(pob, catalog, spirit, map_metric,
                                           def_mult=goal_weights(goals)["def_mult"], log=quiet)
        spirit += [d["skill"] for d in defence]
        # Spirit left over: the defensive buffs real builds run that PoB can't score (Ghost Dance, Time of Need...).
        spare = fill_spare_spirit(pob, catalog, spec["weapon_type"], spec.get("offhand_type"),
                                  set(spirit) | set(helpers), log=quiet)
        spirit += spare
        dropped_spirit: list[str] = []
        if spirit:
            report("spirit", ", ".join(spirit))
        # Curses, marks, banners, warcries: kept when they raise the main skill's damage. One
        # that needs a weapon the main hand can't use goes on weapon set 2.
        utility = []
        if not light:
            pob.set_config(**MODE_CONFIG["bossing"])
            utility = optimise_utility(pob, catalog, spec["weapon_type"], boss_metric, item_level=stage.item_level,
                                       swap_weapon=spec.get("boss_weapon_type") if boss_swap else None, log=quiet)
            pob.set_config(**MODE_CONFIG["mapping"])
        # Passives, supports and spirit moved damage and resistances around: re-craft gear to fit. Attribute passives
        # are balanced first, and this pass treats an unmet requirement as costly: an item you can't equip is useless.
        pob.send("balance_attributes")
        if focus != "mapping":
            pob.set_config(**MODE_CONFIG[focus])
            pob.auto_config(focus)
        gear = craft_gear(pob, stage, **weapon, def_weight=dw_gear, mode=focus, metric=focus_metric, goals=goals,
                          log=quiet, attr_weight=0.25)   # a point short costs like 25% damage: usable first
        # The ascendancy was chosen before gear, supports and buffs: spend it again, kept only if the build is better.
        if not light and respend(pob, tree, stage.ascendancy_points, STAT_FIELDS + CLEAR_FIELDS + SPLIT_FIELDS
                                 + ["BleedDPS", "PoisonDPS", "IgniteDPS"] + MINION_AILMENT_FIELDS, focus_metric, dw_tree, goals, log=quiet):
            report("tree", "Ascendancy points spent again for the finished build")
        if focus != "mapping":
            pob.set_config(**MODE_CONFIG["mapping"])
            pob.auto_config("mapping")
        if boss_swap:
            gear += boss_weapon()
        if combo_swap:
            gear += combo_weapon()
        # Safety net: a build must never reserve more spirit than it has. If the gear still came up short, take buffs
        # out (spare-spirit ones first, then the rest from the last chosen) until it fits.
        for name in [*reversed(spare), *reversed([n for n in spirit if n not in spare])]:
            if (pob.calc(["SpiritUnreserved"]).get("SpiritUnreserved") or 0) >= 0:
                break
            gid = next((g["group"] for g in pob.send("groups")["groups"] if g["gems"] and g["gems"][0] == name), None)
            if gid:
                pob.remove_skill(gid)
                spirit.remove(name)
                if name in spare:
                    spare.remove(name)
                dropped_spirit.append(name)
        # Skills the gear grants (a unique's heralds) aren't in that list: turn them off too if still short.
        dropped_spirit += pob.send("fit_spirit").get("off") or []
        # Each socket's jewel for real, now the tree, gems and gear are settled.
        jewels = [] if light else craft_jewels(pob, stage, jewel_score, log=quiet)
        # The passives were chosen before this gear, jewels, marks and buffs: swap weak branches once more.
        if not light:
            if focus != "mapping":
                pob.set_config(**MODE_CONFIG[focus])
                pob.auto_config(focus)
            jewels = final_passives(pob, tree, jewels, stage.points, STAT_FIELDS + CLEAR_FIELDS + SPLIT_FIELDS
                                    + ["BleedDPS", "PoisonDPS", "IgniteDPS"] + MINION_AILMENT_FIELDS, focus_metric,
                                    dw_tree, goals, log=quiet,
                                    # 12-13: each swap try is ~80 s on a full build and the search keeps the first
                                    # improving swap per round, so 120 s gave 1-2 swaps; /Phaph/ Uber needed 7 rounds
                                    # (~15 min) to drop a jewel socket behind 3 dead melee passives.
                                    seconds=900 if stage.key == "end" else 300)
            if focus != "mapping":
                pob.set_config(**MODE_CONFIG["mapping"])
                pob.auto_config("mapping")
        add_trade_info(pob, gear + jewels)
        report("gear", "Gear re-crafted to fit" + (f", {len(jewels)} jewels" if jewels else ""),
               slots=[g.unique.split(",")[0] if g.unique else g.base for g in gear + jewels])

        # Bossing setup: a separate boss skill if the build has one, else a support swap.
        pob.set_config(**MODE_CONFIG["bossing"])
        boss, boss_dps = None, 0.0
        partner, partner_factor = None, 1.0
        weapon_sets = None
        if not light:
            # boss_dps is real single-target damage (not the theme score used to pick supports).
            if boss_group:
                pob.send("set_main", group=boss_group)
                pob.auto_config("bossing")
                boss = optimise_supports(pob, boss_group, boss_skill, slots=slots, metric=boss_metric, log=quiet)[0]
                if boss_swap:
                    # Two weapon sets: give set 2 passives of its own for the boss skill (weaponsets.py).
                    weapon_sets = specialise_set2(pob, boss_group, group, boss_metric, def_weight=dw_tree, log=quiet)
                    pob.send("set_main", group=boss_group)
                boss_dps = total_dps(pob.calc(STAT_FIELDS))
                pob.send("set_main", group=group)
            else:
                pob.auto_config("bossing")
                boss = search_supports(pob, group, skill, "bossing", slots, boss_metric, log=quiet)[0]
                # Setups and extra damage stat sets, as the search ranked it (partners.py)
                raw = pob.calc(STAT_FIELDS)
                boss_out, partner = apply_all(pob, skill, group, raw, STAT_FIELDS, boss.supports)
                boss_dps = total_dps(boss_out)
                partner_factor = boss_dps / max(total_dps(raw), 1e-9)
            for t in triggers:
                t["bossing"] = cast_on_crit(pob, group, find_groups(pob, t["gem"])[0], mode="bossing", gem=t["gem"])
            if combo:
                combo, boss_dps = score_combo(pob, group, setup_group, combo, combo_swap)
                # score_combo works on PoB's raw numbers: give it the same setups / extra stat sets as the plain
                # boss number (partners.py), or a combo build reads ~40% low next to a plain one (2026-11-22).
                boss_dps *= partner_factor
                for k in ("boss_dps", "alone"):
                    if combo.get(k):
                        combo[k] = combo[k] * partner_factor
                if combo.get("boss_gems") and boss:
                    boss.supports = list(combo["boss_gems"][1:])   # the boss setup carries the break supports

        if light and spec.get("_light"):
            # A forced-light end stage (ranking finalists, task 36) still needs a boss number: plain bossing config,
            # the build's own conditions, setups and extra stat sets (partners.py); no boss supports search.
            pob.auto_config("bossing")
            raw = pob.calc(STAT_FIELDS)
            boss_out, partner = apply_all(pob, skill, group, raw, STAT_FIELDS, None)
            boss_dps = total_dps(boss_out)

        if boss_group and not light:
            pob.send("set_main", group=boss_group)
        boss_sources = pob.dps_sources()
        if boss_group and not light:
            pob.send("set_main", group=group)

        # Mapping setup last, so the PoB code and stats are the mapping version.
        pob.set_config(**MODE_CONFIG["mapping"])
        conditions = pob.auto_config("mapping")
        mobility = mobility_skills(catalog, spec["weapon_type"], offhand_type=spec.get("offhand_type"))
        best = (optimise_supports(pob, group, skill, slots=slots, metric=map_metric, log=quiet, shortlist=shortlist) if light
                else search_supports(pob, group, skill, "mapping", slots, map_metric, log=quiet, shortlist=shortlist))[0]
        if not light:
            conditions = pob.auto_config("mapping")   # what the chosen supports keep up
        for t in triggers:
            t["mapping"] = cast_on_crit(pob, group, find_groups(pob, t["gem"])[0], mode="mapping", gem=t["gem"])
            t.pop("group", None)
        clear, clear_dps, clear_notes, clear_gated = None, 0.0, [], None
        if clear_group:
            # The clear skill gets its own supports (none the main skill already uses), scored on clearing.
            pob.send("set_main", group=clear_group)
            pob.auto_config("mapping")
            res = optimise_supports(pob, clear_group, clear_skill, slots=slots, metric=map_metric, log=quiet,
                                    )
            clear = res[0] if res else None
            clear_out = pob.calc(STAT_FIELDS)
            # An opener the clear skill needs (Galvanic Rounds shocks, then Shockburst Shards pulses: partners.py)
            clear_out, clear_gated = apply_gated_sets(pob, clear_skill, clear_group, clear_out, STAT_FIELDS)
            clear_dps = total_dps(clear_out)
            if clear_gated:
                clear_notes.append(f"Clearing routine: {clear_gated['why']}. Fire {clear_gated['setup']} at each "
                                   f"pack before {clear_skill}.")
            pob.send("set_main", group=group)
            conditions = pob.auto_config("mapping")
        alloc = pob.send("allocated")
        used = set(best.supports) | set(boss.supports if boss else []) | set(clear.supports if clear else [])
        skip = {skill, boss_skill, clear_skill, *(spec.get("totems") or {}).values(),
                (combo or {}).get("setup")}   # the combo's setup keeps the supports that break armour fastest
        for t in triggers:
            skip |= {t["gem"], *t.get("spells", [t.get("spell")])}
        skip |= {g[0] for g in helper_groups}
        setups = kit_out(pob, group, spirit, utility + [{"skill": h} for h in helpers], mobility[:1], map_metric, slots,
                         used, log=quiet, skip={n for n in skip if n})
        setups += [{"skill": g[0], "role": "utility", "supports": g[1:]} for g in helper_groups]
        if clear_gated:
            # The opener must be able to shock: no support that stops ailments (Elemental Focus) on it.
            texts = pob.send("gem_texts")["gems"]
            for x in setups:
                if x["skill"] != clear_gated["setup"]:
                    continue
                bad = [s for s in x["supports"] if any(t in (texts.get(s, {}).get("desc") or "").lower()
                                                       for t in ("unable to inflict elemental ailments", "cannot inflict elemental ailments",
                                                                "cannot shock", "unable to shock"))]
                if bad:
                    x["supports"] = [s for s in x["supports"] if s not in bad]
                    gid = next(g["group"] for g in pob.send("groups")["groups"] if g["gems"] and g["gems"][0] == x["skill"])
                    pob.try_skill(gid, [x["skill"], *x["supports"]], ["TotalDPS"], keep_main=True)
        for x in setups:
            if x["skill"] in {d["skill"] for d in defence} or x["skill"] in spare:
                x["role"] = "defence"
        report("kit", f"Supports for {len(setups)} more skills")
        # Every gem is in now: balance attributes once more; if that isn't enough, use lower-level extra gems; and say
        # plainly if anything is still short.
        fit = pob.send("fit_gems")
        # Last spirit check, after every support is in (a support on a spirit skill raises what it reserves).
        for name in pob.send("fit_spirit").get("off") or []:
            if name not in dropped_spirit:
                dropped_spirit.append(name)
        # PoB 1.0 skill-slot limit: the least useful extra skills go (12-12: Kyle's /Phaph/ had 13 groups for 9 slots).
        keep_skills = {skill, boss_skill, clear_skill, *helpers, *(g[0] for g in helper_groups),
                       *(spec.get("totems") or {}).values(), (combo or {}).get("setup")} - {None}
        for t in triggers:
            keep_skills |= {t["gem"]}
        slot_off = fit_skill_slots(pob, keep_skills, map_metric, log=quiet)
        if slot_off:
            setups = [x for x in setups if x["skill"] not in slot_off]
            spirit = [x for x in spirit if (x if isinstance(x, str) else x.get("skill", x.get("name"))) not in slot_off]
            notes_slots = ("Path of Building 1.0 allows only so many skills at once: left out " + ", ".join(slot_off)
                           + " (they added the least).")
        else:
            notes_slots = None
        short = fit.get("short") or {}
        lowered = fit.get("lowered") or {}
        removed = fit.get("removed") or []
        for r in removed:   # supports taken out because the total of their colour is more than the attribute
            for x in setups:
                if x["skill"] == r["skill"] and r["support"] in x["supports"]:
                    x["supports"].remove(r["support"])
                    break
            else:
                if r["skill"] == skill and r["support"] in best.supports:
                    best.supports.remove(r["support"])
        stats = pob.calc(STAT_FIELDS + CLEAR_FIELDS + GOAL_FIELDS + SPLIT_FIELDS + ["BleedDPS", "PoisonDPS", "IgniteDPS"]
                         + MINION_AILMENT_FIELDS)
        stats, extra_note = apply_all(pob, skill, group, stats, list(stats), setups=False)   # extra stat sets
        guide = StageGuide(
            stage=stage.key, name=stage.name, level=stage.level, sockets=slots,
            supports=best.supports,
            notables=[s["node"] for s in tree["steps"] if s["type"] != "Normal"],
            gear=gear, jewels=jewels, stats=stats, dps=total_dps(stats), code=pob.save_code(),
            ailment=spec.get("ailment"),
            boss_supports=boss.supports if boss else [], boss_dps=boss_dps,
            boss_skill=boss_skill, boss_weapon_set=2 if boss_swap else 1,
            clear_skill=clear_skill, clear_supports=clear.supports if clear else [], clear_dps=clear_dps,
            spirit=spirit, conditions=conditions, goals=goals, utility=utility, trigger=triggers[0] if triggers else None,
            triggers=triggers, weapon_sets=weapon_sets, combo=combo,
            mobility=mobility, setups=setups,
            tree_nodes=[int(n) for n in alloc.get("nodes") or []], tree_version=alloc.get("version"),
            tree_order=[{"id": s.get("id"), "name": s["node"], "type": s["type"], "path": s.get("path") or [],
                         "ascendancy": bool(s.get("ascendancy")), "gain": round(s.get("gain_per_point") or 0, 4)}
                        for s in tree["steps"]],
            theme_issues=theme_check(spec, stats, catalog),
            clear=clear_score(stats),
            damage_split=damage_split(stats), sources=pob.dps_sources(), boss_sources=boss_sources,
            skill=skill if skill != spec["skill"] else None,
        )
        guide.notes.extend(notes_for(skill, partner) if partner else notes_for(skill, extra_note))
        if leveling.get(stage_key):
            guide.notes.append(f"Leveling: {skill} for now; the build's skill is {spec['skill']}. Swap to "
                               f"{spec['skill']} when the guide does (the first stage that shows it).")
        else:
            order = ["act1", "act2", "act34", "interludes", "early"]
            last = max((order.index(k) for k in order[:4] if leveling.get(k)), default=None)
            if last is not None and stage_key in order and order.index(stage_key) == last + 1:
                guide.notes.append(f"Swap from {leveling[order[last]]} to {skill} here: it's the build's skill from now on.")
        if stage_key == "end":
            guide.rating = rate(boss_dps or total_dps(stats), guide.clear, stats.get("TotalEHP") or 0)
        if notes_slots:
            guide.notes.append(notes_slots)
        guide.notes.extend(clear_notes)
        if isinstance(lowered, dict) and lowered:
            guide.notes.append("Lower-level gems so the attributes work out: "
                               + ", ".join(f"{n} level {lv}" for n, lv in sorted(lowered.items())))
        if removed:
            guide.notes.append("Fewer supports so the attributes work out (each support needs 5 of its colour's "
                               "attribute): " + ", ".join(f"{r['support']} off {r['skill']}" for r in removed)
                               + ". Add the attribute on gear to put them back.")
        for attr, gap in (short.items() if isinstance(short, dict) else []):
            guide.notes.append(f"Needs {gap:.0f} more {attr} than this setup has: add {attr} on gear or swap a gem.")
        for h in sorted(metas):
            guide.notes.append(f"{h}: {skill} is socketed in it. How often it triggers isn't modelled yet, so the "
                               f"damage shown is {skill} cast normally.")
        if slots == 2:
            guide.notes.append("2 supports per skill at this stage: skill gems start with 2 sockets. A Lesser "
                               "Jeweller's Orb takes them to 3 later in the campaign.")
        elif slots < 5 and slots in SOCKET_ORB:
            guide.notes.append(f"{slots} supports per skill at this stage: skill gems start with 2 sockets and "
                               f"{SOCKET_ORB[slots]} sets them to {slots}. More sockets come in later stages.")
        if weapon_sets:
            guide.notes.append(
                f"Weapon set passives: {weapon_sets['points']} points per set. Set 2 ({boss_skill}) takes "
                f"{', '.join(weapon_sets['set2_only'][:6]) or 'its own passives'} instead of "
                f"{', '.join(weapon_sets['set1_only'][:6])} (those stay on set 1): {weapon_sets['gain']:+.0%} boss damage.")
        if spec.get("combo_note") and stage_key == "end":
            guide.notes.append(spec["combo_note"])
        if combo and combo.get("boss_dps") and combo.get("ailment"):
            guide.notes.append(
                f"Combo: {combo['setup']} applies {combo['ailment']} (about every {combo['time_to_break']:.1f} s), then "
                f"{skill} while it lasts: up {combo['uptime']:.0%} of the fight. Boss damage {combo['boss_dps']:,.0f} vs "
                f"{combo['alone']:,.0f} with {skill} alone (our cycle estimate on PoB's numbers).")
        elif combo and combo.get("boss_dps"):
            extra = [x for x in combo.get("boss_gems") or [] if x.startswith("Armour")]
            who = combo.get("setup") or (f"{skill} itself (with {', '.join(extra)} for bosses)" if extra
                                         else f"{skill} itself (it breaks armour on hit)")
            where = " on weapon set 2" if combo_swap else ""
            guide.notes.append(
                f"Combo: break the boss's armour with {who}{where} (about {combo['time_to_break']:.1f} s), then "
                f"{skill} while it stays broken (12 s): up {combo['uptime']:.0%} of the fight. Boss damage "
                f"{combo['boss_dps']:,.0f} vs {combo['alone']:,.0f} with {skill} alone. Break time and uptime are "
                f"our estimate (Path of Building only knows broken or not).")
        for name in dropped_spirit:
            guide.notes.append(f"{name} is turned off: the gear at this stage doesn't give enough spirit for it.")
        for name in spare:
            guide.notes.append(f"{name} uses spare spirit for defence. Path of Building doesn't count what it does, so "
                               f"it isn't in the numbers.")
        for d in defence:
            guide.notes.append(f"{d['skill']} for defence: {d['ehp']:+.0%} effective HP, {d['dps']:+.0%} damage"
                               + (f" (in place of {d['replaced']})" if d["replaced"] else "") + ".")
        for k in ("unique", "keystone", "support"):
            if spec.get(f"anchor_{k}"):
                why = "picked at random" if spec.get("random") and k == "unique" else "you asked for it"
                guide.notes.append(f"Built around {spec[f'anchor_{k}'].split(',')[0]} ({why}).")
        for it in ([spec["anchor_item"]] if spec.get("anchor_item") else []) + list(spec.get("anchor_items") or []):
            if stage.level >= (it.get("level") or 0):
                guide.notes.append(f"Built around your own {it['name'].split(',')[0]} ({it['slot']}): every other slot is crafted around it.")
        guide.notes += stage_notes(pob.anchor_notes)
        for name, gem in (spec.get("totems") or {}).items():
            guide.notes.append(f"{name} is placed by {gem}: socket {name} in {gem}, and the totems use it.")
        for kind, pick in picked_helpers:
            guide.notes.append(f"You asked for a {kind}: {pick} adds the most to this build, so it's in the skills.")
        for issue in guide.theme_issues:
            guide.notes.append("Off theme: " + issue)
        for k, label in (("FireResist", "fire"), ("ColdResist", "cold"), ("LightningResist", "lightning")):
            if stats.get(k, 0) < stage.res_target:
                guide.notes.append(f"{label} resistance {stats.get(k, 0):.0f}%, aim for {stage.res_target}% here: "
                                   + ("pick up resistance on the gear you find." if light
                                      else "cap it with jewels or by swapping a gear affix."))
        log(f"{stage.name}: {guide.dps:,.0f} mapping DPS, {guide.boss_dps:,.0f} boss DPS")
        if progress:
            progress({"stage": stage_key, "step": "done", "label": f"{guide.dps:,.0f} mapping DPS",
                      "dps": round(guide.dps, 1), "boss_dps": round(boss_dps, 1)})
        return guide


# Support search for extra skills (marks, heralds, movement...). This step is ~37% of an Uber Endgame stage (profile
# 2026-11-19, tools/profile_stage.py), but a lighter beam (1 / top 5) saved only ~3%: the screening dominates.
KIT_BEAM = 3
KIT_TOP_K = 15


FULLY_BROKEN_S = 12.0


def score_ailment_combo(pob: PoB, group: int, setup_group: int, combo: dict, swap: bool) -> tuple[dict, float]:
    """Boss damage of an ailment combo (combo_scan.ailment_combos: e.g. Frost Darts poisons, then Dark Effigy, which
    gains a lot vs Poisoned): t = 1 / the setup's applications per second (+ weapon swap), then the ailment's duration
    of the main skill with the condition on.  DPS = (t x setup DPS + duration x payoff with it) / (t + duration)."""
    from combo_scan import AILMENTS, SWAP_S, _apply_rate
    a = combo["ailment"]
    vars_ = AILMENTS[a]
    off, on = {v: False for v in vars_}, {v: True for v in vars_}
    pob.set_config(**off)
    alone = total_dps(pob.calc(STAT_FIELDS))
    pob.set_config(**on)
    with_it = total_dps(pob.calc(STAT_FIELDS))
    pob.set_config(**off)
    pob.send("set_main", group=setup_group)
    setup_dps = total_dps(pob.calc(STAT_FIELDS))
    per_s, dur = _apply_rate(pob, a)
    pob.send("set_main", group=group)
    if per_s <= 0 or dur <= 0:
        return {**combo, "boss_dps": 0, "alone": round(alone), "note": f"the setup doesn't apply {a.lower()} here"}, alone
    t = 1 / per_s + (SWAP_S if swap else 0.0)
    dps = (t * setup_dps + dur * with_it) / (t + dur)
    if dps <= alone:
        return {**combo, "boss_dps": 0, "alone": round(alone), "note": f"the {a.lower()} setup doesn't pay here"}, alone
    return {**combo, "time_to_break": round(t, 2), "uptime": round(dur / (t + dur), 3), "boss_dps": round(dps),
            "alone": round(alone), "broken": round(with_it), "setup_dps": round(setup_dps)}, dps


def score_combo(pob: PoB, group: int, setup_group: int | None, combo: dict, swap: bool) -> tuple[dict, float]:
    """Boss damage of a setup + payoff combo (Armour Broken), with the combo finder's cycle model on this build:
    T s of the setup (its own damage, armour intact), then 12 s of the main skill on a broken boss.
    An ailment combo (combo["ailment"]) goes to score_ailment_combo."""
    if combo.get("ailment") and setup_group is not None:
        return score_ailment_combo(pob, group, setup_group, combo, swap)
    from combo_scan import break_rate, cycle, self_score, with_break_supports
    if setup_group is None:
        # The main skill breaks armour itself: Armour Break / Armour Demolisher in place of its weakest supports.
        g = next(x for x in pob.send("groups")["groups"] if x["group"] == group)
        gems = [n for n in g["gems"] if n]
        pob.set_config(conditionEnemyArmourBroken=False)
        alone = total_dps(pob.calc(STAT_FIELDS))
        m = with_break_supports(pob, group, gems[0], gems[1:], key=self_score)
        c = cycle(m["dps"], m["break_s"], m["dps_broken"], m["armour"], False)
        pob.set_config(conditionEnemyArmourBroken=False)
        if not c or c["dps"] <= alone:
            pob.try_skill(group, gems, ["TotalDPS"])
            return {**combo, "boss_dps": 0, "alone": round(alone), "note": "breaking armour itself doesn't pay here"}, alone
        return {**combo, "time_to_break": c["time_to_break"], "uptime": c["uptime"], "boss_dps": c["dps"],
                "alone": round(alone), "broken": m["dps_broken"], "boss_gems": m["gems"]}, c["dps"]
    pob.set_config(conditionEnemyArmourBroken=False)
    alone = total_dps(pob.calc(STAT_FIELDS))
    pob.set_config(conditionEnemyArmourBroken=True)
    broken = total_dps(pob.calc(STAT_FIELDS))
    pob.set_config(conditionEnemyArmourBroken=False)
    sg = setup_group or group
    pob.send("set_main", group=sg)
    out = pob.calc(STAT_FIELDS + ["HitChance"])
    setup_dps = total_dps(out)
    per_hit, rate = break_rate(pob.send("armour_break"), out.get("HitChance") or 100)
    armour = pob.send("armour_break").get("enemy_armour") or 0
    pob.send("set_main", group=group)
    c = cycle(setup_dps, rate, broken, armour, swap)
    if not c or c["dps"] <= alone:
        return {**combo, "boss_dps": 0, "alone": round(alone), "note": "the setup doesn't break armour fast enough here"}, alone
    return {**combo, **{"time_to_break": c["time_to_break"], "uptime": c["uptime"]}, "boss_dps": c["dps"],
            "alone": round(alone), "broken": round(broken), "setup_dps": round(setup_dps)}, c["dps"]


# Supports whose skill can't inflict elemental ailments itself (their own text says so). A build set up with one shows
# no chilled / ignited / shocked enemy, so bonuses that need those look worthless to the support search.
AILMENT_BLOCKERS = {"Elemental Focus", "Elemental Armament III"}


def search_supports(pob: PoB, group: int, skill: str, mode: str, slots: int, metric: str, log=lambda *a: None,
                    shortlist: dict | None = None) -> list:
    """optimise_supports, and when its pick blocks ailments a second search with no blockers, each scored with the
    conditions that set itself keeps up. The conditions otherwise stay what the old supports allowed (task 44: Bonestorm
    Lich +42% without Elemental Focus)."""
    res = optimise_supports(pob, group, skill, slots=slots, metric=metric, log=log, shortlist=shortlist)
    best = res[0]
    if not set(best.supports) & AILMENT_BLOCKERS:
        return res
    from goals import FOCUS_FIELDS
    fields = STAT_FIELDS + CLEAR_FIELDS + GOAL_FIELDS + list(FOCUS_FIELDS) + ["BleedDPS", "PoisonDPS", "IgniteDPS"] + MINION_AILMENT_FIELDS

    def settled(supports):
        pob.try_skill(group, [skill, *supports], ["TotalDPS"])
        pob.auto_config(mode)
        return score_of(pob.calc(fields), metric)

    first = settled(best.supports)
    settled([s for s in best.supports if s not in AILMENT_BLOCKERS])   # conditions without the blocker
    other = optimise_supports(pob, group, skill, slots=slots, metric=metric, log=log, exclude=set(AILMENT_BLOCKERS))
    if other and settled(other[0].supports) > first * 1.005:
        return other
    settled(best.supports)
    return res


def fit_skill_slots(pob: PoB, keep: set[str], metric: str, log=lambda *a: None) -> list[str]:
    """PoB 1.0 limits how many skill groups a character can use (SkillSlots; 9 at level 90+ on 12-12 data). Switch off
    the extra skills worth least until the build fits: exact duplicates first, then whichever costs the least
    damage x toughness^0.25. Skills in `keep` (main, clear, boss, the player's asked-for skills) never go.
    Returns the names switched off. PoBs without the rule (allowed 0) are left alone."""
    off: list[str] = []
    fields = STAT_FIELDS + CLEAR_FIELDS

    def value() -> float:
        out = pob.calc(fields)
        return score_of(out, metric) * max(out.get("TotalEHP") or 0, 1) ** 0.25

    while True:
        s = pob.send("skill_slots")
        allowed, used = s.get("allowed") or 0, s.get("used") or 0
        groups = s.get("groups") if isinstance(s.get("groups"), list) else []
        if not allowed or used <= allowed:
            return off
        seen, cands = set(), []
        for g in groups:
            names = g.get("gems") if isinstance(g.get("gems"), list) else []
            head = names[0] if names else ""
            if head in seen and head not in keep:
                cands = [g]   # an exact duplicate of an earlier group: drop it first
                break
            seen.add(head)
        if not cands:
            cands = [g for g in groups if (g.get("gems") or [""])[0] not in keep]
        if not cands:
            log(f"Skill slots: {used} used, {allowed} allowed, and every one left is needed")
            return off
        best = None
        for g in cands:
            pob.send("set_group_enabled", group=g["group"], enabled=False)
            v = value()
            pob.send("set_group_enabled", group=g["group"], enabled=True)
            if best is None or v > best[0]:
                best = (v, g)
        pob.send("set_group_enabled", group=best[1]["group"], enabled=False)
        off.append((best[1].get("gems") or ["?"])[0])
        log(f"Skill slots: {used} used, {allowed} allowed: {off[-1]} switched off")


def kit_out(pob: PoB, main_group: int, spirit: list[str], utility: list[dict], movement: list[str], metric: str,
            slots: int, used: set[str], log=lambda *a: None, skip: set[str] = frozenset()) -> list[dict]:
    """Supports for every skill besides the main one, so the build is complete, not just its main attack.

    Spirit and utility skills (auras, heralds, curses, banners) are scored by what they do for the main skill:
    the main skill stays main while their supports are tried (keep_main). The movement skill gets its own group
    and is scored on uses per second per mana spent. Skills the build gets from its ascendancy, passives or items
    (Life Remnants...) are listed too ("granted"). Any socket the scoring leaves empty is filled with supports made
    for that kind of skill (fit_supports), since PoB can't score what a buff or a remnant support does.
    A support may sit on several skills (PoE 2 allows it); PoB's own warnings stop a lineage support used twice.
    """
    groups = pob.send("groups")["groups"]
    by_skill = {g["gems"][0]: g["group"] for g in groups if g["gems"] and g["group"] != main_group}
    setups = []
    todo = [(n, "spirit") for n in spirit] + [(u["skill"], "utility") for u in utility]
    known = {n for n, _ in todo} | set(skip) | set(movement)
    # (A skill PoB saves without a name, like Thorns, is skipped: there's nothing to show or support.)
    todo += [(n, "granted") for n in by_skill if n and n.strip() and n not in known and not n.startswith(("Weapon", "Default"))]
    for name, role in todo:
        gid = by_skill.get(name)
        if not gid:
            continue
        try:
            # Task 68: a side skill whose own level PoB doesn't count can only score through supports whose effect
            # reaches other skills (a buff, a debuff, exposure): screen just those, not all ~100.
            only = None if side_skill_counts(pob, gid, name, metric) else reaching_supports(pob)
            if only is not None:
                log(f"{name}: its level adds nothing to the main skill, trying only the {len(only)} supports that reach other skills")
            res = optimise_supports(pob, gid, name, slots=slots, metric=metric, keep_main=True, log=log,
                                    beam=KIT_BEAM, top_k=KIT_TOP_K, keep_ehp=KIT_EHP, candidates=only) \
                if only is None or only else []
            chosen = res[0].supports if res else []
        except (PoBError, ValueError):
            chosen = []
        # A support on a spirit skill raises what it reserves: drop supports (last chosen first) until spirit fits,
        # rather than lose the skill itself later.
        if chosen and (pob.calc(["SpiritUnreserved"]).get("SpiritUnreserved") or 0) < 0:
            while chosen:
                chosen = chosen[:-1]
                res = pob.try_skill(gid, [name, *chosen], ["SpiritUnreserved"], keep_main=True)
                if (res["output"].get("SpiritUnreserved") or 0) >= 0:
                    break
        chosen = fit_supports(pob, gid, name, chosen, slots, keep_main=True)
        setups.append({"skill": name, "role": role, "supports": chosen})
    for name in movement:
        gid = pob.add_skill([name], main=False)["group"]
        res = optimise_supports(pob, gid, name, slots=slots, metric="movement", log=log)
        chosen = fit_supports(pob, gid, name, res[0].supports if res else [], slots)
        setups.append({"skill": name, "role": "movement", "supports": chosen})
        pob.send("set_main", group=main_group)
    return setups


_ALONE: set[str] | None = None


def _alone_supports(pob: PoB) -> set[str]:
    """Supports that only work with no other supports on the skill (their text says so: Uhtred's Exodus)."""
    global _ALONE
    if _ALONE is None:
        texts = pob.send("gem_texts")["gems"]
        _ALONE = {n for n, g in texts.items() if g.get("support") and "no other support" in (g.get("desc") or "").lower()}
    return _ALONE


KIT_EHP = 0.9   # share of the toughness a side skill's supports must leave the build
FIT_EHP_LOSS = 0.01   # most toughness one filler support may cost
FIT_MIN = 0.6   # a support counts as made for a skill when the skill type it needs is rarer than 60% of skills


def fit_supports(pob: PoB, group: int, name: str, chosen: list[str], slots: int, keep_main: bool = False) -> list[str]:
    """Fill the sockets the damage search left empty with supports made for this skill (most specific first), as
    long as PoB accepts them (supported, no rule warning). The group ends up holding the result."""
    chosen = list(chosen)
    alone = _alone_supports(pob)
    banned = ({g["name"] for g in pob.list_gems("support") if g.get("lineage")}
              if getattr(pob, "no_lineage", False) else set())
    if any(c in alone for c in chosen):
        return chosen   # e.g. Uhtred's Exodus: only works with no other supports, so the other sockets stay empty
    toughness = pob.calc(["TotalEHP"]).get("TotalEHP") or 0
    fams = {}
    for s in pob.send("fitting_supports", group=group).get("supports") or []:
        fam = s.get("family")
        fams[s["name"]] = "/".join(fam) if isinstance(fam, list) else (fam or s["name"])
        if len(chosen) >= slots:
            break
        if s["name"] in chosen or s["name"] in alone or (s.get("specific") or 0) < FIT_MIN or s["name"] in banned:
            continue
        if fams[s["name"]] in {fams.get(c, c) for c in chosen}:
            continue
        res = pob.try_skill(group, [name, *chosen, s["name"]], ["TotalDPS", "SpiritUnreserved", "TotalEHP"],
                            keep_main=keep_main)
        # Filler only: it must not cost toughness (Atziri's Communion reserves life instead of spirit: 12.6k -> 3.2k EHP).
        ehp = res["output"].get("TotalEHP") or 0
        if res["supported"].get(s["name"]) and not res.get("warnings") \
                and (res["output"].get("SpiritUnreserved") or 0) >= 0 and ehp >= toughness * (1 - FIT_EHP_LOSS):
            chosen.append(s["name"])
            toughness = ehp
    pob.try_skill(group, [name, *chosen], ["TotalDPS"], keep_main=keep_main)
    return chosen


# Stages already built for a spec (the endgame pick builds the winner's Uber stage: generate.endgame_decider), kept
# here so the guide doesn't build it again. Same server process only (generate and guide jobs are threads); lost on
# restart, which just means building it again.
_PREBUILT: dict[str, StageGuide] = {}
_SPEC_SKIP = {"name", "budget", "stages", "leveling", "leveling_why", "_light"}


def prebuilt_key(spec: dict, stage_key: str) -> str:
    import json as _json
    core = {k: v for k, v in spec.items() if k not in _SPEC_SKIP and v not in (None, [], {}, "")}
    return stage_key + "|" + _json.dumps(core, sort_keys=True, default=str)


def stage_from_dict(d: dict) -> StageGuide:
    """A StageGuide saved as JSON (asdict) back as one: the Lodestone handoff (task 82) gives Whetstone the exact Uber
    stage Lodestone built and tested, instead of a prompt to build again (a rebuild can land elsewhere: task 42)."""
    from dataclasses import fields
    names = {f.name for f in fields(StageGuide)}
    slot_names = {f.name for f in fields(SlotPlan)}
    kw = {k: v for k, v in d.items() if k in names}
    for k in ("gear", "jewels"):
        kw[k] = [x if isinstance(x, SlotPlan) else SlotPlan(**{a: b for a, b in x.items() if a in slot_names})
                 for x in kw.get(k) or []]
    return StageGuide(**kw)


def keep_prebuilt(spec: dict, stage_key: str, g: StageGuide) -> None:
    if len(_PREBUILT) > 50:
        _PREBUILT.clear()
    _PREBUILT[prebuilt_key(spec, stage_key)] = g


def build_guide(spec: dict, stages: list[str] | None = None, log=print, progress=None) -> list[StageGuide]:
    """All stages side by side. With progress, each finished stage is also sent at once as a "stage_result"
    event, so the website can show it while the others are still being built."""
    keys = stages or spec.get("stages") or list(STAGE_DEFS)

    def one(k: str) -> StageGuide:
        g = _PREBUILT.pop(prebuilt_key(spec, k), None) or build_stage(spec, k, log, progress)
        if progress:
            progress({"stage": k, "step": "stage_result", "result": asdict(g)})
        return g

    # GUIDE_STAGE_WORKERS (default: every stage at once, ~1 GB of PoB each) lets a tight server build fewer at a time.
    import os
    n = int(os.environ.get("GUIDE_STAGE_WORKERS") or 0) or len(keys)
    with ThreadPoolExecutor(max_workers=min(n, len(keys))) as ex:
        return list(ex.map(one, keys))


def to_markdown(spec: dict, guides: list[StageGuide]) -> str:
    out = [f"# {spec.get('name') or spec['skill']}", "",
           ]
    out.append("| Stage | Level | Mapping DPS | Boss DPS | Life / ES | Effective HP | Res (F/C/L/Chaos) |")
    out.append("|---|---|---|---|---|---|---|")
    for g in guides:
        s = g.stats
        res = "/".join(f"{s.get(k, 0):.0f}" for k in ("FireResist", "ColdResist", "LightningResist", "ChaosResist"))
        boss = f"{g.boss_dps:,.0f}" if g.boss_dps else "-"
        out.append(f"| {g.name} | {g.level} | {g.dps:,.0f} | {boss} | {s.get('Life', 0):,.0f} / "
                   f"{s.get('EnergyShield', 0):,.0f} | {s.get('TotalEHP', 0):,.0f} | {res} |")
    for g in guides:
        out += ["", f"## {g.name}", f"**Mapping:** {spec['skill']} + " + ", ".join(g.supports)]
        if g.clear_skill:
            out.append(f"**Clearing:** {g.clear_skill} + " + ", ".join(g.clear_supports))
        if g.boss_skill:
            where = " (weapon set 2)" if g.boss_weapon_set == 2 else ""
            out.append(f"**Bossing:** {g.boss_skill}{where} + " + ", ".join(g.boss_supports))
        elif g.boss_supports:
            out.append(f"**Bossing swap:** {spec['skill']} + " + ", ".join(g.boss_supports))
        if g.rating:
            r = g.rating
            out.append(f"**Rating: {r['overall']}/10 ({r['label']})**: damage {r['damage']}, clear {r['clear']}, "
                       f"toughness {r['toughness']}")
        if g.spirit:
            out.append("**Spirit:** " + ", ".join(g.spirit))
        if g.utility:
            out.append("**Utility:** " + ", ".join(
                f"{u['skill']}" + (f" (weapon set 2, {u['weapon']})" if u["weapon_set"] == 2 else "") + f" {u['gain']:+.0%}"
                for u in g.utility))
        for t in g.triggers or ([g.trigger] if g.trigger else []):
            m, b = t.get("mapping") or {}, t.get("bossing") or {}
            out.append(f"**{t.get('gem', 'Cast on Critical')}:** {', '.join(t.get('spells') or [t['spell']])}"
                       + (f" + {', '.join(t['supports'])}" if t['supports'] else "")
                       + f", about {m.get('trigger_dps', 0):,.0f} mapping / {b.get('trigger_dps', 0):,.0f} boss DPS on top"
                       + " (Whetstone's estimate, not Path of Building's)")
        if g.mobility:
            out.append("**Movement skill:** " + " or ".join(g.mobility))
        if g.goals:
            out.append("**Also optimised for:** " + ", ".join(GOAL_LABELS[x] for x in g.goals))
        if g.conditions:
            out.append("**Assumed in combat:** " + "; ".join(f"{condition_label(c['var'])} ({c['why']})" for c in g.conditions))
        if g.notables:
            out.append("**Key passives:** " + ", ".join(g.notables))
        out.append("\n**Gear** (affixes in priority order):")
        for p in g.gear:
            if p.unique:
                out.append(f"- **{p.slot}**: {p.unique} (unique)")
            else:
                out.append(f"- **{p.slot}**: {p.base}. " + ("; ".join(p.affixes) or "base only"))
        if g.jewels:
            out.append("\n**Jewels** (one per socket):")
            for p in g.jewels:
                out.append(f"- **{p.slot}**: " + (f"{p.unique} (unique)" if p.unique
                                                   else f"{p.base}. " + "; ".join(p.affixes)))
        for n in g.notes:
            out.append(f"- Note: {n}")
        out.append(f"\nPoB code: `{g.code}`")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", help="JSON build spec")
    ap.add_argument("--stages", help="comma list, e.g. early,end")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    spec = json.load(open(args.spec))
    stages = args.stages.split(",") if args.stages else None
    guides = build_guide(spec, stages, log=lambda *a: None)
    if args.json:
        print(json.dumps([asdict(g) for g in guides], indent=2))
    else:
        print(to_markdown(spec, guides))


if __name__ == "__main__":
    main()
