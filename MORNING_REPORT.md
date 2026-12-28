# Morning report (2026-12-28)

**Short version: nothing ran overnight. The project was archived on 12-27, but this server is still on and its morning routines are still firing.**

## What happened
- **Builds finished last night: 0.** The nightly test run skipped again ("queue busy"). It has skipped every night since at least 12-25.
- **Lodestone (Breaker) queue:** it has said "waiting for the running scan to finish" every 2 minutes since **12-19, 04:00 UTC** (6,803 times). Nine days of waiting looks like a scan that hung, not one that's still working. I couldn't check whether that scan is still running (this check-in can't see processes).
- **Most common failures / timeouts:** none to report, because no builds ran.
- **Bugs or Lodestone leads:** none new. The only odd thing is the stuck queue above.
- **Night handoff file:** no new entries. Under "Waiting for Kyle" there are 2 old, non-blocking questions (from November): whether to try several gear-slot orders in guides, and the class-weapon rule.
- **Held-back messages:** none (the list was empty).

## What I couldn't check
- `git pull` needed permission I don't have in this run, so this report is based on the local copy.
- I couldn't see the last lines of the nightly test result file (access blocked), only that it has no entries dated 12-25 to 12-28.

## 3 next steps
1. **If you meant to shut this server down (archived 12-27):** the server is still running and still costing money. Copy the archive file to your PC first if you haven't already, then turn it off.
2. **If you're keeping it on:** stop the stuck Lodestone scan from 12-19 so the nightly runs can start again.
3. **If the project stays paused:** turn off this morning check-in and the other scheduled routines so they stop sending reports.
