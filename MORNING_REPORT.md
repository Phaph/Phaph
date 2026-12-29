# Morning report (2026-12-29)

**Short version: nothing ran overnight, for the second morning in a row. The project was archived on 12-27, but this server is still on and its routines are still firing.**

## What happened
- **Builds finished last night: 0.** The nightly test run skipped again ("queue busy", 04:00 UTC). It has skipped every night since 12-20. The last test run that actually ran was 12-19.
- **Lodestone (Breaker) queue:** still saying "waiting for the running scan to finish" every 2 minutes since **12-19, 04:00 UTC** (now 7,522 times, last at 14:14 UTC today). Ten days of waiting looks like a hung scan, not a working one (my guess: I can't see running processes from this check-in).
- **Most common failures / timeouts:** none, because no builds ran. The last A-to-Z test file is from 12-11: 5 builds, all flagged only as slow (30 to 55 minutes each).
- **Bugs or Lodestone leads:** none new. The only problem is the stuck queue above.
- **Night handoff file:** no new entries. "Waiting for Kyle": nothing blocking.
- **Held-back messages:** none (the list was empty).

## What I couldn't check
- `git pull` needed a permission this run doesn't have, so this is based on the local copy.
- I couldn't check if the stuck scan is still running, or what it is.

## 3 next steps
1. **If you meant to shut this server down:** it is still on and still costing money. Make sure the archive is on your PC, then turn it off.
2. **If you're keeping it on:** stop the stuck Lodestone scan from 12-19 so nightly runs can start again.
3. **If the project stays paused:** turn off this morning check-in and the other scheduled routines.
