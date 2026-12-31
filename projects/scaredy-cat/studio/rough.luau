-- ROUGH CUT ONLY: shots that have no finished scene yet, posed simply at the size, angle and move on their cards. A shot written in a scene file takes over by itself (scenes.py).
local SUNL, DOG = C(255, 246, 232), "100530811833168"
local function fill(p, l, b) return lamp("SpotLight", p, l, b or .9, 26, SUNL, 80) end
local YEL, GRN, PUR, BLU = C(240, 200, 64), C(70, 150, 96), C(126, 92, 176), C(62, 116, 190)
-- drives the parked bus d studs away for one shot
local function bus(f) local L = borrow(f:FindFirstChild("BUS", true), function() return true end) return function(d) for _, q in L do q[1].CFrame = q[2] + d end end end
-- s9: families come out, one of each takes the cape
function S.s9() begin("STREET") local L = {} for i, q in { { "Lady", -17, -2.2, "happy", GRN }, { "Man", -18, -31.6, "grin", PUR }, { "Gran", -17.6, -46.6, "happy", BLU }, { "K3", -19.8, -.6, "laugh" }, { "K5", -19.4, -28.8, "laugh" } } do local r = who(q[1], q[4]) L[i] = { r, q, q[5] and Wr.cape(r, q[5]) } end fill(V(-4, 8, 14), V(-18, 3, -8), 1)
	-- the capes hang from an arm that sticks out from the wall, so they show when the lens looks along the row
	for i, z in { -5.9, -28.2, -50.1, -72.2 } do local c = ({ GRN, PUR, BLU, YEL })[i] part("HookArm", V(2.6, .16, .16), CF(o + V(-22.3, 6.6, z)), C(60, 50, 44), MT.Wood) for k = -2, 2 do part("HookCape", V(.46, 3.3, .12), CF(o + V(-22.1 + k * .4, 4.9, z + (k % 2) * .1)) * A(0, 0, rad(k * 3)), k % 2 == 0 and c or c:Lerp(C(0, 0, 0), .14)) end end
	return function(t) for i, x in L do local r, q = x[1], x[2] at(r, q[2] + 1.2 * t, q[3], 262 - 30 * (i % 2), 3, 0, .1) local s = 24 * sin(t * 7 + i) R.j(r, "RL", s, 0) R.j(r, "LL", -s, 0) R.j(r, "RA", q[5] and 60 or 150, 40) R.j(r, "LA", -s, 8) if x[3] then x[3](t + i, { lift = .5, flap = 14, wind = V(-.3, 0, 1) }) end end dolly("s9", t, V(-6, 6.2, 19), V(-20.4, 5, -10), V(-6.6, 6.2, 13.6), V(-20, 5, -16), 52, 0) end end
-- s10: the smallest person, the biggest dog
function S.s10() local f = begin("STREET") bus(f)(V(0, 0, -60)) local g, d = who("Gran", "happy"), store(DOG, 3.7, 135) local cp = Wr.cape(g, YEL) local ld = part("Lead", V(.08, .08, 1), AWAY, C(120, 84, 56)) fill(V(8, 7, 38), V(11, 3, 26), 1.2)
	return function(t) local h = bump(0, .22, .5, t) d:PivotTo(CF(o + V(12.9 - .4 * h, .34 + .5 * h, 26.4)) * A(0, rad(116), 0) * A(rad(12 * h), 0, 0)) at(g, 8.8, 26.2, 236, 4, 0, .34) R.j(g, "RA", 104 + 10 * sin(t * 14), -4) R.j(g, "LA", 10, 14) R.j(g, "NK", 6, 0) cp(t, { lift = .75, flap = 12, wind = V(-1, .1, .5) })
		local a, b = (g["Left Arm"].CFrame * CF(0, -.95, 0)).Position, o + V(11.4, 2.5, 27.4) ld.Size = V(.08, .08, (b - a).Magnitude) ld.CFrame = CFrame.lookAt((a + b) / 2, b) dolly("s10", t, V(9.4, 5.8, 43.2), V(11, 3.5, 26), V(10.2, 3.6, 40.6), V(11.2, 2.7, 26), 42, 0) end end
-- s11: red against the cream house, his sister soft behind him
function S.s11() begin("STREET") local b, w = who("Brother", "smug"), who("Wren", "worried") local cp = Wr.cape(b) Wr.mittens(w, 1) fill(V(2, 6, 28), V(11, 3, 24), 1.1)
	return function(t) at(b, 10.6, 25.4, 100, -7, 0, .34) R.j(b, "RA", -14, 46, 0) R.j(b, "LA", -14, 46, 0) R.j(b, "NK", 12, 0) cp(t, { lift = .85, flap = 16, wind = V(.2, .1, -1) }) at(w, 18.4, 20.8, 84, 4, 0, .1) R.j(w, "RA", 36, -14) R.j(w, "LA", 36, -14) R.j(w, "NK", -8, 0) dolly("s11", t, V(3.8, 1.8, 25.2), V(10.6, 3, 24.6), V(3.9, 4.2, 27), V(10.6, 3.6, 24.9), 46, 0) end end
-- s14, s15: Wren two years younger, bold
local BZ = 3.42 -- the back of the bus, the ladder at x 1.9
function S.s14() begin("STREET") local w = who("Wren", "laugh", .84) fill(V(0, 9, 14), V(2, 6, 4), 1.1)
	return function(t) local y = 3.6 + 1.5 * t at(w, 1.7, BZ + 1.15, 214, -6, 7, y) R.j(w, "LA", 118, 66) R.j(w, "RA", 150, 40) R.j(w, "LL", 40, 0) R.j(w, "RL", 4, 6) R.j(w, "NK", 4, -22) dolly("s14", t, V(-1.2, 5.6, 15.6), V(1.9, 5.4, BZ), V(-.4, 8.2, 15.2), V(1.9, 7.2, BZ), 42, 0) end end
function S.s15() local f = begin("STREET") local w, b = who("Wren", "laugh", .84), who("Brother", "delight", .68) local cp = Wr.cape(w) fill(V(-10, 14, 14), V(3, 12, -2), 1.1)
	return function(t) at(w, 4.4, .6 - 1.6 * math.max(0, .5 - t), 166, -5, 3 * sin(t * 6), 10.2) R.j(w, "RA", 20, 100) R.j(w, "LA", 20, 100) R.j(w, "RL", 8, 12) R.j(w, "LL", -6, 12) R.j(w, "NK", 12, 0) cp(t, { lift = .8, flap = 16, wind = V(1, .1, -.5), floor = o.Y + 10.2 }) at(b, -2.1, 2.4, 262, -6, 0, .1) R.j(b, "RA", 160, 14) R.j(b, "LA", 160, 14) R.j(b, "NK", 34, 0) orbit("s15", t, V(.9, 7.6, 1), V(.5, 7.2, 1), -20, -34, 22, 29, -1.6, .4, 45, 0) end end
-- s16: the bus leaves, she stays
function S.s16() local f = begin("STREET") local go, w = bus(f), who("Wren", "worried") Wr.mittens(w, 1) fill(V(-3, 6, 28), V(1, 3, 14), .9)
	return function(t) go(V(-1.5, 0, -14 - 9 * t)) at(w, .6, 14, 176, 5, 0, .1) R.j(w, "RA", 52, -34) R.j(w, "LA", 52, -34) R.j(w, "NK", -9, 0) dolly("s16", t, V(3.4, 3.4, 28), V(1.4, 3.3, 14), V(.6, 3.4, 28), V(.2, 3.3, 14), 42, 0) end end
-- s17: one winter girl among ice creams
local function cone(col) return rigid({ { part("Cone", V(.7, .34, .34), AWAY, C(214, 160, 92), nil, CYL), A(0, 0, rad(90)) }, { part("Ice", V(.72, .72, .72), AWAY, col, nil, BALL), CF(0, .55, 0) } }) end
function S.s17() begin("STREET") local w = who("Wren", "sad") Wr.mittens(w, 1) local L = {} for i, q in { { "K1", -2.5, 17.4, 300, C(250, 236, 214) }, { "K4", 4.4, 17, 62, C(246, 170, 190) }, { "K6", -1.9, 10.6, 214, C(160, 214, 170) }, { "K2", 3.6, 10.2, 150, C(250, 214, 120) } } do L[i] = { who(q[1], "blank"), q, cone(q[5]) } end fill(V(1, 7, 30), V(1, 3, 14), 1.2)
	return function(t) at(w, .9, 14, 180, 3, 0, .1) R.j(w, "RA", 12, 10) R.j(w, "LA", 12, 10) R.j(w, "NK", -18, 0) for _, x in L do local r, q = x[1], x[2] at(r, q[2], q[3], q[4], 0, 0, .1) R.j(r, "RA", 96, -10) R.j(r, "LA", 6, 8) x[3](CF((r["Right Arm"].CFrame * CF(0, -1.0, 0)).Position + V(0, .5, 0))) end dolly("s17", t, V(.2, 4.4, 28.8), V(.8, 2.9, 14), V(1.9, 4.2, 26.8), V(1.1, 2.9, 14), 46, 0) end end
-- s18: the cuff
function S.s18() begin("STREET") local w = who("Wren", "worried") Wr.mittens(w, 1) at(w, .9, 14, 180, 0, 0, .1) R.j(w, "RA", 34, 14) R.j(w, "LA", 62, -52) Wr.frost(w, .3, true) fill(V(-1, 5, 20), V(0, 3.4, 15), .8) local a = w["Right Arm"].CFrame
	return function(t) local c = (a * CF(0, -.15, 0)).Position - o dolly("s18", t, c + V(-1.6, .9, 4.2), c, c + V(-1.3, .7, 3.3), c, 38, 0) end end
