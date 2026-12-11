# Shadow + Duelist on 1.0: plan (NIGHT_TASKS 79 (a), server, 2026-12-11 ~13:00 UTC)

Sources: data/reveal_1_0/skills.json (poe2db 1.0 tooltips, 60 Shadow / Duelist entries), PC1's 1.0 game-data export
(branch pc-preload 6761725, gems.json / passives.json from build 27308842), and PoB image p25 = PoB dev 9a094f80
"Release 0.25.0" (1.0 tree). Nothing here is built: every number below is a count, not DPS.

## Where PoB stands (checked on p25 today)
- Gems: 59 of the 60 Shadow / Duelist reveal entries are NOT in PoB 0.25.0's Gems.lua (only Heavy Swing is). 55 of 60
  are in the 1.0 game data (missing there: Ambushing, Darkness, Shade, Stealth = mechanics, not gems; Galvanising Blades
  not found by name). So no Shadow / Duelist skill can be priced until PoB ships 1.0 gems.
- Ascendancy lines PoB calculates (runner asc_parse on p25, same as dev be5bcfba): Assassin 9/24, Infiltrator 9/28,
  Knight 6/16, Master at Arms 20/64. The 0.25.0 release did not improve them. Unparsed lines are mostly granted skills
  (Bloodstalker, Into The Shadows, Assassin's Mark, Honourbound Blade, Summon Squire, Liberator's Chariot, Scapegoat,
  Dart Traps), Ambush / Darkness, Impale (Infiltrator), Glory / Valour (Knight), warband / weapon-mastery choices (MaA).
  Unparsed = counts as 0, so these ascendancies come out UNDERRATED, not overrated.
- Full unparsed lists: run `asc_parse` (runner.lua) on the image; saved copy of today's output not committed (scratch).

## Mechanics the engine can't price yet (specs.json 'gap_notes')
| Mechanic | PoB 0.25.0 | Engine | Effect on a build's number |
|---|---|---|---|
| Ambush / Stealth / Darkness | InStealth + StealthBrokenRecently config flags; no Ambush mod | never sets stealth | Ambush bonuses = 0 (under) |
| Impale (Blade Vortex extraction, Infiltrator) | PoE 1 stored-damage model, stacks from config | leaves stacks 0 | impale damage = 0 (under) |
| Shades (Duplicity, Shade, Volatile Shades) | nothing | nothing | copies = 0 (under) |
| Payoff skills (Haemorrhage, Rending Dash, Pestilent Volley, Concussive Trap) | per skill, not checked | no set-up + payoff rotation (task 83) | under or 0 alone |
| Traps ("Requires: Trap") | trap throws + cooldown uses exist (0.x code) | not checked on a 1.0 trap | which item slot a trap needs: NOT KNOWN |
| Hazards (traps set off by touch) | counts per throw | no rule | upper bound on a boss (like Caltrops) |
| Parry debuff (50% more attack damage taken) | config parryActive | never set | keep off: needs being hit (like Gale Force) |
| Glory / Valour (Knight) | generation lines unparsed | none | Glory skills may never be usable (under) |

Engine changes worth making only once PoB has the gems (can't be tested before): an auto_config rule for Stealth /
Ambush (how often a build re-enters Stealth on a boss: Into the Shadows / Shroud cooldowns; game rule not known) and an
impale-stacks rule (PoE 2 extraction rate; not known). Both need game facts first: label any rule as an estimate.

## Job list for when PoB has 1.0 gems (watcher: dev_new_gems > 0 or a release with them)
1. Server, at once: `tools/factory.py run --only Assassin,Infiltrator --top 3 --orders 1` and on PC2 (or a second
   server process) `--only "Master at Arms,Knight"` with its own --out. Search is unlocked (Lodestone: any weapon), so
   it also says whether the classes' own skills beat generic ones on these ascendancies.
2. Then the forced specs, for skills the search didn't rank: `tools/lead_builds.py run --jobs /data/jobs.sqlite3 --leads
   data/shadow_duelist_1_0/specs.json --orders 1 --workers 3 --out data/shadow_duelist_1_0/built`
   (58 leads: 24 'normal', 26 'payoff/ambush' = expect underrated, 8 traps with a placeholder Dagger weapon). Start
   with the 24 normal ones (~25 min each on 1 order: ~10 h on 1 worker, ~3.5 h on 3; time per build is a guess).
3. Whetstone class rows for /top-builds (3 per class, class-weapon rule): Shadow = Dagger skills, Duelist = Sword skills,
   from steps 1-2. Every Shadow / Duelist row is labelled underrated while the parse counts above stay low.
4. Recheck asc_parse on each new PoB; when a count jumps, rebuild that ascendancy's rows.

Not done here: (b) PoB's own exporter on the 1.0 files (PC1 job 9d) - PC1 / PC2 offline since ~09:31 UTC.
