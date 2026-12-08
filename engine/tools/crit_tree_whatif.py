"""What-if: crit chance removed from the passive tree (1.0 interview claim). Runs inside the engine container.
For each lead build code: boss and mapping numbers as saved, then with every allocated non-ascendancy tree node's
'Critical Hit Chance' lines removed (crit damage lines kept). Ratio only; supports / gear not re-searched.
Run (writes /out/crit_out2.json; committed copy: data/breaker/crit_tree_1_0.json):
  docker run --rm --cpus 2 -v $PWD/engine:/app/engine_src:ro -v <outdir>:/out poe2-optimizer sh -c \
    "cp /app/engine_src/*.py /app/engine_src/runner.lua /app/engine/ && cp /app/engine_src/data/*.json /app/engine/data/ \
     && cd /app/engine && python /app/engine_src/tools/crit_tree_whatif.py"
Adds a throwaway 'crit_nodes' handler to the container's copy of runner.lua only.
With PATCH_FILE set (e.g. -e PATCH_FILE=/app/engine_src/data/patches/1_0.json), every build is loaded on the patched
game first (re-applied after each patch_reset), so 'boss' / 'clear' are patched and '_nocrit' is patched + crit removed.
OUT sets the output file (default /out/crit_out2.json)."""
import glob, json, os, sys
sys.path.insert(0, "/app/engine")
from pob import PoB, apply_patch_file
from optimize import total_dps, clear_score, MODE_CONFIG
from guide import STAT_FIELDS

LUA = r'''
function handlers.crit_nodes(cmd)
	local out = {}
	for id, node in pairs(build.spec.allocNodes) do
		if not node.ascendancyName and node.sd then
			local hit = {}
			for _, l in ipairs(node.sd) do
				local low = l:lower()
				if low:find("critical hit chance", 1, true) or low:find("critical strike chance", 1, true) then table.insert(hit, l) end
			end
			if #hit > 0 then table.insert(out, { id = id, name = node.dn, lines = hit }) end
		end
	end
	return { nodes = out }
end
'''
src = open("/app/engine/runner.lua").read()
marker = "function handlers.set_main(cmd)"
open("/app/engine/runner.lua", "w").write(src.replace(marker, LUA + "\n" + marker, 1))

def numbers(pob):
    pob.set_config(**MODE_CONFIG["bossing"]); pob.auto_config("bossing")
    out = pob.calc(STAT_FIELDS); boss, cc = total_dps(out), out.get("CritChance")
    pob.set_config(**MODE_CONFIG["mapping"]); pob.auto_config("mapping")
    out = pob.calc(STAT_FIELDS)
    return boss, total_dps(out), clear_score(out), cc


res = []
pob = PoB()
jobs = []
for f in sorted(glob.glob("/app/engine_src/data/breaker/lead_builds_orders/*.json")) + ["/app/engine_src/data/breaker/lead_builds_67/earthquake_titan_one_hand_mace.json"]:
    d = json.load(open(f))
    for key, st in d["stages"].items():
        if st.get("code"): jobs.append((f.split("/")[-1], d["spec"].get("name"), "lead", st["code"], st.get("boss_dps")))
        now = (st.get("baseline") or {}).get("now") or {}
        if now.get("code"): jobs.append((f.split("/")[-1], d.get("vs"), "baseline", now["code"], now.get("boss_dps")))
for fname, spec, side, code, saved in jobs:
    pob.send("patch_reset")
    applied = apply_patch_file(pob)   # [] without PATCH_FILE
    pob.load_code(code)
    main = [g for g in pob.send("groups").get("groups", []) if g.get("main")]
    b0, m0, c0, cc0 = numbers(pob)
    nodes = pob.send("crit_nodes")["nodes"]
    lines = {}
    for n in nodes:
        for l in n["lines"]: lines.setdefault(n["name"], set()).add(l)
    for name, ls in lines.items():
        try: pob.send("patch_node", name=name, replace=[[l, ""] for l in ls])
        except Exception as e: print("patch fail", name, e, flush=True)
    b1, m1, c1, cc1 = numbers(pob)
    r = dict(file=fname, spec=spec, side=side, main=(main[0].get("gems") if main else None), saved_boss=saved, boss=round(b0), boss_nocrit=round(b1),
             clear=round(c0), clear_nocrit=round(c1), crit=cc0, crit_nocrit=cc1, nodes=len(nodes), node_names=sorted(lines),
             patch_file=os.environ.get("PATCH_FILE") or None, patch_lines=len(applied))
    print(json.dumps(r), flush=True); res.append(r)
pob.send("patch_reset")
json.dump(res, open(os.environ.get("OUT") or "/out/crit_out2.json", "w"), indent=1)
