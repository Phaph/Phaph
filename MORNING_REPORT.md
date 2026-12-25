# Morning report, 2026-12-25

## Builds overnight
- **No nightly test run again.** The nightly A-to-Z check was skipped for the 6th night in a row (12-20 to 12-25)
  because the build queue was busy. The last full run on file is from 12-11 (old PoB 0.23.1): 5 builds, all
  flagged "slow" (30 to 55 minutes each). So there are no new pass/fail counts.
- **Lodestone (Breaker) queue: nothing finished.** Its log still says only "waiting for the running scan to finish"
  every 2 minutes, from 12-19 04:00 UTC to 14:59 UTC today (4,645 lines, nothing else). No results per ascendancy,
  and no timeouts written down.
  - **Likely bug (not checked):** a scan that has blocked the queue for 6+ days is probably hung, or the queue is
    waiting on a lock left by a scan that died. I did not look at running processes.

## Held messages
None: the overnight message file was empty.

## Server session
NIGHT_TASKS.md's handoff notes still stop at 12-18 (last edit 12-18 07:05 UTC), so they don't show what the server
session has done since. The only commits since 12-24 are automatic guide syncs and these reports.
**Waiting for Kyle** (old, nothing blocked): several slot orders in guides (Claude's advice: not by default), and
whether Whetstone should keep its class-weapon rule.

## 3 most useful next steps
1. Find out why the Breaker scan has blocked the queue since 12-19 and clear it; it also blocks the nightly check.
2. Retest PoB v0.28.0 for the 1.0 switch (yesterday's report: it stopped at the first check; not looked at since).
3. Get the server session to update its handoff notes so these reports can say what it is working on.
