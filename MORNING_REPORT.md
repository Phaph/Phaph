# Morning report: Sunday 2026-12-13 (08:00 Mazatlan)

## Overnight sweep
- **No nightly sweep last night.** It was skipped on purpose: the server is busy building 1.0 guides for launch, and
  the old-version sweep is paused until that's done (paused 12-12 by the server session).
- The last sweep that ran (12-11, old pre-1.0 game data): **5 builds finished, 0 passed every check.** The only
  failure on all 5 was **"too slow"** (30 to 55 minutes each). **No builds hung or timed out.**
- The Lodestone (Breaker) queue has been waiting since 12-12 behind the 1.0 guide builders. No new Lodestone results.
- No messages were held back overnight (the pending list was already empty).

## What the server session did (from its notes, latest 14:45 UTC today)
- **Fixed a bug** where some builds with two auto-cast setups got no support gems at the final stage (one test build
  went from 535,712 to 1,445,959 damage, x2.70). New engine version is ready; the notes say it deploys itself once the
  tests pass and the site is idle. Whether it's live yet was not checked.
- **Class pages:** Shadow is done. Its best endgame build is Duplicity Assassin (3,004,110 boss damage). Full guides
  for Duplicity and Dagger Stab are building now. Duelist is next, then Warrior, Huntress, Ranger and Sorceress (the
  server's own guess is about 4 hours per class).
- **Your /Phaph/ page** is queued to rebuild on the newest engine. The server expects little change.
- **Memory is tight:** the server ran out of memory once around 12:40 UTC (3 guides at once). Two Shadow guides
  failed and were restarted, and one builder is stopped until the class list is done. The rule now is at most 2 guide
  builders at a time.

## Looks like bugs / leads
- **Plasma Blast** is still rated far too high (the game data doesn't include its charge time). It's kept off the
  ranked lists until we have the number.
- Shadow and Duelist ascendancy bonuses are only partly read by Path of Building, so those builds probably come out
  a bit lower than they really are (that's an estimate).
- No new Lodestone leads.

## Waiting for you
1. **Plasma Blast tooltip:** how long it charges, and whether attack speed makes the charge faster.
2. ~~/Phaph/ build code~~ WITHDRAWN 12-13 16:10 UTC: not needed. /Phaph/ already is BigDaddy's build on Gemling
   Legionnaire (from the Mobalytics page you saved on 12-12); asking again was Claude's mistake.

## 3 most useful next steps
1. Send the Plasma Blast tooltip numbers. That fixes a whole family of builds that are currently hidden.
2. Send the Witchhunter build so /Phaph/ can switch over to it.
3. Let the class builds finish (Duelist through Sorceress). After that, turn the stopped builder back on and resume
   the paused nightly sweep on 1.0 data.

Not checked this morning: I couldn't update the repo first (this session had no permission to run git pull), so the
notes above may be a few minutes behind. I also didn't check the live site.
