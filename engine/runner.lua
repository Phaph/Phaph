-- Headless Path of Building runner.
-- Reads one JSON command per line on stdin and writes one JSON reply per line,
-- prefixed with "@@", on stdout. Everything else on stdout is PoB log noise.
-- Run from PoB's src directory (see pob.py).

dofile("HeadlessWrapper.lua")
local json = require("dkjson")

-- PoB fix: Maligaro's Virtuosity's "Your Critical Hit Chance cannot be Rerolled" (since 0.3/0.4) is unsupported in
-- PoB, so with the Oracle's Forced Outcome (Inevitable Critical Hits) PoB gave 100% crit AND the gloves' 250% bonus
-- (its override also wipes the reroll penalty): Fireball Oracle x2.73. In game the gloves stop the rerolls, so
-- Inevitable Critical Hits does nothing. Found by the per-ascendancy matrix scan, 2026-11-20.
do
	modLib.parseModCache["Your Critical Hit Chance cannot be Rerolled"] =
		{ { modLib.createMod("CritChanceCannotBeRerolled", "FLAG", true) }, nil }
	local flag = common.classes["ModStore"].Flag
	local function patched(self, cfg, ...)
		if select("#", ...) == 1 and ... == "InevitableCriticalHits"
				and flag(self, cfg, "CritChanceCannotBeRerolled") then
			return false
		end
		return flag(self, cfg, ...)
	end
	for _, class in pairs(common.classes) do   -- subclasses (ModList, ModDB) hold their own copy of Flag
		if class.Flag == flag then class.Flag = patched end
	end
end

-- PoB fix: Wolf Pack's pack size (skill_wolf_pack_size: 3 wolves at gem level 1, 6 at 20) has no stat mapping, so the
-- wolves' limit (WolfLimit) read 0 and Full DPS counted one wolf: Wolf Pack scored ~1/6 of its damage while 11% of the
-- ladder plays it (blind test, 2026-11-21). Map the stat to WolfLimit; sync_minion_counts then counts the whole pack.
data.skillStatMap["skill_wolf_pack_size"] = data.skillStatMap["skill_wolf_pack_size"]
	or { modLib.createMod("WolfLimit", "BASE", nil) }

-- PoB fix (1.0 data): GGG renamed channel_end_duration_as_%_of_attack_time / _of_cast_time to _of_use_time; PoB's
-- stat map only knows the old names, so Snipe, Gathering Storm and Perfect Strike read channelPercentOfAttackTime nil
-- and their hit time fell back to the attack time (Snipe 1.33x, Gathering Storm 0.85x, Perfect Strike 0.35x in the
-- data; 2026-12-12). Map the new name the same way. No effect on 0.5 data (old name).
data.skillStatMap["channel_end_duration_as_%_of_use_time"] = data.skillStatMap["channel_end_duration_as_%_of_use_time"]
	or data.skillStatMap["channel_end_duration_as_%_of_attack_time"]

-- Modelling choice (not a PoB bug): mapping scores against a normal monster, where PoB counts Culling Strike at the
-- normal threshold (35%) as x1.54 damage. Packs of normal monsters die to the hit anyway; culling saves time on rares,
-- so the clear score counts it at the rare threshold (10%, x1.11). Deathblow (Culling Strike, nothing else for damage)
-- was worn in 8 of 9 Act 3-4 sweep builds (2026-11-27). Bosses (Unique, 5%) are unchanged.
data.gameConstants["CullingStrikeNormalThreshold"] = data.gameConstants["CullingStrikeRareThreshold"] or 10

local function reply(t)
	io.stdout:write("@@", json.encode(t), "\n")
	io.stdout:flush()
end

local afterFrame = nil   -- set below (usage limits), once mainSkillName exists

local function frame()
	runCallback("OnFrame")
	if afterFrame then afterFrame() end
end

local DEFAULT_FIELDS = {
	"FullDPS", "TotalDPS", "CombinedDPS", "AverageHit", "Speed", "HitChance",
	"CritChance", "CritMultiplier", "BleedDPS", "BleedChance", "PoisonDPS", "IgniteDPS",
	"TotalDot", "TotalDotDPS", "MinionDPS", "MinionDotDPS", "FullDPS", "FullDotDPS", "WithBleedDPS", "WithPoisonDPS", "WithIgniteDPS",
	"Life", "EnergyShield", "Mana", "Armour", "Evasion", "TotalEHP",
	"PhysicalMaximumHitTaken", "FireResist", "ColdResist", "LightningResist", "ChaosResist",
	"Str", "Dex", "Int", "Spirit", "SpiritUnreserved", "EffectiveMovementSpeedMod", "EffectiveLootRarityMod",
	"BlockChance", "SpellBlockChance", "LifeLeechRate", "LifeRegen", "UsageLimit", "UncappedSpeed",
}

-- Supports that put a usage condition on the skill (move first, build Glory, etc.).
-- PoB applies their bonus but not the downtime, so they look better than they play.
local function isConditional(gem)
	local ge = gem.grantedEffect
	if not ge then return false end
	for _, t in ipairs(ge.addSkillTypes or {}) do
		if t == SkillType.HasUsageCondition then return true end
	end
	local d = (ge.description or ""):lower()
	return d:find("requirement") ~= nil or d:find("can only be used") ~= nil
end

-- Task 68 (2026-11-30): can this support's effect reach other skills (a buff on you, a debuff or exposure on the enemy)?
-- Supports that only scale the supported skill score nothing on a side skill whose own level PoB doesn't count;
-- these can (Blazing Critical on a granted Bow Shot gives every attack fire damage), so kit_out still tries them.
local REACH_WORDS = { "exposure", "buff", "debuff", "aura", "curse", "mark", "you gain", "grants you", "allies", "nearby",
	"for a duration", "recently", "consume", "infuse", "charge" }
local function reachesOthers(gem)
	local ge = gem.grantedEffect
	if not ge then return false end
	local d = (ge.description or ""):lower()
	for _, w in ipairs(REACH_WORDS) do
		if d:find(w, 1, true) then return true end
	end
	local function modReaches(m)
		if type(m) ~= "table" then return false end
		if type(m.name) == "string" and (m.name:find("Enemy") or m.name:find("Exposure")) then return true end
		for _, tag in ipairs(m) do
			if type(tag) == "table" and (tag.type == "GlobalEffect" or tag.actor == "enemy") then return true end
		end
		return false
	end
	for _, set in pairs(ge.statSets or {}) do
		for _, entry in pairs(set.statMap or {}) do
			if type(entry) == "table" then
				for _, m in ipairs(entry) do
					if modReaches(m) then return true end
				end
			end
		end
		for _, m in ipairs(set.baseMods or {}) do
			if modReaches(m) then return true end
		end
	end
	return false
end

local function warnings()
	local w = {}
	local env = build.calcsTab.mainEnv
	for kind, list in pairs(env and env.itemWarnings or {}) do
		-- PoB 1.0's skill-slot limit (too many skill groups) is about the build's skill count, not a support: it is
		-- enforced on its own (handlers.skill_slots, guide.fit_skill_slots), never as a veto on support choices
		-- (12-12: it blocked every support on Kyle's /Phaph/ build, which had 13 groups for 9 slots).
		if kind == "gemGroupCountWarning" then list = {} end
		-- some warnings are a flag, not a list (seen after a support like Unleash): report the name alone
		if type(list) ~= "table" then
			if list then table.insert(w, kind) end
			list = {}
		end
		for _, entry in ipairs(list) do
			table.insert(w, kind .. ": " .. table.concat((function()
				local parts = {}
				if type(entry) ~= "table" then return { tostring(entry) } end
				for _, v in ipairs(entry) do
					if type(v) ~= "table" then table.insert(parts, tostring(v)) end
				end
				return parts
			end)(), " "))
		end
	end
	return w
end

-- Copy the requested numeric fields out of a PoB output table. Minion damage lives in
-- out.Minion, so it is exposed as MinionDPS / MinionDotDPS for minion builds.
local function pick(out, fields)
	local result = {}
	local minion = type(out.Minion) == "table" and out.Minion or {}
	for _, f in ipairs(fields or DEFAULT_FIELDS) do
		local v
		if f == "MinionDPS" then v = minion.TotalDPS
		elseif f == "MinionDotDPS" then v = minion.TotalDotDPS
		elseif out[f] == nil and f:sub(1, 6) == "Minion" then v = minion[f:sub(7)]   -- e.g. MinionPoisonDPS
		else v = out[f] end
		if type(v) == "number" then result[f] = v end
	end
	return result
end

-- Some names belong to two gems (e.g. "Lightning Bolt" and its triggered version).
-- Prefix those lines with the main gem's skillId so PoB picks the castable one.
local function disambiguate(text)
	local out = {}
	for line in text:gmatch("[^\r\n]+") do
		local name = line:match("^([ %a':]+) %d+/%d+")
		if name and not line:match("^skillId:") then
			local found = {}
			for _, gem in pairs(data.gems) do
				if gem.name == name and not (gem.tags and gem.tags.support) then table.insert(found, gem) end
			end
			if #found > 1 then
				table.sort(found, function(a, b)
					local at, bt = (a.tags.trigger and 1 or 0), (b.tags.trigger and 1 or 0)
					if at ~= bt then return at < bt end
					return a.grantedEffectId < b.grantedEffectId
				end)
				local id = found[1].grantedEffectId
				if id and id:match("^%w+$") then line = "skillId:" .. id .. " " .. line end
			end
		end
		table.insert(out, line)
	end
	return table.concat(out, "\n")
end

-- PoB fix: PasteSocketGroup reads a gem line with "^([ %a':]+) level/quality", so a name with a comma (the Disciple of
-- Varashta's djinns: "Kelari, the Tainted Sands", "Navira, the Last Mirage", "Ruzhan, the Blazing Sword") is never
-- read, and every skill swap with one failed ("no gems recognised", sweep 2026-11-27: the Disciple build died after
-- 79 minutes). Paste them with a colon instead of the comma, then give the pasted gems their real names back.
-- Same for any other character that pattern lacks: 1.0's "Future-Past" (hyphen) failed the Stampede Invoker guide
-- after 55 minutes (prov10, 12-12).
local COMMA_NAMES = {}
for _, gem in pairs(data.gems) do
	if gem.name and gem.name:find("[^ %a':]") then COMMA_NAMES[(gem.name:gsub("[^ %a':]", ":"))] = gem.name end
end
local function pasteGroup(text)
	local list = build.skillsTab.socketGroupList
	local before = #list
	local fixed = text
	for colon, real in pairs(COMMA_NAMES) do
		fixed = fixed:gsub(real:gsub("%p", "%%%0"), (colon:gsub("%%", "%%%%")))
	end
	build.skillsTab:PasteSocketGroup(disambiguate(fixed))
	if #list > before then
		local renamed = false
		for _, gem in ipairs(list[#list].gemList) do
			if COMMA_NAMES[gem.nameSpec] then gem.nameSpec = COMMA_NAMES[gem.nameSpec]; renamed = true end
		end
		-- The colon name found no gem data, so resolve the real names now: capGemLevels needs it (without this a
		-- level 72 Disciple kept Kelari at gem level 20, which needs character level 90; sweep 2026-11-28).
		if renamed then build.skillsTab:ProcessSocketGroup(list[#list]) end
	end
end

-- Use PoB's Full DPS (sum over every included skill, with minion counts) whenever the build
-- has more than one damage source or any minion skill; otherwise the main skill's output is
-- identical and much cheaper to compute.
local function useFull()
	local n, minion = 0, false
	for _, g in ipairs(build.skillsTab.socketGroupList) do
		if g.enabled ~= false and g.includeInFullDPS then
			n = n + 1
			for _, s in ipairs(g.displaySkillList or {}) do
				if s.minion or (s.skillTypes and s.skillTypes[SkillType.Minion]) then minion = true end
			end
		end
	end
	return n > 1 or minion
end

-- What keeps dealing damage while the player presses something else: minions, totems, persistent skills (heralds,
-- auras) and skills an item triggers. Everything else is pressed instead of the main skill, so it never adds to it
-- in Full DPS: other attacks and spells, the weapon's own basic attack (PoB adds Mace Strike, Bow Shot, Spear Stab
-- as groups), and the spells in a Cast on X gem (PoB scores them as cast by hand; triggers.py estimates those).
local function worksAlongside(g)
	local keep, meta = false, false
	local function look(types)
		if not types then return end
		if types[SkillType.Minion] or types[SkillType.SummonsTotem] or types[SkillType.Persistent] then keep = true end
		if types[SkillType.Meta] and not types[SkillType.SummonsTotem] then meta = true end
	end
	for _, gem in ipairs(g.gemList or {}) do
		local ge = gem.grantedEffect or (gem.gemData and gem.gemData.grantedEffect)
		if ge and not ge.support then look(ge.skillTypes) end
	end
	for i, s in ipairs(g.displaySkillList or {}) do
		if s.minion then keep = true end
		-- Only the group's own skill: a support can add a triggered effect (Fiery Death) to any attack.
		if i == 1 and s.skillTypes and s.skillTypes[SkillType.Triggered] then keep = true end
	end
	return keep and not meta
end

-- Change the main skill. Once Full DPS is on, the skill left behind stops counting (unless it works alongside) and
-- the new one counts in its place. A skill played as the main one always counts.
local function setMainGroup(index)
	local list = build.skillsTab.socketGroupList
	local old, new = list[build.mainSocketGroup], list[index]
	if old and new and old ~= new and old.includeInFullDPS then
		old.includeInFullDPS = worksAlongside(old)
		new.includeInFullDPS = true
	end
	build.mainSocketGroup = index
end

-- Older PoB versions (old-patch grading, task 40) parse the item in new(); newer ones in a method.
local pinBase   -- set with the item base helpers below (a suffixed base name gets its "Base Type Id" line)
local function newItem(raw)
	if pinBase and raw then raw = pinBase(raw) end
	local item = new("Item")
	if item.Item then return item:Item(raw) end
	return new("Item", raw)
end

local function findClass(name)
	for id, class in pairs(build.spec.tree.classes) do
		if class.name:lower() == name:lower() then return id, class end
	end
end

local function findAscend(class, name)
	for id, asc in pairs(class.classes) do
		if asc.name and asc.name:lower() == name:lower() then return id end
	end
end

local function findNode(spec)
	local nodes = build.spec.nodes
	if type(spec) == "number" then return nodes[spec] end
	for _, node in pairs(nodes) do
		if node.dn and node.dn:lower() == spec:lower() then return node end
	end
end

local function mainSkillName()
	local sg = build.skillsTab.socketGroupList[build.mainSocketGroup]
	if sg and sg.displaySkillList then
		local s = sg.displaySkillList[sg.mainActiveSkill or 1]
		if s then return s.activeEffect.grantedEffect.name end
	end
end

-- Usage limits Path of Building doesn't model. PoB counts every skill as cast back to back at its cast speed. A few
-- skills can only be used when something else has happened first, so PoB's DPS for them is several times too high
-- and they won every search on every class (Hexblast, 2026-11-18). Each rule gives the most uses per second the
-- skill really gets against one target; the main skill's DPS is scaled down to it. Estimates: confirm in game.
local USAGE_LIMITS = {
	-- Detonates a Curse that is at least half expired, and removes it. One target: cast the curse (0.7 s), wait
	-- for it to land (1.5 s curse delay), then half its duration (Despair 7.4 s at level 20) before Hexblast can go.
	Hexblast = function(out) return 1 / (0.7 + 1.5 + 7.4 / 2) end,
	-- Explodes a corpse each cast. Maps are full of corpses (no limit); a boss leaves none, so against a boss only
	-- the adds it summons feed it. Our estimate: one usable corpse every 4 seconds in a pinnacle fight (to check in
	-- game). Without this, Detonate Dead won Blood Mage, Lich, Oracle and Shaman as a boss skill (A-to-Z sweep).
	["Detonate Dead"] = function(out)
		local boss = build.configTab.input.enemyIsBoss
		if boss == "None" then return nil end
		return 0.25
	end,
	-- Ember Fusillade: each cast conjures one Ember (up to 10 at gem level 20); recasting resets the launch timer of all
	-- of them, so a player casts 10 then waits the duration (~1.3-1.5 s) for the volley. Embers per second
	-- = 10 / (10 / cast rate + duration). PoB counts every cast as a hit straight away: without this it won the
	-- blind test's search on all 23 ascendancies (2026-11-20). Its "5% more damage per Ember fired" is not counted
	-- (unclear in game; leaving it out errs low). In-game check in TESTS.md #5.
	["Ember Fusillade"] = function(out)
		local speed, dur = out.Speed or 0, out.Duration or 1.3
		if speed <= 0 then return nil end
		return 10 / (10 / speed + dur)
	end,
	-- Oil Barrage: PoB scores the fast channelled barrage (3 projectiles at the weapon's attack speed) with or without
	-- Power Charges. In game the barrage consumes a Power Charge every 1.5 s; without charges the skill only spits
	-- oil, and its attack time is 4.5x (display_attack_time_+% 350, a stat PoB doesn't read). Guides: "for this to
	-- actually deal damage, you need power charges" (2026-11-21). So: no Power Charge source in the build (auto_config
	-- didn't turn charges on) = the spit's rate, attack speed / 4.5. With a source PoB's number stands (how long the
	-- charges keep the barrage up is not modelled yet). It was Druid's top skill in the blind test at 0.77% of the ladder.
	["Oil Barrage"] = function(out)
		if build.configTab.input.usePowerCharges then return nil end
		local speed = out.Speed or 0
		if speed <= 0 then return nil end
		return speed / 4.5
	end,
	-- Bonestorm: PoB times a volley by its channel ticks only (ceil(stages / projectiles) x the 0.125 s cast), so with 5
	-- projectiles a full 20-spike volley every 0.5 s, as if releasing took no time. The gem has a release animation
	-- (skill_animation_duration_multiplier_override 6: ~6 base casts = 0.75 s, faster with cast speed) and a build
	-- author warns PoB over-rates it (pobarchives.com/build/CXHUyphJ). Each release adds 6 cast times: releases/s =
	-- 1 / (1 / HitSpeed + 6 / Speed). It won every class in the unlocked blind test at 7-15x (2026-11-22) while 0.85%
	-- of the ladder plays it. Estimate: confirm with guides / videos.
	Bonestorm = function(out)
		local hs, speed = out.HitSpeed or 0, out.Speed or 0
		if hs <= 0 or speed <= 0 then return nil end
		return 1 / (1 / hs + 6 / speed), "HitSpeed"
	end,
	-- Rain of Arrows: PoB scores it as one full hit on the target every 0.12 s (its per-enemy hit cap), however many
	-- arrows land on it. In game the arrows (80 ms apart, one rain at a time, so at most 12.5 a second) fall spread
	-- over the whole rain circle (3.6 m base radius) and each hits only within its small impact circle (0.7 m), so one
	-- target is hit by the share of the circle it covers: ((target radius + impact radius) / rain radius)^2. Target
	-- radius: 1.5 m for a boss, 0.5 m for a map monster (estimates). Without this it won every ascendancy in the
	-- blind test at 2x the next skill (2026-11-21) while 0.08% of the ladder plays it. Returns hits/s (HitSpeed basis).
	["Rain of Arrows"] = function(out)
		local count, speed = out.ProjectileCount or 1, out.Speed or 0
		local R = (out.AreaOfEffectRadius or 36) / 10
		local r = (out.AreaOfEffectRadiusSecondary or 7) / 10
		if speed <= 0 or R <= 0 then return nil end
		local target = (build.configTab.input.enemyIsBoss or "None") == "None" and 0.5 or 1.5
		local share = math.min(1, ((target + r) / R) ^ 2)
		local arrows = math.min(count * speed, 1 / 0.08)
		return math.min(arrows * share, 1 / 0.12), "HitSpeed"
	end,
}

-- A stat of the main skill's gem at its level (statSets[1]: constantStats, or the per-level stats list), or nil.
local function mainSkillStat(id)
	local env = build.calcsTab and build.calcsTab.mainEnv
	local skill = env and env.player and env.player.mainSkill
	local eff = skill and skill.activeEffect
	local set = eff and eff.grantedEffect and eff.grantedEffect.statSets and eff.grantedEffect.statSets[1]
	if not set then return nil end
	for _, c in ipairs(set.constantStats or {}) do if c[1] == id then return c[2] end end
	for i, s in ipairs(set.stats or {}) do
		if s == id then
			local lv = set.levels and (set.levels[eff.level or 1] or set.levels[#set.levels])
			return lv and lv[i]
		end
	end
end

-- Runic Ward cost (2026-12-11): PoB prices a skill that costs Runic Ward at its full cast rate without checking the
-- build has any Ward (the live /top-builds #1, Skyfall Infernalist, cost 899 Ward a cast with 0 Ward). Game facts:
-- the cost must be paid from Runic Ward; Glory skills that build Glory from Ward spent (Skyfall: 'Build Glory by
-- spending Runic Ward', 270 Glory at gem 20) need that much Ward spent per use. So uses per second <= Ward recovered
-- per second / max(Ward cost, Glory needed), and 0 with no Ward. Ward with no recovery PoB knows of: left uncapped
-- (how it refills is not known), the note says so. Returns uses/s, basis, and why.
local function wardLimit(out)
	local cost = out.WardCost or 0
	if cost <= 0 then return nil end
	if (out.Ward or 0) <= 0 then return 0, "Speed", string.format("costs %d Runic Ward a use; the build has no Runic Ward", cost) end
	local regen = out.WardRegenRecovery or out.WardRegen or 0
	if regen <= 0 then return nil end
	local glory = (mainSkillStat("active_skill_generates_%_of_ward_spent_as_glory") and mainSkillStat("active_skill_requires_X_glory")) or 0
	local per = math.max(cost, glory)
	return regen / per, "Speed", string.format("%.0f Runic Ward recovered a second / %d Ward per use%s", regen, per,
		glory > cost and " (Glory built from Ward spent)" or "")
end

afterFrame = function()
	local out = build.calcsTab and build.calcsTab.mainOutput
	if type(out) ~= "table" or out._usageLimited then return end
	local rule = USAGE_LIMITS[mainSkillName() or ""]
	-- A rule returns uses per second and which rate it limits: Speed (casts/attacks, default) or HitSpeed (skills
	-- whose DPS PoB counts per hit, not per use).
	local cap, basis
	if rule then cap, basis = rule(out) end
	basis = basis or "Speed"
	local wcap, _, why = wardLimit(out)
	local ward = wcap and (not cap or (basis == "Speed" and wcap < cap)) and true or false
	if ward and basis == "Speed" then cap = wcap elseif ward and not cap then cap, basis = wcap, "Speed" end
	local speed = out[basis] or 0
	out._usageLimited = true
	if not cap or speed <= cap then return end
	local f = cap / speed
	local before = out.TotalDPS or 0
	out.UsageLimit, out.UncappedSpeed, out.UsageLimitBasis = cap, speed, basis
	out[basis] = cap
	-- The Ward limit also scales the skill's damage over time and ailments (fewer uses, fewer applications; linear,
	-- which errs low for ignite / bleed that refresh). The older rules keep scaling the hit part only.
	local dot = 0
	if ward then
		out.UsageLimitWhy = why
		local cull = (out.CullingDPS or 0) > 0 and (out.CombinedDPS or 0) > 0 and out.CullingDPS / out.CombinedDPS or 0
		dot = (out.TotalDotDPS or 0) * (1 + cull)
		before = before * (1 + cull)
		for _, k in ipairs({ "TotalDotDPS", "IgniteDPS", "BleedDPS", "PoisonDPS", "CullingDPS", "TotalDot" }) do
			if type(out[k]) == "number" then out[k] = out[k] * f end
		end
	end
	for _, k in ipairs({ "TotalDPS", "CombinedDPS", "WithBleedDPS", "WithPoisonDPS", "WithIgniteDPS" }) do
		if type(out[k]) == "number" then out[k] = out[k] * f end
	end
	if type(out.FullDPS) == "number" and out.FullDPS > 0 then
		out.FullDPS = math.max(out.FullDPS - (before + dot) * (1 - f), 0)
	end
	if ward and type(out.FullDotDPS) == "number" then out.FullDotDPS = math.max(out.FullDotDPS - dot * (1 - f), 0) end
end

-- Explosions that only happen when an enemy dies: no damage to a boss, and on maps not a steady DPS. PoB adds them to
-- Full DPS at the supported skill's own rate (Fiery Death was 82% of a minion Lich's total, once per minion skill,
-- 2026-11-24). They do no damage here; the tree and gear scoring sees the same.
for _, id in ipairs({ "TriggeredFieryDeathPlayer", "PlagueBurstPlayer" }) do
	for _, set in ipairs(data.skills[id] and data.skills[id].statSets or {}) do
		set.baseMods = set.baseMods or {}
		local m = modLib.createMod("Damage", "MORE", -100)
		m.source = "Skill:" .. id
		table.insert(set.baseMods, m)
	end
end

-- Voltaic Barrier's chain lightning beam (a hidden second skill of the gem, PoB name "") fires only when a projectile
-- you shoot passes through the wall and hits. PoB counts it in Full DPS at 1 per second whatever the build does: on
-- the 12-10 deep finalists' Dagger Invoker (a melee build, no projectiles) it was 58% of boss DPS. The engine can't
-- tell what passes through the wall, so it does no damage here (a bow build could gain some: not counted).
-- Wind Dancer's Gale Force: fires only when an enemy hits you, and spends the stages the buff gains over time. PoB
-- counts it as a steady hit: in a saved Earthquake Titan (finalists_67) it was as big as Earthquake itself (162,971
-- vs 165,197 DPS, 38% of the total), in 27 saved builds. Being hit isn't something a build keeps up (only kept-up
-- conditions count), so it does no damage here; Wind Dancer's evasion still counts (defence.py).
-- Magma Barrier's Magma Spray: fires only on a shield block once the shield is fully imbued (being hit again), but PoB
-- lists it as a damage source (up to 18% of saved builds' DPS, 12-10 audit). Zeroed for the same reason; the block
-- chance still counts.
-- Armour Explosion (support): fires when a hit FULLY breaks an enemy's armour. PoB counts it on every hit of the
-- supported attack, even on a build that breaks no armour (probe 12-10: Boneshatter Titan, 0 armour break, explosion
-- 14.5% of Full DPS). A boss stays Fully Broken ~12 s (combo_scan's cycle), so at best ~1 explosion per 12+ s; on
-- maps most enemies die before a full break. Too small to count: no damage here. PoB's 1.0 data renamed it
-- TriggeredArmourExplosionPlayer (the old id silently matched nothing there: Kyle's /Phaph/ guide on 12-12 had Fiery
-- Explosion as 50% of Full DPS); both ids are listed.
-- Armour Implosion (support, 1.0): an Implosion when a hit lands on a FULLY broken enemy, consuming the break, and the
-- supported skill can't break armour itself. PoB counts it on every hit (12-12, /Phaph/ Stormblast Bolts: two
-- Implosion rows = 70% of Full DPS, x14 the main skill). Same limit as Armour Explosion: no damage here.
-- Dismember I / II (supports, 1.0): Flesh Chunks when a hit Dismembers a target. Dismember is a killing-blow effect
-- in the 1.0 game files (killing_blows_will_slice_enemies on Eviscerate / Rending Dash / Tear Through Reality;
-- support_gain_X_frenzy_charges_on_dismembering_killing_blow), so against a boss it is one burst at the kill, never
-- steady damage. PoB fired it on every hit (12-12: 47% of /Phaph/'s Full DPS after the Implosion fix). No damage here,
-- like the other on-kill / on-break triggers (its map clear value is not counted). The "on kill" Flesh Chunks too.
-- Gouge's Flesh Chunks (on inflicting Bleeding) is a repeatable trigger and stays, but only with a bleed chance (below).
-- Runeforged Blades and Battershout (supports, 1.0): like Armour Implosion, they trigger only by Consuming a FULLY broken
-- enemy's armour, and the supported skill can't break armour; Runeforged's projectiles also can't hit the target they
-- came from (no single-target damage at all). PoB fired them on every hit (12-13: Runeforged Blades screened +305% on
-- Kyle's /Phaph/ Stormblast). No damage here.
-- Deadly Resolve (support, 1.0): stages build while channelling, and a stage is spent "when a target Hits you" to
-- trigger the slash. Being hit isn't kept up (same as Gale Force); PoB counted it as a steady hit (12-12 audit of the
-- saved 1.0 guides: up to 24% of Full DPS, Supercharged Slam Ritualist). No damage here.
-- Elemental Discharge (support, 1.0): the spell Consumes an Ignite / Shock / Freeze on hit to trigger a Discharge of
-- the consumed types, and the supported spell "never Freezes, Shocks or Ignites" itself. PoB's 1.0 data adds the
-- Discharge's flat fire + cold + lightning with no ailment condition and fires it on every hit (the 1 s cooldown is on
-- level 1 only, in PoB and in the game files; the Discharge runs at the spell's level). 12-13: 44% of Full DPS on
-- Candlemaker's Incinerate Infernalist (11 casts/s, the build applies only Chill, which isn't consumed) and up to 49%
-- on the Bloodmoon guides. Counted as nothing: another skill's ailments feeding it is not modelled (an under-count
-- for builds that have one).
for _, id in ipairs({ "VoltaicBarrierTriggeredChainLightningPlayer", "TriggeredWindDancerPlayer", "MagmaSprayPlayer",
	"ArmourExplosionPlayer", "TriggeredArmourExplosionPlayer", "TriggeredArmourImplosionPlayer",
	"TriggeredDeadlyResolvePlayer", "TriggeredSupportDismemberPlayer", "TriggeredFleshChunksOnKillPlayer",
	"TriggeredRuneforgedBladesPlayer", "TriggeredBattershoutExplosionPlayer", "TriggeredElementalDischargePlayer" }) do
	for _, set in ipairs(data.skills[id] and data.skills[id].statSets or {}) do
		set.baseMods = set.baseMods or {}
		local m = modLib.createMod("Damage", "MORE", -100)
		m.source = "Skill:" .. id
		table.insert(set.baseMods, m)
	end
end

-- Mana Burst (support, 1.0): "trigger a Mana Flare when cast at FULL mana"; the Flare consumes 25% of current mana.
-- PoB fires it at its 1 s cooldown from every supported skill, but all copies share one mana pool: after a Flare you
-- are not at full mana until regeneration refills the 25% (12-13, Kyle's /Phaph/ Early Endgame: 638 mana, 45/s regen
-- -> ~3.5 s; any reload / skill cost delays it more), and a build attacking non-stop is rarely at full mana. PoB
-- counted three copies (Stormblast, Herald of Thunder, Herald of Blood) at ~7,000 DPS each = 32% of Full DPS. Counted
-- as nothing (an under-count for a build that sits at full mana between casts). The other gem, Mana Flare (on
-- critical hit, TriggeredManaFlareAttackPlayer / TriggeredManaFlarePlayer), is a different trigger and stays.
-- Herald of Blood (1.0): its explosion happens when an enemy you kill with Blood Loss dies: no damage to a boss and
-- no steady map DPS (same as Fiery Death). PoB counted it at the attack's rate (12-13: 17.6% of /Phaph/ Early
-- Endgame). Its own damage is zeroed (hook below); the buff (more bleeding damage) is a global effect and still counts.
for _, id in ipairs({ "TriggeredManaFlareTwoPlayer", "TriggeredManaFlareTwoAttackPlayer" }) do
	for _, set in ipairs(data.skills[id] and data.skills[id].statSets or {}) do
		set.baseMods = set.baseMods or {}
		local m = modLib.createMod("Damage", "MORE", -100)
		m.source = "Skill:" .. id
		table.insert(set.baseMods, m)
	end
end
-- Gouge (support): "carve Flesh Chunks from targets when inflicting Bleeding". PoB triggers the chunks on every hit
-- (0.2 s cooldown, 5 stored uses) whether or not the build can make anything bleed (12-13: /Phaph/ Stormblast had 0
-- bleed chance and Flesh Chunks was 26% of Uber Full DPS). The chunks keep their damage only when their own mods
-- (global + the group's supports, which the supported skill shares) give any chance to inflict Bleeding.
-- Proxy, not exact: a bleed chance only on the supported skill's gem itself is not seen (under-count), and the rate
-- is PoB's, not scaled down by a bleed chance under 100%.
-- Both rules sit on PoB's mod-list build: a mod added before calcs.perform is lost (perform rebuilds the list), and
-- a baseMod on Herald of Blood's Explosion stat set was not applied (checked 12-13: More(Damage) stayed 1).
do
	local calcsBase = require("Modules.CalcBase")
	local origBuild = calcsBase.buildActiveSkillModList
	calcsBase.buildActiveSkillModList = function(env, activeSkill, ...)
		local r = origBuild(env, activeSkill, ...)
		local ge = activeSkill and activeSkill.activeEffect and activeSkill.activeEffect.grantedEffect
		local ml = activeSkill and activeSkill.skillModList
		if ge and ml then
			if ge.id == "HeraldOfBloodPlayer" then
				ml:NewMod("Damage", "MORE", -100, "runner: Herald of Blood explodes only on kill")
			elseif ge.id == "TriggeredSupportGougePlayer" and ml:Sum("BASE", activeSkill.skillCfg, "BleedChance") <= 0 then
				ml:NewMod("Damage", "MORE", -100, "runner: Gouge needs Bleeding")
			end
		end
		return r
	end
end

-- Crossbow ammo skills ("Load Stormblast Bolts", "Load Galvanic Rounds"...): loading / reloading the clip, no hit of its
-- own; the bolts are the crossbow skill, which already takes the ammo skill's bolt count and reload time
-- (CalcOffence calcCrossbowAmmoStats copies only CrossbowBoltCount / ReloadSpeed). PoB's data gives the ammo skill
-- Attack + Hit types, and Full DPS priced it as a second attack (12-12 audit: /Phaph/ Stormblast 39% of Full DPS,
-- Galvanic Rounds ~10%, Rapid Shot ~7%). No damage here.
for id, skill in pairs(data.skills) do
	if skill.skillTypes and skill.skillTypes[SkillType.CrossbowAmmoSkill] then
		for _, set in ipairs(skill.statSets or {}) do
			set.baseMods = set.baseMods or {}
			local m = modLib.createMod("Damage", "MORE", -100)
			m.source = "Skill:" .. id
			table.insert(set.baseMods, m)
		end
	end
end

-- Exploit Weakness (support, 1.0): "Consume Fully Broken Armour to gain 40% more damage" and the skill can't break
-- armour. PoB gives the 40% to every hit while the enemy is Fully Broken; the first hit consumes it, so it is one hit
-- per break cycle (~12+ s): negligible, counted as nothing (the combo cycle would otherwise give it the whole window).
do
	local s = data.skills["SupportExploitWeaknessPlayer"]
	for _, set in ipairs(s and s.statSets or {}) do
		if set.statMap and set.statMap["support_gem_consume_enemy_fully_broken_armour_to_gain_damage_+%_final"] then
			set.statMap["support_gem_consume_enemy_fully_broken_armour_to_gain_damage_+%_final"] = { }
		end
	end
end

local handlers = {}

-- Armour Break amounts. PoB turns "Break Armour equal to X% of Physical damage dealt" into a flag only (the enemy can
-- be Armour Broken), never into an amount, so it can't tell how long breaking a boss takes. The combo finder needs that
-- time: each such stat also adds its value to a stat of our own, read back by handlers.armour_break.
local AB_PCT_STATS = {
	["armour_break_physical_damage_%_dealt_as_armour_break"] = "WsArmourBreakPhysPct",
	["armour_break_damage_%_dealt_as_armour_break"] = "WsArmourBreakAllPct",
	["chaos_damage_%_dealt_as_armour_break"] = "WsArmourBreakChaosPct",
	["armour_break_fire_damage_%_dealt_as_armour_break"] = "WsArmourBreakFirePct",
	["crushed_target_%_physical_damage_taken_as_armour_break"] = "WsArmourBreakCrushedPct",
	["armour_break_for_%_of_poison_damage_over_poison_duration"] = "WsArmourBreakPoisonPct",
}
for stat, name in pairs(AB_PCT_STATS) do
	local map = data.skillStatMap[stat]
	if map then table.insert(map, { name = name, type = "BASE", value = nil, flags = 0, keywordFlags = 0 }) end
end

-- How the main skill breaks armour: flat break per hit, the "% of damage dealt as Armour Break" stats, the hit damage
-- they apply to, hits per second, and the enemy's armour before any break (what has to be broken to reach Fully Broken).
function handlers.armour_break(cmd)
	build.buildFlag = true
	frame()
	local env = build.calcsTab.mainEnv
	local out = build.calcsTab.mainOutput
	local skill = env and env.player and env.player.mainSkill
	if not skill then return { can = false } end
	local ml, cfg = skill.skillModList, skill.skillCfg
	local res = { can = ml:Flag(cfg, "Condition:CanArmourBreak") or env.modDB:Flag(nil, "Condition:CanArmourBreak") or false,
		cannot = ml:Flag(cfg, "CannotArmourBreak") or false,
		flat = out.ArmourBreakPerHit or 0, inc = ml:Sum("INC", cfg, "ArmourBreakPerHit"), pct = {} }
	for _, name in pairs(AB_PCT_STATS) do
		local v = ml:Sum("BASE", cfg, name)
		if v ~= 0 then res.pct[name] = v end
	end
	-- Attacks keep per-type hit damage on the hand that hits (main hand first); spells on the output itself.
	local hand = (out.MainHand and out.MainHand.PhysicalHitAverage) and out.MainHand or out
	for _, t in ipairs({ "Physical", "Fire", "Cold", "Lightning", "Chaos" }) do
		res[t .. "HitAverage"] = hand[t .. "HitAverage"] or out[t .. "HitAverage"] or 0
	end
	res.more = ml:More(cfg, "ArmourBreakEffect")   -- Armour Demolisher's "more Armour Break"
	res.speed = out.Speed or 0
	res.hit_speed = out.HitSpeed or 0
	res.hits_per_use = (out.HitSpeed and out.Speed and out.Speed > 0) and out.HitSpeed / out.Speed or 1
	res.enemy_armour = env.enemyDB:Sum("BASE", nil, "Armour") * calcLib.mod(env.enemyDB, nil, "Armour")
	res.enemy_armour_config = env.enemyDB:Sum("BASE", { source = "Config" }, "Armour")
	return res
end

function handlers.new(cmd)
	newBuild()
	return {}
end

function handlers.load_xml(cmd)
	loadBuildFromXML(cmd.xml, cmd.name)
	return { class = build.spec.curClassName, ascendancy = build.spec.curAscendClassName }
end

function handlers.save_xml(cmd)
	return { xml = build:SaveDB("code") }
end

function handlers.set_class(cmd)
	local classId, class = findClass(cmd.class)
	if not classId then error("unknown class: " .. tostring(cmd.class)) end
	build.spec:SelectClass(classId)
	if cmd.ascendancy then
		local ascId = findAscend(class, cmd.ascendancy)
		if not ascId then error("unknown ascendancy: " .. cmd.ascendancy) end
		build.spec:SelectAscendClass(ascId)
	end
	build.spec:AddUndoState()
	build.buildFlag = true
	frame()
	return { class = build.spec.curClassName, ascendancy = build.spec.curAscendClassName }
end

function handlers.set_level(cmd)
	build.characterLevelAutoMode = false
	build.characterLevel = math.max(1, math.min(100, cmd.level))
	build.controls.characterLevel:SetText(build.characterLevel)
	build.buildFlag = true
	frame()
	return { level = build.characterLevel }
end

function handlers.add_item(cmd)
	build.itemsTab:CreateDisplayItemFromRaw(cmd.raw)
	if not build.itemsTab.displayItem then error("could not parse item") end
	local name = build.itemsTab.displayItem.name
	build.itemsTab:AddDisplayItem()
	frame()
	return { name = name }
end

-- Item bases were keyed by display name up to PoB 0.24.0; PoB dev from 2026-12-09 (PoB #2652, "same name base
-- types") keys them by GGG's base id, gives each a .name, and adds data.getItemBase(name) / data.itemBasesByName.
-- These helpers work with both. Bases sharing a name that differ in their implicit (Shrine Sceptre: Purity of Fire /
-- Ice / Lightning) are listed as "Name (implicit)", as older PoBs named them; for other shared names (older PoBs kept
-- only one of them anyway) PoB's default (first in its list) is listed under the plain name.
local suffixedCache
local function suffixedBases()
	if suffixedCache then return suffixedCache end
	suffixedCache = {}
	if data.itemBasesByName and data.getItemBaseDistinction then
		for name, list in pairs(data.itemBasesByName) do
			local visible = {}
			for _, b in ipairs(list) do
				if not b.hidden then table.insert(visible, b) end
			end
			if #visible > 1 then
				for _, b in ipairs(visible) do
					local d = data.getItemBaseDistinction(b, visible)
					if d and not d:find("^Level ") and not d:find("^#") then suffixedCache[name .. " (" .. d .. ")"] = b end
				end
			end
		end
	end
	return suffixedCache
end
local function itemBaseByName(name)
	local s = suffixedBases()[name]
	if s then return s end
	if data.getItemBase then return data.getItemBase(name) end
	return data.itemBases[name]
end
local function eachItemBase()
	local out, taken = {}, {}
	for sname, base in pairs(suffixedBases()) do
		out[sname] = base
		taken[base] = true
	end
	for key, base in pairs(data.itemBases) do
		local name = base.name or key
		local list = data.itemBasesByName and data.itemBasesByName[name]
		if (not list or list[1] == base) and not taken[base] then out[name] = base end
	end
	return pairs(out)
end
-- Item text naming a suffixed base ("Shrine Sceptre (Purity of Ice)"): PoB drops the suffix and would guess the base
-- from the implicits; a "Base Type Id" line pins the exact one.
pinBase = function(raw)
	local s = suffixedBases()
	if not next(s) then return raw end
	local out, pinned = {}, false
	for line in (raw .. "\n"):gmatch("([^\n]*)\n") do
		table.insert(out, line)
		if not pinned and s[line] and s[line].id then
			table.insert(out, "Base Type Id: " .. s[line].id)
			pinned = true
		end
	end
	return table.concat(out, "\n")
end

-- Item bases. types: list of item types ("Boots", "Ring", "One Handed Mace"...); max_level filters by level req.
function handlers.bases(cmd)
	local want = {}
	for _, t in ipairs(cmd.types or {}) do want[t] = true end
	local list = {}
	for name, base in eachItemBase() do
		local lvl = base.req and base.req.level or 0
		if (not cmd.types or want[base.type]) and lvl <= (cmd.max_level or 100) and not base.hidden then
			local tags = {}
			for k in pairs(base.tags or {}) do table.insert(tags, k) end
			table.sort(tags)
			table.insert(list, {
				name = name, type = base.type, subType = base.subType, level = lvl, tags = tags,
				implicit = base.implicit, armour = base.armour, weapon = base.weapon,
				req = base.req,
			})
		end
	end
	-- Sorted (2026-12-17): pairs() order shifts with unrelated Lua edits, and the gear search breaks ties by list order
	-- (a never-called wrapper edit flipped the Flameblast Gemling Uber build 3.97M <-> 0.42M boss DPS).
	table.sort(list, function(a, b) return a.name < b.name end)
	return { bases = list }
end

-- Affixes that can roll on a base, up to item level max_level.
-- Weight rule: the first weightKey present in the base's tags decides the weight.
function handlers.affixes(cmd)
	local base = itemBaseByName(cmd.base)
	if not base then error("unknown base: " .. tostring(cmd.base)) end
	local list = {}
	local pool = base.type == "Jewel" and data.itemMods.Jewel or data.itemMods.Item
	-- The item's tags, as the game rolls them. "genesis_tree_*" tags only open mods through the Genesis tree
	-- (a league crafting mechanic), so ordinary crafting ignores them.
	local tags = {}
	for k in pairs(base.tags or {}) do
		if not k:find("^genesis_") then tags[k] = true end
	end
	for id, mod in pairs(pool) do
		if (mod.type == "Prefix" or mod.type == "Suffix") and (mod.level or 0) <= (cmd.max_level or 100) then
			local weight = 0
			for i, key in ipairs(mod.weightKey or {}) do
				if tags[key] then weight = mod.weightVal[i] or 0 break end
			end
			if weight > 0 then
				local lines = {}
				for _, line in ipairs(mod) do table.insert(lines, line) end
				-- wk/wv: the mod's weights, so the crafter can re-check it as other mods add tags to the item.
				-- adds: tags this mod puts on the item (e.g. +cold spell levels adds "no_fire_spell_mods"...),
				-- which block other mods, exactly as in game.
				local wk, wv = {}, {}
				for i, key in ipairs(mod.weightKey or {}) do
					if not key:find("^genesis_") then table.insert(wk, key); table.insert(wv, mod.weightVal[i] or 0) end
				end
				table.insert(list, { id = id, type = mod.type, group = mod.group, level = mod.level or 0,
					lines = lines, tags = mod.modTags, weight = weight, wk = wk, wv = wv, adds = mod.tags or {},
					stats = mod.statOrder or {} })
			end
		end
	end
	local itemTags = {}
	for k in pairs(tags) do table.insert(itemTags, k) end
	table.sort(itemTags)
	-- Sorted (2026-12-17): pairs() order shifts with unrelated Lua edits, and the gear search breaks ties by list order
	-- (a never-called wrapper edit flipped the Flameblast Gemling Uber build 3.97M <-> 0.42M boss DPS).
	table.sort(list, function(a, b) return tostring(a.id) < tostring(b.id) end)
	return { affixes = list, item_tags = itemTags }
end

-- An item's mod lines as the game shows them, with its selected variants applied (e.g. the four
-- "Legacy of ..." choices on Mageblood). Used to show a unique's mods.
function handlers.item_lines(cmd)
	local item = newItem(cmd.raw)
	if not item.base then error("could not parse item") end
	local chosen = {}
	for _, v in ipairs({ item.variant, item.variantAlt, item.variantAlt2, item.variantAlt3, item.variantAlt4, item.variantAlt5 }) do
		chosen[v] = true
	end
	local function active(ml)
		if not ml.variantList then return true end
		for v in pairs(chosen) do if ml.variantList[v] then return true end end
		return false
	end
	local function collect(list)
		local out = {}
		for _, ml in ipairs(list or {}) do
			if active(ml) and ml.line and ml.line ~= "" then table.insert(out, (ml.line:gsub("{[^}]*}", ""))) end
		end
		return out
	end
	-- Every choice in order, duplicates included (Mageblood's Legacies grow stronger per duplicate).
	local variants = {}
	local slots = { item.variant }
	if item.hasAltVariant then table.insert(slots, item.variantAlt) end
	if item.hasAltVariant2 then table.insert(slots, item.variantAlt2) end
	if item.hasAltVariant3 then table.insert(slots, item.variantAlt3) end
	if item.hasAltVariant4 then table.insert(slots, item.variantAlt4) end
	if item.hasAltVariant5 then table.insert(slots, item.variantAlt5) end
	if item.variantList and #item.variantList > 1 then
		for _, v in ipairs(slots) do if v and item.variantList[v] then table.insert(variants, item.variantList[v]) end end
	end
	-- Lines PoB can't read (shown red in the PoB app): they do nothing in its maths, so a scan result on this item
	-- may be wrong (Maligaro's "cannot be Rerolled", 2026-11-20).
	local unsupported = {}
	for _, list in ipairs({ item.implicitModLines, item.explicitModLines, item.enchantModLines }) do
		for _, ml in ipairs(list or {}) do
			if active(ml) and ml.extra and ml.line and ml.line ~= "" then
				table.insert(unsupported, (ml.line:gsub("{[^}]*}", "")))
			end
		end
	end
	-- Enchants: Megalomaniac's chosen notables ("Allocates Abasement") are enchant lines, its only mods.
	return { implicits = collect(item.implicitModLines), explicits = collect(item.explicitModLines), variants = variants,
		enchants = collect(item.enchantModLines), unsupported = unsupported }
end

-- Equip an item from raw text into a named slot, replacing (and deleting) what was there.
function handlers.equip(cmd)
	local slot = build.itemsTab.slots[cmd.slot]
	if not slot then error("unknown slot: " .. tostring(cmd.slot)) end
	local item = newItem(cmd.raw)
	if not item.base then error("could not parse item base") end
	item:NormaliseQuality()
	item:BuildModList()
	local oldId = slot.selItemId
	build.itemsTab:AddItem(item, true)
	slot:SetSelItemId(item.id)
	if oldId and oldId ~= 0 and build.itemsTab.items[oldId] and cmd.delete_old ~= false then
		local still = false
		for _, s in pairs(build.itemsTab.slots) do
			if s ~= slot and s.selItemId == oldId then still = true end
		end
		if not still then build.itemsTab:DeleteItem(build.itemsTab.items[oldId], true) end
	end
	build.itemsTab:PopulateSlots()
	build.buildFlag = true
	frame()
	local out = build.calcsTab.mainOutput
	local result = pick(out, cmd.fields)
	return { id = item.id, name = item.name, output = result }
end

-- Score several candidate items for one slot without equipping them, using PoB's fast
-- what-if calculator (the one behind its item tooltips). Returns one output per item,
-- or {error=...} for an item that does not parse.
function handlers.try_items(cmd)
	local calcFunc = build.calcsTab:GetMiscCalculator()
	local full = useFull()
	local results = {}
	for i, raw in ipairs(cmd.items) do
		local item = newItem(raw)
		if item.base then
			item:NormaliseQuality()
			item:BuildModList()
			local out = calcFunc({ repSlotName = cmd.slot, repItem = item }, full)
			local r = pick(out, cmd.fields)
			results[i] = r
		else
			results[i] = { error = "could not parse item" }
		end
	end
	return { results = results }
end

function handlers.unequip(cmd)
	local slot = build.itemsTab.slots[cmd.slot]
	if not slot then error("unknown slot: " .. tostring(cmd.slot)) end
	slot:SetSelItemId(0)
	build.buildFlag = true
	frame()
	return {}
end

-- What is equipped where, as raw item text.
-- Empty some slots for a what-if and put the same items back after (the Breaker's bench: a unique tried in a slot
-- replaces what the build wears there). Returns the item ids to restore.
function handlers.clear_slots(cmd)
	local prev = {}
	for _, name in ipairs(cmd.slots or {}) do
		local slot = build.itemsTab.slots[name]
		if slot then prev[name] = slot.selItemId or 0; slot:SetSelItemId(0) end
	end
	build.buildFlag = true
	frame()
	return { prev = prev }
end

function handlers.restore_slots(cmd)
	for name, id in pairs(cmd.prev or {}) do
		local slot = build.itemsTab.slots[name]
		if slot then slot:SetSelItemId(id) end
	end
	for _, id in ipairs(cmd.delete or {}) do   -- items only tried on
		if build.itemsTab.items[id] then build.itemsTab:DeleteItem(build.itemsTab.items[id], true) end
	end
	build.itemsTab:PopulateSlots()
	build.buildFlag = true
	frame()
	return {}
end

function handlers.equipped(cmd)
	local slots = {}
	for name, slot in pairs(build.itemsTab.slots) do
		local item = slot.selItemId and build.itemsTab.items[slot.selItemId]
		if item and not slot.nodeId then
			slots[name] = { name = item.name, base = item.baseName, type = item.type, rarity = item.rarity, raw = item.raw,
				subType = item.base and item.base.subType, base_id = item.base and item.base.id,
				base_implicit = item.base and item.base.implicit }
		end
	end
	return { slots = slots }
end

function handlers.clear_skills(cmd)
	wipeTable(build.skillsTab.socketGroupList)
	build.mainSocketGroup = 1
	build.buildFlag = true
	frame()
	return {}
end

-- A gem can't be above the level its level requirement allows at this character level (a level 55 character has no
-- level 20 gems). Applied to every group the engine creates or changes.
-- Stages a channelled skill is used at (PoB's Stages box, default 1). PoB already stretches the use time with the
-- stage count (channelTimeMultiplier / hitTimeMultiplier in each skill's preDamageFunc), so its DPS at a stage count
-- is a fair per-second number; these are the counts with the best DPS (measured 2026-11-21 with set_stages, mid-game
-- crafted gear): Flameblast x5.45 at 10 stages (it has a 10 s cooldown, so you always channel it full), Bonestorm
-- x2.40 at 20, Supercharged Slam x1.09 at 3. Detonating Arrow is best at 1 stage in PoB (x0.72 at 4: its max-stage
-- explosion isn't modelled), so it stays at the default. 99 = the skill's maximum (PoB caps the count at it).
local STAGE_RULES = { Flameblast = 99, Bonestorm = 99, ["Supercharged Slam"] = 99 }

-- Flameblast with no cooldown (1.0: "Cooldown removed"; patch file sets cooldown 0). PoB's Flameblast sets only
-- channelTimeMultiplier (display), never hitTimeMultiplier, because the 10 s cooldown used to set its rate; with no
-- cooldown PoB counted a full-stage blast every 0.25 s cast (+3279% in the 12-07 PC scan). Here a blast takes its
-- whole channel (stages x cast time, at least the minimum channel time), as PoB does for Supercharged Slam and
-- Detonating Arrow. The release animation (1.0 data: channel_skill_end_animation_duration_override_ms 600) is added
-- to every blast (2026-12-12; without it a full blast was priced at 2.5 s instead of 3.1 s at base cast speed, ~19%
-- too high). ASSUMPTION, not checked in game: the release scales with cast speed like the channel, so it is added as
-- 0.6 s / base cast time = 2.4 more "stages" of time. With a cooldown nothing changes.
local function releaseMs(ge)
	for _, set in ipairs(ge.statSets or {}) do
		for _, st in ipairs(set.constantStats or {}) do
			if st[1] == "channel_skill_end_animation_duration_override_ms" then return st[2] end
		end
	end
	return 0
end
do
	local ge = data.skills and data.skills["FlameblastPlayer"]
	local pre = ge and ge.preDamageFunc
	if pre then
		local release = releaseMs(ge) / 1000 / (ge.castTime or 1)
		ge.preDamageFunc = function(activeSkill, output, breakdown)
			pre(activeSkill, output, breakdown)
			local sd = activeSkill.skillData
			if sd.channelTimeMultiplier and not sd.hitTimeMultiplier and (sd.cooldown or 0) <= 0 then
				sd.hitTimeMultiplier = sd.channelTimeMultiplier + release
			end
		end
	end
end
-- Supercharged Slam has the same gap (1.0 data: channel_skill_end_animation_duration_override_ms 1000). PoB times a
-- slam as stages x attack time and leaves the 1 s release out (3 stages at 0.9 s per attack: 2.7 s instead of 3.7 s,
-- ~37% too high; 2026-12-15, it was the top Gemling Legionnaire build). Same ASSUMPTION as Flameblast, not checked in
-- game: the release scales with attack speed, so it is 1 s x the weapon's base attacks per second more "stages".
do
	local ge = data.skills and data.skills["SuperchargedSlamPlayer"]
	local pre = ge and ge.preDamageFunc
	local ms = ge and releaseMs(ge) or 0
	if pre and ms > 0 then
		ge.preDamageFunc = function(activeSkill, output, breakdown)
			pre(activeSkill, output, breakdown)
			local sd = activeSkill.skillData
			local w = activeSkill.actor and activeSkill.actor.weaponData1
			local rate = (w and w.AttackRate) or 0
			if sd.hitTimeMultiplier and rate > 0 then
				sd.hitTimeMultiplier = sd.hitTimeMultiplier + ms / 1000 * rate
			end
		end
	end
end
-- Arohongui's Bloodmoon (1.0): one moon at a time (blazing_cluster_maximum_number_of_projectiles_allowed 1); recasts
-- only grow it (area, freeze / bleed chance), and it launches after its duration (base 1.3 s). PoB has no rule for it
-- and priced every 0.4 s cast as a full impact: the factory's #1 skill on nearly every ascendancy (2026-12-12).
-- Here: one impact per moon duration (PoB's output.Duration, so skill duration mods count). ASSUMPTION from the game
-- data + description, not checked in game: the next moon starts right as the last one launches (no gap counted).
do
	local ge = data.skills and data.skills["ArohonguiBloodMoonPlayer"]
	if ge then
		local pre = ge.preDamageFunc
		ge.preDamageFunc = function(activeSkill, output, breakdown)
			if pre then pre(activeSkill, output, breakdown) end
			local sd = activeSkill.skillData
			-- Floor: a moon can't launch faster than it is cast or than its cooldown allows. With duration cut below the cast time (Compressed
			-- Duration etc.) the moon launches once per cast, which is PoB's own pricing, so no override then
			-- (2026-12-12: without the floor a 0.132 s moon was priced 7.6 impacts/s on a 2.1 casts/s build). Cast time
			-- here = PoB's own spell formula (CalcOffence: base / round((1 + inc) * more, 2), x action speed), computed
			-- early because preDamageFunc runs before PoB sets output.Time.
			local dur = output.Duration or 0
			if dur > 0 then
				local ml, cfg = activeSkill.skillModList, activeSkill.skillCfg
				local base = (sd.castTimeOverride or activeSkill.activeEffect.grantedEffect.castTime or 1) + ml:Sum("BASE", cfg, "Speed")
				local mult = math.floor((1 + ml:Sum("INC", cfg, "Speed") / 100) * ml:More(cfg, "Speed") * 100 + 0.5) / 100
				local asm = (activeSkill.actor and activeSkill.actor.output and activeSkill.actor.output.ActionSpeedMod) or 1
				local cast = (mult > 0 and asm > 0) and base / mult / asm or 0
				-- and never under a cooldown: PoB caps Speed by output.Cooldown, but hitTimeOverride skips that cap
				-- (factory Blood Mage: 16.4 s cooldown from its supports, moon priced every 0.132 s = 10.4M "DPS")
				if dur > math.max(cast, output.Cooldown or 0) then
					sd.hitTimeOverride = math.max(sd.hitTimeOverride or 0, dur)
				end
			end
		end
	end
end
-- Plasma Blast (1.0): the in-game tooltip (Kyle's screenshot, 2026-12-14, gem level 14) says "Added Attack Time: +2.00s"
-- (the "lengthy charging period"); PoB's 1.0 data has no such stat, so it fired Plasma Blast at plain crossbow speed
-- and every Plasma Blast build was far too high. Added here as PoB's own added-attack-time mod (Speed BASE, the
-- mapping of additional_weapon_base_attack_time_ms): it joins the base attack time, so attack speed shortens it.
-- ASSUMPTIONS, not checked in game: 2.00 s at every gem level (only level 14 seen), and attack speed scales the charge.
-- PoB 0.26.0 (2026-12-14) has it natively (levels' additionalAttackTime = 2): add ours only when PoB's data lacks it,
-- or the charge counts twice (4 s; found 2026-12-16).
local PLASMA_ADDED_ATTACK_TIME = 2.0
do
	local ge = data.skills and data.skills["PlasmaBlastPlayer"]
	local native = false
	for _, lv in pairs(ge and ge.levels or {}) do
		if type(lv) == "table" and lv.additionalAttackTime then native = true break end
	end
	if ge and not native then
		local pre = ge.preDamageFunc
		ge.preDamageFunc = function(activeSkill, output, breakdown)
			if pre then pre(activeSkill, output, breakdown) end
			local ml = activeSkill.skillModList
			if ml and not ml._plasmaCharge then
				ml._plasmaCharge = true
				ml:NewMod("Speed", "BASE", PLASMA_ADDED_ATTACK_TIME, "Plasma Blast added attack time (in-game tooltip)", ModFlag.Attack)
			end
		end
	end
end
local function applyStageRules(group)
	for _, gem in ipairs(group.gemList or {}) do
		local ge = gem.gemData and gem.gemData.grantedEffect
		local n = ge and STAGE_RULES[ge.name]
		if n and not gem.skillStageCount then gem.skillStageCount = n; gem.skillStageCountCalcs = n end
	end
end

local function capGemLevels(group)
	local charLevel = build.characterLevel or 100
	for _, gem in ipairs(group.gemList or {}) do
		local ge = gem.gemData and gem.gemData.grantedEffect
		if ge and ge.levels and gem.level then
			local best = 1
			for lvl, d in pairs(ge.levels) do
				if type(lvl) == "number" and lvl <= gem.level and (d.levelRequirement or 0) <= charLevel and lvl > best then best = lvl end
			end
			gem.level = best
		end
	end
end

-- text is PoB's paste format, one gem per line: "Name level/quality  count"
-- A totem gem holds two skills: placing the totem (no damage) and what the totem does (Shockwave Slam, Ballista
-- Bolt...). PoB scores the first by default, which reads as 0 DPS; score the totem's own skill instead.
local function scoreTotemSkill(group)
	local first = group.gemList[1]
	local gd = first and first.gemData
	local ge = gd and gd.grantedEffect
	local second = group.gemList[2] and group.gemList[2].gemData
	local socketed = second and not (second.tags and second.tags.support)   -- Spell Totem + Fireball
	if ge and ge.skillTypes and ge.skillTypes[SkillType.SummonsTotem] and (#(gd.additionalGrantedEffects or {}) > 0 or socketed) then
		group.mainActiveSkill = 2
		group.mainActiveSkillCalcs = 2
	end
end

function handlers.add_skill(cmd)
	local before = #build.skillsTab.socketGroupList
	pasteGroup(cmd.text)
	local index = #build.skillsTab.socketGroupList
	if index == before then error("no gems recognised in: " .. cmd.text) end
	capGemLevels(build.skillsTab.socketGroupList[index])
	applyStageRules(build.skillsTab.socketGroupList[index])
	build.skillsTab:ProcessSocketGroup(build.skillsTab.socketGroupList[index])
	scoreTotemSkill(build.skillsTab.socketGroupList[index])
	-- Full DPS costs a second calculation pass, so it is only switched on for builds that
	-- need it (several damage sources or minion counts); see set_full_dps.
	local added = build.skillsTab.socketGroupList[index]
	added.includeInFullDPS = cmd.full_dps == true and (cmd.main ~= false or worksAlongside(added))
	if cmd.main ~= false then setMainGroup(index) end
	frame()
	local missing = {}
	for _, gem in ipairs(build.skillsTab.socketGroupList[index].gemList) do
		if not gem.gemData then table.insert(missing, gem.nameSpec) end
	end
	return { group = index, main_skill = mainSkillName(), unknown_gems = missing }
end

-- Replace the gems of an existing group in place and return chosen output fields.
-- Used by the optimiser so each candidate costs one recalculation.
-- Allocated passive node ids and the tree version, for the website's tree viewer.
function handlers.allocated(cmd)
	local ids = {}
	for id in pairs(build.spec.allocNodes) do table.insert(ids, id) end
	table.sort(ids)
	local asc = {}   -- ascendancy points spent (not its start, nor the passives it gets for free)
	for _, id in ipairs(ids) do
		local n = build.spec.nodes[id]
		if n and n.ascendancyName and n.type ~= "AscendClassStart" and n.isFreeAllocate == nil then table.insert(asc, id) end
	end
	return { nodes = ids, ascendancy = asc, version = build.spec.treeVersion }
end

-- Jewel sockets on the passive tree. A plain socket takes any jewel; special ones (charm sockets,
-- ascendancy sockets that only take basic jewels, cluster sockets) are flagged so callers can skip them.
local function isPlainSocket(node)
	return (node.type == "Socket" or node.isJewelSocket) and not node.ascendancyName and not node.charmSocket
		and not node.containJewelSocket and not node.expansionJewel
end

function handlers.jewel_sockets(cmd)
	local out = {}
	for id, node in pairs(build.spec.nodes) do
		if node.type == "Socket" or node.isJewelSocket then
			table.insert(out, { id = id, slot = "Jewel " .. id, alloc = node.alloc and true or false,
				dist = node.path and #node.path or nil, plain = isPlainSocket(node),
				has_slot = build.itemsTab.slots["Jewel " .. id] ~= nil, type = node.type,
				charm = node.charmSocket and true or false, asc = node.ascendancyName,
				name = node.dn, linked = node.linked and #node.linked or 0, pathDist = node.pathDist,
				locked = node.unlockConstraint and true or false })
		end
	end
	table.sort(out, function(a, b) return a.id < b.id end)
	return { sockets = out }
end

-- Allocate nodes by id (with the path to each), or take them back. Used to try a jewel in a socket.
function handlers.alloc_ids(cmd)
	for _, id in ipairs(cmd.ids or {}) do
		local node = build.spec.nodes[id]
		if node and not node.alloc and node.path then build.spec:AllocNode(node) end
	end
	build.spec:AddUndoState(); build.buildFlag = true; frame()
	local used = build.spec:CountAllocNodes()
	return { used = used }
end

function handlers.dealloc_ids(cmd)
	for _, id in ipairs(cmd.ids or {}) do
		local node = build.spec.nodes[id]
		if node and node.alloc then build.spec:DeallocNode(node) end
	end
	build.spec:AddUndoState(); build.buildFlag = true; frame()
	return {}
end

-- Whether this PoB's data has a gem with exactly this name (tests skip on data without a 1.0 gem).
function handlers.has_gem(cmd)
	for _, gem in pairs(data.gems) do
		if gem.name == cmd.name then return { found = true } end
	end
	return { found = false }
end

-- The build's skill groups: index, gem names in order, and whether it is the main group.
function handlers.groups(cmd)
	local out = {}
	for i, g in ipairs(build.skillsTab.socketGroupList) do
		local gems, levels = {}, {}
		for _, gem in ipairs(g.gemList) do
			table.insert(gems, gem.nameSpec)
			local ge = gem.gemData and gem.gemData.grantedEffect
			local d = ge and ge.levels and ge.levels[gem.level or 1]
			-- Each gem's level here, and the character level that gem level needs.
			table.insert(levels, { level = gem.level, req = d and d.levelRequirement or 0 })
		end
		table.insert(out, { group = i, gems = gems, levels = levels, main = build.mainSocketGroup == i })
	end
	return { groups = out }
end

function handlers.try_skill(cmd)
	local list = build.skillsTab.socketGroupList
	local old = list[cmd.group]
	if not old then error("no group " .. tostring(cmd.group)) end
	local count = #list
	pasteGroup(cmd.text)
	if #list == count then error("no gems recognised in: " .. cmd.text) end
	local new = table.remove(list)
	new.includeInFullDPS = old.includeInFullDPS
	new.set1, new.set2 = old.set1, old.set2
	for i, gem in ipairs(new.gemList) do
		if old.gemList[i] and old.gemList[i].count then gem.count = old.gemList[i].count end
	end
	list[cmd.group] = new
	capGemLevels(new)
	applyStageRules(new)
	if not cmd.keep_main then setMainGroup(cmd.group) end
	-- Resolve gems and global gem counts before recalculating, otherwise the
	-- calculation sees the previous gem list and results lag one step behind.
	build.skillsTab:ProcessSocketGroup(new)
	scoreTotemSkill(new)
	build.skillsTab:UpdateGlobalGemCountAssignments()
	build.buildFlag = true
	frame()
	local supported = {}
	for _, gem in ipairs(new.gemList) do
		if gem.gemData and gem.gemData.tags and gem.gemData.tags.support then
			supported[gem.nameSpec] = false
		end
	end
	local active = new.displaySkillList and new.displaySkillList[new.mainActiveSkill or 1]
	if active then
		for _, effect in ipairs(active.effectList) do
			if effect.grantedEffect.support then
				local name = effect.srcInstance and effect.srcInstance.nameSpec
				if name and supported[name] ~= nil then supported[name] = true end
			end
		end
	end
	local out = build.calcsTab.mainOutput
	local result = pick(out, cmd.fields)
	return { output = result, supported = supported, main_skill = mainSkillName(), warnings = warnings() }
end

-- Skeletons have no limit stat: every copy reserves spirit again (PoB's gem count). The main skill gets as many as the
-- spirit left over pays for (at least one), an extra skill one. (Limit 0 used to set the count to 0: no damage and no
-- spirit reserved, until 2026-11-24.)
local MAX_COPIES = 30
local function fitCopies(i, isMain)
	local g = build.skillsTab.socketGroupList[i]
	local gem = g and g.gemList[1]
	if not gem then return end
	local function left(n)
		gem.count = n
		build.buildFlag = true
		frame()
		return build.calcsTab.mainOutput.SpiritUnreserved or 0
	end
	local one = left(1)
	if not isMain or one <= 0 then return 1 end
	local per = one - left(2)
	local n = per > 0 and math.min(1 + math.floor(one / per), MAX_COPIES) or 1
	while n > 1 and left(n) < 0 do n = n - 1 end
	left(n)
	return n
end

local function isCopies(g)
	local ge = g.gemList[1] and g.gemList[1].gemData and g.gemList[1].gemData.grantedEffect
	return ge and ge.skillTypes and ge.skillTypes[SkillType.Minion] and ge.skillTypes[SkillType.MultipleReservation]
end

-- Spirit safety net for skills the optimisers didn't add: an item can grant spirit skills (The Coming Calamity grants
-- three heralds) and PoB turns them on, so a build can end up reserving more spirit than it has. Turn such groups off,
-- item-granted ones first, then the latest added, until the spirit fits. The main group is never touched.
-- Returns the names turned off.
function handlers.fit_spirit(cmd)
	local list = build.skillsTab.socketGroupList
	local function left()
		build.buildFlag = true
		frame()
		return build.calcsTab.mainOutput.SpiritUnreserved or 0
	end
	local off = {}
	local mainG = list[build.mainSocketGroup]
	if left() < 0 and mainG and isCopies(mainG) then fitCopies(build.mainSocketGroup, true) end
	if left() >= 0 then return { off = off } end
	local order = {}
	for i = #list, 1, -1 do
		local g = list[i]
		if i ~= build.mainSocketGroup and g.enabled ~= false and g.source then table.insert(order, i) end
	end
	for i = #list, 1, -1 do
		local g = list[i]
		if i ~= build.mainSocketGroup and g.enabled ~= false and not g.source then table.insert(order, i) end
	end
	local before = left()
	for _, i in ipairs(order) do
		local g = list[i]
		g.enabled = false
		local now = left()
		if now > before then
			local gem = g.gemList[1]
			local name = (gem and (gem.nameSpec ~= "" and gem.nameSpec or gem.skillId)) or g.label or "?"
			-- A copy an item grants (The Coming Calamity's heralds): say so, or "Herald of Thunder is turned off" reads
			-- as the player's own socketed herald, which stays on (12-13, Kyle's /Phaph/).
			local item = type(g.source) == "string" and g.source:match("^Item:%d+:([^,]+)")
			table.insert(off, item and (name .. " granted by " .. item) or name)
			before = now
			if now >= 0 then break end
		else
			g.enabled = true   -- reserved no spirit: leave it on
		end
	end
	left()
	return { off = off, left = before }
end

-- PoB 1.0's skill-slot limit: groups that take a skill slot (enabled, with an enabled active gem the player
-- socketed: not one granted by an item or the tree), mirroring SkillsTab:UpdateGlobalGemCountAssignments, and the
-- slots allowed (modDB SkillSlots; 0 = the PoB has no such rule).
function handlers.skill_slots(cmd)
	local env = build.calcsTab.mainEnv
	local allowed = env and env.modDB:Sum("BASE", nil, "SkillSlots") or 0
	local counted = {}
	for i, g in ipairs(build.skillsTab.socketGroupList) do
		local count = false
		if g.enabled then   -- same test, gem by gem, as SkillsTab:UpdateGlobalGemCountAssignments
			for _, gem in ipairs(g.gemList or {}) do
				if gem.enabled and not count then
					local ge = gem.grantedEffect or gem.gemData and gem.gemData.grantedEffect
					if not (ge and ge.support) then
						count = not (gem.fromItem or gem.fromTree or ge and (ge.fromItem or ge.fromTree))
					end
				end
			end
		end
		if count then table.insert(counted, { group = i, gems = (function()
			local names = {}
			for _, gem in ipairs(g.gemList or {}) do table.insert(names, gem.nameSpec) end
			return names
		end)() }) end
	end
	return { allowed = allowed, used = #counted, groups = counted }
end

function handlers.set_group_enabled(cmd)
	local g = build.skillsTab.socketGroupList[cmd.group]
	if not g then error("no group " .. tostring(cmd.group)) end
	g.enabled = cmd.enabled and true or false
	build.buildFlag = true
	frame()
	return {}
end

function handlers.remove_skill(cmd)
	table.remove(build.skillsTab.socketGroupList, cmd.group)
	build.mainSocketGroup = math.min(build.mainSocketGroup, math.max(1, #build.skillsTab.socketGroupList))
	build.buildFlag = true
	frame()
	return {}
end

-- Put a skill group on weapon set 1 or 2 (PoE 2 weapon swap).
function handlers.set_weapon_set(cmd)
	local g = build.skillsTab.socketGroupList[cmd.group]
	if not g then error("no group " .. tostring(cmd.group)) end
	g.set1 = cmd.set == 1
	g.set2 = cmd.set == 2
	build.buildFlag = true
	frame()
	return {}
end

-- Turn Full DPS on: the main skill plus everything that works alongside it.
function handlers.full_dps_all(cmd)
	local seen = {}   -- the same herald from a gem and from an item works once
	for i, g in ipairs(build.skillsTab.socketGroupList) do
		local first = g.displaySkillList and g.displaySkillList[1]
		local ge = first and first.activeEffect and first.activeEffect.grantedEffect
		local name = ge and not first.minion and not (first.skillTypes and first.skillTypes[SkillType.SummonsTotem]) and ge.name
		local on = g.enabled ~= false and (i == build.mainSocketGroup or (worksAlongside(g) and not (name and seen[name])))
		g.includeInFullDPS = on
		if on and name then seen[name] = true end
	end
	build.buildFlag = true
	frame()
	return { groups = #build.skillsTab.socketGroupList }
end

-- What the Full DPS total is made of, biggest first: PoB's own list (each skill x its count, the best of each ailment).
-- Empty when Full DPS isn't on (the main skill alone).
function handlers.dps_sources(cmd)
	build.buildFlag = true
	frame()
	local out = build.calcsTab.mainOutput
	local list = {}
	-- A usage limit (afterFrame) takes its cut out of the total, not out of PoB's list: take it off the main skill.
	local f = out.UsageLimit and out.UncappedSpeed and out.UncappedSpeed > 0 and out.UsageLimit / out.UncappedSpeed or 1
	local main = mainSkillName()
	for _, s in ipairs((out.FullDPS or 0) > 0 and out.SkillDPS or {}) do
		local total = (s.dps or 0) * (s.count or 1)
		if s.name == main then total = total * f end
		if total > 0 then
			table.insert(list, { name = s.name, dps = total, count = s.count or 1, trigger = s.trigger, source = s.source })
		end
	end
	table.sort(list, function(a, b) return a.dps > b.dps end)
	return { total = out.FullDPS or 0, sources = list }
end

-- Rotation (task 83, 2026-12-11): pressed skills share the player's time. PoB caps a skill's use rate (Speed) by its
-- cooldown or our usage limit and keeps the uncapped rate as CastRate, so a skill used whenever it is ready takes
-- share = Speed / CastRate of the time (Frost Bomb: 0.167 / 2.66 = 6.3%) and deals its own DPS at that rate. A filler
-- (no cooldown, share 1) fills what is left. Greedy: cooldown skills by damage per second of time spent on them
-- (dps / share), each kept only while that beats the filler's DPS. Not modelled: one skill's debuff or buff raising
-- another (set-up + payoff), weapon-swap time for a set-2 skill, a skill's DoT outliving the time spent on it (it is
-- scaled with the share like the hit). Skills that work alongside (minions, totems, persistent, triggered) are not
-- pressed and are left out: add Full DPS's alongside part on top. cmd.groups: group indexes (default: every enabled
-- pressed group). The main skill is put back afterwards.
function handlers.rotation(cmd)
	local list, main = build.skillsTab.socketGroupList, build.mainSocketGroup
	local idx = cmd.groups
	if not idx then
		idx = {}
		for i, g in ipairs(list) do
			local first = g.displaySkillList and g.displaySkillList[1]
			if g.enabled ~= false and first and not worksAlongside(g) then table.insert(idx, i) end
		end
	end
	local skills = {}
	for _, i in ipairs(idx) do
		if list[i] then
			build.mainSocketGroup = i
			build.buildFlag = true
			frame()
			local o = build.calcsTab.mainOutput
			local dps = math.max(o.CombinedDPS or 0, (o.TotalDPS or 0) + (o.TotalDotDPS or 0))
			local rate, uncapped = o.Speed or 0, o.CastRate or o.Speed or 0
			local share = (uncapped > 0 and rate > 0) and math.min(rate / uncapped, 1) or 1
			if dps > 0 then
				table.insert(skills, { group = i, name = mainSkillName(), dps = dps, share = share, cooldown = o.Cooldown,
					speed = rate, cast_rate = uncapped, density = dps / share })
			end
		end
	end
	build.mainSocketGroup = main
	build.buildFlag = true
	frame()
	local filler
	for _, s in ipairs(skills) do
		if s.share >= 0.999 and (not filler or s.dps > filler.dps) then filler = s end
	end
	local timed = {}
	for _, s in ipairs(skills) do if s.share < 0.999 then table.insert(timed, s) end end
	table.sort(timed, function(a, b) return a.density > b.density end)
	local left, total, used = 1, 0, {}
	local floor = filler and filler.dps or 0
	for _, s in ipairs(timed) do
		if s.density > floor and left > 0 then
			local part = math.min(s.share, left)
			total = total + s.density * part
			left = left - part
			table.insert(used, { name = s.name, group = s.group, share = part, dps = s.density * part })
		end
	end
	if filler then
		total = total + filler.dps * left
		table.insert(used, { name = filler.name, group = filler.group, share = left, dps = filler.dps * left, filler = true })
	end
	return { skills = skills, rotation = used, total = total, filler = filler and filler.name or nil,
		filler_dps = filler and filler.dps or 0, gain = (floor > 0) and total / floor or nil }
end

-- Mark a group to count toward PoB's Full DPS (the sum over several skills, e.g. minions + buffs).
function handlers.set_full_dps(cmd)
	local g = build.skillsTab.socketGroupList[cmd.group]
	if not g then error("no group " .. tostring(cmd.group)) end
	g.includeInFullDPS = cmd.include ~= false
	build.buildFlag = true
	frame()
	return {}
end

-- For minion skills with a limit above one (e.g. zombies), set the gem count to the limit so
-- Full DPS counts every minion, not just one. Returns {group = count}.
function handlers.sync_minion_counts(cmd)
	local main = build.mainSocketGroup
	local counts = {}
	for i, g in ipairs(build.skillsTab.socketGroupList) do
		local gem1 = g.gemList[1]   -- (skills granted by an item have no gemData)
		local ge = gem1 and (gem1.grantedEffect or (gem1.gemData and gem1.gemData.grantedEffect))
		-- Unless `all` is asked for (Breaker minion-limit scans): temporary minions (Unearth's Bone Constructs from corpses, Wardbound Minions from Runic
		-- Ward) aren't all out at once, and a boss leaves no corpses: only persistent minions count at their limit.
		-- The default, so no caller can forget it (use_full_dps and the spirit search did until 2026-11-24.6).
		local skip = not cmd.all and not (ge and ge.skillTypes and ge.skillTypes[SkillType.Persistent])
		if g.includeInFullDPS and g.enabled ~= false and not skip then
			build.mainSocketGroup = i
			build.buildFlag = true
			frame()
			local limit = build.calcsTab.mainOutput.ActiveMinionLimit
			local active = g.gemList[1]
			-- also lowers a count back down (e.g. a one-minion skill after a Breaker test raised its limit)
			if active and (limit or 0) <= 0 and isCopies(g) then
				counts[tostring(i)] = fitCopies(i, i == main)
			elseif active and limit and limit > 0 and active.count ~= limit and (limit > 1 or (active.count or 1) > limit) then
				active.count = limit
				counts[tostring(i)] = limit
			end
		end
	end
	build.mainSocketGroup = main
	build.buildFlag = true
	frame()
	return { counts = counts }
end

-- How many minions Full DPS counts (gem counts of minion groups in Full DPS), and every minion limit stat PoB's
-- skills use (ActiveSkeletonLimit, WolfLimit, ...), so the Breaker can raise them all with raw mods.
local minionLimitStats
function handlers.minion_count(cmd)
	if not minionLimitStats then
		local seen = {}
		minionLimitStats = {}
		for _, gem in pairs(data.gems) do
			local ge = gem.grantedEffect
			for _, id in ipairs(ge and ge.minionList or {}) do
				local m = data.minions[id]
				if m and m.limit and not seen[m.limit] then seen[m.limit] = true; table.insert(minionLimitStats, m.limit) end
			end
		end
		for name in pairs({ ActiveSkeletonLimit = 1, ActiveZombieLimit = 1, ActiveRagingSpiritLimit = 1, ActiveSpectreLimit = 1 }) do
			if not seen[name] then table.insert(minionLimitStats, name) end
		end
		table.sort(minionLimitStats)
	end
	local total = 0
	for _, g in ipairs(build.skillsTab.socketGroupList) do
		if g.includeInFullDPS and g.enabled ~= false then
			for _, s in ipairs(g.displaySkillList or {}) do
				if s.minion then total = total + ((g.gemList[1] and g.gemList[1].count) or 1); break end
			end
		end
	end
	return { count = total, limits = minionLimitStats }
end

-- Support gems PoB's own rules allow on a group's active skill (skill type requirements and
-- exclusions), without running any calculation. Used to skip supports that cannot apply.
function handlers.compatible_supports(cmd)
	local g = build.skillsTab.socketGroupList[cmd.group]
	if not g then error("no group " .. tostring(cmd.group)) end
	local active = g.displaySkillList and g.displaySkillList[g.mainActiveSkill or 1]
	if not active then return { supports = {} } end
	local names, seen = {}, {}
	for _, gem in pairs(data.gems) do
		local ge = gem.grantedEffect
		if ge and ge.support and not seen[gem.name] and calcLib.canGrantedEffectSupportActiveSkill(ge, active) then
			seen[gem.name] = true
			table.insert(names, gem.name)
		end
	end
	table.sort(names)
	return { supports = names }
end

-- Supports made for a skill, most specific first. For skills PoB can't score (buffs, remnants, defensive skills), the
-- best supports are the ones built for that kind of skill: a support that needs a rare skill type (GeneratesRemnants,
-- Herald, Cooldown) is made for it, while one that only needs Damage or Spell is generic. Rarity of a type = how few
-- active skills have it. Returns { name, specific (0..1), family, tier } for every compatible support.
local typeRarity
local function skillTypeRarity()
	if typeRarity then return typeRarity end
	local count, total = {}, 0
	for _, gem in pairs(data.gems) do
		local ge = gem.grantedEffect
		if ge and not ge.support and ge.skillTypes then
			total = total + 1
			for t in pairs(ge.skillTypes) do count[t] = (count[t] or 0) + 1 end
		end
	end
	typeRarity = {}
	for t, n in pairs(count) do typeRarity[t] = 1 - n / math.max(total, 1) end
	return typeRarity
end

function handlers.fitting_supports(cmd)
	local g = build.skillsTab.socketGroupList[cmd.group]
	if not g then error("no group " .. tostring(cmd.group)) end
	local active = g.displaySkillList and g.displaySkillList[g.mainActiveSkill or 1]
	if not active then return { supports = {} } end
	local rarity, out, seen = skillTypeRarity(), {}, {}
	local types = active.skillTypes or {}
	for _, gem in pairs(data.gems) do
		local ge = gem.grantedEffect
		if ge and ge.support and not seen[gem.name] and calcLib.canGrantedEffectSupportActiveSkill(ge, active) then
			seen[gem.name] = true
			local specific = 0
			for _, t in ipairs(ge.requireSkillTypes or {}) do
				if type(t) == "number" and types[t] then specific = math.max(specific, rarity[t] or 0) end
			end
			table.insert(out, { name = gem.name, specific = specific, family = gem.gemFamily, tier = gem.Tier or 0 })
		end
	end
	table.sort(out, function(a, b)
		if a.specific ~= b.specific then return a.specific > b.specific end
		if a.tier ~= b.tier then return a.tier > b.tier end
		return a.name < b.name
	end)
	return { supports = out }
end

-- Stages of the main skill (PoB's "Stages" box on the skill, default 1). count = nil reads only. Returns whether the
-- skill has stages (multiStage) and its maximum, so a caller can pick a stage count it can justify.
function handlers.set_stages(cmd)
	local g = build.skillsTab.socketGroupList[cmd.group or build.mainSocketGroup]
	if not g then error("no socket group " .. tostring(cmd.group)) end
	local gem = g.gemList[cmd.gem or 1]
	if cmd.count then gem.skillStageCount = cmd.count; gem.skillStageCountCalcs = cmd.count end
	build.buildFlag = true
	frame()
	local skill = build.calcsTab.mainEnv and build.calcsTab.mainEnv.player.mainSkill
	local max = 0
	if skill then
		local name = skill.activeEffect.grantedEffect.name:gsub("%s+", "")
		max = skill.skillModList:Sum("BASE", skill.skillCfg, "Multiplier:" .. name .. "MaxStages")
	end
	return { multi_stage = max > 0, max = max, count = gem.skillStageCount or 1, skill = skill and skill.activeEffect.grantedEffect.name }
end

-- Stat set ("part") of a group's main skill (PoB's dropdown, e.g. Comet's "Fire-Infused"). part = nil reads only.
-- Returns the part labels so callers can find an infused part.
function handlers.set_part(cmd)
	local g = build.skillsTab.socketGroupList[cmd.group or build.mainSocketGroup]
	if not g then error("no socket group " .. tostring(cmd.group)) end
	local gem = g.gemList[cmd.gem or 1]
	local ge = gem.gemData and gem.gemData.grantedEffect
	-- Crossbow ammo gems ("Load Shockburst Shards"): the gem's own effect is the loading, the bolts (and their parts)
	-- are the additional effect PoB scores as the main skill: set the part there (2026-12-14).
	if ge and ge.skillTypes and ge.skillTypes[SkillType.CrossbowAmmoSkill] then
		local active = g.displaySkillList and g.displaySkillList[g.mainActiveSkill or 1]
		local ae = active and active.activeEffect
		if ae and ae.srcInstance == gem and ae.grantedEffect then ge = ae.grantedEffect end
	end
	-- PoE 2 PoB: a skill's parts are stat sets, picked per granted effect (gem.statSet[id] / statSetCalcs[id])
	if cmd.part and ge then
		gem.statSet = gem.statSet or {}; gem.statSetCalcs = gem.statSetCalcs or {}
		gem.statSet[ge.id] = cmd.part; gem.statSetCalcs[ge.id] = cmd.part
	end
	build.buildFlag = true
	frame()
	local labels, noHit = {}, {}
	for i, set in ipairs(ge and ge.statSets or {}) do
		labels[i] = set.label
		noHit[i] = false
		-- The game's own mark: this part deals no hit (PoB shows the skill's hit for it anyway).
		for _, st in ipairs(set.stats or {}) do if st == "display_statset_no_hit_damage" then noHit[i] = true end end
	end
	-- Limits a part's rate (task 67): Earthquake's "base_number_of_earthquakes_allowed" (Jagged Ground patches at
	-- once). PoB doesn't model it, so its Aftershock reads as landing on every slam. Read at the gem's effective level
	-- (+levels included) from its stat set, plus its quality stat.
	local limit
	local active = g.displaySkillList and g.displaySkillList[g.mainActiveSkill or 1]
	local lvl = active and active.activeEffect and active.activeEffect.level or gem.level or 1
	for _, set in ipairs(ge and ge.statSets or {}) do
		for idx, st in ipairs(set.stats or {}) do
			if st == "base_number_of_earthquakes_allowed" and set.levels then
				local row = set.levels[math.min(lvl, #set.levels)]
				if row and row[idx] then limit = row[idx] end
			end
		end
		if limit then break end
	end
	if limit and ge.qualityStats then
		for _, q in ipairs(ge.qualityStats) do
			if q[1] == "base_number_of_earthquakes_allowed" then limit = limit + math.floor((gem.quality or 0) * q[2]) end
		end
	end
	return { part = (ge and gem.statSet and gem.statSet[ge.id]) or 1, parts = labels, no_hit = noHit,
		limit = limit, level = lvl }
end

-- Patch-notes mode (task 31): change a gem's numbers in PoB's loaded data, as a patch would. cmd.skill = gem name
-- (or cmd.id = PoB's skill id, for a triggered part like a support's wave); level = {field = value}; require_types;
-- constant = {stat = value} (stat sets' constantStats), scale = {stat = factor} (that stat's per-level values),
-- base_multiplier = factor (each level's damage multiplier), set = only this stat set (default all). The change
-- lasts until patch_reset. Returns what was changed.
local patched = {}
local function findSkill(name)
	for id, ge in pairs(data.skills) do
		if ge.name == name and not ge.hidden and not id:find("^Support") then return id, ge end
	end
	for id, ge in pairs(data.skills) do if ge.name == name then return id, ge end end
	return nil
end
local function remember(t, k)
	for _, r in ipairs(patched) do if r.t == t and r.k == k then return end end
	table.insert(patched, { t = t, k = k, v = t[k] })
end
function handlers.patch_gem(cmd)
	local id, ge
	if cmd.id then id, ge = cmd.id, data.skills[cmd.id] else id, ge = findSkill(cmd.skill) end
	if not ge then error("no gem called " .. tostring(cmd.skill or cmd.id)) end
	local done = {}
	-- level = {field = value}: every gem level's field (critChance, cooldown, storedUses...) set to value
	-- (a stat set's per-level stat by that name is set too: "3 seconds at all gem levels"; with set, only that set's)
	-- shift = {field or stat = delta}: added at every level ("now Chains 3 times at level 1 (previously 2) ... 5 at 20
	-- (previously 4)")
	local function eachLevelValue(key, fn)
		local n = 0
		for si, set in ipairs(ge.statSets or {}) do
			if not cmd.set or cmd.set == si or cmd.set == set.label then
				for i, name in ipairs(set.stats or {}) do
					if name == key then
						for _, lv in pairs(set.levels or {}) do
							if type(lv[i]) == "number" then remember(lv, i); lv[i] = fn(lv[i]); n = n + 1 end
						end
					end
				end
			end
		end
		return n
	end
	for field, v in pairs(cmd.level or {}) do
		local onGem = false
		for _, lv in pairs(ge.levels or {}) do if lv[field] ~= nil then onGem = true end end
		if onGem or eachLevelValue(field, function() return v end) == 0 then
			for _, lv in pairs(ge.levels or {}) do remember(lv, field); lv[field] = v end
		end
		table.insert(done, field .. "=" .. tostring(v) .. " at every level")
	end
	for key, d in pairs(cmd.shift or {}) do
		local n = eachLevelValue(key, function(x) return x + d end)
		for _, lv in pairs(ge.levels or {}) do
			if type(lv[key]) == "number" then remember(lv, key); lv[key] = lv[key] + d; n = n + 1 end
		end
		if n == 0 then error("shift: " .. key .. " not found on " .. id) end
		table.insert(done, key .. string.format(" %+g at every level", d))
	end
	-- require_types = {"Damage", ...}: a support's requireSkillTypes replaced (what it may support)
	if cmd.require_types then
		remember(ge, "requireSkillTypes")
		local t = {}
		for _, name in ipairs(cmd.require_types) do
			if not SkillType[name] then error("no skill type " .. name) end
			table.insert(t, SkillType[name])
		end
		ge.requireSkillTypes = t
		table.insert(done, "supports: " .. table.concat(cmd.require_types, " / "))
	end
	for si, set in ipairs(ge.statSets or {}) do
		if not cmd.set or cmd.set == si or cmd.set == set.label then
			for _, cs in ipairs(set.constantStats or {}) do
				local v = cmd.constant and cmd.constant[cs[1]]
				if v ~= nil then remember(cs, 2); cs[2] = v; table.insert(done, cs[1] .. "=" .. v) end
				-- rename = {old stat = new stat}: "now applies to all damage", not only attacks
				local new = cmd.rename and cmd.rename[cs[1]]
				if new then remember(cs, 1); table.insert(done, cs[1] .. " -> " .. new); cs[1] = new end
			end
			-- remove = {stat, ...}; add = {stat = value} (a new constant stat; PoB must map it: SkillStatMap)
			if cmd.remove or cmd.add then
				remember(set, "constantStats")
				local kept = {}
				for _, cs in ipairs(set.constantStats or {}) do
					local drop = false
					for _, r in ipairs(cmd.remove or {}) do if cs[1] == r then drop = true end end
					if drop then table.insert(done, "- " .. cs[1]) else table.insert(kept, { cs[1], cs[2] }) end
				end
				for stat, v in pairs(cmd.add or {}) do
					table.insert(kept, { stat, v })
					table.insert(done, "+ " .. stat .. " " .. v .. (data.skillStatMap[stat] and "" or " (PoB has no mapping: no effect)"))
				end
				set.constantStats = kept
			end
			for stat, f in pairs(cmd.scale or {}) do
				local idx
				for i, name in ipairs(set.stats or {}) do if name == stat then idx = i end end
				if idx then
					for _, lv in pairs(set.levels or {}) do
						if type(lv[idx]) == "number" then remember(lv, idx); lv[idx] = lv[idx] * f end
					end
					table.insert(done, stat .. " x" .. f)
				end
			end
		end
	end
	-- base_multiplier: the damage multiplier scaled. No set: the gem's and every stat set's own ("deals 10% more
	-- damage"); with set (index or label, e.g. "Aftershock"): only that set's own, or the gem's if it has none.
	if cmd.base_multiplier then
		local own = false
		for si, set in ipairs(ge.statSets or {}) do
			if not cmd.set or cmd.set == si or cmd.set == set.label then
				for _, lv in pairs(set.levels or {}) do
					if lv.baseMultiplier then own = true; remember(lv, "baseMultiplier"); lv.baseMultiplier = lv.baseMultiplier * cmd.base_multiplier end
				end
			end
		end
		if not cmd.set or not own then
			for _, lv in pairs(ge.levels or {}) do
				if lv.baseMultiplier then remember(lv, "baseMultiplier"); lv.baseMultiplier = lv.baseMultiplier * cmd.base_multiplier end
			end
		end
		table.insert(done, "baseMultiplier x" .. cmd.base_multiplier .. (cmd.set and (" (" .. cmd.set .. ")") or ""))
	end
	-- rescale = {key = {lvA, newA, lvB, newB}}: patch notes' "now X-Y at gem levels A-B". The ratio new / old is taken
	-- at levels A and B, interpolated linearly by level between them (held outside), and applied at every level, so
	-- the game's curve keeps its shape. key: a gem level field (cooldown, critChance, attackSpeedMultiplier,
	-- baseMultiplier) or a stat set's per-level stat by name; with set, baseMultiplier is that set's own.
	local function ratioAt(r, ra, rb, lvl)
		if lvl <= r[1] then return ra elseif lvl >= r[3] then return rb end
		return ra + (rb - ra) * (lvl - r[1]) / (r[3] - r[1])
	end
	for key, r in pairs(cmd.rescale or {}) do
		local hit = false
		local function apply(levels, get, put)
			local a, b = levels[r[1]] and get(levels[r[1]]), levels[r[3]] and get(levels[r[3]])
			if not (a and b) or a == 0 or b == 0 then return end
			local ra, rb = r[2] / a, r[4] / b
			for lvl, lv in pairs(levels) do
				local v = get(lv)
				if type(v) == "number" then put(lv, v * ratioAt(r, ra, rb, lvl)) end
			end
			hit = true
			table.insert(done, key .. string.format(" x%.3f..x%.3f (levels %d-%d)", ra, rb, r[1], r[3]))
		end
		for si, set in ipairs(ge.statSets or {}) do
			if not cmd.set or cmd.set == si or cmd.set == set.label then
				if key == "baseMultiplier" then
					apply(set.levels or {}, function(lv) return lv.baseMultiplier end,
						function(lv, v) remember(lv, "baseMultiplier"); lv.baseMultiplier = v end)
				else
					for i, name in ipairs(set.stats or {}) do
						if name == key then
							apply(set.levels or {}, function(lv) return lv[i] end, function(lv, v) remember(lv, i); lv[i] = v end)
						end
					end
				end
			end
		end
		if not hit then
			apply(ge.levels or {}, function(lv) return lv[key] end, function(lv, v) remember(lv, key); lv[key] = v end)
		end
		if not hit then error("rescale: " .. key .. " not found on " .. id) end
	end
	build.buildFlag = true
	frame()
	return { skill = id, changed = done }
end
-- Patch-notes mode: change a unique's text, as a patch would. cmd.name = unique name; replace = {{old line, new
-- line}, ...} (new = "" removes the line), add = {line, ...}. Items built from it afterwards use the new text.
function handlers.patch_unique(cmd)
	local done = {}
	for _, item in pairs(main.uniqueDB.list) do
		if item.name == cmd.name or item.name:sub(1, #cmd.name + 2) == cmd.name .. ", " then   -- "Name, Base"
			remember(item, "raw")
			local raw = item.raw
			for _, pair in ipairs(cmd.replace or {}) do
				local i, j = raw:find(pair[1], 1, true)
				if i then
					raw = raw:sub(1, i - 1) .. pair[2] .. raw:sub(j + 1)
					table.insert(done, pair[1] .. " -> " .. pair[2])
				end
			end
			for _, line in ipairs(cmd.add or {}) do
				-- A line the game already has (the patch is already in PoB) must not count twice.
				if (raw:lower() .. "\n"):gsub("{[^}]*}", ""):find("\n" .. line:lower() .. "\n", 1, true) then
					table.insert(done, "already there: " .. line)
				else
					raw = raw .. "\n" .. line; table.insert(done, "+ " .. line)
				end
			end
			item.raw = raw:gsub("\n\n+", "\n")
		end
	end
	if #done == 0 then error("nothing changed on " .. tostring(cmd.name)) end
	return { name = cmd.name, changed = done }
end

-- Patch-notes practice: the fields a changes file can touch, per gem (by name or PoB id), to compare a patched old
-- PoB with the real new one (tools/patch_check.py).
function handlers.gem_dump(cmd)
	local out = {}
	local typeName = {}
	for k, v in pairs(SkillType) do typeName[v] = k end
	for _, key in ipairs(cmd.keys or {}) do
		local id, ge = data.skills[key] and key or nil, data.skills[key]
		if not ge then id, ge = findSkill(key) end
		if ge then
			local req = {}
			for _, t in ipairs(ge.requireSkillTypes or {}) do table.insert(req, typeName[t] or tostring(t)) end
			table.sort(req)
			local sets = {}
			for si, set in ipairs(ge.statSets or {}) do
				local cs = {}
				for _, c in ipairs(set.constantStats or {}) do cs[c[1]] = c[2] end
				sets[si] = cs
			end
			local l1, l20 = ge.levels and ge.levels[1] or {}, ge.levels and ge.levels[20] or {}
			-- per stat set: label, own damage multiplier and per-level stats at levels 1 and 20 (for rescale)
			local per = {}
			for si, set in ipairs(ge.statSets or {}) do
				local lv = {}
				for _, L in ipairs({ 1, 20 }) do
					local row = set.levels and set.levels[L] or {}
					local st = { baseMultiplier = row.baseMultiplier }
					for i, name in ipairs(set.stats or {}) do if type(row[i]) == "number" then st[name] = row[i] end end
					lv[tostring(L)] = st
				end
				per[si] = { label = set.label, levels = lv }
			end
			out[key] = { id = id, require = req, constant = sets, sets = per,
				crit = { l1.critChance, l20.critChance }, cooldown = { l1.cooldown, l20.cooldown },
				attack_speed = { l1.attackSpeedMultiplier, l20.attackSpeedMultiplier },
				base_multiplier = { l1.baseMultiplier, l20.baseMultiplier } }
		end
	end
	return { gems = out }
end

-- Patch-notes mode: change a base item's numbers (data.itemBases), as a patch would: cmd.name = base name; armour =
-- {Armour = 725, EnergyShield = 206, Ward = 130, Evasion = ...}; weapon = {PhysicalMin = .., PhysicalMax = ..,
-- CritChanceBase = .., AttackRateBase = ..}; req = {str = .., level = ..}. Items built afterwards use the new numbers.
-- Undone by patch_reset.
function handlers.patch_base(cmd)
	local b = itemBaseByName(cmd.name)
	if not b then error("no base item called " .. tostring(cmd.name)) end
	local done = {}
	for _, part in ipairs({ "armour", "weapon", "req", "flask", "charm" }) do
		for k, v in pairs(cmd[part] or {}) do
			b[part] = b[part] or {}
			remember(b[part], k)
			table.insert(done, part .. "." .. k .. ": " .. tostring(b[part][k]) .. " -> " .. tostring(v))
			b[part][k] = v
		end
	end
	if #done == 0 then error("nothing changed on " .. cmd.name) end
	build.buildFlag = true
	frame()
	return { name = cmd.name, changed = done }
end

-- Patch-notes mode: a game constant PoB reads at calc time (data.misc), e.g. {BleedPercentBase = 0.30} for "Bleeding
-- deals 30% of the hit per second (previously 15%)". Only existing keys; undone by patch_reset.
function handlers.patch_misc(cmd)
	local done = {}
	for k, v in pairs(cmd.values or {}) do
		if data.misc[k] == nil then error("no game constant called " .. tostring(k)) end
		if data.misc[k] ~= v then
			remember(data.misc, k)
			table.insert(done, k .. ": " .. tostring(data.misc[k]) .. " -> " .. tostring(v))
			data.misc[k] = v
		end
	end
	if #done == 0 then error("nothing changed in the game constants") end
	build.buildFlag = true
	frame()
	return { changed = done }
end

-- Patch-notes mode: reword a passive node (notable, keystone, ascendancy passive) by name: replace = {{old, new}}
-- (whole line or part of it), add = {line}. The node is parsed again as PoB does on load. Undone by patch_reset.
local patchedNodes = {}
-- PoB's spec nodes inherit sd from the tree's node (metatable): edit only nodes that own their lines, then re-parse
-- every node with that name so the build's copies pick it up (both on patch and on reset).
local function reparseNamed(name)
	for _, list in ipairs({ build.spec.tree.nodes, build.spec.nodes }) do
		for _, node in pairs(list) do if node.dn == name then build.spec.tree:ProcessStats(node) end end
	end
end
function handlers.patch_node(cmd)
	local done = {}
	for _, list in ipairs({ build.spec.tree.nodes, build.spec.nodes }) do
		for _, node in pairs(list) do
			if node.dn == cmd.name and rawget(node, "sd") then
				table.insert(patchedNodes, { node = node, sd = { unpack(node.sd) } })
				local sd = {}
				for _, line in ipairs(node.sd) do
					for _, pair in ipairs(cmd.replace or {}) do
						local i, j = line:find(pair[1], 1, true)
						if i then line = line:sub(1, i - 1) .. pair[2] .. line:sub(j + 1); table.insert(done, pair[1] .. " -> " .. pair[2]) end
					end
					if line ~= "" then table.insert(sd, line) end
				end
				for _, line in ipairs(cmd.add or {}) do
					local there = false
					for _, old in ipairs(sd) do if old:lower() == line:lower() then there = true end end
					if there then table.insert(done, "already there: " .. line)
					else table.insert(sd, line); table.insert(done, "+ " .. line) end
				end
				rawset(node, "sd", sd)
			end
		end
	end
	if #done == 0 then error("nothing changed on passive " .. tostring(cmd.name)) end
	reparseNamed(cmd.name)
	build.buildFlag = true
	frame()
	return { name = cmd.name, changed = done }
end

-- Debug for patch-notes mode: a node's lines and parsed mods (tree node and the keystone table's entry).
function handlers.node_debug(cmd)
	local out = {}
	local function dump(node, where)
		local mods = {}
		for _, m in ipairs(node.modList or {}) do table.insert(mods, m.name .. " " .. tostring(m.type) .. " " .. tostring(type(m.value) == "table" and "{}" or m.value)) end
		table.insert(out, { where = where, sd = node.sd, mods = mods, raw_sd = rawget(node, "sd") ~= nil })
	end
	for id, node in pairs(build.spec.tree.nodes) do if node.dn == cmd.name then dump(node, "tree " .. id) end end
	local k = build.spec.tree.keystoneMap[cmd.name]
	if k then dump(k, "keystoneMap") end
	return { nodes = out }
end

-- How much of each ascendancy's passive text PoB can calculate (task 81, 2026-12-11: PoB dev had the 1.0 tree before
-- its stat parser knew the new lines). Per ascendancy: lines, lines PoB parses fully, and the unparsed lines.
function handlers.asc_parse(cmd)
	local out = {}
	for _, node in pairs(build.spec.tree.nodes) do
		local a = node.ascendancyName
		if a and (not cmd.names or cmd.names[a]) and node.type ~= "AscendClassStart" then
			local r = out[a] or { lines = 0, parsed = 0, unparsed = {} }
			out[a] = r
			for i, line in ipairs(node.sd or {}) do
				r.lines = r.lines + 1
				local m = node.mods and node.mods[i]
				if m and m.list and #m.list > 0 and not m.extra then r.parsed = r.parsed + 1
				else table.insert(r.unparsed, (node.dn or "?") .. ": " .. line) end
			end
		end
	end
	return { ascendancies = out }
end

-- Provisional 1.0 gems (data/reveal_1_0/gems.json, Kyle 2026-12-05): a new gem cloned from an existing one (its level
-- curve, effectiveness and gem record), with the revealed tooltip's numbers. Only in this process's memory: PoB's
-- files are untouched and a new process starts without them. pob.py sends these only when REVEAL_GEMS=1.
-- cmd: name, template, level + mult (tooltip "Attack Damage" at that gem level: PoB's baseMultiplier), speed (% of
-- base), types (SkillType names), weapons, tags, req {str,dex,int}, tier, flags, constant {{stat, v}}, stats {..}
function handlers.reveal_gem(cmd)
	local tid, t = findSkill(cmd.template)
	if not t then error("no template gem " .. tostring(cmd.template)) end
	local id = "Reveal" .. cmd.name:gsub("[^%w]", "") .. "Player"
	if data.skills[id] then error("already added: " .. cmd.name) end
	-- PoB's own gem of that name (PoB 1.0 data) always wins: the provisional one steps aside.
	local realId = findSkill(cmd.name)
	if realId then return { skipped = "PoB has its own " .. cmd.name .. " (" .. realId .. ")" } end
	local tset = t.statSets and t.statSets[1]
	if not tset then error("template has no stat set: " .. tid) end
	local function mult(lv) return (t.levels[lv] and t.levels[lv].baseMultiplier) or 1 end
	local k = cmd.mult / mult(cmd.level)
	local levels = {}
	for lv, tl in pairs(t.levels) do
		levels[lv] = { baseMultiplier = mult(lv) * k, attackSpeedMultiplier = (cmd.speed or 100) - 100,
			levelRequirement = tl.levelRequirement, cost = copyTable(tl.cost or {}) }
	end
	local skillTypes = {}
	for _, n in ipairs(cmd.types or {}) do
		if not SkillType[n] then error("no skill type " .. n) end
		skillTypes[SkillType[n]] = true
	end
	local weaponTypes = {}
	for _, w in ipairs(cmd.weapons or {}) do weaponTypes[w] = true end
	local constant = {}
	for _, cs in ipairs(cmd.constant or {}) do table.insert(constant, { cs[1], cs[2] }) end
	local ge = {
		name = cmd.name, baseTypeName = cmd.name, icon = t.icon, color = t.color,
		description = "Provisional 1.0 gem (pre-launch tooltip, " .. tostring(cmd.level) .. "); template " .. tid,
		skillTypes = skillTypes, weaponTypes = weaponTypes, castTime = t.castTime or 1, qualityStats = {},
		levels = levels,
		statSets = { [1] = {
			label = cmd.name, baseEffectiveness = tset.baseEffectiveness, incrementalEffectiveness = tset.incrementalEffectiveness,
			statDescriptionScope = tset.statDescriptionScope, baseFlags = cmd.flags or copyTable(tset.baseFlags or {}),
			constantStats = constant, stats = cmd.stats or {}, levels = copyTable(tset.levels),
		} },
		revealed = true,
	}
	ge.id = id
	ge.modSource = "Skill:" .. id
	for _, part in pairs({ ge, ge.statSets[1] }) do
		part.statMap = {}
		setmetatable(part.statMap, data.skillStatMapMeta)
		part.statMap._grantedEffect = ge
	end
	data.skills[id] = ge
	-- The gem record: the template's, renamed (catalog, paste import and gem lookups all go through these tables)
	local tg
	for _, g in pairs(data.gems) do if g.grantedEffectId == tid then tg = g; break end end
	if not tg then error("template has no gem record: " .. tid) end
	local g = copyTable(tg, true)
	local gid = "Metadata/Items/Gems/Reveal/" .. id
	g.name, g.baseTypeName, g.gameId, g.variantId, g.grantedEffectId = cmd.name, cmd.name, gid, id, id
	g.tags = {}
	for _, tag in ipairs(cmd.tags or {}) do g.tags[tag] = true end
	g.tags.grants_active_skill = true
	g.tagString = table.concat(cmd.tags or {}, ", ")
	g.reqStr, g.reqDex, g.reqInt = (cmd.req or {}).str or 0, (cmd.req or {}).dex or 0, (cmd.req or {}).int or 0
	g.Tier = cmd.tier or tg.Tier
	g.additionalGrantedEffectId1 = nil
	g.id = gid
	g.grantedEffect = ge
	g.additionalGrantedEffects = {}
	g.grantedEffectList = { ge }
	data.gems[gid] = g
	data.gemForSkill[ge] = gid
	data.gemsByGameId[gid] = { [id] = g }
	data.gemForBaseName[cmd.name:lower()] = gid
	data.gemNameForModSource[ge.modSource] = cmd.name
	return { id = id, gem = gid, mult20 = levels[20] and levels[20].baseMultiplier, template_ratio = k }
end

function handlers.patch_reset(cmd)
	for i = #patched, 1, -1 do local r = patched[i]; r.t[r.k] = r.v end
	for i = #patchedNodes, 1, -1 do
		local r = patchedNodes[i]
		rawset(r.node, "sd", r.sd)
		reparseNamed(r.node.dn)
	end
	local n = #patched + #patchedNodes
	patchedNodes = {}
	patched = {}
	build.buildFlag = true
	frame()
	return { restored = n }
end

function handlers.set_main(cmd)
	setMainGroup(cmd.group)
	-- Optional: which active skill of the group is the main one (e.g. a spell socketed in a Cast on X gem).
	local g = build.skillsTab.socketGroupList[cmd.group]
	if cmd.skill and g then g.mainActiveSkill = cmd.skill; g.mainActiveSkillCalcs = cmd.skill end
	build.buildFlag = true
	frame()
	return { main_skill = mainSkillName() }
end

-- Config tab inputs, e.g. {"customMods": "...", "enemyIsBoss": "Pinnacle"}
-- PoB's "Custom Modifiers" box (one mod per line), for experiments like the Breaker's stat scans. Empty text clears it.
-- `raw` adds mods PoB has no text for, as {name, type, value} (e.g. ActiveSkeletonLimit BASE 1); they ride on the
-- config mod list, so they are rebuilt every time PoB rebuilds it, until the next set_custom_mods.
local breakerRaw, breakerNodes = {}, {}
function handlers.set_custom_mods(cmd)
	local cfg = build.configTab
	if not cfg.breakerWrapped then   -- per config tab: loading a build makes a new one
		local orig = cfg.BuildModList
		cfg.BuildModList = function(self, ...)
			local r = orig(self, ...)
			for _, m in ipairs(breakerRaw) do self.modList:NewMod(m.name, m.type or "BASE", m.value, "Breaker") end
			for _, node in ipairs(breakerNodes) do if node.modList then self.modList:AddList(node.modList) end end
			return r
		end
		cfg.breakerWrapped = true
	end
	breakerRaw = cmd.raw or {}
	-- `nodes`: passive nodes by name (keystones) whose parsed mods apply as if allocated, with their own conditions
	-- kept (text would lose them: "Storm and Plant Spells:" is a line of its own on Wildsurge Incantation).
	breakerNodes = {}
	for _, name in ipairs(cmd.nodes or {}) do
		local node = findNode(name)
		if not node then error("no passive node called " .. name) end
		table.insert(breakerNodes, node)
	end
	local set = cfg.configSets[cfg.activeConfigSetId]
	-- Older PoB versions (no list in the config set) read one text box: decided once, before we add a list ourselves
	-- (checking each time left the first text in for good and every old-patch matrix read 0, 2026-11-24).
	if cfg.breakerTextBox == nil then cfg.breakerTextBox = set.customModsList == nil end
	if cfg.breakerTextBox then
		cfg.input.customMods = cmd.text or ""
		if set.input then set.input.customMods = cmd.text or "" end
	end
	set.customModsList = { { title = "Breaker", enabled = true, text = cmd.text or "" } }
	cfg:BuildModList()
	build.buildFlag = true
	frame()
	return {}
end

function handlers.get_config(cmd)
	local out = {}
	for _, k in ipairs(cmd.keys or {}) do out[k] = build.configTab.input[k] end
	return { values = out }
end

function handlers.set_config(cmd)
	for k, v in pairs(cmd.values or {}) do
		build.configTab.input[k] = v
	end
	build.configTab:BuildModList()
	build.buildFlag = true
	frame()
	return {}
end

-- Turn on the conditional bonuses this build can actually keep up, and only those.
-- Rules (ours, written to be conservative):
--   * In combat you have always hit and used a skill recently. Mapping: you have also killed recently.
--   * An enemy ailment counts as up when the build keeps it up at least 90% of the time:
--     chance per hit x uses per second x ailment duration >= 0.9 (player or minions).
--   * Crit recently: crit chance >= 40%.
--   * Charges: only when something in the build says it gains that charge (passives, items, gems).
--   * Armour broken: the build breaks armour on hit. Exposure: a gem in the build applies it.
local AILMENT_VARS = {
	Bleed = { "conditionEnemyBleeding" }, Poison = { "conditionEnemyPoisoned" },
	Ignite = { "conditionEnemyIgnited", "conditionEnemyBurning" }, Shock = { "conditionEnemyShocked" },
	Chill = { "conditionEnemyChilled" },
}
-- Seconds an ailment lasts when PoB reports no duration (PoE 2 base durations, roughly).
local AILMENT_DEFAULT_DURATION = { Bleed = 5, Poison = 2, Ignite = 4, Shock = 4, Chill = 2 }
local MANAGED_VARS = {
	"conditionHitRecently", "conditionUsedSkillRecently", "conditionKilledRecently", "conditionCritRecently",
	"usePowerCharges", "useFrenzyCharges", "useEnduranceCharges", "conditionEnemyArmourBroken",
	"conditionEnemyFireExposure", "conditionEnemyColdExposure", "conditionEnemyLightningExposure", "conditionMoving",
}
for _, vars in pairs(AILMENT_VARS) do for _, v in ipairs(vars) do table.insert(MANAGED_VARS, v) end end

-- Share of the time an ailment is up: n = uses per second x duration hits land while one application lasts, each
-- applying it with chance c. Sure every hit (c >= 100%): up min(1, n). Otherwise up 1 - (1 - c)^n, the chance that at
-- least one of the last n hits applied it. Before 2026-12-10 this was c x n (the expected applications per duration),
-- which called a 23% shock at 0.58 casts/s and 8 s "up 100%" (really ~70%): Skyfall Infernalist got Shocked for free.
-- Hits landing per second, as PoB prices ailments (CalcOffence: HitChance x (HitSpeed or Speed) x DpsMultiplier): a
-- skill that hits several times per use (DpsMultiplier > 1) gets a chance on every hit.
local function hitRate(src)
	return math.min(src.HitChance or 100, 100) / 100 * (src.HitSpeed or src.Speed or 0) * (src.DpsMultiplier or 1)
end

local function ailmentUptime(chancePct, speed, duration)
	local c, n = math.min((chancePct or 0) / 100, 1), (speed or 0) * (duration or 0)
	if c <= 0 or n <= 0 then return 0 end
	if c >= 1 then return math.min(n, 1) end
	return 1 - (1 - c) ^ n
end

local function buildText()
	-- Everything the build "says": allocated passives, equipped item mods, gem descriptions.
	local parts = {}
	for _, node in pairs(build.spec.allocNodes) do
		for _, line in ipairs(node.sd or {}) do table.insert(parts, line) end
	end
	for _, slot in pairs(build.itemsTab.slots) do
		local item = slot.selItemId and build.itemsTab.items[slot.selItemId]
		if item and item.raw then table.insert(parts, item.raw) end
	end
	for _, group in ipairs(build.skillsTab.socketGroupList) do
		for _, gem in ipairs(group.gemList) do
			local ge = gem.gemData and gem.gemData.grantedEffect
			if ge and ge.description then table.insert(parts, ge.description) end
			if gem.nameSpec then table.insert(parts, gem.nameSpec) end
		end
	end
	return table.concat(parts, "\n"):lower()
end

-- Ailment application for the combo finder: per ailment, the main skill's chance per hit (%) and duration (s), plus
-- uses per second and hit chance. Attacks keep these on the hand that hits. Same fields auto_config reads.
function handlers.ailment_rates(cmd)
	build.buildFlag = true
	frame()
	local out = build.calcsTab.mainOutput
	local hand = (out.MainHand and out.MainHand.Speed) and out.MainHand or out
	local res = { speed = out.Speed or 0, hit_chance = out.HitChance or hand.HitChance or 100, ailments = {} }
	for _, a in ipairs({ "Shock", "Poison", "Ignite", "Chill", "Bleed" }) do
		local chance = hand[a .. "ChancePerHit"] or hand[a .. "ChanceOnHit"] or hand[a .. "Chance"]
			or out[a .. "ChancePerHit"] or out[a .. "ChanceOnHit"] or out[a .. "Chance"] or 0
		local duration = hand[a .. "Duration"] or out[a .. "Duration"] or AILMENT_DEFAULT_DURATION[a]
		res.ailments[a] = { chance = chance, duration = duration, uptime = ailmentUptime(chance, hitRate(hand.Speed and hand or out), duration),
			hits_per_sec = hitRate(hand.Speed and hand or out) }
	end
	if cmd.debug then
		res.keys = {}
		for k, v in pairs(hand) do if type(v) == "number" and (k:find("Poison") or k:find("Shock")) then res.keys[k] = v end end
	end
	return res
end

-- Is the main skill one the player fires from range (projectiles, not a melee strike that also throws one, not minions)?
local function isRangedSkill()
	local env = build.calcsTab.mainEnv
	local skill = env and env.player and env.player.mainSkill
	local t = skill and skill.skillTypes
	return t and (t[SkillType.Projectile] or t[SkillType.RangedAttack]) and not t[SkillType.Melee] and not t[SkillType.Minion] and not skill.minion or false
end

function handlers.auto_config(cmd)
	local mode = cmd.mode or "bossing"
	local input = build.configTab.input
	for _, v in ipairs(MANAGED_VARS) do input[v] = nil end
	local applied = {}
	local function set(var, why)
		if not input[var] then input[var] = true; table.insert(applied, { var = var, why = why }) end
	end
	-- Counts PoB fills in by itself unless told otherwise: Acolyte of Chayula's Purple Flames default to the full 10
	-- (ConfigOptions purpleFlameStacks defaultState 10), a 1.7x boost a build gets only by collecting them (Into the
	-- Breach). Not something a build keeps up on its own: 0 until we model it (2026-11-23, Rapid Shot Acolyte 12.0M ->
	-- 7.0M).
	input.purpleFlameStacks = 0
	-- Inexorable Critical: +X% increased crit chance per second since the last crit, up to a cap; PoB defaults the
	-- seconds to 10 (always at the cap). The counter resets on every crit, so a build that crits often barely builds
	-- it. Measured with the support's bonus off, the time between crits T = 1 / (crit chance x hits per second);
	-- seconds used = min(10, T), refined once with the raised crit chance (2026-11-23).
	input.SecondsSinceInevitableCrit = 0
	-- Distance to the enemy: PoB's own default is 2 m for everything, so a bow got Point Blank and every close range
	-- bonus in full and no accuracy falloff (task 49, 2026-11-25: saved bow / crossbow builds lose 14-28% at 4 m). Melee
	-- and minions stay at 2 m; anything that fires projectiles is played from about 4 m (an estimate).
	local rangedSkill = isRangedSkill()
	input.enemyDistance = rangedSkill and 40 or nil
	if rangedSkill then table.insert(applied, { var = "enemyDistance", value = 40, why = "projectile skill: played from about 4 m" }) end
	-- Bow and crossbow builds count as always moving (Kyle 2026-12-14: "they should be treated as always moving"; players
	-- shoot while walking). Before this every "while moving" node counted 0 (Kyle's own tree has 5 of them).
	local wd = build.calcsTab.mainEnv and build.calcsTab.mainEnv.player and build.calcsTab.mainEnv.player.weaponData1
	if wd and (wd.type == "Bow" or wd.type == "Crossbow") then
		set("conditionMoving", wd.type:lower() .. " build: shoots while moving")
	end
	-- Two passes: turning conditions on changes chances and speed.
	for _ = 1, 2 do
		build.configTab:BuildModList()
		build.buildFlag = true
		frame()
		local out = build.calcsTab.mainOutput
		local minion = type(out.Minion) == "table" and out.Minion or {}
		set("conditionHitRecently", "always true in combat")
		set("conditionUsedSkillRecently", "always true in combat")
		if mode == "mapping" then set("conditionKilledRecently", "mapping: monsters die constantly") end
		for ailment, vars in pairs(AILMENT_VARS) do
			local uptime, rate = 0, 0
			for _, src in ipairs({ out, minion }) do
				local chance = src[ailment .. "ChancePerHit"] or src[ailment .. "ChanceOnHit"] or 0
				local perSec = chance / 100 * hitRate(src)
				local duration = src[ailment .. "Duration"] or AILMENT_DEFAULT_DURATION[ailment]
				local up = ailmentUptime(chance, hitRate(src), duration)
				if up > uptime then uptime, rate = up, perSec end
			end
			if uptime >= 0.9 then
				for _, v in ipairs(vars) do
					set(v, string.format("%s applied %.1f times a second, up %d%% of the time", ailment:lower(), rate, math.floor(math.min(uptime, 1) * 100)))
				end
			end
		end
		if (out.CritChance or 0) >= 40 then set("conditionCritRecently", string.format("%.0f%% crit chance", out.CritChance)) end
		-- Armour Broken only when the build keeps the boss Fully Broken 90% of the time (like the ailment rule): one
		-- cycle = T s to break its armour + 12 s Fully Broken, so T <= 1.33 s. Before 2026-11-22 any armour break on
		-- hit counted as always broken, so a plain build got the Armour Broken bonus for free (Armour Piercing Rounds
		-- Tactician: 3.92M "always broken" vs 1.79M unbroken).
		if (out.ArmourBreakPerHit or 0) > 0 or next(handlers.armour_break({}).pct or {}) then
			local ab = handlers.armour_break({})
			local per_hit = ab.flat or 0
			local PCT_TYPES = { WsArmourBreakPhysPct = { "Physical" }, WsArmourBreakAllPct = { "Physical", "Fire", "Cold", "Lightning", "Chaos" },
				WsArmourBreakChaosPct = { "Chaos" }, WsArmourBreakFirePct = { "Fire" } }
			for stat, v in pairs(ab.pct or {}) do
				for _, t in ipairs(PCT_TYPES[stat] or {}) do per_hit = per_hit + v / 100 * (ab[t .. "HitAverage"] or 0) end
			end
			per_hit = per_hit * (ab.more or 1)
			local rate = per_hit * (ab.speed or 0) * math.min(out.HitChance or 100, 100) / 100
			local armour = ab.enemy_armour or 0
			if not ab.cannot and rate > 0 then
				local t = armour > 0 and armour / rate or 0
				if t <= 12 / 0.9 - 12 then
					set("conditionEnemyArmourBroken", string.format("breaks the boss's armour in %.1f s, Fully Broken %d%% of the time", t, math.floor(12 / (t + 12) * 100)))
				end
			end
		end
		local text = buildText()
		for _, c in ipairs({ { "Frenzy", "useFrenzyCharges" }, { "Power", "usePowerCharges" }, { "Endurance", "useEnduranceCharges" } }) do
			local name = c[1]:lower() .. " charge"
			if text:find("gains? [^\n]-" .. name) or text:find("generates? [^\n]-" .. name) or text:find(name .. "s? on") then
				set(c[2], "build gains " .. name .. "s")
			end
		end
		for _, e in ipairs({ "Fire", "Cold", "Lightning" }) do
			if text:find(e:lower() .. " exposure") then set("conditionEnemy" .. e .. "Exposure", "build applies " .. e:lower() .. " exposure") end
		end
	end
	do
		build.configTab:BuildModList(); build.buildFlag = true; frame()
		local out = build.calcsTab.mainOutput
		local hits = out.HitSpeed or out.Speed or 0
		local function secs(o)
			local c = math.min((o.CritChance or 0) / 100, 1)
			local h = o.HitSpeed or o.Speed or hits
			if c <= 0 or h <= 0 then return 10 end
			return math.min(10, 1 / (c * h))
		end
		local s1 = secs(out)
		if s1 > 0 then
			input.SecondsSinceInevitableCrit = math.max(1, math.floor(s1 + 0.5))
			build.configTab:BuildModList(); build.buildFlag = true; frame()
			local s2 = (s1 + secs(build.calcsTab.mainOutput)) / 2
			input.SecondsSinceInevitableCrit = math.max(1, math.floor(s2 + 0.5))
			if input.SecondsSinceInevitableCrit ~= 10 then
				table.insert(applied, { var = "SecondsSinceInevitableCrit",
					why = string.format("a crit about every %.1f s (Inexorable Critical builds up between crits)", s2) })
			end
		end
	end
	build.configTab:BuildModList()
	build.buildFlag = true
	frame()
	return { applied = applied }
end

function handlers.alloc_nodes(cmd)
	local done, missing = {}, {}
	for _, spec in ipairs(cmd.nodes) do
		local node = findNode(spec)
		if node and not node.alloc then
			build.spec:AllocNode(node)
			table.insert(done, node.dn)
		elseif not node then
			table.insert(missing, spec)
		end
	end
	build.spec:AddUndoState()
	build.buildFlag = true
	frame()
	return { allocated = done, missing = missing, points_used = build.spec:CountAllocNodes() }
end

local function passivePoints()
	local acts = build.acts and build.acts[build.maxActs]
	local quest = acts and acts.questPoints or 0
	local extra = build.calcsTab.mainOutput and build.calcsTab.mainOutput.ExtraPoints or 0
	return build.characterLevel - 1 + quest + extra
end

-- Put a raw item in a slot without returning stats (the tree optimiser fills sockets this way).
local function equipRaw(slotName, raw)
	local slot = build.itemsTab.slots[slotName]
	if not slot then return false end
	local item = newItem(raw)
	if not item.base then return false end
	item:NormaliseQuality()
	item:BuildModList()
	local oldId = slot.selItemId
	build.itemsTab:AddItem(item, true)
	slot:SetSelItemId(item.id)
	if oldId and oldId ~= 0 and build.itemsTab.items[oldId] then build.itemsTab:DeleteItem(build.itemsTab.items[oldId], true) end
	build.itemsTab:PopulateSlots()
	return true
end

-- Attribute requirements: the tree's "+5 to any Attribute" passives are switched from attributes with points to
-- spare to the ones the gear and gems are short of. Returns what is still short afterwards.
local ATTRS = { { name = "Strength", have = "Str", need = "ReqStr" }, { name = "Dexterity", have = "Dex", need = "ReqDex" },
	{ name = "Intelligence", have = "Int", need = "ReqInt" } }
local function attributeOf(spec, id)
	local node = spec.hashOverrides[id] or spec.nodes[id]
	local text = table.concat(node and node.sd or {}, " ") .. " " .. (node and node.dn or "")
	for i, a in ipairs(ATTRS) do if text:find(a.name) then return i end end
	return nil
end
local function optionIndex(id, attr)
	local base = build.spec.tree.nodes[id]
	for i, opt in ipairs(base and base.options or {}) do
		local text = table.concat(opt.sd or {}, " ") .. " " .. (opt.dn or "")
		if text:find(ATTRS[attr].name) then return i end
	end
	return nil
end
function handlers.balance_attributes(cmd)
	local spec = build.spec
	local switched = 0
	for _ = 1, 400 do
		build.buildFlag = true
		frame()
		local out = build.calcsTab.mainOutput
		local short, worst, spare = nil, 0, {}
		for i, a in ipairs(ATTRS) do
			local gap = (out[a.need] or 0) - (out[a.have] or 0)
			if gap > worst then short, worst = i, gap end
			spare[i] = (out[a.have] or 0) - (out[a.need] or 0)
		end
		if not short then break end
		-- A node from an attribute with at least 5 to spare (one node's worth), the one with the most to spare first.
		local moved = false
		local order = { 1, 2, 3 }
		table.sort(order, function(x, y) return spare[x] > spare[y] end)
		for _, from in ipairs(order) do
			if from ~= short and spare[from] >= 5 then
				for id, node in pairs(spec.allocNodes) do
					if node.isAttribute and attributeOf(spec, id) == from then
						local opt = optionIndex(id, short)
						if opt then
							spec:SwitchAttributeNode(id, opt)
							moved = true
							switched = switched + 1
							break
						end
					end
				end
			end
			if moved then break end
		end
		if not moved then break end
		spec:BuildAllDependsAndPaths()
	end
	spec:BuildAllDependsAndPaths()
	spec:AddUndoState()
	build.buildFlag = true
	frame()
	local out = build.calcsTab.mainOutput
	local short = {}
	for _, a in ipairs(ATTRS) do
		local gap = (out[a.need] or 0) - (out[a.have] or 0)
		if gap > 0 then short[a.have] = gap end
	end
	return { switched = switched, short = short }
end

-- What sets each attribute requirement that isn't met: an item (slot, name), one gem, or "Support Gems" (5 per
-- support gem of that colour, added up across the build). Used by the item audit and by fit_gems.
local function requirementSource(attr)
	local out = build.calcsTab.mainOutput
	local src = out["Req" .. attr .. "Item"]
	if not src then return nil end
	local r = { source = src.source, need = out["Req" .. attr] or 0, have = out[attr] or 0 }
	if src.source == "Item" and src.sourceItem then
		r.name = src.sourceItem.name
		r.slot = src.sourceSlot
	elseif src.source == "Gem" and src.sourceGem then
		r.name = src.sourceGem.nameSpec
		r.level = src.sourceGem.level
	elseif src.source == "Support Gems" then
		r.count = (src[attr] or 0) / 5
	end
	return r
end

function handlers.attribute_sources(cmd)
	build.buildFlag = true
	frame()
	local res = {}
	for _, a in ipairs(ATTRS) do
		local s = requirementSource(a.have)
		if s and s.need > s.have then res[a.have] = s end
	end
	return { short = res }
end

-- Last resort for attribute requirements: lower the level of the gems that need the short attribute, one level at a
-- time, extra skills first (movement, auras, curses) and the main skill's group last. In game you'd simply use a
-- lower-level gem. Returns the gems lowered and anything still short.
function handlers.fit_gems(cmd)
	local short = handlers.balance_attributes({}).short or {}
	local lowered, itemBound, removed = {}, {}, {}
	local ATTR = { Str = { field = "reqStr", out = "ReqStr" }, Dex = { field = "reqDex", out = "ReqDex" }, Int = { field = "reqInt", out = "ReqInt" } }
	for _ = 1, 300 do
		local attr
		for k in pairs(short) do if not itemBound[k] then attr = k break end end
		if not attr then break end
		local need = build.calcsTab.mainOutput[ATTR[attr].out] or 0
		-- PoE 2: every support gem needs 5 of its colour's attribute, summed over all skills (8 blue supports = 40 Int).
		-- Support gems have no levels to lower: take one of that colour out, from the extra skills first (last group,
		-- last support), the main skill last.
		local src = requirementSource(attr)
		if src and src.source == "Support Gems" then
			local colour = ({ Str = 1, Dex = 2, Int = 3 })[attr]
			local pick
			local mainG = build.mainSocketGroup
			local order = {}
			for gi = #build.skillsTab.socketGroupList, 1, -1 do if gi ~= mainG then table.insert(order, gi) end end
			table.insert(order, mainG)
			for _, gi in ipairs(order) do
				local g = build.skillsTab.socketGroupList[gi]
				for k = #(g and g.gemList or {}), 1, -1 do
					local gem = g.gemList[k]
					local ge = gem.gemData and gem.gemData.grantedEffect
					if ge and ge.support and ge.color == colour and g.enabled ~= false then pick = { g = g, k = k } break end
				end
				if pick then break end
			end
			if pick then
				local gem = table.remove(pick.g.gemList, pick.k)
				local first = pick.g.gemList[1]
				removed[#removed + 1] = { support = gem.nameSpec, skill = first and first.nameSpec or "?" }
				for _, g in ipairs(build.skillsTab.socketGroupList) do build.skillsTab:ProcessSocketGroup(g) end
				build.skillsTab:UpdateGlobalGemCountAssignments()
				short = handlers.balance_attributes({}).short or {}
				goto continue
			end
		end
		do
		-- The gems that set this requirement (their own requirement is the highest); extra skills before the main one.
		local best, bestKey
		for gi, g in ipairs(build.skillsTab.socketGroupList) do
			for _, gem in ipairs(g.gemList or {}) do
				local req = gem[ATTR[attr].field] or 0
				if req >= need and req > 0 and (gem.level or 1) > 1 then
					local key = ((gi == build.mainSocketGroup) and 1000 or 0) - (gem.level or 1)
					if not best or key < bestKey then best, bestKey = gem, key end
				end
			end
		end
		if not best then
			itemBound[attr] = true   -- an item sets this requirement, not a gem: lowering gems won't help
		else
			best.level = best.level - 1
			lowered[best.nameSpec] = best.level
			for _, g in ipairs(build.skillsTab.socketGroupList) do build.skillsTab:ProcessSocketGroup(g) end
			build.skillsTab:UpdateGlobalGemCountAssignments()
			short = handlers.balance_attributes({}).short or {}
		end
		end
		::continue::
	end
	return { lowered = lowered, short = short, removed = removed }
end

-- What each ascendancy notable or choice option (with its path, nothing else of the ascendancy) does to the main
-- skill under the config as it is now. `ids`: only these; `all`: also every notable at once (options left out, they
-- exclude each other). For the conditional ascendancy scan (tools/asc_cond.py).
function handlers.asc_tries(cmd)
	local names, only = {}, nil
	for _, n in pairs(build.spec.allocNodes) do
		if n.type == "AscendClassStart" and n.ascendancyName then names[n.ascendancyName] = true end
	end
	if cmd.ids then only = {}; for _, id in ipairs(cmd.ids) do only[id] = true end end
	local calcFunc, base = build.calcsTab:GetMiscCalculator()
	local full = useFull()
	local rows, everything = {}, {}
	for id, node in pairs(build.spec.nodes) do
		if node.ascendancyName and names[node.ascendancyName] and not node.alloc and node.path
			and (node.type == "Notable" or node.type == "Keystone" or node.isMultipleChoiceOption)
			and (not only or only[id]) then
			local add = {}
			for _, n in ipairs(node.path) do
				add[n] = true
				if cmd.all and not node.isMultipleChoiceOption then everything[n] = true end
			end
			if not cmd.only_all then
				table.insert(rows, { id = id, name = node.dn, output = pick(calcFunc({ addNodes = add }, full), cmd.fields) })
			end
		end
	end
	table.sort(rows, function(a, b) return a.id < b.id end)
	return { base = pick(base, cmd.fields), rows = rows,
		all = cmd.all and pick(calcFunc({ addNodes = everything }, full), cmd.fields) or nil }
end

function handlers.points(cmd)
	local used, ascUsed = build.spec:CountAllocNodes()
	return { available = passivePoints(), used = used, ascendancy_used = ascUsed }
end

-- Passive tree optimiser using PoB's fast what-if calculator.
-- Build phase: each step tries every reachable node, scores the whole path to it
-- (relative DPS gain + def_weight * relative EHP gain, per point spent) and takes the
-- best path. Small passives are looked at up to max_dist points away; notables and
-- keystones up to far_dist, so a strong one behind a long run of weak passives is found.
-- Ascendancy points are spent the same way.
-- Swap phase (refine): the build phase never takes a pick back, so afterwards the
-- weakest allocated branches are removed one at a time and their points re-spent;
-- a swap is kept only when the whole build scores higher. This catches points spent
-- early on passives that later picks made worthless, and pairs of passives that are
-- only strong together.
function handlers.optimise_tree(cmd)
	local maxDist = cmd.max_dist or 6
	local farDist = math.max(cmd.far_dist or 12, maxDist)
	local capDist = nil   -- set while only a few points are left
	-- Jewel sockets: with cmd.jewel (a raw jewel, the best one for this build), a socket is a target worth
	-- its path plus that jewel, and every socket taken gets the jewel at once, so later picks see it.
	local proxy
	if cmd.jewel then
		proxy = newItem(cmd.jewel)
		if proxy.base then proxy:NormaliseQuality(); proxy:BuildModList() else proxy = nil end
	end
	local function isSocketTarget(node)
		return proxy and isPlainSocket(node) and node.linked and #node.linked > 0
	end
	local quiet = false   -- no live events while a swap is only being tried
	local defWeight = cmd.def_weight or 0.25
	local budget = cmd.points or passivePoints()
	local ascBudget = cmd.ascendancy_points or 8
	local steps, evals = {}, 0
	local t0 = os.clock()

	local metric = cmd.metric or "total"
	local mapping = metric:find("mapping") ~= nil
	local AILMENT_FIELD = { bleed = "BleedDPS", poison = "PoisonDPS", ignite = "IgniteDPS" }
	local ailmentField
	for name, f in pairs(AILMENT_FIELD) do if metric:find(name) then ailmentField = f end end
	local function areaFactor(o)
		return math.sqrt(math.max(o.AreaOfEffectMod or 1, 0.1)) * math.sqrt(math.max(o.ProjectileCount or 1, 1))
	end
	-- The guard (see optimize.IMPOSSIBLE_DPS): a broken calculation (infinite, not a number, or at the 32-bit
	-- ceiling) scores zero, so the tree never chases it.
	local function sane(v)
		if v ~= v or v == math.huge or v == -math.huge or math.abs(v) >= 2.0e9 then return 0 end
		return v
	end
	local dpsRaw
	-- Stat focuses ("+crit", "+es"... in the metric): same table as goals.FOCUS, damage x (1 + stat / scale), max x2.
	local FOCUS = {
		crit = { { "CritChance" }, 100 }, speed = { { "Speed" }, 6 }, block = { { "BlockChance", "SpellBlockChance" }, 75 },
		es = { { "EnergyShield" }, 8000 }, life = { { "Life" }, 6000 }, armour = { { "Armour" }, 30000 },
		evasion = { { "Evasion" }, 30000 }, leech = { { "LifeLeechRate" }, 1500 }, regen = { { "LifeRegen" }, 500 },
		mana = { { "Mana" }, 4000 }, str = { { "Str" }, 400 }, dex = { { "Dex" }, 400 }, int = { { "Int" }, 400 },
		spirit = { { "Spirit" }, 400 },
	}
	local focus = {}
	for part in metric:gmatch("[^+]+") do if FOCUS[part] then focus[#focus + 1] = FOCUS[part] end end
	local function dps(o)
		local v = sane(dpsRaw(o))
		for _, f in ipairs(focus) do
			local x = 0
			for _, field in ipairs(f[1]) do x = math.max(x, o[field] or 0) end
			v = v * (1 + math.min(math.max(x, 0), f[2]) / f[2])
		end
		return v
	end
	dpsRaw = function(o)
		if ailmentField then
			-- Same as optimize.ailment_score: the ailment counts fully, hits a quarter, minions included, and below
			-- 40% of the damage the score falls in proportion (so the tree never trades the ailment for hits).
			local m = type(o.Minion) == "table" and o.Minion or {}
			local a = math.max((o[ailmentField] or 0) + (m[ailmentField] or 0), 0)
			local h = math.max((o.TotalDPS or 0) + (m.TotalDPS or 0), 0)
			local share = (a + h) > 0 and a / (a + h) or 0
			local d = (a + 0.25 * h) * math.min(1, share / 0.4)
			return mapping and d * areaFactor(o) or d
		end
		if o.FullDPS and o.FullDPS > 0 then
			if mapping then
				return (o.FullDPS - 0.5 * (o.FullDotDPS or 0)) * math.sqrt(math.max(o.AreaOfEffectMod or 1, 0.1)) * math.sqrt(math.max(o.ProjectileCount or 1, 1))
			end
			return o.FullDPS
		end
		if mapping then
			-- Same clear score as optimize.py: hits full, DoT half, sqrt(area) x sqrt(projectiles)
			local m = type(o.Minion) == "table" and o.Minion or {}
			local d = (o.TotalDPS or 0) + 0.5 * (o.TotalDotDPS or 0) + (m.TotalDPS or 0) + 0.5 * (m.TotalDotDPS or 0)
			return d * math.sqrt(math.max(o.AreaOfEffectMod or 1, 0.1)) * math.sqrt(math.max(o.ProjectileCount or 1, 1))
		end
		local m = type(o.Minion) == "table" and o.Minion or {}
		return (o.TotalDPS or 0) + (o.TotalDotDPS or 0) + (m.TotalDPS or 0) + (m.TotalDotDPS or 0)
	end
	local function ehp(o) return o.TotalEHP or 0 end
	-- Build goals (see goals.py): movement speed and loot rarity as extra score.
	local msWeight, rarityWeight = cmd.movement_weight or 0, cmd.rarity_weight or 0
	local function goalTerms(o, base)
		local s = 0
		if msWeight > 0 then
			local m0 = math.max(base.EffectiveMovementSpeedMod or 1, 0.1)
			s = s + msWeight * ((o.EffectiveMovementSpeedMod or m0) - m0) / m0
		end
		if rarityWeight > 0 then
			local r0 = math.max(base.EffectiveLootRarityMod or 1, 0.1)
			s = s + rarityWeight * ((o.EffectiveLootRarityMod or r0) - r0) / r0
		end
		return s
	end

	-- Full scans are expensive, so between them only the best `shortlist` nodes from the
	-- last full scan are re-checked. A full scan runs every `refresh` picks.
	local refresh = cmd.refresh or 3
	local shortlistSize = cmd.shortlist or 150
	local shortlist = { [true] = nil, [false] = nil }
	local sinceFull = { [true] = math.huge, [false] = math.huge }

	-- Points a path costs: options of a choice passive (Gemling's implants, Deadeye's Point Blank / Far Shot) are free
	-- once the choice itself is taken, as in PoB's CountAllocNodes.
	local function pathCost(path)
		local n = 0
		for _, p in ipairs(path) do
			if not p.isMultipleChoiceOption and p.isFreeAllocate == nil then n = n + 1 end
		end
		return n
	end
	-- The option of this choice that is already taken (only one can be).
	local function choiceMade(node)
		for _, parent in ipairs(node.linked or {}) do
			if parent.isMultipleChoice then
				for _, opt in ipairs(parent.linked) do
					if opt.isMultipleChoiceOption and opt.alloc then return true end
				end
			end
		end
		return false
	end

	-- The names this ascendancy's passives carry: Abyssal Lich has its own name and id, but its passives say "Lich".
	local ascNames = {}
	for _, n in pairs(build.spec.allocNodes) do
		if n.type == "AscendClassStart" and n.ascendancyName then ascNames[n.ascendancyName] = true end
	end
	if build.spec.curAscendClassBaseName then ascNames[build.spec.curAscendClassBaseName] = true end
	if build.spec.curAscendClassName then ascNames[build.spec.curAscendClassName] = true end

	local function eligible(node, ascend)
		local isAsc = node.ascendancyName ~= nil
		local reach = (node.type == "Normal" or ascend) and maxDist or farDist
		if capDist then reach = math.min(reach, capDist) end
		if not ascend and not node.alloc and node.path and #node.path <= reach and isSocketTarget(node) then
			return true
		end
		return not node.alloc and node.path and node.modKey and node.modKey ~= ""
			and (node.type == "Normal" or node.type == "Notable" or node.type == "Keystone")
			and pathCost(node.path) <= reach
			and isAsc == ascend
			and (not ascend or ascNames[node.ascendancyName])
			and (not node.isMultipleChoiceOption or (ascend and not choiceMade(node)))
	end

	-- A node that grants a skill (Demonic Possession: "Grants Skill: Demon Form") adds a skill group only on a real
	-- rebuild; the what-if calculator (addNodes) leaves the group out, so such a node always scored 0 and was never
	-- taken (2026-12-11: Skyfall Infernalist, Demon Form +34% when allocated). Those are priced with a real allocation
	-- and rebuild, then the tree is put back exactly as it was.
	local function grantsSkill(node)
		for _, line in ipairs(node.sd or {}) do
			if line:find("^Grants Skill") then return true end
		end
		return false
	end
	local function realOutput(node, useFullDPS)
		local spec, before = build.spec, {}
		for id in pairs(spec.allocNodes) do before[id] = true end
		spec:AllocNode(node)
		build.buildFlag = true
		frame()
		local calc = build.calcsTab:GetMiscCalculator()
		local out = calc({}, useFullDPS)
		local added = {}
		for id, n in pairs(spec.allocNodes) do
			if not before[id] then table.insert(added, n) end
		end
		for _, n in ipairs(added) do spec:DeallocSingleNode(n) end
		spec:BuildAllDependsAndPaths()   -- DeallocSingleNode leaves every node's path as if the node were still taken
		build.buildFlag = true
		frame()
		return out
	end

	local skillRatio = {}   -- node id -> real / what-if score ratio for a skill-granting node (see realOutput)
	local lastScan = { n = 0, top = {} }
	local function bestStep(ascend)
		local calcFunc, base = build.calcsTab:GetMiscCalculator()
		local useFullDPS = useFull()
		local d0, e0 = math.max(dps(base), 1), math.max(ehp(base), 1)
		local full = sinceFull[ascend] >= refresh or not shortlist[ascend]
		local pool = {}
		if full then
			for _, node in pairs(build.spec.nodes) do
				if eligible(node, ascend) then table.insert(pool, node) end
			end
		else
			for _, node in ipairs(shortlist[ascend]) do
				if eligible(node, ascend) then table.insert(pool, node) end
			end
		end
		-- pairs() order is not stable between runs; sort so ties always break the same way.
		table.sort(pool, function(a, b) return a.id < b.id end)
		local scored = {}
		for _, node in ipairs(pool) do
			local pathNodes = {}
			for _, n in ipairs(node.path) do pathNodes[n] = true end
			local override = { addNodes = pathNodes }
			if node.type == "Socket" then override.repSlotName = "Jewel " .. node.id; override.repItem = proxy end
			local out = calcFunc(override, useFullDPS)
			evals = evals + 1
			local dOut, eOut = dps(out), ehp(out)
			if node.type ~= "Socket" and grantsSkill(node) then
				-- One real rebuild per node and pass (two full rebuilds each: pricing every scan took the probe from
				-- 471 s to over 2 h); later scans scale the what-if result by the ratio it measured.
				local key = node.id .. (useFullDPS and ":f" or ":t")
				local r = skillRatio[key]
				if not r then
					local real = realOutput(node, useFullDPS)
					r = { d = dps(real) / math.max(dOut, 1), e = ehp(real) / math.max(eOut, 1) }
					skillRatio[key] = r
					calcFunc = build.calcsTab:GetMiscCalculator()   -- fresh calculator after the rebuilds
				end
				dOut, eOut = dOut * r.d, eOut * r.e
			end
			local gain = (dOut - d0) / d0 + defWeight * (eOut - e0) / e0 + goalTerms(out, base)
			table.insert(scored, { node = node, eff = gain / math.max(pathCost(node.path), 1) })
		end
		table.sort(scored, function(a, b)
			if a.eff ~= b.eff then return a.eff > b.eff end
			return a.node.id < b.node.id
		end)
		if full then
			local list = {}
			for i = 1, math.min(shortlistSize, #scored) do list[i] = scored[i].node end
			shortlist[ascend] = list
			sinceFull[ascend] = 0
		end
		lastScan = { n = #scored, top = {} }
		for i = 1, math.min(8, #scored) do lastScan.top[i] = scored[i].node.id end
		local top = scored[1]
		if not top or top.eff <= 0 then
			-- Nothing positive on the shortlist: force a full scan before giving up.
			if not full then
				sinceFull[ascend] = math.huge
				return bestStep(ascend)
			end
			return nil, 0
		end
		sinceFull[ascend] = sinceFull[ascend] + 1
		return top.node, top.eff
	end

	local function spend(ascend, limit)
		while true do
			local used, ascUsed = build.spec:CountAllocNodes()
			local have = ascend and ascUsed or used
			if have >= limit then break end
			local node, eff = bestStep(ascend)
			if not node then break end
			if have + pathCost(node.path) > limit then
				-- Path too long for the points left: try only short paths.
				capDist = limit - have
				sinceFull[ascend] = math.huge
				node, eff = bestStep(ascend)
				capDist = nil
				sinceFull[ascend] = math.huge
				if not node then break end
			end
			local cost = pathCost(node.path)
			local pathIds = {}
			for _, n in ipairs(node.path) do table.insert(pathIds, n.id) end   -- PoB clears node.path once allocated
			build.spec:AllocNode(node)
			build.spec:AddUndoState()
			if proxy and node.type == "Socket" then equipRaw("Jewel " .. node.id, cmd.jewel) end
			build.buildFlag = true
			frame()
			table.insert(steps, { node = node.dn, id = node.id, path = pathIds, type = node.type, cost = cost, gain_per_point = eff, ascendancy = ascend })
			if cmd.live and not quiet then
				-- Streamed while the search runs, so the website can show the tree growing: the node taken, the
				-- path to it, the best candidates it beat, how many were scored, and the build's score now.
				io.stdout:write("@@", json.encode({ event = "tree_step", chosen = node.id, name = node.dn, type = node.type,
					path = pathIds, considered = lastScan.top, scanned = lastScan.n, evals = evals, ascendancy = ascend,
					score = dps(build.calcsTab.mainOutput) }), "\n")
				io.stdout:flush()
			end
		end
	end

	-- Ascendancy points left over: PoB calculates no gain for what is left (Tailwind, Mirage Deadeye, heavy stun
	-- bonuses...), but no player leaves them unspent. Take whole passives that cost the build nothing, the toughest
	-- first, notables before their small passives. Marked filler, so nobody reads them as a calculated gain.
	local function fillAscendancy(limit)
		while true do
			local _, have = build.spec:CountAllocNodes()
			if have >= limit then return end
			local calcFunc, base = build.calcsTab:GetMiscCalculator()
			local useFullDPS = useFull()
			local d0, e0 = math.max(dps(base), 1), math.max(ehp(base), 1)
			local best, bestKey
			for _, node in pairs(build.spec.nodes) do
				if eligible(node, true) and have + pathCost(node.path) <= limit then
					local pathNodes = {}
					for _, n in ipairs(node.path) do pathNodes[n] = true end
					local out = calcFunc({ addNodes = pathNodes }, useFullDPS)
					evals = evals + 1
					local d, e = (dps(out) - dps(base)) / d0, (ehp(out) - ehp(base)) / e0   -- a build with no damage yet loses none
					if d >= -0.005 and e >= -0.005 then
						local key = { node.type ~= "Normal" and 1 or 0, (d + e) / math.max(pathCost(node.path), 1), -pathCost(node.path), -node.id }
						local better = not best
						for i = 1, 4 do
							if better or key[i] < bestKey[i] - 1e-9 then break end
							if key[i] > bestKey[i] + 1e-9 then better = true end
						end
						if better then best, bestKey = node, key end
					end
				end
			end
			if not best then return end
			local cost, pathIds = pathCost(best.path), {}
			for _, n in ipairs(best.path) do table.insert(pathIds, n.id) end
			build.spec:AllocNode(best)
			build.spec:AddUndoState()
			build.buildFlag = true
			frame()
			table.insert(steps, { node = best.dn, id = best.id, path = pathIds, type = best.type, cost = cost,
				gain_per_point = 0, ascendancy = true, filler = true })
		end
	end

	spend(true, ascBudget)
	if cmd.fill_ascendancy ~= false then fillAscendancy(ascBudget) end
	spend(false, budget)
	local buildSeconds = os.clock() - t0

	-- Swap phase. One whole-build score, fixed to the build as the build phase left it.
	local swaps, swapTries = {}, 0
	local refineRounds = cmd.refine_rounds or 12
	local refineTries = cmd.refine_tries or 4
	local maxRemove = cmd.refine_max_remove or 8
	-- Nodes the build is made around (an anchor keystone): the swap phase never takes them back.
	local locked = {}
	for _, spec in ipairs(cmd.locked or {}) do
		local node = findNode(spec)
		if node then locked[node.id] = true end
	end
	local deadline = os.clock() + (cmd.refine_seconds or math.max(5, buildSeconds * 0.6))
	local function recalc()
		build.buildFlag = true
		frame()
		return build.calcsTab.mainOutput
	end
	local ref = recalc()
	local D0, E0 = math.max(dps(ref), 1), math.max(ehp(ref), 1)
	local function J(o) return dps(o) / D0 + defWeight * ehp(o) / E0 + goalTerms(o, ref) end
	local scoreBefore = J(ref)

	local function snapshot()
		local ids = {}
		for id, node in pairs(build.spec.allocNodes) do
			if not node.ascendancyName then ids[id] = true end
		end
		return ids
	end
	local function restore(snap)
		local spec = build.spec
		for id, node in pairs(spec.allocNodes) do
			if not node.ascendancyName and not snap[id] then spec:DeallocSingleNode(node) end
		end
		for id in pairs(snap) do
			local node = spec.nodes[id]
			if node and not node.alloc then
				node.alloc = true
				node.allocMode = 0
				spec.allocNodes[id] = node
				if node.isAttribute then spec:SwitchAttributeNode(id, spec.attributeIndex or 1) end
			end
		end
		spec:BuildAllDependsAndPaths()
		spec:AddUndoState()
	end

	if refineRounds > 0 then
		for round = 1, refineRounds do
			if os.clock() > deadline then break end
			local calcFunc, base = build.calcsTab:GetMiscCalculator()
			local useFullDPS = useFull()
			local cur = J(base)
			-- What each allocated branch is worth: the score lost per point if it (and everything
			-- that only connects through it) were removed.
			local groups = {}
			for id, node in pairs(build.spec.allocNodes) do
				if not node.ascendancyName and node.type ~= "ClassStart" and node.type ~= "AscendClassStart"
					and not node.isMultipleChoiceOption and node.depends and #node.depends <= maxRemove then
					local set, n, ok = {}, 0, true
					for _, d in ipairs(node.depends) do
						if d.ascendancyName or d.type == "ClassStart" or locked[d.id] then ok = false end
						set[d] = true
						n = n + 1
					end
					if ok and n > 0 then
						local out = calcFunc({ removeNodes = set }, useFullDPS)
						evals = evals + 1
						table.insert(groups, { node = node, n = n, loss = (cur - J(out)) / n })
					end
				end
			end
			table.sort(groups, function(a, b)
				if a.loss ~= b.loss then return a.loss < b.loss end
				return a.node.id < b.node.id
			end)
			-- Also try the cheapest long branches (3+ points): a jewel socket behind dead passives loses its jewel per
			-- point spread over the path (12-13, /Phaph/ Uber: socket + Greatsword + 2 Two Handed Melee = ~0.9% a point)
			-- and never ranked in the top refineTries singles, though taking it out and re-spending the 4 points was
			-- +3.6% damage / -3.1% EHP (better by the build's own score).
			local tryList, seenTry = {}, {}
			for i = 1, math.min(refineTries, #groups) do table.insert(tryList, groups[i]); seenTry[groups[i]] = true end
			local longTries = cmd.refine_branch_tries or 3
			for _, g in ipairs(groups) do
				if longTries <= 0 then break end
				if g.n >= 3 and not seenTry[g] then table.insert(tryList, g); seenTry[g] = true; longTries = longTries - 1 end
			end
			local kept = false
			for i = 1, #tryList do
				if os.clock() > deadline then break end
				local g = tryList[i]
				local snap, stepsBefore = snapshot(), #steps
				local removed = {}
				for _, d in ipairs(g.node.depends) do table.insert(removed, d.id) end
				swapTries = swapTries + 1
				quiet = true
				build.spec:DeallocNode(g.node)
				build.spec:AddUndoState()
				recalc()
				sinceFull[false] = math.huge
				spend(false, budget)
				local now = J(recalc())
				quiet = false
				if now > cur * (1 + 1e-4) + 1e-6 then
					table.insert(swaps, { removed = removed, name = g.node.dn, gain = now - cur })
					if cmd.live then
						local added = {}
						for k = stepsBefore + 1, #steps do
							for _, id in ipairs(steps[k].path) do table.insert(added, id) end
						end
						io.stdout:write("@@", json.encode({ event = "tree_step", removed = removed, added = added, name = g.node.dn,
							evals = evals, score = dps(build.calcsTab.mainOutput) }), "\n")
						io.stdout:flush()
					end
					kept = true
					break
				end
				for k = #steps, stepsBefore + 1, -1 do steps[k] = nil end
				restore(snap)
				recalc()
			end
			if not kept then break end
		end
	end

	-- The order to take passives, after swaps: steps whose target was swapped out are dropped,
	-- and any of their path passives still in the tree move to the next step that needs them.
	local function idCost(ids)
		local path = {}
		for _, id in ipairs(ids) do table.insert(path, build.spec.nodes[id]) end
		return pathCost(path)
	end
	local finalOrder = {}
	if #swaps > 0 then
		local carry = {}
		local covered = {}
		for _, st in ipairs(steps) do
			local live = {}
			for _, id in ipairs(st.path) do
				local n = build.spec.nodes[id]
				if n and n.alloc and not covered[id] then table.insert(live, id) end
			end
			local target = build.spec.nodes[st.id]
			if target and target.alloc and not covered[st.id] then
				for _, id in ipairs(carry) do table.insert(live, id) end
				carry = {}
				for _, id in ipairs(live) do covered[id] = true end
				covered[st.id] = true
				st.path = live
				st.cost = idCost(live)
				table.insert(finalOrder, st)
			else
				for _, id in ipairs(live) do
					if id ~= st.id then table.insert(carry, id) end
					covered[id] = true
				end
			end
		end
		if #carry > 0 and #finalOrder > 0 then
			local last = finalOrder[#finalOrder]
			for _, id in ipairs(carry) do table.insert(last.path, id) end
			last.cost = idCost(last.path)
		end
		steps = finalOrder
	end

	local used, ascUsed = build.spec:CountAllocNodes()
	return { steps = steps, used = used, ascendancy_used = ascUsed, available = budget,
		evaluations = evals, seconds = os.clock() - t0, build_seconds = buildSeconds,
		swaps = swaps, swap_tries = swapTries, score_before_swaps = scoreBefore, score_after_swaps = J(recalc()) }
end

-- Weapon set passive points: each weapon set gets this many points of its own (quest points, plus Weapon Master's
-- "N passive skill points become weapon set skill points").
function handlers.weapon_set_points(cmd)
	frame()
	local extra = build.calcsTab.mainOutput and build.calcsTab.mainOutput.PassivePointsToWeaponSetPoints or 0
	local _, _, _, _, ws1, ws2 = build.spec:CountAllocNodes()
	return { points = (build.maxWeaponSets or 0) + extra, set1_used = ws1, set2_used = ws2 }
end

-- Weapon set mode for the next allocations: 0 shared, 1 or 2 for that set only (PoB's PassiveSpec.allocMode).
function handlers.set_alloc_mode(cmd)
	build.spec.allocMode = cmd.mode or 0
	return {}
end

-- Make room for set-specific passives: the `points` shared leaf nodes the current main skill (the other set's) needs
-- least become `keep_set` only. They still work on that set; the freed points can then be spent on the other set.
-- Only leaves (nothing else hangs off them), never keystones, sockets or ascendancy nodes, so no path breaks.
function handlers.split_weapon_set(cmd)
	local spec, keepSet, points = build.spec, cmd.keep_set or 1, cmd.points or 0
	local function score(o)
		if o.FullDPS and o.FullDPS > 0 then return o.FullDPS end
		return (o.TotalDPS or 0) + (o.TotalDotDPS or 0)
	end
	local moved = {}
	for _ = 1, points do
		local calcFunc, base = build.calcsTab:GetMiscCalculator()
		local useFullDPS = useFull()
		local cur, best, bestLoss = score(base), nil, math.huge
		for _, node in pairs(spec.allocNodes) do
			if (node.allocMode or 0) == 0 and not node.ascendancyName and node.type ~= "ClassStart"
				and node.type ~= "AscendClassStart" and node.type ~= "Keystone" and node.type ~= "Socket"
				and not node.isJewelSocket and node.depends and #node.depends == 1 then
				local loss = cur - score(calcFunc({ removeNodes = { [node] = true } }, useFullDPS))
				if loss < bestLoss then best, bestLoss = node, loss end
			end
		end
		if not best then break end
		best.allocMode = keepSet
		table.insert(moved, best.dn or tostring(best.id))
		spec:BuildAllDependsAndPaths()
		build.buildFlag = true
		frame()
	end
	spec:AddUndoState()
	return { moved = moved }
end

function handlers.reset_tree(cmd)
	build.spec:ResetNodes()
	build.spec:BuildAllDependsAndPaths()
	build.spec:AddUndoState()
	build.buildFlag = true
	frame()
	return {}
end

function handlers.calc(cmd)
	for _, group in ipairs(build.skillsTab.socketGroupList) do
		build.skillsTab:ProcessSocketGroup(group)
	end
	build.skillsTab:UpdateGlobalGemCountAssignments()
	build.buildFlag = true
	frame()
	local out = build.calcsTab.mainOutput
	local result = pick(out, cmd.fields)
	return { main_skill = mainSkillName(), output = result, warnings = warnings() }
end

-- Every numeric output of the main skill (minion ones prefixed "Minion"), and PoB's breakdown lines for the
-- requested keys. The Breaker uses it to see which mechanic moves when one stat changes.
function handlers.outputs(cmd)
	build.buildFlag = true
	frame()
	local out, res, bd = build.calcsTab.mainOutput, {}, {}
	for k, v in pairs(out) do if type(v) == "number" then res[k] = v end end
	if type(out.Minion) == "table" then
		for k, v in pairs(out.Minion) do if type(v) == "number" then res["Minion" .. k] = v end end
	end
	local env = build.calcsTab.mainEnv
	local breakdown = env and env.player and env.player.breakdown or {}
	for _, key in ipairs(cmd.breakdown or {}) do
		local b = breakdown[key]
		if type(b) == "table" then
			local lines = {}
			for _, l in ipairs(b) do if type(l) == "string" then table.insert(lines, l) end end
			bd[key] = lines
		end
	end
	local skill = env and env.player and env.player.mainSkill
	local part = skill and skill.skillPart
	local parts = {}
	for i, p in ipairs(skill and skill.activeEffect.grantedEffect.parts or {}) do parts[i] = p.name end
	return { output = res, breakdown = bd, skill_part = part, parts = parts }
end

-- Lists gems. filter: "support" | "active" | nil; tags: every tag must match
-- What each gem does, for the website's hover cards: PoB's own description and tag line, per gem name.
function handlers.gem_texts(cmd)
	local out = {}
	for _, gem in pairs(data.gems) do
		local ge = gem.grantedEffect
		if gem.name and ge and not out[gem.name] then
			local isSupport = (gem.tags and gem.tags.support) and true or false
			out[gem.name] = { desc = ge.description or "", tags = gem.tagString or "", support = isSupport }
		end
	end
	return { gems = out }
end

-- Full gem tooltips for the website: PoB's own gem tooltip (Classes/GemTooltip), drawn into a list of lines instead
-- of onto the screen. Each line is {t = text, k = kind}: kind is "title", "type", "tags", "info", "desc", "stat",
-- "unsupported", "head" or "sep". Gems are shown at their top natural level with quality 0, plus quality effects.
local function tooltipLines(gem)
	local GemTooltip = LoadModule("Classes/GemTooltip")
	local lines, kinds = {}, {
		{ colorCodes.GEMDESCRIPTION, "desc" }, { colorCodes.UNSUPPORTED, "unsupported" }, { colorCodes.MAGIC, "stat" },
		{ colorCodes.ENCHANTED, "stat" }, { colorCodes.GEMINFO, "info" }, { colorCodes.GEM, "title" },
	}
	local tip = { maxWidth = 600 }
	function tip:AddLine(_, text)
		text = tostring(text or "")
		local kind = "info"
		for _, k in ipairs(kinds) do
			if k[1] and text:sub(1, #k[1]) == k[1] then kind = k[2] break end
		end
		if text:find("Additional Effects From Quality", 1, true) then kind = "head" end
		if text:find("^%^x7F7F7F") or text:find("^%s+%^x7F7F7F") then kind = "tags" end
		local plain = text:gsub("%^x%x%x%x%x%x%x", ""):gsub("%^%d", ""):gsub("^%s+", ""):gsub("%s+$", "")
		if plain ~= "" then table.insert(lines, { t = plain, k = kind }) end
	end
	function tip:AddSeparator() if #lines > 0 and lines[#lines].k ~= "sep" then table.insert(lines, { k = "sep" }) end end
	function tip:AddBuildPlannerNote() end
	local level = math.min(20, gem.naturalMaxLevel or 20)
	local inst = { gemData = gem, level = level, quality = 0, nameSpec = gem.name, corruptLevel = 0, enabled = true }
	GemTooltip.AddGemTooltip(tip, build, inst, { includeQualityRange = true })
	if lines[1] then lines[1].k = "title" end
	if lines[2] then lines[2].k = "type" end
	if lines[#lines] and lines[#lines].k == "sep" then table.remove(lines) end
	return lines
end

function handlers.gem_tooltips(cmd)
	-- Several gems can share a name (two Mace Strikes). Gems are read in id order, so the pick is stable (pairs order
	-- picked one at random before: text_scan test flake, 2026-11-30). With cmd.merge (the text scan) every gem of the
	-- name is read and each line kept once; without it (the page's hover cards) the first gem by id is shown.
	local out, seen, failed, ids = {}, {}, 0, {}
	for id in pairs(data.gems) do table.insert(ids, id) end
	table.sort(ids)
	for _, id in ipairs(ids) do
		local gem = data.gems[id]
		if gem.name and gem.grantedEffect then
			local ok, lines = pcall(tooltipLines, gem)
			if not ok then
				failed = failed + 1
			elseif not out[gem.name] then
				out[gem.name], seen[gem.name] = lines, {}
				for _, ln in ipairs(lines) do seen[gem.name][(ln.k or "") .. "|" .. (ln.t or "")] = true end
			elseif cmd.merge then
				for _, ln in ipairs(lines) do
					local key = (ln.k or "") .. "|" .. (ln.t or "")
					if not seen[gem.name][key] then
						seen[gem.name][key] = true
						table.insert(out[gem.name], ln)
					end
				end
			end
		end
	end
	return { gems = out, failed = failed }
end

function handlers.list_gems(cmd)
	local gems = {}
	for _, gem in pairs(data.gems) do
		local isSupport = gem.tags and gem.tags.support
		local ok = (cmd.filter == nil)
			or (cmd.filter == "support" and isSupport)
			or (cmd.filter == "active" and not isSupport)
		for _, tag in ipairs(cmd.tags or {}) do
			if not (gem.tags and gem.tags[tag]) then ok = false end
		end
		if ok then
			table.insert(gems, { name = gem.name, base = gem.baseTypeName, tags = gem.tagString, family = gem.gemFamily, tier = gem.Tier,
				lineage = gem.tags and gem.tags.lineage or false, conditional = isSupport and isConditional(gem) or false,
				reaches = isSupport and reachesOthers(gem) or false })
		end
	end
	table.sort(gems, function(a, b) return a.name < b.name end)
	return { gems = gems }
end

-- Every castable (non-support) gem with what the build generator needs to reason about it:
-- skill types (Attack, Spell, Minion, Persistent...), required weapon types, spirit cost, tags.
-- PoB 1.0 gives some ids two names (7 Damage/Hit, 10 RequiresShield/ShieldSkill, 21 MeleeSingleTarget/Strike,
-- 32, 33). A one-name map kept whichever pairs() met last, which changed between PoB builds (0.26.0 listed
-- Shield Wall as ShieldSkill only), so every name of an id is listed.
local skillTypeNames = {}
for n, v in pairs(SkillType) do
	skillTypeNames[v] = skillTypeNames[v] or {}
	table.insert(skillTypeNames[v], n)
end

function handlers.skill_catalog(cmd)
	local out = {}
	for id, gem in pairs(data.gems) do
		local ge = gem.grantedEffect
		if ge and not ge.support and not (gem.tags and gem.tags.support) and gem.name and gem.name ~= "" then
			local types, weapons, tags = {}, {}, {}
			for k in pairs(ge.skillTypes or {}) do
				for _, n in ipairs(skillTypeNames[k] or {}) do table.insert(types, n) end
			end
			-- A totem gem's own effect only places the totem; what the totem does (Attack, Physical...) is in
			-- its additional effects, so those types count too.
			if ge.skillTypes and ge.skillTypes[SkillType.SummonsTotem] then
				local have = {}
				for _, t in ipairs(types) do have[t] = true end
				for _, extra in ipairs(gem.additionalGrantedEffects or {}) do
					for k in pairs(extra.skillTypes or {}) do
						for _, n in ipairs(skillTypeNames[k] or {}) do
							if not have[n] then have[n] = true; table.insert(types, n) end
						end
					end
				end
			end
			for k in pairs(ge.weaponTypes or {}) do table.insert(weapons, k) end
			for k in pairs(gem.tags or {}) do table.insert(tags, k) end
			-- PoB 1.0 data renamed SkillType.Damage ("skill hits", id 7) to SkillType.Hit. The engine reads "Damage"
			-- (main-skill and minion filters, defence buffs), so a skill typed Hit lists both names.
			local hasHit, hasDamage = false, false
			for _, t in ipairs(types) do hasHit = hasHit or t == "Hit"; hasDamage = hasDamage or t == "Damage" end
			if hasHit and not hasDamage then table.insert(types, "Damage") end
			table.sort(types); table.sort(weapons); table.sort(tags)
			local lvl = ge.levels and (ge.levels[20] or ge.levels[#ge.levels])
			table.insert(out, {
				name = gem.name, id = ge.id, types = types, weapons = weapons, tags = tags,
				spirit = lvl and lvl.spiritReservationFlat or 0,
				-- Not a gem anyone can socket: granted by an item, or by a passive / ascendancy node (Virtuous Barrier).
				from_item = (ge.fromItem or ge.fromTree) and true or false,
				from_tree = ge.fromTree and true or false,
				tier = gem.Tier, str = gem.reqStr, dex = gem.reqDex, int = gem.reqInt,
				-- character level the gem can first be used at (its level 1 requirement): leveling skills (leveling.py)
				-- (PoE 2: a gem of tier T is first cut at gem level T, so its requirement at level T)
				unlock = ge.levels and ge.levels[math.max(gem.Tier or 1, 1)] and ge.levels[math.max(gem.Tier or 1, 1)].levelRequirement or 0,
			})
		end
	end
	table.sort(out, function(a, b) return a.name < b.name or (a.name == b.name and a.id < b.id) end)
	return { skills = out }
end

-- Base cast time and cooldown of gems by name (what Cast on X uses for its energy: base, not modified, cast time).
function handlers.gem_info(cmd)
	local out = {}
	for _, name in ipairs(cmd.names or {}) do
		for _, gem in pairs(data.gems) do
			if gem.name == name and gem.grantedEffect then
				local ge = gem.grantedEffect
				local lvl = ge.levels and (ge.levels[cmd.level or 20] or ge.levels[#ge.levels]) or {}
				out[name] = { cast_time = ge.castTime or 0, cooldown = lvl.cooldown, types = {}, req_level = lvl.levelRequirement,
					support = (ge.support or (gem.tags and gem.tags.support)) and true or false }
				for k in pairs(ge.skillTypes or {}) do
					for n, v in pairs(SkillType) do if v == k then table.insert(out[name].types, n) end end
				end
				break
			end
		end
	end
	return { gems = out }
end

-- Keystones on the passive tree (not ascendancy ones): what a build can be made around.
function handlers.list_keystones(cmd)
	local out = {}
	for _, node in pairs(build.spec.nodes) do
		if node.type == "Keystone" and not node.ascendancyName and node.dn then
			table.insert(out, { name = node.dn, text = table.concat(node.sd or {}, " / ") })
		end
	end
	table.sort(out, function(a, b) return a.name < b.name end)
	return { keystones = out }
end

function handlers.list_classes(cmd)
	-- An ascendancy with no start node in the tree can't be taken (PoB dev's 1.0 tree, 2026-12-11: Abyssal Lich has
	-- 13 passives but no startNodeId, so it spent 0 points): left out, so searches never build on it.
	local classes = {}
	for _, class in pairs(build.spec.tree.classes) do
		local asc = {}
		for id, a in pairs(class.classes) do
			-- PoB allocates the ascendancy through its startNodeId (0.5's Abyssal Lich starts on a node named Lich).
			if id ~= 0 and a.name and a.startNodeId and build.spec.nodes[a.startNodeId] then table.insert(asc, a.name) end
		end
		table.insert(classes, { name = class.name, ascendancies = asc })
	end
	return { classes = classes }
end

-- Everything a game update can change, each entry with a stable text form that Python hashes, so
-- tools/catalog_diff.py can list what PoB 1.0 added, removed or reworked (gems, uniques, bases, tree).
local function ser(v, depth)
	depth = depth or 0
	local t = type(v)
	if t == "table" then
		if depth > 6 then return "{...}" end
		local keys = {}
		for k in pairs(v) do table.insert(keys, k) end
		table.sort(keys, function(a, b) return tostring(a) < tostring(b) end)
		local parts = {}
		for _, k in ipairs(keys) do
			local sv = ser(v[k], depth + 1)
			if sv then table.insert(parts, tostring(k) .. "=" .. sv) end
		end
		return "{" .. table.concat(parts, ",") .. "}"
	elseif t == "number" or t == "boolean" then return tostring(v)
	elseif t == "string" then return string.format("%q", v)
	end
	return nil   -- functions and userdata say nothing stable
end

function handlers.catalog_snapshot(cmd)
	local gems, uniques, bases, nodes = {}, {}, {}, {}
	for _, gem in pairs(data.gems) do
		local ge = gem.grantedEffect
		if gem.name and gem.name ~= "" then
			local lvl = ge and ge.levels and (ge.levels[20] or ge.levels[#ge.levels])
			table.insert(gems, { name = gem.name, support = (gem.tags and gem.tags.support) and true or false,
				tags = gem.tagString or "", text = ser({ ge and ge.stats, ge and ge.constantStats, lvl,
				ge and ge.skillTypes, ge and ge.statMap and true, gem.reqStr, gem.reqDex, gem.reqInt }) or "" })
		end
	end
	for _, item in pairs(main.uniqueDB.list) do
		table.insert(uniques, { name = item.name, text = item.raw or "" })
	end
	for name, base in eachItemBase() do
		if not base.hidden then
			-- PoB #2652 adds id / name / implicitLines to every base: left out, so a snapshot from an older PoB
			-- doesn't read as 1,500 reworked bases (only real number changes should show).
			local plain = {}
			for k, v in pairs(base) do
				if k ~= "id" and k ~= "name" and k ~= "implicitLines" then plain[k] = v end
			end
			table.insert(bases, { name = name, type = base.type, subType = base.subType, text = ser(plain) or "" })
		end
	end
	local tree = build.spec.tree
	local counts = {}
	for _, node in pairs(tree.nodes) do
		local kind = node.type or "Normal"
		counts[kind] = (counts[kind] or 0) + 1
		if node.dn and (kind == "Notable" or kind == "Keystone" or node.ascendancyName) then
			table.insert(nodes, { name = node.dn, type = kind, asc = node.ascendancyName,
				text = table.concat(node.sd or {}, " / ") })
		end
	end
	return { gems = gems, uniques = uniques, bases = bases,
		tree = { version = build.spec.treeVersion, counts = counts, nodes = nodes } }
end

function handlers.list_uniques(cmd)
	local list = {}
	for _, item in pairs(main.uniqueDB.list) do
		if not cmd.type or (item.type and item.type:lower() == cmd.type:lower()) then
			local parsed = newItem(item.raw)
			table.insert(list, { name = item.name, base = item.baseName, type = item.type, raw = item.raw,
				level = parsed.requirements and parsed.requirements.level or 0,
				subType = parsed.base and parsed.base.subType })
		end
	end
	-- Sorted (2026-12-17): pairs() order shifts with unrelated Lua edits, and the gear search breaks ties by list order
	-- (a never-called wrapper edit flipped the Flameblast Gemling Uber build 3.97M <-> 0.42M boss DPS).
	table.sort(list, function(a, b)
		if a.name ~= b.name then return a.name < b.name end
		return a.raw < b.raw
	end)
	return { uniques = list }
end


-- Trade site link for an item: the official PoE 2 trade search, pre-filled with the item's base and its
-- affixes at a minimum just under the planned values (or the unique's name). Uses PoB's own "Buy similar"
-- mapping from mod text to trade stat ids (Data/TradeSiteStats.lua), and packs the query into the link
-- itself, so nothing is sent to GGG's servers: the player's browser opens the search.
local buySimilar
function handlers.trade_query(cmd)
	if not buySimilar then
		buySimilar = LoadModule("Classes/CompareBuySimilar")
	end
	local item = newItem(cmd.raw)
	local q = { status = { option = "available" }, stats = { { type = "and", filters = {} } } }
	local isUnique = item.rarity == "UNIQUE" or item.rarity == "RELIC"
	if isUnique then
		q.name, q.type = item.title, item.baseName
	else
		q.type = item.baseName
		local entries = buySimilar.addModEntries(item, {
			{ list = item.implicitModLines, type = "implicit" },
			{ list = item.explicitModLines, type = "explicit" },
		})
		local scale = cmd.slack or 0.9
		for _, e in ipairs(entries) do
			local function filter(id)
				local f = { id = id }
				if e.isOption then
					f.value = { min = e.value, max = e.value }
				elseif e.value then
					local v = math.floor(e.value * scale * 100 + 0.5) / 100
					f.value = e.invert and { max = -v } or { min = v }
				end
				return f
			end
			if #e.tradeIds == 1 then
				table.insert(q.stats[1].filters, filter(e.tradeIds[1]))
			elseif #e.tradeIds > 1 then
				local count = { type = "count", value = { min = 1 }, filters = {} }
				for _, id in ipairs(e.tradeIds) do table.insert(count.filters, filter(id)) end
				table.insert(q.stats, count)
			end
		end
	end
	-- The query goes back as JSON; Python gzips and base64url-encodes it into the link (PoB's Deflate()
	-- belongs to its graphics layer, which isn't loaded headless).
	return { query = { query = q, sort = { price = "asc" } } }
end

-- patch: the game version PoB's data is for (its newest passive tree, "0_5"); saved builds are labelled with it.
reply({ ok = true, ready = true, version = launch.versionNumber, patch = latestTreeVersion })
for line in io.stdin:lines() do
	local okDecode, cmd = pcall(json.decode, line)
	if not okDecode or type(cmd) ~= "table" then
		reply({ ok = false, error = "bad json" })
	else
		local handler = handlers[cmd.cmd]
		if not handler then
			reply({ ok = false, error = "unknown cmd: " .. tostring(cmd.cmd) })
		else
			local ok, res = pcall(handler, cmd)
			if ok then
				res.ok = true
				reply(res)
			else
				reply({ ok = false, error = tostring(res) })
			end
		end
	end
end
