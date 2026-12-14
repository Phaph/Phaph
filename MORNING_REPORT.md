# Morning report: 2026-12-14

## In short
- **No nightly test sweep last night.** It was skipped on purpose (12-13 and 12-14) because the 1.0 build machines are using the server during launch. The last sweep was on 12-11, on the old PoB.
- **Your Shockburst Shards mapping build is done:** https://phaphofbuilding.com/?b=fc382104fc274eb2b091ae23e2c4997d
  At Uber Endgame, PoB rates its clear at 217,865 vs 1,335,810 for Galvanic Rounds on /Phaph/ (about 6x lower, as you found). Boss damage is 161,054 vs 220,992. Nobody has checked why the boss numbers differ.
- **Moving to the PoB 1.0 release:** the first try failed 1 test (shield skills lost their "needs a shield" tag). This was fixed and the run was restarted at 13:16 UTC. All tests passed at 14:05 UTC (329 passed, 3 skipped). It is now running the sample builds. It goes live only if every check passes. Until then the live site stays on the old PoB.

## What the server session finished (from its notes)
- Engine 2026-12-14.2 went live at 10:01 UTC. It fixes how Shockburst Shards is scored: the extra hit only goes off on shocked enemies, so the build now opens with Galvanic Rounds to shock first.
- Your Shockburst guide: the first run ran out of memory at 09:33. It was given more memory, resubmitted, and finished at 13:03.
- Fixed the shield-skill bug that blocked the 1.0 release.

## What it is on now
- Running the sample builds for the PoB 1.0 release before it can go live.

## Last test sweep (12-11, old PoB 0.23.1)
- 5 builds finished, **0 passed every check**. The only problem on all 5 was "slow" (each took 31 to 55 minutes). There were no other failures.
- No builds hung or timed out.
- Strongest: Bonestorm Chronomancer 6,646,292 and Bonestorm Infernalist 4,644,306 (PoB numbers, old PoB).

## Breaker (Lodestone) queue
- Idle since 12-12 15:00 UTC. It was stopped by hand so the 1.0 builders could use the server. No new results and no new leads.

## Things that look off
- Shockburst vs Galvanic Rounds boss damage gap: the cause has not been checked.
- Plasma Blast is still rated far too high in PoB. Fixing it needs the gem's charge time from the in-game tooltip.
- Builds keep running out of memory on the server (several times on 12-13 and 12-14).

## Waiting for you
- Should Whetstone guides try several gear-slot orders? The server session suggests not by default, maybe later as a slower "best" option.
- Class-weapon rule for Whetstone: show what the rule costs a player first, then decide.

## 3 most useful next steps
1. Let the 1.0 release finish its sample builds and go live. Then rebuild /Phaph/ on it.
2. Check why Shockburst's boss damage trails Galvanic Rounds.
3. Restart the nightly sweep and the Breaker queue once launch traffic calms down, on the 1.0 PoB.

Not checked by this report: git pull was blocked here, so the notes may be a few minutes out of date.
