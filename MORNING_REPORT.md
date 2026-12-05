# Morning report, Saturday 2026-12-05 (08:00 Mazatlan)

## Server work
- Done since yesterday: the Lodestone search now ranks builds by mapping (clearing packs) first, with boss damage shown beside it. The revealed 1.0 skills from poe2db are loaded as test-only gems (not on the live site). The Dec 7 patch-day practice run worked from start to finish and found one gap, now fixed: result files now say which game version they were built on.
- Working on now: the full Saturday A-to-Z sweep. It started at 05:40 UTC (it waited about 1.5 hours for a Lodestone scan to finish) and should end around 21:00 UTC.
- Waiting for Kyle: nothing is blocked. Two open questions: (1) should Whetstone guides try several build orders (slower, up to 39% more boss damage)? Claude says not by default. (2) Should Whetstone keep the class-weapon rule? We'll show you what the rule costs first.
- Messages held back overnight: none.

## Overnight sweep (still running: 10 builds done so far)
- **Builds that passed every check: 0 of 10.**
- **Most common failure: too slow.** All 10 took 42 to 68 minutes to build. The limit is 20.
- One other failure: the Lich build has only 5 skills at endgame.
- **Hung builds (timeouts): none.**
- Picks so far: Bonestorm on all 5 caster builds, Supercharged Slam on all 3 strength builds, Rain of Arrows on both bow builds.

## Worth a look (guesses, not checked)
- Both bow builds deal far less damage than the rest: Pathfinder 0.30M and Deadeye 0.67M, against 1.5M to 4.6M for the others. That could be a bug or a weak pick. I haven't compared them with earlier sweeps.
- The same skill won for every caster. That could be a real sign Bonestorm is strong, or a sign the search leans one way. I haven't checked which.
- No new Lodestone leads came in overnight.

## Next 3 steps
1. Once the sweep ends tonight, find out why the bow builds score so low.
2. Build speed is still the check every build fails. The skill search now takes the most time, so it's next to speed up.
3. Dec 7 patch notes: run the practice steps for real when the notes are out (in PC_TODO.md).

Note: this morning's check couldn't download the latest changes (that needed approval), so this report uses the server's copy of the notes.
