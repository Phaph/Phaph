# Morning report: 2026-12-15

## New builds for you (held overnight)
Three Gemling Legionnaire top builds are live on PoB 0.26.0:
- Supercharged Slam, two-hand mace: https://phaphofbuilding.com/?b=5b9a7e769f1d4db2b04f0be5b9f506fc (search 3,540,506 boss DPS; guide's Uber stage 2,748,603)
- Earthquake, one-hand mace: https://phaphofbuilding.com/?b=5eec6203ed5b4bb1bd4aaa16416cc0cb (1,571,377; guide 1,363,445)
- Rapid Shot, crossbow: https://phaphofbuilding.com/?b=83a95a85cb554710b3275729077937a6 (1,134,979; guide 926,259)
- Plasma Blast crossbow was skipped on purpose: PoB rates it far too high (it skips the charge time).
- Not checked yet: why each guide's Uber number is lower than the search number.

## What the server session did overnight
- 0.26.0 went live at 02:59 UTC (all 15 test builds passed).
- Built and published the three Gemling guides above. Getting there took three tries because the server ran out of memory twice.
- Started the 0.26.0 build search for 22 ascendancies (everything except Duelist, Shadow and Gemling). It is on Infernalist now. Rough guess: 2-3 hours per ascendancy, so a few days in all.
- Now: running that search, with a memory guard that pauses it when the server gets low on memory.

## Checks and failures
- No nightly A-to-Z check has run since Dec 12. It is paused while the 1.0 builders run. The last one (Dec 11, old PoB) finished 5 builds; none passed every check, and every one failed only because it was slow (30-55 minutes each).
- Lodestone queue: idle since Dec 12. It is waiting for the builders. No new results, no hung builds, no new leads.
- Most common failure in the last 24 hours: running out of memory. Shockburst Shards Deadeye and two Bloodmoon Wand builds (Lich, Deadeye) died this way. Other builds were stopped by restarts and have been sent again.

## Looks like a bug
- Out-of-memory crashes keep happening when several builders run at once. There was another one at ~14:00 UTC today.
- Plasma Blast still scores too high (needs its real charge time from the in-game tooltip).
- Bloodmoon still scores too high.

## Waiting for you
- Nothing new. The two old questions are still open: several slot orders in guides (Claude says not by default) and whether Whetstone should keep the class-weapon rule.

## 3 most useful next steps
1. Look at the three Gemling builds and say whether they look right to you.
2. Pick a fix for the memory crashes: either fewer builders at once or more memory on the server.
3. When the 0.26.0 search gives its first results, make guides for the best builds of each ascendancy.

Note: this check-in couldn't run `git pull` because it needed approval, so it read the files already on the server.
