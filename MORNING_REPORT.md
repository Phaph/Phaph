# Morning report: Saturday 2026-12-12

## Overnight test run (the A-to-Z sweep)
- **Tonight's run did not happen.** It was due at 04:00 UTC but has been waiting for a Lodestone (Breaker) scan
  to finish. Still waiting at 15:00 UTC, so 11 hours with no test builds.
- The latest results are from the night before (12-11, old PoB 0.23.1, before yesterday's fixes):
  **5 builds finished, 0 passed every check.** All 5 failed only because they were slow (31 to 55 minutes each,
  limit 30). None hung or timed out. Numbers: Bonestorm Infernalist 4,644,306, Rain of Arrows Pathfinder 301,991,
  Bonestorm Chronomancer 6,646,292, Rapid Shot Tactician 3,093,714, Flicker Strike Acolyte 1,651,497.
- Lodestone queue: only "waiting for the running scan to finish". No results per ascendancy and no timeouts
  logged. I did not check which scan it is waiting on or whether that scan is stuck.

## What the server session did (from its notes)
- Took the live site to engine **2026-12-12.3** (~10:15 UTC). Fixes ready but **not live yet**: 12-12.4
  (Bloodmoon pricing fixed again) and 12-12.5 (gem names with dashes, old guides no longer overwrite newer ones).
  Tests for 12-12.5 were running at its last note.
- Found builds the numbers had rated too high: **Bloodmoon** (fixed), **Flameblast** (~19% too high by an
  estimate; fixed), **Plasma Blast** (far too high; NOT fixed). Those rows are off the ranked /top-builds lists
  or carry a warning.
- Found and fixed a memory leak that left PoB copies running after each guide (the reason guides kept dying for
  lack of memory).
- Started **your own build page /Phaph/** (Gemling crossbow, Stormblast Bolts main skill).
- PCs: PC2 finished 19 guides with none failing and is now on factory round 2. PC1 finished both factories and
  had pushed 24 guide files by 14:00. PC1's round 2 job is not sent yet.
- Last note at ~14:40 UTC: factory round 2 on PC2.

## Waiting for you
1. **Plasma Blast charge time:** what does the gem tooltip say in game (charge time, and does attack speed make
   it faster)? Every Plasma Blast build is far too high until we know.
2. Please confirm your "tier 11 lightning crossbow skill" is **Stormblast Bolts** (that's what /Phaph/ uses).
3. Not urgent: trying several slot orders in guides, and whether to change Whetstone's class-weapon rule.

## Messages held back overnight
- 07:08 UTC: 2 bugs found that overrated 1.0 builds (Bloodmoon -70%, Flameblast -19%), fixed.
- 07:53 UTC: the 1.0 test pipeline "stopped at a gate". The server stopped it on purpose to save memory, so it's
  not a PoB problem. The live site wasn't affected.

## 3 most useful next steps
1. Find out what the Lodestone scan is that has blocked the nightly run for 11 hours. Finish it or stop it so
   tonight's test run can go, ideally on the new engine.
2. Put 12-12.5 live once its tests pass, then rebuild /Phaph/ and the provisional guides on it.
3. Send PC1 its half of factory round 2 (13 ascendancies), and get the Plasma Blast tooltip from you.

Not checked: I could not run "git pull" this morning (the permission was refused), so this report uses the
server's copy as it stood.
