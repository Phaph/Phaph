# PoE 2 1.0 launch predictions (draft, written overnight 12-08 for Kyle)

Everything here is an **estimate**: pre-1.0 Path of Building plus our changes file from GGG's official notes
(engine/data/patches/1_0.json, 375 changes). The new passive tree, new classes / ascendancies and new gems are NOT in it,
and notes without numbers were left out. "Clear" = mapping score, "boss" = pinnacle boss DPS. Full builds are best of 3
slot orders, so the order luck is in them (one order can differ by 50%+).

## Short version (estimates, see caveats)
- **Strongest for mapping on the patched game:** Bonestorm Infernalist / Lich (11.7-14.6M clear), then Flameblast
  Infernalist (13.1M, one run), Rapid Shot Deadeye (10.7M) and Galvanic Rounds Deadeye (9.6M, its new effects not counted).
- **Strongest for bosses:** Comet Infernalist (14.3M), Flameblast Infernalist (13.9M), Comet Lich (11.4M), Hammer of the
  Gods Titan on a Two Hand Mace (10.2M).
- **Biggest winners from the patch:** Comet (boss about x2), Flameblast (cooldown gone). **Losers:** Skyfall and
  Earthquake (about half), Infernalist's crit-ignite builds, anything leaning on crit from the tree.
- **Theories that did NOT work out in full builds:** Eye of Winter, Lightning Conduit (no cooldown, still weak),
  Flameblast on Gemling Crossbow, Spiral Volley for bosses (charges likely not counted).

## 1. Who wins and loses (full builds, unpatched 12-05 vs patched 12-07, PC)

| Build | Clear before -> after | Boss before -> after | Verdict |
|---|---|---|---|
| Comet Infernalist (Staff) | 6.13M -> 9.63M | 6.58M -> 14.32M | **Big winner** (boss x2.2) |
| Comet Lich | 3.40M -> 7.62M | 6.36M -> 11.36M | **Big winner** |
| Bonestorm Lich (full channel) | 11.81M -> 13.55M | 7.61M -> 8.73M | Still #1 for clear; loses bossing to Comet |
| Supercharged Slam Titan | 3.61M -> 4.69M | 4.78M -> 6.94M | Winner |
| Leopold's Applause build | 1.93M -> 2.12M | 1.74M -> 1.86M | Holds its lead (1.8x its baseline) |
| Earthquake Titan (1H Mace) | 8.79M -> 4.81M | 8.64M -> 4.68M | **Loser** (about half) |
| Skyfall Infernalist (Wand) | 9.91M -> 5.04M | 11.65M -> 7.15M | **Loser**: was 1.6x Comet, now 0.5x |
| Wind Serpent's Fury Amazon | 2.74M -> 1.22M | 1.67M -> 1.63M | Loser on clear |
| Rain of Arrows Deadeye | 4.46M -> 4.20M | 3.69M -> 1.68M | Boss halves |

Why Comet wins (checked in PoB): Comet loses its flat +1 s cast time and gets a 2.4 s base cast time instead. With no
cast speed it is slower (2.4 s vs 2.0 s), but every bit of cast speed now scales the whole cast: at +100% cast speed one
Comet takes 1.2 s instead of 1.5 s, and the more cast speed, the bigger the gain. Skyfall got the same change, but its
build lost more elsewhere (Infernalist's Bringer of Flame is removed in 1.0; not separated line by line).

## 1b. Best build per weapon on the patched game (PC weapon ranking, mapping clear)
Each weapon's best search finalists as full Uber builds (finalists_1_0.txt). Top of the list:
1. Bonestorm Infernalist (Staff): 14.6M clear, 9.4M boss (unpatched #2 at 15.4M clear)
2. Bonestorm Infernalist (Wand): 11.7M clear, 7.5M boss (unpatched #1 at 19.8M: wands lose ground)
3. Rapid Shot Deadeye (Crossbow): 10.7M clear, 8.5M boss
4. Flame Breath Invoker (Talisman): 5.7M clear, 5.8M boss
5. Hammer of the Gods Titan (One Hand Mace): 5.4M clear, 6.1M boss; on a Two Hand Mace: 5.0M clear but **10.2M boss**
   (94% of it from ailments: the best pure bosser on the list after a check)
6. Supercharged Slam Titan (Two Hand Mace): 4.7M clear, 6.9M boss
Skyfall fell from #3 (12.5M unpatched) to 4.4M. Some rows say "Snap" or "Shockburst Rounds" but their damage
comes from a helper skill (Bonestorm, Rapid Shot), so they aren't separate builds. Flameblast did not make the
Staff / Wand top 2 after the fix (re-run 12-08), yet the direct Flameblast Staff build (section 4: 13.1M clear) beats
the ranking's Staff #2: the search's first round cut it (same known weakness as Twister, task 75; not checked for Flameblast).

New 1.0 gems we could model (provisional, main hit only, so low): Whirling Blades 2.0M clear, Viper Strike 1.4M,
Ethereal Knives 1.4M, Cyclone 1.1M, Sword Slash 0.6M (all Infernalist / Deadeye, vs Bonestorm's 11.7M). Too little is
modelled to judge them: wait for PoB 1.0.

## 2. Broken-build theories (from the PC's patch scan, FINDINGS.md on branch pc-dec7)

1. **Flameblast, cooldown removed.** It used to fire one full blast per 10 s cooldown; now you can blast as fast as you
   channel. Our first scan said +3279%, which was a PoB quirk (fixed 12-08). After the fix, one test build went from
   33,558 to 47,468 DPS (+41%) without being re-optimised. Full builds running tonight (section 4).
2. **Eye of Winter, Lightning Conduit, Snap: cooldowns removed too.** Scan: +186%, +159%, +97% even with their damage
   nerfs. Full builds for two of them tonight.
3. **Galvanic Rounds (was Shockburst Rounds):** +424% in the scan from the damage numbers alone; its new chaining beams
   and 400% more shock chance aren't modelled, so the real gain should be higher (estimate).
4. **Coward's Legacy + Pain Attunement:** Coward's Legacy now makes you count as on Low Life all the time, and the
   reworked Pain Attunement gives 20% more damage for 8 s when hit on Low Life. Together: an always-on 20% more
   damage. Not checked: whether "count as on Low Life" turns Pain Attunement on (guess: yes). PoB can't read either line.
5. **Spell Totem:** 20% more damage per Power Charge consumed (was 10%). PoB can't calculate it.
6. **Spiral Volley:** 60% more damage per Frenzy Charge consumed (was 30%), 2 extra chains per charge. Charge part untested.
7. **Stone of Lazhwar + Bloodbarrier:** +5% block per 10% of max mana, and Corrupted Blood worth 200% of max life on
   block. A high-mana block build (idea only, not built).

## 3. Crit off the passive tree

GGG: "Removed almost all sources of increased Critical Hit chance from the Passive Skill Tree", no nodes named. Our
saved builds lose 12-46% each with the tree's crit chance removed (worst case: the conditional damage GGG added
instead isn't known). Crit-heavy builds (Bonestorm Lich, Skyfall, Earthquake) lose the most.

## 4. Tonight's theory builds (server, patched game)

- **Flameblast Infernalist (Staff): clear 13.13M, boss 13.90M** (best of 3 orders: 7.54M / 12.25M / 13.13M clear).
  Same run's Comet Infernalist: 4.00M clear / 5.88M boss, so Flameblast is 3.3x clear / 2.4x boss there. BUT the PC's
  Comet Infernalist (same spec, patched) came out 9.63M / 14.32M: against that, Flameblast is 1.4x clear and about
  even on bosses. The two Comet builds differ 2.4x for the same spec (search / order luck; cause not checked), so read
  Flameblast as "at least Comet's level, likely above for mapping", not a 3x. Checked: the build blasts once per full
  channel (1.05 s, 10 stages), so the 12-08 fix is in it. Supports: Considered Casting, Deliberation, Dialla's Desire,
  Magnified Area II, Scouring Flame.
- **Flameblast Gemling (Crossbow, with Oil Grenade): clear 1.15M, boss 2.16M**, up from 0.60M / 0.97M before the patch
  (about 2x), but still far below Rapid Shot Deadeye on the same weapon (10.68M / 8.46M). The 0.5 ladder's favourite stays
  weak in our engine; whether PoB counts Oil Grenade's oil ground for Flameblast is not checked (task 75).
- **Lightning Conduit Stormweaver (Staff): clear 0.57M, boss 0.50M**, far below Spark Stormweaver (3.51M / 1.29M).
  Cooldown removal doesn't rescue it in a full build (the scan's +159% was from a small base).
- **Spiral Volley Deadeye (Bow): clear 3.03M, boss 0.63M** vs Ice Shot Deadeye 2.83M / 2.04M: +7% clear, -69% boss.
  Not checked: whether the build consumes Frenzy Charges at all (the new 60% more per charge); a weak boss number hints
  it doesn't, so this is a lower bound.
- **Eye of Winter Stormweaver (Staff): clear 0.71M, boss 0.08M** (orders 0.71M / 0.39M / 0.33M clear) vs Spark
  Stormweaver in the same run 3.51M / 1.29M: about 1/5 of Spark's clear, 1/16 of its boss. Cooldown removal doesn't
  rescue it either (scan said +186%, again from a small base). The engine picked odd supports (Living Lightning II,
  Minion Pact II next to Cold Mastery), and a boss number this far below clear is unusual; why is not checked.
- **Shockburst / Galvanic Rounds Deadeye (Crossbow): clear 9.61M, boss 7.62M** (orders 8.18M / 9.61M / 7.72M clear) vs
  Rapid Shot Deadeye 10.68M / 8.46M (same numbers as the PC's): -10% clear, -10% boss. Checked: Shockburst Rounds is the
  only skill counted in its full DPS (supports Deliberation, Elemental Armament II, Elemental Focus, Fresh Clip II,
  Overextend), so unlike the ranking's "Shockburst" rows this is the skill itself. NOT modelled: its new chaining beams
  and 400% more shock chance (PoB can't read them), so the real number should be higher (estimate): close behind
  Rapid Shot on our numbers, likely level or ahead in game. The strongest theory build of the night after Flameblast.
- **Arc Stormweaver (Staff): clear 1.71M, boss 2.25M** (orders 0.83M / 1.71M / 1.33M clear) vs Spark Stormweaver 3.51M /
  1.29M: half of Spark's clear but 1.75x its boss damage. A bossing pick, not a mapper. Supports: Considered Casting,
  Deliberation, Dialla's Desire, Lightning Attunement, Pinpoint Critical.

## Not modelled / caveats
- New tree, new classes and ascendancies, new 1.0 gems (except a few provisional ones), notes with no numbers.
- **The Interludes are removed in 1.0**, and our guides have an Interludes stage: a product decision for Kyle.
- PoB 1.0 isn't out; numbers will move when it is.
