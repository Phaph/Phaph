# Morning report: Wednesday 2026-12-23 (written 15:00 UTC, 08:00 Mazatlan)

## Short version
Nothing new got tested overnight. The nightly build check has been skipped for 4 nights in a row, and the
Lodestone queue has been stuck waiting for 4.5 days. The test suite for the newest PoB update failed twice
overnight (5 tests each time), so the live site is still on the older PoB. That part is working as designed.

## Builds tested overnight
- **0 builds** finished. The nightly check skipped Dec 20, 21, 22 and 23 ("queue busy"). The last one started
  was Dec 19, and its results are not in the sweep file.
- The newest results in the sweep file are from **Dec 11** (old PoB 0.23.1): 5 builds, **0 of 5 passed every
  check**. Every one failed only because it was slow (31 to 55 minutes each). None hung.
- Timeouts (hung builds): none recorded.

## Held messages from quiet hours
- 06:10 UTC: the new PoB update (dev_e18d730c) stopped at the test suite: 5 failed, 331 passed, 4 skipped.
  The live site stays on the old PoB.
- 09:11 UTC: a newer update (dev_253ac8a8) stopped the same way: again 5 failed, 331 passed, 4 skipped.
- The same 5 failures on two different PoB versions suggests something in our engine or tests needs updating,
  not a one-off. That's a guess: I didn't check which tests failed.

## Things that look wrong
1. **Lodestone queue stuck since Dec 19 04:00 UTC.** Its status still says "waiting for the running Breaker scan
   to finish" (last entry 14:59 UTC today). Either a very long scan is running or an old lock file was left
   behind. I didn't check which.
2. **The handoff notes are 5 days old.** The night session last wrote to NIGHT_TASKS.md on Dec 18. So I can't
   tell you what it finished or what it's working on now. Under "Waiting for Kyle" there is nothing blocking.
   There are 2 old optional questions: several slot orders for guides, and whether Whetstone keeps the
   class-weapon rule.
3. This check-in wasn't allowed to run "git pull", so the report is based on the copy already on the server.

## 3 most useful next steps
1. Find out what has held the Lodestone queue since Dec 19. Finish or clear it so the nightly checks run again.
2. Look at the 5 failing tests from this morning's PoB update so the live site can move to the new PoB.
3. Ask the server session to update NIGHT_TASKS.md, so tomorrow's report can say what got done.
