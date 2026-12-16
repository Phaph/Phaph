"""Top builds page data (Kyle 2026-12-11): /top-builds lists the strongest saved Whetstone guides, the "10 most
broken builds" first, then up to 3 per class, plus untested 1.0 theory builds as placeholders until real 1.0 guides
replace them. Re-run after every engine / PoB update and whenever a stronger guide is saved (NIGHT_TASKS rule).

  docker exec -i phaph-app-1 python - export < engine/tools/top_builds.py > /tmp/guides.json
  python engine/tools/top_builds.py build /tmp/guides.json          (writes api/static/top_builds.json)

Ranking: Uber Endgame boss DPS from the guide (PoB's numbers through our engine, not tested in game). A build needs
at least MIN_EHP effective HP to make the top 10, so a glass cannon can't top the list. One entry per
ascendancy + skill + weapon (the strongest save). Per class: 3 different main skills.
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] if __file__ != "<stdin>" and len(Path(__file__).resolve().parents) > 2 else Path(".")
OUT = ROOT / "api" / "static" / "top_builds.json"
THEORY = ROOT / "engine" / "data" / "breaker" / "finalists_1_0_deep.json"
MIN_EHP = 15000
TOP_N = 10
PER_CLASS = 3
THEORY_N = 10

CLASSES = {
    "Witch": ["Infernalist", "Blood Mage", "Lich", "Abyssal Lich"], "Ranger": ["Deadeye", "Pathfinder"],
    "Duelist": ["Master at Arms", "Knight"], "Shadow": ["Assassin", "Infiltrator"],
    "Warrior": ["Titan", "Warbringer", "Smith of Kitava"], "Sorceress": ["Stormweaver", "Chronomancer", "Disciple of Varashta"],
    "Huntress": ["Amazon", "Spirit Walker", "Ritualist"], "Mercenary": ["Tactician", "Witchhunter", "Gemling Legionnaire"],
    "Monk": ["Martial Artist", "Invoker", "Acolyte of Chayula"], "Druid": ["Oracle", "Shaman"],
}
CLASS_OF = {a: c for c, ascs in CLASSES.items() for a in ascs}
# Engine versions are stored on jobs since 2026-11-18; older guides came before many fixes (Hexblast's usage limit,
# ailment uptime, triggered sub-skills...), so their numbers may be off and the page says so.
OLD_ENGINE = "before 2026-11-18"
# Skills whose pre-2026-11-18 numbers are known wrong (Hexblast had no usage limit: 394a69a): left off the page.
KNOWN_WRONG_BEFORE_1118 = {"Hexblast"}
# Skills that cost Runic Ward (PoB data, 2026-12-11): PoB priced them at full rate with no Ward at all (the #1 here,
# Skyfall Infernalist, cost 899 Ward a cast with 0 Ward). runner.lua's Ward limit fixed it in engine WARD_FIX; guides
# saved before it are left off until rebuilt.
WARD_FIX = "2026-12-11.6"
WARD_COST = {"animus splinters", "bitter dead", "conductive runes", "detonate living", "falling blade", "fist of kalguur",
             "fragments of the past", "frostflame nova", "grim pillars", "hollow shell", "manifest rune",
             "nature's exchange", "powered by verisium", "rain of blades", "refutation", "repulsion wave", "repulsion",
             "runeforged blades", "runic reprieve", "skyfall", "transmutation explosion", "triskelion cascade",
             "voltaic barrier", "wardbound minions"}
# Skills that need Glory from something other than Ward (Heavy Stuns, freezes, elemental / chaos hits...): PoB doesn't
# model Glory at all and prices them cast back to back, and no engine rule limits them yet. Left off the page.
GLORY_UNMODELLED = {"hammer of the gods", "spear of solaris", "walking calamity", "starborn onslaught", "apocalypse",
                    "archon of chayula", "ancestral cry"}
# Supercharged Slam's 1 s release (1.0 data) was left out of its hit time before engine 2026-12-15.11 (~20-27% too
# high): older Slam guides are known wrong (12-15: the old Gemling guide 3,540,506 vs 2,931,059 rebuilt).
SLAM_FIX = "2026-12-15.11"
# Plasma Blast's 2 s charge: PoB 0.26.0 has it natively and runner added its own too (12-14 to 12-16.2): too LOW.
PLASMA_ONCE_FIX = "2026-12-16.2"


# Skills PoB's 1.0 export removed (catalog_diff 0.23.1 -> PoB dev d6633d64, 2026-12-11): no 1.0 build can use them.
REMOVED_1_0 = {"galvanic shards", "mirage archer", "shockburst rounds", "spiraling conspiracy"}

# Flameblast on 1.0 data (no cooldown): engines before FLAMEBLAST_FIX priced a blast without its 0.6 s release
# (runner.lua, 2026-12-12): ~19% too much DPS on a naked level 70 test. Same cut-off for Arohongui's Bloodmoon (priced
# one impact per cast, 66e88f1). Shown with a caveat until rebuilt.
def _ev(v) -> tuple:
    """Engine version "2026-12-12.10" -> ("2026-12-12", 10), so .10 sorts after .9 (plain text sorts it before);
    missing or a label (theory rows) -> lowest. Same as provisional._ev."""
    if not v:
        return ("", -1)
    day, _, n = str(v).partition(".")
    return (day, int(n) if n.isdigit() else -1)


FLAMEBLAST_FIX = "2026-12-12.3"
BLOODMOON_FIX = "2026-12-12.4"   # 12.3 still let the moon skip its cooldown / cast time (4c495ed)
# Saved 1.0 guides PoB overrated through damage that isn't steady: Armour Explosion / Implosion (only on a Fully Broken
# enemy; 12.7), Deadly Resolve (only when you are hit; 12.8), Dismember's Flesh Chunks (only on a killing blow) and
# crossbow "Load ..." skills priced as a second attack (12.9). Full DPS of the saved Uber stage, engine 12-12.6 runner
# vs 12.9 (12-12, live PoB dev 76a451c4); the other 47 saved 1.0 guides moved under 2%.
# (skill, ascendancy): (% too high, first engine without the problem)
ARMOUR_TRIGGER_OVERRATED = {("Stormblast Bolts", "Gemling Legionnaire"): (91, "2026-12-12.9"),
                            ("Flame Breath", "Invoker"): (83, "2026-12-12.8"),
                            ("Flicker Strike", "Gemling Legionnaire"): (46, "2026-12-12.7"),
                            ("Supercharged Slam", "Ritualist"): (35, "2026-12-12.8"),
                            ("Plasma Blast", "Infiltrator"): (12, "2026-12-12.9"),
                            ("Galvanic Rounds", "Deadeye"): (10, "2026-12-12.9"),
                            ("Candlemaker's Incinerate", "Infernalist"): (10, "2026-12-12.8"),
                            ("Rapid Shot", "Deadeye"): (8, "2026-12-12.9")}

# 12-13 (engine 2026-12-13.1): Elemental Discharge counted as nothing. Measured on the saved 1.0 guides' Uber stage,
# Full DPS on the 12.11 runner vs the fixed one: Candlemaker 1,337,142 -> 680,803 (with the 12.8 fix: 1,490,644 saved ->
# 680,803 = -54%); Bloodmoon 7 of 19 Uber stages -36% to -49% (the rest have no Discharge at Uber; Mid -32% to -50%).
ELEMENTAL_DISCHARGE_FIX = "2026-12-13.1"

# 12-13 (engine 2026-12-13.5, Kyle's /Phaph/ audit): Mana Burst's Mana Flare (full-mana trigger), Herald of Blood's
# on-kill explosion and Gouge's Flesh Chunks without a bleed chance counted as nothing. Uber Full DPS of the saved
# guides, 13.4 runner vs 13.5 (bossing config): the 4 below drop; Rapid Shot / Galvanic Deadeye, Stampede Invoker,
# Duplicity / Dagger Stab Assassin, Wind Serpent's Fury Gemling are unchanged at Uber (Mana Burst only earlier).
FAKE_TRIGGER_FIX = "2026-12-13.5"
PLASMA_FIX = "2026-12-14.1"   # +2.00 s added attack time (Kyle's screenshot of the tooltip)
FAKE_TRIGGER_OVERRATED = {("Flame Breath", "Invoker"): 64, ("Flicker Strike", "Gemling Legionnaire"): 33,
                          ("Stormblast Bolts", "Gemling Legionnaire"): 30, ("Cobra Lash", "Assassin"): 13}
ELEMENTAL_DISCHARGE_OVERRATED = {"candlemaker's incinerate": "About 54%",
                                 "arohongui's bloodmoon": "Up to about 50%"}


def caveat(skill: str | None, engine: str | None, old_data: bool = False, asc: str | None = None) -> str | None:
    version = engine if (engine or "").startswith("20") else ""   # theory rows carry a label, not a version
    if (skill or "").lower() == "plasma blast":   # every PoB so far (0.23.1 and 1.0 dev) leaves out its charge
        if _ev(version) < _ev(PLASMA_FIX):
            return ("Far too high: built before the engine counted Plasma Blast's charge (the game's tooltip: "
                    "+2.00 s added attack time). Being rebuilt.")
        if _ev(version) < _ev(PLASMA_ONCE_FIX):
            return None   # the 2 s counted twice (PoB 0.26.0's own + ours): too LOW, flagged "underrated" in build()
        return ("Counts Plasma Blast's +2.00 s charge (PoB 0.26.0's data; the game's tooltip says the same at level "
                "14); shortened by attack speed as PoB does: not checked in game.")
    if old_data:
        return None
    if (skill or "").lower() == "flameblast" and _ev(version) < _ev(FLAMEBLAST_FIX):
        return ("Probably ~19% too high (estimate): built before the engine counted Flameblast's 0.6 s release "
                "after each blast (1.0 has no cooldown). Will be rebuilt.")
    if (skill or "").lower() == "arohongui's bloodmoon" and _ev(version) < _ev(BLOODMOON_FIX):
        return ("Far too high: built before the engine knew only one Bloodmoon exists at a time (one impact per "
                "1.3 s moon, not one per cast; -70% on a naked level 70 test, more with cast speed; engine 12-12.3 also let it skip its "
                "cooldown). Will be rebuilt.")
    if (skill or "").lower() in ELEMENTAL_DISCHARGE_OVERRATED and _ev(version) < _ev(ELEMENTAL_DISCHARGE_FIX):
        return (f"{ELEMENTAL_DISCHARGE_OVERRATED[(skill or '').lower()]} too high (measured on the saved builds): Path "
                "of Building fired the Elemental Discharge support on every hit, but it only fires by consuming an "
                "ignite, shock or freeze, and the supported spell can't apply them itself. Will be rebuilt.")
    pct = FAKE_TRIGGER_OVERRATED.get((skill, asc), 0)
    if pct and _ev(version) < _ev(FAKE_TRIGGER_FIX):
        return (f"About {pct}% too high (measured on the saved build): Path of Building counted Mana Burst's flare "
                "every second (it needs full mana), Herald of Blood's explosion (only on a kill) and Gouge's Flesh "
                "Chunks without any bleeding. Being rebuilt.")
    pct, fixed_in = ARMOUR_TRIGGER_OVERRATED.get((skill, asc), (0, ""))
    if pct and _ev(version) < _ev(fixed_in):
        return (f"About {pct}% too high (measured on the saved build): Path of Building counted a triggered support "
                "on every hit or a crossbow reload as a second attack (Armour Explosion / Implosion fire only on a "
                "Fully Broken enemy, Deadly Resolve only when you are hit, Dismember only on a killing blow). Will be "
                "rebuilt.")
    return None


def known_wrong(skill: str | None, engine: str | None) -> bool:
    s = (skill or "").lower()
    if s in GLORY_UNMODELLED:
        return True
    if s == "supercharged slam" and (not engine or _ev(engine) < _ev(SLAM_FIX)):
        return True
    return s in WARD_COST and (not engine or _ev(engine) < _ev(WARD_FIX))


def _num(v):
    """Stage "clear" is the clear DPS when the build has no separate clear skill (clear_dps 0)."""
    return v if isinstance(v, (int, float)) else None


def export() -> None:
    """Runs inside the app container: every finished guide's Uber Endgame numbers."""
    import sqlite3
    c = sqlite3.connect("/data/jobs.sqlite3")
    out = []
    for jid, req, res, ev, fin, gp, pv in c.execute(
            "select id, request, result, engine_version, finished, game_patch, pob_version from jobs "
            "where kind='guide' and status='done'"):
        q, r = json.loads(req), json.loads(res or "{}")
        sp = r.get("spec") or q.get("spec") or {}
        end = [s for s in r.get("stages") or [] if s.get("stage") == "end"]
        if not end:
            continue
        e = end[0]
        st = e.get("stats") or {}
        out.append({"id": jid, "cls": sp.get("class"), "asc": sp.get("ascendancy"), "skill": sp.get("skill"),
                    "weapon": sp.get("weapon_type"), "boss": e.get("boss_dps") or e.get("dps"), "clear": e.get("clear_dps") or _num(e.get("clear")),
                    "ehp": st.get("TotalEHP"), "life": st.get("Life"), "es": st.get("EnergyShield"),
                    "boss_skill": e.get("boss_skill"), "engine": ev, "pob": pv, "patch": gp, "finished": fin,
                    "source": q.get("source")})   # set on Lodestone handoffs (task 82)
    json.dump(out, sys.stdout)


# Guides saved before the engine told caster staffs from quarterstaffs say "Staff" for both: these attacks need a
# quarterstaff, so they are read as one.
QUARTERSTAFF_ATTACKS = {"Flicker Strike", "Killing Palm", "Tempest Flurry", "Whirling Assault", "Falling Thunder",
                        "Ice Strike", "Glacial Cascade", "Tempest Bell", "Wind Blast", "Charged Staff", "Staggering Palm"}


def weapon_ok(g: dict) -> bool:
    if g.get("weapon") == "Staff" and g.get("skill") in QUARTERSTAFF_ATTACKS:
        g["weapon"] = "Quarterstaff"
    rules = json.loads((ROOT / "engine" / "data" / "class_weapons.json").read_text())
    cls = g.get("cls") or CLASS_OF.get(g.get("asc"))
    r = rules["classes"].get(cls)
    if not r:
        return True
    ok = set(r["intended"]) | set(r.get("close") or []) | set((rules.get("ascendancies", {}).get(g.get("asc")) or {}).get("extra") or [])
    return g.get("weapon") in ok


def _entry(g: dict) -> dict:
    return {"kind": "guide", "link": f"/?b={g['id']}", "class": g["cls"] or CLASS_OF.get(g["asc"]), "ascendancy": g["asc"],
            "skill": g["skill"], "weapon": g["weapon"], "boss_dps": round(g["boss"] or 0), "clear_dps": round(g["clear"] or 0) or None,
            "ehp": round(g["ehp"] or 0), "boss_skill": g.get("boss_skill"), "engine": g.get("engine") or OLD_ENGINE,
            "data": "0.5 (pre-1.0)" if (g.get("patch") or "0_5") < "1_0" else g["patch"].replace("_", "."),
            "tested": "PoB through our engine; not tested in game",
            "old": not g.get("engine"), "lodestone": bool(g.get("source"))}


def theory_rows() -> list[dict]:
    if not THEORY.exists():
        return []
    d = json.loads(THEORY.read_text())
    rows = []
    for weapon, w in (d.get("weapons") or {}).items():
        for key, r in (w.get("finalists") or {}).items():
            skill, _, asc = key.partition(" | ")
            if not r.get("boss_dps") or known_wrong(skill, None) or skill.lower() in REMOVED_1_0:
                continue   # theory rows were all built before the Ward limit
            rows.append({"kind": "theory", "link": None, "class": CLASS_OF.get(asc), "ascendancy": asc, "skill": skill,
                         "weapon": weapon, "boss_dps": round(r["boss_dps"]), "clear_dps": round(r.get("clear") or 0) or None,
                         "ehp": None, "engine": "Lodestone finalists, " + ("deep search" if d.get("deep") else "search"),
                         "data": "0.5 data patched with the 1.0 notes (provisional)",
                         "tested": "UNTESTED theory: no real 1.0 PoB yet, no guide yet"})
    rows.sort(key=lambda x: -x["boss_dps"])
    seen, out = set(), []
    for r in rows:
        k = (r["ascendancy"], r["skill"])
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out[:THEORY_N]


PROVISIONAL = ROOT / "engine" / "data" / "breaker" / "provisional_1_0.json"


def provisional_rows(theory: list[dict]) -> list[dict]:
    """Theory rows + every other provisional 1.0 build (tools/provisional.py), each with its Whetstone guide once built
    (Kyle 2026-12-11: every new build gets a guide page). A built row shows the guide's own numbers (one gear-slot
    order, so they can differ from the Lodestone search's best-of-3 theory number, kept as search_boss_dps)."""
    prov = json.loads(PROVISIONAL.read_text())["builds"] if PROVISIONAL.exists() else {}
    out, used = [], set()
    for r in theory:
        key = f"{r['skill']} | {r['ascendancy']} | {r['weapon']}"
        b = prov.get(key)
        if b:
            used.add(key)
            r = {**r, **_prov_fields(b), "search_boss_dps": r["boss_dps"]}
            if b.get("status") == "imported":
                r.update(boss_dps=b.get("boss_dps"), clear_dps=b.get("clear_dps") or None, ehp=b.get("ehp"))
        out.append(r)
    for key, b in prov.items():
        if key in used or b["spec"]["skill"].lower() in REMOVED_1_0:
            continue
        s = b["spec"]
        weapon = "Quarterstaff" if s.get("weapon_subtype") == "Warstaff" else s["weapon_type"]
        out.append({"kind": "provisional", "class": s["class"], "ascendancy": s["ascendancy"], "skill": s["skill"],
                    "weapon": weapon, "boss_dps": b.get("boss_dps"), "clear_dps": b.get("clear_dps") or None,
                    "ehp": b.get("ehp"), **_prov_fields(b)})
    for r in out:   # 1.0-data rows only (0.5 guides: Flameblast still had its cooldown)
        c = caveat(r["skill"], r.get("engine"), asc=r.get("ascendancy"))
        if c:
            r["caveat"] = c
    out.sort(key=lambda x: -(x.get("boss_dps") or 0))
    return out


def _prov_fields(b: dict) -> dict:
    done = b.get("status") == "imported"
    return {"link": b.get("link") if done else None, "pending": not done and b.get("status") != "failed",
            "data": b.get("data"), "engine": b.get("engine") or "", "provisional": True,
            "tested": "Provisional 1.0 build, before Path of Building's 1.0 release; not tested in game"}


# Kyle 2026-12-16: the page shows only builds checked on Path of Building's 1.0 release (0.26.0, out 12-14) with
# 1.0 game data. Pre-1.0 guides, provisional builds on PoB dev / our own exports and theory rows are left off.
RELEASE_POB = (0, 26, 0)


def on_release_pob(pob: str | None, patch: str | None) -> bool:
    """Live guides store pob "0.26.0" + patch "1_0"; provisional imports store the label, e.g.
    "provisional: PoB 0.26.0 (1.0 release), engine ..." + patch "1_0_provisional". PoB dev builds name a commit or
    an older version ("PoB dev 0.24.0 code + our export"), so they don't pass."""
    if not (patch or "").startswith("1_0") or " dev " in f" {pob or ''} ":
        return False
    m = re.search(r"(?<![\d.])(\d+)\.(\d+)\.(\d+)(?![\d.])", pob or "")
    return bool(m) and tuple(int(x) for x in m.groups()) >= RELEASE_POB


def build(guides_file: str) -> None:
    guides = json.loads(Path(guides_file).read_text())
    best: dict[tuple, dict] = {}
    for g in guides:
        if not g.get("asc") or not g.get("skill"):
            continue
        if not on_release_pob(g.get("pob"), g.get("patch")):
            continue
        g["_off_class"] = not weapon_ok(g)   # Whetstone's class-weapon rule (data/class_weapons.json): off the ranked lists, kept for all_by_class
        if not g.get("engine") and g["skill"] in KNOWN_WRONG_BEFORE_1118:
            continue   # saved before the fix that changed its numbers: known to be wrong, not just old
        if known_wrong(g["skill"], g.get("engine")):
            continue   # Ward cost not paid before WARD_FIX / Glory not modelled: known to be wrong
        k = (g["asc"], g["skill"], g["weapon"])
        if k not in best or (g["boss"] or 0) > (best[k]["boss"] or 0):
            best[k] = g
    entries = sorted(({**_entry(g), **({"off_class": True} if g["_off_class"] else {})} for g in best.values()),
                     key=lambda e: -e["boss_dps"])
    for e in entries:   # 1.0-data guides only (0.5 data: Flameblast had its cooldown, no Bloodmoon)
        c = caveat(e["skill"], e["engine"], old_data=e["data"].startswith("0.5"), asc=e.get("ascendancy"))
        if c:
            e["caveat"] = c
    for e in entries:   # 12-16 (54c9c59e): PoB 0.26.0's own Plasma Blast charge + runner's = counted twice before PLASMA_ONCE_FIX
        if "Plasma Blast" in (e["skill"], e.get("boss_skill")) and _ev(e["engine"]) < _ev(PLASMA_ONCE_FIX):
            e["underrated"] = ("Plasma Blast's 2 s charge was counted twice before engine " + PLASMA_ONCE_FIX + ", so this "
                               "guide's numbers are too LOW where Plasma Blast is used (here: boss DPS). Being rebuilt.")
    # Kyle 12-16: class pages (/mercenary) list EVERY release-PoB guide of the class, off-class weapons too (Lodestone
    # has no class rules: Kyle 11-22), flagged off_class; the ranked lists below keep Whetstone's class-weapon rule.
    all_by_class = {cls: [e for e in entries if e["class"] == cls] for cls in CLASSES}
    entries = [e for e in entries if not e.get("off_class")]
    # far off (Bloodmoon, -70%+): left off the ranked lists like the Ward-cost guides; still listed with its caveat below
    entries = [e for e in entries if not (e.get("caveat") or "").startswith("Far")]
    top = [e for e in entries if e["ehp"] >= MIN_EHP][:TOP_N]
    by_class = {}
    for cls in CLASSES:
        picked, skills = [], set()
        for e in entries:
            if e["class"] == cls and e["skill"] not in skills:
                picked.append(e)
                skills.add(e["skill"])
            if len(picked) == PER_CLASS:
                break
        by_class[cls] = picked
    out = {"updated": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "min_ehp": MIN_EHP,
           "classes": CLASSES, "top": top, "by_class": by_class, "all_by_class": all_by_class, "theory": [],   # Kyle 12-16: release-PoB builds only
           "release_only": "Path of Building 0.26.0 (1.0 release) or later, 1.0 game data",
           "note": "Numbers are Path of Building's 1.0 release, calculated by our engine; none are tested in game."}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    write_phaph()
    print(f"wrote {OUT}: top {len(top)}, classes {sum(len(v) for v in by_class.values())} entries, theory {len(out['theory'])}")


PHAPH_OUT = ROOT / "api" / "static" / "Phaph" / "build.json"


def write_phaph() -> None:
    """Kyle's own league build (/Phaph/, Kyle 2026-12-12: "keep it up to date for me"): the provisional entry flagged
    "phaph" (tools/provisional.py). The page reads this file; a rebuild swaps in the newer guide when it is done."""
    prov = json.loads(PROVISIONAL.read_text())["builds"] if PROVISIONAL.exists() else {}
    for key, b in prov.items():
        if not b.get("phaph"):
            continue
        s, done = b["spec"], b.get("status") == "imported"
        rb = b.get("replaced_by") or {}
        PHAPH_OUT.parent.mkdir(parents=True, exist_ok=True)
        PHAPH_OUT.write_text(json.dumps({
            "skill": s["skill"], "ascendancy": s["ascendancy"], "class": s["class"], "weapon": s["weapon_type"],
            "clear_skill": s.get("clear_skill"), "with_skills": (s.get("with_skills") or []) + [" + ".join(g) for g in s.get("helper_groups") or []],
            "source": b.get("source"),
            "link": b.get("link") if done else None, "building": (not done and b.get("status") != "failed") or bool(rb),
            "failed": b.get("status") == "failed", "boss_dps": b.get("boss_dps"), "clear_dps": b.get("clear_dps"),
            "ehp": b.get("ehp"), "engine": b.get("engine") or "", "data": b.get("data"),
            "caveat": caveat(s["skill"], b.get("engine"), asc=s["ascendancy"]) if done else None,
            "updated": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())}, indent=1) + "\n")
        return


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "export":
        export()
    elif cmd == "build":
        build(sys.argv[2])
    else:
        print(__doc__)
