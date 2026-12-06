# Morning report, Sunday 6 Dec 2026

## Overnight
- The full Saturday check of all 23 builds (one per ascendancy) ran from 05:40 UTC Saturday to 07:10 UTC today, about 25.5 hours. All 23 finished. None crashed and none hung, so no timeouts.
- The usual 04:00 UTC nightly check was skipped today because the server was still busy with the Saturday run. That is expected.
- Message held back overnight (now cleared): "Breaker queue finished: sweep (0 failed)."
- Job status: the Breaker queue is finished and idle.

## Results
- **0 of 23 builds passed every check.**
- Most common failure: **"slow" on all 23.** Each build took 42 to 105 minutes, and the limit is 20. Slowest: Tactician (105 min), Spirit Walker (102), Disciple of Varashta (99). Fastest: Lich (42), Shaman (45).
- Second failure: **too few skills at endgame** on 2 builds. Lich has 5 and Shaman has 4.
- Highest damage: Bonestorm Chronomancer 6.65M, Bonestorm Infernalist 4.64M, Flame Breath Oracle 4.35M. Lowest: Rain of Arrows Pathfinder 0.30M and Rain of Arrows Deadeye 0.67M.

## Things that look off (not checked yet)
- **Both bow builds are far below everything else** (0.30M and 0.67M; every other build is 1.1M or more). Earlier notes already listed bows as weak, but neither build was looked at last night.
- **The Lich and Shaman builds use too few skills.** Not looked into.
- **Speed hasn't moved.** This run used one machine at full load, so its times may not compare directly with the weekday runs (30 to 60 min). That is a guess I haven't checked.
- **No new Breaker leads overnight.** The last lead results are PC job 1 from 5 Dec (Bonestorm on a wand is #1 for mapping).

## Server session
- Finished: PC job 1 (the baseline before the 1.0 patch), merged on 5 Dec; the Dec 7 rehearsal; the 1.0 placeholder gems (tools only, not live); and the plan for patch-notes day.
- Working on now: nothing is running. Next is patch-notes day (Dec 7) and the patched half of the PC run.
- Waiting for Kyle: nothing is blocked. Two open questions, both low priority: whether Whetstone should try several slot orders (my suggestion: not by default), and whether the class-weapon rule should change.

## 3 most useful next steps
1. Before notes day, find out why the two bow builds are so low. It is either a real weakness or a bug.
2. Look at why Lich and Shaman end up with only 4 or 5 skills.
3. Keep the server free for patch-notes day (Dec 7). After that, return to build speed. The skill search is now the biggest part of the time.

Note: `git pull` was blocked by this session's permissions, so this report may not include commits pushed overnight.
