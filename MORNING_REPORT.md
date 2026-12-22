# Morning report: Tuesday 2026-12-22

## Headline
**No nightly sweep has finished since 12-11.** Last night (12-22) the sweep was skipped again because the queue was busy. The Breaker queue has been stuck behind one running scan since **12-19 04:00 UTC**, about 3.5 days. It checks every 2 minutes and was still waiting at 15:00 UTC today.

## Builds last night
- **0 builds finished.** The A-to-Z sweep did not run on 12-20, 12-21 or 12-22 ("queue busy"). It started on 12-19, but the sweep's results file is still the one from 12-11, so the 12-19 run never got as far as writing results.
- Last finished sweep (12-11, old PoB 0.23.1): 5 builds, 0 passed every check. The only problem was speed: every build took 30 to 55 minutes. No builds hung.
- **Timeouts:** none recorded. The queue itself is the thing that's stuck.

## Server session (from NIGHT_TASKS.md)
- The newest note in the handoff is from **12-18 07:05 UTC**, so it hasn't been updated in 4 days. Your memory notes say the /phaph-current/ page (12-20) and the cold Cyclone build (12-22) were done after that, but the handoff doesn't mention them.
- As of 12-18: the build factory was working through 21 ascendancies, the 1.0 builder was rebuilding about 12 older guides, and Shadow/Duelist was still on hold until PoB reads their ascendancies.
- **Waiting for Kyle:** nothing blocking. Two old questions are still open: whether guides should try several slot orders, and whether the class-weapon rule should change for Whetstone.
- Held-back messages (pending.txt): none.
- Job status file: "breaker-queue: waiting for the running Breaker scan to finish" (written at 16:00).

## Bugs or leads
- **Likely bug (my guess, not checked):** the queue sees something as a "running scan" and has blocked every scheduled job for 3.5 days. On 12-12 the same thing happened when the 1.0 builders counted as a running scan. A builder or factory container may be doing it again.
- No new Breaker leads.

## 3 most useful next steps
1. Have the server session find out what the queue is waiting on. Then stop it if it's a leftover, or exclude it from the "running scan" check if it's a builder.
2. Bring the handoff notes up to date (last entry 12-18), so the next session knows what's running.
3. Once the queue is free, run one sweep on the 1.0 PoB. The last good sweep used the old 0.23.1, so it says nothing about the live builds.

## Not checked
- I couldn't pull the latest code this morning (the pull needed an approval nobody was there to give), so the notes above may be missing the newest commits.
- I didn't look at which containers are running right now.
