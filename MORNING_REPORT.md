# Morning report: Sunday 2026-12-20

Written 15:00 UTC (08:00 Mazatlan). This check-in only reads logs. It was not allowed to run `git pull`, so it used the server's own copy.

## The short version
- **The project is paused, as you asked on 12-19**, and the server session is set to stay quiet until 12-30. Little ran overnight.
- **Path of Building 0.27.0 is out, but the site did not switch to it.** 4 of our checks failed on it. The last switch on record is to 0.26.0.
- **The nightly sweep is stuck and has not run.** It will not start by itself (reason below).

## What got finished
- **Your current build page is live:** /phaph-current/ (Incendiary Shot + Oil Grenade Gemling), linked from the home page.
- **The big build run finished on 12-19:** 44 builds, 2 each for 22 ascendancies. Shadow, Duelist and Tactician were left out. Top boss DPS:
  - Lich, Flameblast Wand: 5,272,175
  - Infernalist, Bonestorm Wand: 5,234,142
  - Acolyte of Chayula, Bonestorm Staff: 3,874,119
  - Acolyte of Chayula, Flameblast Wand: 3,379,823
  - Warbringer, Bonestorm Wand: 3,358,093
- These are calculator numbers, not tested in game. Bonestorm was the search's first pick on all 22 ascendancies. An earlier test found the search overrates it, so this is not a new discovery.
- The server's task notes were last updated on 12-18, so later work may be missing here.

## Nightly sweep and Breaker queue
- **Builds finished last night: 0. Builds that passed every check: 0.** Nothing ran.
- The newest sweep results are still from 12-11, on the old pre-1.0 version: 5 builds finished, 0 passed every check. All 5 failed for being slow (31 to 55 minutes). None hung.
- **Why it is stuck:** the queue waits until nothing else is open on the server. Two leftover workers are still open: one named "phaphcur", and the guide builder "prov10d", which is paused. The queue has been waiting since 12-19 04:00 UTC, and last night's sweep was skipped because of it.
- No new Breaker leads.

## Looks like a bug
PoB 0.27.0 failed 4 checks (332 passed):
1. No useful spirit buff was found for a level 90 Monk.
2. Skeleton builds count only one skeleton, and spirit shows as overspent (-30).
3. A boss skill (Rolling Slam) shows 0 damage.
4. Flameblast's timing is off by 0.6 seconds. That is the same size as the release time we add ourselves, so PoB may now count it too. This is a guess, not checked.

The first two may share a cause in how the new version handles spirit (also a guess). The same 4 failed on the last test version before the release.

## Messages held overnight
- 2 new: the test version and 0.27.0 both stopped at the checks (covered above).
- 4 old ones, already in the 12-17 report: Galvanic Rounds guides, the gear tie-order fix, Plasma Blast guides, and the /Phaph/ + Flameblast rebuilds.

## Waiting for you
Nothing is blocked. Two old questions are still open:
- Should Whetstone guides try several gear orders? Claude's advice: not by default.
- Should Whetstone keep its class-weapon rule? This one waits on a test first.

## 3 most useful next steps (when you want to un-pause)
1. Fix the 4 failed checks so the site can move to PoB 0.27.0.
2. Close the two leftover workers if they are no longer needed, so the sweep can run. Check first whether prov10d still has guides to build.
3. Redo the older builds in the big run. 8 ascendancies were built before the 12-17 gear fix, so some may be rated too low.
