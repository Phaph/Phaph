# Project paused: Contabo server shut down (2026-12-27)

Kyle wrapped the project up on 2026-12-27 and turned off the Contabo server (vmi3765843). This file says what was
saved and how to start again.

## What is where
- **Code**: this repo (`main`, plus branches `pc-cyclone` and the older `pc-*` branches). Everything was pushed
  before shutdown. `engine/vendor/` (PoB) is not in git: rebuild it with `engine/setup.sh`.
- **Private archive** (not on GitHub, because this repo is public): `phaph_archive_2026-12-27.tar`, copied to Kyle's
  PC. It holds:
  - `db/`: the live database (`phaph_jobs.sqlite3`, 312 saved builds and guides, including Kyle's Cyclone build
    `46e5ce2558f64c6b813320d00532504c`), the provisional 1.0 job databases, the players' prompt log, `live.json`.
  - `secrets/phaph.env`: the server's `.env` (API key, Cloudflare tunnel token, ntfy topic). Never commit it.
  - `system/`: crontab, container list and settings (without env values), the uncommitted `SERVER_MOVE.md` change.
  - `home.tar.gz`: the server's home folder: `~/routines` (cron scripts), Claude memory and chat logs
    (`.claude/projects`), work folders (`phaph_current`, `phaph_cyclone`, `breaker`, `launch10`, logs ...).
    Left out: Claude login, SSH keys, caches, PoB copies that `engine/setup.sh` can rebuild.

## What stops working with the server off
- The engine API (`api.phaphofbuilding.com`, through the Cloudflare tunnel): new builds, Lodestone, and build pages
  that load from the API (`/?b=<id>` links, /top-builds data).
- Cron routines: nightly sweep, morning report, prov_sync, launch watch, keepalive, phone alerts.
- Static files on Cloudflare Pages (home page, `/phaph-current/`, explainers) keep loading as long as Pages is on.

## To pick it up again
1. New server (Ubuntu 24.04, 8 cores / 24 GB worked) or the PC: install Docker, `git clone` this repo,
   run `engine/setup.sh`.
2. Restore secrets: copy `secrets/phaph.env` to `.env` (mode 600).
3. Restore data: put `db/phaph_jobs.sqlite3` in the `phaph_jobs` volume as `/data/jobs.sqlite3` (plus
   `prompt_log.jsonl`, `live.json`).
4. `docker compose up -d --build` (app + tunnel). Only one tunnel may run at a time.
5. Optional: unpack `home.tar.gz`, restore `~/routines` and the crontab from `system/crontab.txt`, and the Claude
   memory into `~/.claude/projects/<project>/memory`.
6. PoB moves on: check `LAUNCH_1.0.md` / `PATCH_1_0_PRECHECK.md` for the PoB-update gates, then rebuild the stored
   builds on the new PoB before trusting old numbers.

## On Kyle's PC (C:\AI\Phaph of Building)
1. Server tunnel must be off first (never two tunnels). `git pull`.
2. `tar -xf C:\AI\phaph_archive_2026-12-27.tar -C C:\AI`, then copy `secrets\phaph.env` to `.env` (keep the old one as
   `.env.pc-old`). On a 20-core PC raise `APP_CPUS` / `GENERATE_WORKERS` if wanted.
3. `docker compose up -d --build` (if compose complains about HOME: `$env:HOME=$env:USERPROFILE` first).
4. Database: `docker compose cp <archive>\db\phaph_jobs.sqlite3.gz app:/tmp/j.gz`, then
   `docker compose exec app sh -c "gunzip -c /tmp/j.gz > /data/jobs.sqlite3 && rm -f /data/jobs.sqlite3-wal /data/jobs.sqlite3-shm"`,
   then `docker compose restart app`. Same for `prompt_log.jsonl.gz` -> `/data/prompt_log.jsonl`.
5. Claude memory: copy `.claude/projects/-home-ubuntu-phaph/memory/*` from `home.tar.gz` into the PC project's memory
   folder (`%USERPROFILE%\.claude\projects\C--AI-Phaph-of-Building\memory`), merging with what is there.
6. Cron routines are Linux-only and do not run on Windows; the PC must not sleep while the site runs on it.

## State at shutdown
- Last work: Kyle's Cyclone build (2026-12-22, engine own-item anchors, commit 70a05afe) and `/phaph-current/`
  (2026-12-20).
- Open engine bug: the leveling planner can pick unique-only granted skills (it chose Arctic Cyclone for acts 1-6).
- Everything else was already paused (prov10d builder paused, not finished).
