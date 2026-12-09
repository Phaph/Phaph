# Morning report: Wednesday 2026-12-09 (08:00 Mazatlan)

## Night tasks (server session)
- **Finished:** Task 75 part A. Staff and Crossbow now each have a real second-best build instead of a copy of the top one:
  Snap Infernalist (Staff, boss 17.3M) and Shockburst Deadeye (Crossbow). Part B's search comparison
  (normal search vs a deeper one, Spear and Staff) is done too.
- **Running now:** the full builds for part B's deeper search. So far it has finished 2 Spear builds (Shield Wall Gemling:
  1.83M clear / 2.02M boss; Wind Serpent's Fury Gemling: 1.87M clear / 3.50M boss). The Staff builds (Bonestorm Infernalist,
  Flameblast Gemling) aren't done yet. Its result file isn't committed yet.
- **PC work is still paused** (your call from 12-09 ~01:35 UTC). The PC's PoB 0.24.0 rehearsal (job 8) was told to stop; no reply seen.
- **Waiting for Kyle:** nothing is blocked. Two open questions, both old: (1) build guides several times in different
  orders for up to 39% more boss damage, at ~3x the time (Claude suggests: not by default); (2) whether Whetstone's
  "classes keep their own weapons" rule should change once its cost is measured.

## Messages held overnight
- 11:12 (as written in the message): "Breaker queue finished: sweep (0 failed)." The queue log says the sweep ended at 10:12 UTC.

## Nightly sweep (4 builds, old 0.5 game data, PoB 0.23.1)
- **4 of 4 finished, 0 crashed, 0 hung (no timeouts).** 0 of 4 passed every check.
- **Only failure: "too slow"**, every build (37 to 63 minutes; the goal is 20).
- Same 4 builds as last Thursday (12-04): Bonestorm Abyssal Lich 2.94M, Supercharged Slam Smith of Kitava 1.47M, Wind Serpent's Fury
  Spirit Walker 1.41M: same damage as 12-04. Flicker Strike Martial Artist 1.12M, about 2% below 12-04's 1.14M (12-04 was only
  written down rounded, so the exact change isn't known).
- Build times went down 5% to 16% vs 12-04 (Lich 42 -> 40 min, Smith 43 -> 37, Spirit Walker 66 -> 63, Martial Artist 44 -> 37).
- The sweep started 3 hours late (07:14 UTC) because it waited for a Breaker scan to finish.

## Bugs or Lodestone leads
- No new bug seen in the sweep. No new Lodestone lead last night; the deeper-search builds will say whether a deeper search finds
  better Spear or Staff builds (not yet known).

## 3 most useful next steps
1. When the deeper-search builds finish, compare them with the current Staff and Spear picks and decide whether the deeper search is worth its extra time.
2. Decide when PC work resumes (it's paused). Job 8 (PoB 0.24.0 rehearsal) isn't finished or merged.
3. Build speed is still the one check every build fails. The biggest known chunk is the endgame check (~30 of 55 min on a Ranger build).

Not checked this morning: whether the PC replied to the pause, and the newest server commits (git pull was not allowed in this run).
