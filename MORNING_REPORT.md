# Morning report, Fri 2026-12-11 (08:00 Mazatlan)

Note: `git pull` needed an approval this headless run couldn't give, so this reads the server's local copy.

## Last night's sweep (5 builds, one at a time, 04:38 to 07:53 UTC)
- **5 of 5 finished, 0 errors, 0 hung.** 0 of 5 passed every check: all 5 fail only "slow" (over 20 min).
- Bonestorm Infernalist Staff 4,644,306 dps, 30 min
- Rain of Arrows Pathfinder Bow 301,991 dps, 35 min
- Bonestorm Chronomancer Staff 6,646,292 dps, 44 min
- Rapid Shot Tactician Crossbow 3,093,714 dps, 55 min
- Flicker Strike Acolyte of Chayula Staff 1,651,497 dps, 31 min
- Same 5 builds on 12-01 took 44 to 64 min; last night 30 to 55 min (each one faster). DPS was not compared with 12-01.
- Worth a look (a guess, not checked): Pathfinder's 302k is far below the others.

## What the server session did (NIGHT_TASKS)
- Done: Skyfall Infernalist pulled from /top-builds (its skill costs Runic Ward it never has); engine 2026-12-11.6 live with a Ward-cost limit; Hammer of the Gods off the page (PoB has no Glory). Shadow/Duelist 1.0 data saved.
- Done: your 14:35 UTC ask: every build made today gets a provisional 1.0 guide page; 10 theory guides queued, synced to /top-builds every 10 min.
- Now on: real 1.0 builds on the PC's 1.0 PoB (own10). PC made Assassin + Infiltrator (both Viper Strike Dagger); Martial Artist, Knight and the Uber stage are on hold until the server says go.
- Not done: Glory rule for Hammer of the Gods-type skills (missing boss stun facts).

## Held messages (quiet hours)
- 06:13 UTC: the 1.0 PoB pipeline stopped at the tests (3 failed, 294 passed). Live stayed on the old PoB.
- ~09:31 UTC: both PCs went offline for a while; 1.0 had installed itself on PC1. Later back: PoB export works (preflight 1 error: "MeleeSingleTarget gone").
- Reminder: refresh PC chats (/clear + worker prompt).

## Waiting for Kyle
- Nothing blocking. Older open questions: several slot orders in guides; class-weapon rule cost.

## 3 next steps
1. Fix the 3 failing tests that stopped the 1.0 PoB pipeline, so live can move to 1.0.
2. Say go (or not) on the held PC builds: Martial Artist, Knight, Uber stage.
3. Check the Pathfinder Rain of Arrows number and fix the "MeleeSingleTarget gone" preflight error.
