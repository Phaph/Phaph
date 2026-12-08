# Morning report, Tuesday 2026-12-08 (8 am Mazatlan)

## Your 1.0 predictions are ready
The overnight plan (task 76) is done. **LAUNCH_PREDICTIONS_1_0.md** (repo root, "Short version" at the top) has the
launch-day predictions. All numbers are estimates: old passive tree, no new classes or gems, notes without numbers left out.
- Best for mapping: Bonestorm Infernalist / Lich (11.7-14.6M), Flameblast Infernalist 13.1M (one run), Rapid Shot Deadeye 10.7M.
- Best for bosses: Comet Infernalist 14.3M, Flameblast Infernalist 13.9M, Comet Lich 11.4M.
- Patch winners: Comet (boss about x2), Flameblast. Losers: Skyfall and Earthquake (about half), crit-ignite Infernalists.
- Theories that flopped: Eye of Winter, Lightning Conduit, Flameblast on Gemling, Spiral Volley for bosses.

## Server and PC overnight
- The PC finished its whole patched run and the Flameblast re-run; that work is merged into main.
- The PC never started its second job (job 7), so the server built those 4 theory builds itself. Nothing is running for task 76 now.
- Waiting for Kyle: nothing blocking. Your call when you've read the report: publish it anywhere?

## Nightly sweep (5 builds, today's game, not the 1.0 patch)
- **5 of 5 finished, 0 of 5 passed every check.** No crashes, no timeouts.
- Most common failure: "slow", all 5 (37-63 minutes per build; the target is 20). They were about 9-10% slower than
  the same 5 builds on 12-03. My guess, not checked: the theory builds were running on the server at the same time.
- Lich used only 5 skills at endgame and Shaman only 4. The Saturday sweep showed the same; nobody has looked into it yet.
- Possible bug: the Amazon (Wind Serpent's Fury) went from 1.20M to 1.48M damage since 12-03 (+24%), while the
  other 4 builds matched 12-03 exactly. Not checked why. It might be the Flameblast fix or another engine change.

## 3 most useful next steps
1. Read the Short version of LAUNCH_PREDICTIONS_1_0.md and decide: keep it private, or publish (and where).
2. Commit the "Interludes" to "Acts 5-6" rename. The edits are on the server but haven't been committed yet.
3. Find out why the Amazon build's damage changed and why Lich and Shaman use fewer skills.

Not done this morning: `git pull` was blocked by this session's permissions, so this report may not include anything
pushed after this machine last pulled.
