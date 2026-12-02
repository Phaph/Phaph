# Morning report, 2026-12-02

## Last night's test run (5 builds, 1 of the 5 nightly groups)
- **5 of 5 builds finished. 0 of 5 passed every check.** None hung or timed out, and nothing crashed.
- **The one failure, on all 5: too slow.** Each build took 30 to 61 minutes (the goal is under 20).
  - Blood Mage (Bonestorm): 42 min, 2.03M damage
  - Titan (Supercharged Slam): 35 min, 3.21M
  - Disciple of Varashta (Bonestorm): 61 min, 4.29M
  - Witchhunter (Rapid Shot): 41 min, 2.49M
  - Oracle (Flame Breath): 30 min, 4.35M
- Good news: the same 5 builds took 34-46% less time than on 11-29.
- Damage moved a lot since 11-29 (Titan 10.88M down to 3.21M, Witchhunter 3.79M down to 2.49M, Disciple and Oracle up). These numbers mix several engine changes, including Mageblood and Megalomaniac now being counted at a typical roll instead of the best roll. Nobody has worked out how much of each drop comes from which change.

## What the server session did
- **Finished task 66 (practice reading a big patch's notes):** it turned the 0.5.0 patch notes into a list of changes in 4 minutes, without looking at the answers first. Gems: 19 of 39 matched Path of Building exactly. 3 more weren't in Path of Building's update, and only 2 were real misreads. Uniques: 18 of 19 right.
- **Now:** no big task left. The open tasks need the PC, game data that doesn't exist yet, or you.
- **Held-back messages from quiet hours:** "Breaker queue finished: sweep (0 failed)" (08:29) and the task 66 result above.

## Possible bug
- The Witchhunter's top-level build (Uber Endgame, 2.49M) does less damage than its Mid Endgame build (3.20M). On 11-29, 3 of 23 builds did this too, so it isn't new. Nobody has looked into why.

## Lodestone (Breaker) leads
- None new last night.

## Waiting for you (nothing is blocked)
- Should Whetstone guides try several gear orders? It costs about 3x the time for 0-39% more boss damage. Claude's recommendation: not by default.
- Whetstone's rule that each class only uses its own weapons: should it change once we can show what the rule costs?

## 3 most useful next steps
1. Speed up the skill search, which is now the slowest part of a build. This is design work, not a quick fix.
2. Find out why the Witchhunter's Uber build does less damage than its Mid build.
3. When you're back at the PC: the PC-only tasks (ladder checks and the Path of Building export).

Note: this morning check couldn't run "git pull" (it needed approval). The local copy already has the server's 12-02 notes. I didn't check whether anything newer is on GitHub.
