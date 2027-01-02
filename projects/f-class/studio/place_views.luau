-- people and lens for each view of a place: who = { outfit, x, z, yaw (0 = looks away from the lens, 180 = at it), face, sit? }
local SS, V, CF, A, rad, WS = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, math.rad, workspace local W, F = require(SS.World:Clone()), require(SS.Faces:Clone())
local o = WS:FindFirstChild("LOOK") if o then o:Destroy() end o = WS:FindFirstChild("PLACEPEOPLE") if o then o:Destroy() end o = Instance.new("Folder") o.Name = "PLACEPEOPLE" o.Parent = WS
for _, x in WS:GetChildren() do if x.Name:sub(1, 3) == "ZF_" then x:Destroy() end end local O = W.use("@SET@") local set = W.folder("@SET@")
local function copy(name, k, cf) for _, l in SS.MeshCache.grandma_tools[name]:GetChildren() do local p = l:Clone() p.Size *= k p.CFrame = CF(O) * cf * CF(l:GetAttribute("Mid") * k) p.Parent = o end end
local VIEWS = { HOUSE = {
	wide = { eye = V(-9.2, 3.5, 10.9), at = V(1.5, 3.3, -4.5), fov = 58, who = { { "Poppy", .4, .4, 150, "grin" }, { "Grandma", 2.6, -1, 140, "happy" }, { "Toby", -3.4, 1.0, 215, "hopeful" } } },
	corner = { eye = V(-1, 3.3, 7.4), at = V(5.4, 3, -5), fov = 55, who = { { "Poppy", 1.1, 1.2, 190, "grin" }, { "Grandma", 4.4, .8, 170, "happy" } } },
	door = { eye = V(-1.2, 3.6, -8.2), at = V(-9.5, 3.2, 3.4), fov = 60, who = { { "Toby", -8.6, 3, -50, "hopeful" } } },
	table = { eye = V(-6.4, 3.9, .6), at = V(3.4, 2.9, -5.4), fov = 55, who = { { "Grandma", .6, -.5, 120, "happy" } } },
	bench = { eye = V(11.6, 4.4, 11.3), at = V(4.5, 3.2, -5), fov = 58, who = { { "Toby", 3.6, 1.6, 30, "calm" } } },
	all = { eye = V(0, 5.2, 11.7), at = V(0, 3.9, -6), fov = 66, who = { { "Poppy", 2, 1.2, 165, "grin" }, { "Grandma", 4.6, 1.8, 150, "happy" }, { "Toby", -1.6, 1.4, 195, "hopeful" } } },
}, HALL = {
	aisle = { eye = V(1.2, 2.6, 34), at = V(.2, 8.6, -40), fov = 62, who = { { "Toby", -1.6, 20.5, 190, "hopeful" } } },
	under = { eye = V(-5.2, .8, 29), at = V(-2.2, 3.6, 0), fov = 66, who = { { "Toby", -2.6, 20.6, 200, "calm" } } },
	throne = { eye = V(-2.4, 2.1, -23), at = V(.3, 9.4, -48), fov = 62, who = { { "Toby", 1.1, -33.5, 0, "calm" } } },
	table = { eye = V(-7.2, 5.2, 33.6), at = V(-7.0, 4.3, 10), fov = 60, who = { { "Toby", -2.9, 24.5, 130, "calm" } } },
	seats = { eye = V(-2.6, 4.4, 35), at = V(-8.4, 3.2, 20), fov = 58, who = {} },
	doors = { eye = V(2.2, 3.8, 16), at = V(0, 9, 44), fov = 62, who = { { "Dad", -1.9, 30, 0, "prim" }, { "Mom", 1.9, 30.5, 0, "prim" } } },
	all = { eye = V(0, 7, 42), at = V(0, 9, -40), fov = 60, who = { { "Toby", -3, 21.5, 160, "calm" } } },
}, KDARK = {
	strip = { eye = V(1.6, 2.2, 31), at = V(-1.6, 3.6, 14), fov = 60, who = { { "Toby", -3, 20.5, 190, "calm" } } },
	king = { eye = V(-2.6, 2.4, -20), at = V(.9, 7.6, -48), fov = 62, who = { { "Toby", -.6, -30.5, 0, "calm" } } },
	lock = { eye = V(1.4, 3.2, 30), at = V(0, 6.8, 44), fov = 56, who = {} },
}, CHAPEL = {
	cribs = { eye = V(-3.3, 5.2, 21.5), at = V(-6.3, 1.2, 12.4), fov = 58, who = {} },
	clerk = { eye = V(.2, 3.4, -.6), at = V(6.4, 3.6, -8.6), fov = 62, who = {} },
	row = { eye = V(-1.2, 2.6, 25), at = V(-6.2, 1.9, 8), fov = 56, who = {} },
	mirror = { eye = V(1.3, 2.3, -3.4), at = V(0, 8.6, -18), fov = 66, who = {} },
	wide = { eye = V(-.4, 3.0, 25), at = V(.3, 7.2, -18), fov = 62, who = { { "Dad", .9, 6, 0, "prim" }, { "Mom", -1.5, 5.4, 0, "prim" } } },
	parents = { eye = V(-.5, 5.3, -14.6), at = V(.1, 4.7, 0), fov = 60, who = { { "Dad", 1.5, -7.4, 0, "prim" }, { "Mom", -1.6, -7.6, 0, "prim" } } },
}, PARENTS = {
	portrait = { eye = V(.1, 3.6, 9.4), at = V(.1, 5.3, -7), fov = 56, who = { { "Dad", -2.5, -3.1, 172, "prim" }, { "Mom", 2.5, -3.1, 188, "prim" } } },
	tea = { eye = V(5.6, 4.9, 6.4), at = V(-5.5, 3.6, .6), fov = 56, who = { { "Mom", -.6, 2.4, 226, "prim" } } },
	room = { eye = V(-3.2, 4.2, 11.6), at = V(1.2, 4.6, -5), fov = 66, who = { { "Dad", -3.3, -2.6, 172, "prim" } } },
}, YARD = {
	yard = { eye = V(3.5, 4, 14.5), at = V(-.6, 8, -20), fov = 64, who = { { "Toby", .6, 1.5, 184, "hopeful" } } },
	stable = { eye = V(8.5, 4.6, 9), at = V(-17, 5.4, -4.6), fov = 62, who = { { "Toby", -4.6, 1.6, 130, "hopeful" } } },
	wall = { eye = V(-5.5, 4.2, 1.2), at = V(17, 5.2, -2.4), fov = 64, who = { { "Toby", 11.5, -1.6, 96, "worried" } } },
	gate = { eye = V(1.2, 3, -52), at = V(0, 18, -100), fov = 64, who = { { "Toby", -1.4, -66, 0, "prim" } } },
}, YDUSK = {
	gate = { eye = V(1.2, 3, -52), at = V(0, 18, -100), fov = 64, who = { { "Toby", -1.4, -66, 0, "prim" } } },
	row = { eye = V(-3, 3.6, -74), at = V(-10.5, 4.4, -86), fov = 60, who = { { "Toby", -6.3, -80.5, 200, "prim" } } },
}, DUNGEON = {
	giant = { eye = V(3.2, 1.7, 2.6), at = V(-1.3, 8.2, -15), fov = 70, troll = true, lamp = V(2.4, 3.8, -5.4), who = { { "Toby", 3.5, -5.6, 205, "worried" } } },
	hide = { eye = V(7.6, 3, 6), at = V(7.7, 6.5, -16), fov = 63, hide = true, lamp = V(6, 3.4, -6), who = { { "Toby", 4.5, -6.4, 236, "worried" } } },
	face = { eye = V(3.4, 4.6, .5), at = V(-3.1, 9.6, -14), fov = 60, troll = true, lamp = V(4, 2.6, -4), who = {} },
	bones = { eye = V(-1.2, 3.4, 1.4), at = V(-9.4, 2.9, -11), fov = 56, lamp = V(-3, 5.4, -2.6), who = {} },
	nest = { eye = V(6, 3.6, -3.4), at = V(11.8, .8, -9.4), fov = 54, lamp = V(7.4, 4.6, -5), who = {} },
	eyes = { eye = V(1.6, 2.6, -25), at = V(-.4, 6.2, 2), fov = 62, lamp = V(.2, 3.4, -6.4), who = { { "Toby", 0, -4.5, 4, "worried" } } },
	empty = { eye = V(10, 14, 11), at = V(-1, 2, -13), fov = 64, lamp = V(1.6, 5.6, -5.6), who = { { "Toby", -.5, -8, 205, "worried" } } },
	stick = { eye = V(-9.4, 1.5, -24.6), at = V(-11.2, .9, -32), fov = 46, lamp = V(-8.4, 3.6, -27.6), who = {} },
	hole = { eye = V(-8.3, 2.1, -23), at = V(-9.7, 2.3, -35), fov = 56, lamp = V(-9.2, 4, -27.5), who = { { "Toby", -7.3, -31.6, 330, "worried" } } },
}, CITY = {
	s23 = { eye = V(-7, 25, 121), at = V(0, 50, -150), fov = 50, who = {} },
	street = { eye = V(2.4, 3.2, 74), at = V(0, 22, -150), fov = 60, who = { { "Toby", 1.2, 61, 0, "hopeful" } } },
}, CDAWN = {
	s73 = { eye = V(3.4, 9.5, 41), at = V(-.6, 14, -90), fov = 62, who = { { "Toby", 0, 30, 4, "worried" } } },
	s74 = { eye = V(-10.4, 2.5, 38.5), at = V(3, 2.5, 25), fov = 60, who = { { "Toby", 0, 30, 200, "worried" } } },
	s78 = { eye = V(-1.6, 2.4, 36.5), at = V(.4, 5.6, 20), fov = 62, who = { { "Toby", 0, 30, 190, "worried" } } },
	s73 = { eye = V(3.4, 9.5, 41), at = V(-.6, 21, -90), fov = 64, who = { { "Toby", 0, 30, 4, "worried" } } },
	s79 = { eye = V(0, 31, 55), at = V(0, 0, 27), fov = 60, who = { { "Toby", 0, 30, 170, "worried" } } },
}, CNIGHT = {
	s104 = { eye = V(3.4, 43.5, -108.6), at = V(0, 4, 60), fov = 58, who = {} },
	crooked = { eye = V(0, 6, 104), at = V(1.4, 9, 127), fov = 46, who = {} },
	lane = { eye = V(-3, 2.8, 84), at = V(1.2, 7, 127), fov = 58, who = {} },
	s102 = { eye = V(-1.2, 79.2, -126), at = V(-.6, 76.9, -116), fov = 62, show = "PWIN_", who = { { "Toby", -.9, -120.8, 176, "happy", y = 72 } } },
	s106 = { eye = V(66, 68, -147), at = V(36, 55, -121), fov = 66, show = "PHOLE_", who = {} },
}, JGARDEN = {
	s15 = { eye = V(-4, 2.0, -27), at = V(.6, 10.4, 3), fov = 66, who = { { "Toby", 8.9, -2.2, 176, "happy", y = 6.2 } } },
}, JPORTRAIT = {
	s21 = { eye = V(-8.2, 6.0, -16.5), at = V(.2, 6.0, 3), fov = 60, who = { { "Toby", 3.1, 2.6, -20, "happy", y = 1.2 } } },
}, JOFFICE = {
	s35 = { eye = V(-3.9, 3.1, -7.6), at = V(.3, 3.7, 2), fov = 56, who = { { "Toby", 0, 1.7, 0, "sad", sit = 1.1 } }, dogs = function() return { { "baron", CF(-2.6, 0, -1.7) * A(0, rad(-12), 0), 1.05, "sit", tie = true } } end },
}, JHILL = {
	s38 = { eye = V(9.6, 7.6, -9.5), at = V(-1.6, 3.2, 4.5), fov = 62, who = { { "Toby", 0, 0, 0, "sad", lie = 78, y = 3.3 } }, dogs = function() return { { "baron", CF(5.6, 1.29, -.6) * A(0, rad(62), 0), 1.2, "howl", wear = { "jk_b", "veil", "head", CF(0, .38, .12) * A(rad(28), math.pi, 0), .46 } } } end },
}, JSKY = {
	s64 = { eye = V(-16, 139, -32), at = V(2, 133, 34), fov = 66, who = {} },
}, JTERRACE = {
	s65 = { eye = V(3.2, 5.6, -20), at = V(-.9, 8.6, 4), fov = 66, who = { { "King2", 1.2, -6.4, 24, "calm", sit = 1.45, arms = { 20, 96 } } } },
}, JDOGS = {
	s83 = { eye = V(-6.5, 2.0, -16), at = V(.8, 10.5, 12), fov = 66, who = { { "Butler", 0, 0, 0, "yell", cf = CF(1.4, 6.2, 4.6) * A(0, rad(10), 0) * A(rad(38), 0, rad(-8)), arms = { 168, 150 } } }, dogs = function() local R, L = Random.new(8), {} local y = function(z) return math.max(0, math.ceil(z / 1.5)) * .95 end local P = { "run", "gather", "leap", "run" }
		for row = 0, 8 do for i = -3, 3 do local z, x = row * 3.1 - 1.5 + R:NextNumber(-.9, .9), i * 2.5 + R:NextNumber(-.8, .8) if not (math.abs(x - 1.4) < 1.9 and z > -.6 and z < 8) and R:NextNumber() < .86 then L[#L + 1] = { "pack_dog_" .. R:NextInteger(0, 2), CF(x, y(z) + .1, z) * A(0, rad(R:NextNumber(-24, 24)), 0) * A(z > 0 and rad(-27) or 0, 0, 0), R:NextNumber(.95, 1.35), P[R:NextInteger(1, 4)] } end end end
		for _, q in { { 0, -.4, 5.9, 2.6, 30, "leap" }, { 1, 3.6, 6.4, 3.4, -28, "leap" }, { 2, 1.7, 8.6, 6.4, 6, "leap" }, { 0, 4.6, .2, -7.4, 20, "run" }, { 1, -4.0, .1, -6.2, -12, "gather" }, { 2, .4, .1, -4.4, 4, "run" } } do L[#L + 1] = { "pack_dog_" .. q[1], CF(q[2], q[3], q[4]) * A(0, rad(q[5]), 0), 1.2, q[6] } end return L end },
}, GDAWN = {
	s72 = { eye = V(-5.5, 1.9, -61), at = V(1, 13.4, -100), fov = 72, who = { { "Toby", -.6, -75, 180, "worried" } } },
}, OEVE = {
	s28 = { eye = V(-3.4, 13.2, -45), at = V(-.4, 9.6, 4), fov = 60, who = { { "Toby", 2.0, -26.4, 176, "happy" } } },
	house = { eye = V(2.6, 3.4, -25), at = V(-.6, 7.4, 0), fov = 60, who = {} },
}, ONIGHT = {
	s46 = { eye = V(-7.4, 2.9, -20.5), at = V(-.9, 5.9, -5), fov = 62, who = { { "Toby", -2.2, -10.3, 20, "sad", sit = .74 } } },
}, ORAID = {
	s107 = { eye = V(-1.8, 2.3, -30.4), at = V(.1, 6.6, 0), fov = 70, who = { { "Toby", -.8, -18, 184, "worried" } } },
	s116 = { eye = V(3.4, 2.6, -11), at = V(-.4, 17, -50), fov = 68, who = {}, left = true },
}, STREET = {
	front = { eye = V(3.6, 3.3, 9), at = V(-9, 4.6, -1.5), fov = 58, who = { { "Toby", -3.4, 2.6, 215, "hopeful" } } },
	street = { eye = V(3.2, 3, 21), at = V(-2.4, 6, -12), fov = 60, who = { { "Toby", .6, 9.5, 170, "hopeful" } } },
	close = { eye = V(-4.6, 4.4, 5.4), at = V(-10.4, 4.6, -1), fov = 50, who = {} },
}, } local v = VIEWS["@SET@"]["@VIEW@"]
for _, q in v.who do local r = SS.Outfits[q[1]]:Clone() r.Parent = o F.set(r, q[5]) if q.sit then for _, j in r:GetDescendants() do if j:IsA("Motor6D") and j.Name:match("Hip$") then j.C0 *= A(0, 0, rad(j.Name:match("^Right") and 84 or -84)) end end end local low, hrp = 9e9, r.HumanoidRootPart for _, p in r:GetDescendants() do if p:IsA("BasePart") and p.Transparency < 1 then low = math.min(low, p.Position.Y - p.Size.Y / 2) end end local off = hrp.CFrame:ToObjectSpace(r:GetPivot()) r:PivotTo(CF(O + V(q[2], hrp.Position.Y - low + (q.sit or q.y or 0), q[3])) * A(0, rad(q[4]), 0) * off) if q.lie then hrp.CFrame = CF(O + V(q[2], q.y, q[3])) * A(0, rad(q.lie), 0) * A(rad(-90), 0, 0) end if q.cf then hrp.CFrame = CF(O) * q.cf end
	if q.arms then for i, n in { "Left Shoulder", "Right Shoulder" } do local j = r.Torso[n] j.C0 *= A(0, 0, rad(q.arms[i] * (i == 1 and -1 or 1))) end end
	if ACT then ACT(r, q, O) end
	for _, x in q.hold or {} do local lib = require(SS.Surface:Clone()).build(SS.MeshData[x[1]], r) for k, L in lib do for _, p in L do if k == x[2] then p.Name = "Hold" p.Size *= x[5] or 1 p.CFrame = r[x[3]].CFrame * x[4] * CF(p:GetAttribute("Mid") * (x[5] or 1)) else p:Destroy() end end end end end
if v.dogs then local D = require(SS.Dog:Clone()) for _, d in v.dogs() do local m, at = D.put(d[1], o, CF(O) * d[2], d[3], d[4]) if d.wear then local lib = require(SS.Surface:Clone()).build(SS.MeshData[d.wear[1]], m) for k, L in lib do for _, p in L do if k == d.wear[2] then p.Name = "Wear" p.Size *= d.wear[5] p.CFrame = at(d.wear[3]) * d.wear[4] * CF(p:GetAttribute("Mid") * d.wear[5]) else p:Destroy() end end end end
	if d.tie then for i, z in { { .16, .13, 0 }, { .2, .46, -.28 }, { .12, .12, -.55 } } do local p = Instance.new("Part") p.Anchored = true p.Name = "Tie" p.Color = Color3.fromRGB(66, 92, 150) p.Material = Enum.Material.Fabric p.Size = V(z[1], z[2], .06) * d[3] p.CFrame = at("body") * CF(V(0, .02 + z[3] * .9, 1.02 - z[3] * .1) * d[3]) * A(rad(28), 0, i == 3 and rad(45) or 0) p.Parent = m end end end end
for _, p in WS:GetDescendants() do if p.Name == "TROLL_" then p.Transparency = v.troll and 0 or 1 p.CastShadow = v.troll or false elseif p.Name:sub(1, 7) == "TROLL_L" then p.KL.Enabled = v.troll or false elseif p.Name == "HIDE_" then p.Transparency = v.hide and 0 or 1 p.CastShadow = v.hide or false elseif p.Name:sub(1, 6) == "HIDE_L" then p.KL.Enabled = v.hide or false elseif v.hide and p.Name:sub(1, 5) == "EYES_" then local q = p.Position - O if q.X > -2 and q.Z < 6 then p.Transparency = 1 end elseif v.troll and p.Name:sub(1, 5) == "EYES_" then local q = p.Position - O if q.Z < -5 and q.X > -15 and q.X < 12 and q.Y < 19 then p.Transparency = 1 end end end
for _, p in WS:GetDescendants() do if p.Name:sub(1, 5) == "LEFT_" and p:IsA("BasePart") then p.Transparency = v.left and 0 or 1 p.CastShadow = v.left or false end end
for _, p in WS:GetDescendants() do local k = p:IsA("BasePart") and p.Name:match("^P%u+_") if k == "PWIN_" or k == "PHOLE_" then local on = v.show == k local l = p:FindFirstChild("KL") if l then l.Enabled = on else p.Transparency = on and 0 or 1 p.CastShadow = on end end end
if v.lamp then for _, p in WS:GetDescendants() do if p.Name == "HIS_Light" then p.CFrame = CF(O + v.lamp) end end end
local c = WS.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = v.fov c.CFrame = CFrame.lookAt(O + v.eye, O + v.at) c.Focus = CF(O + v.at) return #o:GetChildren()
