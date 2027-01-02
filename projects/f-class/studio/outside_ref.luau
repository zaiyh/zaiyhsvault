-- OUTSIDE, Grandma's house under the city wall (s28 evening, s46 night, s107 s116 raid). Plan and reasons: places.md. House at 0 facing -z on its porch, wall from z 12, lane z -2..-30, long stair z -30..-82, gatehouse, palace.
-- _G.MOOD "eve" | "night" | "raid". Models old_town.py (sets ot_out, ot_near, ot_big, ot_street, ot_flame). Names: GM_ (her house) GM_Glow WASH_ TORCH_ LEFT_ (what the guards drop) SHEET_ STAIR_ WALL_ PAL_ S_
open("OUTSIDE") local RAID, EVE = _G.MOOD == "raid", _G.MOOD == "eve" local RN, BACK = Random.new(5), A(0, math.pi, 0)
local lib, tmp = {}, Instance.new("Folder") for _, set in { "ot_out", "ot_house", "ot_near", "ot_big", "ot_street", "ot_flame" } do for n, l in require(SS.Surface:Clone()).build(SS.MeshData[set], tmp) do lib[n] = l end end
local PM = require(SS.PaintedMesh:Clone()) for _, set in { "city_kit", "toby_chair" } do for n, l in PM.build(SS.MeshData[set], tmp) do if not lib[n] then lib[n] = l end end end
local function M(key, as, cf, k, mat, col) k = k or 1 for _, q in lib[key] or error("no model " .. key) do local p = q:Clone() p.Name = as p.Anchored = true p.CanCollide = false p.Size *= k p.CFrame = CF(O) * cf * CF(q:GetAttribute("Mid") * k) if mat then p.Material = mat end if col then p.Color = col end p.Parent = K end end
local function P(n, size, cf, col, mat) local p = B(n, 0, 1, 0, 1, 0, 1, col, mat) p.Size = size p.CFrame = CF(O) * cf return p end
local function glass(key, as, cf, k, hero, odds) for i, s in { "_pane", "_paneb" } do if lib[key .. s] then local w, on = RN:NextNumber(), hero or RN:NextNumber() < (odds or .6) M(key .. s, as, cf, k, on and MT.Neon or MT.SmoothPlastic, on and (hero and C(240, 150, 66) or C(128, 72, 34):Lerp(C(172, 118, 66), w)) or C(38, 50, 84)) end end end
-- GROUND
B("Field", -260, 260, -4, -.5, -260, 14, C(66, 78, 76), MT.Grass) B("Lanes", -60, 60, -3, -.1, -96, 13, C(112, 102, 92), MT.Ground) M("street", "STREET_", CF(0, 0, -16)) M("street", "STREET_", CF(0, -.02, 12))
-- HER HOUSE on the porch, her things
local HC = CF(0, 1.42, 0) * A(0, rad(-3), rad(-5)) M("porch", "GM_Porch", CF(0, 0, 0)) M(RAID and "smashed" or "crooked", "GM_", HC) glass(RAID and "smashed" or "crooked", "GM_Pane", HC, 1, true)
light("PointLight", "GM_Glow", -1.9, 6.4, -9.4, EVE and 2.4 or RAID and .9 or 1.7, 17, C(255, 186, 104), true) light("SpotLight", "GM_Pool", -1, 11, -7.5, EVE and 3 or RAID and .8 or 1.7, 26, C(255, 180, 98), true, 100, V(-1, 0, -13))
if not RAID and not EVE then light("PointLight", "GM_Face", -4.6, 4.9, -14.6, 1.5, 9, C(255, 190, 122), false) end   -- s46: the lit window reaches the boy on the steps
M("bed", "GM_Bed", CF(5.0, .05, -11.2) * A(0, rad(4), 0))
M("toby_chair", "GM_Chair", RAID and CF(6.3, .75, -15.6) * A(rad(78), rad(40), 0) or CF(3.9, 1.5, -6.9) * A(0, rad(152), 0), .8)
-- WASHING: one line beside the lane, broadside to the stair so it slides past in s28
local a, b = V(-12.6, 6.9, -22.6), V(-3.6, 6.9, -20.6) M("post", "WASH_Post", CF(a.X, .2, a.Z) * A(0, rad(102), 0)) M("post", "WASH_Post", RAID and CF(b.X, .3, b.Z) * A(rad(84), rad(65), 0) or CF(b.X, 0, b.Z) * A(0, rad(102), 0))
if not RAID then local last for i = 0, 16 do local u = i / 16 local p = a:Lerp(b, u) - V(0, 3.4 * u * (1 - u), 0) if last then P("WASH_Line", V(.05, .05, (p - last).Magnitude), CFrame.lookAt((last + p) / 2, p), C(190, 178, 150), MT.Fabric) end last = p end
	local dir = CFrame.lookAt(a, b) * A(0, rad(90), 0) local yaw = dir - dir.Position for _, q in { { "sheetw", .22 }, { "shirt", .5 }, { "sock", .66 }, { "apron", .8 } } do local u = q[2] local p = a:Lerp(b, u) - V(0, 3.4 * u * (1 - u), 0) M(q[1], "WASH_" .. q[1], CF(p) * yaw * A(rad(RN:NextNumber(-7, 7)), 0, 0)) end
else M("heap", "WASH_Heap", CF(-6.2, .12, -18.4) * A(0, rad(35), 0), 1.1) end
-- NEIGHBOURS: every house lit, hers the brightest
for _, q in { { "h_e", 18.5, -1, 8 }, { "h_b", -18, -1.5, -6 }, { "h_d", 18, -19, 90 }, { "h_a", -18.5, -20, -90 } } do local cf = CF(q[2], .2, q[3]) * A(0, rad(q[4]), 0) M(q[1], "HOUSE_", cf) glass(q[1], "PANE_", cf, 1, false) local p = cf * CF(0, 6, -9) light("PointLight", "HOUSE_Spill", p.X, p.Y, p.Z, .4, 12, C(255, 170, 92), false) end
for i, q in { { "f_b", 35, -3, 0 }, { "f_c", -36, -3, 0 }, { "f_d", 36, -22, 90 }, { "f_a", -37, -23, -90 }, { "f_c", 52, -12, 90 }, { "f_b", -54, -12, -90 } } do local cf = CF(q[2], .2, q[3]) * A(0, rad(q[4]), 0) M(q[1], "HOUSE_", cf) glass(q[1], "PANE_", cf, 1, false) end
-- THE WALL behind her, towers
for i = -3, 3 do M("wallseg", "WALL_", CF(i * 24 + 6, 0, 13.5)) end for _, x in { -30, 30, 78, -78 } do M("wtower", "WALL_", CF(x, 0, 14)) glass("wtower", "PAL_Pane", CF(x, 0, 14), 1, true) end
-- THE LONG STAIR, terraces, GATEHOUSE, PALACE over it
M("stair", "STAIR_", CF(0, 0, -30) * BACK) for _, s in { -1, 1 } do for j, q in { { -54, -32, 8 }, { -82, -54, 19 } } do B("Terrace", math.min(s * 8.8, s * 64), math.max(s * 8.8, s * 64), -1, q[3], q[1], q[2], C(132, 128, 124), MT.Cobblestone) for i = 0, 2 do local key = ({ "f_a", "f_d", "f_b", "f_c" })[(i + j + (s > 0 and 1 or 0)) % 4 + 1] local cf = CF(s * (19 + i * 18), q[3], (q[1] + q[2]) / 2 + 1) * BACK M(key, "HOUSE_", cf, .96) glass(key, "PANE_", cf, .96, false) end end end
B("Terrace", -64, 64, 20, 34, -130, -82, C(150, 146, 140), MT.Cobblestone) local GC = CF(0, 34, -83) * BACK M("gatehouse", "PAL_Gate", GC) glass("gatehouse", "PAL_Pane", GC, 1, true) for _, s in { -1, 1 } do M("wallseg", "PAL_Wall", CF(s * 25, 4, -86) * BACK) M("wallseg", "PAL_Wall", CF(s * 49, 4, -86) * BACK) end
local PC = CF(0, 82, -150) * BACK B("PAL_Base", -46, 46, 20, 62, -190, -128, C(120, 118, 124), MT.Slate) M("cliff", "PAL_Rock", PC) M("palace", "PAL_", PC) glass("palace", "PAL_Pane", PC, 1, true) M("gold_s", "S_", PC * CF(0, 49.3, 28), 1.35, MT.SmoothPlastic) for _, s in { -1, 1 } do light("SpotLight", "S_Light", s * 14, 138, -153, 4, 60, C(255, 226, 150), false, 60, V(0, 146, -178)) end
light("PointLight", "GATE_Glow", 0, 40, -79, 1.6, 22, C(255, 196, 110), false)
for i = 0, 25, 4 do for _, s in { -1, 1 } do local y, z = 1.31 * (i + 1) + 5.6, -31 - i * 2 M("flame", "STAIR_Flame", CF(s * 7.95, y - .05, z) * A(0, i + s, 0), 1.1, MT.Neon, C(255, 240, 226)) light("PointLight", "STAIR_Glow", s * 7.4, y + 1, z, EVE and .6 or .8, 13, C(255, 170, 84), false) end end
for _, s in { -1, 1 } do local cf = CF(s * 7.6, .3, -27) * A(0, rad(s * 90), 0) if not RAID then M("lamp", "LAMP_", cf) glass("lamp", "LAMP_Pane", cf, 1, false, 1) light("PointLight", "LAMP_Glow", s * 6.6, 6.4, -27, .5, 12, C(255, 184, 104), false) end end
-- RAID: a ring of torches stuck in the lane, the door in pieces, the red sheet, and what the guards leave behind
if RAID then for i, q in { { -6.3, -10.8 }, { -6.9, -14.6 }, { -5.6, -19.4 }, { 7.9, -9.2 }, { 6.6, -14.9 }, { 5.3, -19.8 } } do local cf = CF(q[1], .1, q[2]) * A(rad(RN:NextNumber(-7, 7)), i, rad(RN:NextNumber(-7, 7))) M("g_torch", "TORCH_" .. i, cf) M("flame", "TORCH_Flame" .. i, cf * CF(0, 6.5, 0), 1.35, MT.Neon, C(255, 240, 226)) local p = cf * CF(0, 7.4, 0) light("PointLight", "TORCH_Glow" .. i, p.X, p.Y, p.Z, .55, 15, C(255, 170, 76), i % 3 == 1) end
	M("doorleaf", "GM_Door", CF(-2.3, .25, -13.4) * A(0, rad(24), 0))
	M("heap", "SHEET_", CF(1.9, .14, -16.2) * A(0, rad(-20), 0), 1.35, nil, C(196, 30, 34))
	for i, q in { { "g_helm", 3.6, -11.9, 40 }, { "g_helm", -4.4, -20.4, 200 }, { "g_helm", 5.4, -23.4, 110 }, { "g_spear", 2.6, -20.6, 62 }, { "g_spear", -5.4, -15.2, -25 }, { "g_spear", 4.6, -26.4, 100 }, { "g_boot", .6, -23.6, 150 } } do M(q[1], "LEFT_" .. i, CF(q[2], .14, q[3]) * A(0, rad(q[4]), 0)) end end
-- LIGHT
local at = game.Lighting:FindFirstChildOfClass("Atmosphere") or Instance.new("Atmosphere", game.Lighting)
if EVE then grade({ clock = 18.02, lat = 20, sun = 1.6, sunc = C(150, 168, 236), amb = C(92, 98, 150), out = C(122, 130, 190), env = .4, exp = .42, tint = C(232, 232, 255), con = .16, sat = .12, bloom = { .5, 24, 1.5 } }) at.Density = .24 at.Offset = 0 at.Haze = .5 at.Color = C(96, 104, 168) at.Decay = C(70, 72, 130)
else grade({ clock = 18.3, lat = 20, sun = 1.6, sunc = C(150, 176, 240), amb = C(74, 88, 140), out = C(98, 116, 178), env = .3, exp = .36, tint = C(228, 232, 255), con = .18, sat = .12, bloom = { .5, 24, 1.5 } }) at.Density = .2 at.Offset = 0 at.Haze = .4 at.Color = C(60, 76, 130) at.Decay = C(40, 50, 90) end
return "OUTSIDE " .. _G.MOOD .. " " .. #K:GetChildren()
