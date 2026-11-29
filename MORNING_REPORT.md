# Morning report, Sunday 2026-11-29 (08:00 Mazatlan)

## What the server session did
- **Finished since yesterday:** task 59 (faster skill search: about 7% less search time on big prompts, same results), task 60 (Disciple djinn gems now level-capped), task 61 (prompts that name no class no longer throw away strong skills on other classes' weapons: "bleed build" now finds Amazon Rake Spear at 382k, up from Detonate Dead at 216k, +77%). The live engine is 2026-11-29.4, with 265 tests passing.
- **Working on now:** task 62, which checks how much task 61 changed real prompts. 1 of 3 test prompts has finished ("lightning minion build"); I haven't read its result yet. The other two are "physical melee build" and "poison totem build".
- **Also running:** Lodestone's weapon finalists re-run (task 38). It has searched 6 of 17 weapon types and finished 3 full builds so far: Rapid Shot Deadeye 8.97M, Ice Shot Deadeye 2.87M, Rain of Arrows Titan 2.16M. It will take many more hours (estimate).

## Last night's sweep
- **There was no new sweep last night.** The server was busy with the finalists run, so the nightly job skipped. The last sweep (Saturday's, on the older engine) finished at 03:37 Mazatlan: **23 of 23 builds finished, 0 passed every check.**
- Most common failure: **"slow" on all 23** (47 to 101 minutes per build). Task 59 cut only about 7% of that.
- Other failures, all already fixed on the live engine but not yet confirmed by a new sweep: 2 attribute shortfalls at Interludes (Deadeye, Ritualist), the Disciple's djinn gem level, and Shaman's extra fake skill.
- **Timeouts (hung builds): none.** The queue reported 0 failed.

## Bugs or Lodestone leads
- No new bugs and no new Lodestone leads. Bonestorm is still #1 for every caster class, and the notes already treat that as a possible flaw in how we model Bonestorm, not a find.

## Messages held overnight
- 11:37 Berlin: the Breaker queue finished its sweep with 0 failed.
- 14:12 Berlin: engine 2026-11-29.4 went live (the bleed / Rake change above).

## Waiting for you
1. Mageblood / Megalomaniac: should guides assume a typical roll instead of a hand-picked one? With a typical roll the engine drops Mageblood in 9 of 12 test builds.
2. Should Whetstone guides try several gear slot orders? This gains 0-39% boss damage but makes the last stage about 3x slower. My recommendation is no, not by default.
3. Class-weapon rule for Whetstone (open question, comes later).

## 3 most useful next steps
1. Let finalists and task 62 finish, then write up which winners changed.
2. Get the next sweep running on the new engine, to confirm the attribute, djinn and Shaman fixes. It needs a free server, so it comes after the finalists run.
3. Build speed is still the biggest problem: every build takes about an hour. The stage builds, not the search, are now the main cost.

Not checked: I couldn't run git pull (it needed approval), so this report uses the server's local copy.
