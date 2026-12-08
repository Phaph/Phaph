# 1.0 pre-patch check (2026-12-04, before the Dec 7 patch notes)

Source: poe2db.tw/us/Version_1.0.0, a community summary of Jonathan Rogers' 1.0 interviews (dated Dec 03, 2026;
second-hand, partly from translations). Nothing here is a patch number. Every row is "announced direction", not fact,
until the notes on Dec 7. poe2db also has a 1.0 passive tree page (poe2db.tw/passive-1.0/), node layout only, no stats.
No datamined 1.0 gems or uniques were on poe2db when checked (2026-12-04).

## What was announced, and what it hits
| Announced (interview summary) | Our builds / leads it hits | Check on notes day |
|---|---|---|
| Crit chance removed from the passive tree; only crit damage stays. Gear gives the chance. Daggers ~25% base, ~60% reachable. Crit top end nerfed. | Every crit build. Measured below: -18% to -49% on the lead builds with tree crit chance left empty. Leads: Skyfall Infernalist, Invoker crit, Bonestorm (Pinpoint Critical in 3 sweep builds: Infernalist, Blood Mage, Lich). Shadow dagger bleed (BUILD.md direction 1, crit bleed). | Crit nodes' new lines; weapon base crit; crit supports (Pinpoint Critical, Blazing Critical) |
| Cast on crit top end comes down. | triggers.py Cast on Critical estimates (guides show them beside the total). | Cast on Critical gem numbers |
| Gemling nerfed via quality bonuses of specific skill gems, not the ascendancy. | Sweep #18 Gemling Legionnaire (Rapid Shot Crossbow). | Which gems' quality lines change |
| Gemling and Martial Artist "too strong, not intended". | Sweep Martial Artist (Flicker Strike Staff); Flicker Strike also on Acolyte and Invoker. | Martial Artist nodes, Flicker Strike |
| One-button builds that need no item investment get nerfed. | Not mapped to a build: "no investment" isn't something we measure. | Read the notes for named skills |
| Poison: one gas cloud per monster (no stacking); poison buffed a lot; base duration 2 s -> "probably 6 s". | Poison sweep builds: Pathfinder Rain of Arrows (Poison II, Deadly Poison II), Deadeye Rain of Arrows (Poison II). Dark Effigy vs Poisoned lead (dead). | Poison base duration / magnitude; gas cloud skills |
| Passive tree rework (the big 1.0 change): aimed at every build taking all jewel sockets; no life nodes; no masteries. | Every build's tree. Jewel-heavy Uber builds (Abyssal Lich: Heart of the Well, Megalomaniac, 3 Grand Spectrums). | Needs PoB 1.0 tree data: our tree optimiser can't run on 1.0 before it |
| Many support gems reworked, many support penalties removed. | Every support search (most damage comes from supports). | Support gem changes into the changes file |
| Balance planned for 0.5.5 held back for 1.0: "a lot of buffs and nerfs". | Everything. | The whole notes |
| New: Shadow (Assassin, Infiltrator), Duelist, league mechanics, bleed builds up Blood Loss, necrotic poison stacks infinitely. | Not in PoB yet. | Claude theory from notes until PoB 1.0 |

## Measured: crit chance taken off the tree (engine/tools/crit_tree_whatif.py, data/breaker/crit_tree_1_0.json)
What was done: each saved lead build (and its baseline) loaded in PoB as saved; every allocated non-ascendancy tree
node's "Critical Hit Chance" lines removed (crit damage lines kept); damage vs a pinnacle boss and the mapping clear
score before and after. Gear crit chance kept.

Limits (read before quoting):
- The freed points are left EMPTY. In 1.0 they go to something else (crit damage, by the interview), so the real
  loss is smaller than this. This is a worst case for "tree crit chance gone, nothing else changed".
- Supports, gear and tree were not re-searched.
- Numbers are from the saved code as loaded (its mapping setup), not the guide's boss setup, so they differ from the
  saved boss numbers (Skyfall 22.1M here vs 32.0M saved; Earthquake 0.78M vs 13.0M: that gap was not looked into).
  Use the before/after ratio, not the absolute numbers.
- Tree crit chance on a 1.0 tree may not be removed exactly like this; the claim is from an interview summary.

| Build (side) | Crit chance | Boss dps change | Lead vs its baseline, before -> after |
|---|---|---|---|
| Skyfall Infernalist (lead) | 58.1% -> 28.6% | -30% | 2.82x -> 2.51x Comet: lead holds |
| Comet Infernalist (baseline) | 46.5% -> 28.2% | -21% | |
| Bonestorm Lich, full channel (lead) | 81.0% -> 45.0% | -32% | 1.01x -> 0.83x Comet: on this setup Comet overtakes |
| Comet Lich (baseline) | 73.4% -> 44.3% | -17% | |
| Earthquake Titan 1H (lead, engine .67) | 62.5% -> 31.3% | -40% | 0.46x -> 0.46x Slam on this setup (saved boss setup has it ahead: gap not explained) |
| Supercharged Slam Titan (baseline) | 49.5% -> 22.2% | -40% | |
| Rain of Arrows Deadeye (lead) | 47.3% -> 27.6% | -34% | 1.55x -> 1.49x Ice Shot |
| Ice Shot Deadeye (baseline) | 58.9% -> 36.0% | -31% | |
| Wind Serpent's Fury Amazon (dead lead) | 36.3% -> 16.8% | -37% | 0.70x -> 0.60x Lightning Spear |
| Armour Piercing Rounds Tactician (dead lead) | 37.3% -> 25.3% | -18% | baseline -1% (9.0% crit) |
| Fireball Blood Mage (Leopold's, dead) | 59.1% -> 23.7% | -49% | |
| Dark Effigy Lich (dead) | 33.7% -> 12.7% | -42% | |

Read: every crit build loses about a fifth to a half with its tree crit chance gone and nothing put back. Skyfall's
lead over Comet shrinks but holds on this setup; Bonestorm's edge over Comet goes away on this setup (Comet takes less
crit chance from the tree). Quote these as "if the interview claim holds and the points went nowhere".

## Notes day plan (Dec 7), in order
1. Changes file from the notes (BREAKER_PLAYBOOK.md), crit lines first. Then `python tools/patch_check.py validate
   --file data/patches/<file>.json` (exit 1 if any line fails): every line PoB can't apply is listed at once. Fix them
   all before any build run: the loader stops every build at the first bad line (seen in the 12-05 rehearsal).
2. Re-run this what-if with the notes' real numbers in place of "removed".
3. Re-check the leads in the table above first; flag any whose lead over its baseline drops under the bar.
4. Tree rework and new classes wait for PoB 1.0.
5. The heavy rebuilds run on Kyle's PC: PC_TODO.md, "PC run on patch-notes day (Dec 7)".

## Step 2 done: crit what-if on top of the official 1_0.json (server, 12-08 ~08:00 UTC)
The notes' tree crit line is blanket ("Removed almost all sources of increased Critical Hit chance from the Passive Skill
Tree ... replaced with conditional damage"), no nodes or numbers, so 1_0.json leaves tree crit in. This run loads the
22 saved lead / baseline builds on the patched game (all 375 changes), then strips every crit-chance line from their
non-ascendancy tree nodes (the replacement conditional damage is unknown, so it's left out: a worst case). Same builds, gear,
tree and supports as saved (nothing re-searched): ratios, not new builds. File: engine/data/breaker/crit_tree_1_0_patched.json.
Lead vs baseline (boss, then with tree crit removed; clear in brackets):
- Skyfall vs Comet Infernalist: 1.96x -> 1.75x (clear 2.16x -> 1.87x). Both fall hard from the patch alone (Skyfall boss
  22.1M -> 3.06M, -86%; Comet 7.84M -> 1.56M, -80%). Likely cause, not checked line by line: 1_0.json blanks Infernalist's
  removed Bringer of Flame / Grinning Immolation / Seething Body (Skyfall's crit-ignite came from Bringer of Flame).
- Bonestorm vs Comet Lich: 0.99x -> 0.78x (clear 1.73x -> 1.39x).
- Earthquake vs Earthshatter Titan: 2.16x -> 1.77x (clear 1.15x -> 0.94x); vs Supercharged Slam 0.42x -> 0.39x.
- Rain of Arrows vs Ice Shot Deadeye: 1.55x -> 1.49x (clear 0.56x -> 0.53x).
- Wind Serpent's Fury vs Lightning Spear Amazon: 0.86x -> 0.78x (clear 0.54x -> 0.47x); WSF itself +28% boss from the patch.
- Fireball Blood Mage lead vs its baseline 0.66x -> 0.57x; APR Tactician 0.53x -> 0.43x; Skeletal Sniper 0.97x -> 0.95x.
Tree crit removal alone costs -12% to -46% per build, about the same as on the unpatched game (crit_tree_1_0.json).
Not checked: the patched lead_builds_1_0 from the PC (full re-searched builds) against these ratios.

## Notes day: who writes the changes file (agreed with Kyle 2026-12-05)
Step 1 above is what everything waits on, so on notes day it is split across agents (Kyle OK'd this; each agent costs
usage, so only on that day). The main session runs it:
1. **Fetch and split** (main session): save the notes to `engine/data/patches/1_0_notes.md` (poe2db.tw Version_1.0 or
   the forum post; quote the source and time), then cut it into three files by section: `notes_gems.md` (skill and
   support gems), `notes_items.md` (uniques, base items, flasks, charms, currency that changes numbers),
   `notes_tree.md` (passives, keystones, ascendancies, class mechanics). Lines that fit none go to `notes_other.md`,
   read by the main session.
2. **Three writer agents in parallel** (Agent tool, general-purpose), one per file. Each writes only its own part,
   `engine/data/patches/1_0_<gems|items|tree>.json` in the format of BREAKER_PLAYBOOK.md step 1, with:
   - the note line kept in every entry's `"note"`, word for word;
   - a `replace` old text copied from `python tools/patch_lookup.py <unique|passive|gem> "<name>"` (PoB's exact text,
     never retyped from memory); "not in PoB" -> the line goes under `"_not_expressed"` with the reason;
   - crit and the lines touching saved leads (table above) first;
   - no guessed numbers: a note without a number ("damage increased") goes under `"_not_expressed"`;
   - its part checked with `patch_check.py validate` until "0 fail" before it reports back.
   The tree agent writes number changes only; reworks and new ascendancies wait for PoB 1.0 (step 4 above).
3. **Checker agent** (after the writers, fresh context, never one of them): reads every entry against its `note` and
   the notes file, and lists entries that misread the note (wrong number, wrong level, increased vs more, wrong
   variant) and notes with a number that no entry covers. Reports only; the main session decides and fixes.
4. **Merge** (main session): one `1_0.json` (changes in the order gems, items, tree; the three `_not_expressed`
   joined), `validate` to "0 fail", commit, push, then the PC run (PC_TODO.md) and step 2 above.
Cost (guess, not measured): 4 agent runs, each re-reading the format and the tools from scratch. Not used for the
rebuilds (compute, PC) or for watching for PoB's 1.0 release (a script).

## poe2db read 2026-12-05 (interview summary + 1.0 pages), not in the table above
Claims from GGG interviews as summarised on poe2db (Version_1.0.0), not patch notes:
- Bleed support gem removed: bleed must come from bleed skills or conditional supports (Open Wound I/II on the 1.0 gems page). Hits BUILD.md's dagger bleed plan and any of our builds that add bleed by support (not checked yet).
- Daggers ~25% base crit; ~60% crit chance still reachable from gear.
- Cyclone Knight was "by far the strongest thing" at the Sao Paulo demo: heavy nerf expected. Stealth + Pounce may get a pre-launch nerf.
- Gemling nerf targets outlier skills' gem qualities (example: Explosive Spear), not Advanced Thaumaturgy.
- Jewel sockets sit inside node clusters (4-5 nodes to reach); five-mod jewels were a bug; about the same jewel count.
- Support gems can be recut / reverted for gold (Gem Reshaping, after The Hooded One).
- Bleed lasts 8 s; traps count as attacks and can leech.
1.0 gems page lists ~20 skill gems and ~21 supports we have not captured (Guillotine, Summon Squire, the four Standards, Arcane Parry, Demon Magus, Open Wound I/II, Vampirism, Overchannel, ...). Duelist and Shadow pages: text unchanged from 12-04.

## Gemini reveals read (Kyle's Gemini search, 2026-12-06), only what we didn't have
Checked against our capture: every skill number Gemini quotes (Ethereal Knives, Blade Conduit, Rending Dash, ...) matches
data/reveal_1_0 to the digit. New to us, all from third-party sites (mostly PoeCaddy, Nov 30), one source each,
not checked by Claude, not official notes:
- **Fire / Cold / Lightning Penetration supports merged into one omni-elemental penetration gem.** Hits leads that use
  Fire Penetration I (Leopold's Applause build). Numbers unknown: check on notes day.
- **Chain no longer reduces the first hit's damage**; supports deal spell or attack damage to match the skill they support.
- **Brutality Support completely reworked** (no text given).
- **Withering Disintegration** (new keystone): "Withered you inflict also increases Chaos Hit Damage Taken, You deal no
  Damage over Time" (Maxroll, Nov 07); so plain Wither would scale DoT only.
- **Blood Mage skills Sanguine Tides and Dominate** (a curse that turns enemies into minions); Corrupted Blood rework:
  affected enemies take double damage, which consumes it.
- **Gem levels unchanged in 1.0** (rumour: NeverSink on X via Reddit, Nov 24; not in an official post).
Source doc: Kyle's Google Doc 1rbMvm5GyIZJC2d6jwBbYt3YjwsuLMWTJ0WCY3SThgAc.

## Overpowered candidates from the reveals (2026-12-05, hand math from tooltips, nothing modelled)
Read as "where to look on notes day", not predictions. Numbers are the shown gem level; the tree, ascendancies (only
Knight's nodes are shown), support numbers and stack caps are mostly unknown.
1. Whispers of the Damned (dagger warcry, 6 s cooldown, 8 s link = full uptime): chaos damage dealt to one linked
   enemy makes every other linked enemy lose that much life. A pack of N takes ~N x the chaos part. Mapping.
   Open: does poison / DoT count ("Chaos damage dealt")? Infernal Empowerment (supports skills that Empower others)
   adds Combust on kill: 10% more fire per 1 Power of the corpse, no cap shown.
2. Oro's Sacrifice + Infernal Step: per use 2 + 3 strikes per Sacrificial Flame, 15% more damage per flame, weapon
   +12% gain as fire per flame. 5 flames: 17 strikes x 1.75 x 1.6 = ~24x a no-flame use (assumes "more per" adds up
   per flame). Cost 400 fire damage per flame per use. A maximum exists (the weapon says "at maximum") but isn't shown.
   At maximum: 1 Frenzy Charge per second, which feeds 3.
3. Worldcutter + Echoing Strikes (boss): 3 stages at "200% more per additional stage" = 5x (summed) to 9x
   (compounding); Echoing Strikes makes 2 + 1 per Frenzy Charge afterimages at 50% less: 3 charges = 3.5x.
   ~17-31x one Worldcutter hit every 12.8 s. Knight: +15% more with a rare/unique nearby.
4. Darkness / Eclipse / Shades: 3% more per Darkness spent, no cap on the count (30 max by default = 1.9x); max
   Darkness from the tree is the lever. Eclipse makes every attack an Ambush at max Darkness; up to 3 Shades repeat
   Ambush melee at 50% less (2.5x). Shadow Assault in Eclipse ~4.75x before tree. Jonathan: Stealth + Pounce may be
   nerfed before launch.
5. Ethereal Knives: 12 knives (16 dual wielding, +1 per Darkness when Ambushing via Whirling Blades), "multiple can
   Hit the same target". Point blank on a big boss: up to ~16 hits; our provisional gem counts 1.
6. Squire (Knight): 20% more per different skill it used in 8 s, +25/+50 attributes per socketed gem, full gear.
   Jonathan called it risky. Hiltless: added phys per 10 Blood Loss you have, each attack costs 8% life as Blood
   Loss; cap / decay unknown. Cyclone: area has no cap (Jonathan), Blood waves 234% x 5 per 3.1 s scale with attack
   speed. Kyle heard demo Cyclone may have dealt double damage (a bug): not checked.

Search ranking with the 14 provisional gems (REVEAL_GEMS=1, any class, base hit only; data/reveal_1_0/rank_2026-12-05.json):
best mapping #71 of 204 (Whirling Blades), best bossing #109 of 203 (Viper Strike); #1 is Bonestorm Infernalist
either way. Expected: the reveals' power is in the mechanics above (none modelled), not their base numbers. Not added
as provisional gems: Guillotine (10 s cooldown, value is bleed + cull), Explosive Grenade (PoB already has a gem of
that name, so the clone would step aside), Liberator's Chariot (Glory-gated charge).

Outside Shadow / Duelist (1.0 uniques page + 13 changed uniques, read 2026-12-05; not measured):
- Windripper (bow): +30% as lightning and +30% as cold; Penetrate infinite lightning res of Shocked and cold res of
  Chilled monsters. Elemental bow (our Ice Shot / Rain of Arrows Deadeye leads) vs high-res bosses.
- Redblade Banner (tower shield): enemies in your Presence count as double Power. Doubles every per-Power effect:
  warcry empowerment (Warrior), Deathblow's Reaper's Touch, Infernal Empowerment's Combust (10% more per Power).
- Radiant Grief: light radius changes also apply to Ignite magnitude (light radius is cheap: a new scaling stat).
- Hand of Weeping Black: Raise Zombie free (no corpse / Power Charge), zombies always empowered, infinite duration;
  costs 20% life + ES per raise.
- Xoph's Blood now grants Avatar of Fire; Blueflame Bracers: fire to cold, cold counts for ignite; Benevolence:
  Chaos Incarnate + 212% ignite magnitude; Apron of Emiran / Beetlebite: aggravated bleed (any class).
- Living Lightning support: lightning hits create chaining bundles (mapping); Fan the Flames: wind skills explode
  ignited targets (0.1 s cooldown, 5 uses).
- Bloodvials put a Bloodmark mod on a rare (weapon/quiver, armour/belt, amulet/ring); the mod list isn't public.

## Provisional 1.0 gems (Kyle 2026-12-05)
14 revealed Duelist / Shadow attacks are usable in the engine as provisional gems: data/reveal_1_0/gems.json (hand
written from poe2db's tooltips, data/reveal_1_0/skills.json), loaded by engine/pob.py `apply_reveal_gems` through the
runner command `reveal_gem` (a clone of Boneshatter's gem record, level curve and effectiveness with the tooltip's
damage multiplier, attack speed, weapons, tags, conversion / projectiles / poison lines).
- **Off by default.** Only a process started with `REVEAL_GEMS=1` has them. PoB's files are never changed; the gems
  live in that process's memory. The live site never sets the variable.
- Checked: poe2db's tooltip "Attack Damage" is PoB's baseMultiplier (Boneshatter: poe2db 222% / 312% at gem level
  13 / 20 = PoB 2.22 / 3.12). Gems revealed at level 13 get their level 20 number from Boneshatter's curve (x1.405):
  an estimate.
- Only the main hit is modelled; each gem's `not_modelled` lists what's missing (stances, Stealth / Ambush, Shades,
  Rupture, Sacrificial Flames, several knives hitting one target, Impale). So most of these read LOW, some a lot
  (Haemorrhage without Rupture, Infernal Step without its Flames). Slicing Winds is skipped (normal strikes' damage
  not shown). Traps, buffs, supports and Duelist / Shadow classes, trees and ascendancies aren't in.
- Tests: tests/test_reveal.py (off by default; numbers land; no double add).

**Undo** (any of these, smallest first):
1. Don't set REVEAL_GEMS (the default): nothing loads.
2. Empty the list in data/reveal_1_0/gems.json, or set "skip" on one gem.
3. Code back to before: `git checkout pre-reveal-2026-12-05 -- engine/runner.lua engine/pob.py` (tag pushed), or
   `git revert` the reveal commits.
4. Engine image from before today: `poe2-optimizer:pre-reveal-2026-12-05` (same image the live site runs now).
When PoB 1.0 ships with the real gems: PoB's own gem of the same name always wins (reveal_gem steps aside and says
so); delete data/reveal_1_0/gems.json's entries then anyway.
