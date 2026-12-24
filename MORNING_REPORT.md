# Morning report, 2026-12-24

## Builds overnight
- **No nightly test run happened.** The nightly A-to-Z check was skipped on 12-22, 12-23 and 12-24 because the
  build queue was busy. The last full run was 12-11 (old PoB 0.23.1), so there are no new pass/fail counts.
- **Lodestone (Breaker) queue: nothing finished.** Its log has said only "waiting for the running scan to finish"
  every 2 minutes since at least 12-19 04:00 UTC, and still did at 15:59 today. No results per ascendancy, and no
  timeouts were written down.
  - **Possible bug (not checked):** a scan that has blocked the queue for 5+ days may be hung, or the queue may be
    waiting on a lock left behind by a scan that died. I did not look at running processes.

## 1.0 auto-switch (messages held overnight)
The live site is still on the old PoB. Four tries today stopped before going live:
- 06:45 UTC, PoB dev 3e66e132: test suite had 6 failures (330 passed, 4 skipped).
- 08:37 UTC (PoB release v0.28.0), 09:07 UTC (dev b949cfcb), 13:37 UTC (dev 4db025ba): all stopped at the first
  check (preflight, 10 lines in preflight.txt). Not read.
- So **PoB v0.28.0 is out** and has not been tested past preflight yet.

## Server session
NIGHT_TASKS.md's handoff notes stop at 12-18, so they don't show what the server session has been doing since then.
**Waiting for Kyle** (old, nothing blocked): several slot orders in guides (Claude's advice: not by default), and
whether Whetstone should keep its class-weapon rule.

## 3 most useful next steps
1. Find out why the Breaker scan has blocked the queue since 12-19 (still running, or dead and holding the queue)
   and clear it. It also blocks the nightly check.
2. Read preflight.txt and fix whatever stops PoB v0.28.0, then rerun the 1.0 auto-switch.
3. Look at the 6 test failures on PoB dev 3e66e132; they will likely show up on v0.28.0 too (a guess).
