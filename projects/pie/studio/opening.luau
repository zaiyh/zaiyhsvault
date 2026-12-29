-- s1-s12 on the approved sets (World.luau): the bite, the robbery, whose pie it was, how it works, the queue. O.pose("s1", t) sets everything for one moment, so any frame can be redone alone.
-- Axes of each set: x right, y up from the floor, z toward the lens. A person at yaw 180 faces +z.
local SS, V, CF, A, C, rad, sin, cos, pi = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB, math.rad, math.sin, math.cos, math.pi local MT = Enum.Material
local R, F, W = require(SS.Rig:Clone()), require(SS.Faces:Clone()), require(SS.World:Clone()) local sm, bump, out = R.sm, R.bump, R.out local PK, ST = SS.PieKit, SS.Store
local O, cur, up, Act, Pr, o = {}, nil, nil O.frames = { s1 = 38, s2 = 28, s3 = 31, s4 = 23, s5 = 30, s6 = 28, s7 = 52, s8 = 27, s9 = 23, s10 = 24, s11 = 56, s12 = 26 }
local BROWN, TY, OY = C(150, 84, 52), 3.45, 3.3
function O.build() cur, up = nil, nil return "opening" end
local function begin(n, back) o = W.use(n) Act, Pr = R.stage() if n == "LANE" then local h = W.folder("LANE").House if not h:GetAttribute("Home") then h:SetAttribute("Home", h:GetPivot()) end h:PivotTo(h:GetAttribute("Home") + V(0, 0, -(back or 0))) end end   -- back: the house stands behind the lens and is one hollow model, so it steps out of the way
local function who(n, face, id) local r = SS.Outfits[n]:Clone() r.Name = id or n r.Parent = Act F.set(r, face) return r end
local function at(r, x, y, z, yaw, lean, roll) R.at(r, CF(o + V(x, y, z)) * A(0, rad(yaw), 0) * A(-rad(lean or 0), 0, rad(roll or 0))) end   -- y = root height; lean + = forward
local function part(n, s, cf, col, mat) local p = Instance.new("Part") p.Name = n p.Size = s p.CFrame = cf p.Color = col p.Material = mat or MT.SmoothPlastic p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 p.Parent = Pr return p end
local AWAY = CF(0, -900, 0)
local function kit(n, k, tint) local m = PK[n]:Clone() m.WorldPivot = CF() m.Parent = Pr if k then m:ScaleTo(k) end for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true d.CanCollide = false if tint then d.Color = tint end end end return m end
local function pie(kind, x, y, z, turn, k) kit(kind, k):PivotTo(CF(o + V(x, y + .05, z)) * A(0, rad(turn), 0)) kit("pie_dish", k):PivotTo(CF(o + V(x, y + .05, z))) end
local function glow(b, r, col) local p = part("Glow", V(.1, .1, .1), AWAY, C(255, 255, 255)) p.Transparency = 1 p.CastShadow = false local l = Instance.new("PointLight") l.Brightness = b l.Range = r l.Color = col l.Shadows = false l.Parent = p return p, l end
local function cam(p, l, fov, roll) R.cam(o + p, o + l, fov, roll) end
-- slow camera, zaiyh 2026-12-29, from Gneef's Shorts (lab/reports/gneef-camera.md): never parked and never only a zoom. In frames n the lens creeps in by share k (minus = pulls back),
-- swings `yaw` degrees round what it looks at and climbs `up` studs, at an even speed. The chosen framing is the middle of the move
local function glide(p, l, t, n, k, yaw, up) local e = t * 30 / n return l + A(0, rad(yaw * (e - .5)), 0):VectorToWorldSpace(p - l) * (1 - k * e) + V(0, (up or 0) * (e - .5), 0) end
local function seat(b, lean) at(b, -.6, 2.24 + 1.33, -3.2, 176, lean) for _, q in { "RL", "LL" } do R.j(b, q, 88, 4) end end
-- the slice: its tip in the mouth, its crust end out to one side in the hand. s = 1 his left hand, -1 his right
local function slice(b, s) local whole, half = kit("pie_slice", .85), kit("pie_slice_bit", .85) return function(u, bitten) local m = (b.Head.CFrame * CF(0, -.2, -.5)).Position + V(-.02 * s, -.40, .10) local d = CF(m + V(s * .34 * u, -.45 * u, .5 * u)) * A(0, rad(48 * s), 0) * A(rad(-6), 0, 0) * A(0, 0, rad(32 * s))
		whole:PivotTo(bitten and AWAY or d) half:PivotTo(bitten and d or AWAY) R.reach(b, s > 0 and "LA" or "RA", (d * CF(0, .1, 1.0)).Position) return m end end
local function crumbs(t0) local L = {} for i = 1, 12 do local red = i % 4 == 0 L[i] = part("Crumb", red and V(.045, .045, .045) or V(.06, .035, .045), AWAY, red and C(200, 24, 34) or C(226, 168, 96)) end
	return function(t, p) local h = t - t0 for i, q in L do if h <= 0 then q.CFrame = AWAY else local v = V(((i * 5 % 9) - 4) * .26, .5 + (i * 3 % 5) * .3, .5 + (i * 7 % 5) * .3) local e = p + v * h - V(0, 8 * h * h, 0) q.CFrame = CF(e.X, math.max(e.Y, o.Y + TY + .03), e.Z) * A(i + h * 7, i * 2 + h * 5, 0) end end end end
-- the memory: a red line through 4 points (a curve), drawn from share a to share b, alive with a small wave
local function thread(w) local S = {} for i = 1, 44 do S[i] = part("Thread", V(w, w, .1), AWAY, C(255, 40, 44), MT.Neon) S[i].CastShadow = false end
	return function(P, t, a, b) local function f(u) local v = 1 - u local q = P[1] * v ^ 3 + P[2] * 3 * v * v * u + P[3] * 3 * v * u * u + P[4] * u ^ 3 local k = .07 * sin(u * pi) return q + V(k * sin(t * 5 + u * 9), k * cos(t * 4.3 + u * 11), k * sin(t * 6 + u * 7)) end
		for i, s in S do local u0, u1 = (i - 1) / 44, i / 44 if (a or 0) <= u0 and u1 <= (b or 1) + 1e-6 then local x, y = f(u0), f(u1) s.Size = V(w, w, (x - y).Magnitude + w * .6) s.CFrame = CFrame.lookAt((x + y) / 2, y) else s.CFrame = AWAY end end end end
local function temple(r, s) return (r.Head.CFrame * CF(.6 * s * r:GetScale(), .12, -.1)).Position end
local function grade(k, tint, con, br) local c = game.Lighting:FindFirstChildOfClass("ColorCorrectionEffect") local f = W.folder(k) c.TintColor = tint and f:GetAttribute("ColorCorrectionEffectTintColor"):Lerp(tint[1], tint[2]) or f:GetAttribute("ColorCorrectionEffectTintColor") c.Contrast = f:GetAttribute("ColorCorrectionEffectContrast") + (con or 0) c.Brightness = br or 0 end
local S = {}

-- the bite: corner lens across the pie, rolled, level by a fifth of a second
function S.s1() begin("KITCHEN") local b = who("Boy", "bite") pie("pie_cut", -1.25, TY, .55, 200, 1) local sl, cr = slice(b, 1), crumbs(.3) local g, gl = glow(.6, 3.5, C(255, 60, 46))
	return function(t) local bt = t >= .3 local pull = out(.3, .58, t) * .5 local ch = bt and sin((t - .3) * 21) or 0 seat(b, 4 + 6 * sm(.04, .26, t) - 8 * pull) R.j(b, "NK", -2 - 6 * sm(.05, .27, t) + 9 * pull + 2 * ch, -14) R.j(b, "RA", 26, 0) F.set(b, not bt and "bite" or (t * 7) % 1 < .5 and "chew1" or "chew2")
		local m = sl(pull, bt) cr(t, m) g.CFrame = CF(m + V(-.2, .1, .5)) local p, l = V(-3.35, 4.95, .5), V(-.45, 4.5, -2.7) cam(glide(p, l, t, 38, .15, 14), l, 48, 12 * (1 - sm(0, .2, t))) end end
-- the memory hits: only his eyes, red light crossing them
function S.s2() begin("KITCHEN") local b = who("Boy", "chew1") local g, gl = glow(0, 9, C(255, 36, 32))
	return function(t) local k, h = sm(.2, .85, t), R.hit(.2, t) seat(b, -2 - 1.5 * h) R.j(b, "NK", 3 + 1.5 * h, -10) R.j(b, "RA", 24, 0) R.j(b, "LA", 24, 0) F.set(b, t < .2 and "calm" or "wide") g.CFrame = CF(o + V(-3 + 4.4 * k, 5.2, -1.4)) gl.Brightness = 2.6 * sm(.2, .4, t)
		grade("KITCHEN", { C(255, 110, 98), k }, .1 * k, .12 * sm(.8, .93, t)) local p, l = V(-2.3, 4.45, .5), V(-.62, 4.78, -2.8) cam(glide(p, l, t, 28, .16, -9), l, 29, -4 + 1 * h) end end
local function sackOf(k) local m = ST["15866755322"]:Clone() m:ScaleTo(2.2 * k) m.Name = "Sack" m.Parent = Pr for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true d.CanCollide = false d.Color = C(255, 255, 240) end end m.WorldPivot = CF((m:GetBoundingBox()).Position) return m end
local BL = { White = 2.1, Beam = 1.5, Alarm = 1.6, FaceKey = 2.2, Rim = .8 }   -- the bank's own lamps; both bank shots set all five, so neither leaks into the other
local function bank(v) local f = W.folder("BANK") for n, b in BL do local p = f:FindFirstChild(n, true) if p and p:FindFirstChild("KL") then p.KL.Brightness = v and (v[n] or 0) or b end end return f end
-- the robbery he remembers: he bursts out of the vault at a full run, the lens flying backwards in front of him and swinging round (zaiyh 2026-12-29: "needs camera movement", then "more fluid")
function S.s3() begin("BANK") local r = who("RobBoy", "happy") local k = r:GetScale() local sack = sackOf(k)
	local N = {} local q = Random.new(4) for i = 1, 26 do N[i] = { part("Note", V(.9, .03, .42), AWAY, C(196, 214, 184)), .02 + i * .036, V(q:NextNumber(-3.4, 3.4), q:NextNumber(1.5, 6), q:NextNumber(1, 7)), q:NextNumber(0, 6) } end
	local function path(t) return -11.5 + R.RUN * k * t end
	return function(t) local z = path(t) local x = .3 local _, land = R.run(r, CF(o + V(x, 0, z)) * A(0, pi, 0), t + .05, { RA = { 150, 20 } }) local sw = sin((t + .05) / R.CYCLE * 2 * pi - .9)
		local h = (r["Right Arm"].CFrame * CF(0, -1.05 * k, 0)).Position sack:PivotTo(CF(h + V(-.5, -1.05 * k + .22 * land, -1.0)) * A(.5 + .22 * land, .3 + .2 * sw, .3 + .16 * sw))
		for _, n in N do local a = t - n[2] if a <= 0 then n[1].CFrame = AWAY else local v = n[3] local p = V(x - .6 + v.X * a, 4.6 * k + v.Y * a - 5 * a * a, path(n[2]) - 1.2 + v.Z * a) n[1].CFrame = CF(o + V(p.X + .3 * sin(a * 7 + n[4]), math.max(p.Y, .05), p.Z)) * A(n[4] + 7 * a, n[4] * 2 + 4 * a, n[4] + 3 * a) end end
		local f = bank() f:FindFirstChild("Alarm", true).KL.Brightness = 1.6 + .9 * sin(t * 9) grade("BANK", { C(255, 240, 232), .7 * math.exp(-9 * t) }, 0, .24 * math.exp(-9 * t))
		local m = t / 1.05 local e = m local th = rad(24 - 42 * e) local d = 9.6 - 1.4 * e cam(V(x + d * sin(th), 1.0 + 1.9 * e - .06 * land, z + d * math.cos(th)), V(x + .15, 3.0 - .1 * land, z), 60 - 5 * e, 10 - 16 * e) end end
-- whose it was: not the same picture again (zaiyh 2026-12-29: "it can't be the same exact scene twice"). The dark vault, an old man on tiptoe with the sack, and a torch catches him
function S.s5() begin("BANK") local r = who("RobFinch", "worried") local k = r:GetScale() local sack = sackOf(k) local T0 = .36
	local t1 = part("Torch", V(.1, .1, .1), AWAY, C(255, 255, 255)) t1.Transparency = 1 t1.CastShadow = false local L = Instance.new("SpotLight") L.Angle = 34 L.Range = 40 L.Color = C(255, 246, 214) L.Shadows = true L.Face = Enum.NormalId.Front L.Parent = t1
	local moon = part("Moon", V(.1, .1, .1), CF(o + V(5, 10, -11)), C(255, 255, 255)) moon.Transparency = 1 moon.CastShadow = false local M = Instance.new("PointLight") M.Range = 26 M.Color = C(110, 150, 255) M.Shadows = false M.Parent = moon
	local N = {} for i = 1, 7 do N[i] = part("Note", V(.9, .03, .42), AWAY, C(196, 214, 184)) end
	return function(t) bank({}) local h = R.hit(T0, t) + (t > T0 and .22 * sin(t * 38) or 0) local c = sm(T0, T0 + .22, t) local u = math.min(t, T0) / T0 local tip = sin(u * pi)   -- one long creeping step, then stone still
		local x = -.9 + 1.0 * sm(0, 1, u) at(r, x, 3 * k + .16 * tip + .16 * math.max(h, 0), -12.8, -90 - 38 * c, 12 - 15 * c - 5 * h) R.j(r, "RL", 34 * u - 6, 0) R.j(r, "LL", -26 + 20 * u - 30 * tip * 0, 0) R.j(r, "LA", 142, 22) R.j(r, "RA", 46 + 92 * c + 8 * h, 6 + 22 * c) R.j(r, "NK", -8 + 10 * c, -10 * (1 - c) - 34 * c, 7 * h) F.set(r, t < T0 and "worried" or "wide")
		R.ground(r, 0, W.folder("BANK"), true)
		local a = (r["Left Arm"].CFrame * CF(0, -1.05 * k, 0)).Position sack:PivotTo(CF(a + V(-.7 + 1.3 * c, -1.1 * k, -.8)) * A(.3 + .1 * h, .3, .3 + .25 * h)) for i, n in N do local q = t - T0 - .04 * i if q <= 0 then n.CFrame = AWAY else local p = a + V(-1.0 + (i % 3 - 1) * .9 * q, -1.2 - 1.6 * q, .5 + .5 * (i % 2) * q) n.CFrame = CF(p.X + .25 * sin(q * 8 + i), math.max(p.Y, o.Y + .05), p.Z) * A(i + 5 * q, i * 2 + 3 * q, i) end end
		local on = t < T0 and 0 or 1 L.Brightness = 1.05 * on M.Brightness = 1.0 t1.CFrame = CFrame.lookAt(o + V(1.6, 4.6, .4), o + V(x + .1 + .5 * h, 4.0, -12.8))
		local lt = game.Lighting lt.Ambient = C(20, 27, 52) lt.OutdoorAmbient = C(20, 27, 52) local cc = lt:FindFirstChildOfClass("ColorCorrectionEffect") cc.TintColor = C(214, 226, 255):Lerp(C(255, 250, 236), c) cc.Contrast = .2 cc.Brightness = .04 * math.exp(-11 * math.max(t - T0, 0)) * on
		local p, l = V(4.6, 2.5, -3.5), V(.1, 3.7, -12.8) cam(glide(p, l, t, 30, .16 + .1 * c, 13, .5), l, 50, -5 + 1.5 * h) end end
-- how small he is: the whole room from the far corner
function S.s4() begin("KITCHEN") local b = who("Boy", "full") pie("pie_cut", -1.25, TY, .55, 200, 1)
	return function(t) local g = bump(.42, .52, .64, t) local ch = t < .44 and sin(t * 19) or 0 seat(b, 1.5 * ch + 4 * g) R.j(b, "RA", 24 + 5 * ch, 0) R.j(b, "LA", 24 - 5 * ch, 0) R.j(b, "NK", -2 + 9 * g + 3 * ch, 6 + 7 * sm(.05, .4, t), 4 * ch) F.set(b, t > .2 and t < .32 and "fullblink" or t > .52 and "calm" or "full") local p, l = V(-7.6, 7.9, 9.4), V(-.2, 3.9, -2.6) cam(glide(p, l, t, 23, .08, 11, -.5), l, 46, 3) end end
-- his pie near the lens, the boy, and the man it belongs to
function S.s6() begin("KITCHEN") local b, f = who("Boy", "full"), who("Finch", "worried") pie("pie_cut", -2.0, TY, .55, 150, .9)
	return function(t) local g = bump(.12, .3, .62, t) seat(b, 0) b.HumanoidRootPart.CFrame += V(0, .07 * g, 0) R.j(b, "RA", 24 + 10 * g, 12 * g) R.j(b, "LA", 5 + 5 * g, 4 * g) R.j(b, "NK", 0, 16 - 34 * sm(.3, .6, t)) at(f, 2.2, 3.18, -4.6, 152, 4 + 3 * sm(.2, .7, t)) R.j(f, "RA", 52 + 2 * sin(t * 8), -26) R.j(f, "LA", 46 - 2 * sin(t * 8), -26) R.j(f, "NK", -4 - 8 * sm(.25, .6, t), -8) F.set(f, t > .55 and t < .64 and "blinkflat" or "worried")
		local p, l = V(-4.0, 5.5, 2.7), V(.75, 4.25, -3.7) cam(glide(p, l, t, 28, .1, 12), l, 48, 3) end end
local PX, PZ = .5, .5
local function dish() kit("pie_dish", 1):PivotTo(CF(o + V(PX, OY + .05, PZ))) local d = part("Fill", V(.1, 1.95, 1.95), CF(o + V(PX, OY + .45, PZ)) * A(0, 0, pi / 2), C(255, 50, 44), MT.Neon) d.Shape = Enum.PartType.Cylinder return d end
local function bent(f, lean) at(f, .3, 3.18 - .016 * lean, -3.0, 178, lean) R.j(f, "RL", -lean, 0) R.j(f, "LL", -lean, 0) R.reach(f, "RA", o + V(PX - 1.35, OY + .5, PZ - .2)) R.reach(f, "LA", o + V(PX + 1.35, OY + .5, PZ - .2)) end
-- the memory runs out of his head into the dish
function S.s7() begin("OVEN") local f = who("Finch", "daze") dish() local th = thread(.075) local g, gl = glow(.8, 7, C(255, 60, 46)) g.CFrame = CF(o + V(PX, OY + 1.1, PZ + .2))
	return function(t) local k = sm(.05, 1.3, t) bent(f, 12 + 9 * k) R.j(f, "NK", 4 + 9 * k, 10, 2 * sin(t * 5)) local a, d = temple(f, 1), o + V(PX, OY + .5, PZ) th({ a, a + V(1.0, 1.1, .5), d + V(.5, 2.0, .2), d }, t, 0, sm(0, .75, t)) gl.Brightness = .3 + .9 * k local p, l = V(4.9, 5.3, 5.4), V(-.2, 4.2, -1.9) cam(glide(p, l, t, 52, .17, 24, .5), l, 50, 4) end end
-- the lid shuts it in
function S.s8() begin("OVEN") local f = who("Finch", "daze") local d, lid = dish(), kit("pie_whole", .97) local g, gl = glow(1.6, 6, C(255, 60, 46)) g.CFrame = CF(o + V(PX, OY + .9, PZ))
	return function(t) local k = sm(0, .42, t) ^ 1.4 local z = OY + .06 + 1.25 * (1 - k) bent(f, 21 + 3 * k) R.reach(f, "RA", o + V(PX - 1.3, z + .35, PZ - .1)) R.reach(f, "LA", o + V(PX + 1.3, z + .35, PZ - .1)) R.j(f, "NK", 16, 0) lid:PivotTo(CF(o + V(PX, z, PZ)) * A(rad(-12 * (1 - k)), .3, 0)) d.Transparency = k > .97 and 1 or 0 gl.Brightness = 1.8 * (1 - k) + .1 local p, l = V(2.6, 7.6, 4.1), V(.45, 3.7, .1) cam(glide(p, l, t, 27, .08, -12, -1.0), l, 46, -7) end end
-- he eats, seen from the other corner; the memory comes with it
function S.s9() begin("KITCHEN") local b = who("Boy", "bite") pie("pie_cut", .2, TY, .8, 200, 1) local sl, cr, th = slice(b, -1), crumbs(.3), thread(.07) local g, gl = glow(.7, 4, C(255, 60, 46))
	return function(t) local bt = t >= .3 local pull = out(.3, .56, t) * .5 seat(b, 4 + 5 * sm(0, .26, t) - 5 * pull) R.j(b, "NK", -2 - 5 * sm(.05, .27, t) + 8 * pull, 26) R.j(b, "LA", 26, 0) F.set(b, bt and "chew2" or "bite") local m = sl(pull, bt) cr(t, m) g.CFrame = CF(m + V(.2, 0, .5)) local a, e = m + V(-.5, .3, .55), o + V(-4.2, 6.6, -2.6) th({ e, e + V(1.0, .9, .6), a + V(-1.0, 1.1, .2), a }, t) local p, l = V(1.9, 5.5, 1.1), V(-.6, 4.5, -2.8) cam(glide(p, l, t, 23, .1, -13), l, 46, -6) end end
-- it leaves him: the line snaps, his face empties, then he is glad
function S.s10() begin("KITCHEN") local f = who("Finch", "worried") local th = thread(.06)
	return function(t) local h = R.hit(.26, t) local k = sm(.26, .55, t) at(f, 2.2, 3.18, -4.6, 152, 5 - 7 * k) R.j(f, "RA", 50 - 34 * k, -26 + 26 * k) R.j(f, "LA", 46 - 32 * k, -26 + 26 * k) R.j(f, "NK", -5 + 10 * k + 3 * h, 4) F.set(f, t < .26 and "worried" or t < .5 and "blank" or "happy") local a = temple(f, -1) local e = V(-2.4, .5, 2.6) + V(-1.1, .6, .9) * out(.26, .7, t)
		th({ a, a + V(-.7, .5, .5), a + e * .7 + V(0, .5, 0), a + e }, t, t < .26 and 0 or .1 + .75 * out(.26, .62, t), 1) local p, l = V(-1.1, 4.4, -.9), V(2.0, 4.75, -4.5) cam(glide(p, l, t, 24, -.1, 12, .3), l, 40, 6) end end
-- and it goes into the boy, while the man skips away behind him
function S.s11() begin("KITCHEN") local b, f = who("Boy", "chew2"), who("Finch", "happy") local th = thread(.06) local g, gl = glow(.3, 3.2, C(255, 60, 46))
	return function(t) local k, d = sm(.1, 1.2, t), sm(1.0, 1.6, t) seat(b, 6 * d) R.j(b, "NK", 2 - 13 * d, 34 - 6 * d, -3 * d) R.j(b, "RA", 24 - 6 * d, 0) R.j(b, "LA", 24 - 6 * d, 0) F.set(b, t < .3 and "chew2" or t < .55 and "blank" or t < 1.05 and "worried" or "sad")
		local e = temple(b, -1) th({ e, e + V(-.6, .7, .7), e + V(-1.6, .2, 1.2), e + V(-2.6, .9, .6) }, t, 0, 1 - k) g.CFrame = CF(e + V(-.3, .1, .3)) gl.Brightness = .9 * k
		local w = t / .42 * pi local s = cos(w) at(f, -5.0 - 4.4 * t, 3.1 + .28 * math.abs(sin(w)), -2.95 - .1 * t, 94, 2) R.j(f, "RL", 42 * s, 0) R.j(f, "LL", -42 * s, 0) R.j(f, "RA", -40 * s, 0) R.j(f, "LA", 40 * s, 0) local p, l = V(3.0, 5.2, -.7), V(-1.0, 4.45, -2.75) cam(glide(p, l, t, 56, .13, -20, .3), l, 55, -4) end end
-- a whole street of them, from above the door; everyone moves up one
function S.s12() begin("LANE", 24) local T, Q = {}, { "Finch", "T1", "T4", "Bell", "T2", "T3", "T5", "T1", "T4", "T2" } for i, n in Q do local r = who(n, i % 2 == 0 and "worried" or "sad", "Q" .. i) local p = kit("pie_whole", .72) local q = kit("pie_dish", .72) T[i] = { r, p, q, r:GetScale() } end local b = who("Boy", "happy")
	return function(t) for i, x in T do local r, k = x[1], x[4] local t0 = .05 + i * .035 local u = sm(t0, t0 + .5, t) local s = u > 0 and u < 1 and sin(u * 2 * pi) or 0 local z, X = -7.6 + i * 4.2 - 1.3 * u, i % 2 == 0 and .9 or -.7 at(r, X, 3 * k, z, (i % 3 - 1) * 10, 0) R.j(r, "RL", 24 * s, 0) R.j(r, "LL", -24 * s, 0) R.j(r, "RA", 78, -8) R.j(r, "LA", 78, -8) R.j(r, "NK", 2, (i % 3 - 1) * 14) local cf = CF(o + V(X, 3.32 * k, z - 1.75 * k)) x[2]:PivotTo(cf * A(0, i, 0) * CF(0, .04, 0)) x[3]:PivotTo(cf) end
		at(b, .1, 2.52, -9.9, 180, 0) local g = sm(.1, .5, t) R.j(b, "RA", 16 + 54 * g, 0) R.j(b, "LA", 16 + 54 * g, 0) local p, l = V(6.4, 11.8, -25.2), V(-1.2, 4.9, 4) cam(glide(p, l, t, 26, .06, -8, -1.4), l, 56, 4) end end

function O.pose(n, t) if cur ~= n then up = S[n]() cur = n end up(t) return n end
return O
