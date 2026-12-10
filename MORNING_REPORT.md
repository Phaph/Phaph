# Morning report, Thursday 2026-12-10

## Last night's test run (A-to-Z sweep, part 4 of 5)
- 4 builds tested, 4 finished. **0 of 4 passed every check.**
- The only problem on all 4 was speed: each took 38 to 54 minutes to make (the check flags anything slow).
  No wrong numbers, no crashes.
  - Rain of Arrows Deadeye (Bow): 672,156 DPS, 38 min
  - Bonestorm Stormweaver (Staff): 4,203,736 DPS, 43 min
  - Wind Serpent's Fury Ritualist (Spear): 1,763,776 DPS, 54 min
  - Flicker Strike Invoker (Staff): 2,753,894 DPS, 38 min
- No builds hung. The run waited about 2 h 20 min for a Breaker scan to finish first, then ran 06:22 to 09:16 UTC.
- The Breaker queue's only job was this test run: finished, 0 failed.

## What the server session did yesterday
- Finished the deep search across every weapon (22 builds). Top picks: Flameblast Gemling on Staff (38.1M boss DPS)
  and on Wand (37.1M). Both rely on one reading of a skill's cooldown, so treat them with care.
- Found and fixed 3 skills the engine was counting as constant damage when they only fire in special cases
  (Voltaic Barrier's beam, Gale Force, Magma Spray). Gale Force had inflated 27 saved builds, by up to 38%. All 3 fixes are live.
- Found that Path of Building may count Ice Fragments (Fragments of the Past) about 2.2 times too high. **Not changed yet**:
  this needs the 1.0 game rules or the 1.0 Path of Building to confirm (estimate, not checked in game).
- The "dagger bleed" test prompt fails because the current game data has no dagger-only skill. This should be fixed
  by the 1.0 data, not by a code change.
- Still running: the test-prompt comparison on the newer Path of Building (4 of 15 done when last noted).

## Waiting for you (nothing blocking)
- Whether guides should try several gear-slot orders (slower, up to 39% more boss damage on some builds).
- Whether Whetstone's class-weapon rule should change once its cost is measured.

## Best next steps
1. Look at why builds take 38-54 minutes. The slowness flag hit every build last night, and the long wait is hard on players.
2. Settle the Ice Fragments rate as soon as 1.0 data or the 1.0 Path of Building is out, then re-score the builds that use it.
3. Finish checking the last two special-case skills (Caltrops, Armour Explosion) the same way as Gale Force.

Not checked this morning: I couldn't run `git pull` (no permission in this session), so this report is based on the
copy of the repo already on the server.
