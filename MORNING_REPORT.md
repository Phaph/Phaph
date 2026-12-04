# Morning report: Friday 2026-12-04

## Last night's test run (4 builds, 04:00 to 07:15 UTC)
- **4 of 4 builds finished. None hung or timed out. 0 of 4 passed every check.**
- The only failure, on every build: **too slow.** Builds took 42 to 66 minutes, and the limit is 20. They are 16 to 31% faster
  than on 11-29, but still far from the limit.
- No other problems were flagged (no missing skills this time).

| Build | Damage (Uber) | Time |
|---|---|---|
| Bonestorm Abyssal Lich (staff) | 2.94M | 42 min |
| Supercharged Slam Smith of Kitava (2H mace) | 1.47M | 43 min |
| Wind Serpent's Fury Spirit Walker (spear) | 1.41M | 66 min |
| Flicker Strike Martial Artist (staff) | 1.14M | 44 min |

## Things that looked like bugs
- **The Martial Artist's endgame build did less damage than its mid-game build** (1.14M vs 2.79M). The server session checked it:
  **not a bug.** The endgame build is made for bosses, and its boss damage went up 35% (1.54M to 2.08M). The Gemling had the same pattern yesterday.
  The other 3 builds also do more boss damage at endgame than at mid-game.
- All 4 builds do less damage than on 11-29 (for example Smith of Kitava 8.41M to 1.47M). Part of this is the Earthquake fix (it was
  over-counted before). The server session hasn't worked out how much of the drop each change caused.
- Mageblood is still worn at endgame in 3 of 4 builds.
- No Lodestone leads came in overnight. Lodestone's queue only ran this test.

## What the server session did
- Finished: read last night's test run and checked each build's boss damage (see above).
- Working on now: nothing. It is waiting for tonight's test run (04:00 UTC 12-05).
- Tasks still open: 29 (no game data for it), 34 (needs a build run), 53 (needs the PC), 56 (needs Kyle), and 9-11 and 14 (old
  features; check they are still wanted before starting).
- **Waiting for Kyle (nothing is blocked):**
  - Should guides try several gear orders? It gains 0-39% boss damage but takes about 3 times as long. Claude's advice: not by default.
  - Should Whetstone keep the rule that each class only uses its own weapons?
- Held messages from quiet hours: one message. It said Lodestone's queue finished the test run with 0 failures.

## 3 most useful next steps
1. **Build speed.** All 4 builds still fail on time. The skill search is the slowest part now, and speeding it up needs design work.
2. **Find out why damage dropped since 11-29.** All 4 builds lost 36-83%. Earthquake's fix explains some of it, but not all of it has been measured.
3. **Re-check the Witchhunter** (12-02, endgame below mid-game) the same way, to confirm it's the same boss trade-off and not a bug.

*Not checked this morning: the full results file (only its log and the server session's notes were read).*
