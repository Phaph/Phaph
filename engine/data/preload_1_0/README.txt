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
