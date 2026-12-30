-- Acting test (zaiyh 2026-12-30): six moments timed against Old Souls, acted by our own people in our own sets. Practice only, never in the film.
-- run.py puts this text in front of middle.luau's build, so its helpers (who, at, kit, home, lamp, cam, glide ...) are here.
local Mv = require(SS.ActMoves:Clone())
O.frames = { m1 = 64, m2 = 23, m3 = 32, m4 = 58, m5 = 29, m6 = 56 }
Mv.GAIT.stroll = { step = 3.1, speed = 5.6, swing = 46, out = 7, lean = 5, hop = 0, twist = 9, up = .35, down = .55, lift = .22 }   -- his walk: legs about 45 degrees each way, a step every 16 frames
local function gape(g) local function b(w, h, y, col, z) local f = Instance.new("Frame") f.AnchorPoint = Vector2.new(.5, .5) f.Position = UDim2.fromOffset(250, 250 + y) f.Size = UDim2.fromOffset(w, h) f.BackgroundColor3 = col f.BorderSizePixel = 0 f.ZIndex = z f.Parent = g local k = Instance.new("UICorner") k.CornerRadius = UDim.new(0, h * .46) k.Parent = f end b(176, 122, 34, C(58, 30, 22), 1) b(112, 44, 62, C(206, 26, 30), 2) end
F.SETS.cryout = { F.SETS.terror[1], gape } F.SETS.pain = { F.SETS.strain[1], F.SETS.heave[2] }
local function face(b, n) F.add(b, {}) F.set(b, n) end
local function trem(t, s) local f = math.floor(t * 30 + .5) return (f % 2 == 0 and 1 or -1) * (.65 + .35 * sin(f * 2.4 + s)) end   -- a shiver changes side every frame
local function base(r) for _, q in { "RA", "LA", "RL", "LL", "NK" } do R.j(r, q, 0, 0) end end
-- like R.reach, but from where the torso really is (Moves bends the body inside the root). Gives the gap left in studs
local function aim(r, k, p) local s = k == "LA" and -1 or 1 local u, T = r:GetScale(), r.Torso.CFrame local best, bf, bo = 1e9, 0, 0
	local function try(f, a) local e = T * ((V(s, .5, 0) + (A(rad(f), 0, 0) * A(0, 0, s * rad(a))) * V(s * .5, -1.5, 0)) * u) local d = (e - p).Magnitude if d < best then best, bf, bo = d, f, a end end
	for f = -40, 180, 10 do for a = -80, 90, 10 do try(f, a) end end for _, st in { 4, 1.5, .5 } do local f0, a0 = bf, bo for i = -3, 3 do for j = -3, 3 do try(f0 + i * st, a0 + j * st) end end end return best, bf, bo end
O.say = {}
local function mix(a, b, u) return a + (b - a) * u end
-- 1 WALK: Dad's arm across his shoulders. Ours: a squeeze halfway, the boy tips in and looks up
function S.m1() begin("LANE", 24) local d, b = who("Dad", "calm"), who("Boy", "sad") base(d) base(b) local v, T0 = 6.0, 1.6
	local D = Mv.new({ at = o + V(-1.25, .1, 50), yaw = 0, seed = 2, scale = 1.1 }, { { 0, "go", to = o + V(-1.25, .1, 18), kind = "stroll", speed = v / 1.1 }, { .2, "look", HT = -26, HU = -10 }, { T0 + 1.5, "look", HT = -34, HU = 0 } })
	local B = Mv.new({ at = o + V(1.05, .1, 49.7), yaw = 0, seed = 5, scale = .84 }, { { 0, "go", to = o + V(1.05, .1, 17.7), kind = "stroll", speed = v / .84 }, { .2, "look", HT = -20, HU = -20 }, { T0 + 1.05, "look", HT = -16, HU = 9 }, { T0 + .9, "pose", len = .7, BR = 7 } })
	return function(t) local w = Mv.pose(d, D, T0 + t) Mv.pose(b, B, T0 + t) F.set(b, t < 1.15 and "sad" or "hopeful") F.set(d, t < .85 and "calm" or "happy")
		local g, f, a = aim(d, "RA", (b.Torso.CFrame * CF(.45, .92 - .06 * bump(.85, 1.0, 1.5, t), .5)).Position) R.j(d, "RA", f, a) O.say.m1 = g
		local z = w.z - o.Z local l = V(0, 3.0, z - .3) cam(glide(l + V(7.6, .5, -8.6), l, t, 64, .12, 12, .5), l, 50, 2) end end
-- 2 RUN: ours keeps the approved run; he looks where he is going, scared
function S.m2() begin("LANE", 24) local b = who("Boy", "terror") local k = b:GetScale()
	return function(t) local z = 26 + R.RUN * k * t local _, land = R.run(b, CF(o + V(0, .1, z)) * A(0, pi, 0), t + .1) R.j(b, "NK", 11 - 4 * land, 20, 0) local e = t / .77
		local l = V(0, 2.5 - .08 * land, z + 1.0 - 1.2 * e) cam(l + V(6.3, .1, 3.0), l, 58, -3) end end
-- 3 BANG: he hammers on a locked door's window, the whole body behind it. Ours: the glass cracks on the third hit
function S.m3() begin("LANE", 24) local b = who("Boy", "calm") face(b, "cryout") local k, z = b:GetScale(), 30 local G = 1.25 local DK = C(74, 44, 34) local W1 = {}
	local function w(x0, x1, y0, y1, d, col) local p = part("Door", V(x1 - x0, y1 - y0, d), CF(o + V((x0 + x1) / 2, (y0 + y1) / 2, z + G + .16)), col or DK, MT.Wood) W1[#W1 + 1] = { p, p.CFrame } end
	w(-6, -1.75, 0, 9, .3) w(1.75, 6, 0, 9, .3) w(-1.75, 1.75, 0, 1.9, .3) w(-1.75, 1.75, 5.6, 9, .3) w(-1.95, -1.6, 1.8, 5.7, .5, C(112, 70, 50)) w(1.6, 1.95, 1.8, 5.7, .5, C(112, 70, 50)) w(-1.95, 1.95, 1.7, 2.05, .5, C(112, 70, 50)) w(-1.95, 1.95, 5.4, 5.75, .5, C(112, 70, 50))
	local gl = part("Pane", V(3.3, 3.5, .04), CF(o + V(0, 3.75, z + G + .04)), C(206, 226, 236)) gl.Transparency = .88 local X = {} for i, q in { { 12, .8 }, { 74, .55 }, { 131, .9 }, { 190, .6 }, { 246, .75 }, { 305, .85 } } do X[i] = part("Crack", V(.018, q[2] * .8, .015), AWAY, C(236, 244, 250)) X[i]:SetAttribute("a", q[1]) end
	shade(lamp(V(1.5, 4.2, z + 8.5), V(0, 3.7, z), 1.25, 22, C(255, 236, 214), 60))
	return function(t) local f = t * 30 local p = (f + 5) % 10 local u = p < 2.5 and 0 or p < 6.5 and sm(2.5, 6.5, p) or p < 8.2 and 1 or 1 - ((p - 8.2) / 1.8) ^ 2 local h = f < 5 and 0 or R.hit(0, p / 30)
		at(b, 0, 3 * k + .1, z, 180 + 5 * u, 9 - 11 * u) R.j(b, "RL", -23 + 11 * u, 3) R.j(b, "LL", 7 + 11 * u, 3) R.j(b, "RA", 81 + 66 * u, 4 + 8 * u) R.j(b, "LA", 80, 2) R.j(b, "NK", 4 - 6 * u + 5 * h, -4 * u) O.say.m3 = (b["Right Arm"].CFrame * CF(0, -k, 0)).Position.Z - (o.Z + z + G)
		local sh = V(0, .02 * h, .05 * h) for _, q in W1 do q[1].CFrame = q[2] + sh end local c = o + V(-1.12, 2.95, z + G + .1) for _, q in X do local a = rad(q:GetAttribute("a")) q.CFrame = f >= 25 and CF(c) * A(0, 0, a) * CF(0, q.Size.Y / 2 + .1, 0) or AWAY end
		local l = V(-.15, 3.7, z + .3) cam(glide(V(1.5, 4.0, z + 9.0), l, t, 32, .12, 8, 0) + V(0, .03 * h, 0), l, 44, 3 + .7 * h) end end
-- 4 SHAKE: he reads the note and cannot hold it still. Ours: he backs into a stool, it goes over, he snaps round
function S.m4() home("night") local b = who("Boy", "calm") face(b, "terror") local k = b:GetScale() local n = part("Note", V(1.25, .85, .03), AWAY, C(186, 176, 150)) for i = 1, 5 do local q = Instance.new("SurfaceGui") q.Face = i % 2 == 0 and Enum.NormalId.Back or Enum.NormalId.Front q.Name = "Lines" .. i q.CanvasSize = Vector2.new(250, 170) q.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize q.LightInfluence = 1 q.Parent = n local l = Instance.new("Frame") l.Position = UDim2.fromOffset(30, 10 + i * 24) l.Size = UDim2.fromOffset(i == 5 and 90 or 190, 7) l.BackgroundColor3 = C(70, 56, 50) l.BorderSizePixel = 0 l.Parent = q end local st, mug = kit("stool", 1), kit("raffle_mug", 1) shade(lamp(V(-3.5, 6.5, 11.5), V(-9, 3, 4.6), 1.8, 26, C(255, 226, 190), 60)) lamp(V(-14, 7, 1), V(-9, 3, 4), 1.6, 20, C(140, 170, 255), 70)
	local H = 34 / 30 return function(t) local s = trem(t, 0) local back = sm(.8, H + .02, t) local j = R.hit(H, t) local tn = sm(H + .12, H + .36, t) local z = 6.0 - 1.5 * back local stp = sin(back * 2 * pi)
		at(b, -9 + .025 * s, 3 * k - .03 * math.abs(stp), z, 204 + 26 * tn, 7 - 9 * back + 9 * j + .5 * s, .7 * s) R.j(b, "RL", 4 - 26 * stp, 2) R.j(b, "LL", -4 + 26 * stp, 2)
		local c = b.Torso.CFrame * CF(.04 * s, -.05 + .05 * trem(t, 2) + .25 * j, -1.42 * k) * A(rad(16 + 3 * s), 0, rad(3 * trem(t, 1))) n.CFrame = c for _, q in { { "RA", 1 }, { "LA", -1 } } do local g, f, a = aim(b, q[1], (c * CF(.5 * q[2], -.22, -.02)).Position) R.j(b, q[1], f, a) O.say["m4" .. q[1]] = g end
		R.j(b, "NK", -4 + 6 * tn + 1.5 * trem(t, 4) + 14 * j, 44 * tn + 1.2 * s, 2) F.set(b, t < H and "terror" or t < H + .3 and "wide" or "terror")
		-- L: r = half depth, h = seat height, y = height of the stool's middle, my = half the mug's height
		local L = O.stool local h = math.max(t - H, 0) local a = math.min(5.2 * h * h + 1.1 * h, pi / 2) st:PivotTo(CF(o + V(-8.7, 0, 4.0 - L.r)) * A(0, rad(-28), 0) * CF(0, 0, -L.r) * A(-a, 0, 0) * CF(0, 0, L.r))
		local mp = h < .1 and (st:GetPivot() * CF(0, L.h, 0)).Position - o or V(-8.7 - .9 * (h - .1), math.max(L.my, L.h - 13 * (h - .1) ^ 2), 4.0 - L.r - .3 - 4.4 * (h - .1)) mug:PivotTo(CF(o + mp) * A(-3.2 * math.clamp(h - .1, 0, .49), 0, 0))
		local l = V(-8.9, 2.7, 4.2) cam(glide(V(-4.9, 3.5, 12.8), l, t, 58, .14, 10, .3) + V(0, .04 * j, 0), l, 46, -3 + 1.2 * j) end end
-- 5 PAIN: the bite turns on him. Ours: upright, then he folds in four frames; two more squeezes; Dad behind starts toward him
function S.m5() home("day") local b, d = who("Boy", "wide"), who("Dad", "worried") F.add(b, {}) local k = b:GetScale() base(d) local M = Mv.new({ at = o + V(-12.9, 0, -1.8), yaw = 200, seed = 4, scale = 1.1 }, { { .3, "start", len = .3 }, { .5, "go", to = o + V(-12.3, 0, 2.4), kind = "jog" } }) shade(lamp(V(-6.5, 5.5, 12.5), V(-9.2, 3.2, 3.4), .8, 22, C(236, 240, 255), 55))
	return function(t) local u = out(.06, .24, t) local q = R.hit(.24, t) + .8 * R.hit(.55, t) + .8 * R.hit(.82, t) local s = trem(t, 0) * u Mv.pose(d, M, t) F.set(b, t < .1 and "wide" or "pain")
		at(b, -9.2 + .02 * s, 3 * k - .22 * u - .05 * q, 3.4, 186 + 4 * u, 2 + 17 * u + 5 * q, -4 * u + .6 * s) R.j(b, "RL", 2 + 26 * u, 3) R.j(b, "LL", -2 + 2 * u, 3) local T = b.Torso.CFrame for _, w in { { "RA", 1, -.10, -.22 }, { "LA", -1, -.32, .06 } } do local g, f, a = aim(b, w[1], (T * CF(w[2] * .12, w[4], -1.0 * k + w[3])).Position) R.j(b, w[1], mix(8, f, u), mix(5, a, u)) O.say["m5" .. w[1]] = g end
		R.j(b, "NK", 15 * u - 5 * q, 3 * s, 6 * u) local l = V(-9.45, 3.0 - .1 * u, 3.4) cam(glide(V(-7.7, 3.1, 12.6), l, t, 29, .2, 8, 0), l, 46, 3) end end
-- 6 BREAK: Dad drops into the chair and his face goes into his hands. Ours: his shoulders jump three times after
function S.m6() home("night") local d = who("Dad", "worried") kit("raffle_mug", 1):PivotTo(CF(o + V(1.3, TY + O.stool.my + .02, -.9))) shade(lamp(V(-3.5, 8.2, 3.5), V(-.6, 4.4, -3), 1.9, 22, C(255, 222, 184), 60)) lamp(V(5, 8, -6.6), V(-.6, 5, -3), 1.7, 18, C(140, 170, 255), 60)
	return function(t) local dn = out(0, .4, t) local set = R.hit(.4, t) local u = sm(.78, 1.02, t) local g0 = bump(.55, .72, .8, t) local sob = 0 for _, q in { 1.2, 1.48, 1.74 } do sob += bump(q, q + .07, q + .2, t) end
		at(d, -.6, mix(4.95, 3.96, dn) - .1 * set + .07 * sob, -3.35, 176, mix(4, 6, dn) + 5 * set - 7 * g0 + 17 * u - 3 * sob) for _, q in { "RL", "LL" } do R.j(d, q, mix(40, 86, dn) + 10 * u, 4) end F.set(d, t < .5 and "worried" or "sad")
		R.j(d, "NK", mix(-4, -8, dn) + 12 * g0 - 26 * u + 5 * sob, -8 * (1 - u)) local H = d.Head.CFrame for _, q in { { "RA", 1 }, { "LA", -1 } } do local g, f, a = aim(d, q[1], (H * CF(q[2] * .3, -.1, -.92)).Position) R.j(d, q[1], mix(30 - 10 * dn, f, u), mix(6, a, u)) O.say["m6" .. q[1]] = g end
		local l = V(-.5, 4.75 - .35 * u, -3) cam(glide(V(-3.9, 5.0, 4.6), l, t, 56, .16, 14, -.2), l, 46, -3) end end
