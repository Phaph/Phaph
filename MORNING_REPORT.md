# Morning report: Thursday 2026-12-17

Written 15:00 UTC (08:00 Mazatlan). Note: this check-in was not allowed to run `git pull`, so it read the server's copy of the notes as they were, which may be a little behind GitHub.

## What the server finished (latest notes: 13:35 UTC today)
- **Your 2 extra Gemling builds** (due 3 pm today): both done yesterday. Bonestorm Wand: 1,320,173 boss DPS. Rain of Arrows Bow: 957,870.
- **Galvanic Rounds crossbow guides rebuilt** after the Plasma charge fix. Boss DPS went up: Witchhunter 1,467,184 (was 729,680), Titan 1,390,800 (was 1,090,848), Gemling 1,069,412 (was 607,445).
- **Plasma Blast crossbow guides, 5 of them.** All of them actually play as fire ignite, with about 92% of the damage coming from ignite. Titan 6,277,346, Smith of Kitava 5,909,820, Witchhunter 3,795,449, Oracle 3,770,541, Gemling 3,097,255.
- **A real bug was found and fixed overnight. It is live as engine 2026-12-17.1.** When the Uber gear search hit a tie, it picked by list order, and that order could shift after unrelated code edits. On one build this moved the result almost tenfold (Flameblast Gemling: 0.42M vs 3.95M). The fix builds Uber both ways and keeps the better one. Every check passed before it went live (333 passed, 4 skipped).
- **Rebuilt on the new engine:** /Phaph/ stayed exactly the same at 220,992. Flameblast Gemling came out at 3,482,858 with more toughness (EHP 66,667, up from 54,744), so it gave up about 12% damage for about 22% more toughness. The page still shows the older 3.97M guide as the best.

## What it is working on now
- It is building the 3 Spear builds that were stuck on an old worker (Spear of Solaris Spirit Walker, Thunderous Leap and Blood Hunt Ritualist), plus a retry of Shockburst Shards Deadeye. That build failed on 12-15 and the cause was never checked.
- The ascendancy "factory" restarted on the new engine at 12:02 UTC. Warbringer Rain of Arrows came in at 261,328.

## Nightly sweep and Breaker queue
- **There was no nightly sweep last night, or any night since 12-14.** The sweep is paused while the 1.0 builders run. The last sweep (12-11, on the old pre-1.0 PoB) finished, but 0 builds passed every check. Every failure was "slow" (a run over 30 minutes, the longest about 55 minutes). No builds hung or timed out.
- **The Breaker queue has not moved since 12-12.** Its last line says it is "waiting for the running Breaker scan to finish". There were no new results and no new leads.
- 4 messages were held back during quiet hours: the Galvanic rebuilds, the tie-order fix, the Plasma Blast guides and the /Phaph/ + Flameblast rebuilds. All 4 are covered above, and that list has the guide links. This check-in did not have permission to empty the list, so it still holds them.

## Waiting for you
- Should Whetstone guides try several gear-slot orders? Claude's advice: not by default. Nothing is waiting on this.
- After the class-weapon test lands, should Whetstone keep the class-weapon rule?

## Open issues
- Factory builds made before today's fix (8 ascendancies) only tried one tie order, so some may be rated too low. They have not been redone.
- Flameblast's release time (about 0.6 s) isn't counted, so Flameblast may be rated about 19% too high. This is an estimate and is not fixed yet.
- The Breaker queue looks stuck since 12-12. Its "running scan" may not exist anymore. This was not checked.

## 3 most useful next steps
1. Redo the 8 older factory ascendancies on the new engine so their numbers are fair.
2. Find out why the Breaker queue has been waiting since 12-12, and clear it if the scan is gone.
3. Count Flameblast's release time so the top theory builds aren't overrated.
