-- s4-s8, the Friday show in the SQUARE. Same shape as opening.luau: O.build(), O.pose(shot, t)
local SS, V, CF, A, rad, sin, cos, pi = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.cos, math.pi local C = Color3.fromRGB
local R, F, S = require(SS.Rig:Clone()), require(SS.Faces:Clone()), require(SS.Suit:Clone()) local O = { length = { s4 = 1.14, s5 = 1.01, s6 = 1.24, s7 = 1.29, s8 = .68 } } local G = CF(0, 0, 1000) local AWAY = CF(0, -900, 1000)
local function part(n, s, col, par, sh, mat) local p = Instance.new("Part") p.Name = n p.Size = s p.Color = col p.Material = mat or Enum.Material.SmoothPlastic p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 if sh then p.Shape = sh end p.CFrame = AWAY p.Parent = par return p end
function O.build() require(SS.Mood:Clone()).set("SQUARE") local act, g = R.stage() local X = Instance.new("Folder") X.Name = "X" X.Parent = g
	local m = SS.Cast.Dad:Clone() m.Name = "Monster" m.Parent = act S.wear(m, true) for _, p in m:GetChildren() do if p.Name == "Hair" or p.Name == "Stubble" or p.Name == "FacePlate" then p:Destroy() end end m.Head.Transparency = 1 local b = SS.Cast.Ray:Clone() b.Name = "Bolt" b.Parent = act
	for i = 1, 16 do local p = SS.Cast["T" .. (i - 1) % 8 + 1]:Clone() p.Name = "P" .. i p.Parent = act end
	local st = SS.TownKit.market_stall:Clone() st.Name = "Cart" st.WorldPivot = CF() st.Parent = g
	for i = 1, 16 do part("Orange" .. i, V(.62, .62, .62), i % 4 == 0 and C(214, 74, 58) or C(240, 140, 50), X, Enum.PartType.Ball) end
	for i = 1, 46 do local n = i % 3 ~= 0 part("Cash" .. i, n and V(1.05, .04, .55) or V(.09, .5, .5), n and C(120, 178, 112) or C(255, 206, 84), X, not n and Enum.PartType.Cylinder or nil) end
	for i = 1, 14 do part("Ray" .. i, V(.3, 3, .3), C(255, 255, 250), X, nil, Enum.Material.Neon) end part("Boom", V(1, 1, 1), C(255, 255, 250), X, Enum.PartType.Ball, Enum.Material.Neon) for i = 1, 2 do part("Glint" .. i, V(.1, .1, .02), C(255, 255, 255), X, nil, Enum.Material.Neon) end
	for i = 1, 2 do part("Eye" .. i, V(4.6, 4.6, 4.6), C(255, 176, 40), X, Enum.PartType.Ball, Enum.Material.Neon) part("Pupil" .. i, V(2.9, 2.9, 2.9), C(20, 16, 18), X, Enum.PartType.Ball) part("Spark" .. i, V(.9, .9, .9), C(255, 255, 255), X, Enum.PartType.Ball, Enum.Material.Neon) end
	part("Hat", V(.3, 1.9, 1.9), C(222, 96, 78), X, Enum.PartType.Cylinder) return #g:GetDescendants() end
local function stand(r, x, z, yaw, k, y) R.at(r, G * CF(x, 3 * k + (y or 0), z) * A(0, rad(yaw), 0)) end
local KID = { [3] = .78, [7] = .78 } local function kid(i) return KID[(i - 1) % 8 + 1] or 1 end
-- one person in the crowd: hops on their own beat, arms up
local function cheer(r, i, x, z, yaw, t, amt, face) local ph = (i * .37) % 1 local u = (t / .42 + ph) % 1 local hop = math.max(0, sin(u * 2 * pi)) * .55 * amt stand(r, x, z, yaw, kid(i), hop) local w = 12 * sin(t * 15 + i * 2) R.j(r, "RA", 150 * amt + 8 + w, 12 + i % 3 * 6) R.j(r, "LA", 150 * amt + 8 - w, 12 + i % 2 * 9) R.j(r, "RL", hop * 22, 3) R.j(r, "LL", -hop * 22, 3) R.j(r, "NK", 8 * amt, 5 * sin(t * 6 + i)) F.set(r, face or i % 3 == 0 and "laugh" or "grin") end
local function hide(g, a, b) for i = a, b do R.at(g["P" .. i], AWAY) end end
local function stomp(m, t, amt) local p = t / .38 * pi local s = sin(p) R.j(m, "RL", 40 * s * amt, 4) R.j(m, "LL", -40 * s * amt, 4) R.j(m, "RA", 62 - 26 * s, 26) R.j(m, "LA", 62 + 26 * s, 26) return math.abs(cos(p)) * .16 * amt, 5 * s * amt end
local function none(X) for _, p in X:GetChildren() do p.CFrame = AWAY end end
local function face(m, look) return CFrame.lookAt(m, look) end
function O.pose(n, t) local g = R.g local X, m, b, cart = g.X, g.Monster, g.Bolt, g.Cart none(X) R.at(m, AWAY) R.at(b, AWAY) cart:PivotTo(AWAY)
	if n == "s4" then      -- it stomps down the square at us and kicks the fruit cart over at 0.62
		local u = t / 1.14 local bob, roll = stomp(m, t, 1) local k = math.clamp((t - .5) / .24, 0, 1) if t > .5 then R.j(m, "RL", 74 * sin(k * pi), 0) end
		R.at(m, G * CF(1.7 - 1.3 * u, 3 + bob, 7.5 - 6.4 * u) * A(0, rad(-4), 0) * A(rad(-7), 0, rad(roll)))  R.j(m, "NK", 6, 9 * sin(t * 8))
		local f = R.out(.62, 1.05, t) cart:PivotTo(G * CF(-4.7 - 1.2 * f, .2 * sin(f * pi) * 5, 3.4 + .3 * f) * A(0, rad(168), rad(-78 * f)))
		for i = 1, 16 do local q = t - .62 - (i % 4) * .015 if q > 0 then local vx, vz, vy = -3 + (i * 2.7) % 9, -5 - (i * 1.9) % 8, 7 + (i * 3.1) % 6 local y = 3.4 + vy * q - 19 * q * q X["Orange" .. i].CFrame = G * CF(-4 + (vx + 2) * q, math.max(.32, y), 3 + vz * q) end end
		local L = { { 4.7, -7.4 }, { 6.4, -.6 }, { -4.3, -7.8 }, { 5.6, -3.4 }, { -6.6, -2.6 }, { 6.5, 2 }, { 7.6, 5 }, { -7.4, 7 }, { -8.6, 3 }, { 8.4, 9 } } for i = 1, 10 do local q = L[i] cheer(g["P" .. i], i, q[1], q[2], i <= 5 and 180 or (q[1] > 0 and 90 or -90), t, i <= 5 and .15 + .85 * R.sm(.55, .75, t) or 1, "shock") end hide(g, 11, 16)
		local sh = t > .62 and .12 * math.exp(-7 * (t - .62)) * sin(t * 70) or 0 R.cam((G * CF(.4, 2.9 + sh, -16.5 + 1.6 * u)).Position, (G * CF(.2, 6.6 + sh, 6)).Position, 58, 0)
	elseif n == "s5" then      -- rears up and roars; on the hill beside its horn two round eyes rise, blink, duck
		local up = R.out(0, .24, t) local sk = t > .2 and sin(t * 62) * 1.6 or 0 stand(m, 1, 0, -4, 1, .1 * up) m.HumanoidRootPart.CFrame *= A(rad(9 * up + sk * .5), 0, rad(sk)) R.j(m, "RA", 128 * up + sk * 2, 34 * up) R.j(m, "LA", 128 * up - sk * 2, 34 * up) R.j(m, "RL", 9 * up, 12) R.j(m, "LL", -8 * up, 12) R.j(m, "NK", 13 * up + sk, 7 * sin(t * 9))
		hide(g, 1, 16) local e = R.sm(.22, .42, t) - R.sm(.86, .98, t) local bl = (t > .6 and t < .7) and .12 or 1 local cam = (G * CF(-.5, 2.7, -11 + .7 * t)).Position
		for i = 1, 2 do local c = (G * CF(-13.6 + (i == 1 and 3.1 or -3.1), 46 + 9 * e, 95)).Position local f = CFrame.lookAt(c, cam) X["Eye" .. i].Size = V(5.6, 5.6 * bl, 5.6) X["Eye" .. i].CFrame = f X["Pupil" .. i].Size = V(3.7, 3.9 * bl, 3) X["Pupil" .. i].CFrame = f * CF(0, 0, -1.7) X["Spark" .. i].Size = V(1, 1 * bl, 1) X["Spark" .. i].CFrame = f * CF(.8, .9 * bl, -3) end
		local q = t - .3 if q > 0 then X.Hat.CFrame = G * CF(4.5 - 9 * q, 1.6 + 5 * q - 8 * q * q, -2) * A(q * 9, q * 7, 1.4) end R.cam(cam, (G * CF(-.25, 5.5, 1)).Position, 40, 0)
	elseif n == "s6" then      -- Bolt steps in, winds up; burst at 0.5; the suit is already in the air
		local H = .5 local w = R.sm(.05, .36, t) local p = R.out(.42, H, t) stand(b, 3 - 1.6 * p + .4 * w * (1 - p), 0, 90, 1, 0) b.HumanoidRootPart.CFrame *= A(rad(10 * w - 26 * p), rad(-34 * w + 62 * p), 0) R.j(b, "RA", -56 * w * (1 - p) + 94 * p, 6) R.j(b, "LA", 62 * w - 86 * p, 12) R.j(b, "RL", -26 * w - 12 * p, 4) R.j(b, "LL", 24 * w + 16 * p, 4) R.j(b, "NK", 4, 24 * w - 44 * p) F.set(b, t < H and "angry" or "grin")
		local q = math.max(0, t - H) stand(m, -1.35, 0, -90, 1, 0) if q > 0 then m.HumanoidRootPart.CFrame = G * CF(-1.5 - 3.6 * q, 3.3 + 4.6 * q - 5 * q * q, .3 * q) * A(0, rad(-90), 0) * A(rad(34 + 80 * q), 0, rad(14 * q)) R.j(m, "RA", 82, 40) R.j(m, "LA", 96, 30) R.j(m, "RL", 58, 16) R.j(m, "LL", 28, 12) R.j(m, "NK", -26, 0) else local s = sin(t * 9) R.j(m, "RA", 110 + 10 * s, 20) R.j(m, "LA", 100 - 10 * s, 20) R.j(m, "RL", 6 * s, 6) R.j(m, "LL", -6 * s, 6) R.j(m, "NK", 8, 0) end
		if q > 0 and q < .24 then local k = q / .24 local c = G * CF(-.7, 3.9, -1.2) X.Boom.Size = V(1, 1, .3) * (2.2 + 2.4 * k) * (1 - k * k) X.Boom.CFrame = c for i = 1, 14 do local L = (i % 2 == 0 and 3.4 or 2.1) * (1 - k) + .05 X["Ray" .. i].Size = V(.42 * (1 - k) + .03, L, .1) X["Ray" .. i].CFrame = c * A(0, 0, i / 14 * 2 * pi + .2) * CF(0, 1.3 + 3.4 * k + L / 2, 0) end end
		for i = 1, 8 do cheer(g["P" .. i], i, 7 - (i - 1) * 2, 8 + (i % 2) * 1.8, 0, t, t > H and 1 or .25, t > H and nil or "shock") end hide(g, 9, 16)
		local sh = q > 0 and .3 * math.exp(-9 * q) * sin(q * 80) or 0 R.cam((G * CF(-.2 - 1.6 * R.sm(H - .1, .95, t) + sh, 3.1, -12.2 + .9 * math.min(t, H))).Position, (G * CF(-.25 - 1.7 * R.sm(H - .1, .95, t), 4.2 + sh, 0)).Position, 52, 0)
	elseif n == "s7" then      -- looking down: he turns on the spot, arms wide, in a rain of money
		local y = -24 + 58 * R.sm(0, 1.29, t) stand(b, 0, 0, y, 1, 0) R.j(b, "RA", 12, 88 + 7 * sin(t * 9)) R.j(b, "LA", 12, 88 - 7 * sin(t * 9)) R.j(b, "RL", 10 * sin(t * 13), 5) R.j(b, "LL", -10 * sin(t * 13), 5) R.j(b, "NK", 34, 0) F.set(b, "laugh")
		for i = 1, 16 do local ring = i <= 7 and 5 or 7.4 local a = i <= 7 and i / 7 * 2 * pi + .22 or (i - 7) / 9 * 2 * pi local x, z = ring * sin(a), ring * cos(a) + .6 cheer(g["P" .. i], i, x, z, math.deg(a), t, 1) R.j(g["P" .. i], "NK", 26, 0) end
		for i = 1, 46 do local u = ((t + .6) / 1.5 + i * .618) % 1 local a, r = i * 2.4, .9 + (i * .77) % 1 * 4.6 X["Cash" .. i].CFrame = G * CF(r * sin(a) + .5 * sin(t * 6 + i), 11.5 * (1 - u) + .1, r * cos(a)) * A(t * 5 + i, t * 3 + i * 2, sin(t * 7 + i) * .8) end
		R.cam((G * CF(.8, 24 - 1.8 * t, -21.5 + 1.4 * t)).Position, (G * CF(0, 3.6, 1.2)).Position, 52, 0)
	else      -- s8: chin up, turns to his good side, one tooth glints
		local k = R.sm(.02, .3, t) stand(b, 0, 0, -20 + 34 * k, 1, 0) R.j(b, "RA", 4, 10) R.j(b, "LA", 4, 10) R.j(b, "RL", 0, 4) R.j(b, "LL", 0, 4) R.j(b, "NK", 3 + 9 * k, 8 * k - 4) F.set(b, "grin")
		for i = 1, 6 do cheer(g["P" .. i], i, -5 + (i - 1) * 2, 9 + i % 2 * 1.5, 0, t, 1) end hide(g, 7, 16) local cam = (G * CF(-.35, 4.2, -6.2 + .5 * t)).Position
		local s = math.max(0, 1 - math.abs(t - .42) / .16) if s > 0 then local c = b.Head.CFrame * CF(.0, -.17, -.8) local f = CFrame.lookAt(c.Position, cam) X.Glint1.Size = V(.045 * s, .5 * s, .02) X.Glint2.Size = V(.5 * s, .045 * s, .02) X.Glint1.CFrame = f * A(0, 0, .3) X.Glint2.CFrame = f * A(0, 0, .3) end
		R.cam(cam, (G * CF(0, 4.62, 0)).Position, 40, 0) end end
return O
