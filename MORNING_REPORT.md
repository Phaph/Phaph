# Morning report: Sunday 2026-12-27

## Short version
Same as yesterday: nothing new finished overnight. The nightly test sweep has now skipped 8 nights in a row, and the
Lodestone queue has been stuck waiting since Dec 19 (about 8.5 days).

## Builds overnight
- **0 builds tested overnight.** The nightly sweep skipped every night from Dec 20 to Dec 27 with the note "queue busy".
- The newest sweep results are still from **Dec 11** (old pre-release PoB): 5 builds finished, **0 of 5 passed every
  check**. The only problem was speed: each took 30 to 55 minutes.
- No builds timed out (hung) in those results.

## Lodestone (Breaker) queue
- **Still stuck.** All 6,084 lines in its log, from Dec 19 04:00 UTC to 15:00 UTC today (one every 2 minutes), say
  "waiting for the running Breaker scan to finish". Its status file says the same.
- I could not check which scan it is waiting on or whether that scan is still doing work: this check-in can't look at
  running processes. A hung scan is my guess, not checked.
- No new results per ascendancy, no new leads, no timeouts logged.

## Server session (handoff notes)
- The handoff notes were last changed **Dec 18**. Nothing newer is written down, and the only commits since Dec 25
  are the automatic guide syncs and these morning reports, so I can't say what the server session is doing.
- **Waiting for Kyle:** nothing blocking. Two old optional questions: (1) try several gear orders per guide (0-39% more
  boss damage at about 3x the time), (2) whether Whetstone keeps its class-weapon rule.
- Held-back messages: none (the list was empty).

## Also
- I couldn't download the latest repo changes this morning (permission was blocked again), so this uses the files
  already on the server.

## 3 most useful next steps
1. Find the Lodestone scan that has blocked the queue since Dec 19: let it finish, or stop it if it's hung. That also
   unblocks the nightly sweep. (Third morning in a row this is the top item.)
2. Bring the handoff notes up to date: nothing written since Dec 18.
3. Allow this morning check-in to run `git pull` and look at running processes, so it can tell a hung scan from a slow one.
