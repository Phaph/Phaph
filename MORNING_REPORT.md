# Morning report, Monday 2026-11-30

## Last night's build check (weekday share: 4 of the 5 slices)
- **4 builds finished, 0 passed every check.** All 4 failed only one check: too slow.
  - Deadeye (Rain of Arrows, bow): 52 minutes
  - Stormweaver (Bonestorm, staff): 50 minutes
  - Ritualist (Wind Serpent's Fury, spear): 62 minutes
  - Invoker (Flicker Strike, staff): 42 minutes
- **No builds hung or timed out**, and no errors in the log. The overnight queue finished at 08:26 with 0 failed.
- Uber Endgame damage: Stormweaver 4,215,656; Invoker 2,518,949; Ritualist 2,051,845; Deadeye 686,942.
- Note: this sweep ran on the code from before today's speed fix (live this afternoon as engine 2026-11-30.2). That fix measured 9-17% faster on
  the final stage with the same damage, so it would not have brought these builds under the time limit on its own (estimate, not measured on these 4).

## What the server session did
- Finished today: task 67 (mace damage numbers re-checked with the slam-rate cap) and task 68 (build speed cut, live, all 275 tests pass).
- Working on now: task 69, build speed part 2: checking today's cut on the Mid Endgame and Acts 3-4 stages, then the next slowest steps.
- Still open: 66 (practice turning a big patch's notes into changes), 29 (freeze rules, blocked on game data), 53 (needs your PC with the game installed).

## Waiting for you (nothing is blocked)
- Mageblood rolls: should guides use a typical roll instead of a hand-picked one? A typical roll changes boss damage by -50% to +12% and the engine drops Mageblood in 9 of 12 tests.
- Several gear orders per guide: Claude suggests no by default (0-39% more boss damage at about 3x the time).
- Class-weapon rule: whether Whetstone's default should change once its cost is shown.

## Possible bug or lead
- No new Lodestone leads last night. The only problem is the same one as every night: builds take 42-62 minutes.

## 3 most useful next steps
1. Keep going on build speed (task 69): it is the one check every build fails.
2. Answer the Mageblood roll question when you have a minute; it decides how honest the endgame gear is.
3. Run task 66 (big-patch practice) so we know how long the day-one patch work really takes.

Not checked this morning: `git pull` was not allowed in this session, so this report uses the server copy as it was at about 16:00 Berlin.
