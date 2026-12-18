# START HERE (handoff, updated 2026-11-22 evening)
- **12-11 20:35 UTC: 1.0 GATE FIXED (0d9c7fa), dev pipeline rerun.** dev_d6633d64's suite had failed 7 (19:27 UTC):
  REAL: PoB 1.0 renamed SkillType.Damage -> Hit (same id 7), so engine filters reading "Damage" missed (Skyfall /
  Unearth offered as minion skills; defence buff filter); skill_catalog now lists "Damage" too for Hit skills. STALE on
  1.0 data: Lightning Penetration gone, BleedPercentBase already 0.30, Flameblast has no cooldown natively, reveal
  gems step aside (now skip). 8 tests pass on pob10 (6 + 2 skipped) and latest (8). Rerun: dev_591a6aab (PoB dev head
  20:12 UTC) started 20:35 UTC, staged only. launch_pipeline.sh now PAUSES prov10 during baselines (OOM guard).
  prov10: Flameblast Gemling + Bonestorm Infernalist guides died "PoB process exited" = OOM at its 9 GB cap (dmesg);
  raised to 11g, both resubmitted (end of queue). prov_sync: pull/push now name origin main ("Cannot rebase onto
  multiple branches" at 20:30) and log PUSH FAILED. prov10img is the OLD code (no Hit alias); spec'd builds, minor.
  OPEN (not changed): Flameblast 1.0 has channel_skill_end_animation_duration_override_ms 600 + minimum channel 490
  ms. Engine forces full stages and ignores the 0.6 s release, so a full blast is priced at 2.5 s, not 3.1 s
  (overrates Flameblast ~19% at base cast speed: estimate; whether cast speed scales the 0.6 s is not known). Without
  the release time, PoB says 3 stages beats 10 (407 vs 320 DPS, naked level 70); with it, 10 stages win. Fix =
  count the release in hit time; it would cut the top 1.0 theory build (Flameblast Gemling). Not done yet.
  PoB models no release time for any of its 7 channel-release skills (only minChannelTime), so it's PoB-wide.
  20:40 UTC FACTORY STARTED (task 81, server only: PC1 + PC2 offline): ~/s10/f10.sh, container s10f10, pob10 =
  PoB dev 591a6aab, 26 ascendancies, top 2, 1 order, 2 builds, 2 cpus, 6g -> ~/s10/out/factory_1_0_dev.json, log
  ~/s10/f10.log. Resumable (re-run the script). Shadow / Duelist rows: underrated (PoB parses part of their lines).
  21:19 UTC dev_591a6aab SUITE GREEN on 1.0 data (301 passed, 4 skipped, 41:52); baselines running (3 shards),
  prov10 PAUSED by the pipeline until they finish (unpauses on exit). PC2 worker [45bad8] online 21:2x UTC: readiness
  check sent (git pull, docker, cores/RAM, build pob10 at 591a6aab85ae331a808db0cce5ae8a8228100579); no reply yet.
  Next: give PC2 a factory share (--only subset, branch pc2-factory), restart server f10 with the rest.
  21:40 UTC the watcher started dev_dcfa74d1 (PoB dev 21:22 UTC) ALONGSIDE my hand-run dev_591a6aab (a hand run takes
  no pipeline.lock): memory 22/23 GB. Stopped dcfa74d1 at its suite 21:53; lock now written by hand for dev_591a6aab
  (a waiter removes ~/launch10/pipeline.lock when pid 1513010 ends). Factory s10f10 stopped too (memory: paused prov10
  holds 10.8 GB); it had Infernalist searched only (4461 s on 2 cpus -> 26 ascendancies ~32 h at that rate: PC2 needed).
  Resume: ~/s10/f10.sh (keeps the Infernalist search). Release: still v0.25.0 (12:29 UTC) at 21:53 UTC.
  ~22:10 UTC PC2 WORKS: pob10 at 591a6aab built (106 s), suite 301 passed / 4 skipped in 14:50 (PC1 ~52 min), branch
  pc2-1211 (70e986c, not pushed: Git Credential Manager sign-in waits on Kyle; no SSH key to whetstone yet, so no
  pc_report check-ins). Factory split: PC2 21 ascendancies -> engine/data/breaker/factory_1_0_pc2.json on branch
  pc2-factory (job sent); server ~/s10/f10.sh now --only Infernalist, Blood Mage, Lich, Deadeye, Pathfinder:
  RESTART it after dev_591a6aab's baselines end (memory).
  22:40 UTC: baselines slow (1 of 15 done in ~75 min, Skeletal Storm Mage Lich 61,958 ok); prov10 UNPAUSED by hand
  (already at its 11g cap, 6 GB free). Waiter starts ~/s10/f10.sh when pid 1513010 ends. PC2 idle in ListAgents, no
  pc2 branch on GitHub yet: the job message may be waiting for Kyle's approval on PC2.
  ~23:00 UTC PC2 FACTORY RUNNING (Kyle's screenshot): container pc2factory, branch pc2-factory off fc75697, 10 cpus 20g,
  -> engine/data/breaker/factory_1_0_pc2.json, watcher commits per ascendancy, Shadow/Duelist note in
  factory_1_0_pc2.NOTE.txt (8f3aa71). Kyle signed in to GitHub; push not on origin yet at check.
  PC2 branches pc2-1211 + pc2-factory on GitHub ~23:25 UTC.
  23:55 UTC KYLE: "lightning cold crossbow build never got built". Job b2c02cc9 (Mercenary, cold+lightning, Crossbow,
  23:21 UTC) still running: no skill has both tags -> relax dropped the Crossbow, then every element -> 247 options,
  starved (load 14-17: my baselines). FIX 066e71a: 2+ elements relax to "either element, same weapon" first. Stopped
  dev_591a6aab at baselines + the f10 waiter (server factory NOT restarted: start ~/s10/f10.sh by hand later). Suites
  running ~/xb/suite_{latest,pob10}.log (3 cpus each). When green: bump ENGINE_VERSION, deploy, resubmit Kyle's
  request (same fields), tell Kyle. Deploy cancels b2c02cc9 (its result would be a non-crossbow build anyway).
  00:40 UTC 12-12: suites latest 306 passed, pob10 302 passed / 4 skipped; LIVE as engine 2026-12-12.1 (/health
  checked). Resubmitted: generate 491539c2 (first relax step = either element, crossbow kept: 3 options), then guide;
  script /tmp/claude-1001/s/834366667616/scratchpad/xbow.py, log ~/xb/xbow.log ends with "LINK ...": SEND IT TO KYLE.
  Server factory still stopped (start ~/s10/f10.sh when the server is quiet).
  01:35 UTC LEAK FOUND + FIXED (4e5d517, NOT DEPLOYED): leveling.plan_leveling's worker threads each opened a PoB
  (generate._pob) and never closed it, so every guide left PoB processes (~700 MB each). prov10 had 8 (1-6 h old,
  5.3 GB): the cause of its OOM failures (Flameblast Gemling, Bonestorm, Rapid Shot). Killed by hand (10.5 -> 5.2
  GB). Live app has the same leak (restart at each deploy hides it). Stopgap: prov_sync.sh kills prov10 PoB
  processes older than 2 h. TODO: full suites -> deploy as 2026-12-12.2 AFTER Kyle's crossbow guide a1a89da3 is done
  (a restart cancels it); then rebuild prov10img with current code (between prov10 jobs) and resubmit Rapid Shot
  Deadeye. PC2 silent since 8f3aa71 (progress question sent 01:32 UTC).
  02:20 UTC: suite latest 307 passed; LIVE as engine 2026-12-12.2 (/health checked). Kyle's crossbow guide done before
  the restart: /?b=a1a89da34e08412ab19af71505271f75 (Voltaic Grenade Gemling, Uber boss 457,120), link sent.
  prov10 NOT rebuilt (a restart fails all 11 queued jobs; 'rebuild' entries would not resubmit): keeps old code +
  the 2 h cleanup stopgap. Rapid Shot Deadeye resubmitted (081bccd6). Server factory restarted 02:25 UTC, CPUS=4.
  03:45 UTC 12-12: FACTORY BUG FIXED (a86e83d): both Infernalist builds died after ~25 min, TypeError '>' None vs
  int: PoB dev returns FullDPS NaN for some support combos, dkjson writes null, optimize.total_dps compared it.
  pob.py now zeroes null output fields (broken numbers score 0); factory resume retries failed rows. Factory
  restarted 03:25 UTC (CPUS=3) on the fix; repro on the fix OK 03:47 UTC: Bonestorm Wand Infernalist boss 1,237,106 / clear 2,145,651 (1 order).
  Leveling KeyError 'Flash Grenade' (prov10 00:56, Plasma Blast Infiltrator lost its leveling plan) fixed in
  leveling.choose (4509c28). Neither fix is in the live app or prov10 image yet (next deploy / rebuild).
  7 Shadow / Duelist prov10 rebuilds that died in the OOM window resubmitted (queued behind 12). PC2 asked for
  factory status 03:10 UTC (no pc2-factory commit since ~22:00 UTC); no reply yet. dev_65d40e46 pipeline: suite.
  04:45 UTC 12-12: FLAMEBLAST RELEASE COUNTED (7b0d5b2): +0.6 s release per blast (assumed to scale with cast speed;
  not checked in game). Naked lvl 70 on pob10: 10 stages 320 -> 258 DPS (-19%), 10 stages best again. So the
  /top-builds Flameblast Gemling theory numbers (boss 38.1M, PoB 0.23.1 patched) and prov10's queued Flameblast
  guide (f4b7114b, old image) are ~19% high (estimate from the naked test). Factory (s10f10) also runs the old
  runner until its next restart. Server factory 04:30 UTC: Infernalist done on the fix (Bloodmoon Staff boss
  6,332,008; Bonestorm Wand 1,336,260); Blood Mage next. NEXT: when dev_65d40e46 baselines end (memory, 3 GB free
  at 04:30): full suites latest + pob10 on HEAD (waiter ~/xb/suite_after_base.sh starts them -> ~/xb/suite1212_{latest,pob10}.log), then deploy 2026-12-12.3 (null-DPS, leveling KeyError, Flameblast).
  05:50 UTC 12-12: /top-builds shows an "Overrated ~19%" chip on Flameblast 1.0 rows with engine < 2026-12-12.3
  (top_builds.caveat, page 2026-12-12.1 live, checked by curl, not in a browser). prov10 unpaused by hand 05:35
  (dev_65d40e46 baselines: 1 of 15 in 1.5 h; paused prov10 keeps its memory anyway). Blood Mage search 6335 s.
  07:45 UTC 12-12: BLOODMOON OVERRATED (66e88f1): Arohongui's Bloodmoon = one moon at a time (max projectiles 1),
  launches after its 1.3 s duration; PoB priced every 0.4 s cast as an impact. Fix: hit rate = 1 / duration
  (assumption: no gap between moons; not checked in game). Naked lvl 70: 967 -> 293 DPS (-70%). It was top 2 on
  nearly every ascendancy in BOTH factories and /top-builds #1/#2/#6: those rows are off the ranked lists now
  (page 2026-12-12.2 live, curl-checked), kept in the provisional list with an "Overrated" chip.
  Server factory restarted 07:05 UTC with fresh searches -> ~/s10/out/factory_1_0_dev2.json (dev.json = old code).
  PC2: 5 of 21 done on old code (3d21212; its first run had all 42 builds fail on null DPS); asked 07:35 UTC to
  restart fresh -> factory_1_0_pc2b.json (~07:10 UTC). 07:40: no reply; PC2 still on the old run (9 of 21 at 07:32 UTC, builds now succeed).
  ENGINE_VERSION 2026-12-12.3 committed (44fa081), NOT deployed live yet (suite waiter still waits on baselines).
  prov10 SWAPPED 07:18 UTC (Flame Breath b051cfe8 failed BrokenPipe first, cause not checked): recreated prov10 on
  poe2-optimizer:prov10img2 (PoB d6633d64 + 44fa081) ; all 20 builds resubmitted on engine 2026-12-12.3 (~/p10b/swap.log).
  ~08:00 UTC 12-12 (Kyle off to bed, back in the morning): KYLE'S OWN BUILD PAGE /Phaph/ (Kyle: "my build for this
  league, keep it up to date"). Kyle plays Gemling Legionnaire crossbow: Galvanic Rounds, Shockburst Shards, Herald of
  Thunder + "the tier 11 lightning crossbow skill" = Stormblast Bolts (gem tier 11, unlock 41: my reading of his words,
  confirm with him). Spec: main Stormblast Bolts, clear Galvanic Rounds, with_skills Shockburst Shards + Herald of
  Thunder. Building on prov10b (new one-job builder, port 8004, prov10img2, 9g; PROV_BUILDER=prov10b in
  provisional.py), job f04e3dd5. Page api/static/Phaph/index.html reads /Phaph/build.json (top_builds.write_phaph,
  from the provisional entry flagged "phaph"); prov_sync commits it. KEEP UP TO DATE: rebuild it after every engine /
  PoB change (PROV_BUILDER=prov10b provisional submit of the same spec -> replaced_by swaps it in when done).
  PC1 = session "desktop-ph4ig71-nifty-magpie" (20 threads, 64 GB, bypass mode): PC_TODO job 12, two factories, all
  21 non-server ascendancies -> branch pc1-factory. PC2 off tonight (Kyle).
  MEMORY: dev_65d40e46 baselines (uncapped, ~8 GB, 1 of 15 in 4 h) stopped by hand 07:53; launch_pipeline.sh now ends
  dev runs after the suite (DEV_BASELINES=1 to keep them) and caps baselines at 4g (backup .bak-1212). prov10's PoB
  hit its 11g cap once (07:37, one luajit killed). Guard ~/p10b/guard.sh pauses prov10 below 1.2 GB available,
  resumes above 4 GB (log ~/p10b/guard.log). Server factory PAUSED until the /Phaph/ guide is done
  (~/p10b/after_phaph.sh unpauses it). Deploy suites running (~/xb/suite1212_latest.log, then pob10).
  ~08:20 UTC 12-12: PC2 restarted by Kyle in bypass mode (crossSessionInbound maybe not set), job pasted by hand:
  stop old run, merge main, fresh factory on the server's 5 (Infernalist, Blood Mage, Lich, Deadeye, Pathfinder) ->
  factory_1_0_pc2b.json on pc2-factory. CONFIRMED ~08:10 (PC2 msg: pc2factoryB, 10 cpus / 20g, main merged dcd8622).
  Server factory s10f10 STOPPED (duplicate), after_phaph waiter gone. PC2 tip: PowerShell 5.1 drops the inner quotes
  in --only "..." (its first start read 1 ascendancy); asked PC1 (now "Dangerously skip permissions session
  [891f5d]") to check its logs say 11 / 10 ascendancies. Watcher started dev_63297b17 at 07:55 (rebuilt the pob10 tag
  at 63297b17); with the 12-12 change it ends after its suite. Kyle in bed until morning: no phone.
  ~10:15 UTC 12-12: LIVE as engine 2026-12-12.3 (suites 300a4c3: latest 309 passed, pob10 306 passed; /health
  checked; no live jobs were running). BLOODMOON FIX WAS WRONG (4c495ed): hitTimeOverride = moon duration skips PoB's
  cooldown cap and the cast time. PC2 Blood Mage: 0.132 s moon (Compressed Duration), 16.4 s cooldown, 2.1 casts/s,
  priced at 7.6 impacts/s = boss 13,335,992; fixed TotalDPS 84,145. Now the override applies only when the duration is
  longer than the cast time and the cooldown. factory.py --redo Bloodmoon (rebuild + next reserve, keeps searches).
  PC2 restarted with it 10:10 UTC (5 ascendancies); PC1 asked (no reply yet). ENGINE_VERSION 2026-12-12.4
  (NOT deployed live: the live PoB has no Bloodmoon; deploy with the next change after a full suite).
  PLASMA BLAST OVERRATED (e31c851, not fixed): PoB fires it at weapon speed (crossbow formula, channelTimeMultiplier 1,
  no charge time) in 0.23.1 AND 1.0 dev. Game: "lengthy charging period", base 730-3389%; web (pre-1.0) 2-4 s. It
  tops 7 ascendancies' non-Bloodmoon rows (Tactician 4,615,698). /top-builds: "Far too high" caveat on every data
  version, off the ranked lists. FIX NEEDS the charge time: ask Kyle to read the gem tooltip in game (he plays 1.0).
  prov10 + prov10b recreated on poe2-optimizer:prov10img3 (PoB d6633d64 + engine 2026-12-12.4) 10:13 UTC, queue
  resubmitted (~/p10b/swap3.log). Rapid Shot Deadeye failed again "PoB process exited" (before the swap; cause not
  checked) and is resubmitted.
  ~12:35 UTC 12-16 (keepalive): GEMLING #2 DONE: Rain of Arrows Bow /?b=c2e33677b16a4428848361f6aac69fe3 boss 957,870
  (7g retry worked, 3949 s build + 6261 s guide; imported 12:23, /jobs 200; in pending.txt). Kyle's 2-Gemling ask is
  DONE (send both links at 15:00 UTC, quiet hours). lx16 searched all 23 (Galvanic Rounds #1 everywhere); lx16b building
  the top 4 by search (Gemling Legionnaire, Titan, Invoker, Witchhunter; 2 at once, 8g) -> then guide for the best row.
  s26f RESTARTED 12:35 UTC (~/s26/f26.sh, --redo dropped: Slam rows already redone). prov10c still stopped.
  WAITER ~/lx16/guides.sh: when lx16b exits, guides the best row by boss DPS (of all built rows, incl. Infernalist
  726,986), imports (log ~/lx16/guides.log "ALL DONE"). Then: send Kyle the link + compare with /Phaph/ Stormblast.
  13:30 UTC: lx16b built Titan boss 1,090,848 (new best) + Witchhunter 729,680; Gemling + Invoker building. s26f: Lich
  Flameblast Wand boss 5,272,175. 8 GB free.
  ~14:30 UTC 12-16 KYLE: /top-builds = ONLY builds on PoB 1.0 release (0.26.0+) + 1.0 data (c4c9ab68, live, curl-checked):
  top_builds.on_release_pob; provisional/theory section hidden. Guide runs must be labelled "PoB 0.26.x (1.0 release)".
  ~14:35 UTC KYLE: "link new mercenary lightning builds": ~/mx16/run.sh guides Galvanic Rounds Xbow Witchhunter (729,680)
  now + Gemling (607,445) after lx16g (Titan guide), imports, restarts s26f (stopped for memory). Log ~/mx16/guides.log
  "ALL DONE": SEND KYLE BOTH LINKS (+ Titan from ~/lx16/guides.log; Titan is Warrior, best lightning xbow 1,090,848).
  ~14:50 UTC: LABEL BUG FIXED (aaf8c2e5): prov10b/c run PoB 0.26.0 since 12-15 08:06 but were labelled PoB dev; 31 guides
  relabelled (list + live DB); import now labels from the job row. KYLE: "update /phaph": ~/phaph16/run.sh waits for mx16
  ALL DONE, recreates prov10d (img18 + repo code, engine 16.1, tested), submits the Phaph spec (replaced_by), prov_sync
  imports it. Log ~/phaph16/run.log. Then tell Kyle the new /Phaph/ numbers vs 220,992 boss. Stop prov10d after.
  15:30 UTC: Titan Galvanic Xbow guide imported /?b=68891b9128b64847ac3f18ed2a79e4b1 boss 1,090,848 (engine 16.1, PoB
  0.26.0). pending.txt sent by the 15:00 brief. mx16 witchhunter + gemling both building (12 GB free).
  16:30 UTC: MERCENARY LINKS SENT (ntfy): Witchhunter /?b=0d99b2f7a507434a9b8bceac2a56f04c 729,680, Gemling
  /?b=49b0aab7df054844a21a87f77593db72 607,445 (both /jobs 200). /Phaph/ rebuild 5e1c0c02 running on prov10d since 16:04
  (prov_sync swaps it in). s26f restarted by mx16. Memory 4-5 GB free.
  17:30 UTC: Phaph rebuild 5e1c0c02 at early/mid gear (~3700 s in). s26f: Abyssal Lich Candlemaker Staff 1,185,366. 9 GB free.
  18:35 UTC: Phaph rebuild 5e1c0c02 FAILED 17:41 (PoB OOM-killed at prov10d 8g; GENERATE_WORKERS default 8 x ~1.2 GB).
  Retry e51db8d0 on prov10d 10g, GENERATE_WORKERS=3, GUIDE_STAGE_WORKERS=2 (started 18:33). Old guide still shown.
  ~19:50 UTC 12-16 (keepalive): PLASMA BLAST CHARGE COUNTED TWICE (fixed 54c9c59e, engine 2026-12-16.2): PoB 0.26.0
  has additionalAttackTime = 2 natively (all our images, live too); runner's 12-14 patch added another 2 s (naked
  Makeshift Crossbow 5.425 -> 3.425 s/shot). EFFECTS: (1) Kyle's 3 Galvanic links get most boss DPS from Plasma Blast
  as boss skill (Titan 85%, Witchhunter 76%, Gemling 83%): their boss numbers are LOW -> rebuild those guides after
  deploy. (2) lx16 EXCLUDED Plasma Blast on a stale note, yet it ranked #1 by search on 21 of 23 even at 4 s (Titan
  768,921 vs Galvanic 276,303). RUNNING: chain ~/xb/chain_1216pl.log (suite latest -> deploy when green + no live
  jobs); ~/pb16/run.sh (waits for the suite; Plasma Blast main builds on lx16's searches: Titan, Gemling, Witchhunter,
  Smith of Kitava, Oracle; -> ~/pb16/out/plasma_xbow.json, log ~/pb16/run.log). NEXT: guide the best Plasma row(s),
  rebuild the 3 Galvanic guides, tell Kyle (daytime). Shadow/Duelist: PoB dev 732031fa still under 60% (no change).
  ~20:05 UTC KYLE: "add all the Merc builds to /mercenary" + "make sure the Flameblast Gemling is updated and added".
  /mercenary LIVE (3b5a2b7f, curl-checked 12 builds): reads top_builds.json all_by_class (every release-PoB guide per
  class, best per asc+skill+weapon, off-class weapons INCLUDED + flagged; ranked lists unchanged). Flameblast Gemling
  (Staff = off-class, so /top-builds hid it) is #1 there (c52a8713, 3,973,709); rebuild 3007f1a0 queued on prov10d
  behind /Phaph/ (prov_sync swaps it in). 'underrated' chip on Plasma-boss-skill guides before engine 16.2.
  TODO: pb16 Plasma rows -> guides (Witchhunter / Gemling show on /mercenary automatically once imported); rebuild
  the 3 Galvanic guides after deploy; tell Kyle the new Flameblast number.
  20:28 UTC: ENGINE 2026-12-16.2 LIVE (suite 330 passed / 4 skipped; /health checked). Kyle: /Mercenary (capital)
  hit the home page -> home-page case redirect (e0cddab8, browser-checked); empty ascendancy filters hidden; Kyle
  "hate Tactician, don't worry about it" (memory skip-tactician). Kyle asked why Bloodmoon is everywhere: answered
  (leftovers of the 12-12 overrated searches, rebuilt since; 'no gap between moons' unchecked); asked tag vs remove.
  QUEUE: pb16 (Plasma rows) -> ~/gr16/run.sh (Galvanic Titan/Witchhunter/Gemling redo on 16.2 -> guides -> import,
  log ~/gr16/run.log) -> ~/pb16/guides.sh (guides for all built Plasma rows -> import, log ~/pb16/guides.log).
  prov10d: /Phaph/ e51db8d0 then Flameblast Gemling 3007f1a0. SEND KYLE new links + numbers as they land.
  21:05 UTC pb16 Titan Plasma Blast Crossbow: boss 6,277,346 / clear 5,308,959, EHP 14,248 (under MIN_EHP 15k), but
  it is a FIRE-IGNITE build (Avatar of Fire, Fire Attunement, Eternal Flame II; damage_split fire only; ignite 92% =
  5.08M vs hit 524k, one shot / 2.6 s). Same pattern as Flameblast Gemling; no PoB bug seen (not dug into ignite
  magnitude). Tell Kyle: strongest crossbow row by far, but not 'lightning' in play. Bloodmoon gap ESTIMATE given
  to Kyle: ~10-25% overrated (half a cast per moon), not checked; tag offered, waiting on him.
  22:05 UTC: /Phaph/ e51db8d0 imported: boss 220,992 / clear 1,361,331 / EHP 43,226 (identical to 840fb7e9: no
  fix since touches Stormblast). Flameblast Gemling 3007f1a0 running on prov10d. pb16 Smith of Kitava Plasma: boss
  5,909,820, same fire-ignite pattern (92% ignite), EHP 11,118. Gemling / Witchhunter / Oracle building.
  23:45 UTC: Flameblast Gemling rebuild 3007f1a0 (engine 16.1) imported at boss 419,490 vs c52a8713's 3,973,709 on
  THE SAME SPEC (both from-spec rebuilds, prov10c 15.10 vs prov10d 16.1). All stages identical through Mid (337,312);
  only Uber differs: c52a87 crafted Ravenous Staff (98% more Spell Dmg = real T8 88-99%, +5 fire/+4 spell levels,
  Magnified Area II) vs 3007 Atziri's Rule (+Inexorable Critical). No engine change since 15.10 touches Flameblast.
  top_builds keeps best per key -> /mercenary still shows 3.97M (correct). OPEN (not fixed): Uber weapon pick is
  unstable (x9.5 between runs); c52a87's Mid->Uber x11.8 is an outlier (others 0.8-4.1), not dug into.
  pb16 DONE 00:02 UTC 12-17 (all fire-ignite, damage_split fire only): Titan 6,277,346 (EHP 14,248), Smith 5,909,820
  (11,118), Witchhunter 3,795,449 (25,000), Oracle 3,770,541 (21,928), Gemling 3,097,255 (60,043). gr16 (Galvanic redo)
  started 00:02 UTC; pb16/guides.sh waits on its ALL DONE, then guides + imports the Plasma rows. Send Kyle links.
  01:00 UTC 12-17: gr16 Titan Galvanic 1,390,800 (was 1,090,848 before the 16.2 fixes, +27%); Witchhunter/Gemling next.
  02:15 UTC 12-17 (keepalive): gr16 Witchhunter Galvanic 1,467,184 (was 729,680); Gemling building. UBER PICK
  UNSTABLE, digging: 3007f1a0 (Atziri's Rule) is worse than c52a8713 (rare Ravenous Staff + Mageblood) on BOTH boss DPS
  (419,490 vs 3,973,709) and EHP (30,956 vs 54,744): a stuck search, not a trade. ~/ub17/run.sh runs the Uber stage
  twice on HEAD code (ub17a/b, 2 cpus 6g each, logs ~/ub17/{a,b}.log, "RESULT" line at the end) to see if it varies.
  02:45 UTC: ub17a + ub17b BOTH = boss 3,973,709 (same as c52a8713, 2382 s each): the Uber stage is deterministic
  and HEAD is fine. Not the cause: no end_stage in either request; an OOM kill would fail the job (prov10d cgroup:
  1 oom_kill since 18:30, job unknown). Testing: ub17c = Uber alone on prov10d's own code (image ub17:prov10d, engine
  16.1); ub17d = full 7-stage guide on HEAD with GUIDE_STAGE_WORKERS=2 (3007's setting). Logs ~/ub17/{c,d}.log.
  03:45 UTC: CAUSE NARROWED. ub17c (prov10d code, 16.1) = 419,490 + Atziri's Rule, exactly 3007f1a0: deterministic per
  code version. Only engine diff vs HEAD: runner.lua (Plasma patch); 15.10 vs 16.1: runner.lua only (Slam patch).
  Neither touches Flameblast (no Plasma/Slam anywhere in either build; env vars unused by build_stage). So 15.10 ->
  3.97M, 16.1 -> 0.42M, HEAD -> 3.97M from Lua changes unrelated to the build: THEORY (not proven) = the Uber search
  is order/allocation fragile (e.g. pairs() over object-keyed tables, tie-breaks). TEST running: ub17e/f = HEAD runner
  + a meaningless padding table (1000 / 37 entries), Uber alone -> ~/ub17/{e,f}.log. If they differ from 3,973,709,
  the fragility is confirmed: next = find the order-dependent step (diff verbose logs). ub17d stopped (not needed).
  04:15 UTC: PADDING TEST NEGATIVE: ub17e/f (HEAD runner + 1000 / 37-entry dummy table) both 3,973,709, Ravenous +
  Mageblood. So plain allocation shifts don't flip it; theory unconfirmed. Running: ub17g = 16.1 runner logging when
  the Slam / Plasma wrappers fire (~/ub17/fire_g.txt; Flameblast's fires 3,228x in 90 s, Slam/Plasma 0 so far);
  ub17h = 16.1 runner with the Slam wrapper inert. Logs ~/ub17/{g,h}.log.
  05:05 UTC: KEY RESULT. ub17g (16.1 runner + fire logging): 419,490 (bad), and the Slam + Plasma wrappers fire 0
  times (Flameblast's 96,634x). ub17h (16.1 runner, a 'do return end' inside the NEVER-CALLED Slam wrapper): 3,973,709
  (good). So a semantics-free change to Lua code flips the Uber build x9.5: code-shape fragility in PoB/LuaJIT, not
  the Slam fix. Running: ~/ub17/trace.py logs every PoB command + hash of args / answer for runner_bad.lua vs
  runner_good.lua (containers ub17tbad/tgood) -> ~/ub17/trace_{bad,good}.txt: the first answer that differs names the
  Lua command that is not deterministic across code shapes.
  05:40 UTC: ROOT CAUSE FOUND. Trace of every PoB command (bad vs good runner): first differing answer = command 8,
  'bases' (same args). runner's bases / affixes / list_uniques build their lists with pairs(), whose order shifts with
  unrelated Lua edits; gear search breaks score ties by list order (hand_bases / _top_bases stable sort on level, 11-12
  armour bases tie at top level; _fill/_best_base keep the first of equal scores), and one different tie sends the
  greedy search elsewhere (here x9.5). FIX (UNCOMMITTED in the working tree, engine/runner.lua): sort those 3 lists
  (name / mod id / name+raw) + tag lists. Verifying: ub17i (fixed runner) vs ub17j (fixed + a dead-code edit in the
  Slam wrapper) must match -> ~/ub17/{i,j}.log. Then commit, full suites, deploy. NOTE: deterministic != better: the
  search still lands in poor optima by luck; the result simply stops moving with unrelated edits. A better fix (try
  a few tie orders at Uber, keep the best) is design work, not started.
  06:10 UTC: SORT VERIFIED STABLE but lands LOW: ub17i (sorted) = ub17j (sorted + dead-code edit) = 419,490 Atziri.
  Committed (not deployed): runner sorts bases/affixes/uniques; pob.tie_reverse (TIE_REVERSE=1) reverses those lists.
  Running: ub17k = Flameblast reversed; ub17ts / ub17tr = Titan Galvanic Xbow Uber sorted / reversed (fresh build;
  the gr16 guide's Uber was the prebuilt factory stage 1,390,800). If tie order swings builds often, plan: build the
  Uber stage under both orders (2 PoBs in parallel) and keep the better (cost: +1 PoB, ~same wall time). Then suite.
  07:15 UTC: TIE ORDER MATTERS: Flameblast Gemling sorted 419,490 / REVERSED 3,950,107 (Ravenous); Titan Galvanic
  Xbow sorted 1,390,800 / REVERSED 1,561,719 (+12%; Decree of Acuity + Kalandra's Touch vs Mageblood). FIX 15c09e17 (not
  deployed): guide.build_stage builds 'end' (non-light) under both orders in 2 threads, keeps the better by
  log(boss) + def_weight x log(EHP) (UBER_TIE_STARTS=1 = off); tests/test_tie_order.py 3 passed. Full suite on latest:
  ~/xb/suite_1217tie.sh -> ~/xb/suite1217tie_latest.log. WHEN GREEN: bump ENGINE_VERSION, deploy (no live jobs),
  then rebuild Flameblast Gemling (should land ~3.95M) + /Phaph/ (Kyle's build page: rebuild after engine changes).
  Past A/B numbers ('fix X moved build Y by Z%') carry this tie noise (up to x9 on one Uber build): not re-checked.
  08:05 UTC: gr16 ALL DONE 06:43 (imported: Titan 9c264af4 1,390,800, Witchhunter bfe187f6 1,467,184, Gemling 5d1cff8a
  1,069,412; links in pending.txt for the 15:00 brief). pb16g guiding 5 Plasma rows (Titan done 3059 s). Suite 42%.
  08:05 UTC: ENGINE 2026-12-17.1 LIVE (suite latest on 15c09e17: 333 passed, 4 skipped; /health checked; no live jobs):
  runner lists sorted + Uber built under both tie orders. prov10d recreated on repo code (17.1, 11g) by ~/rb17/run.sh:
  /Phaph/ rebuild afc2be3a running, Flameblast Gemling rebuild 50481174 queued (expect ~3.95M boss; tell Kyle both
  numbers vs 220,992 / 3,973,709). pb16g (Plasma guides) copied code at 06:43 = sorted runner WITHOUT the 2-order Uber,
  labelled 'engine 2026-12-16.2': label slightly off (not fixed). pob10 suite not run for 17.1 (latest only).
  gr16 DONE: Gemling Galvanic 1,069,412 (was 607,445); its 3 guides building (gr16g), then pb16 guides.
  09:15 UTC 12-17 (keepalive): all running, nothing failed: prov10d /Phaph/ afc2be3a then Flameblast 50481174; pb16g
  Plasma guides 2 of 5 (Titan 3059 s, Gemling 4652 s); s26f on Warbringer Rain of Arrows (old 16.1 code, one tie order).
  WAITER ~/s26/restart17.sh: when that row lands, restarts s26f on HEAD (17.1, both tie orders, 7g; f26.sh edited).
  Factory rows built before 17.1 (8 ascendancies so far) are one-order Uber: may be underrated (up to x9 seen on one
  build); a handoff guide from them reuses that stage as is. Not redone. PoB dev 01b8050f (staged 04:12 UTC, suite
  330 passed): Shadow/Duelist parse up (Assassin 13/28, Infiltrator 17/42, Knight 18/32, Master at Arms 30/86) but all
  still under 60%: Kyle's 'later' (memory duelist-shadow-later) still holds.
  13:35 UTC 12-17 (keepalive): /Phaph/ afc2be3a (17.1, 13,110 s) = boss 220,992 again (identical). Flameblast Gemling
  50481174 (17.1, 5,824 s) = boss 3,482,858 / EHP 66,667 vs c52a8713 3,973,709 / 54,744 (the 2-order pick scores
  boss + toughness; which order won not checked); top_builds keeps c52a8713. pb16 guides ALL DONE 12:15 (5 imported,
  links /jobs 200 live, in pending.txt). s26f restarted 12:02 on 17.1 (Warbringer Rain of Arrows 261,328 landed first).
  prov10c stopped since 12-16 held 3 queued Spear class builds (Spear of Solaris Spirit Walker, Thunderous Leap +
  Blood Hunt Ritualist): RESUBMITTED 13:45 on prov10d (17.1) with Shockburst Shards Deadeye (failed on prov10b 12-15,
  cause not checked) (f61b49e9); prov_sync imports. Left alone: Shockburst Rounds Deadeye 'queued' since 12-11 (old prov).
  16:45 UTC 12-17 (keepalive): all healthy (s26f, prov10d, prov10b; 13 GB free). FACTORY CHANGE: search ranks Rain of
  Arrows | Bow #2 on EVERY ascendancy (score ~2.2x its dps: clear weight), but its 6 full builds were all boss
  250-415k vs Bonestorm Wand 0.87-3.4M, at 1.7-3.2 h each. f26.sh now --exclude 'Rain of Arrows' (reserve skill takes
  the slot: Candlemaker's Incinerate / Snap / Slam, more skill variety per class) and Tactician dropped (Kyle 12-16).
  WAITER ~/s26/swap1217.sh: when Smith of Kitava's Bonestorm row lands, stops s26f, swaps Smith's Rain of Arrows pick
  for its reserve (Candlemaker's Incinerate Staff), restarts f26.sh (log ~/s26/f26.log 'swap1217 restart'). Not
  fixed: the search's Rain of Arrows over-rating itself (search vs full build gap, like Twister in task 75).
  19:35 UTC 12-17 (keepalive): Smith of Kitava swap row Candlemaker's Incinerate Staff boss 1,485,025 (s26f on 17.1,
  next ascendancy searching). prov_sync logged 'rebuild builder prov10c unreachable' for 5 guides still on PRE-RELEASE
  PoB (hidden from /top-builds): Bonestorm Wand Spirit Walker / Ritualist / Oracle + Bloodmoon Pathfinder Staff
  RESUBMITTED on prov10d (17.1) by ~/rs17/run.sh (log ~/rs17/run.log); Bonestorm Tactician left (Kyle: skip Tactician).
  20:35 UTC 12-17 (keepalive): Bloodmoon Wand Deadeye + Lich rebuilds had FAILED on prov10b 12-15 (BrokenPipe = PoB
  died; likely memory, not checked); old guides are engine 12-11.6 (before the Bloodmoon one-moon fix, 4.57M / 5.78M,
  hidden by the release-only rule). Resubmitted on prov10d (~/rs17/run2.sh). prov10d queue now 6 rebuilds + its own.
  00:20 UTC 12-18 (keepalive): all healthy (s26f on Stormweaver's 2nd pick: Bonestorm Wand 2,293,347 landed; prov10d
  rebuilding; no new PoB since dev 01b8050f, so Shadow/Duelist still waits). Task 75: factory.py --rank boss (c5412ea0,
  tools only, tests/test_factory_rank.py 3 passed) picks skills by the search's boss DPS instead of the clear-weighted
  score; ~/s26/f26.sh now uses it in place of --exclude 'Rain of Arrows' AT ITS NEXT RESTART (s26f not restarted:
  mid-build). Ascendancies already searched keep their picks.
  01:00 UTC 12-18: Stormweaver 2nd row Candlemaker's Incinerate Staff boss 1,005,598; s26f RESTARTED 01:00 on --rank
  boss (lost ~27 min of Chronomancer's search). 11 ascendancies left at ~6-8 h each on 2 cpus (estimate). No 2nd
  factory: memory caps (7+11+12 GB) already exceed 23 GB; revisit when prov10d's rebuild queue empties.
  04:00 UTC 12-18 (keepalive): all running. PoB dev 18719539 STAGED 02:20 (suite green); Shadow/Duelist parse
  unchanged from 01b8050f (all under 60%): still 'later'. prov10d: Bloodmoon Pathfinder Staff imported boss 605,589.
  06:05 UTC 12-18 (keepalive): Chronomancer (first --rank boss search) picked Bonestorm Wand + Living Bomb Wand;
  Bonestorm built boss 1,041,642. prov10b WAS STUCK: Earthquake Titan rebuild b6bd7dcf no progress since ~23:30 12-16
  (luajit spinning 100%), 5 more queued behind it, all pre-release PoB (hidden by release-only rule). All 6 resubmitted
  on prov10d (2e3976ce, ~/rs18/run.sh), prov10b STOPPED (frees 12g cap + 1 cpu). prov10d queue now ~12 rebuilds.
  Cause of the spin not looked at (old prov10img2 code). Recurring 'Cannot rebase onto multiple branches' at :00 =
  my pull racing prov_sync's fetch; a retry works.
  07:05 UTC 12-18 (keepalive): all healthy (s26f on 21 ascendancies after Chronomancer, prov10d, 12 GB free). PoB dev
  still 18719539 (no release): Shadow/Duelist still 'later'. prov10d: Bloodmoon Lich rebuild 338bc0f6 DONE (prov_sync
  imports), Earthquake Titan e9d622c5 running (Mid Endgame), 5 queued (Flame Breath Invoker, Flicker Gemling,
  Bloodmoon Deadeye, Bonestorm Amazon, Shockburst Gemling); Tactician e956aea4 left on dead prov10c (skip Tactician).
  09:50 UTC 12-16: ENGINE 2026-12-16.1 LIVE (/health checked; live 'lightning' crossbow list now has Galvanic Rounds,
  Plasma Blast, Shockburst Shards, Stormblast Bolts + the 3 grenades/barrier). latest's full-suite failures were a
  flake: test_engine + test_goals alone 30 passed. prov10b's image still has the old damage_types (leveling picks only).
  ~09:55 UTC 12-16 (keepalive): GEMLING #1 DONE: Bonestorm Wand /?b=603415e393954d2eb3bc7fe86418cf81 boss 1,320,173
  (imported 07:58, /jobs 200; in pending.txt). Rain of Arrows OOM'd again at 4g (cgroup kill): retrying ~/gx16/run.sh
  at 7g, 1 worker, then ~/gx16/guides.sh (Rain only; Bonestorm file moved to ~/gx16/guides_done). IF RAIN FAILS AGAIN:
  pick another Gemling skill (search list: Candlemaker's Incinerate Staff, Flameblast Wand, Living Bomb Wand...).
  prov10c STOPPED (was paused, 6.8 GB): recreate later with ~/p10b/restart_builder.sh prov10c.
  LIGHTNING XBOW: Galvanic Rounds is #1 by search on all 14 ascendancies searched (Plasma Blast excluded); Stormblast
  (/Phaph/) ~1/5 of its score. Built: Infernalist boss 726,986, Blood Mage 483,206. lx16 OOMs at 6g (12 cgroup kills of
  PoB workers 05:37-09:18 UTC: some search candidates may have died silently). ~/lx16/after.sh: when all 23 are
  searched, stops lx16 and builds the top 4 by search (lx16b, 2 at once, 8g). Then guide for the best row.
  SUITE: pob10 330 passed / 4 skipped; latest 5 failed + 4 errors in test_engine (PoB state cascade, nil mainEnv; not in
  changed code); re-running test_engine + test_goals alone on latest (~/xb/suite1216_te.log).
  ~07:45 UTC 12-16 KYLE: (1) 2 MORE GEMLING BUILDS by 3 pm his time 12-17 = 22:00 UTC 12-17; (2) "the lightning crossbow
  build figured out, highest DPS possible". BUG FOUND: PoB gives crossbow ammo skills no element TYPE (Galvanic Rounds,
  Shockburst Shards, Stormblast Bolts, Plasma Blast: tag 'lightning' only), so 'lightning crossbow' searches saw only
  Voltaic / Sulphite Grenade + Voltaic Barrier. FIX (not deployed): optimize.damage_types(types, tags) counts the gem's
  element tags (generate.main_skills, themes, leveling) + test. Suites ~/xb/suite_1216.sh -> ~/xb/suite1216_{latest,pob10}.log,
  ~/xb/suite1216.done; when green: ENGINE_VERSION bump + deploy (no live jobs). factory.py --damage added.
  RUNNING: ~/lx16/run.sh (container lx16, 4 cpus 6g): Crossbow + lightning, 23 ascendancies (no Duelist/Shadow), deep,
  top 1, Plasma Blast excluded (charge time missing) -> ~/lx16/out/lightning_xbow.json, log ~/lx16/run.log. Then: guide
  for the best row (and compare with /Phaph/ Stormblast). ~/gx16/run.sh (gx16): Gemling factory copy, retries Rain of
  Arrows Bow (died 12-15) -> ~/gx16/guides.sh: guides Bonestorm Wand (boss 1,320,173) + Rain of Arrows Bow, import
  (log ~/gx16/guides.log 'ALL DONE'). s26f STOPPED + prov10c PAUSED for CPU: resume both after (~/s26/f26.sh; docker
  unpause prov10c).
  ~05:45 UTC 12-16 (keepalive): f26g DONE + imported 03:23 (/jobs 200): Bonestorm Infernalist Wand
  /?b=9a79cf70e18e4078939ef2257c3e724b boss 5,234,142; Living Bomb Blood Mage Wand /?b=fd4db2e362a84d4d8e5bdf75c6d4cae7
  boss 2,601,842. In ~/routines/pending.txt: SEND KYLE at 15:00 UTC (quiet hours now). s26f had copied PRE-.11 code
  (started 13:35 12-15, Slam fix ae49dd5 came 16:15), so its Lich Slam row (boss 2,433,281) was ~27% high and the
  Abyssal Lich Slam row was being built on it: RESTARTED s26f 05:31 UTC on repo code (.11) with --redo 'Supercharged
  Slam' (~/s26/f26.sh, backup .bak-1216); it keeps the searches; Slam picks still come from the old-code search ranking.
  Task 77's 'Spellslinger kept with 0 DPS': cause = 1.0's Dueling Wand base grants Spellslinger (implicit); kit_out
  lists item-granted skills ('granted') + filler supports; PoB doesn't model what it triggers. Not a math bug; not changed.
  prov10b/c queues: 80 imported, 4 queued, 1 failed (Shockburst Shards Deadeye). 9 GB free.
  ~02:35 UTC 12-16 (keepalive): MEMORY 1 GB free (no swap): prov10b 8.2 + prov10c 7.1 + s26f 2.7 (guard-paused) +
  f26g 2.0 + dev suite 1.6 GB. STOPPED dev_3f6f739a's suite (64%, staged-only check; history says FAILED = my stop,
  not a test failure) -> 2.1 GB free. launch_watch.py: dev runs now wait while MemAvailable < 5 GB (backup
  .bak-1216; release runs not held). Newer dev bad4982 waits for that. f26g: Infernalist Bonestorm guide done (3163 s),
  Blood Mage Living Bomb building. (My session's background waiter was reaped for memory; check ~/f26g/guides.log.)
  ~01:35 UTC 12-16 (keepalive): s26f done Infernalist + Blood Mage (Lich searching). Factory Infernalist Bonestorm Wand
  boss 5,234,142 vs the live .10 guide's 1,466,148; Blood Mage Living Bomb Wand 2,601,842 (no guide yet). Bonestorm
  rows' boss_dps = 1.77x boss_sources: BY DESIGN (explosion counted, row note; sources are taken before setups).
  RUNNING ~/f26g/run.sh (container f26g, img18 + repo code .11, 3 cpus 5g, GUIDE_STAGE_WORKERS=2) -> ~/f26g/guides,
  import-files at the end (log ~/f26g/guides.log 'ALL DONE'; guess ~3 h for both). SEND KYLE the 2 links (daytime).
  Also running: dev_3f6f739a pipeline (new PoB dev commit, suite only).
  ~23:00 UTC 12-15 (keepalive): SLAM GUIDES ON .11 IMPORTED + SENT (ntfy 22:56): Titan /?b=016b13029d8748598363271084c45104
  boss 1,957,722 (was 2,594,798), Ritualist /?b=76a695ae3ecf40809ba60e09338c734a boss 2,258,347 (was 2,567,580);
  both /jobs return 200. Slam rebuild work DONE. Still running: s26f factory (Blood Mage), prov10b/prov10c queues.
  Next when s26f has rows: guides for its best rows (one at a time, GUIDE_STAGE_WORKERS=2, 5g).
  ~22:35 UTC 12-15 (keepalive): ~/slam15/others.sh: Titan Slam guide DONE 21:30 (5376 s), Uber boss 1,957,722 (old
  /?b=ca6be89d said 2,594,798: x0.75, matches the ~27% estimate); Ritualist Slam building (guess done ~23:00), then
  import-files (both) -> SEND KYLE the 2 new links (old Titan/Ritualist Slam guides were overrated). s26f factory:
  Infernalist done (Bonestorm Wand boss 5,234,142), Blood Mage on row 2. 6 GB available, load 17 on 8 cpus.
  ~20:10 UTC 12-15 (keepalive): MY BUG FIXED: 5e36e15's prov_sync wait deadlocked prov_sync itself (it runs import-files)
  -> no sync 16:10-20:00 UTC, 24 hung runs (killed). 93da879: prov_sync's own import never waits. prov_sync ran OK
  by hand 20:01 + 20:04. GEMLING SLAM GUIDE on .11 IMPORTED: /?b=46a8735289e548aba874190af56d1348 boss 2,931,059 (ntfy
  sent to Kyle 20:05). top_builds: Slam guides before .11 = known wrong (9132f32), off the ranked lists. Running:
  ~/slam15/others.sh (Titan + Ritualist Slam, 2 stages at a time, started 20:01; log ~/slam15/others.log).
  ~18:25 UTC 12-15 (keepalive): ENGINE 2026-12-15.11 LIVE 17:01 UTC (suite 329 passed / 4 skipped; /health checked).
  Slam Gemling factory redo: boss 2,931,059 / clear 3,149,002 (was 3,540,506; my 2.59M ratio estimate was low: the
  redo re-optimises). Redo container stopped after the Slam row (it went on to retry Rain of Arrows: not needed).
  Memory tight (builders ~7.5 GB each, all live jobs, no leak), so guides now run with GUIDE_STAGE_WORKERS=2 (new env,
  f0a59af; default unchanged) at 5g: ~/slam15/guide.sh (Gemling Slam, waits for 5 GB free; log ~/slam15/run.log
  'ALL DONE') then ~/slam15/others.sh (Titan + Ritualist Slam from scratch; log ~/slam15/others.log 'ALL DONE'); both
  import-files. Builders stay on img18 (.10): only Slam differs in .11, and imports never swap in an older engine.
  restart_builder.sh still names img18: tag latest as prov10img19 before its next use. SEND KYLE the new Slam link.
  ~16:15 UTC 12-15 (keepalive): SUPERCHARGED SLAM OVERRATED ~27% (ae49dd5, engine 2026-12-15.11): PoB 0.26.0 still
  leaves out the 1.0 release (channel_skill_end_animation_duration_override_ms: Slam 1000, Flameblast 600 = already
  fixed 7b0d5b2; other.lua 35/83 ms skills ignored). runner now adds 1 s x weapon base APS 'stages' (same assumption
  as Flameblast: scales with attack speed; not checked in game). Gemling Slam Uber code: hit time 1.43 -> 2.09 s, DPS
  1,496,604 -> 1,096,158 (x0.732; the code alone, without the engine's config). Estimate: Gemling Slam boss ~2.59M,
  still above Earthquake 1,571,377. CHAIN ~/xb/chain_1215sl.log: suite (~/xb/suite1215sl_latest.log) -> deploy if
  green + no live jobs. ~/slam15/run.sh (log ~/slam15/run.log, 'ALL DONE'): factory --redo 'Supercharged Slam' on a
  copy of the Gemling file -> after the suite: pause prov10b, Slam guide (6 cpus 9g), unpause, import-files.
  STILL OVERRATED after that: Slam Titan /?b=ca6be89d (2,594,798) + Ritualist /?b=35543d84 (2,567,580): rebuild on a
  builder image with ae49dd5 (prov10img19, like swap17); s26f copied old code at start: when it reaches Warrior /
  Druid rows, resume with --redo 'Supercharged Slam'. ALSO FOUND: the 3 Gemling guides had vanished from
  provisional_1_0.json at 12:45:38 (prov_sync ran past minute 5 and saved its stale copy over the 12:45:22 import;
  the page kept them: top/by_class come from the live DB). Restored ef31037; import-files now waits for prov_sync
  (5e36e15), restart_builder.sh too.
  16:10 UTC 12-15 (keepalive): CHECKED 'guide Uber below factory boss': NOT A GAP. Each guide's Uber stage equals its
  factory stage field for field (dps, boss_dps, code, rating: no key differs, all 3 guides). The 12:45 note compared the
  factory BOSS number (boss_dps) with the guide's MAPPING number (dps): Slam 3,540,506 boss / 2,748,603 mapping, both in
  both. Morning report (15:00, sent) said 'not checked': tell Kyle it's resolved. All builders + s26f healthy, 14 GB free.
  14:35 UTC 12-15 (keepalive): one host OOM ~13:58 UTC after s26f started (killed a prov10b luajit); builders also hit
  their own caps (cgroup kills 12:56 / 14:02). guard26 now pauses s26f below 2.5 GB available (resumes above 5 GB).
  prov10b last 24 h: 1 done (/Phaph/ 840fb7e9 06:31), failed Shockburst Shards Deadeye (PoB exited 07:35), Lich +
  Deadeye Bloodmoon Wand (BrokenPipe 08:55, 13:39; Bloodmoon is overrated anyway); rest "server restarted" (resubmitted
  by restart_builder). s26f: Infernalist search running. Gemling links wait in pending.txt for the 15:00 UTC morning report.
  13:35 UTC 12-15 (keepalive): top_builds already re-run by prov_sync (Slam Gemling in the top 10). FACTORY 0.26.0
  STARTED: ~/s26/f26.sh (container s26f, 22 ascendancies = all but Duelist / Shadow / Gemling, top 2, deep, 2 cpus,
  5g, 1 build at a time) -> ~/s26/out/factory_026.json, log ~/s26/f26.log; resumable. Guess: days at 2 cpus (~2-3 h per
  ascendancy). Memory guard now ~/p10b/guard26.sh (pauses s26f below 1.2 GB). prov10c classes.py: Ranger generate
  cc69368f queued, then Sorceress (Shadow/Duelist/Warrior/Huntress done). Then: guides for the factory's best rows.
  12:45 UTC 12-15: GEMLING GUIDES DONE + IMPORTED (live, curl /jobs checked): Supercharged Slam 2H Mace
  /?b=5b9a7e769f1d4db2b04f0be5b9f506fc (factory boss 3,540,506; guide Uber stage 2,748,603), Earthquake 1H Mace
  /?b=5eec6203ed5b4bb1bd4aaa16416cc0cb (1,571,377; 1,363,445), Rapid Shot Crossbow /?b=83a95a85cb554710b3275729077937a6
  (1,134,979; 926,259). Plasma Blast Crossbow (factory 2,224,430) skipped as overrated. Why the guide Uber number is
  below the factory boss number: not checked. Links in ~/routines/pending.txt (quiet hours); SEND KYLE at 15:00 UTC.
  prov10b unpaused, prov10c restarted (restart_builder). Next: top_builds.py re-run; new-build search for
  non-Duelist/Shadow classes.
  ~10:00 UTC 12-15: Slam guide OOM'd AGAIN (gem15g cgroup 9g: a guide runs all 7 stages at once, ~1 GB PoB each, so
  2 guides at once don't fit). redo.sh killed; ~/gem15/redo2.sh waits for gem15g (Earthquake guide) + gem15x (crossbow
  builds) to end, then ONE guide at a time (7 cpus, 11g) on ~/gem15/xb/all_pick.json = Slam + Earthquake + best
  crossbow row EXCEPT Plasma Blast (crossbow search top 2: Plasma Blast, Rapid Shot; Plasma is "Far too high"), then
  import, unpause prov10b, restart prov10c. Log ~/gem15/guides2.log ("ALL DONE"). Tell Kyle Plasma Blast was skipped.
  ~09:10 UTC 12-15 (keepalive): GEMLING GUIDES FAILED 08:56 (host OOM 08:22 UTC, BrokenPipe: paused prov10c held 8.4 GB +
  prov10b + 3 guide workers). Factory top rows (boss/clear): Supercharged Slam 2H Mace 3,540,506 / 3,039,282; Earthquake
  1H Mace 1,571,377 / 1,296,580; Bonestorm Wand 1,320,173 / 3,919,041; Rain of Arrows Bow died (PoB exited). NO crossbow
  row in the top 4. REDO ~/gem15/redo.sh: prov10c STOPPED (restart_builder recreates it at the end), prov10b PAUSED;
  mace guides -> ~/gem15/guides2 (2 workers, 9g) in parallel with a Crossbow-only Gemling search (factory.py --weapons,
  new) -> ~/gem15/xb/; then the best crossbow guide, import-files, unpause prov10b, restart prov10c. Logs
  ~/gem15/guides2.log ("ALL DONE"), ~/gem15/xb/run.log. SEND KYLE THE 3 LINKS (due ~15:00 UTC).
  ~06:30 UTC 12-15 KYLE: move everything to 0.26.0 (PoB notes read: v0.26.0 2026-12-14, dev ahead 0; asc lines still
  partial: Assassin 13/28, Infiltrator 17/42, Knight 18/32, MaA 30/86, Martial Artist 12/27, Spirit Walker 18/35).
  KYLE: Duelist / Shadow LATER (nobody plays them; wait for a PoB that reads them) -> OP builds for the other classes.
  PRIORITY (Kyle, due ~15:00 UTC = 8 am his time): highest-DPS GEMLING LEGIONNAIRE builds: top 2 any weapon + best
  crossbow, as guide pages. RUNNING: ~/gem15/run.sh (factory --only 'Gemling Legionnaire' --top 4 --builds 4 --deep,
  img18, 4 cpus -> ~/gem15/out/gemling_026.json, log ~/gem15/run.log); prov10c PAUSED for CPU. Chain ~/gem15/after.sh:
  picks top 2 by boss + best Crossbow row (~/gem15/pick.log; IF NO CROSSBOW ROW: run a crossbow Gemling search by hand),
  local-guides on 6 cpus -> ~/gem15/guides, import-files, then ~/p10b/restart_builder.sh prov10c. SEND KYLE THE 3 LINKS.
  Rebuild queue: all 75 saved guides resubmitted on 0.26.0 strongest first (~/p10b/rebuild_all.py). Builders hold
  their queue in memory (no cancel), so Duelist/Shadow rebuilds drop by restart: ~/p10b/after_phaph17.sh restarts
  prov10b when /Phaph/ 840fb7e9 ends, then ~/p10b/resub_nosd.py (held = old guide stays). LESSON: provisional.py edits
  race prov_sync (cron */10 loads, polls ~2 min, saves): write only at minute%10 in 3..6 (restart_builder.sh does).
  Morning: send Kyle top-builds state + Gemling links; then new-build search (factory) for non-Duelist/Shadow classes.
  Low priority: Shockburst Shards / Galvanic Rounds build(s) (Galvanic Shards removed in 1.0; Galvanic Rounds exists).
  ~04:35 UTC 12-15 (keepalive): 0.26.0 LIVE 02:59 UTC (engine 2026-12-15.10, /health checked; all 15 baselines ok).
  ~/p10b/swap17.sh: prov10b + prov10c on prov10img18 (= latest, PoB 0.26.0); /Phaph/ rebuild job 840fb7e9 on prov10b
  (old guide stays until done, guess ~3 h); prov10c's Sunder + 3 Spear jobs and the failed Shockburst Shards Deadeye
  resubmitted; classes.py restarted. Other 75 saved guides NOT rebuilt on 0.26.0 (days of CPU: ask Kyle first).
  top_builds: re-run when /Phaph/ is imported (prov_sync syncs guides). quiet_until 07:45 UTC.
  ~01:35 UTC 12-15 (keepalive): rel_v0.26.0b baselines 13 of 15 ok (shard1 done; running: 'lightning arrow with
  heralds' since 22:13, 'highest dps build possible' since 00:00). Guess ~1-2 h more. launch_pipeline switches live
  itself if all 15 pass. AFTER IT GOES LIVE: /Phaph/ rebuild (PROV_BUILDER=prov10b) + top_builds.py re-run; check
  prov10c unpaused. Normal usage budget: no new heavy work started. quiet_until set to 03:45 UTC.
  ~19:05 UTC 12-14 (keepalive): rel_v0.26.0b baselines 7 done (shards 2/3/2), ~2.5 cpus each; guess ~5 h more
  (estimate from the rate). prov10c paused (waiter unpauses it), prov10b idle, 13 GB free. Nothing new started: launch
  usage override ends 12-14, so back to the normal budget. When it goes live: /Phaph/ rebuild + top_builds.py re-run.
  17:05 UTC 12-14: baselines 2 of 15 in 3 h (Guillotine Titan 1,669,986). prov10c PAUSED (docker pause) to free its CPU;
  a waiter unpauses it when ~/launch10/pipeline.lock goes (log ~/launch10/prov10c_pause.log).
  16:00 UTC 12-14: rel_v0.26.0b baselines 1 of 15 done in ~2 h (Skeletal Storm Mage Lich 946,403); waiter in session.
  /Phaph/ is still on 14.1 (NOT rebuilt after 14.2 went live: missed). Told Kyle; plan = rebuild /Phaph/ once 0.26.0
  is live (or on 14.2 now if he says so). Kyle asked about Greentusk (1.0 sword, endless Frenzy via Parried): PoB
  has no Greentusk item; PR #2756 adds it WITHOUT the Engage/Parried line. Offered a faked-effect test (no answer yet).
  14:05 UTC 12-14: rel_v0.26.0b SUITE GREEN (329 passed, 3 skipped, 48:05); baselines running (base10_0-2).
  ~13:20 UTC 12-14 (keepalive): KYLE'S SHOCKBURST GUIDE DONE 13:03, imported: /?b=fc382104fc274eb2b091ae23e2c4997d
  (Uber clear 217,865 / boss 161,054 vs /Phaph/ 1,335,810 / 220,992; boss gap cause not checked). Link + numbers in
  ~/routines/pending.txt (Mazatlan night); prov10d stopped. REL v0.26.0 (PoB 1.0 release) had FAILED its suite 09:14
  (nobody had picked it up): test_weapon_options, Shield Wall lost RequiresShield. Cause: SkillType ids 7/10/21/32/33
  have two names in PoB 1.0 and runner's id->name map kept one by pairs() order. FIX 28181df (all names listed);
  test_generate 32 passed on pob10 (0.26.0) + latest. Release pipeline RESTARTED BY HAND as rel_v0.26.0b 13:16 UTC
  (lock written; goes live only if every gate passes; status ~/launch10/status).
  ~13:00 UTC 12-14: fc382104 at 3 h: 6 of 7 stages done (Mid final 96,802 mapping / 96,009 boss), only Uber left.
  ~12:05 UTC 12-14 (keepalive): Kyle's Shockburst job fc382104 still running (2 h, Early/Mid re-gear done, Mid mapping
  180,098); waiter in this session. When done: prov_sync imports it -> send Kyle the link + clear vs /Phaph/, stop prov10d.
  ~11:00 UTC 12-14 (keepalive): 14.2 LIVE 10:01 UTC (/health engine 2026-12-14.2). Kyle's job fc382104 still running
  (58 min, acts stage, 322 progress steps); prov10d at 8.1/9 G with 3 luajit OOM-kills since 10:01 but the job carried on
  (stage sub-processes; failed run died with BrokenPipe in the main one). Host 6 G available, so cap NOT raised further.
  ~10:05 UTC 12-14 (keepalive): Kyle's Shockburst job 5ae68734 FAILED 09:33 (BrokenPipe = luajit OOM-killed at prov10d's
  6g cap, kernel log 09:15). prov10d raised to 9g, RESUBMITTED as fc382104fc274eb2b091ae23e2c4997d (running). 14.2 suite
  GREEN (329 passed, 3 skipped, on b6922cc): ~/xb/deploy_1214_2.sh waits for 0 live jobs then deploys 14.2 (log
  ~/xb/deploy_1214_2.log). prov10b also had a luajit OOM-kill at 10:00 (12g cap); not checked which job.
  ~08:15 UTC 12-14: KYLE: "Gemling Legionnaire build that uses Shockburst Shards for mapping ... upload it tomorrow;
  can't make it clear faster than Galvanic Rounds". FOUND: 1.0 Shockburst Shards has never_shock + its Pulse (stat set
  2) only goes off on enemies with a lightning ailment; the engine scored bolts alone, unshocked. ENGINE 2026-12-14.2
  (813ccf6, NOT LIVE; suite running ~/xb/suite1214sb_latest.log): partners.GATED_SETS/apply_gated_sets = Galvanic
  Rounds opener (k shots for 90% shock) per shock duration, then bolts + 1 pulse shocked; guide clear step uses it +
  a 'Clearing routine' note; opener never gets Elemental Focus (stops ailments); runner set_part reaches a crossbow
  ammo gem's bolts; API with_skills / helper_groups max 4. Kyle's Uber gear (PoB, engine's way): Galvanic Rounds
  873,319 (1,026,149 vs shocked) at 10.66/s; Shockburst shocked bolts 83,232 + pulse 76,380 at 1.77/s (PoB counts 1
  bolt + 1 pulse per use; in game several of 8 bolts can hit one big target: not modelled). So on PoB numbers Galvanic
  out-damages Shockburst ~6x per second single target. BUILD: one-off builder prov10d (port 8006, img
  prov10img17sb, 2 cpus 6g), job 5ae687348d3440498a24dfff3407f343 = /Phaph/ spec + clear_skill Shockburst Shards +
  Galvanic Rounds in with_skills. prov_sync imports it; then SEND KYLE THE LINK with clear numbers vs /Phaph/ (Galvanic
  clear 1,335,810). After: deploy 14.2 live when idle (suite green), stop prov10d.
  07:38 UTC MEMORY 1 GB free (prov10b 10.75/12 G, prov10d 5.5/6 G, prov10c 4 G): Claude Code killed my job waiter;
  suite_latest STOPPED by hand at 21% (rerun ~/xb/suite_1214sb.sh later); prov10c cap 11g -> 6g (docker update, live).
  ~05:10 UTC 12-14 (keepalive): CHAIN DONE: 14.1 LIVE 01:08 UTC (/health checked 05:00), builders on img16. /Phaph/ on
  14.1: Uber boss 220,992 (was 213,353 on 13.5). PLASMA BLAST MaA on 14.1 (3dc26ae1): boss 3,657,647 -> 4,075,945, UP.
  Checked: the +2 s DOES apply (Uber Speed 0.39 attacks/s, was crossbow speed); the build re-specced into IGNITE (Fire
  Attunement, Scouring Flame; IgniteDPS 3,371,049 = 89%, Plasma hit 368,986). So slow big hits feed PoB's ignite.
  NOT checked: whether that ignite size is right (one ignite at a time in PoE 2, so the hit rate barely matters; the
  magnitude multiplier looks large). Rapid Shot Deadeye 1,315,418 (13.1) -> 812,351 (14.1, always moving): -38%. Same
  supports; old build had 8 jewel sockets, new 4 (13.5 'realistic jewels' change), so most of the drop is likely jewels,
  not moving (likely, not measured: no same-build A/B with moving off). Builder queue still going (Plasma Knight running).
  ~01:30 UTC 12-14: KYLE ANSWERED BOTH: (1) bow / crossbow builds count as ALWAYS MOVING (runner auto_config sets
  conditionMoving when weapon 1 is a Bow / Crossbow); (2) Plasma Blast tooltip (gem lvl 14): 'Added Attack Time: +2.00s',
  2210% attack damage (= PoB's 22.1), 80% phys->lightning. runner adds Speed BASE 2.0 (PoB's added-attack-time mod;
  assumed same at every level + scaled by attack speed, not checked). Naked lvl 70: 1.425 -> 3.425 s/shot, DPS 50.8 ->
  21.1. ENGINE 2026-12-14.1 (4a38ec3), tests plasma/moving/bloodmoon pass. Chain: ~/xb/suite_1214a.sh ->
  deploy_1214_1.sh (green + live idle; log ~/xb/chain_1214_1.log) -> ~/p10b/swap16.sh (img16; /Phaph/ first, then all
  bow/crossbow guides incl. 4 Plasma Blast rows rebuilt on prov10b; running jobs cancelled; classes.py resumed; log
  ~/p10b/swap16.log). /top-builds: Plasma caveat 'Far too high' only below 14.1 (PLASMA_FIX), then an assumptions note.
  ~00:05 UTC 12-14: Flame Breath (boss 138,258), Flicker (502,062), Fangs of Agnar MaA (1,969,479), Skewer MaA
  (818,259) imported. prov10b went idle -> the 4 rows stranded on stopped prov10 resubmitted on prov10b (engine 13.5):
  Shockburst Shards Deadeye 0de6dd14 (running), Bloodmoon Warbringer a2085a6c, Smith a343a345, Stormweaver 3cd36f17.
  prov10 stays stopped (old image; not needed). Plasma Blast rows untouched (waiting on Kyle). Shockburst Rounds row
  sits on the old 12-11 'prov' builder as 'queued' forever (skill removed in 1.0: ignore). prov10c: Eviscerate MaA
  running; classes.py Warrior generate next. Quiet until 02:00 UTC.
  ~21:40 UTC 12-13 (keepalive check): all healthy, nothing to start. Load 10 / 8 cores, 12 GB free. prov10b: Flame
  Breath rebuild 1436970d running (21:19), Flicker 32dd88e5 next; prov10c: Fangs of Agnar MaA 2fe54f9c running (21:00),
  Skewer + Eviscerate MaA queued; classes.py on Warrior generate 3974e5c2. PoB dev still 868135ae, release v0.25.0.
  /top-builds current (21:30 sync). Stale: the 4 Plasma Blast replaced_by jobs + Bloodmoon Warbringer/Smith/Stormweaver
  + Shockburst rows sit on STOPPED prov10 (restart rule unchanged). Quiet until 23:15 UTC. Kyle questions still open:
  'always moving', Plasma Blast tooltip.
  ~20:35 UTC 12-13: /Phaph/ rebuilt on 13.5 (ec55ba23) and LIVE 20:30: Uber boss 213,353 (Stormblast 115,953 + Oil Grenade 73,571 + culling 14,935 + ignite 8,894; no Mana Burst/Herald/Gouge), EHP 17,026; Greatsword path (24912/10048/37084/58815) gone; jewels at 19598, 23788, 54127. Reported to Kyle. Still open: Kyle on 'always moving' for xbow/bow guides.
- ~18:05 UTC 12-13: 13.5 LIVE 17:48 UTC (suite 9d19dfd: 326 passed, 3 skipped). Builders on prov10img15 17:49;
  /Phaph/ rebuild ec55ba23 running first on prov10b (expect ~2 h: final_passives now 300 s / 900 s Uber). Re-priced
  the current 1.0 guides that carry Mana Burst / Herald of Blood / Gouge (Uber Full DPS 13.4 vs 13.5 runner, scratchpad
  reprice/): Flame Breath Invoker -64%, Flicker Strike Gemling -33%, Stormblast -30%, Cobra Lash -13%; Rapid Shot,
  Galvanic, Stampede, Duplicity, Dagger Stab, Wind Serpent's Fury +0% at Uber (their early / mid stages still carry
  the gems: rebuild later). Rebuilds queued: Flame Breath 1436970d + Flicker 32dd88e5 (prov10b), Cobra Lash 9566d297
  (prov10c). /top-builds caveat FAKE_TRIGGER_OVERRATED (82c9d83). OPEN for Kyle: should guides count "always
  moving" (conditionMoving) for crossbow / bow builds? Asked 17:35.
  ~17:10 UTC 12-13: ENGINE 13.5 COMMITTED (9d19dfd): fake damage + realistic jewels + tree swap phase also tries the 3
  cheapest 3+ point branches + final_passives 300 s (900 s Uber). Why: the swap phase keeps the first improving swap
  per round; on /Phaph/ Uber the Greatsword socket branch went only in round 7 (~15 min), 120 s gave 1-2 swaps.
  Suite on 9d19dfd ~/xb/suite1213f_latest.log -> ~/xb/deploy_1213_5.sh (green + idle) -> ~/p10b/swap15.sh (img15,
  /Phaph/ first, queues resubmitted, classes.py resumed). Earlier suite (fixes 1+2 only): 326 passed, 3 skipped.
  KYLE'S CHARACTER (scratchpad kyle/upgrade_*.json): bossing, standing: Stormblast 2,934 -> 6,242, EHP 2,511 -> 2,167;
  supports Ambrosia II + Elemental Focus for Rapid Attacks I + Electrocute. The engine never sets PoB's
  conditionMoving, so all "while moving" nodes count 0 (his tree has Spray and Pray, Run and Gun, 5 moving nodes):
  re-run with moving on (upgrade_*_moving): bossing+moving Stormblast 3,504 -> 6,670, all sources 5,097 -> 9,025, EHP
  2,574 -> 2,243 (16 passives swapped; drops Crystal Elixir (flask condition not counted) + Run and Gun (chance-based
  projectiles: not checked whether PoB counts it)). Lists SENT to Kyle 17:35 UTC. TODO after: re-check saved guides with Mana Burst /
  Herald of Blood / Gouge; decide whether builds should count moving (crossbow players shoot while moving).
  ~16:30 UTC 12-13 KYLE OK'D 3 STEPS (uncommitted work in progress, engine files edited in ~/phaph):
  (1) FAKE DAMAGE (runner.lua): Mana Burst's Mana Flare zeroed (full-mana trigger, shared pool); Herald of Blood's
  explosion zeroed (on kill); Gouge's Flesh Chunks zeroed when the chunks have 0 BleedChance. Herald + Gouge via a
  hook on calcs.buildActiveSkillModList (a mod added before perform is lost; the Explosion statSet baseMod was not
  applied). /Phaph/ 42850e82 same PoB: Early Full 65,913 -> 22,074, Mid 183,922 -> 103,399, Uber 154,254 -> 109,601.
  tests/test_play.py: 3 new tests, fail on old runner / pass new. (2) JEWELS (gear.py + jewels.py): jewel_roll 0.5
  (was the stage roll, 0.9 at Uber), jewel_affixes mid 3->2, end 4->3. Measuring on /Phaph/ Uber: p9.py in the
  session scratchpad kyle/ (re-craft jewels + final_passives: does the Greatsword path to 24912 drop?). (3) UPGRADE
  FROM KYLE'S CHARACTER: scratchpad kyle/upgrade.py (his gear kept; Stormblast supports + tree swaps, same points)
  -> kyle/upgrade_mapping.json. Suite running ~/xb/suite1213e_latest.log. THEN: ENGINE_VERSION bump, commit, deploy
  when green + idle, rebuild /Phaph/, re-check saved guides with Mana Burst / Herald of Blood / Gouge.
  ~16:40 UTC 12-13: KYLE'S PoB CODE (his real character; decoded XML in the session scratchpad kyle/kyle.xml, NOT in
  git: his gear): Gemling Legionnaire lvl 68, Stormblast (EA II, Conc Area, Rapid Attacks I, Electrocute), Herald of
  Thunder, Mortar Cannon + Oil Grenade, Virtuous Barrier, Shard Scavenger; 2 jewel sockets 23788 + 54127 (both
  bottom right, both also in /Phaph/). PoB (img14, bossing config, main group set to Stormblast): Stormblast 2,934,
  Full 4,242 (Oil Grenade 31%), life 1,368, EHP 2,511; Spirit 1 / unreserved -68 (PoB import lacks quest spirit? not
  checked). /Phaph/ 42850e82 same PoB: Early (lvl 72) Full 65,913 but Stormblast only 14.8% of it: Herald of Blood
  17.6%, Oil Grenade 15%, Mana Flare (Attack) listed 3x (32% together: DOUBLE COUNT? not checked), Full Culling 10%,
  Flesh Chunks 9.7%. Uber: Stormblast 37%, Flesh Chunks 26%, Oil Grenade 26%, Culling 10%. TODO: check Mana Flare x3,
  Herald of Blood / Flesh Chunks on a single boss, culling as DPS; jewel realism (same perfect jewel in all 7
  sockets) + the 24912 path (Greatsword, 2x Two Handed MELEE Damage: dead for a crossbow, Kyle right).
  ~14:45 UTC 12-13: swap14 done 14:23 (prov10b + prov10c on img14 = 13.4). prov10c (1 job at a time): Duplicity
  92011a0f running, then Dagger Stab 6cf4213f, then the Duelist generate 63606c38 (queued; classes.py waits on it).
  prov10b: 5 Bonestorm Wand rebuilds, then /Phaph/ rebuild 53429f86 (13.4; its Uber has no triggers, so little change
  expected). Cobra Lash Assassin imported (boss 1,516,303). Memory 4 GB free: nothing else heavy. PoB dev still
  868135ae (no new commits since 12-12 23:20 UTC). Plasma Blast in PoB 1.0 data: channelTimeMultiplier forced to 1,
  channel_end_duration 35% of use time, no charge-time stat: still needs Kyle's tooltip.
  prov10c queue NOT reordered (it is the app thread pool: only a restart reorders it, losing Duplicity's progress).
  Keepalive quiet until 16:05 UTC (Duplicity done ~16:00, guess).
  ~14:20 UTC 12-13: LINEAGE-WARNING BUG (8923cba, engine 2026-12-13.4, NOT live yet). Bonestorm Wand rebuilds on 13.3
  STILL had 0 Uber supports when the Uber had 2 trigger setups (Infernalist fa5d313b, Smith of Kitava 55bb047e,
  Warbringer d4f8c8da; 1-trigger guides fine). Cause: Cast on Critical + Cast on Elemental Ailment share a support
  search cache (task 69), so both carried Atalui's Bloodletting; PoB's lineageSupportGemLimitWarning then vetoed every
  Bonestorm combo (optimize vetoed ANY warning). Fix: optimize.new_warning (veto only warnings the combo adds; a lineage
  gem already over stays out) + triggers.best_triggers excludes lineage gems an earlier setup holds. On the saved
  Infernalist Uber: 0 -> 5 supports, 535,712 -> 1,445,959 total DPS (x2.70). tests/test_support_warnings.py (4 pass).
  ALSO: provisional import crashed on a stopped builder (prov10) -> nothing imported 12:40-14:00; now skips it.
  Bonestorm Infernalist Wand fa5d313b got imported anyway (boss 849,432, 0 supports): rebuilt by swap14.
  Suite ~/xb/suite1213d_latest.log -> ~/xb/deploy_1213_4.sh (deploys when green + live idle) -> ~/p10b/swap14.sh
  (prov10b + prov10c recreated on prov10img14 at once, queues resubmitted by ~/p10b/resubmit14.py, the 3 Bonestorm
  guides rebuilt, classes.py resumed; log ~/p10b/swap14.log). prov10 stays stopped.
  ~12:40 UTC 12-13: HOST OUT OF MEMORY (338 MB free; 3 guides at once = prov10c 8.5 + prov10 7.4 + prov10b 6.2 GB).
  Shadow guides Duplicity (8962a1ca) + Dagger Stab (803a969f) failed "PoB process exited" (prov10c cgroup OOM).
  prov10 STOPPED (docker stop; lowest value: Bloodmoon Warbringer / Smith / Stormweaver off-class rows + Shockburst
  Shards Deadeye). RESTART it only when prov10c's class list is done (or prov10b's queue is empty): docker start
  prov10 && python3 ~/p10b/resubmit.py (resubmits its failed jobs). Max 2 guide builders at once on this 23 GB box.
  Shadow guides resubmitted on prov10c: Duplicity d68344d2, Dagger Stab 97916516 (queued after Cobra Lash 9b014a70,
  running, and the Duelist generate 2b3d784f).
  ~11:35 UTC 12-13: prov10c had 4 more OOM kills 10:42-10:48 UTC in the Duplicity guide (8962a1ca; guides run several
  PoBs at once: prov10 / prov10b have 14g / 12g); job survived, still running. Cap raised to 11g live (docker update).
  RULE for builders: >= 11g for guides; the host guard pauses prov10 when memory runs low.
  ~10:35 UTC 12-13: SHADOW search done (34ee2a43): Uber check Duplicity Assassin boss 3,004,110 / clear 1,707,103,
  Duplicity Infiltrator 2,374,832, Dagger Stab Assassin 1,587,226 (search ranks 1-3). Guides: Duplicity, Dagger Stab,
  Cobra Lash (all Assassin). No OOM kill since the 9g raise, but prov10c sat at 8.78/9 GB (GENERATE_WORKERS default 8
  PoBs x ~1.1 GB on 3 cpus): recreated with GENERATE_WORKERS=3, 8g (the 3 Shadow guides resubmitted: 8962a1ca,
  803a969f, 9b014a70; Duelist generate restarted 2b3d784f). Host had 2 GB free before.
  ~09:40 UTC 12-13: prov10c's Shadow generate (34ee2a43) hit its 7g cap in the endgame check (3 Uber builds at once;
  3 luajit OOM kills 09:2x UTC): raised to 9g live (docker update). Round 2 best: Duplicity Assassin 466,852, Dagger
  Stab Infiltrator 384,141, Cobra Lash Assassin 344,332 (search scores). Shockburst Shards Deadeye failed on prov10
  "PoB process exited" (prov10 not in the OOM log; cause not found): resubmitted on prov10.
  ~08:35 UTC 12-13: swap13b done 07:50 (prov10 + prov10b on img13; Galvanic Rounds Deadeye imported, boss 630,932).
  /top-builds BY CLASS: Shadow 0, Duelist 0, Warrior 0, Huntress 0, Ranger 1, Sorceress 2: every guide we had for them is
  a Lodestone off-class row (wand / staff / crossbow), and the per-class lists use the class-weapon rule. PoB dev
  868135ae HAS the 1.0 class skills now (dagger/claw 39 attack skills incl. Blade Vortex, Viper Strike, Shadow Assault;
  sword 53 incl. Eviscerate, Rending Dash). NEW third builder prov10c (img13, port 8005, 3 cpus, 7g, JOB_WORKERS=1;
  provisional.BUILDERS has it): ~/p10c/classes.py (log ~/p10c/classes.log, resumable state ~/p10c/state.json) runs a
  Whetstone generate per class (class locked = class-weapon rule; ENDGAME_DECIDER=1) for Shadow, Duelist, Warrior,
  Huntress, Ranger, Sorceress, then queues full guides for the top 3 different skills (source "Whetstone class build
  (provisional)"); prov_sync imports them. Shadow generate 34ee2a43 started 08:32 UTC. Time guess (not measured):
  ~1 h search + ~1 h per guide on 3 cpus -> ~4 h per class. Shadow / Duelist ascendancy lines still only partly parsed
  by PoB (underrated). Re-run tools/top_builds.py when they land (prov_sync does).
  ~07:55 UTC 12-13: prov10b sat idle (one-job builder) while prov10 had 12 queued on 2 cpus: 6 moved to prov10b (engine
  13.3). swap13.sh's "0 running" wait could never fire (the pool starts the next queued job at once): replaced by
  ~/p10b/swap13b.sh (waits for prov10's running job d13884ed Galvanic Rounds Deadeye, imports, then prov10 onto img13 +
  resubmit.py; moved builds have builder prov10b so they aren't resubmitted twice). 0-SUPPORT UBERS: 4 of 56 imported
  1.0 guides (Bonestorm Wand Infernalist 73c7685d, Oracle 1135d2b4, Shaman c90cdd8a, Titan 4c20eeb8; all Lodestone
  handoffs of PC factory rows) had 0 supports at Uber: the saved code has 10 skill groups vs PoB 1.0's 9 slots = the
  12.10 skill-slot bug (rows built before the fix). Rebuilt from scratch on prov10b (queued behind the 6; old guides stay
  listed until done). handoff.unusable() now refuses 0-support stages (handoff send + provisional local_guides build
  those from scratch; test passes). PC factory files still hold such rows (pc1b: 3): never hand them off as-is.
  ~06:35 UTC 12-13: /Phaph/ 42850e82 DONE (13.3, 96 min) + imported by prov_sync: Uber boss 273,413 -> 287,678, EHP
  13,610 (same); Mid boss 127,034; Marked for Death now taken. Uber STILL has the Greatsword path to socket 24912. Measured
  on the new tree: path out + 4 points re-spent = -1.08% boss score, EHP +4.6% -> now a fair damage pick (it was
  +2.07% the other way before Marked for Death). Tree page tooltip now says "On the path to X (n): taken to reach it,
  not for itself" (c108d3a, live on Pages). prov10 still finishing e66e0c11 on img12; swap13.sh waits for it.
  ~05:05 UTC 12-13: 13.3 LIVE 04:52 UTC (suite 318 passed / 3 skipped). prov10b on prov10img13: /Phaph/ rebuild
  42850e82 running (started 04:53; check the Uber tree no longer has the Greatsword path, then import). prov10 still
  on img12 finishing e66e0c11; swap13.sh moves it + resubmits after. (Old TODO "JobStore key should include the PoB
  commit" is already true: app.py version = pob_version@pob_commit+ENGINE_VERSION.)
  ~03:55 UTC 12-13: 13.2 LIVE 03:21 UTC (PoB dev 868135ae; suite 317 passed / 3 skipped). FIX for the Greatsword
  path = engine 2026-12-13.3 (4363bed): ascendancy.final_passives runs the tree's swap phase once more after the
  final gear + jewels (focus config, kept only if better(); jewels in sockets that went are dropped; steps re-ordered).
  On saved /Phaph/ Uber: +3.5% boss score, EHP 10,770 -> 11,265, 2 swaps, 202 s (adds ~3 min per non-light stage,
  estimate ~10 min a guide). Test test_final_passives_swap_out_a_worthless_socket passed (205 s). Full suite
  ~/xb/suite1213c_latest.log -> ~/xb/deploy_1213_3.sh deploys when green + idle -> ~/p10b/swap13.sh: latest tagged
  prov10img13, prov10b recreated + /Phaph/ rebuilt (force), prov10 moved once its running job ends + queue resubmitted.
  ~03:15 UTC 12-13: KYLE: "my build has greatsword nodes on the passive tree, makes no sense" (cdd1ff78; same path on
  dee23cfe Uber). They are the path to Jewel Socket 24912 (socket + Greatsword + 2x Two Handed Damage = 4 points; the
  2 Intelligence nodes before it are shared trunk). MEASURED on dee23cfe Uber (bossing score, prov10b, scratch handler
  dbg_dealloc): jewel out -7.24%; socket path out and the 4 points re-spent greedily (Marked for Death 1 pt 5.26%/pt,
  Enduring Deflection, Repeating Explosives) = +2.07% boss score and EHP 10,770 -> 11,265 vs the saved tree. So the
  socket was a small mistake on the finished build. Likely cause (NOT checked): the tree is picked before the final
  gear / jewels and the swap phase did not revisit it. TODO: a last tree swap pass after the final gear (or re-run
  the swap phase at the end of each stage) + a test; then rebuild /Phaph/.
  ~02:45 UTC 12-13: PoB BUMP TO DEV 868135ae (23:15 UTC 12-12; still no 1.0 release, newest v0.25.0) = engine 2026-12-13.2
  (b24ce51; also carries the fit_spirit note fix 2c3e928). 8 PoB commits: Abyssal Lich nodes added to the 1.0 tree,
  granted skills restored on unique shields, Darkness renamed Nightguard (config/defence; we reference neither), a
  breakdown crash fix, trap crafting, trade categories, import warnings. Image poe2-optimizer:pob868; suite
  ~/xb/suite1213b_pob868.log running; ~/xb/deploy_1213_2.sh deploys when green + live idle (rollback image
  poe2-optimizer:pre-868). After live: move prov10 / prov10b to the new PoB, rebuild the 3 Lich guides + /Phaph/.
  ~02:30 UTC 12-13: 13.1 LIVE 01:28 UTC (suite 316 passed / 4 skipped; /health checked). (The "~01:50" entry below was
  really ~00:50 UTC.) /Phaph/ dee23cfe DONE + imported (12.11): boss 273,413, clear 821,680, Uber EHP 13,610 (life
  2,266; Mid 34,461). Checked: Kyle's own Herald of Thunder (group 2) is ON; the "Herald ... turned off" notes are The
  Coming Calamity's (Heroic Armour) granted copies + duplicates. Calamity vs the Mid rare body on the saved Uber: bossing
  score 168,168 vs 125,949 (rare leaves cold res 46%), mapping Full DPS 141,664 vs 195,947: a legit bossing pick, not a
  bug. Uber's low EHP = bossing trade (ES/evasion bases lose Mid's armour-applies-to-elemental); not changed. Fix
  (text only, not deployed, no bump): fit_spirit names item copies "X granted by <unique>". prov10 on img12 since
  01:10 UTC with the queue resubmitted (swap11 done).
  ~01:50 UTC 12-13: 12.11 LIVE (suite 315 passed / 4 skipped, deployed ~00:15). ELEMENTAL DISCHARGE ZEROED (66578cf,
  engine 2026-12-13.1, NOT live yet): PoB 1.0 adds its flat fire+cold+lightning with no ailment condition and fires it
  every hit (1 s cooldown only at level 1, in PoB AND the game files / poe2db "(1.00-0) s"; Discharge runs at the
  spell's level, 31 on Candlemaker); in game it needs an ignite / shock / freeze to consume and the supported spell
  never applies them (Candlemaker's build: chill only). Saved 1.0 guides re-priced (old vs new runner, Full DPS):
  Candlemaker Uber 1,337,142 -> 680,803; Bloodmoon 7 Uber stages -36..-49%, Mid -32..-50%; all 22 Bonestorm guides
  that carry it: 0% (PoB never fires it from Bonestorm). Factory files: Candlemaker Infernalist row (boss 1,940,001)
  and the Bloodmoon rows over; Bonestorm rows fine. /top-builds caveat (Candlemaker ~54% vs saved, Bloodmoon up to
  ~50%) for guides < 13.1. Test fails old / passes new. Suite ~/xb/suite1213a_latest.log -> ~/xb/deploy_1213_1.sh
  (log ~/xb/deploy_1213_1.log). prov10img12 = img5 + 13.1; swap11.sh (restarted, pid 1821650) now puts prov10 on
  img12 when /Phaph/ dee23cfe (running on prov10b, img11 = 12.11; Stormblast is an attack, ED can't support it) is done.
  After deploy: run tools/top_builds.py (export + build) + push. Not modelled: another skill's ailments feeding it.
  ~23:45 UTC 12-12: 12.10 LIVE 23:15 (suite 313 passed / 4 skipped). Engine 2026-12-12.11 (45873a8): Runeforged Blades
  + Battershout triggered explosions zeroed, Exploit Weakness's 40% (consume Fully Broken) removed: all only act by
  consuming Fully Broken armour, the skill can't break it; PoB priced them every hit (Runeforged +305% screen on /Phaph/).
  Tests fail old / pass new. No saved 1.0 guide uses any of the three. Suite ~/xb/suite1212j_latest.log ->
  ~/xb/deploy_1212_11.sh. /Phaph/ rebuild 34f3da48 (12.10, acts done) STOPPED; new one dee23cfe on prov10b = img11;
  ~/p10b/swap11.sh replaces swap10 (prov10 on img11 + queue when /Phaph/ is done).
  ~23:00 UTC 12-12: SKILL-SLOT BUG (6316656 + ae76f79, engine 2026-12-12.10; suite ~/xb/suite1212i_latest.log ->
  ~/xb/deploy_1212_10.sh). Kyle's new /Phaph/ guide bb6ec3ef (done 22:05, imported) had NO supports at Early / Mid /
  Uber, EHP 14,179 (life 2,266), boss 115,996. Cause: PoB 1.0 "gemGroupCountWarning: 9 13" (SkillSlots 9; 13 groups:
  our 8 asked-for skills + engine's Virtuous Barrier, Freezing / Sniper's Mark, Herald of Ash, Dreamer's Path). The
  warning was there before any support, and optimise_supports vetoes any warning -> every combo rejected. Fix: runner
  warnings() skips gemGroupCountWarning; skill_slots + set_group_enabled handlers (count = PoB's own: 13 on bb6ec3ef);
  guide.fit_skill_slots after fit_spirit (dups first, then least damage x EHP^0.25; keeps main/clear/boss/asked-for,
  note in the guide). On bb6ec3ef Uber: 3 switched off, supports Elemental Armament II, Elemental Focus, Gouge,
  Immolate, Runeforged Blades -> Full DPS 99,010 -> 649,098 (one step only, not a rebuilt guide; Runeforged Blades
  screened +305%: NOT CHECKED, may be another PoB over-count). Also 2026-12-12.10 sorts BEFORE .9 as text:
  top_builds now compares (day, n) like provisional._ev (routines scripts not checked for version compares).
  Scan of done guides since 12-12: only bb6ec3ef had 0 supports in all endgame stages; Bonestorm Shaman c90cdd8a,
  Oracle 1135d2b4, Titan 4c20eeb8 (12.4, live DB) have 0 at Uber only: NOT CHECKED.
  /Phaph/ rebuild 34f3da48 on prov10b = prov10img10 (3 cpus). prov10 stopped again (Rapid Shot was ~25 min in);
  ~/p10b/swap10.sh restarts it on img10 + resubmit.py (now skips Plasma Blast) when /Phaph/ is done.
  KYLE TREE QUESTION (greatsword nodes, cdd1ff78 Uber): "Two Handed Damage ... with Two Handed Weapons" (5) + Overwhelm
  DO apply to crossbows; Greatsword notable, 2x 2H-melee damage, 2x 2H AoE, Melee Stun, Press the Advantage are
  0-value path nodes to 2 Jewel Sockets. Test (scratch dealloc handler): drop both branches 61,107 -> 56,251 Full DPS;
  re-spend the 9 points with optimise_tree: 62,618 (+2.5%) and EHP 88,079 -> 204,574 (refine also moved other nodes,
  so not all of that is the jewel branches). OPEN: the tree optimiser may overvalue jewel sockets behind dead paths
  (proxy jewel); check on the new guide's tree.
  ~20:40 UTC 12-12: /Phaph/ CHANGED (Kyle): "a more optimized version of" BigDaddy's [1.0] Mercenary Xbow (Mobalytics
  bigdaddys-auto-shock-witchhunter, Act 4-6 variant; Kyle saved the HTML: Mobalytics 403s scripts), but GEMLING
  LEGIONNAIRE, not Witchhunter. Spec (provisional key "Stormblast Bolts | Gemling Legionnaire | Crossbow"): Stormblast
  main, Galvanic clear, with Herald of Thunder / Voltaic Mark / Emergency Reload, helper_groups [Projected Mirage +
  Explosive Shot] (Mirage Archer's 1.0 name, MetaMirageArcherPlayer), [Mortar Cannon + Oil Grenade + Potent Exposure],
  [Mana Remnants + Harmonic Remnants II]. NEW spec key helper_groups (270b9e5: guide.py adds them as given, kit_out
  skips them; app.py validates, <= 3 groups of 1-4 gems). Job bb6ec3ef on prov10b = prov10img9 (img8 + helper_groups,
  3 cpus), past setup OK. prov10 STOPPED for it; ~/p10b/swap9.sh restarts prov10 on img9 + resubmit.py when it is done.
  Page shows the source line + helper groups (PAGE_VERSION 12-12.3). Guide's Early Maps variant differs (no Mortar
  Cannon; Eternal Rage, Wind Dancer, Sorcery Ward; Leopold's Applause, Darkness Enthroned): not used, Kyle linked Act 4-6.
  Not modelled: detonation timing (Mirage / Galvanic beams detonating Stormblast); helpers add buffs/debuffs only, no
  own DPS.
  ~21:00 UTC 12-12: ENGINE 2026-12-12.9 (c8494bf, NOT live yet: suite ~/xb/suite1212h_latest.log -> ~/xb/deploy_1212_9.sh
  when green + live idle; the 12.8 suite/deploy were stopped unrun, 12.8 never went live). Kyle sent the Dismember I
  tooltip ("Trigger Flesh Chunks when they Dismember a target"; keyword text not in the shot). Game files (pc-preload
  v1_0 gems.json): Dismember = killing blow (killing_blows_will_slice_enemies on Eviscerate / Rending Dash / Tear Through
  Reality only; support_gain_X_frenzy_charges_on_dismembering_killing_blow); no tree / unique grants it. ZEROED Flesh
  Chunks from Dismember + the on-kill gem (Gouge's, on Bleeding, kept). ALSO ZEROED every CrossbowAmmoSkill ("Load X" =
  the reload; PoB priced it as a second attack in Full DPS; fire skill's own DPS unchanged, checked: Stormblast 48,185
  both ways; Hailstorm / Requiem have separate fire skills). Tests: dismember + crossbow load fail old / pass new.
  Saved 1.0 guides, 12.6 runner -> 12.9 (Full DPS, PoB 76a451c4): Stormblast Gemling 687,959 -> 61,107 (-91%), Flame
  Breath -83%, Flicker -46%, Slam -35%, Plasma Infiltrator -12%, Galvanic Deadeye -10%, Candlemaker -10%, Rapid Shot -8%;
  47 others < 2%. Caveats updated (bb774ca -> this). /Phaph/ 12.7 rebuild e27bd431 KILLED (prov10b recreated on
  prov10img8 = engine 12.9); new /Phaph/ job d0b5fe6c. ~/p10b/swap8.sh (replaced swap7) then puts prov10 on img8 +
  queue + 6 rebuilds (log ~/p10b/swap8.log; its log line / commit message say img7 / 12.8: stale text, image is img8).
  Left in /Phaph/ after 12.9: Stormblast 79%, Mana Flare (Attack) 17% (not checked).
  ~20:10 UTC 12-12: FULL DPS SOURCE AUDIT of the 55 saved 1.0 guides (fixed runner, live image): side sources by max
  share: Elemental Discharge 49% (7 guides: 6 Bloodmoon + Candlemaker's Incinerate 44%), Flesh Chunks 47% (/Phaph/),
  Deadly Resolve 24% (3), Ice Fragments 22% (19 = Bloodmoon's own fragments: fine), Full Culling 17%, rest <= 6%.
  DEADLY RESOLVE ZEROED (5508941, engine 2026-12-12.8): spends a stage "when a target Hits you" (not kept up, like
  Gale Force); test fails on old runner, passes on new. With 12.7+12.8: Supercharged Slam Ritualist 1,542,794 ->
  1,006,738 (-35%), Flame Breath Invoker 208,965 -> 35,371 (-83%), Candlemaker's Incinerate Infernalist 1,490,644 ->
  1,337,142 (-10%). Caveats now carry a per-guide fix version (/Phaph/'s 12.7 rebuild shows no caveat).
  OPEN, not changed: Elemental Discharge consumes an elemental ailment on hit; PoB's rate vs how often the ailment is
  re-applied not checked (Candlemaker's 44% is the one non-Bloodmoon guide it matters for). Lower risk: the triggered
  skill has cooldown 1 s / 1 stored use in PoB data (<= 1 per s); the supported skill never ignites/shocks/freezes itself.
  Flesh Chunks: Kyle question.
  RUNNING: suite ~/xb/suite1212g_latest.log -> ~/xb/deploy_1212_8.sh deploys 12.8 when green + live idle (its last
  line curls the public /health = HTML; check localhost:8000/health). ~/p10b/swap7.sh (replaced swap6b) waits on
  /Phaph/ e27bd431, then prov10 AND prov10b onto prov10img7 (12.8), queue + Flicker / Flame Breath / Slam /
  Candlemaker rebuilds (log ~/p10b/swap7.log).
  ~19:30 UTC 12-12: LIVE as engine 2026-12-12.7 (19:17 UTC; suite latest on 99a46a0 309 passed / 4 skipped; /health
  checked locally: PoB 76a451c4). Factory check: 0 of 70 built factory rows (pc1 29, pc1b 26, pc2b 15) have Armour
  Explosion / Implosion in their Uber stage, so the Lodestone factory lists are not affected (pc2's round-2 file never
  reached GitHub). /Phaph/ rebuild e27bd431 on prov10b still running (52 min at 19:30); swap6b waits on it.
  ~19:00 UTC 12-12: ARMOUR EXPLOSION / IMPLOSION FIX (99a46a0, engine 2026-12-12.7; NOT live yet, suite
  ~/xb/suite1212f_latest.log running -> deploy when green + live idle). Found via /Phaph/: new guide cdd1ff78 boss 615,440
  vs 252,166, but Stormblast itself only +17%: 70% of Full DPS = two "Implosion" rows (Armour Implosion, 1.0 support:
  fires on hits vs a FULLY broken enemy, consumes the break, supported skill can't break armour) priced every hit.
  Also PoB 1.0 renamed ArmourExplosionPlayer -> TriggeredArmourExplosionPlayer, so our 12-10 zeroing matched nothing on
  1.0 data (and test_armour_explosion checked "Armour Explosion" while the source is "Fiery Explosion": vacuous; fixed
  + Implosion test; both fail on the old runner). Saved 1.0 guides with these supports, Full DPS old -> fixed runner
  (PoB 76a451c4): /Phaph/ Stormblast -72% (687,959 -> 194,539), Flame Breath Invoker -49%, Flicker Gemling -46%,
  Supercharged Slam Ritualist -14%, Plasma Infiltrator -10%; Rapid Shot, Galvanic, Plasma Assassin 0%. /top-builds +
  /Phaph/ show "About N% too high" caveats until rebuilt (top_builds.ARMOUR_TRIGGER_OVERRATED, bb774ca). Audit: every
  skill id / SkillType / stat id / parseModCache line in runner.lua exists in 1.0 data except that one.
  OPEN, not changed: Dismember I's Flesh Chunks (92,085 = 47% of the fixed /Phaph/ Full DPS) fire on "targets they
  Dismember" (support_%_chance_trigger_flesh_chunks_on_slice): when a hit dismembers is not known; may be overrated too.
  Factory searches / Lodestone finalists made before 12.7 may have ranked skills on the fake damage (not re-checked).
  BUILDERS: prov10img6 (img5 + 99a46a0). prov10b recreated on it, /Phaph/ rebuild e27bd431 (force; provisional.submit
  got force=). prov10 STOPPED (its Shockburst run was on the bug); ~/p10b/swap6b.sh recreates it on img6 when /Phaph/ is
  done + live idle, resubmits its queue + Flicker / Flame Breath / Supercharged Slam rebuilds (log ~/p10b/swap6b.log).
  pob10 tag = PoB dev 3a815eba now (watcher: suite green, staged; one fix, Abyssal Lich nodes).
  ~17:50 UTC 12-12: JobStore cache key now includes the PoB commit (api/app.py pob_commit(); version
  "<pob_version>@<POB_COMMIT>+<engine>"), so a new PoB dev build never returns old results. Not deployed (next
  deploy). Watcher pipeline dev_3a815eba (PoB dev 17:11 UTC, one commit: "Fix Abyssal Lich nodes missing") running
  its suite (staged only). restart_prov10.sh still waits on /Phaph/ cdd1ff78 (4 act stages done at 65 min).
  ~17:35 UTC 12-12: HOST MEMORY: <1 GB free (live smoke /generate 6.1 GB + prov10b 8.5 GB + prov10 7.2 GB PAUSED by
  guard.sh: pausing keeps the memory, so the guard can't free any). prov10 STOPPED (docker stop) -> 7 GB free.
  ~/p10b/restart_prov10.sh starts it once /Phaph/ (cdd1ff78) is done and the live app is idle, then resubmits its queue
  (Shockburst, Stampede, Galvanic, 10 PC1 handoffs). RULE for now: ONE builder busy at a time beside the live app
  (2 guides ~15 GB + a live build 6+ GB > 23 GB). Kyle's tree question (Galvanic/Stormblast Gemling): Greatsword /
  2H-melee nodes are path to Jewel Sockets 24912 / 42961 (0 DPS each, checked by patch_node); stage chips work
  (checked headless). Offered: mark path nodes on the tree page, open on Act 1. Waiting for his answer.
  ~17:00 UTC 12-12: LIVE SITE ON PoB 1.0 DEV 76a451c4, engine 2026-12-12.6 (Kyle: "all the builds on the website
  should be using whatever the most accurate numbers are for the current state of the game"). setup.sh POB_REF pinned,
  old image tagged poe2-optimizer:pre-1.0 (rollback: tag it latest + compose up). Notice set to "PoB 1.0 code, not
  released yet, numbers may change". Smoke /generate 8b229144 (Gemling Galvanic crossbow) running on 1_0.
  Watcher still switches to the real PoB 1.0 release when it lands (gates). Each new PoB dev with real 1.0 fixes:
  consider moving live + builders (suite first).
  ~16:40 UTC 12-12: KYLE: PC2 has issues, PC1 is for playing -> EVERYTHING ON THE SERVER from now on. PoB has still
  NO 1.0 release (latest v0.25.0, 12-11 12:29 UTC; dev head 76a451c4 09:00 UTC, no commits since). Builders moved
  from PoB dev d6633d64 to 76a451c4 (~20 PoB fixes: Guard, triggers, 5 crashes, charged staff, Decay...) =
  prov10img5 (pob10 image + engine 12-12.5; that pair passed the full pob10 suite). Builder labels in provisional.py
  updated. Job cache keys only hold the engine version, so a new PoB returned old results: old done rows in prov10 /
  prov10b DBs renamed (-pre76a451c4). TODO: JobStore key should include the PoB commit (live too). Queue: prov10b
  /Phaph/ (cdd1ff78); prov10 Shockburst Shards, 10 PC1 handoffs, Stampede, Galvanic Rounds. Every other 1.0 guide is
  on d6633d64 / 591a6aab: rebuild on 76a451c4 by priority (~2 guides/h on the server, estimate).
  ~16:15 UTC 12-12: BOTH PCs OFFLINE (ListAgents 16:05). PC1 stopped at 24 of 34 guides (last push 13:56 UTC): the 10
  missing (Gemling/Titan/Stormweaver/Warbringer/Smith Bloodmoon, Warbringer/Smith/Stormweaver/Chronomancer/Disciple
  Bonestorm) TAKEN OVER on prov10 via /guides/handoff with the factory's Uber stage (~/p10b/takeover_pc1.py), queued
  after Stampede + Shockburst Shards. PC2 round-2 factory: no push since its 14:24 merge, state unknown (offline).
  Galvanic Rounds Deadeye imported, boss 816,610. prov10b OOM-killed 2 PoBs during the /Phaph/ rebuild (~15:50); job
  kept going; cap raised 9g -> 12g by docker update (prov10 was at 1.4 GB; guard.sh still pauses prov10 < 1.2 GB).
  ~15:35 UTC 12-12: LIVE as engine 2026-12-12.5 (pob10 suite 308 passed / 4 skipped too; no live jobs at deploy;
  /health checked). prov10b moved to prov10img4; /Phaph/ (Stormblast Bolts Gemling, was engine 12-12.3, boss 252,166)
  rebuild job 064a6494 on prov10b, old guide stays until done (it finished at 9g last time, 86 min).
  ~15:10 UTC 12-12: suite latest on dde089b 311 passed / 1 skipped; pob10 suite running (~/xb/suite1212e_pob10.log)
  -> deploy 12-12.5 when it passes. Shockburst Shards Deadeye OOM'd at prov10b's 9g too (dmesg: prov10b memcg kills
  ~13:45): resubmitted on prov10 (14g), queue there: Galvanic Rounds (running), Stampede, Shockburst Shards. Server has
  23 GB: prov10 14 + prov10b 9 already fill it, so prov10b is NOT raised; give prov10b small jobs only (a guide runs 7
  stage PoBs at once, not configurable). NIGHTLY SWEEP had waited since 05:00 UTC behind prov10/prov10b (queue counts
  any non-phaph container as a scan): queue stopped; nightly_sweep.sh now skips while prov10/prov10b run (.bak-1212).
  ~14:40 UTC 12-12: PC2's 8 queue guides DONE 14:23 (none failed; folder now 19). FACTORY ROUND 2 SENT TO PC2:
  factory.py --exclude "Bloodmoon,Plasma Blast,Bonestorm" (97ef8ee) on 13 ascendancies (the 5 server ones + Huntress,
  Ranger-side, Mercenary, Monk ones from round 1's pc1 list) -> factory_1_0_r2_pc2.json, then local-guides into
  factory_guides_pc2 on its own. TODO: PC1 gets the other 13 (Master at Arms, Knight, Assassin, Infiltrator, Titan,
  Warbringer, Smith of Kitava, Stormweaver, Chronomancer, Disciple of Varashta, Acolyte of Chayula, Oracle, Shaman)
  -> factory_1_0_r2_pc1.json once its 34-guide run ends; add factory_guides_pc1 imports already happen.
  ~14:15 UTC 12-12: ENGINE 2026-12-12.5 (dde089b, NOT live): (1) gem names with characters PoB's paste pattern lacks
  (1.0 Future-Past, Ice-Tipped Arrows, Uul-Netol's Embrace) pasted like the comma djinns -> Stampede Invoker had died
  "no gems recognised: Future-Past" after 55 min; (2) import-files never replaces a guide with an older engine's:
  pc-own10's 12-11.6 Bloodmoon files (Blood Mage 12.6M etc.) were overwriting the fixed guides every sync, then PC2's
  folder put them back. Full suites running (~/xb/suite_1212e.sh -> ~/xb/suite1212e_{latest,pob10}.log); deploy
  2026-12-12.5 once both pass (includes 12-12.4 + e3e8f1e). prov10 now on prov10img4 (img3 + HEAD code, 14g): Galvanic
  Rounds (OOM'd at prov10b's 9g) + Stampede resubmitted there; prov10b running Shockburst Shards. PC2 queue 6 of 8 done
  at 13:54; PC1 had 24 guide files pushed by 14:00.
  ~12:45 UTC 12-12: PC2's 11 factory guides DONE 12:33 (none failed; prov_sync imports them). PC1 factories DONE
  (pc1 11 + pc1b 10 ascendancies, redo applied; 34 non-Plasma finalists): PC1 JOB SENT: local-guides both files
  --skip Plasma -> factory_guides_pc1 (not confirmed read; PC1 was idle). prov10 runs 35-65 min a guide (2 cpus), 15
  queued: 8 of them (Rapid Shot, Oil Barrage, WSF, Flicker, Bloodmoon MaA/Knight/Assassin/Infiltrator rebuilds on
  12-11.6 engine) SENT TO PC2 as engine/data/breaker/prov_queue_pc2.json -> factory_guides_pc2 (local-guides now
  builds full guides when a row has no stage, ce449a1). Galvanic Rounds + Shockburst Shards Deadeye moved to prov10b
  (was idle). prov10's in-memory queue still holds those 10 (no cancel endpoint): once Stampede finishes, restart
  prov10 (fails its queue) instead of letting it redo them; Plasma rebuilds are pointless while Plasma is off the list.
  ~11:30 UTC 12-12: PC1 restarted both factories with --redo Bloodmoon (11 + 10 ascendancies, redone rows landing).
  PC2 redo DONE ~11:03 (6ee0c0e): Bloodmoon after redo Infernalist 2.98M (still its #1), Blood Mage 3.00M (checked:
  moon 0.264 s < cast 0.27 s -> priced per cast, 3.7/s), Lich 1.36M, Deadeye = Pathfinder 485,157 exactly (different
  codes; not chased). Plasma Blast now leads 4 of PC2's 5 (flagged). PC2 JOB SENT: local-guides on
  factory_1_0_pc2b.json --skip Plasma, --workers 1 -> engine/data/breaker/factory_guides_pc2 on pc2-factory;
  prov_sync now imports factory_guides_pc2 / factory_guides_pc1 from those branches (backup .bak-1212c).
  prov10 OOM at 11g again (dmesg 10:29-10:31 UTC, ~8 luajit x 1.3-1.5 GB; Rapid Shot failed 3rd time): cap raised to 14g
  by docker update (no restart), Rapid Shot resubmitted (4dcb96f7).
  PoB 1.0 FIX e3e8f1e (NOT deployed; next deploy): GGG renamed channel_end_duration_as_%_of_attack_time -> _of_use_time;
  PoB maps only the old one, so Snipe / Gathering Storm / Perfect Strike lost their hit-time multiplier on 1.0
  (1.33 / 0.85 / 0.35). Mapped in runner. Plasma Blast's charge is NOT this (its preDamageFunc never reads it).
  Watcher dev_76a451c4 (PoB dev 10:5x UTC) running its suite; Plasma Blast unchanged in it.
- **12-11 18:40-19:00 UTC: PoB DEV HAS THE 1.0 EXPORT (d6633d64, 18:12 UTC; no release yet, latest v0.25.0).** Kyle
  18:40: "I just don't want to break anything" -> plan: live engine untouched until a release with the 1.0 data passes
  every gate (watcher); provisional guides on real 1.0 data meanwhile. Done: rel_v0.25.0b stopped (1.0 tree + 0.5
  gems, not worth switching); watcher's dev_d6633d64 pipeline running (preflight ok, 0 errors, 180 new skills; stages
  only); prov stopped (0.5 data), **prov10** (port 8003, image poe2-optimizer:prov10img = PoB d6633d64, 9g, 1 job)
  building 9 theory + 9 own10 rebuilds (old guide stays listed until its rebuild is done). Tree viewer bug (Kyle saw
  gaps, no ascendancy): PoB ships 1_0 as tree.lua only; tree.py converts it (3a1d.. commit, suite pending before
  deploy; live hot-fixed ~18:40 UTC by copying tree.json into the container — my commit message says "19:40 UTC",
  that was the Berlin clock); index/tree pages load the build's own tree version + cache-buster (PAGE 2026-12-11.4).
  Kyle confirmed fixed. Shockburst Rounds removed in 1.0 -> off /top-builds (REMOVED_1_0 in top_builds.py).
- **12-11 18:05 UTC: OUT OF MEMORY (my mistake).** prov (JOB_WORKERS=2, no memory cap; a guide runs 7 stage PoB
  processes at once) reached 16.8 of 23 GB, so 3 of the first 6 rel_v0.25.0 baselines died ("PoB process exited",
  "Broken pipe") and the first 4 theory guides failed the same way. The suite had passed (302 passed, 2 skipped,
  48:47). Fixes: stopped rel_v0.25.0 at 18:01 (before its gate) and restarted as **rel_v0.25.0b** with new
  REUSE_SUITE=<dir> in ~/routines/launch_pipeline.sh (reuses the suite only for the same PoB ref with no code change
  since; provisional.py excluded); it reached baselines 18:02. prov recreated: --memory 9g --cpus 2 JOB_WORKERS=1, same
  volume; all 10 theory guides resubmitted 18:04. PC1: 8 of 8 new-4 own10 guides imported and listed on /top-builds
  (live API check of /?b=c02afc82...: 7 stages, boss 13,110,406); step (c) asked 18:06, no reply yet.
- **12-11 15:20 UTC HANDOVER (Kyle at work, "take this over"; back for launch ~18:00+ UTC).** (1) PoB v0.25.0 RELEASED
  12:29 UTC (1.0 tree, still 0.5 gems): its pipeline waited on the dev_45fa3421 lock (baselines 12/15 after 6 h); dev run
  stopped 15:15 UTC, release run rel_v0.25.0 STARTED 15:20 UTC (switches live only if every gate passes). prov cut to 2
  cpus meanwhile (docker update --cpus 4 prov after). (2) 10 theory guides building on prov. (3) PC1: own10 WORKS
  (pc-preload 6769f5a: Assassin + Infiltrator generate both pick Viper Strike Dagger, search scores only); PC_TODO 11
  sent ~15:20 UTC: factory new 4 -> local guides -> branch pc-own10; prov_sync imports them every 10 min. PC2 offline.
- **12-11 14:35 UTC, KYLE: show every build made today, theory or not, each with a Whetstone guide page.** Built (8b05d87):
  tools/provisional.py + container `prov` (:8002, live image + PATCH_FILE 1_0.json, 704 changes, JOB_WORKERS 2, 4 cpus,
  own DB volume prov_jobs) builds the guides; finished jobs are copied into the live DB as game_patch '1_0_provisional'
  (guide page shows a provisional note); /top-builds 'theory' section is now '1.0 provisional builds' with links.
  Cron ~/routines/prov_sync.sh every 10 min (import + top_builds + push). 10 theory guides queued ~14:25 UTC.
  NEXT: own10 (PC1, PoB dev + exporter on 1.0 build 27312575) for real 1.0 builds incl. Shadow / Duelist: asked the PC
  worker for preflight + export size (to rebuild own10 on the server or build guides on the PC and import them).
  Kyle 13:40: PC worker should NOT run its next PC_TODO job unasked (it ran 9d on the new patch anyway).
- **12-11 12:15 UTC: RUNIC WARD + GLORY FOUND (task 83 side finding).** Live /top-builds #1 Skyfall Infernalist (15.5M boss,
  guide bd67dabf, pre-11-18) costs 899 Runic Ward a cast with 0 Ward and 0 Ward regen: PoB never checks a cost can be paid,
  so the build can't cast its skill. Also Ward-cost: Voltaic Barrier (108), Fragments of the Past, 21 more (list in
  tools/top_builds.py WARD_COST). Glory: PoB has NO Glory model (0 hits in Modules); Hammer of the Gods (20 Glory, 1 per
  Heavy Stun x monster power), Spear of Solaris, Walking Calamity, Starborn Onslaught, Apocalypse, Archon, Ancestral Cry
  are priced as spammed. Page fix LIVE 9ba3e1b (Skyfall + HotG rows off). Engine fix in the working tree (runner.lua
  wardLimit: uses/s <= Ward regen / max(Ward cost, Glory from Ward spent); 0 with no Ward; PoB gives Ward 5% base regen)
  + rotation handler (task 83); suites running (~/rot83/suite_*.log), deploy as 2026-12-11.6 when green.
  13:35 UTC: suites latest 304 passed, pobdev 304 passed; LIVE as engine 2026-12-11.6 (/health checked).
  NOTE: the engine change went to main by mistake in 6863d89 (message says 'NIGHT_TASKS: time'; a git commit -a),
  pushed BEFORE the suites finished. Not deployed. If a suite fails: fix forward on main.
  NOT DONE: a Glory rule for Heavy-Stun / freeze / hit Glory (needs the boss's monster power + stun rate: unknown).
  Leads affected (not rebuilt): leads.json Skyfall Infernalist 32.0M (task 34), Dagger deep Fragments Of The Past
  Invoker, Voltaic Barrier Invoker, finalists HotG Invoker / Smith / Titan.
- **12-11 12:05 UTC** (was written as 13:10: server clock is Berlin): 79 (a) done (data/shadow_duelist_1_0). dev_45fa3421 baselines still running (3 shards, ~4 h).
  PoB v0.25.0 tag not out yet (watcher holds dev runs on the release commit). Next: 83 design (rotations) while waiting.
- **12-11 08:30 UTC (Kyle asleep until 7 am MST = 14:00 UTC; full power OK to ~12-14).** Order: 82 handoff -> 81 factory
  (fires when PoB dev gets 1.0 GEMS: watcher now every 5 min, 'dev_new_gems' in ~/launch10/watch.json counts 6 1.0-only
  gems in PoB dev's Gems.lua, 0 at 9749e7f0; when > 0 a dev pipeline starts at once) -> 83 rotations. Shadow/Duelist
  search on pob10 running (~/s10/blind.log). PC1 heavy until 14:00 UTC (job 9d: PoB exporter on the 1.0 files, branch
  pc-preload); PC2 offline. Re-run tools/top_builds.py after every update (task 80 rule).
- **12-10 07:50 UTC: deepall (task 75) FINISHED 06:21 UTC**, all weapons in finalists_1_0_deep.json/.txt (22 builds).
  Top: Flameblast Gemling Staff 23.7M clear / 38.1M boss, Wand 20.6M / 37.1M, Bonestorm Infernalist Staff / Wand, Rapid
  Shot + Shockburst Deadeye Crossbow, Hammer of the Gods Invoker 1H Mace 7.0M, Oil Barrage MA Talisman 6.8M. Claw: no
  rows (known: no Claw-own skill). Swords/Axes/Flail: only the any-weapon attacks (built once, on Dagger).
  FOUND + FIXED (runner.lua, test_play.py): Voltaic Barrier's hidden chain-lightning beam (PoB name "") was 58% of the
  Dagger row's boss DPS; it fires only on projectiles shot through the wall (melee build: none). Now zeroed like Fiery
  Death. Row's boss without it ~461,660 (estimate, not rebuilt). Suites latest 292 passed, pobdev 292 passed;
  LIVE as engine 2026-12-10.1 (08:20 UTC, /health checked).
  09:30 UTC: audit of triggered sub-skills in saved builds' sources (data/breaker/*.json): Gale Force (Wind Dancer,
  fires only when you're hit) counted as steady DPS in 27 builds, up to 38% (Earthquake Titan, finalists_67: probe
  428,806 -> 222,089 without it). Zeroed like the Voltaic beam (runner.lua + test). Suites latest + pobdev 293 passed; LIVE as engine 2026-12-10.2.
  Left unchecked (need game-rate facts): Ice Fragments from Fragments of the Past (up to 63%, PoB rate not checked),
  Armour Explosion (on full armour break, up to 18%), Caltrops (enemy-triggered hazard, 17%), Magma Spray (18%).
  11:15 UTC Ice Fragments (Dagger deep #1 Fragments Of The Past Invoker, bossing): PoB rate 4.494/s (TotalDPS 932,169)
  vs Fragments' own 2.697 casts/s. Game data: 1 volcano allowed, 'ice_volcano_fires_projectiles_every_x_ms' 500 (= 2/s
  if attack speed doesn't scale it). If it doesn't, Ice Fragments is overrated ~2.2x. NOT CHANGED: whether the interval
  scales with attack speed is not known (4.494 / 2 = 2.25 looks like an attack-speed multiplier: a guess). Check on poe2db /
  wiki when a session has web access, or the 1.0 PoB. 11:25 web search: poe2db + Mobalytics both say 'every 0.5 seconds' for 8 s,
  nothing on attack-speed scaling (pages not opened, search summary only): still open.
  14:10 UTC CAUSE of PoB's rate FOUND (PoB source, latest + pobdev alike): no PoB file reads
  'ice_volcano_fires_projectiles_every_x_ms' (grep of SkillStatMap / Modules / Classes: 0 hits). Ice Fragments
  (FragmentsOfThePastFragmentPlayer, hidden, 2 projectiles) is just priced as an attack at the weapon's full speed: Fragments
  itself has attackSpeedMultiplier -40, and 2.697 / 0.6 = 4.495 = the 4.494/s. So PoB's rate is not tied to the volcano at all.
  In the game (game data, not tested): 1 volcano, a fire every 0.5 s, +2 fragments per eruption. If the interval doesn't scale
  with attack speed, PoB overrates the steady part ~2.2x; the eruption fragments on recast (2.697 casts/s x 2) are not counted by
  PoB at all, which could cancel some of it. NOT CHANGED: needs the 1.0 PoB / game rule before zeroing or re-rating.
  14:25 UTC Magma Spray (Magma Barrier, fires only on a shield block when fully imbued = being hit, like Gale Force):
  zeroed in runner.lua (MagmaSprayPlayer) + test_magma_spray_is_not_dps (failed before the fix: PoB listed it as a source).
  Suites latest 294 passed, pobdev 294 passed; LIVE as engine 2026-12-10.3 (14:40 UTC, /health checked).
  17:10 UTC Caltrops: NOT CHANGED. Seen in 1 saved build (finalists.json Glacial Lance Invoker, boss 212,400 = 17.2%).
  Web (poe2wiki / poe2db search summary, pages not opened): created at the end of a projectile's flight, land within
  3 m of the impact, set off when an enemy touches one (each once, max 20, 8 s). So a moving boss does set them off: no
  'being hit' condition. PoB's count (one per attack) is an upper bound, not a clear error. How often a boss walks into
  them: not known.
  15:45 UTC Armour Explosion: probe (Boneshatter + Armour Explosion Titan, test mace) PoB counts it on EVERY hit even
  with 0 armour break ('can' false): 38 of 263 Full DPS (14.5%). Game: only on a Full Break; Fully Broken ~12 s (our
  combo_scan reading), so <= ~1 per 12+ s on a boss. Zeroed (ArmourExplosionPlayer) + test_armour_explosion_is_not_dps.
  Suites latest 295 passed, pobdev 295 passed; LIVE as engine 2026-12-10.4 (/health checked).
  18:05 UTC effect of today's zeroings on saved 1.0 finalists (shares from the saved sources; estimates by subtraction,
  NOT rebuilt: a rebuild could pick other supports): deep Spear #2 Shield Wall Gemling had Magma Spray 18.1% clear / 8.4%
  boss -> ~1,499,000 clear / ~1,853,000 boss, i.e. no longer above normal's Fangs of Frost Invoker (1,528,923 clear): the
  12-09 'deep +20% on Spear #2' claim no longer holds for clear. Voltaic Barrier Invoker (Dagger) also loses Armour Explosion
  10.5-13.8% (and the beam already). Rest lose 0.5-9% (Gale Force), no order change. Re-check on the next finalists run.
  'dagger bleed build' FAIL (0% bleed on 0.23.1, 0.24.0 and pobdev alike): no dagger-own skill in the 0.x data (all 20
  dagger skills allow 11+ weapon types), so it can't pass until 1.0 data. Not an engine bug.
  base77 given 6 cpus at 11:00 UTC (4 of 15 prompts done in 3 h 10 min on 3 cpus).
  ALSO RUNNING: ~/base77/run.sh (container base77, pobdev, 3 cpus): task 77 baseline prompts -> ~/base77/prompts_pobdev.json;
  then `baseline.py compare data/baseline/prompts_0.23.1.json <that>` and copy both into data/baseline/.
- **12-10 00:40 UTC: deepall progress, partial results committed** (finalists_1_0_deep.json/.txt). Built: Bow, Crossbow,
  Quarterstaff, Wand (+ Spear, Staff from 12-09). Searched, builds pending: Sceptre, Talisman, One Hand Mace, Two Hand Mace;
  Claw searching; Dagger, both Swords, both Axes, Flail left. New: WAND #1 = Flameblast Gemling clear 20,616,897 / boss
  37,119,693 (96% ailments = its own ignite; a 'cooldown removed' skill, same risk as Staff), Bonestorm Infernalist 11,693,921 /
  7,526,903. Flag check on all 12 built rows: no row <50% own (ailments counted as own), no duplicates; 'cooldown removed'
  rows: Flameblast Staff + Wand only. Glacial Cascade Quarterstaff is best of 2 orders (one order missing: not looked into).
  Task 77's last items (baseline.py on pobdev, PoB trigger DPS on real builds) wait for free CPU = after deepall.
- **12-09 18:55 UTC: task 77 (next-PoB readiness) started**: PoB dev (12-09) re-keys item bases (our crafting broke; fixed in runner.lua) and models triggers itself (triggers.py took the 20% less twice; fixed). Both fixed + committed (suites: pobdev 290/1 fail -> fixed, latest 291 passed). deepall (task 75) still running. pc-dec8b (job 8, 0.24.0 rehearsal) merged.
- **12-09 10:40 UTC: task 75 (A) done (see task 75); PC work still PAUSED by Kyle.** 16:10 UTC: 75 (B) done: deep finalists better on Spear + Staff (Flameblast Gemling Staff #1, 38.1M boss, rests on the 'cooldown removed' reading); weapon_finalists deep by default. 16:25 UTC: RUNNING ~/ab75b/deepall.sh (container deepall, 6 cpus): deep finalists for every other weapon, resuming finalists_1_0_deep.json (saves per weapon; resumable if stopped), log ~/ab75b/deepall.log ('deepall exited' at the end). Guess ~20-30 h (~50 min search + ~2 h builds, 2 at a time, per weapon; not measured). Read each weapon as it lands; flag rows <50% own damage (ailments count as own) and any 'cooldown removed' skill.
- **12-09 ~00:50 UTC, Kyle: "make things accurate + optimise class build finding time". Live: engine 2026-12-09.1,
  page 2026-12-09.1 (18f862a, suite 289 passed).** Wait texts are measured ranges (generate 20-60 min, guide 5-35).
  Round 1 full support pass only for the class's own weapons; no-class-weapon requests relax at once. NOT measured yet:
  the real time saved on a class prompt. Next speedup idea: the generate "Endgame check" took ~30+ of 55 min on Ranger.
  ab75fin: Snap = Bonestorm and Plasma Blast = Rapid Shot both flagged, reserve rows building; then commit + report.
  01:30 UTC 12-09 (still running, 7 h): fin.log so far: Crossbow Rapid Shot Deadeye clear 10,678,553; Shockburst (8,180,701)
  AND Plasma Blast (7,242,037) both flagged = the Rapid Shot build. Staff Bonestorm Infernalist 14,627,210; Snap (12,405,920)
  AND Flameblast (10,411,092, boss 839,094) both flagged = the Bonestorm build: plan_build adds Bonestorm as the clear skill
  to other Staff Infernalist builds, so the reserve thread may never find a non-Bonestorm #2 (finding, not fixed). Wait for
  'fin exited' in ~/ab75/fin.log. PC job 8 (pc-dec8b) also still running (15/15 started both PoB versions), not merged.
  **~01:35 UTC 12-09, KYLE: PAUSE ALL PC WORK.** Sent to PC worker [901607] (stop job 8, push finished results, start
  nothing new). No reply seen yet. Send the PC nothing until Kyle says resume.
  03:10 UTC 12-09: fin.log adds APR (Crossbow) and Coiling Bolts (Staff): ALL reserve rows fold into #1. Cause: plan_build
  puts the #1 skill in as boss_skill (Bonestorm / Rapid Shot) on every lower row. FIX (tools only, 6 dedup tests pass):
  weapon_finalists.without_above plans row i from the ranking minus the picked skills above it (checked on ~/ab75 searches:
  Snap / Flameblast / Shockburst / Plasma Blast lose the borrowed boss skill). QUEUED: ~/ab75/fin2.sh (container ab75fin2,
  starts when ab75fin exits) -> data/breaker/finalists_1_0_noborrow.json, log ~/ab75/fin2.log. Read: Staff #2 (Snap or
  Flameblast alone) and Crossbow #2 as their own builds; then commit both .json files + reports, tick 75 (A).
  04:00 UTC: ab75fin stopped by me (last row Crossbow Ice Shards already borrowed Rapid Shot: known result); its 9 builds
  committed as finalists_1_0_reserve.json/.txt (every non-#1 row = the #1 build). ab75fin2 STARTED 04:01 UTC (~6-9 h: 2 searches
  ~1 h + 4 builds ~1-2 h each, 2 at a time). Note: Flameblast's MAP dps 15,545,166 > Bonestorm's 9,603,234 (dup check reads
  boss sources only; its boss skill was Bonestorm): the no-borrow run shows Flameblast alone.
- **12-08 ~22:10 UTC, Kyle: Lodestone visuals on the site, linked from home, indexable; main visual = the engine working live
  (server + PC: research, search, build, compare, tests, numbers).** Built, committed 6c8ed3f, NOT PUSHED (push deploys the page,
  which needs the API endpoint live first): /lodestone/live (api/app.py) fed by engine/tools/live_snapshot.py (cron every
  minute on the host -> docker cp /data/live.json; scrubs the owner's name / paths); 1.0 charts from
  api/static/lodestone/visuals.json (engine/tools/lodestone_visuals.py). Job labels: a launch script writes
  ~/server_jobs/<container>.json {label, kind: research|search|build|compare|test, log}; the page shows the log's progress lines.
  LIVE 21:50 UTC: engine 2026-12-08.2 + page pushed (fe7b4e3); checked on phaphofbuilding.com: live strip updating, 12 patch rows,
  7 theory cards, home link, no console errors, no robots meta. Was: full suite (288 passed + test_api 25 after the noindex test fix). When green: ENGINE_VERSION 2026-12-08.2, docker compose
  up -d --build app (restart wipes nothing: /data is a volume), curl /lodestone/live, THEN git push (page goes live), check
  https://phaphofbuilding.com/lodestone.html. ab75fin (task 75 check) runs beside it.
- **12-08 ~21:30 UTC:** Kyle started the PC (PC worker [901607]). Sent PC_TODO job 8 = PoB 0.24.0 rehearsal (released 12-08,
  still 0.5 data; no 1.0 PoB yet) -> branch pc-dec8b. Review + merge when done; switching live PoB is Kyle's call.
  Server: ~/ab75/fin.sh (task 75 (A) check, finalists_1_0_reserve.json) still running.
- **12-08 16:10 UTC: task 76 DONE.** Next most valuable: task 75's round-1 prefilter (it cut Twister AND the direct Flameblast
  Staff build, 13.1M clear > the ranking's Staff #2). Split: (1) list which skills round 1 cuts that a full build ranks top-3,
  from finalists_1_0 vs theories_1_0 (no runs); (2) A/B a wider single-weapon prefilter (top N per weapon-skill by a
  round-2-like score) on Spear + Staff, ranking vs full builds; (3) deploy only if rankings improve. Needs a session with spare usage.
  **(1) DONE 16:40 UTC 12-08 (no runs; finalists_1_0.json search lists vs full builds + theories):** two separate misses.
  (A) WASTED SECOND SLOT, the bigger one: in 9 of 16 weapons the search's #2 is the #1 build under another skill's name
  (its damage is the #1 skill or a helper: Snap [Bonestorm 100%] Staff, Shockburst [Rapid Shot 100%] Crossbow, Devour
  [Flame Breath 100%], Stampede [HotG 97%], Glacial Lance [Fangs 100%], Glacial Cascade [Flicker 100%], Ice Shot [RoA 100%],
  Unearth [Skyfall 89%], Voltaic Barrier [Ice Fragments 57%]). Search rows ('ranked') carry no damage sources, so
  weapon_finalists' dedupe by skill name can't see it. (B) ROUND-1 CUT: skills whose full build would rank top 3 on their
  weapon but never reached the search's top 2: Staff: Flameblast Infernalist 13.13M clear (#2 real, Snap row is Bonestorm),
  Comet Infernalist 9.63M (#3); Crossbow: Galvanic/Shockburst direct 9.61M (#2 real); Bow: Spiral Volley Deadeye 3.03M and
  Ice Shot Deadeye 2.83M (#2/#3 real, vs RoA Invoker 3.29M); Spear: Twister Gemling 2.53M (unpatched; #1). Not checked: how
  many of these (B) are only (A) (the real #2 might have been next in the search list: the file kept only the top 2).
  NEXT (2): cheapest fix first = (A): have the search report each row's own-skill share of full DPS (or the top source),
  and weapon_finalists skip rows whose damage is mostly another row's skill; then re-run Staff + Crossbow + Bow searches
  with --top 2 and check whether Flameblast / Galvanic / Spiral Volley appear. Only then the round-1 prefilter A/B.
  (2)(A) CODE DONE 35fed18 (not deployed): Candidate.top_source / own_share from dps_sources in round 2;
  weapon_finalists.pick_rows skips a row <50% own damage whose top source is already picked. Check running:
  ~/ab75/run.sh (container ab75, 6 cpus, patched) searches Staff, Crossbow, Bow -> ~/ab75/<weapon>.json (ranked rows with
  top_source / own_share), log ~/ab75/run.log. Read: does pick_rows give a real #2 (Flameblast? Comet?) and is own_share
  filled at all (dps_sources is empty without Full DPS: if None everywhere, the filter does nothing).
  17:30 Staff search (old code): own_share None in 0 of 38 -> fixed (use_full_dps before dps_sources, checked on one build).
  By hand, dropping Snap makes FLAMEBLAST the real Staff #2 (2.35M search score, 1.79M clear): for Flameblast the miss was
  (A), not the round-1 cut. Comet is not in Staff's top 10 skills. ODD: Snap alone (evaluate, mid stage, tree) = 218,682
  own 100%, but the search ranks Snap 2,548,592 (same digits as finalists_1_0): where the 10x comes from is not known.
  Re-run with full rows (supports, partner, sources) running: ~/ab75 again (Staff, Crossbow, Bow; started ~18:20 UTC).
  18:05 re-run: sources filled 38 of 38. Snap IS its own 2.5M build in the search (Snap 100%, cold supports); the Bonestorm
  in its full build came from plan_build adding Bonestorm as the clear skill. So the dup is only visible AFTER the full
  build: pick_rows' filter (kept, harmless) won't catch it. Fix 2 (tools only): weapon_finalists keeps 3 reserve rows per
  weapon (pick_rows top+3); duplicate_of() flags a finalist <50% own (incl. 'Best' ailments) whose top source is another
  picked skill, and builds the next reserve row in that thread. Report marks '= the X build'. 5 dedup tests pass.
  (My 218,682 Snap single test differs from the search's 2.5M: not looked into; the search number is the one that counts.)
  CHECK queued: ~/ab75/fin.sh waits for ab75 (Crossbow, Bow searches) then runs patched finalists Staff + Crossbow ->
  data/breaker/finalists_1_0_reserve.json, log ~/ab75/fin.log. Expect: Staff Snap flagged = Bonestorm -> Flameblast built
  (~13M clear in theories); Crossbow Shockburst flagged = Rapid Shot -> next row. Read it, commit .json + report .txt.
  generate.py's top_source/own_share + use_full_dps: not deployed (rides the next deploy after a full suite).
- **12-07 22:15 UTC (NOTES DAY, read first):** 1.0 notes expected ~23:00 UTC (3 pm Pacific, Kyle's guess) at
  https://pathofexile2.com/community/patch-notes . The server can't read it (JS-only page; forum 403, Reddit 403,
  poe2db no 1.0 page): Kyle messages "notes are out", then the PC worker (session "PC worker [ebc238]", started 12-07
  ~22:00 UTC, Chrome tools on) fetches the text in Chrome into the repo, then PATCH_1_0_PRECHECK.md "Notes day" plan.
  PC worker never answered the 12-07 readiness test (maybe held for Kyle's OK): fallback = Kyle pastes the notes.
  Keepalive fixed 12-07 (idle = screen text unchanged; tmux window_activity had blocked every nudge since 12-05 21:30 UTC).
  Before the notes: read the 12-05 Saturday sweep, write PC job 2 specs (task 75), harden the PC watcher.
- **12-08 ~03:05 UTC OFFICIAL NOTES LIVE (Kyle: 'deploy phase 2' = the notes-day plan):** https://pathofexile2.com/community/post/683, fetched on the server with headless Chromium (docker mcr.microsoft.com/playwright/python:v1.49.0-noble, ~/notesfetch/get.py; PC fetch cancelled). Saved + split (f13a7da): engine/data/patches/1_0_notes.md, notes_{gems,items,tree,other}.md. 3 writer agents started ~03:10 -> 1_0_{gems,items,tree}.json (told never to use tencent_draft_unused/). Writers: gems 206, items 212, tree 33 + server misc 4 (bleed 30% / 8 s, poison 4 s, ignite 5 s; new 'misc' patch kind 8722cd6). Checker fixes applied: Stars Answer large-star scale (PoB lists it twice), Fresh Clip I rename dropped, Blackfire fire dropped, 93 base attack-speed changes dropped (damage changed too, no numbers). MERGED 1_0.json: 375 changes, validate 375 of 375, 0 fail. New ascendancy screenshots transcribed: 1_0_new_ascendancies.md. GO sent to PC worker for the patched run (branch pc-dec7). NOTE for Kyle: 'The Interludes have been removed' (our 7 stages include Interludes).
- **12-08 07:05 UTC:** PC patched run (pc-dec7, has the official e196a72 1_0.json) going: leads 7 done, finalists 17 entries
  (last push 05:46 UTC); breaker_day + reveal_gems_1_0 (step 4) done on pc-dec7, not reviewed or merged yet. Server: notes-day
  step 2 = crit what-if ON TOP of 1_0.json (the notes' crit line is blanket, no nodes: 1_0.json leaves the tree's crit in,
  so the PC's patched numbers still have it). crit_tree_whatif.py takes PATCH_FILE / OUT now; container crit10 (2 cpus,
  ~/crit10/run.log -> crit_1_0_patched.json) -> commit as data/breaker/crit_tree_1_0_patched.json.
  07:45: PC FINDINGS item F fixed on main (a212294): Flameblast at cooldown 0 now does one blast per full channel
  (runner hitTimeMultiplier; unpatched identical; patched 439,977 -> 47,468 on the calibration build). PC worker [ebc238]
  asked to merge main after its run and re-run the Staff + Wand finalists rows (Flameblast #1 there). Not deployed.
  ~08:00: step 2 DONE: crit_tree_1_0_patched.json + summary in PATCH_1_0_PRECHECK.md 'Step 2 done' (Skyfall vs Comet
  1.96x -> 1.75x with tree crit gone; both Infernalists -80%+ from the patch). Next: review + merge pc-dec7 when the PC finishes.
  **08:05: NIGHT PLAN = task 76 (Kyle wants broken builds / 1.0 predictions by morning). Do 76 (a)-(c) in order.**
- **12-08 ~00:15 UTC, KYLE: do nothing with the Chinese (Tencent) notes; wait for GGG's official English notes.** The Tencent-based
  files are parked in engine/data/patches/tencent_draft_unused/ (do not use); PC worker told to cancel the patched run (job 2 may run).
  On official notes: redo the notes-day plan from scratch on them.
  ~00:45 12-08: Kyle says PC job 2 (calibration) is running. When the official notes arrive: message PC worker [ebc238] to stop
  job 2 after its current lead and push (resumable: finished leads are skipped on a re-run), then the notes run. Resume job 2 after.
- **12-07 23:30 UTC NOTES ARE IN (found by the server, not via Kyle):** poe2db.tw/us/Version_1.0.0 now has the full 1.0.0 notes,
  translated from the Tencent (China) notes (not GGG's English). Saved + split: engine/data/patches/1_0_notes.md, notes_{gems,items,tree,other}.md
  (9ac4ed5). Kyle pinged (asked: go on, or wait for GGG's English?). 3 writer agents started 23:30 (-> 1_0_gems/items/tree.json,
  not committed by them). Writers done ~23:45: 1_0_gems.json 127 entries (216 note lines not expressed), 1_0_items.json 102, 1_0_tree.json 45, each 0 fail; notes name NO crit nodes (blanket line only). notes_other read -> 1_0_other_not_expressed.txt. Checker done ~00:00 12-08 (6 finds + 2 gaps; applied: Infernalist's removed nodes Bringer of Flame / Grinning Immolation / Seething Body + Gore Spike / Inner Turmoil blanked, Pyromantic Pact -> 5% extra fire, Honed Instincts kept Attack Speed, Double Barrel II remove dropped, Stars Answer large-star reading, gaps listed). MERGED: engine/data/patches/1_0.json, 280 changes, validate 280 of 280, 0 fail. Dec 7 PC run sent to PC worker [ebc238]. Not checked: whether PoB parses the new unique / tree text (validate only confirms the swap); DPS effect of any line.
- 12-07 23:10 UTC: PC job 2 specs done (task 75 (a), calibration_75.json); job 2 sent to PC worker [ebc238] 23:20 (no reply yet;
  told to yield to the notes run). PC watcher hardened: ~/routines/pc_watch.sh, cron every 10 min, pings on any
  done/finished/failed/stopped wording in ~/pc_jobs/*.status or 75+ min quiet (quiet hours -> pending.txt; log ~/routines/pc_watch.log).
  First run sent 2 stale pings (job 1 done, 12-07 sweep finished) before its state existed.
  12-05 Saturday sweep read (24db008, 23 builds, one at a time, 05:40 12-05 -> 07:10 12-06): 23 of 23 finished, 0 errors,
  all 'slow' (42-105 min). New fails: Lich 'only 5 skills at endgame' (11-29: none), Shaman 'only 4' (11-29: 5); not looked into.
  Uber boss dps >= Mid boss in 23 of 23; Uber total < Mid total in 5 (Witchhunter, Gemling, Martial Artist, Invoker, Acolyte):
  the by-design boss trade. Mageblood at Uber in 20 of 23. Same skill as 11-29 in 19 (Earthquake -> Slam x3, -> Rapid Shot x1).
  Total build time 25.4 h, same as 11-29's 25.4 h, while weekday sweeps showed -27 to -46% per build: the same builds took
  far longer on 12-05 than on their weekday nights (Witchhunter 2445 s 12-02 vs 4526 s; Gemling 3203 s 12-03 vs 5134 s,
  identical dps). Guess, not checked: the reveal-rank container and the Dec 7 rehearsal (2 cpus) ran beside it on 12-05 (8 cores).
- 12-05 (late): 31 more 1.0 gems captured (91 pages); overpowered candidates + reveal ranking in PATCH_1_0_PRECHECK.md; Dec 7 PC run plan in PC_TODO.md.
- **2026-11-30 19:40: no keepalive-sized task left.** Open tasks: 29 (no game data), 34 / 53 (PC, ladder), 56 / 57 (Kyle), 66 (big-patch
  notes practice: roadmap week 3, starts 12-02; heavy usage, needs a session with spare usage). Checked PC_TODO.md and the roadmap:
  week 2's 'leads become full builds' exists (tools/lead_builds.py). Build speed (the check every sweep build fails): 68 + 69 live
  (2026-11-30.3); tonight's sweep gives the new times. Next speed steps are design work (tree ~200 s, craft_gear ~260 s, main-skill
  searches ~1,300-1,700 calls per stage; stages already run in parallel). A keepalive with nothing to do: check the sweep, stop.
  (12:30 Mazatlan 11-30: the 07:26 UTC sweep ran on the engine before 2026-11-30.3; the first sweep on it starts 04:00 UTC 12-01
  (21:00 Mazatlan 11-30), so keepalives before ~09:00 UTC 12-01 have nothing to check: stop at once.)
  (08:40 UTC 12-01: first sweep on 2026-11-30.3 done (share 0 of 5, 08:02 UTC, 0 failed, commit 5149724): same 5 builds as the 11-29
  full sweep, whole-build time 3493/3436/3389/5002/4383 s -> 2646/2739/2701/3820/2594 s (Infernalist, Pathfinder, Chronomancer,
  Tactician, Acolyte; -24/-20/-20/-24/-41%), both runs one build at a time. Total and boss dps identical to the digit to 11-29 and
  11-26. Still 43-64 min, all 5 fail the 20-min 'slow' check. Search alone 1409-1636 s (same range as 11-30's 1358-1716 s
  before .3), so .3 cut the stage part (now ~1,000-2,200 s), not the search: the search is now the biggest piece. Next speed step
  is design work on the search (not keepalive-sized). Nothing else to check until 66 (starts 12-02, needs spare usage).)
  (11:30 12-01: task 70 done, engine 2026-12-01.1 live: search -17% on Acolyte, ranking identical. Tonight's sweep gives times on 5 more builds.)
  (18:30 12-01: NOTHING TO DO until the 04:00 UTC 12-02 sweep finishes (~09:00 UTC): keepalives before then stop at once. 20:00: ~/routines/keepalive.quiet_until (new in keepalive.sh) holds nudges until 09:00 UTC 12-02; write an epoch there when idle until a known time. After it: read the sweep's whole-build times on 2026-12-01.2; then task 66 (needs spare usage).)
  (17:25 12-01: task 72 rejected (full pass on shared gear moves the ranking). Open speed pieces: try_skill in round 1 (light support search already rejected 11-29), optimise_tree in rounds 2-3: design work.)
  (16:30 12-01: task 71 done, live as engine 2026-12-01.2: search -23% on Acolyte, -13% on 'bleed build', both rankings identical. Tonight's sweep gives whole-build times.)
  (09:32 UTC 12-02: the 04:00 UTC sweep (lane 1, 5 builds, engine 2026-12-02.1 = typical rolls, commit 9dac16f) is read. Whole build 2502/2086/3654/2445/1812 s (Blood Mage, Titan, Disciple, Witchhunter, Oracle) vs 3801/3886/6065/4128/3113 s on 11-29: -34/-46/-40/-41/-42%; still 30-61 min, all 5 fail 'slow'. Total dps 3.49M->2.03M, 10.88M->3.21M (Earthquake->Supercharged Slam, task 67's Aftershock fix), 3.25M->4.29M, 3.79M->2.49M, 3.14M->4.35M. Mageblood still worn at Uber in 5 of 5 at the typical roll; Megalomaniac in 2 (Blood Mage, Disciple); Grip of Kulemak gone from Witchhunter. Witchhunter's Uber (2.49M) is now below its Mid (3.20M); 3 of 23 builds were below Mid on 11-29 too (the monks), so not new by itself; not looked into. The typical-roll part of each drop isn't separated from the other engine changes since 11-29: not measured.)
  (09:43 UTC 12-02: task 66 done (see its line). Open: 29 (no game data), 34 / 53 / 73 (PC), 56 (Kyle), 9-11 / 14 (old Whetstone features: check they're still wanted before starting). runner.lua changed (patch_gem rescale / shift), 11 patch tests pass, not deployed (patch mode is tools-only; goes out with the next engine deploy after a full suite).)
  (01:20 UTC 12-03: task 74 done (damage grade of the 0.5.0 file, see its line). Open: 29 (no game data), 34 (Skyfall with Runeseeker's Call: a build run), 53 / 73 (PC; poe.ninja builds search is browser-only now), 56 (Kyle), 9-11 / 14 (old Whetstone features). Next roadmap piece: patch-notes day itself.)
  (09:05 UTC 12-03: the 04:00 UTC sweep (lane 2, 5 builds, engine at 830c649, commit c3773cf) is read. Whole build 2236/2927/3405/3203/2061 s (Lich, Warbringer, Amazon, Gemling Legionnaire, Shaman) vs 3201/4259/4965/4587/2826 s on 11-29: -30/-31/-31/-30/-27%; still 34-57 min, all 5 fail 'slow'. Uber total dps 4.68M->3.12M (Bonestorm Lich), 8.17M->2.57M (Earthquake 1H -> Supercharged Slam 2H, task 67's Aftershock fix), 1.46M->1.20M (WSF Amazon), 5.96M->2.61M (Earthquake 1H -> Rapid Shot Crossbow), 2.25M->3.04M (Flame Breath Shaman). Gemling Legionnaire's Uber total (2.61M, boss 2.89M) is below its Mid (3.97M): second build after Witchhunter (12-02). The sweep file had no per-stage boss dps, so Mid's boss number isn't known: az_test.py now saves 'boss' per stage (tools only); ~/gemling_check.sh re-runs #18 with it (container gemling-check, 6 cpus, started 09:02 UTC, -> engine/data/baseline/gemling_check.json, ~/gemling_check.log). Read it: if Uber's boss dps is above Mid's, Uber trades mapping dps for boss dps (by design); if not, look into why.)
  (09:58 UTC 12-03: gemling_check done (3373 s): identical to the sweep to the digit (total 2,614,553, boss 2,889,705). Per-stage boss dps: Early 334,181, Mid 1,926,028, Uber 2,889,705 (+50% over Mid), while total (mapping) dps is Mid 3,970,006 -> Uber 2,614,553 (-34%). So Uber trades mapping dps for boss dps, which is the design (Uber builds for pinnacle bosses first): not a bug. Witchhunter (12-02) not re-checked; from the next sweep on every stage's boss dps is in the file. Nothing else to check until the 04:00 UTC 12-04 sweep. Open tasks unchanged (29, 34, 53, 56, 9-11 / 14).)
  (09:05 UTC 12-04: the 04:00 UTC sweep (lane 3, 4 builds, commit f23a637) is read. Whole build 2520/2555/3957/2646 s (Abyssal Lich, Smith of Kitava, Spirit Walker, Martial Artist) vs 3437/3518/4688/3818 s on 11-29: -27/-27/-16/-31%; still 42-66 min, all 4 fail 'slow'. Uber total dps 4.57M->2.94M (Bonestorm Lich), 8.41M->1.47M (Earthquake 1H -> Supercharged Slam 2H, task 67's Aftershock fix), 2.19M->1.41M (WSF Spirit Walker), 1.93M->1.14M (Flicker Strike Martial Artist). First sweep with boss dps per stage: Martial Artist's Uber total (1.14M) is below its Mid (2.79M) but Uber boss 2.08M vs Mid 1.54M (+35%): the same by-design trade as Gemling (12-03). The other 3 have Uber boss above Mid boss (Lich 2.85M vs 1.19M, Smith 2.56M vs 1.06M, Spirit Walker 0.95M vs 0.38M). Mageblood at Uber in 3 of 4 (not Lich). Drop causes vs 11-29 not separated (several engine changes since): not measured. Nothing else to check until the 04:00 UTC 12-05 sweep; open tasks unchanged (29, 34, 53, 56, 9-11 / 14).)
  (12-04 ~23:50 UTC, Kyle asked: 1.0 pre-patch check from poe2db's interview summary: PATCH_1_0_PRECHECK.md (announced changes -> builds they hit -> notes-day checks) + measured crit-chance-off-the-tree what-if on 22 saved lead/baseline builds (engine/tools/crit_tree_whatif.py, data/breaker/crit_tree_1_0.json): -17% to -49% on crit builds with the points left empty; Skyfall's lead over Comet 2.82x -> 2.51x (holds), Bonestorm vs Comet Lich 1.01x -> 0.83x on the saved mapping setup. Next: notes on Dec 7.)
  (12-05, Kyle: Lodestone's #1 goal is broken AoE mapping; boss damage shown beside it. Done: breaker.py scores in LODESTONE_MODE (default mapping = optimize.clear_score vs normal monsters, culling at the rare threshold; LODESTONE_MODE=bossing = the old pinnacle score), path_luck.best_of picks the best order by 'clear' (rank_check keeps boss), weapon_finalists / lead_builds reports rank by clear when the file has it (files before 12-05 have no clear score: they say so and rank by boss). Checked on Skyfall: clear 15,871,204 vs boss 22,098,342, scan runs in both modes; 13 breaker tests pass. combo_scan (Armour Broken, ailments vs a boss) stays a bossing tool. Not re-run: finalists / leads on the mapping score (next server window).)
  (12-05, Kyle asked: import poe2db's revealed 1.0 skills into our system now, swap for PoB/game numbers later. Step 1 done: engine/tools/reveal_1_0.py + data/reveal_1_0/skills.json (60 pages from poe2db's Duelist + Shadow lists; 56 gems: 36 attacks, 10 supports, 6 buffs, 2 spells, 1 warcry, 1 detonator; mostly gem level 13 (26) or 20 (10), ONE level each; mechanic pages Stealth / Darkness / Shade / Ambushing flagged is_gem false). PoB's data has no 1.0 skills yet but has sword, dagger and trap-tool bases. Step 2 (not started, waiting on Kyle's go): provisional PoB gems cloned from a similar existing gem with the tooltip numbers; mechanics PoB lacks left out and listed.)
  (12-05 ~03:00 UTC: provisional 1.0 gems in (PATCH_1_0_PRECHECK.md 'Provisional 1.0 gems'): 14 revealed attacks as runtime clones, only with REVEAL_GEMS=1, PoB files untouched, PoB's own gem of the same name wins; undo: git tag pre-reveal-2026-12-05 / image poe2-optimizer:pre-reveal-2026-12-05. Full suite 280 passed + tests/test_reveal.py 3. Not deployed to the live engine (tools only). Running: reveal-rank container (search with them, mapping + bossing, -> session scratchpad reveal_rank.json). Tasks 9 + 10 (play style, How you play) live on the page.)
  (10:00 UTC 12-05: Dec 7 rehearsal DONE. The full Saturday sweep (share 0 of 1, ~17 h, 6 cpus) runs until ~21:00 UTC: nothing else to check before then. Rehearsal = PC_TODO step 1 on Skyfall Infernalist, 1 order, 2 cpus (run.sh / run.log in the session scratchpad rehearsal/). Try 1 (0_5_0.json) stopped in 15 s: the loader dies at the first line PoB can't apply (0.5.0 already in PoB: 21 of 65 stale) -> tools/patch_check.py validate lists every bad line (47292f2; PC_TODO step 0). Try 2 (0_5_2.json, 2 of 2 apply): full build path works, 44 min on 2 cpus with 1 order per side (numbers meaningless). Found: result files didn't say which game they were built on -> lead_builds records patch_file / reveal_gems and its report shows them; weapon_finalists records them, shows them, and refuses to resume a file built on another game (tools only, 15 tests pass). Note: tools/*.py take no --help: 'weapon_finalists.py run --help' starts a real run.)
  (12-05 ~10:30 UTC, Kyle agreed: on notes day the changes file is written by 3 writer agents + 1 checker agent: PATCH_1_0_PRECHECK.md 'Notes day: who writes the changes file'. New tools/patch_lookup.py prints PoB's exact unique / passive / gem text for 'replace' lines. No agents before notes day.)
  (02:50 UTC 12-06: PC job 1 DONE and merged (3654b7f): unpatched baseline on the mapping clear score. Leads (lead_builds_1205.txt): Bonestorm full channel +248% clear vs Comet Lich, Earthquake 1H +144%, Leopold's +126%, WSF +70%, Skyfall +62%, RoA +58%; Dark Effigy boss-only (+84% boss, 0 clear); Coiling Bolts / APR Tactician / Maligaro's show nothing (-7% to +0%). Finalists (finalists_1205.txt, 22 builds, 275 min on the PC): #1 Bonestorm Infernalist Wand 19.8M clear, #2 Bonestorm Staff 15.4M, #3 Skyfall Wand 12.5M (68% ailments). Dec 7 PC run only needs the patched half now. Watcher wording miss: the 'leads done' ping didn't fire (PC wrote 'job 1 done' only at the end).)
Fresh session? Read this block, then CLAUDE.md and BREAKER.md's last sections. Sessions are short now (Kyle,
2026-11-20): one task or working block per session, write state back here before stopping.
- **Running (2026-11-24 03:30 Berlin):** engine 2026-11-24.2 live (224 tests), finalists restarted at 03:29 with 3 builds at once. How: ~/after_fulldps.sh: full suite -> if green deploy engine 2026-11-24.2 (extra
  stat sets fix) and restart ~/after_sweep.sh from scratch with --builds 3 (finalists; commit .json + .txt; then task
  37). Result: ~/after_fulldps_deploy.log. Task 40: engine/tools/old_patch.sh (2 cores, ~/old_patch.log) on PoB of 0.1-0.4;
  grade with tools/grade_old.py. The old-patch scans from 0.2 on pick up the fixed engine, 0.1's did not.
- **Task 41 (found 2026-11-24 07:00): nothing fills Weapon 2.** Live engine too: bows have no quiver, wands / sceptres no
  focus, one-handed weapons no shield or second weapon, unless a skill or anchor asks. So every bow / one-hand number
  is low against two-handers (finalists, all saved leads but staves and crossbows). Fix for bow / wand / sceptre on
  branch `offhand` (worktree ~/phaph_offhand, not pushed or merged): A/B in ~/offhand_ab.log; ~/offhand2.sh runs the full
  suite now (~/offhand_tests.log; also covers (d), one-handed martial: second weapon or shield by score; its 2 new tests pass). Suite green 2026-11-24 08:00 (226 passed).
  Old-patch scans now run a frozen engine (~/phaph_grade, worktree at 1820188), except the running 0.3 batch, so
  ~/merge_offhand.sh waits for the 0.3 stack scan to start, then merges, deploys 2026-11-24.3 and pushes
  (~/merge_offhand.log). Don't edit engine code in ~/phaph before it has. If it says failed, do it by hand. Same branch: Quarterstaff search fix.
- Task 39: Cast on X is settled (guides already add triggers.py's estimate beside the total; no engine change). Lead
  re-run queued: ~/after_leads.sh (2 cores, after old_all.sh) -> data/breaker/lead_builds_fulldps, log ~/after_leads.log;
  then update leads.json from it. Left in 39: rank_check and combos after the finalists.
- **10:18 engine 2026-11-24.3 live (off-hands), main pushed.** 10:30: the nightly sweep started on top of everything (the
  queue's wait matched image names, which a rebuild changes: fixed in breaker_queue.sh), so the finalists re-run was
  stopped and waits for the sweep (~/finalists_offhand.sh; resumes, finished builds kept), then task 37.
- 0.3 matrix graded: 0 of 4 cases (2 untestable: weapon and focus uniques aren't scanned), 0 real / 14 false. 0.3 stack
  running. After the grade: off-hand uniques into breaker.UNIQUE_TYPES (not before: frozen engine).
- **Task 43: merged, deployed 2026-11-24.4 and pushed 14:05** (228 passed). Left: 43 (b), (c). Damage after the fix not measured.
  Running: 12 revisit builds start after path-luck (~/revisit_ab.sh); task 44 measurement (condition swaps) in the session
  scratchpad cond.log, first row +0%.
- **Task 42, plain run done 14:08 (12 of 12):** spread by slot order: Ice Shot 5%, Rapid Shot 22%, Bonestorm 68%, Rain of Arrows 320%
  (3 of 4 over the 10% bar). `revisit` A/B running since 14:08 (path-luck-revisit). Queued after it: ~/fixcheck.sh (4 specs on main
  with the filler fix: ~/fixcheck_out/fixcheck.json, compare dps / TotalEHP / Communion with path_luck.json's "as is").
  finalists_offhand (hungry_nobel) runs one order per build, so its ranking has this luck in it: don't quote it.
- **15:00:** 0.3 stack scan graded: 1 flag (Irongrasp, unchanged in 0.4: false alarm); Indigon, Hollow Palm missed, Rathpith untestable.
  0.1 matrix running (then 0.2 matrix, 0.4). Revisit A/B so far, "as is": Rain of Arrows 849k -> 3.66M, Rapid Shot and Ice Shot
  identical to plain. Task 44: 0 of 10 rows gain anything; only Bonestorm is left to run.
- **15:35 task 44 measured (16 of 16 rows, Communion removed first, ~/cond_swaps.py):** 1 of 8 builds gains: Bonestorm "as is" +42% mapping and +42%
  boss (drops Elemental Focus, which blocks ailments and so the chilled / ignited conditions); the other 7 builds gain 0. Brute force
  takes 2-7 min per search, too slow. Try: re-score the search's final 3 sets, each with its own auto_config, plus the best set without
  ailment-blocking supports.
- **15:35 revisit A/B, 5 of 12: NOT a clean win.** As is: RoA 849k -> 3.66M, Bonestorm 6.99M -> 7.42M, Rapid Shot / Ice Shot same. But RoA reversed
  3.46M -> 1.74M (-50%). Don't merge on "as is" alone; see why that build got worse (code in ~/revisit_out/path_luck_revisit.json).
- **16:05 revisit, why it lost damage:** 9 of 12 in: every build it changed gained 136-330% EHP; RoA reversed -50% and rotated -66% boss, RoA
  as is +331%, Bonestorm as is +6% / reversed +118%, Rapid Shot and Ice Shot untouched. Likely (not proven): the linear score (d + 0.6 x EHP)
  accepts a big one-off swap that trades damage for EHP. Branch `revisit` now takes a swap only if its reverse scores as a loss (2 unit
  tests; the new one fails without the rule). ~/revisit_ab2.sh runs the 12 builds on it after ~/fixcheck.sh (path_luck_revisit2.json). Judge
  boss damage AND EHP per build against path_luck.json; merge if nothing loses much, else best-of-N orders.
  Note the running A/B's suite (~/revisit_tests.log) will test the new commit, not the old one.
  The same linear score picks single-unique swaps in _consider_uniques and affixes: one to look at if AB2 is still noisy.
- **16:40 revisit A/B 1 complete (12 of 12): spread RoA 201%, Rapid Shot 43%, Bonestorm 125%, Ice Shot 5% (plain: 320 / 22 / 68 / 5).**
  Not a fix for the spread; AB2 (symmetric rule) runs after fixcheck.
- **Task 44: branch `settle`** (worktree ~/phaph_settle, off main, not merged): guide.search_supports; 3 unit tests pass. A/B on the 12
  saved builds running (container settle-ab; script / log settle.py / settle.log in the session scratchpad). Then the full suite.
- **17:05 grade:** 0.1 matrix: Archmage and Gemling both missed (Archmage was found by the stack scan only). 2 of 10 graded cases found, 1 case
  left (2.1, 0.2 matrix): at most 3 of 11, or 3 of 9 without the 2 untestable: below half either way. Task 40's grade fails the bar on
  both halves; left: 2.1, ordinary builds (false alarms), launch-day timing, the narrowed claim (for Kyle).
- **17:05 filler fix on full builds:** boss and map dps identical, EHP RoA 6.3k -> 7.9k, Ice Shot 7.8k -> 24.2k (2 of 4 in, ~/fixcheck.log).
- Full suite on `revisit` with the symmetric rule: green, 229 passed 16:42. AB2 starts after fixcheck.
- **17:35 task 43 check done (4 of 4):** boss and map dps identical to the digit; EHP Rapid Shot 3.2k -> 12.6k, Ice Shot 7.8k -> 24.2k, RoA
  6.3k -> 7.9k, Bonestorm unchanged (never had Communion). 43 left: (b) and old cached guides. AB2 running since 17:06. settle-ab: 13 of 24, all +0%.
- **18:10 task 44 A/B done: 24 of 24 rows, 2 gain (+42%, Bonestorm "as is" map and boss), 22 +0.0%, 0 lose.** On saved builds only; a full
  guide with it isn't measured (the boss step probably avoided Elemental Focus already). ~/merge_settle.sh merges + deploys 2026-11-24.5 if
  the suite is green (~/settle_tests.log, ~/merge_settle.log).
- **18:10 correction to the 16:05 note:** RoA reversed is 1,736,171 in AB1 and AB2, so the symmetric rule did not act there: the "linear
  score trades damage for EHP in the re-check" explanation is wrong for that build. It is untested for RoA rotated. RoA as is went 3.66M (v1)
  -> 1.83M (v2), so there the rule did act, and cost damage. The re-check runs in the FIRST gear pass too, before the tree: other gear -> other tree is the
  next suspect (37 passives differ). Test: re-check only in the final pass (attr_weight set).
- **19:30: engine 2026-11-24.5 (task 44, settle) is live, 231 passed.** Finalists off-hand run done: Unearth 15.6M is false (30 temporary
  minions; live bug, BREAKER.md). Fix on branch `tempminions` (worktree ~/phaph_tempmin); ~/tempmin.sh runs the suite, then merges,
  deploys 2026-11-24.6 and pushes (~/tempmin_tests.log, ~/merge_tempmin.log): check it. After it: rebuild Sceptre finalists (drop
  that row from finalists_offhand.json and re-search Sceptre on the new engine). after_leads starts on whatever main is then.
- **Task 42, AB2 complete 19:06 (12 of 12), boss by order as is / reversed / rotated:** RoA 1.83M / 1.74M / 1.33M (+38% spread, but plain was 849k / 3.46M /
  3.57M: 2 of 3 orders lose about half or more); Rapid Shot rotated 6.79M (plain 5.78M); Bonestorm 7.42M / 9.09M / 3.94M (plain 6.99M / 4.17M / 4.41M), spread 131%;
  Ice Shot 5%. Don't merge. AB3 (re-check in the final gear pass only, commit on `revisit`) running since 19:06 -> ~/revisit_out/path_luck_revisit3.json.
  If it isn't clean either: best-of-N orders. Don't read "lower spread" as better where the level fell.
- Sceptre again on 2026-11-24.6: ~/sceptre.sh, after that deploy and AB3 -> data/breaker/finalists_sceptre.json, ~/sceptre.log (commit it).
- **20:05: 2026-11-24.6 live (231 passed), tempminions merged.** Sceptre finalists started now (3 cores were free). AB3 at 4 of 12: RoA as is 2.63M (plain 849k),
  reversed 3.46M (= plain), Rapid Shot and Ice Shot as is = plain: no loss so far.
- **20:30: branch `handuniques`** (worktree ~/phaph_hands): weapon and off-hand uniques in matrix / pair scans, worn for real in the hand that holds their
  kind. Probe (round-1 builds, 4 skills, 87 tries): base unchanged after the tries; only Sunsplinter +16% and Chernobog's Pillar +10% (Lightning
  Spear) gain; Tangletongue -69%, Rathpith -29%: both known cases would still be missed, so this does not change the grade. ~/hands.sh: full suite, then merge +
  push (no deploy) and ~/breaker pull for task 37 (~/hands_tests.log, ~/merge_hands.log).
- **20:40 AB3 (re-check in the final pass only), 7 of 12:** 2 builds change, both better: RoA as is 849k -> 2.63M (EHP 6.3k -> 6.6k), Bonestorm as is 6.99M -> 11.31M
  (map 3.86M -> 8.84M, EHP 7.0k -> 10.6k); 5 identical. ~/merge_revisit.sh: when 12 of 12, gate (~/revisit_gate.log: no loss over 5% in boss, map or EHP vs plain),
  main merged into `revisit`, full suite, then merge + deploy 2026-11-24.7 + push (~/merge_revisit.log). If the gate fails, decide by hand. AB3's base is
  2026-11-24.3 code (plain too), so the gain on .6 isn't measured. Its 66% resistances: Loreweave (both builds wear it) has a "Maximum Resistances are" line in PoB, so 66 is probably the cap and not a missing resist; unconfirmed on the build.
- **21:20 AB3 complete (12 of 12): 5 builds change:** boss x3.09 (RoA as is), x1.02 (RoA rotated), Bonestorm x1.62 / x1.80 / x2.41; 7 identical. Spread: RoA 320% -> 39%, Bonestorm 68%
  -> 50%, Rapid Shot 22%, Ice Shot 5% (unchanged). Gate FAILED on RoA rotated (EHP x0.75), nothing merged. By hand: that loss is Communion (both
  builds hold it; without it 10.6k -> 12.5k EHP). ~/merge_revisit2.sh rebuilds that spec on today's main and on revisit, runs the suite, and
  merges + deploys 2026-11-24.7 only if neither boss, map nor EHP is over 5% lower (~/merge_revisit2.log). Spread is still over the 10% bar for 3 of 4:
  42 stays open (best-of-N orders next).
- **handuniques merged 20:37 (232 passed).** **43(b): branch `kitehp`** (worktree ~/phaph_kitehp, 2026-11-24.8, 2 unit tests pass): side skills' support search keeps 90% of the
  toughness. How often it bites: ~/kit_freq.log (old finalists, so Communion is in it). Left: full suite after the revisit merge (merge main first;
  app.py version conflict: keep .8), then merge + deploy.
- **22:10: engine 2026-11-24.7 live (unique re-check in the final pass, 234 passed).** RoA rotated on current code, main vs revisit: boss x1.02, map x1.02, EHP x1.18.
  Sceptre on .6: Skyfall 2.95M, Unearth 2.75M (was 15.6M): finalists_sceptre.json. kit_freq (30 old finalists): 21 builds' worst EHP support is Communion; Her
  Declaration, Seraph's Heart, Healing Runes also cost 10%+ EHP, all next to Communion where looked at. **43b:** ~/kitehp.sh: suite, then merge + deploy .8
  (~/kitehp_tests.log, ~/merge_kitehp.log). **42, best of N:** weapon_finalists.py builds each finalist in 3 slot orders, keeps the best and prints the worst
  (Lodestone only: Whetstone guides would take ~3x longer, so that is a question for Kyle). Running: orders-sceptre (first use, finalists_orders.json),
  path-luck-7 (the 12 builds again on .7: the current spread, path_luck_7.json). Task 37 waits for all of these.
- **22:40 launch-day rehearsal queued** (task 40): ~/rehearsal.sh, after orders-sceptre, path-luck-7 and kitehp-tests: breaker_day.sh with PATCH=0_5_2.json on 6 cores in the
  clone ~/rehearsal (it can't push), timed -> ~/rehearsal.log; put the times in BREAKER_PLAYBOOK.md (0.4 scans use 2 other cores: say so). Known gap: with PATCH,
  breaker_day.sh overwrites and commits the baseline text_scan.json with the PATCHED game, so a later diff compares with our guess: keep the old one.
  Nerf-risk labels wait for the lead re-run. path-luck-7 first row: RoA as is 2.63M, the same as AB3.
- **23:05: 2026-11-24.8 live (43b, 235 passed).** 43 left: (c) guides cached before .4 (old engine versions). breaker_day.sh keeps the real baseline in PATCH mode
  (fix not run yet; the rehearsal uses it). Lead re-run started early (after-leads, 2 cores, engine .8). path-luck-7, 4 of 12: the four "as is" builds equal AB3.
- **23:35:** 0.4 scans done (no case set, committed ungraded). orders-sceptre, Skyfall best of 3: 2.98M (default order 2.95M). combos-8: Armour Broken combos
  again on .8 -> combos_8.json (~/combos_8.log); compare with combos.json (Nov 18), then replace it (the page reads it); the ailment combos after.
- **00:05 (11-25): orders-sceptre done (finalists_orders.json, committed):** Skyfall 2.98M (worst order 2.90M), Unearth 5.47M (worst 2.75M: a 99% spread on .7). Best-of-3
  changed the Sceptre winner, so it matters for rankings. Unearth's 5.47M: its boss sources are Ignite 62% (which skill lights it isn't checked), Skyfall 30%, Unearth's own hit 4%: not an Unearth lead; report should say so. path-luck-7 6 of 12, all equal to AB3. First lead re-run: Leopold's
  1.38M (its plain build still to come). ailments-8 (ailment combos on .8) started -> combos_ailments_8.json.
- **00:40:** combos.json is now the 2026-11-24.8 run (BREAKER.md; best edges are minions: none full-build checked). Finalists report flags builds whose skill
  deals under half their boss damage. Left running: ailments-8 (then compare with combos_ailments.json, old one untracked), after-leads, path-luck-7 (9 of 12, all equal
  to AB3), then the rehearsal.
- **01:05: path-luck-7 done (BREAKER.md).** Rehearsal running since 00:54 (~/rehearsal.log). Next for 42: lead_builds.py in 3 orders per side. after-leads so far: Leopold's
  1.38M, Dark Effigy 0.83M (single order each; not verdicts).
- **01:20:** lead_builds.py and weapon_finalists.py share path_luck.best_of (3 orders, best kept). after-leads stopped after 2 leads (BREAKER.md); ~/leads_orders.sh runs all
  (ailment combos done on .8: same picture.)   leads with 3 orders per side (3 cores, ~/leads_orders.log -> lead_builds_orders). Then update leads.json. Dark Effigy is the one to look at.
- **01:50: rehearsal done and timed (24 min, 6 cores; BREAKER.md, playbook).** It found that patched passives never reached the text diff: fixed (text_scan.py, runner.lua,
  breaker_day.sh), full suite green before 45(b) (unit-tested only, scan tool); pushed, not deployed. leads-orders still running, 0 leads finished. Next: task 45.
- **02:40:** patch-notes mode on keystones checked: 32 of 33 change the numbers (Chaos Inoculation pins life, untestable that way); test added, pushed. Detection run (45c): the wording
  half passes (both lines, nothing else); damage half scanning (~/detect.log, 2 scans on 3 cores).
- **03:35: task 45 done** (BREAKER.md). leads-orders: 3 leads have their first side, no plain builds yet, no verdicts. Left in 40: nerf-risk labels (after the leads).
- **05:10:** 45, 46 done. Waiting on leads-orders (5 leads fully done, both sides, verdicts in BREAKER.md; the earlier 'no plain builds' notes were wrong): then verdicts in leads.json, nerf-risk labels (40), 39 closes. 37 starts by itself after it.
- **05:40:** leads: Dark Effigy + poison +42% in all 3 orders (1.03M: weak in absolute terms), others dead or luck. 3 skill leads (Bonestorm, Rain of Arrows, Wind Serpent's Fury) left to
  build. Then update leads.json once, with the same-sign-in-all-orders rule.
- **06:10:** leads.json updated for 6 leads (Bonestorm ahead of Comet in all 3 orders, +18 to +82%). Rain of Arrows and Wind Serpent's Fury still to build.
- **06:40:** Rain of Arrows: wins all 3 orders but on our 1.5 m boss-radius estimate: unconfirmed. nerf_risk labels in leads.json (40's last item but 'every hotfix'). Left: Wind Serpent's Fury.
- **07:55: leads-orders done, 8 of 8** (BREAKER.md, leads.json). Closes 39's leads and combos; left in 39: rank_check on the current engine. 37's scans should have started: check
  ~/after_unlock_queue.log.
- **08:05: task 37 running (conditions_asc 1 of 23 since 07:52).** Its scans resume, and the files were from Nov 20 (no off-hands, wrong minion counts): old rows would mix with new. Old
  json moved to ~/asc_nov20 (also in git), so 22 ascendancies + the matrix scan fresh; Infernalist had started and is mixed: ~/infernalist.sh redoes it after the queue (it walks all 23
  again but finished ones are skipped). autoStash set in ~/breaker so its push survives. Expect much longer than 16-20 h. Engine code there is 203271a (before .7 / .8; round-1
  builds use neither). Don't read Infernalist or the group before both are done.
- **08:35: task 39, rank_check on the current engine running** (container rank8, 2 cores, ~/rank8.sh, ~/rank8.log): fresh search of 6 ascendancies on the live image
  (class weapons, as on Nov 22) -> blind_8.json, then top 3 each in 3 slot orders (new `rank_check.py --orders`) -> rank_check_8.json (54 builds, resumable). Then: search's #1
  vs full-build #1, read against each skill's spread between orders; write to BREAKER.md, close 39. 41(f) is covered by leads-orders.
- **09:10:** 37's condition scans are at 4 of 23 (~23 min each). Reader written: `python3 engine/tools/asc_read.py ~/breaker/engine/data/breaker/conditions_asc --skip Infernalist`
  (one ascendancy vs the median one; skip Infernalist until ~/infernalist.sh redoes it, and whichever file is still being written). First look, 3 files: Blood Mage
  ahead ~25-40% on many spells, no outlier over x1.45 outside Infernalist's mixed minion rows. Too few to conclude. rank8: still in its first search.
- **09:30:** rank8: 59 min into its first search (earlier runs took ~28-32 min each; now 2 workers on a full server), both workers at full CPU. Expect roughly 6 h of searches, then
  the builds. No results before the afternoon. If still no first line in ~/rank8.log by 10:30, suspect a hang. 37 is on 5 of 23.
- **15:10 TASK 47, live bug: ascendancy points.** (1) options of choice passives never tried (Gemling +2 skill levels, Deadeye Point Blank / Far Shot); (2) Abyssal Lich takes 0 of 8 in
  every build (its passives carry Lich's name); (3) points PoB sees no gain for stay unspent: saved Uber builds: Deadeye 1-2 of 8, Oracle 4, Tactician 4, Ritualist 5. Branch `ascpoints`
  (worktree ~/phaph_asc, 2026-11-25.1, not merged): all three fixed, 4 new test cases. Running: full suite ~/asc_tests.log; A/B ~/asc_ab.sh (5 full builds, branch then main, ~/asc_out/*.json,
  ~/asc_ab_*.log). Don't edit engine code in ~/phaph until the main half is done. Merge + deploy if the suite is green and no build loses (Invoker Ice Shot is the control).
- **Hit by it:** every per-ascendancy comparison: blind tests (Titan, Warbringer, Smith score identically, so do Tactician and Witchhunter), finalists, rank8's search, and task 37's scans (no ascendancy
  passive on any of 158 skills for Titan and Abyssal Lich, on 155 Warbringer, 144 Tactician, 130 Disciple). 37's condition scans are nearly done and stay as a "before"; after the merge
  they and matrix_asc need a redo (48). breaker_queue copies engine code per job from ~/breaker and pulls at each push: after a merge mid-queue, later scans mix code: check dates.
- 15:35: first suite run: 2 fails, probably task 47's own cases (zero-damage builds read as a 100% loss in the filler check; fixed, cases pass, committed; all 23 ascendancies spend 8 of 8). The suite
  was restarted at 15:36 (~/asc_tests.log). The A/B isn't affected (its builds have damage).
- 16:10: task 48's scan written: engine/tools/asc_cond.py on branch `asccond` (on top of ascpoints, worktree ~/phaph_asccond; 3 unit tests pass). Probe on Titan, 3 skills: finds Crushing Impacts / Heavy
  Stunned +25%, which the old scan can't see (a notable on another's path shows the same row: Mountain Splitter). ~40 min per ascendancy on 6 cores estimated, ~15 h for 23. Merge after ascpoints; don't
  start it before 37's queue is done. A/B, branch half so far: Deadeye Rapid Shot 5.76M, Gemling Rapid Shot 4.42M; main half not started.
- 17:00: task 47 suite green (245 passed). A/B branch half done (boss / map / EHP): Deadeye Rapid Shot 5.76M / 4.94M / 12.7k (on .7, path_luck_7: 4.76M / 4.03M / 12.6k = +21%), Gemling Rapid Shot 4.42M / 4.03M / 17.4k,
  Titan Earthquake 4.12M / 2.20M / 48.7k, Abyssal Lich Bonestorm 5.80M / 4.57M / 12.0k, control Invoker Ice Shot identical to .7. Main half running since 16:52 (it copied its code: engine edits in ~/phaph are fine now).
  Then merge ascpoints, deploy, merge asccond (no deploy). rank8 5 of 6 searches; 37 on 22 of 23.
- **17:40 A/B main half so far: Gemling Rapid Shot 5.21M boss / 3.74M map on main vs 4.42M / 4.03M on the branch (-15% boss, +8% map).** Same supports, other uniques (main Hyrri's Ire + Mageblood, branch Grip of Kulemak +
  The Coming Calamity): maybe slot-order luck (22% on this skill), not shown. ~/asc_ab2.sh (starts after asc_ab.sh): Gemling and Titan, reversed and rotated, branch then main -> ~/asc_out/orders_*.json. Judge best of 3 and
  all three signs; don't merge before. Deadeye main 4.76M = path_luck_7, branch +21%: that is about Point Blank's 20%, which PoB counts by the enemy distance (49).
- **18:15, A/B 4 of 5 (boss main -> branch, single order): Deadeye +21%, Titan +25%, Gemling -15%, Abyssal Lich Bonestorm 6.93M -> 5.80M (-16%, map -20%).** Abyssal's new passives cost it nothing (dropping any or all from the
  branch build: 0% damage, -10% EHP); it ended on other uniques. So full rebuilds mix the fix with gear luck (Bonestorm's orders spread 50%).
  **Paired test (respend only the ascendancy of 37 finished builds with the branch; ~/asc_pair.log, ~/asc_pair_rest.log, script ~/asc_out/pair2.py):** 1 loses damage (Wind Serpent's baseline -65%; the old code
  does the same there: greedy's blind spot). EHP falls on 3 (Gemling -8, Titan -11, Amazon Earthquake -4%) where damage rose +35 / +48 / +2%. Old code respent on 10 of them (~/asc_pair_old.log + 2 by hand): the fix
  itself is worth Deadeye +20% (Point Blank at 2 m), Gemling about +13% (+35 vs +19%), Abyssal Lich +12% EHP, Titan 0. The rest is respending late (50). Gate kept: best of 3 orders (asc_ab2) before merging.
- My probe's PoB grew to 12.8 GB over ~30 loaded builds and was OOM-killed at 18:11 (that process only; the other containers are up). Long probes: a new PoB per build, --memory 4g.
- 37's condition scans finished; matrix_asc runs (old code). Conditions: Infernalist is redone by ~/infernalist.sh after it.
- **19:00: A/B complete, control Invoker identical on both sides.** asc_ab2 running since 18:29 (branch half first; nothing finished yet at 19:00). Task 50 written: branch `respend` (worktree ~/phaph_respend, on ascpoints):
  engine/ascendancy.py, called after the final gear pass, kept only if the score rises, EHP stays over 90%, no attribute falls short and spirit fits; 2 tests pass. ~/respend_ab.sh waits for asc_ab2, then the full suite
  (~/respend_tests.log) and the 5 specs (~/respend_ab.log, ~/asc_out/respend.json; compare with asc.json). rank8: all 6 searches done, building (1 of 18 skills at 19:00).
- **20:00: asc_ab2 branch half done (boss / map): Gemling as is 4.42M / 4.03M, reversed 4.63M / 4.25M, rotated 5.42M / 5.04M; Titan as is 4.12M / 2.20M, reversed 4.29M / 2.16M, rotated 4.15M / 2.22M.** Main half running
  since 19:45 (main as is: Gemling 5.21M / 3.74M, Titan 3.30M / 1.83M). Merge ascpoints if best of 3 isn't lower.
  Task 49 code on branch `distance` (on top of respend, worktree ~/phaph_distance, no suite, no builds yet): auto_config sets 4 m for projectile skills (an estimate; ice spears and spells like Spark included),
  2 m for melee and minions; 15 skills checked: projectile ones get 4 m; Comet, Unearth (spells, not projectile) and Fangs of Frost stay at 2 m. Changes every ranged score, so test after 47 and 50 are in: suite, then search-vs-ladder and 5 builds.
- **21:00: engine 2026-11-25.1 live (task 47).** Gate (branch's best of 3 not lower): Gemling met (5.21M -> 5.42M), Titan missed by 3% (4.42M -> 4.29M), overridden: swapping only the passives between the two rotated Titan
  builds, main's gains 45% and the branch's loses 35%, and the branch's has 64k EHP vs 14k. Details in BREAKER.md. respend suite + builds running (~/respend_ab.sh). Next: 50, then 49, then merge `asccond` and start 48 (matrix_asc
  running in ~/breaker is old code: its result is a "before").
- rank8: 4 of 6 searches done 15:00 (~1.5 h each), builds next.
- **21:35:** respend suite green (247 passed, 1 warning in 2364.33s (0:39:24)); the 5 builds follow on their own (~/respend_ab.log). Task 50's code read: its put-back goes through load_xml, which guide.build_stage already uses mid-build
  in two places; no fault found. matrix_asc: Infernalist done, Blood Mage 143 skills in, ~2 h each, so ~40 h for the rest (see Waiting for Kyle). rank8: Deadeye's 3 skills done, ~1.5 h per skill with 2 workers.
- **23:05: task 50 A/B, 4 of 5 (without -> with respend, single order; only the respend step differs):** Gemling Rapid Shot boss 4.42M -> 5.12M, map 4.03M -> 4.71M, EHP same; Deadeye, Titan identical;
  Abyssal Lich damage same, EHP +1.6%, chaos res 75 -> 69. No damage or EHP loss. When the Invoker control lands (~/respend_ab.log) unchanged: bump ENGINE_VERSION to 2026-11-25.2, merge `respend`, deploy, push (suite green: 247). Then `distance` (49).
- **23:30: task 50 live as 2026-11-25.2** (A/B 5 of 5, control identical). Next: 49 (branch `distance`: merge main into it, suite, search-vs-ladder, 5 builds), then merge `asccond`, 48.
- 23:40: main merged into `distance`; suite (container distance-tests, ~/distance_tests.log) and, at the same time, ~/distance_ab4.sh: 5 specs (~/distance_ab.log, ~/asc_out/distance.json vs respend.json). Scores of ranged builds must drop (the model changed), so judge the search vs the ladder, not the size of the drop. The 23:30 deploy cancelled one generate job someone was watching (30bb3936).
- **matrix_asc stopped with Kyle's OK ("whatever you think is best"), and ~/infernalist.sh cancelled with it.** Old-code results kept in ~/asc_before47/matrix_asc (Infernalist, Blood Mage complete, Lich partial).
  ~/breaker cleaned 2026-11-26 00:00 (its uncommitted diff in ~/asc_before47/breaker_wip) and pulled to main. Start 48 after 49 is settled.
- **00:55 task 49:** suite 247 + 1 failed: test_style's combo test, failing on main too (the 11-25 combo re-run moved Rend's setups to Talisman / Bow / Spear); test fixed on main (picks any combo a Titan can use),
  merged into `distance`. A/B single order (respend -> distance, boss): Bonestorm, Earthquake identical (melee / spells untouched, as meant); Gemling Rapid Shot 5.12 -> 4.04M; Deadeye Rapid Shot 5.76 -> 8.12M, but
  same ascendancy (Point Blank), the new build is simply better at every distance (7.11M vs 4.94M at 2 m): rebuild luck. Invoker Ice Shot (bow, so not a control here) 2.56 -> 2.34M boss, 1.56 -> 1.13M map. So the A/B can't judge 49. Same build 2 m -> 4 m: -16%. Running: ~/distance_blind.sh,
  blind search Deadeye + Tactician, class weapons, main vs distance side by side (~/dist_blind/{main,distance}.json, 3 cores each, a few hours). Judge: ladder skills' ranks (Ice Shot, Tornado Shot, Snipe; Galvanic Shards,
  Wolf Pack, Stormblast Bolts) better or not. Merge if not worse; 4 m stays an estimate (note it on the lead page later).
- 01:35: main merged into `asccond` (clean; it only adds runner handlers get_config / asc_tries + tools/asc_cond.py + 1 test file); pushed. After 49 lands: suite on it, merge, then 48 from ~/breaker via the queue (asc_cond.py has no queue job yet: add one, or a script like rank8.sh).
- 02:30 task 49 blind check, Deadeye (main vs distance): top 3 same (Rain of Arrows 1.80 -> 1.59M search score, Ice Shot 2nd both, 440k -> 391k); Tornado Shot enters at 8 of 10 (was out); all bow skills fall ~10-17% alike, so within one class it hardly reorders. Its real effect is across weapon kinds (Lodestone, no class rules). Tactician pending.
- **03:55: task 49 live as 2026-11-26.1.** Blind check, class weapons, main vs distance: Deadeye top 3 same, Tornado Shot 8th (was out of 10); Tactician top 4 same, crossbow skills
  -6 to -17% except Explosive Grenade (+0%, not a projectile in PoB's types); ladder skills found 1 of 6 on both. So within a class it barely reorders; its effect is across weapon kinds (Lodestone), unmeasured.
  Next: suite on `asccond` (2 cores), merge, then task 48 (needs a run script); then 51 (re-grade).
- 04:50: /lodestone/how-it-works live (api/static/lodestone/how-it-works.html, noindex, linked from /lodestone; source design/lodestone-explained.html, numbers as of 11-26). Cloudflare Pages has no branch previews (404), and serves the home page for unknown paths with 200: check the title, not the code.
- **05:45 (11-26): task 48 queued: ~/task48.sh** (~/task48.log): waits for the asccond suite (2nd run, container asccond-tests2; the 1st failed only on the text-scan test fixed in 68b90bf), merges `asccond` + pushes if green (no deploy), freezes ~/phaph_48, waits for rank8 and the nightly sweep, then asc_cond.py on 23 ascendancies, 6 cores, --memory 18g -> ~/asc48_out/*.json (~15 h estimate; resumable). Read: `python3 engine/tools/asc_cond.py report ~/asc48_out`. Then 48's blind re-run, then 51. rank8 at Tactician (4 of 6 ascendancies built).
- **11:05: task 39 closed (BREAKER.md 'Search vs full builds on the current engine').** 5 of 6, in each order alone too; Amazon's miss is real (my 05:55 'luck' note was wrong). The nightly sweep started 10:38 after rank8; task48.sh starts when it ends.
- **07:00: `asccond` merged as 42515a9 and pushed (suite green, 251 passed; no deploy). ~/phaph_48 frozen there; task48.sh waits for rank8 (Tactician done: Plasma Blast 5.47M best of 3 but 2.97M as is, Rapid Shot 6.32M #1 = search #1; Martial Artist, Oracle left) and the sweep.**
- **06:05: the asccond suite (2nd run) died at ~28% with no result line (container gone between 05:30 and 06:00; probably went with the old session's shell), so task48.sh stopped (~/task48_try1.log).** Re-run detached: ~/asccond_tests3.sh (setsid, ~/asccond_tests3.log, ends with a 'done' line); ~/task48.sh restarted, now waits for that line. Start long jobs with setsid nohup, never from a foreground shell.
- **05:55 rank8 partial (4 of 6 ascendancies, 10 of 18 skills; not a verdict):** search's #1 = best full build (best of 3 orders) in Deadeye and Titan, not Amazon (Wind Serpent's Fury 1.03M vs Fangs of Frost 1.64M, but Fangs wins only its 'as is' order: reversed it is 0.96M, below both). Order spreads 6-85% per skill (median ~33%), so a #1 flip within that spread is luck, not the search. Finish after Tactician 2-3, Martial Artist, Oracle; write to BREAKER.md, close 39.
- **12:30 (11-26):** nightly sweep running (sweep-0-6, started 10:38); ~/task48.sh starts task 48's scan when it ends. Task 42 ticked (Lodestone uses best of 3; spread not fixed at the root). Task 53 prepared: engine/EXPORT_DRYRUN.md (exporter needs the live game, not the pre-launch torrent). Next: 48 runs ~15 h, then 48's blind re-run, 51, 38.
- **17:00 (11-26): task 48's scan started 16:39** (container asc48, 6 cores, ~7 GB of 18; code 42515a9 in ~/phaph_48), Infernalist first -> ~/asc48_out. Sweep finished 15:35 (0 failed). ~15 h estimate, so ~08:00 11-27.
- **19:20 (11-26):** task 48's scan 4 of 23 (Infernalist, Blood Mage, Lich, Abyssal Lich running; ~34 min each, so ~05:30 11-27). Meanwhile task 54 done: ladder history from the Wayback Machine (engine/tools/ninja_archive.py, data/ninja_archive; BREAKER.md 'Ladder history'). 0.4.0c: Walking Calamity 12.0 -> 8.2% in 11 days, the only case whose turn lines up with its patch.
- **21:05 (11-26):** task 48 at 7 of 23 (Warbringer running). Done since: 0.4 cases in the answer key + first 0.4 grade (4.7 missed, 2 of 13), 0.4 false alarms judged (1 real of 62 flagged). Next light task: 55 (needs the Wayback Machine back up).
- **23:40 (11-26):** task 48 at 11 of 23 (Disciple done 23:28; ~06:30 11-27 end). Task 55 closed (MAX_SKILLS stays 3). Every other open task waits for 48, Kyle's PC, or is shelved UI.
- **01:20 (11-27):** task 48's scan at 15 of 23 (~05:30 end). **~/after48.sh queued** (setsid, ~/after48.log): after 48's 'all done' and a free server (the 05:00 sweep runs first), freezes main in
  ~/phaph_51, runs task 51's old-patch scans there on 6 cores (0.1 + 0.3 condition/matrix/stack, 0.2 + 0.4 condition/matrix) into data/breaker/old51 (old/ kept; ~/old51_patch.log), grades
  (old51/grade.txt, verdicts shared from old/), commits; then 48's blind re-run (unlocked) -> blind_unlocked_51.json / .txt, commits. old_patch.sh / grade_old.py take ENGINE_DIR / OLD_DIR / OLD_LOG.
  Smoke test 01:03: current engine runs on 0.1's PoB (Arc scanned, no error; 1 skill only). New pieces flagged by the re-grade are unjudged: judge with old_verdicts.py / old_skill_verdicts.py before quoting false alarms. Then 48's read (`asc_cond.py report ~/asc48_out`), 38.
- **02:30 (11-27): asc_cond.py report fixed** (report only; scan files unchanged): a pair now counts only if notable + condition beats the better of the two alone (`pays`). Before, player-side Frozen /
  Chilled (the build's damage x~0.2) times a notable that cancels it (Pathfinder 'speed unaffected by Slows') topped the report at +233% on 68 skills with both together = the notable alone (+4%). 17 of 23 read
  (partial, not a verdict): top pairs Amazon Open Weakness +50%, Titan Heavy Stunned +25%, Warbringer Armour Broken +20%, Witchhunter low life +16%; skill outliers Flicker Strike Witchhunter +57% over the usual.
- 03:00 (11-27): task 48 at 19 of 23. Gemling done: no strong conditional passive (best: Integrated Efficiency vs Critical Weakness +4% on 46 skills; others +4-8% on 1 skill). Its implants pay plainly (task 47's fix), so for Gemling the blind re-run in after48.sh is what counts.
- **11:50 (11-27):** task 51's scans started 11:19 (after48.sh, 6 cores, frozen ~/phaph_51 at 2cbc6d6). Task 56(d), comma gem names, see the task line.
- **19:50 (11-27): task 51 done** (BREAKER.md). after48.sh's blind re-run waits for rolls-ab2 to end (its busy check counts any container). rolls-ab2: 12 of 16; typical reversed: RoA 1.55M, Ice Shot 2.87M (keep Mageblood), Rapid Shot 5.65M, Bonestorm 6.80M (drop it).
- **18:30 (11-27): rolls-ab2, best roll in all 3 orders done (8 of 16), all wear Mageblood.** Boss as is / reversed / rotated: RoA 2.65M / 1.30M / 0.65M, Ice Shot 2.34M / 2.15M / 2.56M, Rapid Shot 8.12M / 8.97M / 6.23M, Bonestorm 11.31M / 13.59M / 9.30M. Best of 3: 2.65M, 2.56M, 8.97M, 13.59M. Typical roll's 2 new orders next (8 builds).
- **16:10 (11-27): rolls-ab done, 8 of 8, "as is" order (~/rolls_ab/rolls_ab.json).** Typical vs best, boss / EHP: RoA 1.86M / 28.5k vs 2.65M / 8.4k (keeps Mageblood); Ice Shot 2.56M / 11.1k vs 2.34M / 37.5k; Bonestorm 3.88M / 15.1k vs 11.31M / 10.6k; Rapid Shot 5.10M / 9.3k vs 8.12M / 11.2k (all three drop Mageblood). So a typical roll drops Mageblood in 3 of 4 and boss damage moves -30% / +10% / -66% / -37%, single order each: not a verdict. Running: ~/rolls_ab2.sh (container rolls-ab2, 2 cores; rolls_ab.py --orders on branch rolls, 97b7e5d) adds reversed + rotated for both rolls (16 builds, several hours, estimate) -> ~/rolls_ab2/rolls_ab.json. Judge per spec on best of 3 orders, best roll vs typical.
- **15:30 (11-27):** rolls-ab 7 of 8 (Rapid Shot typical left). Typical vs best, boss / EHP: Ice Shot 2.56M / 11.1k vs 2.34M / 37.5k, drops Mageblood; Bonestorm 3.88M / 15.1k vs 11.31M / 10.6k (boss -66%), drops Mageblood; RoA keeps it (-30% boss, EHP x3.4). Single order each, and other gear means another tree (task 42's path luck), so Bonestorm's -66% may be partly luck: check its spec in 3 orders before quoting.
- **15:00 (11-27):** rolls-ab 5 of 8 (boss DPS / EHP): best roll RoA 2.65M / 8.4k, Ice Shot 2.34M / 37.5k, Rapid Shot 8.12M / 11.2k, Bonestorm 11.31M / 10.6k; typical RoA 1.86M / 28.5k (boss -30%, EHP x3.4) and still wears Mageblood. One typical row only: no verdict. 51: 0.1's PoB v0.12.2 matrix done 14:43, stack running.
- **14:05 (11-27):** nothing new started: the server is full (task 51's old-patch scans, 6 cores, at 0.1's PoB v0.12.2 matrix after 0.5.0's three scans; rolls-ab, 2 cores, 1 of 8 rows: Rain of Arrows best roll 2.65M). Every open task waits on these, on Kyle (57's roll question queued in pending.txt for 8 am Mazatlan) or on the PC. Looked at 14's 'mapping combos' and put it off: a setup-then-payoff cycle doesn't fit packs that die in one or two hits, and the one part that does fit (a payoff applying its own ailment on mapping enemies) needs CPU to measure. Next session: read rolls-ab when it's 8 of 8, then 51's grade.
- **08:20 (11-27): task 56 (sweep findings, Whetstone).** 48's scan done 05:42; nightly sweep (sweep-1-7) running, after48.sh waits for it. (a) Culling: branch `cull`
  (worktree ~/phaph_cull, engine 2026-11-27.1): mapping culls at 10% not 35%; ~/cull.sh = suite (cull-tests, 2 cores, ~/cull_tests.log) -> merge, deploy, push
  (~/merge_cull.log). (b) 'made-up gem Fire Spell on Melee Hit' was the check's fault: fixed on main 92a2bfb. (c) Megalomaniac: branch `enchants` (~/phaph_ench,
  test_pob_fixes 20 passed): after cull lands, merge main into it, add a cull unit test, full suite, deploy 2026-11-27.2.
  08:15: PoB does apply Megalomaniac's notables (7 of 59 sample picks change a bare Spark build, e.g. Potent Incantation x1.213): only the card text was wrong.
- Task 37's queue waits for the old-patch scans (0.2 matrix, then 0.4), so it starts late.
- **Task 42 (12:40):** Rain of Arrows Invoker: 849k boss as is, 3.46M with slots reversed (same spec, x4.1). Cause, part 1: once
  worn, a unique is never checked again (BREAKER.md). Fix on branch `revisit` (worktree ~/phaph_revisit, not pushed or
  merged; 1 new unit test passes): gear._revisit_uniques. ~/revisit_ab.sh waits for the path-luck container, then runs the
  same 12 builds on the branch (~/path_luck_revisit.log, ~/revisit_out/path_luck_revisit.json), then the full suite
  (~/revisit_tests.log). Next: compare both reports (`path_luck.py report`); judge on spread AND level per spec. If the
  "as is" builds rise and nothing falls, merge and deploy. If the spread stays > 10%, do best-of-two starts.
- Task 41 A/B: quiver +43-46%, focus +64-79% (search-style); suite running. 0.3 condition graded (3.6 missed; 1 real, 34 false).
- Task 40: 0.1 stack scan judged (Archmage real, Irongrasp false alarm); 0.3 scans running.
- Task 40: 0.2 condition false alarms judged (2 real, 25 false, 12 unjudged; tools/old_skill_verdicts.py does 0.3+ the same way).
- Task 40 runs now from ~/old_all.sh (2 cores, log ~/old_patch.log): stack 0.1, then 0.3 (condition, matrix, stack),
  matrix 0.1 + 0.2 again (the first 0.1 matrix was invalid: custom mods never applied), 0.4. Grade: tools/grade_old.py,
  then false alarms of matrix / stack pieces: python3 engine/tools/old_verdicts.py (next patch's PoB text; unchanged =
  false alarm, changed = read the lines) -> old/verdicts.json. 0.5 gets no case set: its known broken builds (5.1-5.7)
  are copies, charge loops and bugs PoB can't calculate, so there is nothing to grade there; left for 40 after the
  scans: the grade, ordinary builds (false-alarm check), the launch-day rehearsal timing.
- weapon_finalists.py now builds 3 finalists beside the next search (--builds; takes effect at the next run, speed not
  measured yet; the run going now is the serial version).
- **Leads now:** none to quote: every full-build number before engine 2026-11-23.5 needs a re-run (Bonestorm Lich +35%
  included). Invoker elemental crit = known (rediscovered blind).
- **Kyle 2026-11-24:** endgame pick trimming: leave as is. Lodestone claim and page fixes: Claude's call, done (task 32). Leads need more than one full build.
- **Done 2026-11-20 (session):** task 12 written up (BREAKER.md); PoB gap fixed (Oracle Forced Outcome + Maligaro's
  x2.73 -> +2%); sweep chown fix (tonight's 10 pm sweep should record hung builds).
- **Plan (agreed with Kyle 2026-11-22):**
  - Sun 22 (rest of day): rank_check lands -> does a light Uber stage rank skills like the full one? -> task 36:
    endgame-first pick + leveling rule (endgame skill from Act 1 if it works, else max 3 same-theme skills, swap on
    unlock when clearly better) -> tests -> deploy. Unlocked blind run going overnight (~12 h).
  - Mon 23: (done 01:30: Bonestorm release time -> -39% vs Comet, lead fixed) Bonestorm's release time (BREAKER.md step 2: USAGE_LIMITS releases/s = 1 / (1/HitSpeed + 6/Speed),
    tests, deploy; then re-check its lead build vs Comet and the unlocked blind run's Bonestorm rows); write up the unlocked blind run (vs 7/69 per ascendancy); queue task 37 (per-ascendancy scans without
    class rules); new skill leads from it through the full-build bar (34); Bonestorm per-spike sanity check.
  - Tue 24-Wed 25: (playbook done early: BREAKER_PLAYBOOK.md, 2026-11-23) patch-notes gaps (keystones, rule changes, base items); Whetstone class-rule cost
    for Kyle.
  - Thu 26-Fri 27: week 2 leftovers (mapping chain reactions, 3-piece combos if worth it), build speed (exposure
    step cost), Mobalytics leveling-skill counts (laptop session). Usage resets Fri 5 am Mazatlan.
- **Open check:** guide.score_combo's setup DPS reads the same as the main skill (weapon set 2 group); see Credit plan.
- **Server time (Kyle 2026-11-23):** Lodestone first. The nightly Whetstone sweep is one rotating fifth of the
  ascendancies on weekdays (~3-4 h) and all 23 on Saturday nights (~17 h) (~/routines/nightly_sweep.sh).
- **Rules that matter:** no website front-end work for now; Lodestone first; ntfy only per memory rules; heavy jobs
  `--cpus 6` and via the Breaker queue; cron times are Berlin (server clock).
- **Waiting for Kyle:** nothing blocking.

- **20:30 (11-27): task 57's 3-order A/B done** (engine/data/rolls/rolls_ab_3orders.txt): typical vs best roll, best of 3, boss -30% / +12% / -37% / -50%; typical keeps Mageblood in 3 of 12 rows. Waits on Kyle (Waiting for Kyle). Running: blind51 (task 48 blind re-run, 6 cores, started 20:28, ~/blind51.log; 4 of 23 by 23:00, ~36 min each one after another, so done ~10:30-11:00 Berlin 11-28 (estimate); after48.sh commits it). 01:00: 7 of 23 in, Bonestorm (Staff or Wand) is #1 in all 7 (Infernalist, Blood Mage, Lich, Abyssal Lich, Deadeye, Pathfinder, Titan). In the write-up, check whether that is the skill or our Bonestorm model (release-time estimate, 20 spikes + explosion all on one boss, BREAKER.md ~line 985) before calling it a find.

- **03:15 (11-28): blind51 at 10 of 23, Bonestorm #1 in all 10, same as the 11-23 run** (engine/tools/blind_diff.py old.json new.json). Changes vs 11-23: Bonestorm on a Wand now
  ~0.9-1.1x the Staff (was ~0.45x: task 41's focus), Earthquake One Hand Mace in the top 3 on 6 of 10 (second weapon / shield), Comet and Coiling Bolts out of the top 3. Not a find
  by itself: these are search scores, and task 38 measured the search over-rating Bonestorm x1.83 vs its full build (Rapid Shot x0.41). The Saturday sweep (cron 05:00)
  waits for blind51's container (breaker_queue.sh line 50), so it starts ~10:30 and runs ~17 h (estimate): the server stays full until ~Sun 03:30.
  Next: when after48.sh commits blind51, run blind_diff on all 23, write it up in BREAKER.md (task 48 closes), then 38's finalists re-run after the sweep.
- **10:20 (11-28): task 48 closed** (BREAKER.md). Bonestorm #1 23 of 23; ladder top 3 found 0 of 69 (11-23: 5). The Saturday sweep started 10:2x (sweep-0-1, ~17 h, estimate). Next: task 38's finalists re-run after the sweep; 57 waits on Kyle.
- **11:00 (11-28): task 38's finalists re-run queued: ~/finalists51.sh** (setsid, ~/finalists51.log): waits for a free server (after the sweep), freezes main in ~/phaph_38, all 17 weapons, top 2, best of 3 orders, 6 cores -> data/breaker/finalists_51.json / .txt, commits. Run time not measured for 17 weapons with 3 orders (many hours, estimate). Then: rank by full builds, compare with finalists_offhand / finalists_orders, read 34's candidates from it.

# Unattended task list (Kyle away 2026-11-18 to ~11-20, on phone and laptop)

The "Whetstone server" session works through this list on its own, top to bottom, until the usage limit (resets
Friday ~5 am Mazatlan). Kyle wants to use the remaining usage fully: keep going task after task. Kyle can watch and
steer from the Claude app (Remote Control).

## Credit plan until the Friday ~5 am reset (Kyle, 2026-11-19) -- OVER
**2026-11-21, Kyle: "We should have something going constantly."** keepalive.sh now nudges an idle session every
30 min (skips only if the session was active in the last 20 min), also while server jobs run. Keep the server busy:
when a task needs a long run, start it through the Breaker queue and work on a light task meanwhile. The old notes
below are history.
Usage is nearly out. Automated jobs carry the work; Claude check-ins stay tiny:
- Running unattended (no Claude): `combo_scan.py ailments` (container whetstone-ailments, ~2 h, writes
  engine/data/breaker/combos_ailments.json in ~/phaph, not committed yet), then ~/lodestone_chain.sh after the
  current queue: blind test (task 7), conditions_asc + matrix_asc fresh (task 12), each committed by the queue.
- keepalive.sh (2026-11-19 night): no nudge while any queue/chain/engine job runs, and at most one nudge per 4 h.
- On a keepalive: run status.sh once. If jobs are still running, stop there (no new work). When the ailment scan
  has finished: commit its json + `ailments-report` text, add the top payoffs to leads.json, then stop.
- Bigger tasks (14 rest, 15, 16) wait for the reset.
- Done 2026-11-20 (night_sweep.sh chowns the results file back after each build). Was: the sweep's results file is written by Docker as root, so the host-side timeout handler can't record
  hung builds (chmod'd by hand 2026-11-19; make night_sweep.sh run the container as the host user).
- Combo play style (engine only, not deployed) tested 2026-11-19: Rend Titan end + Armour Breaker on weapon set 2:
  boss 59,214 -> 72,621 (+23%), break 1.4 s, up 90%. To check after the reset: score_combo's setup DPS equals the
  main skill's (set_main on a weapon set 2 group may not switch the calc), so the break rate may be Rend's.

## Rules
- Read CLAUDE.md, BREAKER_ROADMAP.md, BREAKER.md, PC_TODO.md first, and your memory notes (pc-server-split,
  phone-notifications, in-game-tests).
- One task at a time. For each: do it, run the relevant tests (full suite before any engine deploy), commit with a
  clear message, push, tick it here with one line of what changed.
- Engine deploys (`docker compose up -d --build app` in ~/phaph) only with all tests green; bump ENGINE_VERSION. The
  site shows "rebuilding the forge", and only Kyle and friends use it, so a restart is fine. Page changes deploy when
  pushed (Cloudflare Pages): check them in a browser first if you can, bump PAGE_VERSION.
- Heavy runs: `docker run --cpus 6`. Don't touch the Breaker queue running from ~/breaker (status.sh shows it); add
  jobs after it finishes, never stop it. Never start a second tunnel.
- Phone (ntfy, topic in ~/phaph/.env): only for a finished milestone, an in-game test request, a decision you need,
  or something broken. Never 10 pm - 8 am Mazatlan (write to ~/routines/pending.txt instead). Short lines.
- A decision that is Kyle's (product direction, publishing anything publicly): write it under "Waiting for Kyle" below,
  ping once, and move on to the next task.
- If a task is blocked or too big, write why, split it, move on.

## Tasks
### Whetstone (from the 2026-11-18 A-to-Z sweep, PC_TODO.md)
1. [x] Spirit overdrawn at Uber Endgame on 17 of 22 sweep builds (-80 to -120): find why the safety net misses the
   "end" stage and fix. Test on 3 ascendancies.
   Done 2026-11-19: Uber uniques that grant spirit skills (The Coming Calamity: 3 heralds) overdrew spirit; the safety
   net only knew optimiser-picked buffs. Gear scoring now punishes overdrawn spirit, kit_out trims supports on spirit
   skills instead of overdrawing, and a new runner `fit_spirit` turns off what still doesn't fit (after gear and at the
   end). Deadeye/Amazon/Lich/Stormweaver end + Titan act2: all fit now (+10 to +100 left).
2. [x] Attribute shortfalls (Int 43 of 45 for Loreweave + Ornate Ringmail at Interludes; Int 31 of 40 for support gems
   in Act 1): the gear/support picks must meet requirements at each stage.
   Done 2026-11-19: each support needs 5 of its colour's attribute summed over all skills, and fit_gems could only
   lower gem levels: it now takes supports of the short colour off extra skills first (noted on the build). A unique
   the character can't equip is skipped in the final gear pass, and goes back to a rare if re-balancing the rares
   takes its attribute away. Oracle/Blood Mage/Titan/Witchhunter campaign stages: no shortfalls (Titan interludes
   86k -> 62k DPS without the Loreweave it couldn't wear).
3. [x] Usage limit for Detonate Dead (needs a corpse each cast; bosses leave none) in runner.lua USAGE_LIMITS, like
   Hexblast; check Ember Fusillade too. Detonate Dead won Blood Mage, Lich, Oracle, Shaman.
   Done 2026-11-19: Detonate Dead capped at 0.25 casts/s against bosses (a corpse from adds every ~4 s, estimate),
   uncapped on maps. Lich round-1 boss DPS 145k -> 31k: behind Bone Cage and Ember Fusillade now. Ember Fusillade
   checked, no limit: PoB ignores both its 10-ember cap + 1.3 s delay (~x0.7) and +5% more per ember fired (~x1.5).
4. [x] Build speed: every build takes 24-36 min on the PC, ~45+ on the server; Gemling Legionnaire timed out. Profile
   one build, cut the slowest steps without losing quality (compare DPS before/after on 3 builds).
   Done 2026-11-19 (profile only, nothing shipped): Uber Endgame stage, Deadeye, 827 s on 2 cores: kit_out 303 s
   (1,725 PoB calls: supports for marks, heralds, movement), passive tree 110 s, gear 103 s, main supports 97 s,
   triggers 72 s, jewels 46 s. A lighter beam for kit_out (1 / top 5 vs 3 / top 15) gave the same DPS on Deadeye,
   Lich, Titan but saved only ~3%: the cost is screening every fitting support per extra skill, not the beam.
   Next idea (Whetstone, when it's a priority again): screen extra skills only on supports made for their kind
   (fit_supports' lists), or reuse one screen per skill across stages. Stages already run in parallel, so wall time
   is the slowest stage on enough cores.

### Breaker (the game plan, BREAKER_ROADMAP.md)
5. [x] Matrix within-family report: compare each unique's gain with skills of the same family (same skill types /
   weapon), not all skills, so "best-in-slot for crossbows" isn't flagged and true one-skill interactions are. Apply
   to data/breaker/matrix.json and matrix_asc/ (being filled by the queue).
   Done 2026-11-19: `matrix_scan.py report` compares each gain with the skill's family (same kind, same weapon for
   attacks, a shared damage type) and lists pieces strong on 6+ skills separately as best-in-slot. matrix.json:
   141 flags -> 17 true one-skill interactions (Wildsurge on storm/plant skills, Temporalis on Detonate Minion,
   Blueflame Bracers on Skyfall, Snakebite on Hexblast...); all files in data/breaker/matrix_family.txt.
   **Found on the way: the per-ascendancy scans never had ascendancy passives** (round-1 builds take no tree), so
   every ascendancy of a class read the same (matrix_asc and conditions_asc). Fixed (breaker.ascendancy_passives);
   both need a re-run once the queue is free (queued below as task 12).
6. [x] Breaker page on the website, called **Lodestone** in public (Kyle 2026-11-18: "Breaker" stays the internal
   code name): an unlisted page (phaphofbuilding.com/lodestone.html, no link from the home page,
   noindex) showing the latest Breaker results in plain English: leads with status (to test / confirmed / dead),
   condition payoffs, unique and keystone interactions, the combo finder's top combos, and what's queued on the
   server. Data from a new API endpoint reading the committed Breaker files. Same look as the main site. Kyle checks
   it from his phone; making it public waits for Kyle (put it under Waiting).
   Done 2026-11-19: phaphofbuilding.com/lodestone.html (noindex, no link from the home page). Leads with status
   (curated in engine/data/breaker/leads.json: 6 to test, 1 confirmed, 1 rediscovered, 2 bugs fixed, 1 explained
   away), top combos, condition payoffs, one-skill interactions (+ best-in-slot list), multiplying pairs, and the
   server queue. API GET /lodestone/data (api/lodestone.py) reads the Breaker files mounted read-only from the
   server repo, so a pull updates it without a redeploy. Engine 2026-11-19.4.
7. [x] Blind test against poe.ninja's top builds. Done 2026-11-21: first true per-ascendancy run, 3/20 of the
   ladder's top skills found (Comet, Ice Shot, Rend), Spearman +0.25; misses written up in BREAKER.md (setup skills
   counted as main, Druid weapon rule, Huntress spear skills, no infusions). Follow-ups: tasks 20-22.
8. [x] In-game test requests: write TESTS.md entries for the strongest leads (Leopold's Applause penetration below 0;
   "not consumed" charge sources adding to 100% for Flicker Strike; Hexblast's real cast rate), each with the PoB
   code, what to buy, what to do, what result confirms or kills it. Ping Kyle once when TESTS.md is ready.
   Done 2026-11-19: TESTS.md with 5 requests (Rapid Shot + Fresh Clip II; Rapid Shot + Rampart Raptor, new lead;
   Leopold's below-0 penetration; Hexblast detonation rate; Ember Fusillade), codes in ingame/. "Not consumed"
   charges: dead (all sources ~45%). Correction: the pairs scan stacks uniques on top of the slot's own item, so
   Leopold's is worth +4% worn for real, not +38%.

### Whetstone features Kyle asked for
**Deferred 2026-11-19 (Kyle: no more website front-end work for now; focus on Lodestone).** Engine parts that
Lodestone uses are kept; page edits for 9 and 10 are shelved in design/pending_ui_style_howplay.patch.
9. [x] (12-05: live, page 2026-12-05.1; Kyle lifted the front-end pause) Build style choice on the forge: One button / Combo setup / Best (default), using the combo finder.
10. [x] (12-05: live, page 2026-12-05.1) "How you play" card at the top of every build: Mapping: skill(s) | Bosses: skill(s) (+ "swap to weapon set 2"),
    or "one skill does both" and why.
11. [ ] (12-05: average roll done since engine 2026-12-02.1 typical rolls; left: legacies to hunt for + swap line) Mageblood: judge by an average random roll; list legacies to hunt for; swap line for ticked goals ("Hunting
    for loot? Legacy of Gold (+45% rarity) can replace Stibnite: -X% toughness").

12. [x] (done 2026-11-20: written into BREAKER.md; found and fixed a PoB gap, Oracle Forced Outcome + Maligaro's x2.73 -> +2%) Re-run the per-ascendancy condition and matrix scans with ascendancy passives (fixed in task 5) once the
    Breaker queue is free: `JOBS="conditions_asc matrix_asc"` from ~/breaker after a pull.

### Lodestone build-out (added 2026-11-19, after Kyle's note)
13. [x] Pairs scan fix: a unique tried as a pair must replace the slot's current item, not stack on top of it
    (Leopold's looked +38%, is +4% worn). Rescore the existing pairs.json report with the slot's item removed.
    Done 2026-11-19: the bench empties a unique's slot first (runner clear_slots / restore_slots); `breaker.py
    rescore` redid the report worn (pairs_worn.json). Leopold's + Fire Penetration still +31% (Leopold's alone +4%):
    the below-0 lead holds. Maligaro's + Pinpoint +42%. Most other pairs were the stacking artefact (Rondel + Considered
    Casting +52% -> -16%). The Lodestone page shows the worn numbers.
14. [ ] (ailments done 2026-11-19: Dark Effigy + poison +69%, the only strong one vs a pinnacle boss; Lightning
    Conduit's shock can't be kept up on bosses. Left: immobilised family for Siege Cascade, mapping combos.) Combo finder, more condition families: Shocked / Electrocuted / Frozen / Poisoned / immobilised (Siege
    Cascade, Dark Effigy, Lightning Conduit), each with its own setup rate and uptime model.
15. [x] (2026-11-22: (a) Thundergod's Wrath + Fire Spell on Melee Hit; (b) trigger_scan.py, 51 feeders, best 0.13
    casts/s vs a boss at mid gear, no lead; endgame Supercharged Slam ~1/s = the known Mjölner build; (c) 2 mapping kill
    chains in leads.json; BREAKER.md) ((a) done 2026-11-21: Thundergod's Wrath + Fire Spell on Melee Hit in triggers.py, energy on every hit with
    the threshold ratio; (b) tools/trigger_scan.py built, full run going (~/trigger_scan.sh,
    writes data/breaker/triggers.json/.txt, not committed yet); (c) loop graph done: 2 mapping chains in
    leads.json (Bursting Fen Toad, Earthbound); next: read triggers.txt, (d) leads from feeders) Trigger and loop detector (roadmap week 2): from the text scan's group D lines, find skills/supports whose
    triggers can feed each other; estimate the rate; leads + test requests.
    Plan (2026-11-20): build on engine/triggers.py (energy maths for Cast on Critical / Elemental Ailment, numbers in
    data/trigger_rules.json). (a) add the other meta gems from PoB data (Cast on Dodge, Minion Death, Block, Melee
    Kill, Melee Stun, Charm Use) to METAS + rules; (b) new trigger_scan.py: for each meta gem, the cheapest feeder
    skill (energy per second per point of investment) and casts/s of a big spell, flag > 1 cast/s from a level-1
    feeder (the Cast on Freeze Comet shape); (c) loop graph from text_scan group D lines: a triggered skill whose output
    is its own trigger's event (crit, kill, ailment, minion death) = self-feeding, check against the 0.4/0.5 rule
    "triggered skills generate no energy"; (d) leads.json + TESTS.md for anything over the bar.
16. [x] (2026-11-22: tools/lead_builds.py builds a lead around its pieces + the same build without them; Leopold's
    pair -10%, Maligaro's pair +7% in full builds: both dead. It is now the bar for a lead) Leads to full builds: the top Lodestone leads become full Whetstone guides automatically (anchor the piece),
    saved with their codes, so test requests come with a complete build.

17. [x] (2026-11-22: done. Cloudflare Pages deploys from main (Kyle switched it); ~/phaph and ~/breaker on main;
    the old branch is retired with a README pointing to main) (2026-11-22: main fast-forwarded to the branch; ~/phaph pushes to BOTH branches (remote.origin.push x2); docs
    updated. Left: ~/breaker the same once the queue is idle, then local checkouts to main; old branch README after
    Kyle switches Cloudflare Pages) (after the reset, when no queue job is running) Rename the working branch to `main` (Kyle agreed
    2026-11-19): merge claude/poe2-shadow-build-mobalytics-85ym0e into main, push, switch ~/phaph and ~/breaker to
    main, update scripts that name the branch (grep the repo + ~/routines), set the old branch's README to point at
    main. Kyle then sets Cloudflare Pages' production branch to main; keep pushing the old branch too until he has.

18. [x] (2026-11-20: Ember Fusillade limited to 10 embers per cast-then-wait volley; suite, deploy and blind
    re-run chained in ~/after_ef.sh) FIRST after the reset: the blind test (engine/data/breaker/blind.txt) picked Ember Fusillade on all 23
    ascendancies, so it found only 2 of the ladder's top 20 skills (Spearman +0.16). Ember Fusillade is a modelling
    bug, not a lead: give it a usage limit (10 embers per cast cycle, 1.3 s launch delay) like Hexblast, then re-run
    the blind test (queue job `blind`, delete blind.json first).

19. [x] (2026-11-22: Bench replaces the weakest support; Leopold's + Fire Pen +31% -> +16%, Maligaro's + Pinpoint
    +42% holds; pairs_weakest.json, leads.json, TESTS.md) Fairer pairs numbers: `breaker.Bench` adds a support as an extra gem
    (a socket the build doesn't have); make it replace the skill's weakest support instead, then `breaker.py rescore`
    the leads (Leopold's + Fire Penetration +31%, Maligaro's + Pinpoint +42%) and update leads.json / TESTS.md.
    Optional: also compare a damage-only rare in the unique's slot (our rare balances damage and defence).

20. [x] (2026-11-21: tried Staff + Sceptre for Druid, made the blind test worse, reverted; engine 2026-11-21.3;
    see BREAKER.md: Tornado/Entangle/Wolf Pack score low in round 1, folded into task 22) Druid weapons (from the blind test): data/class_weapons.json gives Druid only Talisman, so Tornado, Entangle
    and Wolf Pack (the ladder's Druid skills) never reach a Druid search. Make Druid intended = Talisman + Staff,
    close + Wand, Sceptre; re-run the blind test for Oracle, Shaman only (`--only Oracle,Shaman`).
21. [x] (2026-11-21: partners.apply_infusion: Ice Nova + Frost Bomb x1.16, Arc + Orb of Storms x1.06; runner
    set_part; found task 26 on the way) Infusion family in the combo finder: Frost Bomb, Orb of Storms, Powered by Verisium (GeneratesInfusion) feed
    Comet / Spark / Arc. Model the infusion rate and the payoff skill's gain; the blind test should then find Arc,
    Ice Nova and the setup skills as part of a combo.
22. [x] (2026-11-21: Twister x4.2 when it consumes a 3-stage whirlwind from Whirling Slash, a combo we never set
    up; stages never set either (Flameblast x5.45 at max); BREAKER.md; follow-up task 23) Huntress spear skills (+ Druid's Tornado, Entangle, Wolf Pack, task 20): Whirling Slash (12.8% of the ladder) and Twister (10.9%) don't make Huntress' top 10.
    Find why (stages, elemental ground, round-1 setup) in PoB, fix what is a modelling gap, re-run `--only Amazon,
    Ritualist,Spirit Walker`.

23. [x] (23b done 2026-11-21: runner STAGE_RULES, Flameblast/Bonestorm/Supercharged Slam at full stages; (c) = the
    full blind re-run chained in ~/after_stages.sh; Oil Barrage + Wolf Pack checks moved to task 25) (23a done 2026-11-21: engine/partners.py scores Twister through Whirling Slash's whirlwind in every search
    round: x1.23, real but small; BREAKER.md. Left: (b), (c), Oil Barrage, Wolf Pack) Whirlwind combo + stage rules (from task 22): (a) combo finder family "whirlwind": Whirling Slash sets up,
    Twister pays off (PoB config whirlwindStages / twisterCold|Fire|Lightning), setup rate = slashes per stage;
    (b) per-skill stage rules with runner `set_stages` (Flameblast, Bonestorm, Supercharged Slam: stages held per use,
    channel time counted); (c) re-run the blind test for the Huntress ascendancies. Check Oil Barrage's 6.8 uses/s and
    Wolf Pack's companion DPS on the way.

24. [x] (2026-11-21: done from game data + web: Leopold's confirmed; Fresh Clip rediscovered (known); Hexblast and
    Rain of Arrows limits supported; Ember Fusillade, Rampart Raptor, Siege Cascade unconfirmed; Rampart Raptor
    cancels Fresh Clip (no reloads, no stacks). TESTS.md + leads.json) (Kyle 2026-11-21: no in-game tests possible) Check the six TESTS.md leads without the game: game data in
    vendor/PathOfBuilding-PoE2 (Fresh Clip II cap, Rampart Raptor's "Reloaded Recently", Hexblast's half-expired rule,
    Ember Fusillade's cap), then web evidence (WebSearch / api/research.py: wiki, patch notes, Reddit, guides), then
    ladder data. Write the verdict and source under each TESTS.md entry; update leads.json (confirmed / dead /
    unconfirmed); unconfirmed leads keep the cautious number.

25. [x] (2026-11-21: Oil Barrage limited to the spit's rate without Power Charges (x1/4.5); Wolf Pack pack size
    mapped (7 wolves) and minion counts now synced in the search (all minion skills were ranked with 1 minion);
    engine 2026-11-21.6; BREAKER.md) Two round-1 numbers that look off (task 22): Oil Barrage at 6.8 uses/s (Talisman, Druid's top pick, 0.77% of
    the ladder) and Wolf Pack's companion at 1.4k DPS (11% of the ladder). Check PoB's numbers against the gem data
    and web evidence; fix or explain.

26. [x] (2026-11-21: partners.apply_extra_sets adds 12 skills' always-landing second sets in the search: Earthquake
    x13, Glacial Cascade, Essence Drain x2, Coiling Bolts, Bonestorm, Fireball...; left: the finished guide shows set
    1 only, task 28) Extra damage stat sets (from task 21): Frost Darts Explosion, Fireball Firebolts, Ball Lightning / Incinerate
    Ignited Ground, Firestorm bolts, Ember Fusillade Beam, Comet/other: PoB scores each stat set on its own and the
    engine only counts set 1. Per skill (gem text + PoB data): does the set happen on every use (add it, e.g. as a
    second Full DPS group with that stat set) or instead of set 1? Check Incinerate's x11 ground first. Then a blind
    re-run. Likely the biggest ranking fix left.
27. [x] (2026-11-21: partners.apply_exposure; bare Comet x1.04 net, but penetration (Rakiata's Flow) and
    Exposure don't stack, so it loses on our searched builds; BREAKER.md) Frost Bomb as an Exposure setup: it inflicts Elemental Exposure each pulse (ladder 16.8%, the #1 "main
    skill"). auto_config only turns Exposure on when the build's own text says so; model Frost Bomb (and other
    Exposure appliers) as a setup for cold/fire/lightning payoffs (uptime from its duration and 6 s cooldown).

28. [x] (2026-11-21: partners.apply_all used by the search and the guide; the guide's boss DPS includes setups +
    extra stat sets, mapping DPS the extra sets, with a note per setup; left: the PoB export still opens on stat set
    1) (also: partners.py setups (Whirling Slash, Frost Bomb, Orb of Storms) are only in the ranking, not in the
    finished guide's skills: add them as weapon-set or extra skills with their reason) The finished guide counts only stat set 1 (task 26 made the search count the sum): add the extra sets as a
    mirrored Full DPS group (same gems, stat set k) in guide.py so the build page and PoB export show the real total;
    check Earthquake and Coiling Bolts end to end.

29. [ ] (12-06: Gemini web search (Kyle) also found no number; next: 1.0 game files' monster stats on launch day) (2026-11-28: re-searched the web (poe2wiki Freeze, Mobalytics freeze guide, forum 3597221): still no number for the per-freeze threshold rise or its decay; still blocked on a datamine / game files) (2026-11-22: draft rules with sources in data/immobilise_rules.json, all unverified; the blocker: how much a
    boss's threshold rises after each immobilise is not published; 2026-11-22: 3 sources agree it rises and decays back,
    none gives numbers: needs a datamine or game-file source, or the PC's PoB/game files) Immobilise buildup model (from task 14): Freeze, Heavy Stun, Pin and Electrocute fill by damage against a
    threshold (cold vs ailment threshold; physical/melee vs stun threshold; projectile physical for Pin; lightning
    with Electrocute supports), and bosses resist (less buildup, immunity after). PoB gives no buildup output. Find
    the rules with sources (poe2wiki, patch notes), write them to data/immobilise_rules.json like trigger_rules.json,
    then score Siege Cascade (+101% vs immobilised) and other payoffs with time-to-immobilise and uptime.

30. [x] (2026-11-22: all combo leads through the full-build bar: APR +1%, Bonestorm <- Coiling Bolts +11%, Dark
    Effigy + poison +1% (guide now plays ailment combos); BREAKER.md table) (2026-11-22 results: APR self-break +1% (dead), Bonestorm <- Coiling Bolts +11%; left: Dark Effigy + poison
    (needs ailment combos in the guide); lead_builds.py takes a written spec + combo flag; APR Tactician and Bonestorm Lich <- Coiling Bolts
    running (~/lead_builds.sh); Dark Effigy + poison needs ailment combos in the guide first) Full-build bar for the "confirmed" combo leads (from task 16: pairs faded in full builds): Dark Effigy +
    poison (combo finder +69% vs a boss) and the Armour Broken combos. Build each as a full guide with its setup
    (guide combo style) and the plain build on the same engine; keep the lead only if the full build wins.
31. [x] (2026-11-22: patch-notes mode built and graded: 0.5.1 8/8 gems, 0.5.2 2/2 passives blind; left for the PC:
    the ladder side (poe.ninja history); later: keystones, sockets, base items, rule changes) (2026-11-22: 0.5.1 8/8 gems match PoB's update via tools/patch_check.py (6 not blind); passive changes done (patch_node);
    next: a fully blind practice on 0.5.2 (PoB v0.20.0 -> v0.21.0, passive changes), then a skill-heavy patch;
    step 3 done on 0.5.1: 2/2 number changes read right, 16/18 lines not expressible (new stats,
    rules, ascendancy/unique rewrites); next: "add stat" change type, passive changes, a bigger patch; step 3 plan: practise on 0.5.1: PoB v0.18.0 (before) vs v0.19.0 ("Update skills with 0.5.1
    changes"); notes at poe2db.tw/Version_0.5.1. Needs two more change types first: per-level gem fields (Repulsion's
    wave base crit 6%) and support restrictions (Cold/Fire/Lightning Attunement, Ice Bite I no longer attack-only).
    Then: PoB v0.18.0 in a second vendor dir (setup.sh POB_REF), our 0_5_1.json applied, compare changed skills' DPS
    with v0.19.0. Ladder check needs poe.ninja (PC). step 2 done 2026-11-22: PATCH_FILE applies a changes file in every PoB process; breaker_day.sh PATCH=...;
    step 1: runner patch_gem / patch_reset; plan in BREAKER.md: changes file, PATCH= in the day
    run, practice on PoB's commits around a past patch) Patch-notes mode, practice run (roadmap week 3): take a past patch (0.3 -> 0.4 or 0.4 -> 0.5): its notes ->
    the exact number changes -> apply them to the current data (custom mods / gem stat edits) -> scan -> compare our
    "this got broken / nerfed" calls with what happened on that patch's ladder. Start: what engine/tools/
    breaker_day.sh already does, then a notes -> changes parser (Claude reads the notes; changes as JSON).
32. [x] (2026-11-24, Kyle's OK: text fixes and the narrower claim on the page; single-full-build leads re-labelled) Lodestone page text: leads marked "unconfirmed" show without a colour and the intro still says "needs
    checking in the real game" (front-end paused: ask Kyle before touching the page; put it under Waiting).

33. [x] (2026-11-22: cause = auto_config gave every armour-breaking plain build "always Fully Broken"; now only when it
    breaks a boss in <= 1.33 s; combo leads to re-run (task 30)) Combo builds read ~2x weaker before the combo (task 30): APR Tactician combo build: combo 2.39M vs 1.79M
    "alone" inside it, but the plain build is 3.92M. So the combo path changes the build itself (gear / tree /
    supports / boss setup) or score_combo's "alone" leaves something out. Diff the two builds (lead_builds/ codes:
    supports, gear, tree, config) and fix; then re-run the combo leads. Until then combo leads stay unconfirmed.

34. [ ] (00:50 UTC 12-03, server: the live engine's PoB data has Runeseeker's Call (Data/Uniques/wand.lua: Runic Fork, 5 sockets, runes only, 200% increased effect of socketed runes, grants The Stars Answer). Not run: our Skyfall Infernalist with it in place of its wand (a build run, needs rune choices).) (12-02 later, PC: Runic Fork is a wand: poe2db class Wands, metadata Weapons/OneHandWeapons/Wands (FourWandUnique2). Not checked: whether our engine's PoB data has Runeseeker's Call, or how our Skyfall build does with it instead of its wand. Full-search cross-check: Infernalist 7,057 of 124,082 (5.687%), Skyfall 0.380% of all characters in any slot. Ladder read itself not redone (01:54 UTC one stands). Left: Earthquake patch count.) (12-02: ladder check done (leads.json Skyfall 'ladder'): Infernalist 7,070 on Forbidden Rites, Skyfall 81; top 5 Skyfall Infernalists are crit, 0 of 5 mainly ignite, all on Runeseeker's Call; ~27% of top Infernalists get >=30% from ignite, ~8% mainly ignite (estimate, n=59). Nobody runs our 84%-ignite Skyfall: ladder can't say unfound vs worse in game. Left: whether Runic Fork counts as a wand; Earthquake patch count.) (11:15 11-30: Skyfall web evidence in leads.json 'evidence': Blackflame and Infernalist ignite are known strategies; no Skyfall guide found; the find would be the carrier. Next check (PoB, no build run): does the Skyfall build still count fire pen / exposure on a Blackflame (chaos) ignite.) (11:40 11-30: checked: the build has no penetration or exposure at all, so that worry doesn't apply. Still open: the hand-picked rolls (task 57, Kyle), and whether ladder players run crit-ignite Infernalist (poe.ninja, from the PC).) (07:40 11-30: Earthquake Titan (1H Mace) 9,179,171 vs Supercharged Slam Titan 6,796,667 boss, best of 3 (+35%; worst vs worst +51%; mapping 7.71M vs 3.59M), engine 2026-11-30.1 code, data/breaker/lead_builds_67, leads.json full_build. Not a clear win: at 4 patches on one boss (geometry estimate) it'd be ~5.6M, below Slam. Lead stays unconfirmed; evidence checks only if the patch count around a boss can be pinned down. Left in 34: Skyfall's open checks.) (05:25 11-30: Earthquake baseline is now Supercharged Slam Titan (Two Hand Mace; Earthshatter and Boneshatter rely on payoffs the engine doesn't count). ~/eq2.sh waits for quake-tests, then builds both on the quakecap code (3 orders, 2 cores) -> data/breaker/lead_builds_67, ~/eq2.log; commit it and write the full_build line.) (05:30 11-30: Earthquake Titan vs Earthshatter: 13,012,339 vs 930,318, invalid both ways (leads.json): Earthquake's Aftershock was counted on every slam (task 67 fix), Earthshatter's spike shatter isn't modelled. Next: rebuild Earthquake on 2026-11-30.1 vs a fully counted baseline (Supercharged Slam or Boneshatter Titan).) (04:05 11-30: Skyfall Infernalist 32,006,766 vs Comet Infernalist 10,121,082 boss, best of 3 orders (+216%; worst vs worst +73%; mapping 23.0M vs 7.8M): a lead by the bar; committed 9d21abc. Open: why 2x the task 38 finalist's 15.9M (boss skill on set 2? engine .3 vs .5?), hand-picked Grip/jewel rolls, evidence checks (TESTS.md). Earthquake vs Earthshatter running (leads34).) (03:30 11-30: Skyfall's 84% ailment share is its own ignite: crit-ignite stack via Infernalist's Bringer of Flame, magnitude x7.37, crit multi 8.37; no PoB bug seen; details in leads.json 'check'. leads34 running, nothing logged yet.) (02:10 11-30: from task 38, Skyfall Wand #1 (15.9M), Earthquake One Hand Mace #3 (13.0M), Coiling Bolts Staff #12 (4.4M, 85% of it is Bonestorm: not a Coiling Bolts lead). Added as skill leads in leads.json: Skyfall Infernalist (Wand) vs Comet Infernalist (Staff, 14.6% of ladder); Earthquake Titan vs Earthshatter Titan (One Hand Mace; 1.13%, the most played mace main skill: all mace skills are rare). Specs without boss_skill on both sides. Running: ~/leads34.sh (container leads34, 2 cores, live engine 2026-11-29.5, 3 orders per side) -> data/breaker/lead_builds_orders, ~/leads34.log, then the report. Then: write full_build lines in leads.json, commit; evidence checks (TESTS.md) only for a clear win.) (2026-11-28: new under-1% top-3 skills from blind51: Skyfall Wand (0.40%), Earthquake One Hand Mace (0.16%), Coiling Bolts (0.22%); task 38's finalists re-run (best ~2 skills per weapon type, full Uber builds, best of 3 orders) builds these anyway: read them from it, no separate run) (2026-11-22 first 3: Bonestorm 2x Comet (holds), Rain of Arrows -43% vs Ice Shot, Wind Serpent's Fury -11% vs
    Lightning Spear; rest after the full blind re-run) Skill leads through the full-build bar (from tasks 16/30: interaction leads fade, a strong skill survives):
    after the full blind re-run, for each skill it ranks top 3 while under 1% of the ladder plays it (Bonestorm, Wind
    Serpent's Fury, Rain of Arrows, Supercharged Slam...), a full Uber Endgame build (lead_builds.py with a written spec)
    vs a full build of a skill the ladder plays a lot on that class (Comet, Spark, Lightning Spear, Ice Shot...). A
    lead = our skill's full build clearly beats the popular one; then evidence checks (TESTS.md) like Bonestorm's.

35. [x] (2026-11-23: answered by 36: the search's #1 was the best full build on 2 of 6; light builds wrong on 3 of 5;
    the endgame pick uses full Uber builds) (2026-11-22: tools/rank_check.py; ~/rank_check.sh queued after the lead builds: top 3 of Deadeye, Titan,
    Amazon, Tactician, Martial Artist, Oracle as full Uber builds, ~6 h -> data/breaker/rank_check.json) Search vs full build disagree (from task 34): the search's #1 Deadeye skill (Rain of Arrows) is 43% weaker
    than Ice Shot once both are full Uber Endgame builds (657k vs 1.15M). The search ranks on a mid-game build with a
    quick tree; the guide's gear, jewels, supports and endgame stage reorder skills. Measure how often the search's
    top pick isn't the best full build (top 3 finalists per ascendancy as full end-stage builds, a sample of 5-6
    ascendancies), then decide: a final "full build of the top 2-3" round in generate (cost: ~20 min per build on 2
    cores, so maybe only the Uber stage, light), or a better ranking stage. Whetstone quality, not just Lodestone.
    Design notes (2026-11-22, while the check runs): build_guide already runs the 7 stages in parallel, so the
    site's wall time is the slowest stage. Option A, "decider round": after the search, build the Uber stage for
    the top 3 skills in parallel (3 extra end-stage builds, ~+15 min wall time on 8 cores), keep the winner, then
    the other stages for it only (its Uber stage is reused). Option B, cheaper: the decider round on a light end
    stage (one tree pass, no jewels) if that orders skills the same as the full one (check on the rank_check
    data). Option C: make the search's own ranking stage closer to endgame (end-stage gear and tree depth) and
    accept the cost on every candidate: more expensive than A. Recommend A, or B if it ranks the same.

36. [x] (2026-11-23: live since engine 2026-11-22.1 (ENDGAME_DECIDER + LEVELING on). End-to-end Deadeye: picked
    Poisonburst Arrow (Uber 2.57M boss / 6.37M map) over Ice Shot and the search's #1 Rain of Arrows (657k); leveling
    'Poisonburst Arrow from Act 1' (no swap); ~2 h search+pick and 32 min guide on 2 shared cores. (a) code done 2026-11-22: generate.endgame_decider + api hook behind ENDGAME_DECIDER=1 (off), tests; waiting on
    rank_check --light (~/rank_light.sh) to pick light vs full; then set it on + deploy; (b) code done: engine/leveling.py (candidates same kind / weapon / damage type, unlock level from the catalog,
    choose(): endgame skill within 20%, swap at +30%, max 3), guide uses spec["leveling"] per campaign stage with swap
    notes, page shows a stage's own skill ("Leveling"), API behind LEVELING=1 (off). Trial 2026-11-22: Bonestorm Lich:
    Bonestorm from Act 1; Ice Shot Deadeye: Poisonburst Arrow (Acts 1-2) -> Rain of Arrows (3-4, Interludes) -> Ice
    Shot; 6 min on 2 workers after a mid-campaign shortlist. Both switched on in docker-compose; deploy after the suite)
    Endgame-first builds (Kyle 2026-11-22, replaces the decider-round question in 35): "when someone is looking
    for a build they are really looking for an endgame build ... they will use whatever gets them to late fastest
    then swap." (a) The final pick among the search's top 3 is made on their Uber Endgame builds (light version first
    if it ranks the same as rank_check's full builds); (b) leveling (Kyle: "not swapping spells every act", then "maybe 3
    max? or 4? depends what other builds on mobalytics say. As you level up and unlock better skills of course you
    should swap to the better new one if it makes sense"): swap when a newly unlocked gem is clearly better (~30%+
    faster clear), same theme / element / weapon, at most 3 skills across the campaign incl. the endgame skill (4 if
    Mobalytics guides for that archetype do: a laptop session can check), endgame skill by Early Endgame at the
    latest. Front-end: the build page
    already shows stages; a stage's own skill name has to show there (check before deploying; page work is paused,
    so ask Kyle if it needs more than the skill name).

37. [x] (2026-11-25: conditions done, matrix stopped with Kyle's OK; superseded by 48) (queued 2026-11-23: ~/after_unlock.sh runs conditions_asc + matrix_asc after the unlocked blind run; the scans
    resume, so only skills the rule skipped get scanned; ~16-20 h; then read for cross-class payoffs) Re-run the per-ascendancy condition and matrix scans without the class-weapon rule (Kyle 2026-11-22:
    Lodestone has none; the 11-20 runs skipped skills outside each class's weapons). Queue `conditions_asc matrix_asc`
    after the unlocked blind run.

38. [x] (02:03 11-30 DONE, committed 5db640f: data/breaker/finalists_51.txt, 23 full builds, best of 3 orders. Top: Wand Skyfall Infernalist 15,911,359 boss (worst order 6,067,260; own hits 13%, ailments 84%: what deals it not checked), Staff Bonestorm Infernalist 13,586,595, One Hand Mace Earthquake Titan 13,012,339, Crossbow Rapid Shot Deadeye 8,967,321. Any-weapon attacks built once (Dagger: Fragments 2,563,764, Voltaic Barrier 1,723,378); One Hand Sword Fragments 1,527,126 was built before the stop (40% under Dagger's, cause not checked). Claw: no shortlist. Note: the Skyfall finalist spec carries boss_skill Bonestorm on weapon set 2.) (00:35 11-30 keepalive: still running, 17 full builds saved; left before the watcher resumes: Two Hand Mace Earthquake and Dagger's 2 (both in progress). Since 21:35: Two Hand Mace Supercharged Slam Amazon 5,420,466, One Hand Mace Earthquake Titan 13,012,339, Hammer of the Gods Titan 711,609, Talisman Devour Oracle 5,466,707, Flame Breath Invoker 4,748,301, Sceptre Unearth 5,542,330 / Skyfall 2,978,118, Staff Coiling Bolts 4,383,749. Claw searched 3858 s -> no shortlist (known: the search drops Claw, code comment). Watcher ~/f51_resume.sh checked, alive (pid 620699).) (21:35 11-29: FIX + RESUME QUEUED. Dagger, both Swords and both Axes all shortlisted the same any-weapon attacks (Fragments Of The Past, Voltaic Barrier on Invoker; PoB allows them on 13-14 weapon types), so 10 full builds were queued for 2 skills, ~7 h of the 6 cores (estimate), before Flail. Fix f97afe9: weapon_finalists builds an any-weapon attack (> 6 weapon types) once, on the first weapon; others listed as 'not built again' in the report; 3 new tests. ~/f51_resume.sh waits until Staff, Wand, Sceptre, Talisman, both Maces and Dagger are all built, stops finalists51 and its chain (no partial commit), resumes as finalists51b from the saved file with the fix copied into ~/phaph_38 (rest of engine still c987793), then commits. Done so far: Wand Skyfall Infernalist 15,911,359 (new top), Staff Bonestorm 13,586,595, Crossbow Rapid Shot 8,967,321. Watch: if the chain's git pull fails on a dirty ~/phaph, the commit step logs 'commit/push failed': commit by hand.) (12:41 11-29: finalists51 STARTED on c987793 (engine 2026-11-29.3), 6 cores, ~/finalists51.log -> data/breaker/finalists_51.json / .txt, commits itself. It waited ~1 h after the sweep: its pgrep busy check matched its own orphaned launch shell (pid 550508, killed). Run time for 17 weapons x 3 orders not measured (many hours, estimate).) (2026-11-26: the plan is built (tools/weapon_finalists.py, best of 3 orders); left: re-run all weapons on the engine after 47/49/50 (49 changes ranged vs melee across weapons, unmeasured), after 48's scan frees the server) (2026-11-23: the error is per skill (x0.41 Rapid Shot to x1.83 Bonestorm), no single factor; plan: Lodestone
    shortlists ~2 skills per weapon type by search score, ranks finalists by full Uber builds (tools/rank_check.py
    style), weekly) The search's scores across weapon kinds (from the unlocked blind test, 2026-11-23): staff spells score ~10x
    attacks in the search while full Uber builds have them level (Bonestorm 6.0M, Supercharged Slam 5.7M, Rapid Shot
    6.3M). Find what the search's quick build gives spells and not attacks (crafted weapon, +levels, supports, the
    quick tree) and calibrate, so a no-class-rule Lodestone search can compare a Gemling Spark with a Titan slam.

39. [x] (2026-11-26: rank_check on 2026-11-24.8 done: search's #1 = best full build in 5 of 6, Amazon the miss; BREAKER.md) (2026-11-23: suite green, 219 passed; engine 2026-11-23.5 live, finalists restarted; 2026-11-24: per-source breakdown done, on-death explosions out, engine 2026-11-24.1; skeletons counted 0 since 11-17: fixed; Cast on X settled; leads and combos re-run done 2026-11-25; left: rank_check (rank8 running)) Full DPS fix
    (BREAKER.md last section): suite green -> commit, deploy engine 2026-11-23.5, clear finalists.json and restart
    ~/after_sweep.sh (its results are from the buggy engine). Then a per-source damage breakdown check on every build,
    and re-run leads, rank_check and combos before quoting any older full-build number.
40. [x] (2026-11-25: grade failed and claim narrowed, rehearsal timed, labels done; the re-run on every hotfix stays in the playbook) (2026-11-24 20:05: GRADE DONE, failed: 2 of 11 found, 11 real vs 129 false; claim narrowed. Left: launch-day rehearsal timing; nerf-risk labels; off-hand / weapon uniques into breaker.UNIQUE_TYPES (the 0.4 scans still running are frozen code, no case set)) (2026-11-24: PoB tags back to 0.1 run on our runner; Lightning Conduit vs Shocked reads +500% / +115% / +116% / +68% on 0.1-0.4,
    in step with the nerfs; answer key written first; scans started; left: a v0.17.1 (0.5) case set, ordinary builds, scalers and pairs on old
    patches, then the grade) (agreed with Kyle 2026-11-23, by ~Dec 1) Grade Lodestone on known answers: 15-20 past broken builds plus
    ordinary ones on patch data we can load; hit rate and false alarms. Proposed bar: at least half found, at most one
    false alarm per real find; if missed, narrow what Lodestone claims. Then time a launch-day rehearsal (notes ->
    ranked leads); label each lead's nerf risk (bug / extreme outlier = first hit) and re-run on every hotfix.

41. [x] (2026-11-25: (f) done by leads-orders on 2026-11-24.8, which has the off-hands) Off-hands: (c) done 2026-11-24 (Sceptre redone). Was: (see START HERE): (c) running since 09:05: ~/finalists_offhand.sh (Bow, Spear, Quarterstaff, Wand, Sceptre, One Hand Mace) -> data/breaker/finalists_offhand.json, then it starts task 37 (after_sweep.sh stopped: its remaining weapons, claws to flails, have no skills in PoB yet). (a) read the A/B and the suite on branch `offhand`; (b) ~/merge_offhand.sh does it (version bumped on the branch); (c) re-run finalists for Bow, Spear, Quarterstaff, Wand,
    Sceptre and every other one-handed weapon (the rest of today's run is comparable only within itself); (d) done on the branch 2026-11-24: one-handed martial weapons try a second weapon and a shield by score (spear,
    flail: shield only; damage effect not measured yet); (e) done on branch `offhand2` (on top of offhand, worktree ~/phaph_offhand, not pushed): gear.craft_swap fills both hands of set 2; new test passes, full suite
    running (~/offhand3_tests.log). suite green (227 passed); ~/merge_offhand.sh now merges offhand2 (holds both) as 2026-11-24.3; (f) lead re-run (~/after_leads.sh)
    starts right after old_all.sh: make it wait for the merge. Saved builds and earlier A-to-Z / blind rankings of
    bow / wand / sceptre skills read low.

42. [x] (2026-11-26: closed. Measured: spread on 2026-11-24.7 Ice Shot 5%, Rapid Shot 22%, Rain of Arrows 39%, Bonestorm 50% (was 5 / 22 / 320 / 68 before the final-pass unique re-check, live .7). Still over the 10% bar for 3 of 4, so not fixed at the root: Lodestone works around it with best of 3 orders (path_luck.best_of in weapon_finalists, lead_builds, rank_check --orders). Whetstone guides stay single-order: question under Waiting for Kyle.) (2026-11-24 12:40: unique re-check on branch `revisit`, A/B queued, see START HERE) (running since 11:05: tools/path_luck.py, 4 specs x 3 slot orders, 3 cores, ~/path_luck.log -> data/breaker/path_luck.json) (found 2026-11-24, after 41) Full builds land in different local optima: Rain of Arrows Invoker lost 10% by gaining
    a quiver (BREAKER.md). Measure: the same spec built 3 times with small starting differences (gear slot order, first
    supports), 3 skills; if the spread is > 10%, try best-of-two starts for the Uber stage or a final pass that retries
    each unique slot with a rare and the next-best uniques once everything else is set. Needs free cores.

43. [x] (2026-11-24: fillers .4, side-skill search .8; the cache key has the engine version, so old guides aren't served to new requests, only by their old job) Atziri's Communion as a filler support (found 2026-11-24): BREAKER.md. (a) done 2026-11-24 14:05; (b) the
    damage search for spirit skills (kit_out -> optimise_supports) still ignores toughness: a life-reserving support picked
    there for damage isn't checked; (c) EHP of finished builds in finalists / path_luck (13 of 18, 7 of 9 hold it) and in guides
    cached before the fix is wrong; boss DPS is computed before the fillers, so it isn't affected.
44. [x] (2026-11-24: `settle` merged, live as 2026-11-24.5, 231 passed; 2 of 24 saved-build rows gain, none lose) Support search vs conditions (found 2026-11-24): conditions (enemy chilled, ignited...) are set from the supports in place
    and held fixed while the search swaps supports. Bonestorm Lich: from Elemental Focus the full search finds nothing better;
    swapping to Extraction and re-running auto_config gives +35% (4.37M -> 5.92M mapping score). Extraction is better in
    the saved mapping setup; how often this happens elsewhere isn't measured. Try: auto_config + search again until stable,
    or re-score the top few sets with auto_config run on each. After 42's A/B (so it measures one change).

45. [x] (2026-11-25 03:35: done; all 3 made-up changes found, no false alarms, fresh baseline in conditions.json; BREAKER.md) (2026-11-25 02:10: (b) written (condition_scan diff + code stamp; a stale baseline is re-scanned in PATCH mode); (c) end-to-end running: ~/detect.sh, ~/detect.log, clone ~/detect, its day/2026-11-25/SUMMARY.md must show Earthquake +~20%, Leopold and Ice Storm lines; (a) after leads-orders) (added 2026-11-25, from the rehearsal) Launch day: show gem number changes. (a) fresh conditions.json baseline on the current engine (~25 min on 6 cores, after
    leads-orders); (b) breaker_day.sh: dps per skill vs the baseline, moves over 5% listed in SUMMARY.md; (c) detection test: a made-up patch (gem, unique, passive, one buff big
    enough to matter) must show all of them. Needs the same engine on both sides, else the diff is ours, not the patch's.

46. [x] (04:45: done, BREAKER.md: every top mover traced to our own fixes, no ranking bug found; open: Flameblast's cooldown start, off-hand x2+ vs the A/B's +64-79%) (03:50: Flameblast explained, no change: x5.45 full stages (Nov 21 rule) x 2.0 Atziri's Impatience (cooldown 10 s -> 5 s); PoB times it by the cooldown only, so up to ~x1.6 high if the cooldown starts on release (unknown). The rest: ~/hist.sh re-scores 18 skills on each day's engine Nov 18-24, ~/hist.log, results in the session scratchpad hist/) (added 2026-11-25) Biggest moves of the fresh condition baseline vs Nov 18 (Flameblast 7.7k -> 88.6k, Bonestorm 28.7k -> 199k, Wolf Pack 3.5k -> 17.2k): explain the
    top 10 one by one (old file: git show 8031dcb:engine/data/breaker/conditions.json). Flameblast first: its stages / channel time may be counted as free. A wrong
    one is a live ranking bug.

47. [x] (2026-11-25 21:00: merged, live as 2026-11-25.1, 245 passed; A/B in BREAKER.md) Ascendancy points: choice options never tried, Abyssal Lich none, leftovers unspent. Left after the
    merge: cached guides on older engine versions; a guide line saying filler passives aren't in the numbers (steps carry `filler`; page work is paused).

48. [x] (2026-11-28 10:08: blind re-run done, BREAKER.md 'Blind re-run, no class rules, on the current engine': Bonestorm #1 23 of 23, 0 of 69 ladder top 3s (was 5), Spearman +0.39; no find) (2026-11-27 05:40: scan done, 23 of 23, BREAKER.md 'Conditional ascendancy passives'; left: the blind re-run, queued in ~/after48.sh after task 51's scans) (added 2026-11-25) Redo after 47: conditions_asc + matrix_asc, with conditional ascendancy passives seen: the scan takes passives on their plain gain, so "25% more vs Heavy Stunned" (Titan)
    is never taken and its condition reads 0. Per skill, also try each notable (path included) with each condition (override addNodes), or take the passives again under the condition. Then the blind
    test (unlocked) again: Gemling is 32% of the ladder and was scored without its implants.

49. [x] (2026-11-26: live as 2026-11-26.1; projectile skills at 4 m (an estimate), melee / minions / non-projectile spells at 2 m; blind check Deadeye + Tactician 1 of 6 ladder skills on both sides: not worse, not shown better) (2026-11-25 measured: PoB's default is 2 m. Saved builds not re-optimised, at 4 / 6 / 8 m: bow and crossbow -14 to -28 / -14 to -41 / -31 to -64%, spear -15 to -17 / -24 to -31 / -50 to -58%,
    Bonestorm 0 at all. So attacks are flattered against spells. Script ~/asc_out/dist.py) (added 2026-11-25) Enemy distance: PoB's default is what every ranged build is scored at (Point Blank at full value, ranged accuracy penalty small). Find the default, decide a fair one per
    skill kind (melee / projectile) for boss and map, measure what it moves on 5 saved builds. Wide effect: A/B before any merge.

50. [x] (2026-11-25: merged; Gemling Rapid Shot +16% boss / +17% map, 4 others no damage change, live as 2026-11-25.2) (added 2026-11-25) Respend the ascendancy at the end of a build, keep it only if the score rises (it must compare: greedy alone lost 65% on one). On finished builds, respending with the old code:
    Titan Earthquake +48% (EHP -11%), Gemling Rapid Shot +19% (EHP -18%), wand Bonestorm Infernalist +19%; most others 0. The points are chosen before gear, tree and supports are final. After 47.

51. [x] (2026-11-27 19:50: done, BREAKER.md 'Re-grade on the current engine': 3 of 13 in condition / matrix (was 2), 5 of 13 in any column (4 of 12 blind), below half; 16 real / 237 false / 35 unjudged) (2026-11-26 20:15: 0.4 cases added to the key before grading; 4.7 missed on the task-40 engine, now 2 of 13; 0.4 false alarms judged 21:00: condition 1 real / 34 false / 10 unjudged, matrix 0 / 16 / 1; Ancestral Bond was in 0.4's tree, a real miss) (added 2026-11-26, after Kyle: no overselling Lodestone) Re-grade Lodestone on the old patches (task 40's answer key, tools/grade_old.py) after 47, 49 and 48 are in, frozen engine.
    Until then every fix is unproven as far as finding broken builds goes. Report the hit rate and false alarms as they are, against the same bar.

52. [x] (2026-11-26: done, BREAKER.md 'How long PoB takes'; first release 0-3 days after each patch, fixes for 2-4 weeks) (added 2026-11-26) How long did PoB take on past launches? From the PoB PoE 2 repo history (releases, data commits) for 0.2, 0.3, 0.4, 0.5: hours from patch to the first
    release with the new data, and how many fix releases followed in the first week. Gives the real wait instead of "usually within days".
53. [x] (2026-12-01 19:20, PC dry run DONE: works on PoB dev 601768bd (our POB_REF) + game 0.5.5h (Steam) + zao/ooz v0.2.4. Extraction ~22 s; skills <5 s, bases <4 s, mods <8 s, passivetree ~15 s, minions <5 s, miscdata <4 s, statdesc <8 s. No errors (warnings only; 2 of 223 dats missing: BlightCraftingTypes, EndGameMapLocation). Diff vs shipped data: 3 files, +3/-1, all real 0.5.5h changes. On the newest release v0.23.1 (July, pre-0.5.5 spec) mods.lua crashed (statdesc.lua:148 index nil) and the Mods table read as junk: 56 files, +18156/-18634, not usable. Step 5 (engine compare) skipped: no engine/vendor on the PC, and a 3-line diff adds little. Gotchas in engine/EXPORT_DRYRUN.md 'Result'. Details: BREAKER_PLAYBOOK.md step 5.) (2026-11-26 12:30: step list in engine/EXPORT_DRYRUN.md. PoB's docs: the exporter does NOT work on the pre-launch torrent (no Data section), so it only helps from launch until PoB's first 1.0 release; Windows GUI only) (added 2026-11-26, needs Kyle's PC with PoE 2 installed, after ~11-27) Our own export: PoB ships its exporter (src/Export, bun_extract_file.exe reads Content.ggpk, Windows).
    Dry run on the 0.5 client: export, load into our runner, compare with PoB's own data. On 1.0 day this gives new gems, uniques and tree from the game files before PoB's release;
    lines PoB's parser doesn't know stay unsupported (tools/unsupported_lines.py counts them). Also: notes -> changes file on a real past patch's notes (done on 0.5.1 and 0.5.2, see task 66 for a big patch).

54. [x] (2026-11-26: done, BREAKER.md 'Ladder history from the Wayback Machine'; dense for 0.4 and 0.5 only, not used in a grade yet) (added 2026-11-26) Ladder side of the patch practice (PC_TODO 11) without the PC: poe.ninja keeps no old leagues, the Wayback Machine has its API answers.
    Follow-up done 19:45: research/broken_builds.md 'How much the 0.4 and 0.5 cases were played': 4.1 and 5.1 at 10%+ of the ladder; 4.3, 4.5, 4.8, 5.2 under ~5%. The answer key has no 0.4 / 0.5 cases yet (0.4 scans committed ungraded): a 0.4 case set for task 51 must be written before anyone reads those scans.

55. [x] (2026-11-26 23:40: done, BREAKER.md 'How many skills real guides level with': 0 of 48 guides over 3 after hand checks, most use 2; MAX_SKILLS stays 3) (2026-11-26 22:55: 400 of 628 archived guides read: 30 have act + endgame variants; parser says 28 use <= 3 main skills, 2 over, both misreads by hand (3 alternative Act 1 starts; an aura with 4 supports as 'main'), so 0 of 30 over 3 so far. Rest fetching (~/moba_fetch2.log, unbuffered). Then report + hand-check every guide over 3, write up in BREAKER.md or PC_TODO, close) (2026-11-26 21:55: engine/tools/moba_leveling.py reads Wayback copies of Mobalytics guides (variants + skill gems from the page state); fetch running detached (~/moba_fetch.log, output buffered; progress = files in ~/.cache/moba_archive; data/moba_leveling.json saved every 10 guides; ~2-3 h for 400). Next: `moba_leveling.py report`, check a few guides' main-skill picks by hand (ties: first slot wins), then decide) (added 2026-11-26 21:05, from the plan's Thu-Fri leftovers) Leveling-skill counts from real guides: leveling.MAX_SKILLS is 3, "4 if guides for the archetype do" (CLAUDE.md), never checked. From the server: Mobalytics pages 403 (Cloudflare); its GraphQL (mobalytics.gg/api/poe-2/v1/graphql/query) answers but has introspection off;
    try Wayback copies of mobalytics.gg/poe-2/builds/* guide pages (archive was offline at 21:05). Count leveling skills per guide by archetype; change MAX_SKILLS per archetype only where most guides use 4.

56. [ ] (08:35 11-30: sweep finished: Deathblow in 0 of 4 Act 3-4 builds (Invoker Flicker Strike: Close Combat II, Hourglass, Magnified Area II).) (08:10 11-30: weekday sweep share 4 of 5 (engine 2026-11-29.5, ~/breaker 50f3c2e), 3 builds in so far: Deathblow in 0 of 3 Act 3-4 builds (Rain of Arrows Deadeye, Bonestorm Stormweaver, Wind Serpent's Fury Ritualist), down from 8 of 9 on 11-27; small sample. Still open: the Kyle question.) (08:46: (a) live as 2026-11-27.1, 253 passed; (b) on main; (c) live as 2026-11-27.2, 255 passed; (d) 11:50: sweep lane 1 done (5 builds; started before the culling fix): Bonestorm Disciple of Varashta died after 79 min, 'no gems recognised in: Kelari, the Tainted Sands' (PoB's paste pattern has no comma; the 3 djinn gems). Live as 2026-11-27.3 (12:03, 256 passed). Left: next sweep, Deathblow share; Kyle question) (16:45 11-28: the sweep file kept only the endgame's supports, so Act 3-4's Deathblow share can't be read from today's sweep; az_test.py now saves each stage's skill + main supports, from the next sweep on (tools only, no deploy)) (added 2026-11-27, from the nightly sweep; see START HERE 08:20) Sweep findings: (a) Deathblow (Culling Strike only) in 8 of 9 Act 3-4 builds:
    PoB counts culling vs a normal monster at 35% (x1.54) in the mapping score; count it at the rare threshold (10%). Bare-build check: Spark mapping
    x1.538 -> x1.111, Bonestorm Full DPS x1.700 -> x1.144, bossing unchanged. (b) made-up gem flag: gem list name vs skill name, check fixed. (c) Megalomaniac
    cards showed the wrong notables (enchants not read). Left after (c): re-read the next sweep for Deathblow's share; question for Kyle: Megalomaniac (and
    Mageblood) take the best 3 of 438 notables, a roll almost nobody has.

57. [x] (DONE 02:15 12-02: LIVE as engine 2026-12-02.1 + page 2026-12-02.1, 278 passed, merged, pushed, /health checked. Not measured yet: how often guides still wear Mageblood / Megalomaniac at the 75th-percentile roll, and the extra build time (40 more calcs per such unique, guess: seconds). Tonight's sweep shows both.) (KYLE DECIDED 12-02: builds wear a typical roll, 'average to the top 25% of rolls'. Branch `rolls` rebased on main (~/phaph_rolls, force-pushed): TYPICAL_ROLLS on; 40 seeded random whole rolls scored for the build, wear the 75th percentile (ROLL_PERCENTILE; 0.5 = the average end); best roll -> SlotPlan.hunt (jewels too); page card 'Typical roll: ...; hunt for: ...' (PAGE_VERSION 2026-12-02.1). Roll + gear tests 17 passed. RUNNING full suite ~/rolls_suite.sh -> ~/rolls_tests.log; green -> ENGINE_VERSION bump, merge, deploy, push (page deploys on push). Then: re-measure Mageblood's share on a few Uber builds.) (20:30: 3-order A/B done, engine/data/rolls/rolls_ab_3orders.txt: best of 3 orders, typical vs best roll, boss -30% / +12% / -37% / -50% (RoA, Ice Shot, Rapid Shot, Bonestorm); typical keeps Mageblood in 3 of 12 rows, best in 12 of 12. Only Kyle's call is left.) (10:40: measured, engine/data/rolls/mageblood_rank_check_8.txt: CORRECTED 13:40: 16 of the 18 builds already wear Mageblood, so the test compares a typical roll with the engine's chosen roll: typical is lower on 17 of 18 (score -0.07 to -0.52). Whether a rare belt beats a typical Mageblood is NOT measured (the earlier 'Mageblood would mostly leave guides' was not shown). Lodestone: 84 of 102 saved full builds wear Mageblood, 19 Megalomaniac, all hand-picked rolls. A/B running since 13:55: container rolls-ab (2 cores, branch rolls, tools/rolls_ab.py, 4 path_luck specs x off/on, "as is" order) -> ~/rolls_ab/rolls_ab.json, .log; several hours (estimate). Branch `rolls` (~/phaph_rolls, pushed, not merged): gear.TYPICAL_ROLLS, off by default, + SlotPlan.hunt; full suite green 11:05 (256 passed). Waiting for Kyle: turn it on? + page text. Megalomaniac (3 builds, engine/data/rolls): best roll +19 to +26% score vs the build's own jewel, typical -9% (worth ~nothing). Not done: Lodestone numbers re-checked)
    (added 2026-11-27, from PC_TODO 'Mageblood (with the planned average-roll fix)', agreed with Kyle 2026-11-18) Uniques with random choices
    (Mageblood 4 of 14 Legacies, Megalomaniac 3 of 438 notables) are picked and shown with the best roll for the build. Plan: wear a typical roll
    (median per slot), list the best ones as "hunt for". Page text ("Choices for this build") would need a one-line change: UI is shelved, so ask Kyle.

58. [x] (08:35 11-30: DONE: the weekday sweep finished, 4 of 4 builds (Invoker Flicker Strike too) have no attribute fails; only 'slow' (42-62 min).) (08:10 11-30: weekday sweep, 3 of ~5 in, all on the fixed engine: no attribute fails; Ritualist Interludes (Dex 77 < 83 on 11-28) passes now, Deadeye (Str 37 < 46 on 11-28) passes too. Only 'slow' fails (50-62 min a build). Tick once the remaining builds (Invoker running) show none either.) (12:50 11-29: Saturday sweep read, 23 of 23 (old engine): only the 2 shortfalls already noted (Deadeye Str 37 < 46, Ritualist Dex 77 < 83, both Interludes). Also Disciple's djinn level (task 60, fixed) and Shaman 'only 5 skills at endgame', whose 5 include a fake Fire Spell on Melee Hit (Detonate Dead, Firestorm) on a Talisman Flame Breath: the trigfix bug, live-fixed in 2026-11-29.1. The next sweep (cron 05:00, pulls ~/breaker, so new engine) waits for finalists51's container: read it then.) (05:20 11-29: sweep 16 of 23 read: one more shortfall, Ritualist Interludes Dex 77 < 83 (Helmet, Deerstalker Hood), also the old engine (~/breaker is at 11-28 03:01, before the fix); next sweep shows whether it still happens) (22:35 11-28: sweep 11 of 23 read (old engine, before the fix): still only the 1 shortfall (Deadeye); the other 10 have no attribute issue) (16:38 11-28: LIVE as engine 2026-11-28.1, 257 passed, merged and pushed. Left: read the rest of today's sweep (old engine) for more shortfalls, and the next sweep for whether it still happens) (16:30 11-28: fix on branch `attrfix` (worktree ~/phaph_attr): craft_gear's final pass gives any slot still short a base the character can wear without it, re-crafts it, re-balances resistances; new test in test_attribute_fit.py fails without the fix, passes with it. ~/attrfix.sh: full suite on 2 cores (~/attrfix_tests.log), then merge + deploy 2026-11-28.1 + push (~/merge_attrfix.log). Not checked: whether the Deadeye shortfall came from craft_gear or a later step (respend, jewels): no saved build; the next sweep shows it. Sweep 6 of 23 at 16:00, this was the only shortfall. Seen on the way: the soft cost happily stacks +22 Str on 5 slots to wear a Str 98 base (probe, Sorceress): wasteful, not measured on real builds; 17:45 measured on 27 saved Uber builds (finalists_orders/offhand/sceptre, path_luck_7): median 5 attribute affixes on rare gear, but median total surplus only 17 points over need, and the need (157 in many builds) is above every item's (max 149), so it is gem requirements, as in real builds. Not waste; no change) (added 2026-11-28, Saturday sweep build 5) Attribute shortfall left in a finished stage: Rain of Arrows Deadeye, Interludes, Str 37 < 46 for a rare
    Gilded Vestments (body armour). The final gear pass only penalises a short slot (guide.py:328 attr_weight=0.25 per point, a soft cost) and has no
    hard check like the spirit safety net, so a base picked in earlier passes (attr_weight 0) stays when no single swap fixes it. Seen before once (11-19,
    Mid Endgame crossbow Str 79 < 89). Fix idea: after the final pass, any slot still short -> re-pick that slot's base among those the build can wear
    (or let balance_attributes run again), then re-check; unit test with a forced short base. Needs the full suite: after the sweep / finalists, or
    alongside them on 2 cores. Re-read the rest of the sweep for more cases first.
59. [x] (12:05 11-29: LIVE as engine 2026-11-29.3, 264 passed, merged, pushed; container checked. Round 1 prefilter + one retry on a PoB crash. Measured saving -7% of the search on Deadeye and bleed, 0 on small prompts; the stage builds (the bulk of a full build's wall time) are untouched. Follow-ups not done: bleed theme always picks Detonate Dead; the sweep's 23 round 1s are near-identical work (could be shared per class, not measured).) (12:10 11-29: Deadeye re-run 2 (class cut fixed) PASSES: all ranked lines and round 3's list identical to the digit (Rain of Arrows 1,591,623); search 4,831 vs 5,215 s (-7%; 102 of 247 options get the full search now, so less saving than the first run's -27%). So all 3 A/Bs pass; time saved -7% Deadeye, -7% bleed, 0 cold (24 options). Added on r1speed: evaluate retries once when PoB crashes ('PoB process exited'), new test test_crashed_pob_gets_one_retry; also fixed test_generate's fake evaluate (no supports arg: would have failed the suite). ~/r1merge.sh: full suite on 2 cores (~/r1_tests.log), then merge + deploy 2026-11-29.3 + push (~/merge_r1.log). Check it, then tick.) (11:35 11-29: cold A/B PASSES on what the change touches: 24 options, so no prefilter (full search directly); round 1 identical to the digit, top 10 identical (Infernalist Skyfall Wand 2,827,291). The old/new lists differ below that only because the new run had a 'PoB process exited' crash on Frostbolt Staff Blood Mage in round 2 (code the branch doesn't change), so Frostbolt dropped out and round 3 tried Grim Pillars / Ice Nova / Frost Wall instead. Side finding, not this task: a crashed PoB worker silently drops an option (no retry); cause of the crash not checked (load / memory, guess). Waiting: Deadeye re-run 2 (round 3 at 11:30), then full suite, merge, deploy.) (09:30 11-29: bleed A/B PASSES: every ranked line identical (winner Infernalist Detonate Dead Staff 216,375); 40 of 102 got the full search; search 1,970 vs 2,116 s (-7%). Seen on the way, not this task: 'bleed build' picks Detonate Dead (all 8 rows) with Skeletal Brute / Raise Zombie as round 3 partners (boss 88 / 35): worth a look at what the bleed theme ranks.) (09:10 11-29: Deadeye A/B: same winner and top 3 to the digit (Rain of Arrows 1,591,623, Ice Shot 390,891, Electrocuting Arrow 319,402), search 3,786 s vs 5,215 s (-27%, same load). BUT a bug: the cut took the top 62 over all weapons, then the class-weapon rule kept only bows, so all bows but Rain of Arrows kept their no-support score (Ice Shot 6,807 vs 41,575) and round 3 got a different list (Poisonburst Arrow in, Shockchain Arrow out). Fixed (commit on r1speed: the class's weapons get their own top max(40, 25%); new test, 4 passed). Deadeye re-run queued after bleed + cold (~/t59/ab_deadeye2.sh -> ~/t59/ab/deadeye-new2.json, done2.txt); bleed / cold name no class, so their running A/B is unaffected.) (07:30 11-29: with the ailment support kept, 'bleed build' base 675 s vs full 1,466 s (46%); full top 8 within base top 11 of 53. All 3 distinct prompts pass (base top 20 / 15 / 11). IMPLEMENTED on `r1speed` (commit 54231d4, merged with main, pushed, NOT on main): generate._round1 scores every option with no supports (ailment theme: its ailment support), then the full search for the base top max(40, 25%) + top 8 by boss + top 8 by clear (round 3's specialists); prompts with <= 40 options get the full search directly; unit tests tests/test_round1_prefilter.py (3 passed). Time saved, estimate only: Deadeye ~-30% of round 1, bleed ~-10%, cold 0. End-to-end A/B running (~/t59/ab_all.sh: old = main frozen in ~/phaph_59old vs new, 2 cores each, Deadeye then bleed then cold; ~/t59/ab/*.json, done.txt): bar = same winner + finalists + DPS. Then the full suite, merge, deploy.) (07:10 11-29: 'bleed build' (102 options, base 690 s vs full 1,466 s): a pure no-supports prefilter FAILS for ailment themes: 100 of 102 options score 0% bleed and are dropped as off theme (bleed comes from Bleed III; the full top is Detonate Dead Staff 5,276 with only Bleed III, Rake Spear 4,500). round1_ab base mode now keeps the theme's ailment support (Bleed I-V candidates); re-run r1-bleed3-base -> ~/t59/r1/bleed3-base.json, then prefilter vs bleed2-full.) (06:55 11-29: 'cold spell build': 24 options (base 191 s vs full 414 s = 46%), the full top 8 needs base top 15 of 20 scored, so a fixed cut only helps broad prompts; a rule like 'full search for the base top max(40, n/4)' would keep all 3 measured (Deadeye 20, cold 15) - not decided. 'dagger bleed build' = 1 option (Shockwave Totem, off theme 0% bleed): no dagger skills in pre-1.0 PoB data, expected (BUILD.md); swapped for 'bleed build' (r1-bleed2-*, running).) (06:45 11-29: Infernalist + Titan done, but they don't count as 2 more tests: round 1 hardly depends on the class (no tree, no ascendancy): only 31 of 247 full scores differ from Deadeye's, and the full top 12 and their base ranks are identical on all 3 (base 4,405 / 4,368 s vs full 7,608 / 7,541 s on a loaded server = 58%; Deadeye 39%, load differs). Side finding: the sweep's 23 round 1s are nearly the same work (could be shared per class; not measured). Now testing prompts that change round 1: 'dagger bleed build' (bleed metric) and 'cold spell build', full + base each (containers r1-bleed-*, r1-cold-*, 2 cores each, ~/t59/r1/bleed-*.json, cold-*.json). Then pick the cut.) (05:00 11-29: PREFILTER LOOKS GOOD on 1 prompt ("Deadeye build"): no-support round 1 = 2,132 s (39% of full's 5,463 s); the full top 8 skills
    are inside the base top 20 options, top 12 inside top 68 (Snap 68, Rapid Shot 43). Plan if it holds: base score for all, full support search
    for the base top ~60 (estimate -37% of round 1, -46% if the crafted gear is reused). Checking 2 more prompts (rule: 3 builds): r1-infernalist-
    full/base, r1-titan-full/base (~/t59/r1/), then pick the cut with margin.) (04:10 11-29: light round 1 REJECTED (engine/tools/round1_ab.py, ~/t59/r1/full.json, light.json): only -5% time (5,192 vs 5,463 s) and it
    changes the ranking: top 4 skills 3 of 4, top 8 7 of 8; Bonestorm 516,989 -> 213,712 (rank 1 -> 3). The cost is the per-option support screen, not
    the beam. Now testing a prefilter: every option with no supports (r1-base, ~/t59/r1/base.json); `round1_ab.py prefilter` shows how deep the base
    ranking must go to keep the full top 8 skills. If it's well under 247, round 1 = base score for all + full support search for that many.) (02:45 11-29: MEASURED: "Deadeye build" search 5,242 s on 2 workers (loaded server): round 1 4,393 s (84%), round 2 400 s, round 3 434 s.
    So round 1 is the cut. A/B running: branch `r1speed` (~/phaph_r1, pushed, not merged): generate.evaluate takes a `supports` dict for
    optimise_supports; tools/round1_ab.py scores all 247 options full (top 10, beam 3) vs light (top 5, beam 1, one screen per skill shared across
    its weapons) and compares the top 4 / 8 / 12 skills (containers r1-full, r1-light, ~/t59/r1/). Bar: the top 8 skills the same (top 4 =
    finalists), else try a two-tier round 1 (light for all, full re-score of the best ~30).) (02:15 11-29: the skill search is the likely bulk (t59-search on 2 workers still in round 1 after 70 min). Round 1 = 247 options (166 skills,
    81 options are a 2nd / 3rd weapon of a skill), each a full no-uniques craft_gear + optimise_supports top_k=10 + apply_all: one option 36-40 s on
    1 core (Rain of Arrows: supports 18.8 s / 317 calls, gear _fill 11.2 s; Bonestorm 21.9 s / 8.8 s), so ~26 min of round 1 on the sweep's 6 workers
    (estimate). Ideas, none measured: share the support screen across a skill's weapons (shortlist dict; saves ~13% of round 1, estimate); a cheaper
    round-1 support search if it ranks the same top 8 (needs an A/B on all 247 scores). Wait for t59-search's round split first.) (01:20 11-29: craft_gear split (Deadeye Uber, 2 cores, server loaded, stage 1,106 s this run: totals swing 1,106-1,416 s with load, so compare
    shares, not seconds): _fill 103 s, best_variants 75 s (34 try_items at 2.1 s: Mageblood-style choices for every candidate unique), _revisit_uniques
    49 s, _consider_uniques 25 s, _cap_resistances 11 s. No single step dominates; best_variants is at most ~7% of the stage. Timing the skill search
    itself now (t59-search, "Deadeye build", 2 workers, ~/t59/t59-search.log), to see whether wall time is search or stages.) (00:42 11-29: trigger fix LIVE as engine 2026-11-29.1 (258 passed, merged, pushed; container checked). Running: t59-gear, craft_gear split by inner step on Deadeye, ~/t59/t59-gear.log) (00:40 11-29: EXPLAINED, not fake damage: the dumps (~/t59/dump/*.json, .xml) have the same tree and no spirit buffs; removing the meta group
    from the old Smith build changes nothing (it reserves 0 spirit, 0 dps). Only the gear differs (one rare's rolls, resists swapped between slots,
    Mageblood legacies), i.e. the fake trigger's +5% estimate sent the gear search down another path: task 42's path luck. So the old higher numbers
    were reachable builds, the new ones are just as legal, and only the gem listing was wrong. Lich -41% / Smith -16% are luck of the path, not
    fixed by this; best-of-N orders (Waiting for Kyle) is the known cure. Merging the fix: ~/trigfix.sh = full suite on 2 cores (~/trigfix_tests.log),
    then merge + deploy engine 2026-11-29.1 + push (~/merge_trigfix.log). Next for 59: craft_gear 103 -> 205-358 s and kit_out (Smith 421-603 s).)
    (23:35 11-28 A/B so far, Uber stage, 2 cores beside the sweep: Deadeye new 686,942 dps (= old), best_triggers 296 -> 140 s; Lich old 8,030,549 /
    new 4,725,584 dps (best_triggers 512 -> 196 s, stage 1,432 -> 985 s), but tonight's sweep Lich on the old engine had 4,679,448, so a repeat of both
    runs (t59-*-lich2) checks whether that is luck or the fix; Smith old 8,405,112 (= the sweep's, to the digit: repeatable) vs new 7,046,098 (-16%), stage 2,207 -> 1,505 s. Trigger estimates are not part of dps and meta groups are left out of Full DPS, so the -16% is unexplained: dump-old/new-smith containers rebuild both and dump groups / spirit / sources to ~/t59/dump/*.json. DON'T MERGE trigfix until that's explained. 00:05: Lich repeats exactly: old 8,030,549 / boss 6,863,099 vs new 4,725,584 / 4,097,837 (-41% / -40%), so the unusable meta group raises PoB's own number somehow (guess: old numbers inflated; the dumps should show how).) (23:30 11-28: Deadeye Uber stage now 1,350 s (11-19: 827 s), same dps 686,942 as the sweep; best_triggers 72 -> 296 s, craft_gear 103 -> 269 s,
    kit_out 303 -> 251 s. FOUND A BUG on the way: all 12 finished sweep builds wear Fire Spell on Melee Hit (Smith of Kitava's Heat of the Forge gem; staff
    spells and bows too) and Pathfinder Thundergod's Wrath without Mjolner. Fix on branch `trigfix` (pushed, not merged): triggers.meta_available needs
    the source + a melee attack; spells filtered to the gem's element; 1 new test (test_triggers 9 passed). A/B running: 5 profile containers t59-*
    (Deadeye new, Lich old/new, Smith of Kitava old/new; 2 cores each beside the sweep; logs ~/t59/*.log; old worktree ~/phaph_t59old). Then the full
    suite on trigfix, merge, deploy. Checked 23:40: PoB DOES add Heat of the Forge's skill as its own group ('Fire Spell on Hit'), so on Smith of Kitava (and Mjolner builds) the engine's meta group is a second copy: follow-up, put the spells in the granted group instead; spirit double-count not checked.) (added 2026-11-28 22:40, from the Saturday sweep: all 11 finished builds fail "slow", 53-71 min on the server) Build speed, again.
    11-19 profile (Deadeye Uber stage, 2 cores): 827 s, kit_out 303 s. Re-profile the same stage on today's engine (profile-end container, 2 cores,
    low priority beside the sweep; log in the session scratchpad profile_end.log), find what grew, then split a full build's wall time into the
    skill search vs the 7 stages (stages run in parallel, so the slowest stage sets the wall time). Cut the biggest step only if DPS stays the same on 3 builds.

60. [x] (05:37 11-29: LIVE as engine 2026-11-29.2, 259 passed, merged, pushed.) (05:30 11-29: fix on branch `djinnlv` (worktree ~/phaph_djinn, pushed): pasteGroup resolves renamed gems before capGemLevels; new test test_gems_with_a_comma_are_level_capped fails without it (level 20, req 90), passes with it. ~/djinn.sh: full suite on 2 cores (~/djinn_tests.log), then merge + deploy 2026-11-29.2 + push (~/merge_djinn.log). Not measured: how much the Disciple's early/mid DPS drops with the djinns at their real level) (added 2026-11-29, Saturday sweep build 12) Disciple of Varashta early + mid stages kept Kelari, the Tainted Sands at gem level 20 (needs character level 90) at levels 72 / 86: the comma-name paste fix left the gem without gem data when the level cap ran.
61. [x] (14:12 11-29: LIVE as engine 2026-11-29.4, 265 passed, merged, pushed; container checked. Web check: Bleed Rake Amazon is a known archetype (Maxroll guide, Mobalytics builds; mostly older patches). Not measured: how many other class-less prompts change winner.) (14:20 11-29: 'bleed build' on the branch: winner now Amazon Rake Spear 382,468 (was Infernalist Detonate Dead Staff 216,375, +77%); top 3 all Rake (Amazon, Ritualist 341,116, Spirit Walker 318,397), Titan Hammer of the Gods 158,794 and Earthquake 110,646 now built too; every Detonate Dead row identical to the digit. Search 3,075 vs 1,970 s (+56%: round 2's 9 builds now really run; load differed). Not checked: whether Rake is a real bleed archetype in guides. Lodestone runs (finalists51) are not affected: no class rules there, so weapon_ok passes. ~/r2merge.sh: full suite (~/r2asc_tests.log), merge + deploy 2026-11-29.4 + push (~/merge_r2asc.log).) (13:20 11-29: fix on branch `round2asc` (worktree ~/phaph_r2asc, pushed, not merged); new test test_finalists_on_other_weapons_get_their_own_ascendancies fails without it, passes with it. Real run: 'bleed build' on the branch, 2 cores (container t61-bleed, ~/t61/bleed.log, .json), compare with ~/t59/ab/bleed-new.json (winner Infernalist Detonate Dead Staff 216,375). Then the full suite, merge, deploy.) (added 2026-11-29, from task 59's bleed A/B) Round 2 drops finalists on other classes' weapons: with no class named, round 2a picks the top skill's 3 best ascendancies and every other finalist is paired only with those; build_round's class-weapon filter then drops the pairs without a word. 'bleed build': finalists Detonate Dead (Staff), Rake (Spear, round 1 #2, 4,500 vs 5,276), Earthquake, Hammer of the Gods (maces); the 9 round 2 pairs were all dropped, so the ranking is Detonate Dead's scout alone. Affects every prompt with no class whose finalists use other classes' weapons. Fix: such a finalist gets scout_ascendancies over the ascendancies that can hold its weapon (about one candidate's cost each).
62. [x] (16:50 11-29: 3 real prompts on 2026-11-29.4: 'lightning minion build' (Lich Skeletal Storm Mage Sceptre 167,118), 'physical melee build' (Titan Earthquake One Hand Mace 2,019,147), 'poison totem build' (Titan Hammer of the Gods Two Hand Mace 135,217): 0 of 3 had a finalist on another class's weapon, so all 3 are identical to the old engine by construction. With 'bleed build', 1 of 4 changed. But poison totem found a separate problem: task 63.) (14:40 11-29: running ~/t61/impact.sh on live main (2026-11-29.4), 2 cores, one after another: 'lightning minion build', 'physical melee build', 'poison totem build' -> ~/t61/impact/*.json, .log, done.txt; ~50 min each (estimate)) (added 2026-11-29) How much did task 61 change real prompts? 30 of 58 finished generate jobs in the jobs DB name no class; the 'deep' ones were never affected (each skill scouted on its own). Pick real non-deep class-less prompts, run them on the fixed engine; the log's 'Round 2a: N skills on other weapons' line says how many finalists the old engine dropped (N = 0: identical by construction). Write up which winners changed.
63. [x] (19:55 11-29: 'bleed build' on the fix (~/t61/seed/bleed-new.json, 2,579 s): winner now Titan Earthquake Two Hand Mace 1,304,655 (was Amazon Rake Spear 382,468 on 2026-11-29.4, x3.4); top 5 all Earthquake (Gemling 1,053,829, Titan One Hand Mace 1,035,681, Warbringer 1,011,168, Smith of Kitava 919,860). Titan Earthquake: total DPS 1,670,220, so bleed ~1.18M and hit ~0.49M (worked out from ailment_score, not read from PoB); supports Bleed I, Brutality III, Concentrated Area, Deep Cuts II, Heavy Swing. Every Rake / Detonate Dead row is identical to the digit (Rake gets its bleed without a seeded Bleed support). Round 1: Earthquake 9,235 / 8,281 now lead (were below Detonate Dead 5,276). Not checked: whether bleed Earthquake is a real archetype in guides.) (19:35 11-29: 'poison build' on the fix (~/t61/seed/poison-new.json, 2,988 s): winner Infernalist Hexblast Staff, score 816,179, total DPS 846,335 (so poison ~806k, hit ~40k: worked out from ailment_score = poison + hit/4, not read from PoB), 5 supports (Atalui's Bloodletting, Concentrated Area, Deadly Poison II, Extraction, Poison II); then Blood Mage Hexblast 484,864, Infernalist Detonate Dead 352,404. Nothing relaxed. Round 1 top: Hexblast Staff 9,079, Detonate Dead Staff 5,516; best attacks Rapid Assault Spear 152, Rolling Slam 137 (Poisonburst Arrow not in the top 8). Hexblast is a spell, so the seed fix doesn't explain it; no before-run of the full prompt exists to compare. Not checked: whether poison Hexblast is a real archetype in guides, or why poison attacks still score ~60x below the spells. 'bleed build' on the fix running (~/t61/seed/bleed-new.log).) (19:00 11-29: LIVE as engine 2026-11-29.5, 268 passed, merged, pushed; /health checked. Not yet measured: 'poison build' new (running, ~/t61/seed/poison-new.log). BUILD.md's Shadow is a 1.0 class, so it can't be built yet; stand-in: ~/t61/bleed_after_seed.sh runs 'bleed build' on 2026-11-29.5 after poison (-> ~/t61/seed/bleed-new.json), vs 2026-11-29.4's Amazon Rake Spear 382,468.) (18:25 11-29: 'bleed crossbow build' A/B DONE: old winner Titan High Velocity Rounds Crossbow 23,203 (search 3,032 s), new winner Titan Explosive Shot Crossbow 164,035 (3,135 s), x7.1; old top 3 all High Velocity Rounds, new top 3 Explosive Shot / Flash Grenade / Flash Grenade. Full suite on ailseed (engine 2026-11-29.5) running, ~/seed_tests.log; 'poison build' new running.) (18:05 11-29: A/B half done: 'bleed crossbow build' NEW round 1 Flash Grenade 826 / Explosive Shot 750 / Siege Cascade 481 (old: High Velocity Rounds 95, Explosive Shot 53, Flash Grenade 38), winner Titan Explosive Shot Crossbow 164,035, search 3,135 s; old run and 'poison build' new still running.) (16:55 11-29: CAUSE FOUND: seed_ailment (generate.evaluate and guide.py:194) picks the ailment tier by measured chance BEFORE gear, when an attack has no weapon, so every tier reads 0 and nothing is seeded; gear is then crafted for an ailment score of 0. Probe (~/t61/probe_poison4.py, Poisonburst Arrow Bow Ranger, mid stage): hit 150 -> 4,305 dps, poison 66 -> 894, score 79.6 -> 846.8 with the fix. Affects every attack in an ailment theme (bleed too: guides AND the search), likely incl. BUILD.md's dagger bleed (not checked). Fix on branch `ailseed` (worktree ~/phaph_seed, pushed): seed tier I when no tier shows chance; tests/test_seed_ailment.py (3, 1 fails without). Running ~/t61/seed_ab.sh (2 cores): 'bleed crossbow build' new vs old, then 'poison build' new -> ~/t61/seed/. Then full suite, merge, deploy.) (added 2026-11-29 16:50, from task 62) Poison theme scores look broken: 'poison totem build' round 1 had 0 of 46 options above 0 (full search too, not the prefilter: probes ~/t61/probe_poison*.py), relaxed to any share, winner Hammer of the Gods 318 in round 1. 'poison build' full round-1 search: Poisonburst Arrow Bow 83, Gas Arrow 27, Toxic Growth 18, each with ONE support (Poison II); Rake 36 (27% poison); Contagion 0 (bleed's round-1 top is 5,276 with 5 supports). Bare PoB: Dark Effigy + Poison III = 60% poison chance but PoisonDPS 0 (chaos hit 81 dps). The 11-24 'Dark Effigy + poison' lead is vs Poisoned (Frost Darts + Poison III setup), not poison damage, so no evidence poison builds ever worked. Next: on Poisonburst Arrow with gear, why the support search keeps one gem (metric? each extra support lowers PoisonDPS?), and whether PoB's PoisonDPS is right.
64. [x] (19:25 11-29, tools only, no deploy) 1.0 readiness: tools/preflight.py now warns on keystones prompt.KEYSTONE_ALIASES / KEYSTONE_GOALS name that PoB lacks (those prompts were silently no longer read), and on data/class_weapons.json classes / ascendancies / weapon types PoB lacks, or PoB classes with no weapon rule (a new 1.0 class would get none in Whetstone, silently). 2 new tests (test_preflight 3 passed). Today's run: 0 errors, 5 warnings; the new one is 'classes PoB doesn't have: Shadow' (the pre-1.0 entry), expected until PoB 1.0.

65. [x] (21:07 11-29: MEASURED, no change: Uber Endgame, poison goal, one slot order each (~/t65/poison_full.json): Hexblast Staff Infernalist boss 7,551,323; Poisonburst Arrow Bow Pathfinder 463,721 (16x below); Gas Arrow Bow Pathfinder 188,927 (40x); Rapid Assault Spear Amazon 136,563 (55x). No attack within 2x, so the search's staff-spell pick for poison is right on today's PoB, and Whetstone needs no per-weapon finalists for poison. Not checked: other ascendancies for the attacks (one each), best of 3 orders (task 42: up to +39%, can't close 16x), whether PoB's poison for Hexblast matches the game.) (added 2026-11-29 19:40, from task 63) Whetstone's search still ranks poison attacks ~60x below poison spells in round 1 ('poison build': Hexblast Staff 9,079 vs Rapid Assault Spear 152), so with no skill named, every poison prompt goes to a staff spell. Same family as task 38's known search bias (staff spells ~10x attacks in the search, level in full Uber builds), which Lodestone works around with finalists per weapon but Whetstone doesn't. Measure first: full Uber builds (tools/rank_check.py style) of Poisonburst Arrow Bow, Rapid Assault Spear and Hexblast Staff on a poison goal; if the attacks land within ~2x of Hexblast, Whetstone's round 1 needs per-weapon finalists too (cost: ~1 candidate per weapon type). Wait for finalists51 to free the cores.

66. [x] (DONE 12-02 09:43 UTC: 0_5_0.json written blind in 4 min 7 s (server clock) + 2 min new change types (rescale / shift); graded: gems 19 of 39 match PoB v0.17.0 (3 unpatched), only 2 real misreads by hand (Oil Barrage, Rage); uniques 18 of 19 vs v0.21.0. data/patches/0_5_0_grade.txt, BREAKER.md. PoB timeline after 0.5: tree v0.16.0, gems v0.17.0 (+2 d), uniques v0.20.0 (+12 d). Not done: DPS on builds, tree. PoB v0.15.0 / v0.16.0 / v0.17.0 in ~/pob_versions.) (added 2026-11-29 21:15) Notes -> changes file on a BIG past patch (only 0.5.1, 8 changes, and 0.5.2, 2 changes, practised so far; task 53's 'never tried' line is outdated): take 0.4.0 -> 0.5.0's notes (poe2db.tw/Version_0.5.0), write the changes file from the notes and the BEFORE PoB only, time it, then grade against PoB's update. Gives a real time for playbook step 1 on a big patch. Limit: 1.0's new tree can't be a changes file at all, so for the tree we wait for PoB (task 52: 0-3 days); the value is in gems and uniques. Heavy on Claude usage (hundreds of note lines): a session with spare usage, not a keepalive.
67. [x] (11:05 11-30: DONE. Mace finalists on the capped engine (finalists_67.txt): 1H Earthquake Titan 9,179,171 boss (was 13,012,339; worst 8,947,758), 2H Earthquake Titan 6,346,116 (same as finalists_51: its slam rate is under the patch limit / Duration, so the cap doesn't bind; Aftershock x10.52; worst 3,567,779 vs 4,121,815 before: order luck), 2H Supercharged Slam Amazon 5,420,466 (same), 1H Hammer of the Gods Titan 5,211,153. Left as a known upper bound, not a task: how many patches fit around one boss (leads.json Earthquake 'check'); it applies to the 2H row too.) (08:30 11-30: task 38's mace rows re-running on the live engine (5a3e895, patch cap): ~/fin67.sh, container fin67, 6 cores, One + Two Hand Mace, top 2, best of 3 orders -> data/breaker/finalists_67.json / .txt, ~/fin67.log, commits itself. Then compare with finalists_51 (2H Earthquake 6,346,116; 1H 13,012,339).) (07:10 11-30: non-overlap rule, ESTIMATE only, from web numbers that disagree by patch (poe2wiki/poe2db: Jagged Ground radius 1.8 m, was 2.2; Aftershock radius 2.4-3 m at gem 1-20, was 3.4): patch centres must be >= 3.6 m apart, and each must lie within ~3 m (+ the boss's own hitbox radius, unknown) of the boss. With no hitbox that fits 4 patches (ring at 3 m, 73.7 deg apart); a hitbox of 1-2 m allows ~5-7. CORRECTED 07:40: the cap is 7 at this Titan build's gem level (not 4-5), so on one boss geometry may allow fewer (4-7): the engine's cap stays an upper bound; no code change, since the boss hitbox size is unknown. Not checked: real boss hitbox sizes, the current patch's radii, whether the 1.0 numbers change.) (06:05 11-30: LIVE as engine 2026-11-30.1 (05:36), full suite 275 passed, merged and pushed. Cached guides are keyed by engine version (api/app.py), so no old Earthquake guide is reused. Left: the non-overlap rule on one boss (upper bound), task 38's Earthquake rows (One Hand Mace 13.0M, Two Hand Mace 6.3M): the eq2 rebuild gives the 1H one.) (added 2026-11-30 05:30, from task 34) Earthquake's Aftershock counted on every slam: PoB has no patch limit (base_number_of_earthquakes_allowed: 2 at gem level 1-8, 3 at 9-15, 4 at 16-20, 5 at 21+..., each Jagged Ground erupts after its duration, 4 s base; can't place one on another). Fix on branch `quakecap` (worktree ~/phaph_quake, 2150ade): runner set_part reports the limit at the gem's effective level, partners.apply_extra_sets caps the extra part at limit / Duration per second; 3 new tests (12 of 12 in test_partners). Titan Earthquake: x14.08 -> x9.70. ~/quake.sh: full suite (~/quake_tests.log), then merge + deploy 2026-11-30.1 + push (~/merge_quake.log). Left: the non-overlap rule on one boss (still an upper bound), live Earthquake guides cached before .1, re-check task 38's Two Hand Mace Earthquake (6.3M) and One Hand Mace (13.0M) rows.
68. [x] (DONE 15:40 11-30: live as engine 2026-11-30.2, 275 passed, main pushed. kit_out: a side skill whose gem level doesn't change the main score screens only the 168 'reaching' supports (runner.lua reachesOthers). A/B: dps and boss identical on 3 builds, end stage -9 to -17% time. Not done: mid / act34 A/B (same code path, not measured); the other hotspots (main supports, gear, tree) untouched.) (15:25 11-30: A/B round 2: dps and boss identical to main on all 3 (2,051,845 / 1,336,258; 686,942 / 1,673,855; 2,814,768 / 2,545,858). Total 1,795 -> 1,489 s (-17%), 1,050 -> 959 (-9%), 863 -> 783 (-9%); kit_out 576 -> 342, 212 -> 169, 146 -> 108 s (single runs, different load: rough). Full suite on kitskip running (~/kit_tests.log); green -> merge, deploy, push.) (14:45 11-30: cause found (~/kitdbg): Deadeye's granted Bow Shot was skipped, but main gave it Blazing Critical (a GlobalEffect buff: every attack gains fire), so 'level adds nothing -> no support can' is wrong. Fix on kitskip 653086a: runner.lua list_gems flags 'reaches' (GlobalEffect / enemy-actor mods, or description words like exposure, buff, curse, charge): 168 of 567 supports; a flagged side skill screens only those. A/B round 2 running: ~/kitab2.sh -> ~/kitab/kit2_*.txt (compare with main_2/main_3 and prof68/end.txt). Suite not re-run yet.) (14:05 11-30: A/B done, ~/kitab: boss identical on all 3; mapping dps Ritualist same, Deadeye 686,942 -> 663,335 (-3.4%), Stormweaver 2,814,768 -> 2,809,999 (-0.2%): misses the 'same dps' bar. kit_out time -66% / -40% / -40%, total -24% / -7% / -7%. Full suite on kitskip green (275 passed). Finding why Deadeye lost mapping dps: ~/kitdbg.sh (both sides, setups + log) -> ~/kitdbg/{kit,main}.txt. Not merged.) (13:40 11-30: kitskip A/B, Ritualist end: dps 2,051,845 / boss 1,336,258 identical to main; kit_out 576 -> 195 s, total 1,795 -> 1,369 s (-24%). Deadeye / Stormweaver kit side in (976 s, 804 s), main side running. Full suite on the branch running: ~/kit_tests.sh -> ~/kit_tests.log.) (13:20 11-30: end profile 1,795 s (kit_out 576, main supports 299, gear 265, tree 197, triggers 166), mid 1,809 s (kit_out 649, supports 476). Branch `kitskip` (worktree ~/phaph_kit, pushed, not merged): optimize.side_skill_counts scores a side skill at gem level 1 and 20; equal -> kit_out skips its support screen, fit_supports fills. A/B ~/kitab.sh, end stage, Ritualist WSF / Deadeye RoA / Stormweaver Bonestorm -> ~/kitab/*.txt (main Ritualist = ~/prof68/end.txt: dps 2,051,845 boss 1,336,258). Bar: same dps and boss, kit_out time down. No tests run yet (suite in docker before any merge).) (12:35 11-30: act34 profile in: 508 s, kit_out 241 s (47%, 996 PoB calls), gear 82, main supports 46, tree 38, defence 34. Same hotspot as task 4. Idea to test: skip kit_out's support search for a side skill whose removal doesn't change the metric or EHP (its supports can't score anyway), go straight to fit_supports; A/B on 3 builds. end / mid profiles still running.) (added 2026-11-30 12:10) Build speed, stage builds: the weekday sweep's builds take 42-62 min (az_test's bar is 20). Task 4 (11-19) profiled one end stage; task 59 trimmed only the search (-7%). Now: profile the slowest sweep build (Wind Serpent's Fury Ritualist, Spear, 62 min) on the live engine, stages end / mid / act34 (~/prof68.sh, containers prof68-*, 2 cores each, -> ~/prof68/*.txt via tools/profile_stage.py). Then: pick the biggest step(s), try a cut, A/B DPS on 3 builds (rule: no quality loss), full suite before any deploy.

69. [x] (DONE 19:15 11-30: (a) and the trigger cache live (2026-11-30.3). Movement A/B (5 of 6 runs; the 6th stopped): beam 1 / top 8
    gives identical dps, boss, movement supports and score, but saves only 235-237 -> 225-226 calls: the screen (~200 supports,
    3 score) is the cost, not the beam. Dropped (branch movefast deleted). Not tried: the main skill's no-blocker search
    (guide.py:670, 366 calls, no exact cut: its conditions change first); the big steps left are tree (~200 s, Lua) and
    craft_gear (~260 s): design work, not a keepalive cut.) (added 2026-11-30 15:55) Task 68 follow-up, build speed part 2. (a) Check 68's cut on Mid Endgame and Acts 3-4 (68 measured only
    Uber Endgame): Ritualist WSF mid / act34 on engine 2026-11-30.2 (~/prof69.sh -> ~/prof69/*.txt) vs ~/prof68 (pre-68: mid 1,809 s
    dps 480,353 boss 266,119; act34 508 s dps 8,890). Bar: same dps / boss. (b) Next hotspot from the profiles: main-skill
    optimise_supports (286 s end, 476 s mid) and craft_gear (257-272 s): find a cut with no quality loss, A/B on 3 builds.
    (18:20 11-30: movement search A/B: branch movefast (~/phaph_move, pushed): beam 1 / top 8 for the movement skill only. No exact
    cut found (its calls recalc the whole build with it as main). ~/moveab.sh, 3 builds x 2 sides at once (1.3 cores each, so
    times are for calls, not wall clock) -> ~/moveab/*.json. Bar: same dps / boss and same movement supports + score.)
    (18:00 11-30: live as engine 2026-11-30.3 (275 passed): trigcache + the gem tooltip fix. Left in (b): the main skill's no-blocker
    search (guide.py:670, full screen, 366 calls on Ritualist end) and Lightning Warp's movement search (235 calls, 116 s); both
    need an A/B with the same bar.)
    (17:55 11-30: suite on trigcache: 1 failed, 274 passed: test_patched_passive_and_unique_show_in_the_text_scan, fails on main too
    (not the trigger change): two gems named Mace Strike, gem_tooltips kept a random one per PoB start. Fixed on trigcache:
    gems read in id order; gem_tooltips merge=True (text scan only) reads all of a name; hover cards keep the first by id.
    4 fresh scans now equal (11,874 lines). Suite re-running ~/trig_tests.log.)
    (17:10 11-30: trigcache A/B: dps / boss identical on all 3; best_triggers calls 1,646 -> 875 (Ritualist), 1,837 -> 1,106
    (Stormweaver), 1,099 same (Deadeye); totals 1,489 -> 1,378 s, 959 -> 998 (noise), 783 -> 754. Suite running ~/trig_tests.log;
    green -> merge, deploy 2026-11-30.3.)
    (16:40 11-30: (a) DONE: 68's cut holds on mid / act34: Ritualist mid dps 480,353 boss 266,119 identical, 1,809 -> 1,536 s (-15%);
    act34 dps 8,890 identical, 508 -> 385 s (-24%). (b) os_end.txt (Ritualist end, 5,189 PoB calls): best_triggers ran the same
    per-cast support search twice per spell (Cast on Critical, then Cast on Elemental Ailment: Detonate Dead 120, Snap 326,
    Comet 325 calls each time, ~80 s repeated). Branch trigcache (~/phaph_trig, pushed): one shared cache per best_triggers.
    A/B ~/trigab.sh -> ~/trigab/trig_*.txt vs ~/kitab/kit2_*.txt; bar: identical dps / boss. Other big callers: main skill
    screens 374 + 385 + 178 + 366 calls (the 670 no-blocker search has no shortlist), Lightning Warp movement 235 calls / 116 s.)
    (16:05 11-30: running: ~/prof69.sh (mid, act34) and container os69: ~/prof69/os_calls.py logs every optimise_supports call
    (caller line, skill, metric, PoB calls, s) on Ritualist end -> ~/prof69/os_end.txt.)

70. [x] (DONE 11:30 12-01: LIVE as engine 2026-12-01.1, 276 passed, gearreuse merged, pushed, /health checked. Next speed pieces from the same profile: round 1's prefilter (665 s for 247 options, mostly gear crafting: one craft per skill and weapon) and try_skill (~1,450 s PoB time); rounds 2-3 are ~270 s, mostly optimise_tree. Not measured: other prompts (this was 1 prompt, single runs).) (11:05 12-01: A/B PASSES: round 1 top 8, round 3 picks and the ranked list identical to the digit to main; search 1,468 -> 1,212 s (-17%; round 1 1,176 -> 935 s; single runs). Round 1 PoB: try_items 14,760 -> 11,203 calls, equip 20,310 -> 16,053. Waiting on the full suite (~/gear_tests.log), then merge.) (10:55 12-01: PROFILE (main, 'Acolyte of Chayula build', 6 workers, ~/profsearch/acolyte.txt): search 1,468 s; round 1 1,176 s (80%: prefilter of 247 options to 699 s, full pass of 76 to 1,187 s), round 2 127 s, round 3 154 s. Round 1 PoB time 6,796 s over 6 threads: try_items 2,932 s (14,760 calls, 199 ms), try_skill 1,564, equip 1,346, calc 456. So gear crafting (try_items + equip + affixes + bases) is ~63% of round 1's PoB time, and the full pass crafts the 76 options' gear a second time with the same inputs (gear comes before supports). Branch `gearreuse` (worktree ~/phaph_gear, pushed, not merged, 9c8ae24): the full pass re-equips the prefilter's gear; new test fails without it. Estimate (not measured): ~170 s off this search. RUNNING ~/gearab.sh: same prompt on the branch -> ~/gearab/acolyte.txt (done.txt), then the full suite (6 cores) -> ~/gear_tests.log. Bar: ranked list identical to the digit vs ~/profsearch/acolyte.txt (Flicker Strike 764,297 ... Wave of Frost 131,559), suite green -> bump ENGINE_VERSION, merge, deploy, push.) (added 2026-12-01 10:10) Build speed, the search: since 2026-11-30.3 the search (1,400-1,640 s on the 12-01 sweep) is the
   biggest piece of a build (stages now ~1,000-2,200 s). Step 1 (measure): tools/profile_search.py times each round and sums
   PoB time per (round, command). Running: ~/profsearch.sh (container profsearch, 6 cores like the sweep, live engine code from
   ~/phaph) on 'Acolyte of Chayula build' -> ~/profsearch/acolyte.txt (done.txt when finished). Then: pick the biggest round,
   try a cut, A/B the ranked list (rule: winner and top list unchanged), full suite before any deploy.

71. [x] (DONE 16:30 12-01: 2nd prompt passes: 'bleed build' (~/bleed71) round 1 top 8, round 3 picks and ranked list identical to the digit on 2026-12-01.1 vs .2 (Earthquake Titan 1,304,655 ... Spiral Volley Deadeye 138,012); search 982 -> 856 s (-13%; single runs); prefilter 338 -> 136 s; round 1 try_items 4,542 -> 2,511 calls. Prefilter kept 32 of 102 options (old: 22): shared gear moved the no-support scores, so the boss / clear role picks were different options; why exactly not checked. Next speed pieces: try_skill (round 1, ~1,450 s PoB on Acolyte), the full pass's 75 gear crafts, optimise_tree in rounds 2-3 (~70-80 s per call).) (15:30 12-01: LIVE as engine 2026-12-01.2 (277 passed, gearshare merged, pushed, /health checked). Left: 2nd prompt. RUNNING ~/bleed71.sh: 'bleed build' on 2026-12-01.1 (worktree ~/phaph_old71 at 654b19e) then on .2, 6 cores each, one after the other -> ~/bleed71/old71.txt, new71.txt (done.txt; ~50 min estimate). Same bar; if it fails, revert generate.py's _prefilter call to the plain pool.map and redeploy.) (15:20 12-01: A/B PASSES: round 1 top 8, round 3 picks and the ranked list identical to the digit to main; search 1,212 -> 936 s (-23%; prefilter 656 -> 276 s; round 1 935 -> 657 s; single runs). Round 1 try_items 11,203 -> 5,619 calls, equip 16,053 -> 9,550. Prefilter kept 75 options, main 76 (which one dropped: not checked). Suite running ~/share_tests.log; green -> deploy.) (added 2026-12-01 14:50) Build speed, round 1's prefilter crafts gear 247 times (one per skill x weapon; try_items +
   equip ~3,150 s of round 1's 5,400 s PoB time on engine 2026-12-01.1). Branch `gearshare` (worktree ~/phaph_share, pushed, not
   merged): options with the same class, weapon, off-hand, skill kind (attack / spell / minion), totem and damage types share one
   craft in the prefilter (Acolyte prompt: 74 groups for 247 options); the full pass crafts again for options that borrowed gear,
   leaders re-use their own (task 70). New unit test fails without it. Estimate (not measured): ~200 s off the search. RUNNING
   ~/shareab.sh: 'Acolyte of Chayula build' on the branch -> ~/shareab/acolyte.txt (done.txt), then the full suite -> ~/share_tests.log.
   Bar vs ~/gearab/acolyte.txt (main): round 1 top 8, round 3 picks and the ranked list identical to the digit (Flicker Strike
   764,297 ... Wave of Frost 131,559). Only the prefilter's no-support scores may move; if the ranked list changes, check the 76
   kept options first. Pass + suite green -> bump ENGINE_VERSION, merge, deploy, push. Then a 2nd prompt (an attack prompt with
   more weapons, e.g. 'bleed build') before calling it done.

72. [x] (REJECTED 17:25 12-01, branch deleted: the full pass on shared gear moves the ranking a lot. Acolyte: same winner (Flicker Strike), but Glacial Cascade (#2, 378,401) fell out of round 1's top 8, round 3 tried another set (Gathering Storm, Vaulting Impact in; Ice Strike, Killing Palm, Wave of Frost out), search 936 -> 824 s. Bleed: round 3 identical, but ranks 6-10 changed (Rake Amazon 382,468 out, Sunder Titan 548,170 in), search 856 -> 848 s. So per-skill gear matters in the full pass; shared gear is fine only for the prefilter's cut (task 71). Raw: ~/share2ab/.) (added 2026-12-01 16:40) Build speed: round 1's full pass still crafts gear for the ~75 options that borrowed it in the
   prefilter (task 71). Branch `gearshare2` (worktree ~/phaph_share2, pushed, not merged): the full pass equips the shared gear too.
   Unlike 70 / 71 this CAN move full-pass scores (gear no longer made for that skill). Estimate (not measured): ~140 s off the
   Acolyte search. (Lighter round-1 support search was rejected 11-29, task 59: only -5% and ranking moved.) RUNNING ~/share2ab.sh:
   Acolyte then 'bleed build' -> ~/share2ab/acolyte.txt, bleed.txt (done.txt). Bar vs main 2026-12-01.2 (~/shareab/acolyte.txt,
   ~/bleed71/new71.txt): round 1 top 8, round 3 picks and the ranked list identical to the digit. Any change -> drop the branch.
   Pass -> full suite, deploy.

73. [x] (12-02 PC run: fetch_meta.py's addresses are right (the builds page fetches the same search URL), but /api/protected/ answers scripts with Cloudflare's "Attention Required" 403 from the PC too, not only the server; index-state, snapshot-versions and dictionaries work. Not worked around with browser headers. New path: engine/tools/fetch_meta_browser.js run on poe.ninja/poe2/builds/<league> in a browser -> counts JSON -> `fetch_meta.py --counts <file>` (names looked up from Python). meta_usage.json refreshed: Forbidden Rites 124,082 characters (11-17 file: 124,102), ascendancy shares sum 1.00002 (31 entries), skills (any slot, not main skill) Herald of Ice 17.9%, Frost Bomb 16.6%, Barrage 15.7%, Spark 15.5%, Comet 14.4%; Whirling Assault 3.4%. Bare `fetch_meta.py` now exits with that how-to on the 403. Not fixed: fetch_icons.py's class search + character calls hit the same 403 (caught and skipped, so it only refreshes unique icons from the economy API); fetch_meta.character() too. Tests: test_anchors 6 passed (+ counts test); full suite 3 failed / 145 passed / 131 errors on the PC both before and after the change (PoB not built here, engine/vendor missing).) (12-02: new addresses found by a Chrome session on Kyle's PC; fetch_meta.py / fetch_icons.py moved to them (snapshot-versions?league=<slug> for the version; /api/protected/poe2/builds/<version>/search and /character; /api/lookup/poe2/builds/dictionary/<hash>). From the server: index-state + snapshot-versions work, /api/protected/ is 403 (Cloudflare challenge on the server's IP, browser headers don't help). So ladder pulls run from the PC; search/character code not run end to end yet. Left: run fetch_meta.py on the PC once (Kyle).) (added 2026-12-02) poe.ninja's API changed: data/index-state has no snapshotVersions any more (buildLeagues /
   oldBuildLeagues, no version), so engine/tools/fetch_meta.py (meta_usage.json, off-meta toggle) can't find the search.
   data/build-index-state works (per-league totals + class shares). The builds search's new address is unknown: 6 guesses
   404'd, the builds web page is behind a Cloudflare challenge (403 from the server), Wayback has no recent builds calls.
   Needs a browser (Kyle's Chrome / PC session) to read the page's network calls once. Kyle 12-02 asked for the crit-ignite
   Infernalist ladder check (task 34): blocked on the same thing from the server.
74. [x] (DONE 01:20 UTC 12-03: same 152 round-1 builds scored on v0.15.0 / + 0_5_0.json / v0.17.0 (tools/patch_dps.py): 129 of 149 unmoved both sides, 4 match to the percent, 1 right way too small (Oil Barrage), 0 false, 15 missed (6 PoB calc code only, rest PoB modelling or unstated numbers); Minion Pact II needed a minion from v0.16.0 on (134 builds, -26% everywhere until removed). BREAKER.md, data/breaker/patch_practice/0_5_0/.) (added 2026-12-03 00:35 UTC, roadmap week 3: "scan the patched game -> compare with what really happened"; task 66's 'Not done: DPS') Damage grade of the blind 0.5.0 changes file: condition_scan run --base-only (new: round-1 builds, no conditions, no tree) on PoB v0.15.0, v0.15.0 + 0_5_0.json, v0.17.0, same engine code; condition_scan grade sorts each skill: match / right way / wrong way / missed / false. Running: ~/pd74.sh -> ~/pd74/{before,patched,real}.json, grade.txt. Then: write the result in BREAKER.md (Patch-notes practice), copy the three scans to data/breaker/patch_practice/.

75. [ ] (00:20 UTC 12-18: factory --rank boss added (c5412ea0); s26f uses it from its next restart.) (18:40 UTC 12-17: SEARCH vs FULL BUILD from the factory (s10 + s26, 26 built rows, engine 16.x-17.1): full boss
   / search dps, median per skill: Flameblast 3.68 (n=1), Bloodmoon 2.56 (n=2), Living Bomb 1.65 (1), Candlemaker 1.28 (3),
   Slam 1.25 (2), Bonestorm 0.74 (13, range 0.47-2.40), Rain of Arrows 0.64 (4). Rain of Arrows is #2 everywhere not
   from a dps error but its clear-weighted score (~2.2x its dps; full clear matches the score, x0.98) beating the
   others' scores, while its boss dps is 4-10x below Bonestorm's. Samples too small for per-skill corrections; not
   acted on beyond the factory's --exclude. Smith of Kitava's swap row: Candlemaker's Incinerate Staff 1,485,025 boss.) (16:10 UTC 12-09: (B) RESULT, deep finalists done (finalists_1_0_deep.json/.txt, patched 1_0, PoB 0.23.1): STAFF #1 is now Flameblast GEMLING clear 23,661,935 / boss 38,119,077 (94% ignite; worst order 20,866,166) vs Bonestorm Infernalist 14,627,210 / 9,361,687 (+62% clear, x4.1 boss); Spear as at 15:05. Deep search gives better finalists on both weapons tested, for +35-60% search time: weapon_finalists now searches deep BY DEFAULT (--normal for the old search; old normal files refuse to resume under deep). Checked in the Flameblast build: stages 99 (PoB caps at the max), every gem quality 0, so the 'Gemling stacks quality' clue does not apply. RISK, not checked: the number rests on our reading of the 1.0 note 'Cooldown removed' (Flameblast, Snap, Eye of Winter, Lightning Conduit: cooldown 0, a blast per full channel); if GGG replaced the cooldown with another limit, Flameblast and Snap (boss 17,280,696) are overrated. Re-check both on the first 1.0 PoB. Not changed: the live Whetstone search stays normal (deep adds wait time; Kyle asked for faster class builds 12-09). Left in 75: Twister (still not in deep's Spear rows), the 1.0 PoB re-check.) (15:05 UTC 12-09: deep SPEAR builds in: Wind Serpent's Fury Gemling clear 1,871,138 / boss 3,504,670, Shield Wall Gemling 1,830,447 / 2,022,976, vs the normal search's patched #1 Fangs of Frost Invoker 1,528,923 / 1,534,521 (finalists_1_0.json, built 12-08 on slightly older code): +22% / +129% and +20% / +32%. So on Spear deep's new rows ARE better full builds. Staff builds (Bonestorm, Flameblast Gemling) still running.) (12:30 UTC 12-09: (B) SEARCH A/B done (data/breaker/search_ab_75b/, patched 1_0; Staff normal = the 12-08 ~/ab75 run). Deep search (round 1b re-scores every skill with a tree) vs normal: Spear 2,326 s vs 1,455 s (+60%), Staff 2,214 s vs 1,639 s (+35%). Staff deep skill order: Bonestorm Infernalist 6,560,267, Flameblast GEMLING 3,603,590 (own ignite 100%; normal search only had Flameblast Infernalist 2,349,408), Snap 2,548,592, Hexblast Gemling 1,888,794 (new). Spear deep: Shield Wall Gemling 322,889 (bleed), Wind Serpent's Fury Gemling 320,963 (poison), both above normal's #1 Fangs of Frost Invoker 279,172 and absent from the normal search. Twister: STILL missing from deep's ranked rows (round 1b with a tree didn't put it in the top 10 skills). Search scores only: whether deep's new rows are better as full builds is not known yet. RUNNING: ~/ab75b/deep.sh (container ab75deep, weapon_finalists --deep, Spear + Staff top 2) -> data/breaker/finalists_1_0_deep.json, log ~/ab75b/deep.log ('deep exited' at the end; guess ~4-5 h). Compare with finalists_1_0_noborrow (Staff) and the 12-07 Spear builds (Fangs Invoker 1.42M clear, Twister Gemling 2.53M, unpatched). weapon_finalists --deep added (tools only, 6 dedup tests pass).) (10:40 UTC 12-09: (A) DONE. No-borrow re-run (ab75fin2, finished 07:14 UTC, finalists_1_0_noborrow.json/.txt): every row is its own skill (boss sources Snap 100%, Shockburst 100%), no duplicates, so no reserve row was built. Staff #2 Snap Infernalist clear 12,405,920 / boss 17,280,696 (beats Bonestorm's boss 9,361,687; Bonestorm stays #1 on clear 14,627,210); Crossbow #2 Shockburst Deadeye clear 9,612,468 / boss 7,616,906 (was 8,180,701 / 6,606,244 with Rapid Shot borrowed). Finding: Snap's clear and map numbers are identical to the borrowed run (12,405,920 / 10,302,555): the borrowed skill only changed boss DPS, so the 03:10 'Snap = the Bonestorm build' flag was wrong for clear; the dup check reads boss sources only. Not built: Flameblast alone (not reached: no row was a duplicate). File has no pob_version (run started before 7c92325). Left in 75: (B) round-1 prefilter A/B.) (00:40 UTC 12-08: (a) DONE on the PC (pc-1207, merged c8ae297, 32 min, unpatched): Flameblast + Oil Grenade Gemling Crossbow clear 599,658 / boss 974,615 vs Rapid Shot Deadeye 9,097,160 / 7,251,123 (-93% / -87%); Twister Gemling Spear clear 2,528,781 / boss 1,091,653 vs Fangs of Frost Invoker 1,417,802 / 1,418,800 (+78% / -23%; engine's Whirling Slash routine counted, x1.16). So Twister beats our Spear #1 on clear: a search miss. finalists_1205 saved only the top 2, so where Twister ranked is unknown: (01:45 UTC: Spear search alone (~/spear75/spear_search.json, 1826 s, main code): 38 ranked, Twister NOT among them (#1 Fangs of Frost Invoker 270,066). Twister-only search (~/spear75/twister_search.json, 1472 s): ROUND 1 SCORE 6,971 (base class, no tree), then 183,042 on its best ascendancy (Deadeye; Gemling 127,425 = #7) once round 2 adds the tree. So round 1's prefilter cuts it in any multi-skill search: a 26x jump from round 1 to round 2 is far beyond other skills (cause not found yet). Second problem: even round 2's best (183k) is below Fangs Invoker's 270k, while full builds give Twister Gemling 2.53M clear vs Fangs 1.42M: search score vs full build disagree ~3.5x the other way (known per-skill error, task 38). (02:30 UTC: ROUND-1 CHECK done (round1_spear.json, Mercenary, no tree, mid stage): no supports Twister 2,882 / Fangs 4,493 / Lightning Spear 3,454; full supports Twister 6,971 / Fangs 26,733 / LS 22,583. Round 1 already counts the Whirling Slash routine (x1.23-1.40). The gap is supports: Fangs and LS take Elemental Armament II + Elemental Focus (x6), Twister is plain physical in round 1 (x2.4), while the full Gemling build turns it elemental (Blazing Critical, Elemental Armament II, Fan the Flames) and wins. So it's not a bug in one number: round 1 (no tree, gear crafted before supports) underrates skills whose damage comes from what the tree / gear adds (Twister x3.8 low vs Fangs; after the tree x0.68; full build x1.78). Fix is design work, needs an A/B: e.g. keep the top N per weapon-skill by round-2-like score, or a wider prefilter for single-weapon searches. Not started.) Was: compare round-1 PoB output for Twister vs Fangs (which fields: hits, projectile count, whirlwind / elemental ground config) and fix the cause; then re-run the Spear search.) Flameblast (b): stages are counted (STAGE_RULES 10); clue not checked: its quality is 'ailment effect per stage' and Gemling stacks quality.) (12-07 23:10 UTC: (a)'s specs written: data/breaker/calibration_75.json, PC_TODO job 2 has the run line; lead_builds.py takes --leads FILE. Waiting on a PC day.) (added 12-06 from Kyle's Gemini search 'expected broken in 1.0'; one-source claims, not checked) Calibration: the
   community's top 0.5 builds vs our search. Gemini: Oil Grenade + Flameblast (+ Tornado) Gemling Legionnaire was the most
   played 0.5.x build ("16.5% of day-3 ladder"), Ice Shot Deadeye 7.1%, Disciple of Varashta djinn minions, Twister
   Gemling (spear). Our finalists_1205 top 2 per weapon: Crossbow = Rapid Shot / Armour Piercing Rounds Deadeye, Spear =
   Fangs of Frost / Glacial Lance: neither meta build made it. (a) PC job: full Uber builds of Flameblast + Oil Grenade
   Gemling (Crossbow) and Twister Gemling (Spear), best of 3 orders, vs our weapon #1; (b) if far below, find why (grenade
   / tornado / Gemling quality maths PoB or our search misses) before trusting the ranking on 1.0. Popularity isn't DPS
   (no-unique gear, ease), so a gap alone isn't a bug. Also from the same doc, to look at in PoB only: Calgyra's Arc +
   Attrition parry stacking claimed "107% more damage for 6 s" on weapon swap (Reddit, May 2026), and a Sorcery Ward
   re-equip snapshot (a game bug, not PoB-testable). Source: Kyle's Google Doc 1aF-SdU0R_KhEPrE9pPt5l27d7sVcLRH3s1AZpldJtFA.

76. [x] (DONE 16:10 UTC 12-08: report, artifact, Acts 5-6 rename live) (added 08:05 UTC 12-08, Kyle going to bed, PC left ON: "I want to see some broken builds and theories in the
   morning! 1.0 launch day predictions.") NIGHT PLAN, in order, each step committed + pushed:
   (a) Server: ~/theories10.sh (container theories10, 2 cpus, started 08:00 UTC, log ~/theories10.log) builds
       data/breaker/theories_1_0.json on the PATCHED game: Flameblast Infernalist Staff vs Comet, Flameblast Gemling Crossbow
       vs Rapid Shot, Lightning Conduit / Arc / Eye of Winter Stormweaver vs Spark, Shockburst Rounds Deadeye vs Rapid Shot.
       Out: data/breaker/theories_1_0/ + theories_1_0.txt. Resumable: if it died, re-run ~/theories10.sh. Guess ~3-5 h.
   (b) PC (PC worker [ebc238]): pc-dec7 patched run (leads 9 of 10, finalists 17 at 06:47 UTC), then Staff + Wand finalists
       re-run on a212294 (asked 07:45). When its status says done: review, merge pc-dec7 into main (pc-* -> main merge is the
       server session's job), compare lead_builds_1_0 (patched) with lead_builds_1205 (unpatched) per lead.
       If the PC goes idle with time left, message it a next job: patched builds of FINDINGS ideas it can model.
       07:45 UTC: PC leads DONE (10 of 10, 268 min); patched vs unpatched table is in LAUNCH_PREDICTIONS_1_0.md section 1
       (Comet x2 boss: real, cast-time change checked in PoB; Skyfall / Earthquake / WSF lose). pc-dec7 not merged yet
       (finalists still running).
   (c) draft exists: LAUNCH_PREDICTIONS_1_0.md; fill section 4 from theories_1_0.txt, add the finalists top list.
   09:45 UTC: PC finished everything (finalists_1_0 + Staff/Wand re-run); pc-dec7 MERGED (697b6eb). New PC job 7
       (PC_TODO, theories_1_0_pc.json: Arc, Shockburst, Eye of Winter, Spiral Volley -> theories_1_0/ on branch pc-dec8),
       message sent. Server: ~/theories10_stop.sh stops theories10 after its 3rd lead (Flameblast x2 + Lightning Conduit);
       then commit theories_1_0/ and run the report (lead_builds.py report). Merge pc-dec8 when the PC is done.
   10:35 UTC: PC had NOT started job 7 (idle, no pc-dec8; nudged once). Hedge: ~/theories10b.sh (container theories10b,
       4 cpus, log ~/theories10b.log) builds Spiral Volley then Eye of Winter -> data/breaker/theories_1_0_srv/. If the PC
       never starts, Arc + Shockburst are left: run them the same way after theories10 stops (~/theories10b.sh with those names).
   11:35 UTC: theories10 stopped after 3 leads (LC done). PC still not started. ~/theories10c.sh (3 cpus) builds Shockburst then
       Arc -> theories_1_0_srv/. LC and Spiral Volley in the report. Left: Eye of Winter (10b), Shockburst + Arc (10c), then final report.
   12:30 UTC: Eye of Winter done (0.71M clear / 0.08M boss vs Spark 3.51M / 1.29M, weak), committed + in the report.
       theories10c (Shockburst, then Arc) still on Shockburst (started ~11:35; log stays empty until a lead finishes).
   13:35 UTC: Shockburst (9.61M / 7.62M vs Rapid Shot 10.68M / 8.46M) and Arc (1.71M / 2.25M vs Spark 3.51M / 1.29M) done,
       committed, in the report with a 'Short version' at the top. All theory builds DONE. Kyle note queued in pending.txt for the 15:00 UTC morning report; keepalive quiet until 15:05 UTC. Next after Kyle reads it: his call (publish? Interludes?).
   15:00 UTC, Kyle: (1) report as a private artifact: https://claude.ai/artifact/6Df4oNyydBHKxXV4AvAVBr (design/launch_predictions_1_0.html);
       (2) rename Interludes -> 'Acts 5-6' (display only, key 'interludes'; 9af8633, page 2026-12-08.1 pushed). Full suite running
       (~/rename_full_tests.sh -> ~/rename_full_tests.log); if green, deploy the engine (ENGINE_VERSION 2026-12-08.1) for gear.py's name.
       Not checked: whether the stage's levels (60-62) still fit the end of Act 6 in 1.0. PC: Kyle told it can close (nothing running).
   16:10 UTC: full suite 286 passed (test_reveal needs data/reveal_1_0 copied in; the first run's 1 fail was my harness).
       Engine 2026-12-08.1 LIVE: /catalog shows 'Acts 5-6'. Also ships main's engine changes since 12-02.1 (Flameblast
       one-blast-per-channel fix a212294 etc.; game data still 0_5, patch mode tools-only).
   (c) MORNING REPORT by ~14:00 UTC (7 am Mazatlan): LAUNCH_PREDICTIONS_1_0.md at repo root, plain words for Kyle:
       top predicted strong builds (with numbers, patched vs unpatched, each labelled estimate), the broken-build theories
       from pc-dec7 FINDINGS.md (Flameblast, Galvanic Rounds, Coward's Legacy + Pain Attunement, Spell Totem, Spiral Volley,
       Stone of Lazhwar + Bloodbarrier block), losers (Infernalist -80%+, crit off the tree), what was NOT modelled
       (new tree / classes / gems, notes with no numbers, Interludes removed). Ask Kyle before publishing it anywhere
       (a private artifact is fine to offer). No ntfy before 8 am Mazatlan (15:00 UTC); one short ping after if done.

77. [ ] (added 18:55 UTC 12-09, server) **Next-PoB readiness (the 1.0 PoB will likely carry PoB dev's 12-09 changes).**
   PoB released nothing with 1.0 data yet (newest 0.24.0, 12-08). Image poe2-optimizer:pobdev = PoB dev 0ed218c (12-09 10:08 UTC).
   Found by running our engine on it (~/trig/probe*.py):
   (a) PoB #2652 ("same name base types", 12-09): item bases keyed by GGG id, not name. Our gear crafting died on it
       ("could not parse item base": runner listed 'Metadata/.../FourQuarterstaff8Endgame' as a base name). FIXED in
       runner.lua (itemBaseByName / eachItemBase, works on both layouts; one base per name, PoB's default).
   (b) PoB #2589 (triggers, 12-09): PoB now models Cast on Crit / Thundergod / Cast on Elemental Ailment / support triggers
       itself. The triggered spell's damage already has the 20% less, and triggers.py took it again (Comet per cast 387.03
       -> 309.62). FIXED: no second 20% when PoB reports SkillTriggerRate; PoB's rate kept as pob_casts_per_sec. One
       crit attack compared (Lightning Spear, mid gear): PoB 0.626 trigger DPS vs ours 0.694 (both 0.002 casts/s; tiny sample).
       Not decided: switch to PoB's own trigger DPS instead of our energy estimate (Kyle-facing numbers; compare on real builds first).
   (c) Same PR: ignite chance now counts flammability (Ice Strike attack 0.44% -> 10.52%), shock chance after mitigation
       (lower). Builds near 100% ignite chance from other sources: not checked.
   Full suite on pobdev (with (a) + first (b)): 290 passed, 1 failed: test_cast_on_crit_setup_is_kept_or_cleanly_removed. Cause:
       with PoB's trigger rate as Speed, TotalDPS / Speed gave Firestorm 4,957,186 per cast (PoB doesn't scale its DPS by
       the rate), so a +1015% Cast on Crit setup. FIXED: on a trigger-aware PoB, per cast = PoB's AverageDamage (equals
       TotalDPS / rate for Snap, Comet; low for multi-hit spells). Now both PoBs pick Snap + Detonate Dead +2.4% on the
       test Monk; test_triggers + that test pass on both (11 passed each).
   Full suite on latest (0.23.1): 291 passed. COMMITTED (not deployed: on 0.23.1 both fixes take the old path).
   NOTE: commit 5552fc0's message says 'pobdev 291 after fix': wrong, only 11 trigger tests were re-run on pobdev after the
   Firestorm fix. Full pobdev re-run (19:02-19:42 UTC, all fixes): 291 passed, 0 failed.
   20:40 UTC RATE CHECK (data/baseline/pobdev_1209/rates_pobdev.jsonl, probe6.py): Cast on Crit + Comet on 12 attacks,
       crafted mid gear (crit 5-12%), PoB dev's own trigger rate / ours: bossing x0.66-x1.86 on 8, x5.76 Galvanic Shards,
       x5.90 Rolling Slam; mapping x0.38-x1.94. Two quarterstaff attacks 0 crit: real data (Dreaming Quarterstaff
       CritChanceBase 0; the crafter picks it when crit isn't scored), not a bug. No saved live guide has a Cast on X
       setup to replay (checked the jobs DB). Recommendation (Claude's, not decided): when the 1.0 PoB lands, show PoB's
       own trigger rate (maintained, checked against the wiki by PoB's devs; ours has unverified rules) and keep ours as
       the fallback for older PoBs. Not built yet: the multi-hit gap (Galvanic / Rolling Slam) is not explained.
   21:00 UTC: preflight on pobdev ok (0 errors, 6 warnings; new: 3 'Shrine Sceptre (Purity of X)' trade-check names are
       one name 'Shrine Sceptre' now: eachItemBase keeps only PoB's default of the three; not handled). catalog_diff said
       1502 of 1510 bases reworked (PoB adds id / name / implicitLines): catalog_snapshot leaves those out -> 12 real
       (8 new Runeforged bases + Shrine Sceptre). Latest still 0 reworked. Files in data/baseline/pobdev_1209/.
   22:50 UTC: same-name bases. Older PoBs kept one base per name (Lua table) except Shrine Sceptre's 3 suffixed ones;
       pobdev lost 2 of those 3. runner.lua now lists same-name bases that differ by implicit as 'Name (implicit)' and
       pins the exact base ('Base Type Id' line, in newItem) when parsing; checked: each of the 3 sceptres equips its own
       base on pobdev and latest. 'equipped' also returns base_id / base_implicit. Full suites: pobdev 291 passed,
       latest 291 passed. Committed (not deployed: no change on the live PoB except the sceptre names stay as before).
   00:00 UTC 12-10, rate gap (probe9/10 in ~/trig): PoB's energy per crit = min(power x crit damage / ailment threshold,
       power), same shape as ours; rate = Speed x DpsMultiplier, same as our hits/s (Rolling Slam 1.336 both). Difference:
       PoB uses the UNMITIGATED per-type crit average (<Type>StoredCritAvg); we use mitigated AverageDamage. Rolling Slam vs
       boss: unmitigated combined avg 1,325 vs AverageDamage 651 (x2.0 of the x5.9 gap). Does NOT explain Lightning Spear
       (PoB x0.85 of ours though unmitigated is ~x2 higher): rest unexplained (gem-level energy? StoredCritAvg not readable
       via calc; 'outputs' shows <Type>StoredCombinedAvg on 0.23.1). Stopped here: mid-gear rates are ~0.001-0.006 casts/s.
   21:05 UTC 12-10 BASELINE on pobdev (base77, 14 of 15 prompts; 'highest dps build possible' still running after ~1 h, and
       0.23.1's run never finished it either): data/baseline/pobdev_1209/compare_0.23.1_vs_pobdev.txt. NO NEW FAILURES: the 3
       FAILs (dagger bleed 0%, cast on crit relaxed, poison bow relaxed) are FAILs on 0.23.1 with the same reasons. Same skill +
       ascendancy on all 14 (poison bow: Amazon -> Deadeye). DPS moves: cold spell / minion-for-new-player Skyfall Infernalist
       10,694,822 -> 25,193,577 (x2.36; setups now Spellslinger + Energy Capacitor and Demon Form, not on 0.23.1), Block ES
       Bonestorm x1.55, Lightning Arrow x1.60, Skeletal Storm Mage x1.19; Essence Drain 1,163,308 -> 853,699 (-27%), Flameblast
       ignite 4,813,030 -> 3,915,469 (-19%). Seconds not comparable (3 cpus + deepall running vs the 0.23.1 run).
       Side findings: (1) the cast-on-crit relaxed note still says 'How often it triggers isn't modelled yet' on pobdev,
       where PoB models it: stale text on the 1.0 PoB. (2) 'minion build for a new player' gives Skyfall Infernalist (not a
       minion skill) on BOTH PoBs: off-theme, not flagged by compare. Not looked into yet.
       21:49 UTC: 15th prompt done: 'highest dps build possible' -> Bonestorm Infernalist Staff 8,602,632 (5,990 s; read as
       deep search + bossing). Yet 'cold spell' on the same PoB found Skyfall Infernalist boss 21,390,458: the deep search
       picks by its search score, not the full build (the known task 38/75 search-vs-build gap; run had no log, so where
       Skyfall fell out is not known). Not changed.
       21:51 UTC p11 RESULT: the pobdev Skyfall build loaded on 0.23.1 gives IDENTICAL numbers (FullDPS 25,193,577, ignite
       22,002,449 + Skyfall 3,191,128, crit 47.74%, ignite chance 100%). So the x2.36 is NOT PoB math: the engine chose a
       different build (Spellslinger + Demon Form setups etc.). Whether from pobdev's data or our engine changes since the
       12-09 01:13 baseline: RUNNING ~/trig/p11l.sh (cold spell on 0.23.1 with today's code -> ~/trig/p11/latest_build.json).
       22:20 UTC FIXED side finding (2): 'minion' requests skip Skyfall and Unearth (PoB tags both Minion; the player's
       spell does the damage) in generate.main_skills + 2 tests. Suites latest 296 passed, pobdev 296 passed; LIVE as engine
       2026-12-10.5 (/health checked).
       22:42 UTC p11l RESULT: today's code on 0.23.1 gives Skyfall 10,694,822 = the 12-09 baseline exactly, so our engine
       changes since then are not the cause: the engine BUILDS differently on pobdev's data. probe12 (both builds on 0.23.1,
       probe11/12.py in data/baseline/pobdev_1209/): Demon Form is x1.35 of the pobdev build (25,193,577 -> 18,705,521
       without it); Spellslinger adds 0 (dead setup: kept though it does nothing; not looked into); the rest x1.75
       (18.7M vs 10.7M) is gear / jewels / tree: different bases (Dueling Wand vs Acrid Wand, Tasalian vs Leyline Focus, Jade
       vs Stellar Amulet, other helmet / gloves / body), 7 jewels vs 6, ignite 22.0M vs 9.0M at crit 47.7% vs 59.6%.
       Likely (guess, not checked) the re-keyed base list (eachItemBase) gives the crafter different base candidates on
       pobdev, and the 0.23.1 crafter misses better bases it could use. Why 0.23.1 didn't take Demon Form: not checked.
       So for 1.0: same build = same numbers; expect different (here better) build choices, not a math change.
       00:00 UTC 12-11 CAUSE of the rest (probe14-16, files in data/baseline/pobdev_1209/): swapping parts of the pobdev
       build into the 0.23.1 one: items x1.04, tree x1.15, CONFIG x1.36 = 'enemy Shocked' assumed on pobdev only. Rule
       bug: auto_config kept an ailment 'up' when chance x uses/s x duration >= 0.9 (expected applications, not uptime):
       23% shock x 0.578/s x 8 s = 1.06 -> 'up 100%', really 1 - 0.77^4.62 = 70%. FIXED in runner.lua (ailmentUptime:
       1 - (1-c)^n, or min(1, n) when every hit applies it; ailment_rates returns uptime) + test. pobdev Skyfall build
       25,193,577 -> 16,795,718. Effect on 171 saved builds (uptime_fix_saved_builds.txt): 140 same, 31 lose a condition,
       17 lose DPS x0.68-x0.97 (13 of them Shock, x0.68-x0.89). CAVEAT: the rate is still uses/s x chance per hit; a
       skill hitting several times per use gets more chances than counted (old and new rule alike), so for multi-hit
       skills the new rule may be too strict. Not checked: a hits-per-use field in PoB output. Suites latest 297, pobdev 297
       passed; LIVE as engine 2026-12-11.1.
       01:10 UTC 12-11 CAVEAT FIXED: ailment hits/s now = HitChance x (HitSpeed or Speed) x DpsMultiplier, as PoB prices
       ailments itself (CalcOffence 'hitRate'); ailment_rates returns hits_per_sec. vs the original c x n rule on 171 saved
       builds (uptime_fix_saved_builds_hitrate.txt): 151 same, 20 lose a condition (10 lose DPS x0.68-x0.97, 7 of them
       Shock), 2 GAIN Poison (DPS effect not measured). Suites latest 297, pobdev 297 passed; LIVE as engine 2026-12-11.2.
       Not changed: combo_scan.py (Lodestone tool) still uses speed x hit chance without DpsMultiplier.
   Left: why the 0.23.1 crafter/setup search misses this build (worth ~2.4x on Skyfall; next step: craft gear for the
   latest spec on both PoBs and diff the base candidates); Spellslinger kept with 0 DPS; decide PoB's trigger DPS vs ours
   on real builds (on the 1.0 PoB). (12-16: Spellslinger = Dueling Wand implicit, listed as a granted skill: see START HERE 05:45.)

78. [ ] (added 03:15 UTC 12-11, Kyle) **1.0 launch: engine on 1.0 data as soon as PoB has it; Shadow + Duelist builds ASAP.**
   Game goes live ~18:00 UTC 12-11 (11 am Mountain). Kyle: switch live overnight ONLY if every gate passes (memory
   launch-1-0-autoswitch). Set up 03:00 UTC: cron ~/routines/launch_watch.py (every 15 min; PoB releases, dev tree
   version + class list, poe2db; log ~/launch10/watch.log, state watch.json) starts ~/routines/launch_pipeline.sh
   (git archive HEAD -> image poe2-optimizer:pob10 at the PoB ref -> preflight -> catalog_diff -> full suite -> 15
   baseline prompts in 3 shards -> switch live for a RELEASE with a new tree; dev-only = staged). One line of state:
   ~/launch10/status; history ~/launch10/history.log. Dry run 02:10 UTC on dev 2c245cc8 (0.24.0, tree 0_5): build + preflight ok.
   EVERY WAKE: read ~/launch10/status + watch.log. On FAILED: fix the cause (likely preflight names: Bleed I-V, tags,
   bases; see LAUNCH_1.0.md), commit, push, rerun by hand: `~/routines/launch_pipeline.sh <sha> release rel_<tag>b`.
   When dev_classes gains Shadow / Duelist: write the PC2 job list (PC_TODO job 10): best build per ascendancy.
   PC: job 9 (preload extraction, PC worker, overnight), job 10 (PC2, after Kyle sets it up).
   05:35 UTC 12-11: PC1 PAUSED for Kyle's gaming (stop message sent to PC worker [58b1f1]); Kyle: PC1 may resume at 11 pm
   Mazatlan = 06:00 UTC 12-11. 05:55 UTC: Kyle says PC1 ready; resume message sent. Steam auto-downloads the 1.0 patch at
   07:00 UTC (midnight MST) on PC1: job 9b can start after that.
   06:05 UTC: Kyle still gaming: PC1 light checks only until 06:55 UTC; full power 06:55-14:00 UTC (Kyle logs in 7 am MST);
   heavy work stopped + pushed by 14:00 UTC. Message sent. PC2 session 'PC2 worker' exists but was offline at 05:30 UTC.
   04:40 UTC 12-11: ~/wip/grants_skill_tree_fix.patch as written was far too slow: probe21 (fresh tree on the 0.23.1 Skyfall
   Infernalist, 1 cpu) old code 471 s, patched still running after 2 h 08 min (stopped). Reworked in runner.lua: one real
   rebuild per skill-granting node per pass, later scans scale the what-if score by the measured ratio. probe22: 361 s,
   FullDPS 24,057,221 and Demonic Possession taken = identical to the old code (old code already took it, as ascendancy
   filler). So on this build no gain; the fix matters only when ascendancy points run out before the filler. No test
   that shows the difference yet. Full suites (pobdev + latest) running on it (~/trig/suite_*.log).
   combo_scan.py DpsMultiplier change: suites latest 297, pobdev 297 passed; LIVE as engine 2026-12-11.3 (02:25 UTC).

   06:13 UTC 12-11 PIPELINE RAN on PoB dev be5bcfba: dev tree 1_0 with SHADOW (Assassin, Infiltrator) + DUELIST (Knight,
   Master at Arms) since 05:30 UTC; gems still 0.5 data (0 new skill gems). Preflight ok; suite 3 failed / 294 passed:
   Gemling 'Neurological Implants' gone in 1.0 (stale test; 8 points spent fine), Abyssal Lich spends 0 points (1.0 tree:
   13 own nodes 'Abyssal Lich', Lich 19 separate; cause not found yet), Megalomaniac lists 0 notables (not looked at).
   These would also block the auto-switch on the 1.0 release: fix before it lands. Image poe2-optimizer:pob10 = that dev.
   06:58 UTC RUNNING ~/s10/blind.sh (container s10blind, pob10, 4 cpus): skill search for the 4 new ascendancies ->
   ~/s10/out/blind_new4.json, log ~/s10/blind.log. PROVISIONAL (0.5 gems on the 1.0 tree).
   (engine 2026-12-11.4 LIVE 06:35 UTC: tree optimiser prices skill-granting passives; suites latest + pobdev 297 passed.)
   10:55 UTC: PoB dev 9a094f80 (09:46 UTC) = "Release 0.25.0 (#2712)": CHANGELOG v0.25.0 dated 2026/12/11, 1.0 passive
   tree, THIRD WEAPON SET, many 1.0 mods. Tag/GitHub release NOT out yet (latest still v0.24.0 from 12-08, 0.5 tree).
   Gems.lua still 0.5 (dev_new_gems 0). launch_watch.py now holds dev runs while the dev head is a "Release ..."
   commit (backup .bak-1211b), so the v0.25.0 release run (switches live if all gates pass) isn't stuck behind a
   dev run. dev_45fa3421 still on baselines (suite 299 passed / 2 skipped); release waits for its lock (est. ~1 h).
   Third weapon set: CountAllocNodes only appends a 7th value (ws1/ws2 positions unchanged). Pre-check 11:21 UTC,
   image poe2-optimizer:p25 (PoB 9a094f80): test_engine, pob_fixes, tree, triggers, items = 78 passed, 2 skipped
   (31 min on 2 cpus). Full suite not run yet (the release pipeline runs it).
   PC1: Steam installed 1.0 by itself (build 27308842; 08:23 UTC queued, 09:13 downloaded 101.1 GiB, 09:29
   installed); job 9b exported raw 1.0 data to pc-preload (6761725, 09:31 UTC): 1398 named gems (323 new vs 0.5),
   Shadow Assassin/Infiltrator, Duelist Master at Arms/Knight. Job 9d (own10 image from PoB's exporter on the 1.0
   files) NOT started: PC1 + PC2 offline in ListAgents since ~09:31 UTC. Needs Kyle to bring PC1 back.
79. [ ] (added 06:20 UTC 12-11, Kyle: "start on Shadow and Duelist builds with just our game files before PoB")
   No real DPS without PoB having the classes: the engine prices everything through PoB. Two parts:
   (a) SERVER, now: from data/reveal_1_0/skills.json (poe2db 1.0 text, shown_on Shadow / Duelist): list each class's
       skills + supports with weapons and tags; check which mechanics the engine can't handle yet (Darkness / Ambush /
       Stealth, Impale extraction, traps, Ready Stance, remnants...) and fix or flag them now; write ready-to-run build
       specs + the PC2 / server job list (best build per ascendancy) so builds start the minute PoB has the classes.
       Output: data/shadow_duelist_1_0/ (plan.md + specs.json).
   (b) PC1, after the 07:00 UTC patch download: try PoB-PoE2's own exporter (src/Export) on the 1.0 files to make our
       own provisional 1.0 PoB data (tree with Shadow / Duelist, gems, bases). If it works: provisional builds on it,
       labelled PROVISIONAL (new ascendancy lines PoB can't parse count as 0), never live. If not: say why, stop.
   12:05 UTC 12-11 (a) DONE: engine/data/shadow_duelist_1_0/plan.md + specs.json (60 skills, 58 lead_builds specs:
   24 normal, 26 ambush/payoff/shade = expect underrated, 8 traps with a placeholder weapon). Checked on p25 (PoB
   0.25.0 release commit): 59 of 60 Shadow / Duelist skills NOT in its Gems.lua (Heavy Swing only); asc_parse unchanged
   from dev (Assassin 9/24, Infiltrator 9/28, Knight 6/16, MaA 20/64). Gaps: no Ambush mod in PoB, PoB impale = PoE 1
   model with 0 stacks, Shades none, Glory lines unparsed: all count as 0 (under, not over). Trap item slot not known.
   Job list in plan.md (factory --only the 4 new, then specs). (b) waits on PC1 (offline).

80. [ ] (added 06:45 UTC 12-11, Kyle) **/top-builds page**: Whetstone build links (/?b=<job id>), linked from the home page.
   Sections: "10 most broken builds", then 3 builds per class. Fill only with builds proven on the 1.0 PoB.
   Plan: api/static/top-builds.html + top_builds.json (hand-kept list: job id, class, ascendancy, skill, boss / clear DPS,
   one line why), same look as index.html; empty-state text until filled; home-page link added only once it has builds.
   Defaults until Kyle says otherwise: ranked by Uber Endgame boss DPS (engine numbers, PoB 1.0), each with its toughness
   (EHP) shown; 3 per class = 3 different main skills; every number labelled as the engine's PoB number, not tested in game.
   Page can be built tonight (not linked, not filled); going live with builds = after the 1.0 builds exist.
   07:20 UTC 12-11 LIVE (Kyle: "start using the page now", placeholders OK if labelled untested): page 2026-12-11.1,
   a0b0060. Kyle's rail: jump-to-class + ascendancy filter. RULE (Kyle): after EVERY engine / PoB update and whenever a
   stronger guide is saved, re-run tools/top_builds.py (export + build) and push, so the page always holds the best
   builds. Pre-11-18 Hexblast guides are left out (usage-limit bug); other pre-11-18 guides show "Older engine".
   API routes /top-builds + /top_builds.json in app.py go live with the next engine deploy (Pages serves it already).

81. [ ] (added 07:45 UTC 12-11, Kyle: "full reign over the next 3 days, I want this machine pumping out builds")
   **1.0 build factory.** The moment PoB has 1.0 GEMS (dev or release; the watcher must also trigger on a dev gem-count
   change, not only tree/classes): (1) blind search, deep, all 26 ascendancies (Lodestone: no class rules) ->
   (2) weapon_finalists deep, every weapon -> (3) Lodestone scans (combo / stack) for off-meta breakers -> (4) full
   guides for the top candidates through the app queue (real /?b= links; raise JOB_WORKERS for the window, keep 1 slot
   for friends) -> (5) /top-builds: "10 most broken" = the strongest proven builds nobody would think of (flag which
   are off-meta vs known), then 3 per class (Whetstone class-weapon rule) -> push. Use every core: server 8 + PC1
   (14:00 UTC stop today) + PC2 when online. Usage: no throttle until ~12-14 (memory usage-budget).
   Prep now: the factory script (~/routines/factory_1_0.sh), watcher trigger on gems, dry run on pob10.
   ~08:50 UTC: tools/factory.py (per ascendancy: unlocked search -> top N skills -> full Uber builds with stage + spec;
   resumable; --only splits over processes / PCs; report ranks every row). Watcher gem trigger done (every 5 min).
   Dry run RUNNING: Assassin, top 1, 1 order, pob10 -> ~/s10/out/factory_dry.json, log ~/s10/fdry.log.
   09:20 UTC FINDING: PoB dev's 1.0 tree has the new ascendancies but calculates only part of their lines (runner
   asc_parse): Assassin 9/24, Infiltrator 9/28, Knight 6/16, Master at Arms 20/64, Martial Artist 12/27, Spirit Walker
   18/35 (rest >= 60%). So Shadow / Duelist searches on it rank generic skills (Bonestorm Staff tops Knight and Master
   at Arms, and the Assassin dry run). blind search on the 4 new ascendancies stopped after 2 of 4 (results in
   ~/s10/out/blind_new4.json; not worth more CPU). Factory DRY RUN OK 09:11 UTC: Assassin search 2611 s -> Bonestorm
   Staff built in 1187 s (1 order), boss 1,986,792 / clear 2,285,450, stage (81 KB) + spec saved, handoff.py lists it 'ready'. Preflight now WARNs per ascendancy under 60% parsed. When PoB's
   parser catches up (release), the factory's Shadow / Duelist rows mean something; until then label them underrated.
   Time guess (not measured for factory): search ~45 min per ascendancy (2711 s Master at Arms in blind), build ~25 min
   per order -> 26 ascendancies x top 2 x 1 order ~ 13 h on the server at 3 at once; split with PCs.
   Kyle 12-11: don't rebuild old 0.5 guides (not a priority); future guides must never show items without stats
   (test_every_unique_shows_its_stats added; newest guides checked: every item has stats).

82. [x] (added 08:05 UTC 12-11, Kyle) **Lodestone -> Whetstone handoff** (nothing exists today: Lodestone saves only a
   summary + PoB code). (a) Lodestone tools (weapon_finalists, lead_builds, factory) save the FULL Uber StageGuide
   (asdict) of every built row. (b) A guide request can carry that stage ("end_stage"): build_guide uses it as the Uber
   stage exactly (persistent version of guide._PREBUILT), builds the other 6 stages normally (endgame-first leveling).
   (c) tools/handoff.py submits it through the app queue -> real /?b= link; /top-builds marks it a Lodestone find.
   Numbers must match Lodestone's to the digit (test). Old Lodestone rows (summary + code only): not backfilled.
   Needed before the factory's step 4.
   ~08:40 UTC 12-11 BUILT (448df9f): path_luck.best_of rows carry "stage" + "spec"; POST /guides/handoff (local only);
   run_guide uses the stage as the Uber stage exactly + a note; tools/handoff.py list/send. Tests 30 passed (handoff,
   api, run_guide_leveling). Full suites running (~/trig/suite_*.log); endpoint goes live with the next engine deploy.
   LIMIT: a handoff builds the other 6 stages on the LIVE app's PoB, so a Shadow / Duelist handoff needs the site on a
   PoB that has them (1.0 release). Not yet tested end to end on the live app.
   10:42 UTC 12-11 DONE, end to end on the live app (engine 2026-12-11.5): factory Infernalist top 1 on live PoB
   (search 2307 s, build 1415 s) -> Bonestorm | Staff boss 8,516,819 / clear 13,300,798 -> handoff.py send -> guide
   c587c6fc74044e35bae69f397b7ff234 done in ~20 min. Its Uber stage equals the factory stage field for field (dps
   8743023.03, PoB code, gear raw, supports, notables: no field differs). Every item in all 7 stages shows stats.
   /top-builds: #2, "Lodestone find" chip (cc2f804). Clear DPS "-" on most cards fixed: builds with no separate clear
   skill keep it in stage "clear", not "clear_dps"; export now reads both.
83. [ ] (added 08:05 UTC 12-11, Kyle) **Rotation builds**: endgame builds that use several damage skills together
   (set-up skill + payoff skill, 3-4 damage skills in a rotation). The engine has boss skill on set 2, triggers,
   kept-up conditions, but no multi-damage-skill rotation. Look at how strong 1.0 builds do it (Mobalytics / poe.ninja
   via the PC), then decide how to model it (share of time per skill, debuffs one skill applies for another). After 82.
   12:00-13:00 UTC 12-11 STEP 1 BUILT (6863d89, not used in guides yet): runner `rotation` handler + pob.rotation().
   PoB keeps the uncapped rate as CastRate and caps Speed by cooldown / usage limit, so a skill used whenever ready takes
   share = Speed / CastRate of the time at its own DPS (Frost Bomb 0.167 / 2.66 = 6.3%); a filler (share 1) fills the
   rest; cooldown skills kept only while dps/share beats the filler. Test: naked Stormweaver Spark + Frost Bomb, gain
   x1.18. Bonestorm Infernalist + Frost Bomb / Hexblast / Comet / Flame Wall: gain 1.00 (none beats Bonestorm).
   NOT modelled yet: set-up -> payoff (one skill's debuff / Glory / charges feeding another), weapon-swap time, DoT
   outliving the time share. STEP 2 (payoff): Glory skills. PoB gives HeavyStunBuildupAvg (% of the boss's stun
   threshold per hit); one forum post (pathofexile.com/forum/view-thread/3752806, not checked further) says one Heavy
   Stun on a boss gives the 20 Glory Hammer of the Gods needs. Rule idea: Hammer uses/s = filler hits/s x buildup / 100
   (ignores decay and the stun reset), Hammer as a timed skill in the rotation. Needs: boss monster power (unknown),
   Glory decay (wiki: -2/s after 15 s without gain). STEP 3: look at real 1.0 rotation builds (PC, poe.ninja) after launch.

## Waiting for Kyle
- **Several slot orders in Whetstone guides?** Measured 2026-11-25 on 4 specs: best of 3 gains 0-39% boss damage over the default order (0, 5, 22, 39) at about 3x the Uber
  stage's time. Claude's recommendation: not by default; maybe as a slower "best" option later. Nothing is blocked on it.
- Class-weapon rule for Whetstone's default search: after blind_unlocked lands, show what the rule costs a player
  (Lodestone has no class rules: Kyle 2026-11-22) and ask whether Whetstone should change.

## Done
