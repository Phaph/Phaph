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
  X="-x specific_skill_stat_descriptions"
  diff -r $X $P/src/Data Data > /work/out/data_diff.txt || true
  echo "Data diff vs $(cat /app/engine/vendor/POB_COMMIT 2>/dev/null || echo base): $(diff -rq $X $P/src/Data Data | wc -l) files, $(grep -c "^[<>]" /work/out/data_diff.txt) lines"
  tar -C /tmp/pob/src --exclude=specific_skill_stat_descriptions -cf /work/out/Data.tar Data'
grep -q "SCRIPT skills ok" "$WORK/out/export_log.txt" || { echo "skills export failed: see $WORK/out/export_log.txt"; exit 1; }
echo "== build $TAG = $BASE + exported Data"
printf 'FROM %s\nADD Data.tar /app/engine/vendor/PathOfBuilding-PoE2/src/\nLABEL phaph.own_export="%s"\n' "$BASE" "$(date -u +%FT%TZ)" > "$WORK/out/Dockerfile"
docker build -q -t "$TAG" "$WORK/out"
echo "done: $TAG; log $WORK/out/export_log.txt, diff $WORK/out/data_diff.txt"
