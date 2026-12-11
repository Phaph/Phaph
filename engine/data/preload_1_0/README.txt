PC_TODO job 9a: 1.0 preload check (PC worker, read only; nothing in the game folder was changed or launched)

Check 1: 2026-12-11 05:30 UTC
- Install: Steam, library D:\SteamLibrary (libraries listed in Steam's libraryfolders.vdf: C:\Program Files (x86)\Steam,
  F:\SteamLibrary, D:\SteamLibrary; app 2694490 is in D: only). No standalone client (no Content.ggpk) found in
  C:\Program Files\Grinding Gear Games or C:\Program Files (x86)\Grinding Gear Games.
- Game folder: D:\SteamLibrary\steamapps\common\Path of Exile 2, 154,619,927,926 bytes on disk (appmanifest SizeOnDisk).
  Bundles2\_.index.bin 116,446,613 bytes, dated 2026-11-17 22:47 local (2026-11-18 05:47 UTC); 47 entries in Bundles2.
- appmanifest_2694490.acf: StateFlags 4 (fully installed), buildid 26744644 = TargetBuildID 26744644 (no update or
  preload pending), LastUpdated 2026-11-18 05:47 UTC, StagingSize 0.
- steamapps\downloading has no 2694490 folder (only 1245620 and 2379780, which are under C:'s Steam library and are
  other games). steamapps\temp on D: holds only 2868840 (another app).
- Version of the files: 0.5, not 1.0. logs\LatestClient.txt (last run 2026-12-02 22:11 local) says
  "User agent: PoE poe2_production/tags/0.5.5h", "Engine version 2.10.0".
- Steam was running at check time, so a published preload would have started downloading. Conclusion: no 1.0 preload
  has reached this PC yet (whether GGG offers one on Steam at all was not checked).

Next: check again every hour until 16:00 UTC (PC_TODO job 9a). Meanwhile the extractor is set up and tried on the 0.5
files, so a 1.0 drop only needs a re-run.

Extractor (job 9b), set up 2026-12-11 ~06:00 UTC, PAUSED (Kyle playing on the PC, server's request):
- PoB-PoE2's own src/Export needs bun_extract_file.exe (Windows) + PoB's GUI runtime, so not used. Used instead:
  npm pathofexile-dat 16.0.1 + poe-tool-dev dat-schema (schema version 7), run in the node:20-alpine image with the game
  folder mounted read-only. The tool picks the PoE 2 schema when the Steam path contains "Path of Exile 2":
    docker run --rm -v "D:/SteamLibrary/steamapps/common/Path of Exile 2:/game/Path of Exile 2:ro" \
      -v "<workdir>:/work" -w /work node:20-alpine node node_modules/pathofexile-dat/dist/cli/run.js
  (workdir has export_config.json as config.json and `npm i pathofexile-dat`; MSYS_NO_PATHCONV=1 under Git Bash).
- Trial on the 0.5.5h files: all 34 tables in export_config.json exported (116 MB JSON, not committed: 0.5 data).
  ComponentAttributeRequirements doesn't exist in PoE 2 (dropped). Checks: 12 classes; 37 Ascendancy rows, Shadow and
  Duelist only "[DNT-UNUSED] ..." placeholders in 0.5 (so 1.0 is easy to spot); 1191 SkillGems, 5496 BaseItemTypes,
  9731 PassiveSkills, 16911 Mods, 3246 Words.
- Not done yet: stat description files (Metadata/StatDescriptions/*.csd) for stat text, the passive tree layout file,
  the summary script. Note: unique -> mod lists are not in the dat files (PoB keeps them by hand); the dats give unique
  names (Words / UniqueStashLayout) and unique mods (Mods, GenerationType unique) only.

Check 2: 2026-12-11 06:56 UTC (resumed 06:55 UTC): still buildid 26744644 (0.5), nothing in downloading/.

9b progress, 07:05 UTC:
- engine/tools/preload/ggfiles.mjs (run in node:20-alpine with pathofexile-dat installed beside it): lists every path in
  the bundle index (0.5: 4,325,204 paths) or extracts files by regex. Paths in the index are lower case.
- Stat descriptions are data/statdescriptions/*.csd (+ specific_skill_stat_descriptions/*.csd): plain UTF-16 text,
  readable as is. 0.5: 405 English files, 56 MB. Tree layout: metadata/passiveskillgraph.psg (binary, PoB's
  Export/Scripts/passivetree.lua reads it).
- PoB's exporter (src/Export) has a "datPath" mode that reads already-extracted files from a folder, so
  bun_extract_file.exe isn't needed. It wants ~250 tables (GGPKData:GetNeededFiles) + the .csd files, with Windows
  paths (backslashes, "dir /b" to list folders). Next: try running it headless in a Linux container on the 0.5 files (job 9d prep).

9b ready for 1.0, 07:50 UTC (server: gems first; PoB dev has the 1.0 tree since be5bcfb, gems still 0.5):
- One command when the 1.0 files land (about 30 s on 0.5):
    bash engine/tools/preload/run.sh /c/AI/preload_1_0_work engine/data/preload_1_0/v1_0
  = table export (34 tables) + stat description / tree files + engine/tools/preload/summarize.py, which writes
  gems.json (names, tags, support or not, per-level stats, base multiplier, cost, reservation), passives.json,
  uniques.txt, bases.json and summary.txt (classes + ascendancies, Shadow / Duelist node counts, gems added /
  removed / changed vs the 0.5 baseline, reveal_1_0 skills not found, junk rows = schema mismatch).
- 0.5 baseline kept, as Steam overwrites the 0.5 files on update: baseline_0_5/ here (summaries, 11 MB) and the full
  0.5 export (tables, .csd files, path list; 433 MB) in C:\AI\preload_0_5 on the PC (not in git).
- Self-check on 0.5: baseline vs itself = 0 added / 0 removed / 0 changed, no junk rows.
- PoB's own exporter (9d): C:\AI\pob-export (Windows Dat View, 12-01 dry run). PoB dev head 9749e7f hasn't touched
  src/Export/spec.lua or Scripts/skills.lua since 601768b, so its table layouts are still 0.5. If 1.0 changes the
  gem tables, PoB's export reads junk until PoB updates spec.lua; the community schema here may update sooner.

9d ready, 07:20 UTC: PoB's own exporter runs HEADLESS on Linux (no Windows GUI, no bun_extract_file.exe).
- engine/tools/preload/export_headless.lua drives src/Export/Main.lua with stubs (dir /b -> ls, case links for the
  lower-case extraction, enums before tables, PLoadModule returning errors as the real runtime does).
- engine/tools/preload/pob_export.sh <work dir> [base image] [tag]: extract inputs (4,700 files, ~2 min) -> run all
  export scripts in the base image (~30 s) -> image <tag> = base + exported src/Data (tree stays the base PoB's).
  Default base poe2-optimizer:dev9749 (PoB dev 9749e7f, 1.0 tree with Shadow + Duelist), default tag own10.
- On 0.5.5h: 22 of 24 scripts ok (assets = icons, passivetree = needs GIMP; neither needed). Data diff vs PoB dev's
  shipped data: 6 files, 103 lines (Gems.lua: Empowered Sparks II is in PoB, not in the 0.5 game data; one 0.5.5h
  stat text; Minions/Spectres/WorldAreas/ModScalability small). Same quality as the 12-01 Windows dry run.
- Test image poe2-optimizer:own05test (dev9749 + 0.5 export): tools/preflight.py ok, 0 errors, same 6 warnings as
  dev9749; 395 skills, 567 supports (568 on dev9749: Empowered Sparks II), 1528 bases, 441 uniques, 10 classes.
- 1.0 ascendancies in PoB dev's 1_0 tree: Assassin, Infiltrator, Knight, Master at Arms (+ the old ones).
- Steam: the manifest was touched at ~07:13 UTC (download counters reset) but buildid is still 26744644 (0.5).

AUTO_TEMPLATES, 07:50 UTC: PoB's skills.lua only exports skills listed in its hand-kept templates, so new 1.0 gems
would be dropped. export_headless.lua (AUTO_TEMPLATES=1, pob_export.sh default) adds every gem from skillGemList's
SkillGemsExport.txt that no template lists, with #flags from its skill types, to other.txt. PROVISIONAL: no statMap,
so only stats PoB's generic stat map knows count (base damage, multiplier, speed, cost do).
- On 0.5: 107 granted effects added; image own05auto: preflight ok (0 errors, 5 warnings), 431 skills / 606 supports
  (dev9749: 395 / 568). Smoke (engine/tools/preload/smoke_new_classes.py, level 90, one rare weapon, no tree):
  Infiltrator Spinning Inferno (not in PoB, auto-added) 200.6 DPS; Master at Arms Sword Slash 459.9; Knight
  Boneshatter 575.8; Assassin Dagger Stab (dagger) no output, not looked into.

== 1.0 installed (12-11) ==
Steam update ran by itself (nothing clicked). Watcher log: steam_watch.log (15-min checks, so times are +-15 min).
  08:23 UTC first seen queued: build 26744644 -> 27308842, 108,600,729,728 bytes to download
  09:13 UTC download complete (108,600,729,728 bytes = 101.1 GiB)
  09:29 UTC installed (StateFlags 4). SizeOnDisk 154,342,928,603 bytes.

== 9b done on 1.0: v1_0/ ==
The community dat-schema (fetched live from its 'latest' release) was rebuilt 09:23 UTC 12-11, apparently for 1.0.
Three columns we asked for are gone from it, none used by summarize.py, so they were dropped from export_config.json:
GrantedEffectsPerLevel.EffectOnPlayer, PassiveSkills.ReminderStrings, Mods.IsEssenceOnlyModifier.
Result (v1_0/summary.txt): 1492 gem rows (1398 named), 708 supports, 690 skills; 10948 passives (793 ascendancy
nodes); 1863 unique names, 11691 unique mods; 5921 bases. Junk-looking rows: none.
Shadow: Assassin, Infiltrator (47 ascendancy nodes). Duelist: Master at Arms, Knight (121 ascendancy nodes).
(The 47 vs 121 gap is not checked yet.)
vs 0.5 baseline: 323 gems added, 64 removed, 856 changed. 8 of 91 reveal_1_0 skills not found by name:
Ambushing, Darkness, Fan The Flames, Galvanising Blades, Living Lightning, Rending Blade, Shade, Stealth
(some may be renamed or numbered, e.g. "Fan The Flames I" exists; not checked one by one).

== 12-11 13:40 UTC: Steam patched 1.0 again: build 27308842 -> 27312575 ==
appmanifest: buildid/TargetBuildID 27312575, StateFlags 4, LastUpdated 13:40:08 UTC, SizeOnDisk 154,323,124,429,
BytesToDownload 351,918,064, BytesToStage 1,542,400,504. Bundles2/_.index.bin 142,726,016 bytes, 13:40:00 UTC.
Game not run since 1.0 (LatestClient.txt last: 0.5.5h, 12-02). v1_0/ (9b, 09:30 UTC) is from 27308842: NOT re-run.
Table layouts 27308842 -> 27312575: 2 of 1105 tables changed row size (passiveskillqueststaticrewards, questrewards),
31 row counts changed. PoB export of the two builds differs in 14 files, 33,127 lines (gems, mods, stat order...).

== 9d on 27312575 (14:00-14:30 UTC): own10 loads in PoB ==
Work dir C:/AI/pob_own10_b27312575. Spec: respec.py output (C:/AI/pob_own10/spec/spec_new.lua, built 09:3x on
27308842 vs 0.5; respec_report.txt: 852 tables unchanged, 67 byte-aligned, 51 respecced, 24 broken = guessed layout).
Old image kept as poe2-optimizer:own10_b27308842 (it never loaded: see below). New poe2-optimizer:own10.
To make PoB 0.24.0 (dev9749 code) load the 1.0 data, four fixes in pob_export.sh / export_headless.lua (PROVISIONAL):
 1. 46 skill types the 1.0 files use that PoB lacks (CanGainGlory, Strike, Hit, ThrowsTrap, ...) appended to
    Data/Global.lua as NEW numbers (own10/skilltypes_added.txt). Not mapped onto old names: some are probably renames
    (Triggers -> TriggersOtherSkill? Trappable/Trapped -> ThrowsTrap/TriggeredByTrap? MeleeSingleTarget -> Strike?):
    PoB code that checks the old name never matches the new one. Guesses, not checked.
 2. 508 auto-added gems spread over 7 skill files (all one file: over LuaJIT's 65536 constants per function).
 3. Modules/Data.lua guard: "Vaal Standard" (SkillGemCulturalBannerVaal) is not an old Vaal gem.
 4. 6 character constants gone from 1.0 carried over with 0.5 values (own10/constants_carried.txt): trap limit 15,
    mine limit 15, banners 1, trap/mine invulnerability 2000 ms, traps explode on timeout. Trap numbers = 0.5 values.
 Plus: a cut-off file from the failed uModsToText (Uniques/staff.lua) is replaced by PoB's copy (restored_files.txt).
Smoke (smoke_new_classes.py, level 90, one rare weapon, no tree): Infiltrator Spinning Inferno 652.8 DPS, Master at
Arms Sword Slash 406.3, Knight Boneshatter 934.4, Assassin Dagger Stab no output (same as on 0.5, not looked into).
preflight: FAIL, 1 error: generate.KIND_TYPES uses skill type MeleeSingleTarget, which 1.0 no longer has (the
"strike" kind finds nothing). 5 warnings (names PoB doesn't have in prices/pictures/trade lists). 608 skills,
696 supports, 1568 bases, 436 uniques, 10 classes.
