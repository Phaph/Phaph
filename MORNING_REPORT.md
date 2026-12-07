# Morning report, Monday 2026-12-07

Note: this check-in could not run `git pull` (blocked by its permissions), so it read the copy already on the server.

## Server session
- Last entries in the task list (12-05 and 12-06): the Dec 7 test run was rehearsed and works, the unpatched starting point for
  patch day was built on the PC (job 1, done 12-06), and task 75 was added (check our search against the community's top 0.5 builds).
- Next up: the PC's patch-notes run for 1.0 (its second half, the patched game), as planned in PC_TODO.md.
- Still open: 29 (freeze numbers, needs 1.0 game files), 34 and 53 (need the PC / a browser), 56 (yours), 75 (a PC job).
- Waiting for you: nothing blocking. Two old questions stay open: whether Whetstone guides should try several gear orders
  (Claude says not by default), and whether Whetstone should keep its class-weapon rule.

## Held-back messages
- 09:05 UTC: "Breaker queue finished: sweep (0 failed)." The queue's status says the same.

## Nightly sweep (5 builds, finished 08:05 UTC)
- 5 of 5 finished, 0 crashed, 0 hung. 0 of 5 passed every check: all 5 are too slow (36 to 71 minutes; the limit is 20).
  Being too slow is the only failure, as on every night.
- Same 5 builds as on 12-02 (Blood Mage, Titan, Disciple, Witchhunter, Oracle). Same skills and the same top damage
  (2.03M, 3.21M, 4.29M, 2.49M, 4.35M), so nothing changed in what gets built.
- But each build took 14-20% longer than on 12-02 (3004 vs 2502 s, 2368 vs 2086, 4276 vs 3654, 2815 vs 2445, 2169 vs 1812).
  Not looked into. A guess, not checked: the server was busier, or something added since 12-02 costs time.
- Witchhunter's endgame number (2.49M) is again below its middle stage (3.20M), but its boss damage rises (1.46M to 2.59M),
  so it trades clearing speed for boss damage, which is by design. Every build's boss damage goes up at the last stage.
- Mageblood is worn at the last stage in 5 of 5 builds; Megalomaniac in 2.
- No bugs or new Lodestone leads tonight.

## 3 most useful next steps
1. Run the patched half of the Dec 7 PC job once the 1.0 notes are out (PC_TODO.md).
2. Find out why tonight's builds were 14-20% slower than on 12-02 with the same results.
3. Task 75 on the PC: build the community's top 0.5 builds and compare them with our top picks.
