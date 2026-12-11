#!/bin/bash
# PC_TODO job 9: export the installed PoE 2 game data (read only) and summarise it against the 0.5 baseline.
#   engine/tools/preload/run.sh <work dir outside the repo> <out dir, e.g. engine/data/preload_1_0/v1_0>
# Needs Docker (node:20-alpine) and python. The game folder is mounted read-only; nothing in it is changed.
set -euo pipefail
GAME="${GAME:-D:/SteamLibrary/steamapps/common/Path of Exile 2}"
WORK=$1; OUT=$2
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../../.." && pwd)"
mkdir -p "$WORK" "$OUT"
cp "$HERE/ggfiles.mjs" "$WORK/"
cp "$REPO/engine/data/preload_1_0/export_config.json" "$WORK/config.json"
dock() { MSYS_NO_PATHCONV=1 docker run --rm -v "$GAME:/game/Path of Exile 2:ro" -v "$WORK:/work" -w /work node:20-alpine "$@"; }
[ -d "$WORK/node_modules/pathofexile-dat" ] || dock sh -c 'npm i --silent pathofexile-dat@latest'
# tables: drop any table the index doesn't have (one per try), as on 0.5 (ComponentAttributeRequirements)
for i in $(seq 1 10); do
  if out=$(dock node node_modules/pathofexile-dat/dist/cli/run.js 2>&1); then echo "$out" | tail -2; break; fi
  bad=$(echo "$out" | grep -oE "path: 'Data/Balance/[A-Za-z0-9]+" | sed 's#.*/##' || true)
  [ -n "$bad" ] || { echo "$out" | tail -20; exit 1; }
  echo "table missing in this game version, skipped: $bad" | tee -a "$OUT/skipped_tables.txt"
  python -c "import json,sys;p=sys.argv[1];c=json.load(open(p));c['tables']=[t for t in c['tables'] if t['name']!=sys.argv[2]];json.dump(c,open(p,'w'),indent=1)" "$WORK/config.json" "$bad"
done
# raw files: stat descriptions (UTF-16 text) and the passive tree graph
dock node ggfiles.mjs list "/game/Path of Exile 2" "" > "$WORK/all_paths.txt"
dock node ggfiles.mjs extract "/game/Path of Exile 2" raw \
  '^(data/statdescriptions/(specific_skill_stat_descriptions/)?[^/]+\.csd|metadata/passiveskillgraph\.psg|metadata/passiveskillgraphguidesettings\.json)$'
python "$HERE/summarize.py" "$WORK/tables/English" "$OUT" \
  --baseline "$REPO/engine/data/preload_1_0/baseline_0_5/gems.json" ${POB_GEMS:+--pob-gems "$POB_GEMS"}
wc -l < "$WORK/all_paths.txt" | xargs echo "paths in index:"
