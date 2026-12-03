# Morning report: Thursday 2026-12-03

## Last night's test run (5 builds, 04:00 to 07:52 UTC)
- **5 of 5 builds finished. None hung or timed out. 0 of 5 passed every check.**
- The failure every build had: **too slow.** Builds took 34 to 57 minutes, and the limit is 20. They are 27 to 31% faster than on 11-29,
  but still not close to the limit.
- 2 builds came up short on skills at endgame: the Lich had 5 skills and the Shaman had 4.

| Build | Damage (Uber) | Time |
|---|---|---|
| Bonestorm Lich (staff) | 3.12M | 37 min |
| Supercharged Slam Warbringer (2H mace) | 2.57M | 49 min |
| Wind Serpent's Fury Amazon (spear) | 1.20M | 57 min |
| Rapid Shot Gemling Legionnaire (crossbow) | 2.61M | 53 min |
| Flame Breath Shaman (talisman) | 3.04M | 34 min |

## Things that looked like bugs
- **The Gemling's endgame build did less damage than its mid-game build.** The server session checked this and it is **not a bug**: the
  endgame build is made for bosses. Its boss damage went up 50% (1.93M to 2.89M), and its damage against regular monsters went down 34%.
  The Witchhunter (12-02) had the same pattern and has not been re-checked.
- Warbringer and Gemling damage fell a lot compared with 11-29 (8.17M to 2.57M, and 5.96M to 2.61M). The cause is a fix from earlier
  (Earthquake damage was being over-counted), so the new numbers are the more honest ones.
- No Lodestone leads came in overnight. Lodestone's queue only ran this test.

## What the server session did
- Finished: read last night's test run, and checked the Gemling build (not a bug, see above).
- Working on now: nothing. It is waiting for tonight's test run (04:00 UTC 12-04).
- Tasks still open: 29 (no game data for it), 34 (needs a build run), 53 (needs the PC), 56 (needs Kyle), and 9-11 and 14 (old
  features; check they are still wanted before starting).
- **Waiting for Kyle (nothing is blocked):**
  - Should guides try several gear orders? It gains 0-39% boss damage but takes about 3 times as long. Claude's advice: not by default.
  - Should Whetstone keep the rule that each class only uses its own weapons?
- Held messages from quiet hours: one message. It said the 08:51 test run finished with 0 failures.

## 3 most useful next steps
1. **Build speed.** All 5 builds still fail on time. The skill search is now the slowest part, and speeding it up needs design work.
2. **Missing skills at endgame.** Find out why the Lich and Shaman ended up with only 5 and 4 skills.
3. **Patch-notes day practice.** This is the next item on the roadmap, and the PC tasks (34, 53) can be done when you are back on the PC.

*Not checked this morning: the full results file (only its log was read), and the Witchhunter's endgame vs mid-game damage.*
