"""Summarise a pathofexile-dat table export (PC_TODO job 9b): gems first, then classes / ascendancies, tree, uniques, bases.

    python engine/tools/preload/summarize.py <tables/English dir> <out dir> [--pob-gems <PoB src/Data/Gems.lua>]

Writes to <out dir>:
  gems.json     every skill gem: name, gem type, colour, attribute split, tags, and per granted effect: support or
                not, skill name + description, cast time, skill types, constant stats, and per level: added stats,
                float stats, base multiplier, crit, cost, reservation (stat ids as in Stats.dat, values raw).
  passives.json passive nodes with stats (ids + values), ascendancy name, keystone / notable flags.
  uniques.txt   unique item names (Words.dat wordlist 6) and the mods with generation type "unique" (ids + stat ids).
  bases.json    item bases: name, item class, drop level, implicit mod ids, tags.
  summary.txt   counts, classes, ascendancies per class, gem names not in PoB's Gems.lua (= new since PoB's data)
                and not in data/reveal_1_0/skills.json, plus rows that look like junk (a schema mismatch).
Read only; no network. Stat text needs the .csd files (ggfiles.mjs); not translated here.
"""
import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def load(d, name):
    p = os.path.join(d, name + ".json")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def at(table, i):
    if table is None or i is None or not isinstance(i, int) or i < 0 or i >= len(table):
        return None
    return table[i]


def junk_text(s):
    """A schema mismatch reads strings out of the wrong offsets: control characters or replacement chars."""
    return isinstance(s, str) and bool(re.search(r"[\x00-\x08\x0e-\x1f�]", s))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tables")
    ap.add_argument("out")
    ap.add_argument("--pob-gems", help="PoB src/Data/Gems.lua, to list gem names PoB doesn't have yet")
    ap.add_argument("--baseline", help="gems.json from an older game version (0.5): lists gems added / removed / changed")
    a = ap.parse_args()
    T = lambda n: load(a.tables, n)
    os.makedirs(a.out, exist_ok=True)
    junk = Counter()

    stats = T("Stats") or []
    sid = lambda i: (at(stats, i) or {}).get("Id", f"#{i}")
    bit = T("BaseItemTypes") or []
    iclass = T("ItemClasses") or []
    gem_tags = T("GemTags") or []
    gfx = T("GemEffects") or []
    ge = T("GrantedEffects") or []
    act = T("ActiveSkills") or []
    ast = T("ActiveSkillType") or []
    sets = T("GrantedEffectStatSets") or []
    gepl = T("GrantedEffectsPerLevel") or []
    sspl = T("GrantedEffectStatSetsPerLevel") or []

    per_level = defaultdict(dict)
    for r in gepl:
        per_level[r["GrantedEffect"]][r["Level"]] = r
    set_levels = defaultdict(dict)
    for r in sspl:
        set_levels[r["StatSet"]][r["GemLevel"]] = r

    def effect(i):
        g = at(ge, i)
        if not g:
            return None
        s = at(act, g.get("ActiveSkill")) or {}
        st = at(sets, g.get("StatSet")) or {}
        levels = {}
        for lvl in sorted(set(per_level[i]) | set(set_levels[g.get("StatSet")])):
            p = per_level[i].get(lvl, {})
            q = set_levels[g.get("StatSet")].get(lvl, {})
            levels[lvl] = {
                "stats": {sid(k): v for k, v in zip(q.get("AdditionalStats", []), q.get("AdditionalStatsValues", []))},
                "float_stats": {sid(k): v for k, v in zip(q.get("FloatStats", []), q.get("FloatStatsValues", []))},
                "base_multiplier": q.get("BaseMultiplier"),
                "spell_crit": q.get("SpellCritChance"), "attack_crit": q.get("AttackCritChance"),
                "cost": p.get("CostAmounts"), "reservation": p.get("Reservation"),
                "cooldown": p.get("Cooldown"), "attack_speed_mult": p.get("AttackSpeedMultiplier"),
                "actor_level": q.get("ActorLevel", p.get("ActorLevel")),
            }
        name = s.get("DisplayedName")
        if junk_text(name) or junk_text(g.get("Id")):
            junk["GrantedEffects/ActiveSkills"] += 1
        return {
            "id": g.get("Id"), "support": g.get("IsSupport"), "skill": name, "description": s.get("Description"),
            "cast_time_ms": g.get("CastTime"),
            "skill_types": [(at(ast, t) or {}).get("Id", t) for t in s.get("ActiveSkillTypes", [])],
            "implicit_stats": [sid(k) for k in st.get("ImplicitStats", [])],
            "constant_stats": {sid(k): v for k, v in zip(st.get("ConstantStats", []), st.get("ConstantStatsValues", []))},
            "levels": levels,
        }

    gems = []
    for g in T("SkillGems") or []:
        b = at(bit, g.get("BaseItemType")) or {}
        name = b.get("Name")
        if junk_text(name):
            junk["SkillGems/BaseItemTypes"] += 1
        effs = []
        for e in g.get("GemEffects", []):
            fx = at(gfx, e) or {}
            effs.append({
                "gem_effect": fx.get("Id"), "support_name": fx.get("SupportName"), "support_text": fx.get("SupportText"),
                "tags": [(at(gem_tags, t) or {}).get("Id", t) for t in fx.get("GemTags", [])],
                "granted": effect(fx.get("GrantedEffect")),
                "additional": [effect(x) for x in fx.get("AdditionalGrantedEffects", [])],
            })
        gems.append({
            "name": name, "base_id": b.get("Id"), "gem_type": g.get("GemType"), "colour": g.get("GemColour"),
            "str": g.get("StrengthRequirementPercent"), "dex": g.get("DexterityRequirementPercent"),
            "int": g.get("IntelligenceRequirementPercent"), "tier": g.get("Tier"), "min_level": g.get("MinLevelReq"),
            "unused": bool(name and "[DNT" in name), "effects": effs,
        })
    with open(os.path.join(a.out, "gems.json"), "w", encoding="utf-8") as f:
        json.dump(gems, f, ensure_ascii=False, separators=(",", ":"))

    # classes and ascendancies
    chars = T("Characters") or []
    ascs = T("Ascendancy") or []
    by_class = defaultdict(list)
    for x in ascs:
        c = at(chars, x.get("Character"))
        by_class[(c or {}).get("Name", f"class #{x.get('Character')}")].append(
            x.get("Name") + (" (disabled)" if x.get("Disabled") else ""))

    # passives
    asc_name = lambda i: (at(ascs, i) or {}).get("Name")
    passives = []
    for p in T("PassiveSkills") or []:
        vals = [p.get(f"Stat{k}Value") for k in range(1, 6)]
        passives.append({
            "id": p.get("Id"), "name": p.get("Name"), "graph_id": p.get("PassiveSkillGraphId"),
            "stats": {sid(s): v for s, v in zip(p.get("Stats", []), vals)},
            "keystone": p.get("IsKeystone"), "notable": p.get("IsNotable"), "jewel_socket": p.get("IsJewelSocket"),
            "ascendancy": asc_name(p.get("Ascendancy")), "ascendancy_start": p.get("IsAscendancyStartingNode"),
        })
        if junk_text(p.get("Name")):
            junk["PassiveSkills"] += 1
    with open(os.path.join(a.out, "passives.json"), "w", encoding="utf-8") as f:
        json.dump(passives, f, ensure_ascii=False, separators=(",", ":"))

    # uniques: names (wordlist 6) and unique mods
    words = T("Words") or []
    unique_names = sorted({w["Text"] for w in words if w.get("Wordlist") == 6 and w.get("Text")})
    mods = T("Mods") or []
    umods = [m for m in mods if m.get("GenerationType") == 3]
    with open(os.path.join(a.out, "uniques.txt"), "w", encoding="utf-8") as f:
        f.write(f"# {len(unique_names)} unique names (Words wordlist 6)\n")
        f.writelines(n + "\n" for n in unique_names)
        f.write(f"\n# {len(umods)} unique mods (Mods GenerationType 3): id | stat ids = min..max\n")
        for m in umods:
            parts = []
            for k in range(1, 7):
                s = m.get(f"Stat{k}")
                if s is not None:
                    v = m.get(f"Stat{k}Value") or []
                    parts.append(f"{sid(s)} = {'..'.join(str(x) for x in v)}")
            f.write(f"{m.get('Id')} | {'; '.join(parts)}\n")

    # bases
    bases = []
    for b in bit:
        c = at(iclass, b.get("ItemClass")) or {}
        bases.append({"id": b.get("Id"), "name": b.get("Name"), "class": c.get("Id"), "drop_level": b.get("DropLevel"),
                      "implicits": [(at(mods, m) or {}).get("Id", m) for m in b.get("Implicit_Mods", [])]})
    with open(os.path.join(a.out, "bases.json"), "w", encoding="utf-8") as f:
        json.dump(bases, f, ensure_ascii=False, separators=(",", ":"))

    # summary
    pob_names = set()
    if a.pob_gems:
        with open(a.pob_gems, encoding="utf-8") as f:
            pob_names = set(re.findall(r'^\s*name = "([^"]+)"', f.read(), re.M))
    rv = os.path.join(REPO, "engine", "data", "reveal_1_0", "skills.json")
    reveal = set(json.load(open(rv, encoding="utf-8"))["skills"]) if os.path.exists(rv) else set()
    live = [g for g in gems if g["name"] and not g["unused"]]
    sup = [g for g in live if any((e["granted"] or {}).get("support") for e in g["effects"])]
    L = []
    L.append(f"Tables: {a.tables}")
    L.append(f"Gems: {len(gems)} rows, {len(live)} named and not [DNT], {len(sup)} supports, {len(live) - len(sup)} skills")
    L.append(f"Passives: {len(passives)} ({sum(1 for p in passives if p['ascendancy'])} ascendancy nodes, "
             f"{sum(1 for p in passives if p['keystone'])} keystones, {sum(1 for p in passives if p['notable'])} notables)")
    L.append(f"Uniques: {len(unique_names)} names, {len(umods)} unique mods. Bases: {len(bases)}")
    L.append("Classes and ascendancies:")
    for c in dict.fromkeys(x.get("Name") for x in chars):
        L.append(f"  {c}: {', '.join(by_class.get(c, [])) or '-'}")
    for cls in ("Shadow", "Duelist"):
        nodes = [p for p in passives if p["ascendancy"] and any(p["ascendancy"].startswith(n.split(' (')[0])
                 for n in by_class.get(cls, []) if "[DNT" not in n)]
        L.append(f"  {cls} ascendancy nodes (non-placeholder): {len(nodes)}")
    if pob_names:
        new = sorted({g["name"] for g in live} - pob_names)
        L.append(f"Gem names not in PoB's Gems.lua ({len(pob_names)} names there): {len(new)}")
        L += [f"  {n}{'  [in reveal_1_0]' if n in reveal else ''}" for n in new]
    if reveal:
        names = {g["name"] for g in live}
        miss = sorted(reveal - names)
        L.append(f"reveal_1_0 skills not found in these gems: {len(miss)} of {len(reveal)}")
        L += [f"  {n}" for n in miss]
    if a.baseline:
        old = {g["name"]: g for g in json.load(open(a.baseline, encoding="utf-8")) if g["name"] and not g["unused"]}
        cur = {g["name"]: g for g in live}
        added, removed = sorted(set(cur) - set(old)), sorted(set(old) - set(cur))
        norm = lambda x: json.dumps(x, sort_keys=True)  # level keys are ints here, strings after a JSON round trip
        changed = sorted(n for n in set(cur) & set(old)
                         if norm(json.loads(norm(cur[n]["effects"]))) != norm(old[n]["effects"]))
        L.append(f"vs baseline {a.baseline}: {len(added)} gems added, {len(removed)} removed, {len(changed)} changed")
        L += [f"  + {n}{'  [in reveal_1_0]' if n in reveal else ''}" for n in added]
        L += [f"  - {n}" for n in removed]
        L.append("  changed: " + (", ".join(changed) or "-"))
    L.append("Junk-looking rows (schema mismatch?): " + (", ".join(f"{k} {v}" for k, v in junk.items()) or "none"))
    with open(os.path.join(a.out, "summary.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L[:12]))


if __name__ == "__main__":
    sys.exit(main())
