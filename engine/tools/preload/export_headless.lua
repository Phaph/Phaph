-- Run PoB-PoE2's Dat View exporter (src/Export) headless on Linux (PC_TODO job 9d).
-- The GUI app needs Windows (bun_extract_file.exe, `dir /b`, backslash paths); this skips all that:
-- game files are extracted beforehand (engine/tools/preload/ggfiles.mjs, lower-case paths) into GGPK_DIR, which
-- must be ./ggpk/ (a writable copy or link: enums.lua writes generated tables there, as on Windows).
--   cd <copy of PoB src>/Export && LUA_PATH="../../runtime/lua/?.lua;;" luajit export_headless.lua <GGPK_DIR> [script ...]
-- Scripts default to PoB's "Run All" order: statdesc first, then the rest. Output goes to ../Data, ../TreeData etc.
local ggpkDir = arg[1]:gsub("/?$", "/")
local scripts = { select(2, unpack(arg)) }

dofile("../_SimpleGraphic.def.lua")
function GetVirtualScreenSize() return 1920, 1080 end
-- The real PLoadModule returns a load error (skills.lua relies on it to try a second folder); the stub throws
function PLoadModule(modName, ...)
	if not modName:match("%.lua") then modName = modName .. ".lua" end
	local func, err = loadfile(modName)
	if not func then return "PLoadModule() error loading '" .. modName .. "': " .. tostring(err) end
	return PCall(func, ...)
end
function GetWorkDir() return "." end
function IsKeyDown() return false end
local function listDir(dir, pattern)
	local t = { }
	local p = io.popen('ls -1 "' .. dir .. '" 2>/dev/null')
	for f in p:lines() do
		if not pattern or f:match(pattern) then t[#t + 1] = f end
	end
	p:close()
	return t
end
-- PoB's NewFileSearch is used for "Scripts/*.lua" and a few folder scans
function NewFileSearch(spec, dirs)
	local dir, pat = spec:match("^(.-)/?([^/]*)$")
	pat = "^" .. pat:gsub("%.", "%%."):gsub("%*", ".*") .. "$"
	local files = listDir(dir ~= "" and dir or ".", pat)
	if #files == 0 then return nil end
	local i = 1
	return {
		GetFileName = function() return files[i] end,
		NextFile = function() i = i + 1; return files[i] ~= nil end,
		GetFileModifiedTime = function() return 0 end,
		GetFileSize = function() return 0 end,
	}
end
-- Windows `dir "X" /b [/ad]` (statdesc.lua scandir, GGPKData scanDir) -> ls
local l_popen = io.popen
io.popen = function(cmd, mode)
	local dir, flags = cmd:match('^dir "([^"]*)"%s*(.*)$')
	if dir then
		dir = dir:gsub("\\", "/")
		if flags:match("/ad") then
			return l_popen('find "' .. dir .. '" -mindepth 1 -maxdepth 1 -type d -printf "%f\\n" 2>/dev/null', mode)
		end
		return l_popen('ls -1 "' .. dir .. '" 2>/dev/null', mode)
	end
	return l_popen(cmd, mode)
end
-- log writes that fail (a path the Linux file system doesn't have)
local l_open = io.open
io.open = function(path, mode)
	local fh, err = l_open(path, mode)
	if not fh and mode and mode:match("w") then io.stderr:write("open for write failed: " .. tostring(path) .. ": " .. tostring(err) .. "\n") end
	return fh, err
end
local l_require = require
function require(name)
	if name == "lcurl.safe" then return end
	return l_require(name)
end

-- Mixed-case paths the scripts use (Windows is case-insensitive) -> links to the lower-case extraction
for _, pair in ipairs({ { "Data", "data" }, { "Metadata", "metadata" }, { "data/Balance", "balance" },
		{ "data/StatDescriptions", "statdescriptions" },
		{ "data/statdescriptions/Specific_Skill_Stat_Descriptions", "specific_skill_stat_descriptions" } }) do
	os.execute(string.format('[ -e "%s%s" ] || ln -s "%s" "%s%s"', ggpkDir, pair[1], pair[2], ggpkDir, pair[1]))
end

-- statdesc.lua writes non-folder skill files to ../Data/StatDescriptions/specific_skill_stat_descriptions/ (lower case)
os.execute('[ -e ../Data/StatDescriptions/specific_skill_stat_descriptions ] || ln -s Specific_Skill_Stat_Descriptions ../Data/StatDescriptions/specific_skill_stat_descriptions')

-- Settings.xml makes main:LoadSettings pick our folder as a "datFilePath" source (no extraction step)
local f = assert(io.open("Settings.xml", "w"))
f:write('<?xml version="1.0"?><DatView><DatSource label="headless" ggpkPath="-" datFilePath="' .. ggpkDir .. '" spec="spec"/></DatView>')
f:close()

-- The launch object Main expects
launch = { devMode = true, subScripts = { } }
function launch:ShowErrMsg(fmt, ...) io.stderr:write(string.format(fmt, ...), "\n") end
SetMainObject(launch)

LoadModule("Main")
-- GGPKData on Linux: lower-case paths with "/" (as extracted), not "Data\Balance\X.datc64"
local GGPK = common.classes and common.classes.GGPKData
local GGPKClass = GGPK or getmetatable(new("GGPKData"))
local origInit = GGPKClass.GGPKData
function GGPKClass:GGPKData(path, datPath, reExport)
	self.oozPath = ggpkDir
	self.dat, self.txt, self.ot = { }, { }, { }
	-- enums.lua writes the enum tables (ModDomains, ModGenerationTypes, ...) into ./ggpk/data/balance/ first
	os.execute('mkdir -p ./ggpk/data/balance')
	local errMsg = PLoadModule("Scripts/enums.lua")
	if errMsg then print(errMsg) end
	local missing = 0
	for _, fname in ipairs(self:GetNeededFiles()) do
		local rel = (fname .. "c64"):lower()
		local fh = io.open(ggpkDir .. rel, "rb")
		if not fh then  -- enums.lua's own files keep their case (modDomains.datc64)
			local base = fname:match("([^/]+)$")
			for _, n in ipairs(listDir(ggpkDir .. "data/balance")) do
				if n:lower() == (base .. "c64"):lower() then fh = io.open(ggpkDir .. "data/balance/" .. n, "rb") break end
			end
		end
		if fh then
			table.insert(self.dat, { name = rel:match("([^/]+)$"), data = fh:read("*all") })
			fh:close()
		else
			missing = missing + 1
			io.stderr:write("missing dat: " .. rel .. "\n")
		end
	end
	io.stderr:write(string.format("loaded %d dat files, %d missing\n", #self.dat, missing))
	return self
end

local errMsg = PCall(main.Init, main)
if errMsg then error("main:Init: " .. errMsg) end
-- main:Init redefines print() to fill its GUI output list; send it to stdout too
local guiPrint = print
function print(text)
	io.stdout:write(tostring(text), "\n")
end
function printf(...) print(string.format(...)) end

if #scripts == 0 then
	scripts = { "statdesc" }
	for _, s in ipairs(main.scriptList) do
		if s ~= "statdesc" then scripts[#scripts + 1] = s end
	end
end
-- AUTO_TEMPLATES=1: PoB's skills.lua only exports granted effects listed in its hand-kept templates
-- (Export/Skills/act_*.txt, sup_*.txt, other.txt, minion.txt, spectre.txt), so gems PoB doesn't know yet (new 1.0
-- gems) would be dropped. Before "skills" runs, take every gem block from skillGemList's SkillGemsExport.txt whose
-- #skill id no template lists, fill #flags from the skill's types, and add the blocks to other.txt. PROVISIONAL:
-- no statMap, so only stats PoB's generic SkillStatMap knows do anything.
local TYPE_FLAGS = { Attack = "attack", Spell = "spell", Melee = "melee", Projectile = "projectile", Area = "area",
	Duration = "duration", Minion = "minion", SummonsTotem = "totem", Warcry = "warcry", Chains = "chaining",
	Aura = "aura", Buff = "buff", AppliesCurse = "curse" }
local function addMissingTemplates()
	local known = { }
	for _, f in ipairs({ "act_str", "act_dex", "act_int", "other", "minion", "spectre", "sup_str", "sup_dex", "sup_int" }) do
		for line in io.lines("Skills/" .. f .. ".txt") do
			local id = line:match("^#skill (%S+)")
			if id then known[id] = true end
		end
	end
	local blocks, cur = { }, nil
	for line in io.lines("Skills/SkillGemsExport.txt") do
		local id = line:match("^#skill (%S+)")
		if id then cur = { id = id, lines = { } } end
		if cur then
			table.insert(cur.lines, line)
			if line:match("^#skillEnd") then
				if not known[cur.id] then table.insert(blocks, cur); known[cur.id] = true end
				cur = nil
			end
		end
	end
	if #blocks == 0 then print("AUTO_TEMPLATES: every gem is in PoB's templates") return end
	local added = { }
	for _, b in ipairs(blocks) do
		local flags = { }
		local granted = dat("GrantedEffects"):GetRow("Id", b.id)
		if granted and granted.ActiveSkill then
			for _, t in ipairs(granted.ActiveSkill.SkillTypes or { }) do
				local f = TYPE_FLAGS[t.Id]
				if f and not flags[f] then flags[f] = true; table.insert(flags, f) end
			end
		end
		for i, line in ipairs(b.lines) do
			if line == "#flags" then b.lines[i] = "#flags " .. table.concat(flags, " ") end
		end
		table.insert(added, b.id)
	end
	-- Spread the new blocks over the files PoB loads into the same data.skills table (Modules/Data.lua), each to the
	-- one with the fewest skills so far: one file with all of them (1.0: 500+) passes LuaJIT's 65536 constants per
	-- function. Each .txt ends with the closing "end" of its function: put the new blocks before it.
	local files, count, assign = { "act_str", "act_dex", "act_int", "other", "sup_str", "sup_dex", "sup_int" }, { }, { }
	for _, f in ipairs(files) do
		count[f], assign[f] = 0, { }
		for line in io.lines("Skills/" .. f .. ".txt") do if line:match("^#skill ") then count[f] = count[f] + 1 end end
	end
	for _, b in ipairs(blocks) do
		local best = files[1]
		for _, f in ipairs(files) do if count[f] < count[best] then best = f end end
		count[best] = count[best] + 1
		table.insert(assign[best], b)
	end
	for _, f in ipairs(files) do if #assign[f] > 0 then
		local path, lines = "Skills/" .. f .. ".txt", { }
		for line in io.lines(path) do table.insert(lines, line) end
		local last = #lines
		while last > 0 and not lines[last]:match("^end") do last = last - 1 end
		local out = io.open(path, "w")
		for i = 1, last - 1 do out:write(lines[i], "\n") end
		out:write("-- AUTO_TEMPLATES (PROVISIONAL, phaph export_headless.lua): gems no PoB template listed\n")
		for _, b in ipairs(assign[f]) do out:write(table.concat(b.lines, "\n"), "\n\n") end
		for i = last, #lines do out:write(lines[i], "\n") end
		out:close()
		print(string.format("AUTO_TEMPLATES: %d to %s.txt", #assign[f], f))
	end end
	local f = io.open("auto_templates_added.txt", "w")
	f:write(table.concat(added, "\n"), "\n")
	f:close()
	print(string.format("AUTO_TEMPLATES: added %d granted effects (list: Export/auto_templates_added.txt)", #added))
end

-- Also with AUTO_TEMPLATES=1: drop template blocks the new game files no longer have (a #skill whose granted effect
-- is gone, or a #set whose stat set is gone), because skills.lua crashes on them. Listed in templates_pruned.txt.
local function pruneTemplates()
	local GE, SS, SSPL = dat("GrantedEffects"), dat("GrantedEffectStatSets"), dat("GrantedEffectStatSetsPerLevel")
	local function setOk(id)
		local row = SS:GetRow("Id", id)
		return row ~= nil and SSPL:GetRowList("GrantedEffectStatSets", row) ~= nil
	end
	local pruned = { }
	for _, f in ipairs({ "act_str", "act_dex", "act_int", "other", "minion", "spectre", "sup_str", "sup_dex", "sup_int" }) do
		local path = "Skills/" .. f .. ".txt"
		local out, block, changed = { }, nil, false
		for line in io.lines(path) do
			local id = line:match("^#skill (%S+)")
			if id then block = { id = id, lines = { }, sets = 0, seen = 0, dropSet = false } end
			if block then
				local setId = line:match("^#set (%S+)")
				if setId then
					block.seen = block.seen + 1
					block.dropSet = not setOk(setId)
					if block.dropSet then table.insert(pruned, f .. ": #set " .. setId .. " (skill " .. block.id .. ")")
					else block.sets = block.sets + 1 end
				end
				if line:match("^#skillEnd") then block.dropSet = false end
				if not block.dropSet then table.insert(block.lines, line) end
				if line:match("^#skillEnd") then
					if GE:GetRow("Id", block.id) and (block.sets > 0 or block.seen == 0) then
						for _, l in ipairs(block.lines) do table.insert(out, l) end
					else
						table.insert(pruned, f .. ": #skill " .. block.id)
						changed = true
					end
					block = nil
				elseif block.dropSet then changed = true end
			else
				table.insert(out, line)
			end
		end
		if block then for _, l in ipairs(block.lines) do table.insert(out, l) end end
		if changed then
			local h = io.open(path, "w")
			h:write(table.concat(out, "\n"), "\n")
			h:close()
		end
	end
	local h = io.open("templates_pruned.txt", "w")
	h:write(table.concat(pruned, "\n"), "\n")
	h:close()
	print(string.format("PRUNE_TEMPLATES: dropped %d skill blocks or sets gone from the game files (templates_pruned.txt)",
		#pruned))
end

local failed = 0
for _, s in ipairs(scripts) do
	if s == "skills" and os.getenv("AUTO_TEMPLATES") == "1" then
		local perr = PCall(pruneTemplates)
		if perr then print("PRUNE_TEMPLATES FAILED: " .. tostring(perr)) end
		local err = PCall(addMissingTemplates)
		if err then print("AUTO_TEMPLATES FAILED: " .. tostring(err)) end
	end
	local t0 = os.clock()
	local err = PLoadModule("Scripts/" .. s .. ".lua")
	if err then
		failed = failed + 1
		print(string.format("SCRIPT %s FAILED (%.1fs): %s", s, os.clock() - t0, err))
	else
		print(string.format("SCRIPT %s ok (%.1fs)", s, os.clock() - t0))
	end
end
for _, line in ipairs(main.scriptOutput or { }) do
	io.stdout:write((line[1] or ""):gsub("%^%d", ""), "\n")
end
os.exit(failed == 0 and 0 or 1)
