#!/bin/bash
# PC_TODO job 9d: PoB's own exporter (src/Export) run headless on the installed game, then an engine image with the
# exported data. Read only on the game folder.
#   engine/tools/preload/pob_export.sh <work dir outside the repo> [base image] [new image tag]
# base image: an engine image on PoB's newest dev (default poe2-optimizer:dev9749: PoB dev 9749e7f, has the 1.0 tree).
# new image tag (default poe2-optimizer:own10) = base image with src/Data replaced by the export. Never 'latest'.
# Scripts that can't run headless: assets (icons, needs bun_extract_file.exe) and passivetree (GIMP); the tree comes
# from the base image's PoB. Checked on 0.5.5h (2026-12-11): 22 of 24 scripts ok, Data diff vs PoB's shipped data
# 6 files / 103 lines (real 0.5.5h changes + one gem PoB added by hand).
# AUTO_TEMPLATES=1 (default): gems no PoB template lists get a generated entry (export_headless.lua), PROVISIONAL.
set -euo pipefail
GAME="${GAME:-D:/SteamLibrary/steamapps/common/Path of Exile 2}"
WORK=$1; BASE=${2:-poe2-optimizer:dev9749}; TAG=${3:-poe2-optimizer:own10}
[ "$TAG" != "poe2-optimizer:latest" ] || { echo "never tag latest"; exit 1; }
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$WORK/ggpk" "$WORK/out"
cp "$HERE/ggfiles.mjs" "$HERE/export_headless.lua" "$WORK/"
dock() { MSYS_NO_PATHCONV=1 docker run --rm -v "$GAME:/game/Path of Exile 2:ro" -v "$WORK:/work" -w /work node:20-alpine "$@"; }
[ -d "$WORK/node_modules/pathofexile-dat" ] || dock sh -c 'npm i --silent pathofexile-dat@latest'
# SPEC=<file>: use this spec.lua instead of PoB's (e.g. from respec.py, for a game version PoB has no layout for yet).
# SKIP_EXTRACT=1: reuse $WORK/ggpk from an earlier run.
if [ -n "${SPEC:-}" ]; then cp "$SPEC" "$WORK/spec_override.lua"; else rm -f "$WORK/spec_override.lua"; fi
if [ "${SKIP_EXTRACT:-0}" = 1 ]; then echo "== reuse $WORK/ggpk"; else
echo "== extract exporter inputs (tables, stat descriptions, .ot, .it)"
dock node ggfiles.mjs extract "/game/Path of Exile 2" ggpk \
  '^(data/balance/[^/]+\.datc64|data/statdescriptions/(specific_skill_stat_descriptions/)?([^/]+/)?[^/]+\.csd|metadata/(monsters|characters)/.*\.ot|metadata/items/.*\.it)$'
fi
echo "== run PoB's exporter headless in $BASE"
MSYS_NO_PATHCONV=1 docker run --rm -e AUTO_TEMPLATES="${AUTO_TEMPLATES:-1}" -v "$WORK:/work" "$BASE" sh -c '
  P=/app/engine/vendor/PathOfBuilding-PoE2
  cp -r $P /tmp/pob && cd /tmp/pob/src/Export && cp -r /work/ggpk/. ./ggpk/ && cp /work/export_headless.lua . && { [ ! -f /work/spec_override.lua ] || cp /work/spec_override.lua spec.lua; }
  LUA_PATH="../../runtime/lua/?.lua;../../runtime/lua/?/init.lua;;" LUA_CPATH="/app/engine/vendor/?.so;;" \
    timeout 1500 /app/engine/vendor/LuaJIT/src/luajit export_headless.lua ./ggpk > /work/out/export_log.txt 2>&1 || true
  grep -E "^SCRIPT|^AUTO_TEMPLATES|^PRUNE_TEMPLATES" /work/out/export_log.txt; cp auto_templates_added.txt templates_pruned.txt /work/out/ 2>/dev/null || true
  cd /tmp/pob/src
  # New game versions add skill types this PoB lacks (1.0: CanGainGlory, Strike, ...): SkillType.X = nil crashes the
  # Skills/*.lua load ("table index is nil"). Append each missing one to Data/Global.lua as a NEW number. No guessing of
  # renames onto old names: PoB code checking an old type (e.g. Triggers) simply never sees the new name. PROVISIONAL.
  G=Data/Global.lua
  grep -ohE "SkillType\.[A-Za-z0-9_]+" Data/Skills/*.lua | sed "s/SkillType\.//" | sort -u > /tmp/st_used
  awk "/^SkillType = \{/{f=1;next} f&&/^\}/{exit} f" $G | grep -oE "^\s*[A-Za-z0-9_]+ = [0-9]+" | tr -d "\t " > /tmp/st_have
  cut -d= -f1 /tmp/st_have | sort -u > /tmp/st_names; N=$(cut -d= -f2 /tmp/st_have | sort -n | tail -1)
  comm -23 /tmp/st_used /tmp/st_names > /work/out/skilltypes_added.txt
  { echo; echo "-- Added by phaph pob_export.sh: skill types the game files use that this PoB lacks (PROVISIONAL)"
    while read t; do N=$((N+1)); echo "SkillType.$t = SkillType.$t or $N"; done < /work/out/skilltypes_added.txt; } >> $G
  echo "SKILLTYPES added $(wc -l < /work/out/skilltypes_added.txt) (skilltypes_added.txt)"
  # Constants the PoB code reads that the new game files no longer have (1.0: base_number_of_traps_allowed and 5 more)
  # are nil -> "arithmetic on nil" on the first frame. Carry the base PoB value over (PROVISIONAL: the old game value).
  cat > /tmp/carry.lua <<"LUA"
local base, new = dofile(arg[1]), dofile(arg[2])
local out = { }
for _, t in ipairs({ "gameConstants", "characterConstants", "monsterConstants", "playerMinionIntrinsicStats" }) do
  if type(base[t]) == "table" and type(new[t]) == "table" then
    local keys = { }
    for k in pairs(base[t]) do if new[t][k] == nil then table.insert(keys, k) end end
    table.sort(keys)
    for _, k in ipairs(keys) do
      table.insert(out, string.format("data.%s[%q] = %s", t, k, tostring(base[t][k])))
    end
  end
end
io.write(table.concat(out, "\n"), #out > 0 and "\n" or "")
LUA
  /app/engine/vendor/LuaJIT/src/luajit /tmp/carry.lua $P/src/Data/Misc.lua Data/Misc.lua > /work/out/constants_carried.txt
  if [ -s /work/out/constants_carried.txt ]; then
    sed -i "\$d" Data/Misc.lua   # drop the closing "return data"
    { echo "-- Added by phaph pob_export.sh: constants the game files no longer have, base PoB values (PROVISIONAL)"
      cat /work/out/constants_carried.txt; echo "return data"; } >> Data/Misc.lua
  fi
  echo "CONSTANTS carried over $(wc -l < /work/out/constants_carried.txt) (constants_carried.txt)"
  # A script that fails halfway (1.0: uModsToText on staff.lua) leaves a cut-off file: compile-check every Data file
  # and put back the base PoB copy of any that does not compile (listed in restored_files.txt).
  : > /work/out/restored_files.txt
  find Data -name "*.lua" | while read f; do
    /app/engine/vendor/LuaJIT/src/luajit -e "assert(loadfile(\"$f\"))" 2>/dev/null && continue
    if [ -f "$P/src/$f" ]; then cp "$P/src/$f" "$f"; echo "$f (base copy)"; else rm "$f"; echo "$f (removed)"; fi
  done >> /work/out/restored_files.txt
  echo "RESTORED $(wc -l < /work/out/restored_files.txt) files that did not compile (restored_files.txt)"
  X="-x specific_skill_stat_descriptions"
  diff -r $X $P/src/Data Data > /work/out/data_diff.txt || true
  echo "Data diff vs $(cat /app/engine/vendor/POB_COMMIT 2>/dev/null || echo base): $(diff -rq $X $P/src/Data Data | wc -l) files, $(grep -c "^[<>]" /work/out/data_diff.txt) lines"
  tar -C /tmp/pob/src --exclude=specific_skill_stat_descriptions -cf /work/out/Data.tar Data'
grep -q "SCRIPT skills ok" "$WORK/out/export_log.txt" || { echo "skills export failed: see $WORK/out/export_log.txt"; exit 1; }
echo "== build $TAG = $BASE + exported Data"
# Code fixes PoB needs to load new game data (each a one-line guard, PROVISIONAL, only in this image):
# - Data.lua treats every gem id containing "Vaal" as an old Vaal gem with a secondary effect; 1.0's
#   "Vaal Standard" (SkillGemCulturalBannerVaal) has none -> "table index is nil".
FIX="sed -i 's/^\tif loc then\$/\tif loc and gem.secondaryGrantedEffectId then/' /app/engine/vendor/PathOfBuilding-PoE2/src/Modules/Data.lua"
printf 'FROM %s\nADD Data.tar /app/engine/vendor/PathOfBuilding-PoE2/src/\nRUN %s && grep -q "if loc and gem.secondaryGrantedEffectId then" /app/engine/vendor/PathOfBuilding-PoE2/src/Modules/Data.lua\nLABEL phaph.own_export="%s"\n' "$BASE" "$FIX" "$(date -u +%FT%TZ)" > "$WORK/out/Dockerfile"
docker build -q -t "$TAG" "$WORK/out"
echo "done: $TAG; log $WORK/out/export_log.txt, diff $WORK/out/data_diff.txt"
