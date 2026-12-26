# Morning report: Saturday 2026-12-26

## Short version
Nothing new finished overnight. The nightly test sweep has not run for a week, and the Lodestone queue has been
stuck waiting since Dec 19.

## Builds overnight
- **0 builds tested overnight.** The nightly sweep skipped every night from Dec 20 to Dec 26 with the note "queue busy".
- The newest sweep results are from **Dec 11** (old pre-release PoB): 5 builds finished, **0 of 5 passed every check**.
  The only problem was speed: each took 30 to 55 minutes.
- No builds timed out (hung) in those results.

## Lodestone (Breaker) queue
- **Stuck for about 7 days.** Every line in its log since Dec 19 04:00 UTC (5,365 lines, one every 2 minutes, last
  at 15:00 UTC today) says "waiting for the running Breaker scan to finish". Its status file says the same.
- I could not check which scan it is waiting on or whether that scan is still doing work: this check-in can't look at
  running processes. It may be a scan that is hung. That's a guess, not checked.
- No new results per ascendancy, no new leads, no timeouts logged.

## Server session (handoff notes)
- The handoff notes were last updated **Dec 18, 07:05 UTC**. Nothing newer is written down, so I can't say what the
  server session has done since.
- At that point it was running: the 1.0 build factory (21 ascendancies left after Chronomancer) and a rebuild queue
  (Earthquake Titan running, 5 more waiting).
- Finished by Dec 18: Bloodmoon Pathfinder (boss 605,589), Bloodmoon Lich rebuild, Chronomancer Bonestorm
  (boss 1,041,642). A stuck builder was stopped and its 6 jobs were moved.
- **Waiting for Kyle:** nothing blocking. Two open questions are old and optional: (1) try several gear orders per
  guide (measured 0-39% more boss damage at about 3x the time), (2) whether Whetstone keeps its class-weapon rule.
- Held-back messages: none (the list was empty).

## Also
- I couldn't download the latest repo changes this morning (permission was blocked), so the report uses the files
  already on the server.

## 3 most useful next steps
1. Find the Lodestone scan that has blocked the queue since Dec 19: let it finish, or stop it if it's hung. That
   also unblocks the nightly sweep.
2. Bring the handoff notes up to date: nothing has been written since Dec 18.
3. Once the queue is free, run one sweep on the current 1.0 PoB so the pass/fail numbers are current again.
