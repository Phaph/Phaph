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
