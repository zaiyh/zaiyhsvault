-- Look samples: cast and props placed for the planned shots, axes of reel.py (x east, y north, z up). pose("s1"). Yaw = the heading a person faces, 0 north, 90 east.
local SS = game.ServerStorage local R, F, Mood = require(SS.Rig:Clone()), require(SS.Faces:Clone()), require(SS.Mood:Clone()) local V, CF, A, rad, C = Vector3.new, CFrame.new, CFrame.Angles, math.rad, Color3.fromRGB local M, K = {}, SS.PieKit
local O, Act, Pr
local function W(x, y, z) return CF(O + V(x, z, -y)) end
local function who(n, x, y, z, yaw, face, id) local r = SS.Cast[n]:Clone() r.Name = id or n r.Parent = Act local k = r:GetScale() R.at(r, W(x, y, z) * A(0, rad(-yaw), 0) * CF(0, 3 * k, 0)) F.set(r, face or "calm") return r end
local function prop(n, cf, k, tint) local m = K[n]:Clone() m.WorldPivot = CF() m.Parent = Pr if k and k ~= 1 then m:ScaleTo(k) end m:PivotTo(cf) for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true p.CanCollide = false if p.Material == Enum.Material.Fabric then p.Material = Enum.Material.SmoothPlastic end if tint then p.Color = tint end end end return m end
local function part(n, s, cf, col, mat, sh) local p = Instance.new("Part") p.Name = n p.Size = s p.CFrame = cf p.Color = col p.Material = mat or Enum.Material.SmoothPlastic p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 if sh then p.Shape = sh end p.Parent = Pr return p end
local function to(r, k, x, y, z) return R.reach(r, k, W(x, y, z).Position) end
local function glow(x, y, z, b, range, col) local p = part("Glow", V(.1, .1, .1), W(x, y, z), C(255, 60, 50)) p.Transparency = 1 local l = Instance.new("PointLight") l.Brightness = b l.Range = range l.Color = col or C(255, 60, 46) l.Shadows = false l.Parent = p end
local function smooth(P) local q = {} for i = 1, #P - 1 do local a, b, c, d = P[math.max(i - 1, 1)], P[i], P[i + 1], P[math.min(i + 2, #P)] for k = 0, 7 do local t = k / 8 local o = {} for j = 1, 3 do o[j] = .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ^ 3) end table.insert(q, o) end end table.insert(q, P[#P]) return q end
local function thread(P, w) P = smooth(P) for i = 1, #P - 1 do local a, b = W(unpack(P[i])).Position, W(unpack(P[i + 1])).Position part("Thread", V(w, w, (a - b).Magnitude + w * .5), CFrame.lookAt((a + b) / 2, b), C(255, 44, 48), Enum.Material.Neon) end end
local function watch(r, k) local a = r[k] return prop("gold_watch", a.CFrame * CF(0, -.62 * r:GetScale(), 0) * A(0, k == "Left Arm" and math.pi / 2 or -math.pi / 2, 0), 1.02) end
local function box(x, y, h) for _, q in { { 1.7, h, 1.7, 0 } } do part("StepBox", V(q[1], h, q[3]), W(x, y, h / 2), C(176, 122, 76), Enum.Material.Wood) end end
local BROWN = C(186, 104, 62) local TOP = 2.44
local function pie(kind, x, y, z, turn, tin, k) prop(kind, W(x, y, z + .05) * A(0, rad(turn or 0), 0), k) prop("pie_tin", W(x, y, z), k, tin) end
local function boyAtTable(face) box(-2.75, 0, .7) return who("Boy", -2.7, 0, .7, 90, face) end
M.S = {
	s1 = function() local b = boyAtTable("bite") pie("pie_cut", -.45, 1.05, TOP, 150, BROWN) prop("pie_slice", W(-1.98, .02, 3.78) * A(0, rad(156), 0), .85) to(b, "LA", -1.5, .9, 3.7) glow(-1.7, -.1, 3.6, .7, 3.5) end,
	s4 = function() local b = who("Boy", -2.7, 0, -.15, 90, "full") pie("pie_cut", .2, -.95, TOP, 0, BROWN) end,
	s6 = function() local b = boyAtTable("full") R.at(b, W(-3, 1.62, .7) * A(0, rad(-90), 0) * CF(0, 2.4, 0)) local f = who("Finch", 3.1, -.5, 0, 270, "worried") for _, k in { "RA", "LA" } do R.j(f, k, 62, -22) end pie("pie_cut", -.35, -.6, TOP, -80, BROWN) end,
	s12 = function() boyAtTable("happy") for i, q in { { 3.4, .2 }, { 6.2, -.3 }, { 9.0, .1 }, { 12.4, -.2 }, { 15.6, .4 }, { 19, 1.0 }, { 22.4, 1.8 }, { 26, 2.6 } } do local out = q[1] > 11 and -.35 or 0 local t = who("T" .. i, q[1], q[2], out, 270, "guilty") for _, k in { "RA", "LA" } do R.j(t, k, 78, -8) end pie("pie_whole", q[1] - 1.75, q[2], out + 3.35, i * 40, nil, .7) end end,
	s3 = function() local b = who("Boy", 0, -2.4, 0, 180, "wide") R.j(b, "RL", 38, 0) R.j(b, "LL", -38, 0) R.j(b, "RA", 62, -10) R.j(b, "LA", 10, 72) prop("money_sack", W(2.5, -2.2, 1.35), .8) end,
	s5 = function() local b = who("Finch", 0, -.6, 0, 180, "wide") R.j(b, "RL", 38, 0) R.j(b, "LL", -38, 0) R.j(b, "RA", 62, -10) R.j(b, "LA", 10, 72) prop("money_sack", W(3.3, -.4, 2.1), 1) end,
	s7 = function() local f = who("Finch", .75, 0, 0, 270, "daze") to(f, "RA", -1.2, 1.0, 3) to(f, "LA", -1.2, -1.0, 3) prop("pie_tin", W(-1.9, 0, TOP), 1, BROWN) part("Fill", V(.1, 1.9, 1.9), W(-1.9, 0, TOP + .4) * A(0, 0, math.pi / 2), C(255, 50, 44), Enum.Material.Neon, Enum.PartType.Cylinder) thread({ { -.1, -.1, 5.9 }, { -.6, -.5, 6.5 }, { -1.4, -.9, 6.2 }, { -2.0, -.5, 5.3 }, { -1.6, .2, 4.5 }, { -2.0, .15, 3.6 }, { -1.9, 0, 2.9 } }, .055) end,
	s14 = function() local b = who("Bell", 0, -2, 0, 0, "prim") R.j(b, "RL", 78, 0) R.j(b, "RA", -40, 20) R.j(b, "LA", -30, 16) prop("duck", W(0, 2.1, 2.7) * A(rad(-24), rad(180), 0) * CF(0, 0, 0)) end,
	s16 = function() part("StoolTop", V(1.9, .25, 1.7), W(3.4, 4.3, 3.95), C(168, 118, 78), Enum.Material.Wood) for _, x in { -.75, .75 } do for _, y in { -.65, .65 } do part("StoolLeg", V(.22, 3.9, .22), W(3.4 + x, 4.3 + y, 1.95), C(112, 74, 48), Enum.Material.Wood) end end part("StoolBar", V(1.5, .16, 1.3), W(3.4, 4.3, 1.4), C(112, 74, 48), Enum.Material.Wood)
		local b = who("Boy", 3.4, 4.3, 4.08, 0, "scared") R.j(b, "NK", 0, 70) prop("pie_whole", W(2.7, 6.3, 8.0) * A(0, 0, rad(8)) * A(rad(10), 0, 0)) prop("pie_tin", W(2.7, 6.3, 7.95) * A(0, 0, rad(8)) * A(rad(10), 0, 0)) to(b, "RA", 3.3, 6.0, 7.9) to(b, "LA", 2.7, 5.9, 5.9) glow(1.9, 5.0, 8.2, .35, 5, C(255, 196, 150)) end,
	s17 = function() pie("pie_whole", 0, 0, TOP, 20) prop("pie_card_blank", W(.25, .25, TOP + .6) * A(0, rad(-45), 0), .62) glow(-.8, -.8, 5, .55, 6, C(255, 206, 160)) end,
	s19 = function() local X, Y = -14, 16.9 local b = who("Boy", X, Y - 2.9, -.1, 0, "laugh") R.j(b, "RA", 120, 10) R.j(b, "LA", 50, 20) prop("biscuit", W(X, Y + 1.9, 1.35) * A(rad(26), 0, 0)) part("Crust", V(.32, .3, .8), W(X, Y + .25, 4.35) * A(rad(40), 0, 0), C(226, 164, 88)) end,
	s20 = function() local b = who("Boy", 1.2, .55, -.02, 12, "sad") R.at(b, W(1.2, .45, .84 - .8 * .98 + .4) * A(0, rad(-12), 0) * CF(0, 2.4, 0)) for _, k in { "RL", "LL" } do R.j(b, k, 88, 3) end for _, k in { "RA", "LA" } do R.j(b, k, 48, -14) end end,
	s29 = function() local d = who("Dad", .9, .4, 0, 270, "sad") R.j(d, "RA", 58, -6) R.j(d, "NK", 18, 0)
		local K, N = C(17, 19, 25), Enum.Material.Neon local function b(x, y, z, sx, sy, sz, c, m) return part("Car", V(sx, sz, sy), W(x, y, z), c or K, m) end
		b(.2, -17, 1.9, 7.4, 13, 2.3) b(.2, -18.5, 3.9, 6.2, 6.4, 1.9) b(.2, -10.4, 1.0, 7.6, .5, .6, C(40, 43, 52)) for _, x in { -2.9, 3.3 } do b(x, -13, .9, 1.0, 1.8, 1.8, C(10, 10, 13)) end
		b(-2.3, -10.46, 2.15, 1.35, .14, .95, C(255, 238, 200), N) b(2.7, -10.46, 2.15, 1.35, .14, .95, C(96, 92, 84)) b(2.6, -10.37, 2.2, .06, .04, .9, C(20, 20, 24)) b(2.85, -10.37, 2.0, .5, .04, .06, C(20, 20, 24))
		glow(-2.3, -8.6, 3.4, .7, 16, C(255, 230, 184)) end,
	s34 = function() part("Chair", V(1.9, .2, 1.8), W(0, 3.5, 1.2), C(168, 118, 78), Enum.Material.Wood) local d = who("Dad", 0, 3.4, -.75, 150, "delight") for _, k in { "RL", "LL" } do R.j(d, k, 88, 4) end pie("pie_cut", .5, .3, TOP, 80) to(d, "RA", .9, 2.0, 3.6) watch(d, "Left Arm") prop("big_fork", W(.75, 1.7, 3.85) * A(0, rad(-160), 0) * A(rad(60), 0, 0), 1.1) end,
	s35 = function() local b = who("Boy", 0, -3.1, .7, 0, "terror") box(0, -3.15, .7) to(b, "RA", .95, -1.5, 2.95) local d = who("Dad", -1.55, 4.0, 0, 180, "delight") pie("pie_cut", .15, -.7, TOP, 80) to(d, "LA", .1, 2.2, 3.35) watch(d, "Left Arm") prop("big_fork", W(.1, .5, 3.3) * A(rad(0), rad(6), 0), 1.35) glow(.4, -1.2, 3.5, .7, 4) end,
}
function M.pose(n) local mood = M.MOOD[n] O = Mood.SETS[mood].at or Vector3.zero Act, Pr = R.stage() M.S[n]() Mood.set(mood) return n end
M.MOOD = { s1 = "DAY", s4 = "DAY", s6 = "DAY", s12 = "DAY", s3 = "BANK", s5 = "BANK", s7 = "OVEN", s14 = "POND", s16 = "NIGHT", s17 = "NIGHT", s19 = "GOLD", s20 = "GREY", s29 = "ROAD", s34 = "MORNING", s35 = "MORNING" }
function M.begin(mood) O = Mood.SETS[mood].at or Vector3.zero Act, Pr = R.stage() Mood.set(mood) end
M.H = { W = W, who = who, prop = prop, part = part, to = to, box = box, pie = pie, smooth = smooth, R = R, F = F, Mood = Mood, BROWN = BROWN, TOP = TOP, O = function() return O end, Pr = function() return Pr end }
return M
