# Morning report: Monday 2026-12-21

Written 15:00 UTC (08:00 Mazatlan). This check-in only reads logs. It was not allowed to run `git pull` or look at running processes, so it used the server's own copy and could not see what is actually running.

## The short version
- **Nothing new since yesterday.** The project is still paused (your 12-19 call). No new commits since yesterday's report except the report itself.
- **The nightly sweep is still stuck.** It has now waited about 59 hours (since 12-19 04:00 UTC) and skipped both last night and the night before.
- No held messages overnight. No new Breaker leads.

## What got finished
- Nothing new overnight. The last real work on record is your /phaph-current/ page (12-20).
- The server's task notes were last updated on 12-18, so anything the server session did later is not written down there.

## Nightly sweep and Breaker queue
- **Builds finished last night: 0. Builds that passed every check: 0.** Nothing ran.
- Newest sweep results are still from 12-11, on the old pre-1.0 version: 5 builds finished, 0 passed every check, all 5 failed only for being slow (31 to 55 minutes). None hung (no timeouts).
- **Why it is stuck:** the queue waits until no other build job is open. Yesterday's report found two leftover workers ("phaphcur" and the paused guide builder "prov10d"). I could not check today whether they are still open, but the queue is still waiting, so very likely yes.

## Looks like a bug (unchanged from yesterday)
PoB 0.27.0 failed 4 of our checks, so the site stays on 0.26.0: no useful spirit buff for a level 90 Monk; skeleton builds count one skeleton and show spirit overspent; Rolling Slam shows 0 damage; Flameblast timing is off by 0.6 seconds (maybe PoB now counts the release time we add ourselves: a guess, not checked).

## Waiting for you
Nothing is blocked. Two old questions are still open: several gear orders in guides (Claude's advice: not by default), and whether Whetstone keeps its class-weapon rule (waits on a test).

## 3 most useful next steps (when you want to un-pause)
1. Fix the 4 failed checks so the site can move to PoB 0.27.0.
2. Close the leftover workers if they are no longer needed, so the sweep can run again (check first whether prov10d still has guides to build).
3. Redo the 8 ascendancies in the big run that were built before the 12-17 gear fix; some may be rated too low.
