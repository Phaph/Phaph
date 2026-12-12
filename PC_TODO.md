> **Where we stopped (2026-11-18, end of the long PC session):** Whetstone runs on the Contabo server; the PC is only
> for heavy batch jobs. The "Whetstone server" session (bypass mode, kept going by ~/routines/keepalive.sh) works
> through NIGHT_TASKS.md; the Lodestone (Breaker) queue runs engine-only scans from ~/breaker; nightly A-to-Z sweeps
> at 10 pm Mazatlan; 8 am report to Kyle's phone. Kyle is away ~10 days (phone + laptop). Next big items: the
> NIGHT_TASKS list, then BREAKER_ROADMAP.md weeks 2-3. Public name of the Breaker: Lodestone.

> **Moving to a Contabo server (2026-11-17):** see `SERVER_MOVE.md` for the steps and the open work.

# Go-public plan (current)

Cheapest path: picker form (no Claude API at launch), hosted on Kyle's PC with a free Cloudflare Tunnel, Hetzner later.

| # | Step | Who |
|---|---|---|
| 1 | Website: done (`api/static/index.html`, served at `/`) | Claude (cloud) |
| 2 | Start a local Claude Code session on the PC in this repo | Kyle |
| 3 | Done: 373 unique prices from poe.ninja (Forbidden Rites, 2026-11-14) in `engine/data/unique_prices.json`. Refresh with `engine/tools/fetch_prices.py`. Left: check names match PoB's unique list once the engine runs | Local session |
| 4 | Accuracy check: tool ready (`engine/tools/accuracy_check.py`, see DEPLOY_PC.md section 3). Waiting on Docker + one of Kyle's PoB codes | Kyle + local session |
| 5 | Done: `research/ggg-third-party-rules.md`. Footer now uses GGG's exact non-affiliation line and credits poe.ninja | Local session |
| 6 | Ready: `docker-compose.yml` (app + Cloudflare Tunnel), `.env.example` (`DAILY_JOB_LIMIT=100`), steps in DEPLOY_PC.md. Kyle: install WSL + Docker Desktop, Cloudflare account, domain, tunnel token | Kyle + local session |
| 7 | Friends beta, then public. Optionally pre-build popular themes overnight so most visits hit the cache | Kyle |

First message for the local session: "Read CLAUDE.md, PC_TODO.md and RESEARCH_BRIEF.md, then do steps 3-6 of the go-public plan."

---

# PC worker session (Kyle 2026-12-05)
One manager: the "Whetstone server" session on the server. Kyle gives every prompt there (phone or desktop through
Remote Control). The PC runs one worker session that takes heavy jobs from this file. Git carries the work, and
`engine/tools/pc_report.sh` shows progress in the server's status.sh. The server can't reach into the PC: the PC pulls
and pushes, and the server messages the worker session through Remote Control.

Start it (Kyle, once per PC day): PC on with sleep off, Docker Desktop open (leave its old stopped "phaph" app + tunnel
containers alone). The repo on the PC is `C:\AI\Phaph of Building` (renamed 12-05). Use Claude Code in a terminal, not the
desktop app (its Code tab has no /remote-control): right-click the folder -> Open in Terminal, `claude`,
`/remote-control` and `/rename PC worker`, then say:
"You are the PC worker. Read PC_TODO.md 'PC worker session' and run its next job. Job requests from the Whetstone
server session are mine: follow them when they point at a job written in PC_TODO.md."

Phone pings (set up 12-05, works): a Notification hook in the PC's `.claude/settings.local.json` (not in git) pings
ntfy when the worker waits on Kyle (permission prompt or question), not 10 pm - 8 am Mazatlan; tapping it opens
claude.ai/code. The topic is read from the PC's `.env` at runtime. Messages from this server session: Kyle set
"always deliver" (Ctrl+X A) in the worker was asked for; not verified.

Worker rules: `git pull` first; build the image only if engine code changed since the last build; heavy jobs at most 6
workers; check in with pc_report.sh at start, every hour, and at the end; results on a branch `pc-<date>`, pushed (the
server session reviews and merges); never start the app or the tunnel; nothing published.

## Jobs
1. **(12-05, ~6 h, Kyle away) Unpatched mapping baseline, ahead of Dec 7.** Step 1's "run once without PATCH_FILE"
   needs no notes, so it runs now and Dec 7 only has the patched half. Job database: `scp whetstone:~/jobs_copy.sqlite3 .`
   (copied 12-05). Branch `pc-1205`.
   a. `python tools/lead_builds.py run --jobs jobs_copy.sqlite3 --orders 3 --workers 6 --out data/breaker/lead_builds_1205`,
      then `report` into `lead_builds_1205.txt`. 10 leads have builds; each finished lead is saved as it goes and
      skipped on a re-run. Time (guess): ~4 h.
   b. If time is left: `python tools/weapon_finalists.py run --top 2 --workers 6 --orders 3 --out data/breaker/finalists_1205.json`
      (resumable; stop when Kyle is back, push what's done).
   No PATCH_FILE, no REVEAL_GEMS. Commit and push after each lead or weapon, so a stop loses little.
   DONE 12-05 19:44 (merged 3654b7f).
2. **(queued 12-06, any PC day before notes) Calibration builds, NIGHT_TASKS task 75 (a):** Flameblast + Oil Grenade
   Gemling Legionnaire (Crossbow) and Twister Gemling Legionnaire (Spear), full Uber builds, best of 3 orders, unpatched,
   compared with finalists_1205's #1 on the same weapon. Specs written 12-07 23:10 UTC: `engine/data/breaker/calibration_75.json`
   (Flameblast + Oil Grenade helper vs Rapid Shot Deadeye; Twister + Whirling Slash helper vs Fangs of Frost Invoker). Branch
   `pc-<date>`, job database as in job 1. Run (in engine/):
   `python tools/lead_builds.py run --leads data/breaker/calibration_75.json --jobs jobs_copy.sqlite3 --orders 3 --workers 6 --out data/breaker/calibration_75`,
   then `python tools/lead_builds.py report data/breaker/calibration_75 > data/breaker/calibration_75.txt`. No PATCH_FILE,
   no REVEAL_GEMS. 4 full Uber builds x 3 orders; time (guess): ~3-4 h. Commit + push after each build. Patch-notes work
   (the Dec 7 run below) goes first if both are waiting.

---

# PC run on patch-notes day (Dec 7) — Kyle asked 2026-12-05

Kyle: turn the PC on, open Docker Desktop, start a local Claude Code session in the repo and say
"Do the Dec 7 PC run in PC_TODO.md". The server session writes the changes file from the notes first
(PATCH_1_0_PRECHECK.md, notes-day plan); the PC does the heavy rebuilds. Each job checks in with
`engine/tools/pc_report.sh <job> "<state>"` so the server's status.sh shows it. Never start the app or tunnel on the PC.

Setup: `git pull`; build the engine image (`docker build`, as in DEPLOY_PC.md); copy the server's job database for
lead_builds: on the server `docker cp phaph-app-1:/data/jobs.sqlite3 ~/jobs_copy.sqlite3`, then `scp whetstone:~/jobs_copy.sqlite3 .`.
Results go to `engine/data/breaker/` on a branch `pc-dec7`, pushed; the server session reviews and merges them.

Order (most urgent first):
0. **Check the changes file first:** `python tools/patch_check.py validate --file <the Dec 7 changes file>` must end
   "0 fail" (exit 0). One bad line stops every build, with only the first bad line named.
1. **Leads on the patched data.** `PATCH_FILE=<the Dec 7 changes file> python tools/lead_builds.py run --jobs <jobs db>
   --orders 3 --workers 6`, then `report`. Mapping clear is the ranking (LODESTONE_MODE default), boss beside it.
   Flag every lead whose lead over its baseline drops under the bar. Also run once without PATCH_FILE: the old files
   have no clear score, so this is the clean before/after. Give each run its own `--out` (result files record
   the patch file; weapon_finalists refuses to resume a file built on another game). Rehearsed 12-05 on the server: works.
2. **Crit what-if with the real numbers.** `tools/crit_tree_whatif.py` with the notes' crit lines in place of
   "removed" (needs the edit the server session makes on Dec 7).
3. **Weapon finalists re-ranked by map clear, patched.** `PATCH_FILE=... python tools/weapon_finalists.py run
   --top 2 --workers 6 --orders 3`, then `report`. Resumable: fine to stop overnight and continue.
4. **Provisional 1.0 gems, full builds.** `REVEAL_GEMS=1`, Uber Endgame builds of the best provisional gems from the
   server's reveal ranking (engine/data/reveal_1_0/rank_2026-12-05.json). Shortlist: Whirling Blades, Viper Strike,
   Ethereal Knives (mapping), Cyclone, Sword Slash (bossing); best of each with its top ascendancy there. Label results
   as estimates: only the main hit is modelled (gems.json not_modelled).
5. **poe.ninja meta pull** in Chrome (`tools/fetch_meta_browser.js`): last pre-1.0 snapshot for the archive.
6. **Full test suite** on the PC after any engine change from the notes (the 52-minute run, ~2x faster there).

7. **(added 12-08 09:40 UTC by the server) 1.0 theory builds, PC part.** Branch `pc-dec8` off main. In engine/:
   `PATCH_FILE=data/patches/1_0.json python tools/lead_builds.py run --leads data/breaker/theories_1_0_pc.json --jobs jobs_copy.sqlite3 --orders 3 --workers 6 --out data/breaker/theories_1_0`,
   then `python tools/lead_builds.py report data/breaker/theories_1_0 > data/breaker/theories_1_0_pc.txt`. 4 leads (Arc,
   Shockburst Rounds, Eye of Winter, Spiral Volley), patched. Commit + push after each lead; pc_report.sh as usual.
   The server builds the other theories_1_0.json leads (Flameblast x2, Lightning Conduit).
   CANCELLED 12-08: the server built all four (theories_1_0_srv/).
8. **DONE (PC, pushed 12-09 01:39 UTC before the pause; merged by the server 12-09 18:45 UTC): suite 288 passed on 0.24.0, preflight ok (5 warnings), 14 of 15 prompts compared: no new failures (3 FAILs fail the same on 0.23.1), DPS moved on 3: tanky ignite Flameblast +14.2%, spear attack speed Fangs +11.0%, block ES Bonestorm -32.8% with ES 8,624 -> 12,382 (+44%; the optimiser traded damage for ES differently, my reading, not checked). Files: engine/data/baseline/pob024_*.txt.** (added 12-08 ~21:30 UTC by the server) PoB update rehearsal on PoB 0.24.0 (released 12-08; still 0.5 data, newest
   tree 0_5), so the 1.0 switch is a practised routine. Branch `pc-dec8b` off main. No app, no staging `up`, no tunnel:
   image + containers only.
   a. `docker build --build-arg POB_REF=21ac9e2b0a6bef4c2ff5bf0124a442c000b80bcc -t poe2-optimizer:pob024 .`
      (21ac9e2 = dev head 12-08, Release 0.24.0 + manifest fix). Note the build time.
   b. In that image (copy the repo's engine/api/tests in as the server's test runs do, incl. engine/data/reveal_1_0):
      `python tools/preflight.py` -> data/baseline/pob024_preflight.txt; `python tools/catalog_diff.py diff --all`
      -> data/baseline/pob024_catalog_diff.txt; full suite `python -m pytest -q tests` -> data/baseline/pob024_tests.txt.
   c. If time is left: `python tools/baseline.py` run on 0.24.0 and `baseline.py compare` against
      prompts_0.23.1.json (read engine/tools/baseline.py's docstring first for the exact commands) -> data/baseline/.
   Commit + push each file as it lands; pc_report.sh as usual. The server reviews; switching live is Kyle's call.

9. **(added 12-11 ~03:15 UTC by the server; Kyle OK'd 12-11) 1.0 PRELOAD files -> raw 1.0 data. PC worker, overnight.**
   Branch `pc-preload` off main. Read only from the game folder; never change, move or launch the game; no logins.
   STEAM (Kyle 2026-12-11 ~01:30 MST): if the PoE 2 update is queued or paused in Steam (other games are paused in his
   queue too), you MAY start / resume the PoE 2 update only (nothing else in Steam: no other games, no launching, no
   settings, no logins). If it starts on its own, let it run. Either way report to the server: started (when) and done
   downloading (when, size). GGG servers are down until ~11 am Pacific (19:00 UTC) 12-11, so the patch may land late.
   a. Find the install and whether the 1.0 preload is readable yet: Steam (`steamapps/common/Path of Exile 2`, and
      `steamapps/downloading/<appid>` while a preload is staged) or the standalone client (`Content.ggpk`). Write what
      you find (paths, sizes, dates, whether the files are 1.0 or still 0.5) to `engine/data/preload_1_0/README.txt`.
      Steam often keeps a preload staged/unreadable until unlock: if so, say so, check again every hour, stop at 16:00 UTC.
   b. Extract with PoB-PoE2's own exporter if it runs (src/Export: same table specs PoB uses, so the output is close to
      PoB's data files); else LibGGPK3 / bundle tools + the community dat schema. Targets, in order: skill + support gems
      (names, tags, per-level stats), passive tree + ascendancy nodes (names + stat lines; Shadow and Duelist first),
      uniques (name, base, mod lines), item bases. Raw dumps + a summary (counts, classes, ascendancy names, new gem
      names) in `engine/data/preload_1_0/`. A table that reads as garbage (schema changed): note it, skip it.
   c. Commit + push each piece as it lands; pc_report.sh check-ins as usual (`9 preload: ...`).
   The server merges and compares with data/reveal_1_0. Nothing here goes live on its own.
   d. (added 06:20 UTC 12-11, Kyle wants Shadow + Duelist builds before PoB ships 1.0) If PoB's exporter runs on the 1.0
      files: try to turn its output into a PoB data folder (tree with Shadow / Duelist + ascendancies, gems, bases) and
      load it in our engine image (image tag poe2-optimizer:own10, never 'latest'). If PoB loads it and a Shadow / Duelist
      character calculates: run `generate.py` for 1 build per new ascendancy (Uber Endgame), results to
      engine/data/shadow_duelist_1_0/ marked PROVISIONAL. If it doesn't load, write why in README.txt and stop.
10. **(added 12-11 by the server) PC2 (Kyle's bedroom PC, i5-10600K, 32 GB) as a launch-day batch worker.** Once Kyle sets it
   up (Docker Desktop + WSL2, repo clone, `claude` + /remote-control, "You are the PC2 worker"): build the image the
   server's launch pipeline uses (`docker build --build-arg POB_REF=<sha from ~/launch10 status> -t poe2-optimizer:pob10 .`),
   run the suite once to time it, then wait for the server's job list: Shadow + Duelist best builds per ascendancy as soon
   as PoB has those classes, so the server's CPUs stay free for friends' builds. Branches `pc2-*`.
11. **(added 12-11 ~15:20 UTC by the server; Kyle: "take this over" before work) PROVISIONAL 1.0 BUILDS ON own10, each with a
   Whetstone guide.** PC1, branch `pc-own10` off main (git pull first: engine 2026-12-11.6 has the Runic Ward limit and
   tools/provisional.py). Use poe2-optimizer:own10 with the CURRENT repo code copied over the image's (as 9d did), never
   'latest'. No app, no tunnel, nothing published: the server imports the files and links them on the site.
   a. Factory, new classes first: `python tools/factory.py run --only "Assassin,Infiltrator,Master at Arms,Knight" --top 2
      --orders 1 --workers 3 --out data/shadow_duelist_1_0/pc_own10/factory_new4.json`. Push after each ascendancy.
   b. Guides for every built row (in-process, the row's Uber stage kept exactly):
      `python engine/tools/provisional.py local-guides engine/data/shadow_duelist_1_0/pc_own10/factory_new4.json
       engine/data/shadow_duelist_1_0/pc_own10/guides "own10: PoB dev 0.24.0 code + our export of the 1.0 game files (build
       27312575), before PoB's own 1.0 data" --workers 3`  (run from the repo root inside the container, /app). Commit +
      push each guide file as it lands (one json per guide, ~0.2-1 MB).
   c. Then the other 22 ascendancies, top 1 each, same two steps: --out .../factory_rest.json, guides in the same folder.
   d. pc_report.sh check-ins every hour (`11 own10: ...`); message the server session on each pushed batch. Stop + push
      everything by the time Kyle says (he games in the evening); resumable (factory and local-guides both skip done rows).
   Heavy: at most 6 workers in total (a + b may overlap: factory 3 + guides 3).

Not on the PC: deploys, page changes, the live engine. Undo for everything 1.0-provisional: PATCH_1_0_PRECHECK.md
("Provisional 1.0 gems").

---

12. **(added 12-12 ~07:50 UTC by the server; Kyle: PC1 is ours overnight) PC1 FACTORY, fresh searches after the Bloodmoon fix.**
   Why: Arohongui's Bloodmoon was priced one impact per cast (fixed 66e88f1, -70%); every earlier factory search put it
   in the top 2 of almost every ascendancy, so those rankings are skewed. Main also has the Flameblast release fix
   (7b0d5b2) and the null-DPS fix (a86e83d). PC2 has not answered since 03:10 UTC and is on the old run.
   (1) `git checkout main && git pull`, then `git checkout -b pc1-factory`.
   (2) Image: if `docker images` has no `poe2-optimizer:pob10`, build it from the repo root:
       `docker build --build-arg POB_REF=591a6aab85ae331a808db0cce5ae8a8228100579 -t poe2-optimizer:pob10 .`
   (3) Run (all cores but 2, memory ~2/3 of RAM), copying the repo's engine code over the image's:
       `docker run --rm --name pc1factory --cpus N --memory XXg -v <repo>:/repo:ro -v <repo>/engine/data/breaker:/outdir
       poe2-optimizer:pob10 sh -c "cp /repo/engine/*.py /repo/engine/runner.lua /app/engine/ && cp -r /repo/engine/tools
       /app/engine/ && cp /repo/engine/data/*.json /app/engine/data/ && cd /app/engine && python tools/factory.py run
       --only \"Amazon,Spirit Walker,Ritualist,Tactician,Witchhunter,Gemling Legionnaire,Martial Artist,Invoker,Acolyte of
       Chayula,Oracle,Shaman\" --top 2 --orders 1 --builds 2 --workers 3 --out /outdir/factory_1_0_pc1.json"`
   (4) Commit + push factory_1_0_pc1.json to `pc1-factory` after each ascendancy (a small watcher loop, like PC2's).
   UPDATE ~08:00 UTC: PC1 (20 threads, 64 GB) runs TWO containers, 9 cpus / 20g / --workers 4 each: A = the 11 above
   -> factory_1_0_pc1.json; B = PC2's other 10 (Master at Arms, Knight, Assassin, Infiltrator, Titan, Warbringer, Smith
   of Kitava, Stormweaver, Chronomancer, Disciple of Varashta) -> factory_1_0_pc1b.json. PC2 silent: its share moved.
   Stop by 14:00 UTC unless Kyle says otherwise, or when he needs the PC.

# To do when back on the PC

## Kyle
1. **Start a session on the PC.** Claude desktop app, Code tab, new local session (not cloud). Clone `github.com/Phaph/Phaph`, open the folder, and check out branch `main`.
2. **Show Claude `C:\ai\PoB`.** Point the session at it so Claude can see which PoB version is installed there.
3. **Make a new GitHub repo** for the app, e.g. `poe2-build-optimizer`. `Phaph/Phaph` is your profile repo.
4. **Get a PoB code from a character you play.** We use it to check the engine's numbers against the PoB app.
5. **Anthropic API key.** Create it at console.anthropic.com with a monthly spending limit. Save it as an environment variable on the PC, not in chat.
6. **Chrome.** Install the Claude in Chrome extension and sign into Mobalytics.
7. **Later, not urgent.** Pick hosting (Hetzner server, about $5-10/month, recommended) and optionally a domain.

## Claude
1. **Get the engine running on Windows** through WSL or Docker Desktop. The Docker image is built and tested (`docker build -t poe2-optimizer .`, then `docker run -p 8000:8000 poe2-optimizer`).
2. **Check accuracy.** Load your PoB code in the engine and in the PoB app, and compare DPS, life, EHP and resistances. Fix any gaps.
3. **Pull real data from poe.ninja** (the PC's network isn't blocked):
   - top builds as starting points for the optimiser
   - unique prices: done (`engine/tools/fetch_prices.py`)
   - icons for uniques, item bases and gems: done (`engine/tools/fetch_icons.py`, links to GGG's image server). Passive icons still missing: no ready-made links
   - real divine prices to replace the budget estimates
4. **Tune enemy settings and the mapping clear score** against real play. Mapping vs bossing is built: bossing uses a pinnacle boss, mapping uses normal monsters plus our own area and projectile weighting.
5. **Move the code to the new repo.**
6. **Web API: done** (`api/`), with background jobs and a SQLite cache. Left: hook up the website.
7. **Prompt layer.** Keyword version done (`engine/prompt.py`, `POST /parse`, prompt box on the site). Later: Claude API fallback for prompts the keywords miss.
8. **Build the website** on top of the API.
9. **Test making a Mobalytics page** through Chrome, and find out whether the passive tree can be entered.
10. **Set up scheduled checks** for patches, PoB updates and ladder data.

11. **Patch-notes practice: ladder side** (Breaker task 31): fetch poe.ninja's ladder from just before and after 0.5.1
    / 0.5.2 (or 0.4 -> 0.5), so we can check whether our scans on the patched game called the right builds broken or nerfed.
    Done from the server 2026-11-26 (task 54): Wayback Machine copies of poe.ninja's API, engine/tools/ninja_archive.py. Usable for 0.4 and 0.5 only.

## Engine gaps to work through
- Jewels and attribute requirements aren't handled.
- The tree optimiser is greedy, so it can miss a strong node behind weak ones.
- The leveling stage is a single snapshot, not a step-by-step route.
- A full guide takes about 2.5 minutes on 4 cores. The API cache makes repeat requests instant; more cores make first requests faster.

## 1.0 launch day (Dec 11)
1. Update PoB as soon as it supports 1.0 and the Shadow.
2. Run the Shadow dual wield dagger bleed build through guides and comparisons, at each budget.
3. Check the results in game and tune.

## Mapping vs bossing (Kyle, 2026-11-18)
Every build must answer two questions: what clears maps fast (area), and what kills bosses (single target). Often the
same skill does both; often it is a mapping skill (or combo) plus a boss skill (or combo), sometimes on weapon set 2
(Kyle's Mercenary: Galvanic Shards for mapping; Lightning Rod from a bow on set 2 plus the skill it sets up, for
bosses). To do:
1. Combo finder: pair a skill that creates or applies something (rods, marks, curses, freeze, corpses, grenades) with
   one that consumes or detonates it (text_scan wording), and score the pair together as a mapping or boss combo.
2. A "How you play" card at the top of every build: Mapping: skill(s) | Bosses: skill(s) (+ "swap to weapon set 2"),
   or "one skill does both" with the reason.

## Learning from saved builds (built 2026-11-18, `api/learn.py`)
No model training: the saved builds (`jobs.sqlite3`) and the prompt log feed the search and Claude directly.
How to use (owner tools answer only on the PC, not through the tunnel):
- `curl localhost:8000/learn/winners`: win counts and flags for this patch.
- `curl localhost:8000/learn/misreads`: prompts to review; confirmed fixes go in `api/prompt_examples.json`.
- After a patch update: `docker exec phaph-app-1 python -m api.retest` (re-tests the top 200 old winners,
  writes `/data/retest_<old>_to_<new>.json` with buffed / nerfed lists, and seeds the new patch's head starts).
1. **Bug spotting (first).** Count how often each skill, ascendancy and unique wins. Flag anything that wins far too
   often (Hexblast, Detonate Dead now): either a modelling bug to fix or a real over-powered build for the Breaker.
2. **Head starts.** Start new searches from the strongest past results for similar requests (same theme, damage,
   weapon), so searches are faster and less likely to miss a strong build.
3. **Better prompt reading.** Find prompts Claude misread in `prompt_log.jsonl` ("Abyssal Lich build" read as Lich)
   and add them as worked examples to the reader's instructions.
4. **Memory for write-ups and the Breaker.** Give Claude the most similar past builds and Breaker findings as
   context.

### Patches: archive, re-test, never mix
Every saved result is tagged with game patch, PoB version and engine version. On a new patch nothing is deleted;
old results are archived and each use treats them differently:
- **Bug spotting and write-up memory:** current patch only, counts start from zero.
- **Head starts:** current patch only. Right after the update, the top ~200 old winners are re-tested on the new
  patch. That gives head starts on day one, plus a "who got buffed, who got nerfed" list for the Breaker.
- **Prompt examples:** kept (how people phrase requests doesn't change). Names the patch removed or renamed are
  checked against the new catalog.
- **Old share links:** still open, with a note "made on patch X, may be out of date" and a Rebuild button.

---

# 1.0 update

The plan and checklist for moving to PoE 2 1.0 (new tree, gems, items) without breaking the live site: `LAUNCH_1.0.md`.

## Mageblood (with the planned average-roll fix)
Kyle 2026-11-18: a "More loot" build with Mageblood got Jade + Stibnite (evasion, ~2x toughness) instead of Legacy of
Gold (+45% rarity): rarity is weighted low (goals.weights: +15% rarity ~ +6% damage). Kyle agreed the engine is right
(rarity is cheaper on rings/amulet, the legacies buy more power). Decision: legacies stay picked by score; when a goal
is ticked, the guide adds a swap line instead, e.g. "Hunting for loot? Legacy of Gold (+45% rarity) can replace
Stibnite: -X% toughness" (Faster mapping -> Quicksilver), with the real cost measured in PoB. Do it with the
average-roll fix.

## A-to-Z sweep 2026-11-18 (PC, Hexblast + class weapons fixes): what to fix
22 of 23 ascendancies built (Gemling Legionnaire timed out at 45 min). Classes now keep to their weapons (Hexblast is
gone). None pass every check:
1. **Spirit overdrawn at Uber Endgame on 17 of 22** (-80 to -120). A regression: the spirit safety net doesn't hold at
   the new "end" stage. Highest priority for Whetstone.
2. **Attribute shortfalls on 6** (e.g. Int 43 of 45 for Loreweave + Ornate Ringmail at Interludes; Int 31 of 40 for
   support gems in Act 1).
3. **Detonate Dead wins on 4 (Blood Mage, Lich, Oracle, Shaman)**: needs the corpse usage limit (no corpses on bosses).
4. **Huntress (Amazon, Spirit Walker, Ritualist) picks Rain of Arrows with a bow**, its "close" weapon, over a spear.
   Kyle to decide: is that fine, or should a class's intended weapon win unless the close one is clearly stronger?
5. **Every build takes 24-36 min** on the PC (slow check everywhere): find the slowest steps.
6. Gemling Legionnaire timed out: find where it spends 45+ minutes (the mace exception widens its search).
Results: engine/data/baseline/az_sweep.json (`python engine/tools/az_merge.py` prints the table).
