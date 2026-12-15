-- Shield Summon hero weapons, v2 (2026-12-15): detailed Creator Store meshes, not parts.
-- v1 built them from blocks; zaiyh: "Those models aren't detailed enough" (lab/lessons.md 2026-12-15).
-- Each is a Model in ServerStorage.SS_Weapons whose PIVOT IS THE GRIP, +Y = up the weapon, shield face toward -Z
-- (same frame as v1, so GateStills' hold()/onBack() offsets still apply). Shield.GemCore.GemLight: brightness 0 -> 0.6.
--
-- Step 1 (InsertService is blocked in edit scripts): insert these with the Studio MCP insert_asset tool into
-- workspace.WeaponCand, named as here:
--   shield_c 15888685608     "Shield PBR" (weathered planks, iron rim, boss in front, leather strap behind)
--   sword_a  18659105569     "Medieval Sword by xdyTokyou" (4 meshes, baked textures)
--   spear_a  5659342504      "Spear PBR" (ornate etched head, gold bands)
--   bow_c    82137658715480  recurve bow + string (2 meshes)
--   quiver_b 102279787785763 "Quiver with arrows" (stitched leather tube, fletched arrows)
-- Step 2: run this file (scripts/roblox/run_luau.py). It orients, scales and pivots them, adds the shield's green
-- gem and writes ServerStorage.SS_Weapons. Then delete workspace.WeaponCand.
local SS = game:GetService("ServerStorage")
local C = workspace:FindFirstChild("WeaponCand")
assert(C, "insert the candidates into workspace.WeaponCand first (see header)")
local old = SS:FindFirstChild("SS_Weapons"); if old then old:Destroy() end
local root = Instance.new("Folder"); root.Name = "SS_Weapons"

local function parts(m) local t = {} for _, p in m:GetDescendants() do if p:IsA("BasePart") and p.Name ~= "LblAnchor" then t[#t + 1] = p end end return t end
local function box(ps) -- world bbox of parts
	local mn, mx = Vector3.one * 1e9, -Vector3.one * 1e9
	for _, p in ps do local s = p.Size / 2
		for _, a in { -1, 1 } do for _, b in { -1, 1 } do for _, c in { -1, 1 } do
			local w = p.CFrame * Vector3.new(s.X * a, s.Y * b, s.Z * c); mn = mn:Min(w); mx = mx:Max(w)
		end end end end
	return mx - mn, mn, mx
end
local function take(name, keep) -- clone a candidate's parts (meshes + their looks), anchored, no collisions
	local src = C:FindFirstChild(name); assert(src, name .. " missing in WeaponCand")
	local m = Instance.new("Model")
	for _, p in parts(src) do if not keep or keep(p) then local q = p:Clone()
		for _, d in q:GetChildren() do if not (d:IsA("SurfaceAppearance") or d:IsA("Decal") or d:IsA("Texture") or d:IsA("SpecialMesh")) then d:Destroy() end end
		q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.CanTouch = false; q.Massless = true; q.Parent = m end end
	return m
end
-- turn m about its bbox centre to the rotation with the lowest score(parts)
local ROTS = {}
for _, a in { 0, 90, 180, 270 } do for _, b in { 0, 90, 180, 270 } do for _, c in { 0, 90, 180, 270 } do ROTS[#ROTS + 1] = CFrame.Angles(math.rad(a), math.rad(b), math.rad(c)) end end end
local function orient(m, score)
	local ps = parts(m); local _, mn, mx = box(ps); local ctr = (mn + mx) / 2
	local base = {} for i, p in ps do base[i] = p.CFrame end
	local function put(r) for i, p in ps do p.CFrame = CFrame.new(ctr) * r * CFrame.new(-ctr) * base[i] end end
	local best, bs
	for _, r in ROTS do put(r); local s = score(ps); if not bs or s < bs - 1e-4 then bs = s; best = r end end
	put(best)
end
local function fit(m, longest) local s = box(parts(m)); m:ScaleTo(m:GetScale() * longest / math.max(s.X, s.Y, s.Z)) end
local function centre(ps) local _, mn, mx = box(ps) return (mn + mx) / 2 end

-- SHIELD: thin axis on Z, the boss (front) toward -Z, 3.6 across
do
	local m = take("shield_c"); m.Name = "Shield"
	orient(m, function(ps) return (box(ps)).Z end)
	fit(m, 3.6)
	local ps = parts(m); local _, mn, mx = box(ps); local ctr = (mn + mx) / 2
	-- the boss bulges past the planks: cast at the centre from both sides; the side whose hit is further out is the front
	m.Parent = workspace; for _, p in ps do p.CanQuery = true end   -- rays skip CanQuery=false parts
	local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = ps
	local function hit(fromZ) local r = workspace:Raycast(Vector3.new(ctr.X, ctr.Y, fromZ), Vector3.new(0, 0, ctr.Z - fromZ) * 2, rp) return r and r.Position.Z end
	local zNeg, zPos = hit(ctr.Z - 5), hit(ctr.Z + 5)
	assert(zNeg and zPos, "shield ray missed")
	if (zPos - ctr.Z) > (ctr.Z - zNeg) then -- boss faces +Z: turn it round
		for _, p in ps do p.CFrame = CFrame.new(ctr) * CFrame.Angles(0, math.pi, 0) * CFrame.new(-ctr) * p.CFrame end
		zNeg = hit(ctr.Z - 5)
	end
	for _, p in ps do p.CanQuery = false end
	-- the gem, set into the boss (clue 1: it hums and glows; GateStills drives GemCore.GemLight)
	local g = Instance.new("Part"); g.Name = "Gem"; g.Shape = Enum.PartType.Ball; g.Size = Vector3.one * 0.58
	g.Material = Enum.Material.Glass; g.Color = Color3.fromRGB(20, 210, 95); g.Transparency = 0.05; g.Reflectance = 0.25
	g.CFrame = CFrame.new(ctr.X, ctr.Y, zNeg - 0.08); g.Anchored = true; g.CanCollide = false; g.CanQuery = false; g.Massless = true; g.Parent = m
	local core = g:Clone(); core.Name = "GemCore"; core.Size = Vector3.one * 0.32; core.Material = Enum.Material.Neon
	core.Color = Color3.fromRGB(60, 255, 120); core.Transparency = 0; core.Reflectance = 0; core.Parent = m
	-- gold setting round the gem so it reads as a jewel in the boss, even in a wide (zaiyh: "make sure you put a gem in the shield")
	local ring = Instance.new("Part"); ring.Name = "GemSetting"; ring.Shape = Enum.PartType.Cylinder; ring.Size = Vector3.new(0.12, 0.82, 0.82)
	ring.Material = Enum.Material.Metal; ring.Color = Color3.fromRGB(212, 168, 60); ring.CFrame = CFrame.new(ctr.X, ctr.Y, zNeg + 0.02) * CFrame.Angles(0, math.rad(90), 0)
	ring.Anchored = true; ring.CanCollide = false; ring.CanQuery = false; ring.Massless = true; ring.Parent = m
	local L = Instance.new("PointLight"); L.Name = "GemLight"; L.Color = Color3.fromRGB(80, 255, 140); L.Range = 6; L.Brightness = 0; L.Shadows = false; L.Parent = core
	m.WorldPivot = CFrame.new(ctr + Vector3.new(0, -0.2, 0.55)) -- v1 frame: disc centre at pivot * CF(0, 0.2, -0.55)
	m.Parent = root
end

-- SWORD: blade up (+Y), 4.2 long; pivot = middle of the grip
do
	local m = take("sword_a"); m.Name = "Sword"
	orient(m, function(ps) local s = box(ps); local b, h
		for _, p in ps do if p.Name == "Blade" then b = p.Position elseif p.Name == "Handle" then h = p.Position end end
		return -s.Y + (b.Y < h.Y and 100 or 0) + s.Z end)
	fit(m, 4.2)
	m.WorldPivot = CFrame.new(m:FindFirstChild("Handle").Position)
	m.Parent = root
end

-- SPEAR: head up, 7.5 long; pivot at v1's grip height (0.35 of the length from the butt)
do
	local m = take("spear_a"); m.Name = "Spear"
	-- one mesh, so "head up" is checked by eye in the test still: it was inserted head up and orient() keeps the
	-- first rotation that wins (identity is tried first)
	orient(m, function(ps) local s = box(ps) return -s.Y + s.Z end)
	fit(m, 7.5)
	local _, mn, mx = box(parts(m))
	m.WorldPivot = CFrame.new((mn.X + mx.X) / 2, mn.Y + 0.35 * (mx.Y - mn.Y), (mn.Z + mx.Z) / 2)
	m.Parent = root
end

-- BOW: limbs on Y, the arc's depth on Z (v1 frame), 4.4 tall; pivot = the grip at its middle
do
	local m = take("bow_c"); m.Name = "Bow"
	orient(m, function(ps) local s = box(ps) return -s.Y * 10 + s.X end)
	fit(m, 4.4)
	m.WorldPivot = CFrame.new(centre(parts(m)))
	m.Parent = root
end

-- QUIVER: stitched leather tube, arrows up, 2.6 tall; pivot = its centre (onBack() places it)
do
	local m = take("quiver_b"); m.Name = "Quiver"
	orient(m, function(ps) local s = box(ps) return -s.Y end)
	fit(m, 2.6)
	m.WorldPivot = CFrame.new(centre(parts(m)))
	m.Parent = root
end

for _, m in root:GetChildren() do m:PivotTo(CFrame.new()) end
root.Parent = SS
local n = 0 for _, d in root:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
return "SS_Weapons v2 built: " .. n .. " parts in " .. #root:GetChildren() .. " models"
