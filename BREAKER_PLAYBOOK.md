# Lodestone launch-day playbook (PoE 2 1.0, Dec 11 2026)

What to do, in order, from the moment GGG posts the 1.0 patch notes until launch. Lodestone = the Breaker (code name).
Every step names its tool and what it writes. Claude runs it; Kyle decides anything public (CLAUDE.md: ask before
publishing). Times assume the server (8 cores); heavy runs go through the Breaker queue (`engine/tools/breaker_queue.sh`).

## 0. Before the notes (any day before)
- Engine and site on the latest PoB that loads (setup.sh POB_REF), full suite green, `status.sh` clean.
- Baseline for the diff: `engine/data/breaker/text_scan.json`, `unsupported.json` committed from the current game.
- `engine/data/patches/` has the format (example.json, 0_5_1.json, 0_5_2.json). The grading tool works
  (`tools/patch_check.py`). No in-game tests: evidence checks only (TESTS.md header).

## 1. Notes -> changes file (Claude, ~1-3 h, the day the notes drop)
1. Fetch the notes (poe2db.tw/Version_1.0 or the official forum post; a laptop session if the server is blocked).
2. Write `engine/data/patches/1_0.json`: one entry per note line that changes a number or a rule, the note line kept:
   - gems: `{"gem": ..., "base_multiplier" | "level" | "constant" | "scale" | "add" | "remove" | "rename" | "require_types"}`
     (`"id"` for a triggered part); uniques: `{"unique": ..., "replace": [[old, new]], "add": [...]}`;
     passives and keystones: `{"passive": ..., "replace": [[old, new]], "add": [...]}` (runner `node_debug` shows a
     node's lines and parsed mods before and after).
   - base items: `{"base": "Ornate Ringmail", "armour": {"Armour": 725}}` (also weapon / req / flask / charm).
   - What can't be written yet goes under `"_not_expressed"` (the key 0_5_0.json uses; the loader reads only `"changes"`): socket types, rule changes ("cooldown no longer recovers while ..."), brand-new skills and items.
   PoB's exact current text for a `replace`: `python tools/patch_lookup.py <unique|passive|gem> "<name>"`.
3. Check it applies: `python tools/patch_check.py validate --file data/patches/1_0.json` until "0 fail" (lists every
   bad line at once). For 1.0 the file is split across agents: PATCH_1_0_PRECHECK.md, "Notes day: who writes the
   changes file".

## 2. Scan the patched game (no Claude, ~1-12 h)
- `PATCH=engine/data/patches/1_0.json engine/tools/breaker_day.sh` (text scan + diff vs the baseline, condition scan,
  unsupported lines; `SCALER=1` adds the scaler scan): writes `engine/data/breaker/day/<date>/` + SUMMARY.md.
  Timed 2026-11-25: 24 min on 6 cores (text diff in the first 10 s), other jobs running. Check patch_applied.txt first:
  "already there" lines mean PoB has the change already.
- Blind-style search per ascendancy on the patched game: `PATCH_FILE=... python tools/blind_test.py run` (no
  class-weapon rule: Lodestone mixes any class and weapon), ~12 h on 6 cores.
- The 1.0-new things (new skills / uniques PoB doesn't have yet) can't be scanned: Claude reads them as theory
  (step 4) until PoB adds them.

## 3. Turn findings into leads (Claude)
- Candidates: text_new.txt (new or changed risky wording first: research/broken_builds.md pattern 3), condition
  payoffs, the blind run's "top 3 by us, under 1% played" list, anything the patch buffed hard.
- **The full-build bar** (`tools/lead_builds.py`, a `build` entry per lead in leads.json): a lead counts only if its
  full Uber Endgame build beats the plain build (or the popular skill: `vs_spec`) on the same engine. Interaction
  leads have faded to 0-11% every time so far (BREAKER.md table): don't announce anything that hasn't passed it.
- **Sanity first for anything that wins everywhere** (Bonestorm 2026-11-22: PoB didn't count its release time):
  look for time or uptime PoB doesn't count (usage limits: Hexblast, Detonate Dead, Ember Fusillade, Rain of
  Arrows, Oil Barrage, Bonestorm) and for unsupported unique lines (unsupported.txt) before calling it a break.
- Evidence checks (TESTS.md): game data, web (guides, forum, patch notes), ladder share. Status in leads.json:
  unconfirmed / confirmed / dead / fixed / known.

## 4. New mechanics without PoB support (Claude)
- Read each new skill / support / unique / keystone in the notes, write what it would multiply and with what
  (a short note per item in BREAKER.md), and flag the ones that look like past broken builds (broken_builds.md
  groups). Mark them "theory, not measured" on the Lodestone page.

## 5. When PoB adds 1.0 (usually within days)
- Staging first (LAUNCH_1.0.md for Whetstone): new POB_REF, full suite, the data tools again.
- Re-run step 2 on the real data without PATCH; compare with our patched predictions (`tools/patch_check.py`
  per gem) and re-check every lead through the full-build bar.
- Before PoB ships 1.0: our own export (task 53, engine/EXPORT_DRYRUN.md). Dry run 2026-12-01 on Kyle's PC,
  game 0.5.5h (Steam), PoB dev 601768bd (our POB_REF), zao/ooz v0.2.4: works. Extraction ~22 s, then
  skills <5 s, bases <4 s, mods <8 s, passivetree ~15 s, minions <5 s, miscdata <4 s, statdesc <8 s
  (~2 min of script time, ~10 min with setup). No errors, only warnings (mods "has no stats",
  "Unknown description function: %s", "Ascendancy group Abyssal Lich not found", BloodClan minion OT path;
  2 of 223 dat files missing: BlightCraftingTypes, EndGameMapLocation). Diff vs PoB's shipped data:
  3 files, +3/-1, all real 0.5.5h changes PoB hadn't exported (one stat text, one spectre skill, one minion flag).
  Must use PoB's newest dev, not the newest release: on v0.23.1 (July, pre-0.5.5) mods.lua crashed
  (statdesc.lua:148 attempt to index a nil value) and the Mods table read as junk (bases got junk tags);
  that diff was 56 files, +18156/-18634. On 1.0 day the export only works if PoB's spec.lua already
  matches 1.0's table layout; if GGG changes the tables, it fails the same way until PoB updates spec.lua.

## 6. Launch day
- Re-check every open lead on real 1.0 data (lead_builds.py).
- Lodestone page stays unlisted (Kyle 2026-11-22); results live there and in BREAKER.md.
- Publishing anything (a build page, Mobalytics, a post): Kyle decides, case by case.

## 7. Every hotfix
- Note lines -> a changes file (step 1), then `PATCH=... breaker_day.sh` (about 25 min; twice that if the baseline is from other engine code), then every live lead again through
  `lead_builds.py --orders 3`: a lead counts only if it wins in all three slot orders. Update status and `nerf_risk` in leads.json (bugs and free casts go first).

## Who does what
| Step | Runs | Kyle |
|---|---|---|
| 1 notes -> changes | Claude session | - |
| 2 scans | server queue, no Claude | - |
| 3-4 leads, theory | Claude session | reads the Lodestone page |
| 5 PoB update | Claude session + staging | OK the switch |
| 6 publish | - | decides |
