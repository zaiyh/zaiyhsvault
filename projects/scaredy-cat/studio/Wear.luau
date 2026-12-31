-- What the story puts on people: the cape (real cloth, moved point by point), the mittens and the frost. Everything is a function of time, so any frame renders alone.
local W, AS, V, CF, A, C, rad, sin, cos = {}, game:GetService("AssetService"), Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB, math.rad, math.sin, math.cos
W.RED = C(200, 26, 34)
local function weld(rig, limb, n, size, c0, col, mat, shape) local u = rig:GetScale() local p = Instance.new("Part") p.Name = n p.Size = size * u p.Color = col p.Material = mat or Enum.Material.SmoothPlastic p.CanCollide = false p.CanQuery = false p.Massless = true p.TopSurface = 0 p.BottomSurface = 0 if shape then p.Shape = shape end
	local w = Instance.new("Weld") w.Part0 = limb w.Part1 = p w.C0 = CF(c0.Position * u) * c0.Rotation w.Parent = p p.Parent = rig return p end
-- cape(rig) -> move(t, o). o.lift 0 hangs, 1 flies; o.flap degrees of ripple; o.wind world direction it is blown (default: behind the back); o.floor world height it may not go under; o.len
local NX, NY = 12, 16
function W.cape(rig, col, len) local u, em, id = rig:GetScale(), AS:CreateEditableMesh(), {} col = col or W.RED
	for j = 0, NY do id[j] = {} for i = 0, NX do id[j][i] = em:AddVertex(V(i / NX * 2 - 1, -j / NY * 3, 0)) end end
	for _, s in { -1, 1 } do local a = V(9, 9, 9) * s em:AddTriangle(em:AddVertex(a), em:AddVertex(a - V(.002, 0, 0) * s), em:AddVertex(a - V(0, .002, 0) * s)) end   -- keeps the mesh's box the same size while the cloth moves
	for j = 0, NY - 1 do for i = 0, NX - 1 do em:AddTriangle(id[j][i], id[j + 1][i], id[j + 1][i + 1]) em:AddTriangle(id[j][i], id[j + 1][i + 1], id[j][i + 1]) end end
	local p = AS:CreateMeshPartAsync(Content.fromObject(em), { CollisionFidelity = Enum.CollisionFidelity.Box }) p.Name = "Cape" p.Anchored = true p.CanCollide = false p.CanQuery = false p.DoubleSided = true p.Color = col p.Material = Enum.Material.SmoothPlastic p.Parent = rig
	local T = rig.Torso weld(rig, T, "CapeCollar", V(2.08, .2, 1.1), CF(0, 1.0, 0), col:Lerp(C(0, 0, 0), .12)) weld(rig, T, "CapeKnot", V(.42, .42, .3), CF(0, .84, -.58), col:Lerp(C(0, 0, 0), .12), nil, Enum.PartType.Ball) for _, s in { -1, 1 } do weld(rig, T, "CapeTie", V(.2, .5, .1), CF(s * .16, .6, -.56) * A(0, 0, rad(s * 22)), col:Lerp(C(0, 0, 0), .2)) end
	return function(t, o) o = o or {} local lift, flap, L = o.lift or .06, o.flap or 5, (len or 3.1) * u local tc = T.CFrame local back = tc.ZVector * V(1, 0, 1) back = back.Magnitude > .2 and back.Unit or V(0, 0, 1) local w = o.wind and o.wind.Unit or back local o0 = CF(tc.Position) p.CFrame = o0
		for i = 0, NX do local x = i / NX * 2 - 1 local q = (tc * CF(x * 1.0 * u, 1.0 * u, .53 * u)).Position local side = tc.XVector * x
			for j = 0, NY do local v = j / NY if j > 0 then local a = rad(5 + 74 * lift * (.45 + .55 * v) + flap * (.3 + v) * sin(t * 9.4 - v * 5.2 + x * .9)) q += (V(0, -cos(a), 0) + w * sin(a)) * (L / NY) + side * (.42 * u / NY) end
				local r = q + back * (.13 * u * v * cos(x * 7.8 + sin(t * 3.1) * .5)) local l = tc:PointToObjectSpace(r) if l.Z < .54 * u and l.Y > -3 * u and l.Y < 1.05 * u and math.abs(l.X) < 1.6 * u then r = tc * V(l.X, l.Y, (.54 + .03 * v) * u) end
				if o.floor and r.Y < o.floor + .05 then r = V(r.X, o.floor + .05 + .04 * cos(x * 7.8), r.Z) + w * (o.floor - r.Y) * .6 end if o.lay then r = o.lay(x, v) end em:SetPosition(id[j][i], o0:PointToObjectSpace(r)) end end end end
-- mittens: the knitted model from scripts/blender/props/mitten.py (library/props/mitten, pushed with library/mesh/push.py scaredy-cat mitten ...). k 1 small, 1.35 the biggest
function W.mittens(rig, k) k = k or 1 for _, x in rig:GetChildren() do if x.Name == "Mitten" then x:Destroy() end end local SS, u = game.ServerStorage, rig:GetScale() * k
	local kit = SS:FindFirstChild("MittKit") if not kit then kit = Instance.new("Folder") kit.Name = "MittKit" for n, l in require(SS.PaintedMesh:Clone()).build(SS.MeshData.mitten, kit) do for _, p in l do p:SetAttribute("Of", n) end end kit.Parent = SS end
	for _, s in { "Left", "Right" } do local arm = rig[s .. " Arm"] for _, q in kit:GetChildren() do if q:GetAttribute("Of") == "mitt" .. s:sub(1, 1) then local p = q:Clone() p.Name = "Mitten" p.Anchored = false p.CanCollide = false p.Massless = true p.Size *= u
		local w = Instance.new("Weld") w.Part0 = arm w.Part1 = p w.C0 = CF(q:GetAttribute("Mid") * u - V(0, arm.Size.Y / 2, 0)) w.Parent = p p.Parent = rig end end end end
-- frost: k 0..1 climbs from the hands and feet up to the face. Skin goes blue, a skin of ice lies on the clothes, needles grow on edges
local BLUE, ICE = C(120, 178, 226), C(120, 184, 234)
local function icicle(rig, limb, len, w, at, u) local q = weld(rig, limb, "Frost", V(w, len, w), CF(0, 0, 0), C(226, 242, 255)) q.Transparency = .12 q.CastShadow = false local m = Instance.new("SpecialMesh") m.MeshType = Enum.MeshType.Sphere m.Parent = q
	local wd = q:FindFirstChildOfClass("Weld") local p = limb.CFrame * CF(at * u) wd.C0 = limb.CFrame:Inverse() * CF(p.Position - V(0, len * u * .5, 0)) * A(math.pi, 0, 0) return q end   -- hangs straight down whatever the limb does: put the frost on after the pose
function W.frost(rig, k, only) local u, rnd = rig:GetScale(), Random.new(5) for _, x in rig:GetChildren() do if x.Name == "Frost" then x:Destroy() end end local bc = rig:FindFirstChildOfClass("BodyColors") local sk = rig:GetAttribute("Skin") or rig.Head.Color rig:SetAttribute("Skin", sk)
	local function amt(a, b) return math.clamp((k - a) / (b - a), 0, 1) end
	local P = { ["Left Arm"] = amt(0, .4), ["Right Arm"] = amt(0, .4), ["Left Leg"] = only and 0 or amt(.1, .5), ["Right Leg"] = only and 0 or amt(.1, .5), Torso = only and 0 or amt(.35, .8), Head = only and 0 or amt(.65, 1) }
	for n, a in P do local l = rig[n] local col = sk:Lerp(BLUE, a) l.Color = col if bc then local key = n:gsub(" ", "") .. "Color3" bc[key] = col end
		if a > 0 and n ~= "Head" then local s = l.Size / u local h = s.Y * a local mit = n:find("Arm") and rig:FindFirstChild("Mitten") if mit then h = math.max(0, h - .95) end local up = n:find("Leg") or n:find("Arm") local lo = -s.Y / 2 + (mit and .95 or 0) local y = lo + h / 2 local p = weld(rig, l, "Frost", V(s.X + .035, math.max(h, .02), s.Z + .035), CF(0, y, 0), ICE, Enum.Material.Ice) p.Transparency = .5 p.CastShadow = false
			for i = 1, n:find("Leg") and 0 or math.floor(6 * a) do local side = i % 2 * 2 - 1 icicle(rig, l, rnd:NextNumber(.34, .8), rnd:NextNumber(.08, .13), V(side * (s.X / 2 - .06), n == "Torso" and -s.Y / 2 + .05 or lo + .04, rnd:NextNumber(-.42, .42)), u) end end end
	if P.Head > 0 then for _, h in rig:GetChildren() do if h:IsA("Accessory") and h:FindFirstChild("Handle") and h.Name ~= "Cape" then local hb = h.Handle for i = 1, math.floor(7 * P.Head) do local a = i * .9 icicle(rig, rig.Head, rnd:NextNumber(.16, .34), .11, V(sin(a) * .6, .12, cos(a) * .6), u) end break end end end end
-- a round man: the torso itself is deeper and wider, so his shirt still wraps it; arms and legs move out to fit
function W.belly(rig, d, w) local T = rig.Torso w = w or 1.12 local x = T.Size.X T.Size = V(x * w, T.Size.Y, T.Size.Z * (d or 1.5)) for _, q in { { "Left Shoulder", -1 }, { "Right Shoulder", 1 } } do T[q[1]].C0 += V(q[2] * x * (w - 1) / 2, 0, 0) end end
-- a wasp (library/props/wasp): veined wings, six legs. Its own +z is the tail; the pivot is where the first, ball-built one had it, so it still lands on a nose
function W.wasp(k) local SS = game:GetService("ServerStorage") local m = Instance.new("Model") m.Name = "Wasp" for _, l in require(SS.PaintedMesh:Clone()).build(SS.MeshData.wasp, m) do for _, p in l do p.Anchored = true p.CanCollide = false p.CastShadow = false p.Size *= k p.CFrame = CF(p:GetAttribute("Mid") * k) if p.Name:find("wing") then p.Transparency = .3 end end end m.WorldPivot = CF(0, -.09 * k, .1 * k) return m end
-- the store bulldog's extras (library/props/dog_bits): wet nose, glint in the eyes, folds, worn tag. Its own mesh stays as it is. drool: true keeps the string at its lips
function W.dog(m, drool) local SS = game:GetService("ServerStorage") local d = m:FindFirstChild("English Bulldog", true) local k = d.Size.Y / 2.714187 for _, l in require(SS.PaintedMesh:Clone()).build(SS.MeshData.dog_bits, m) do for _, p in l do if p.Name:find("drool") and not drool then p:Destroy() continue end p.Anchored = true p.CanCollide = false p.Size *= k p.CFrame = d.CFrame * CF(p:GetAttribute("Mid") * k - Vector3.new(0, 1.357 * k, 0)) if p.Name:find("drool") then p.Transparency = .35 p.CastShadow = false elseif p.Name:find("tag") then p.Material = Enum.Material.Metal end end end end
-- s13, s64: the brother asleep on the lion. LION[s][c]: how high the lion's top is (library/props/lion at y 1.62), s -3.5 .. 1 along him by .5, c -2.5 .. 2.5 across him by .25 (+ is the pen side)
local LION = {
	{ 4.19, 4.21, 4.26, 4.41, 4.59, 4.67, 4.68, 4.65, 4.62, 4.51, 4.35, 4.25, 4.21, 4.10, 3.86, 3.28, 1.90, 1.90, 1.99, 2.36, 2.49 },
	{ 4.20, 4.22, 4.47, 4.64, 4.79, 4.93, 4.97, 4.94, 4.86, 4.78, 4.66, 4.48, 4.21, 4.09, 3.87, 3.34, 2.28, 1.90, 1.99, 2.18, 2.61 },
	{ 4.22, 4.29, 4.57, 4.74, 4.86, 4.96, 5.02, 5.01, 4.95, 4.87, 4.77, 4.61, 4.36, 4.01, 3.67, 3.06, 2.69, 2.12, 1.90, 1.91, 1.90 },
	{ 4.14, 4.26, 4.54, 4.70, 4.83, 4.93, 5.00, 5.04, 5.02, 4.92, 4.81, 4.70, 4.52, 4.30, 3.88, 3.03, 2.67, 2.29, 2.17, 1.90, 1.90 },
	{ 3.79, 4.05, 4.36, 4.58, 4.75, 4.86, 4.96, 5.08, 5.09, 5.05, 4.98, 4.90, 4.78, 4.63, 4.37, 3.92, 2.35, 2.34, 2.26, 2.04, 1.90 },
	{ 3.06, 3.58, 4.19, 4.51, 4.74, 4.91, 5.02, 5.14, 5.22, 5.22, 5.14, 5.06, 4.97, 4.85, 4.62, 4.39, 3.92, 2.20, 2.36, 1.90, 1.90 },
	{ 2.37, 2.78, 4.09, 4.51, 4.72, 4.92, 5.05, 5.14, 5.23, 5.24, 5.21, 5.14, 5.04, 4.93, 4.78, 4.68, 4.58, 4.63, 4.61, 4.13, 3.78 },
	{ 2.32, 2.30, 3.98, 4.46, 4.69, 4.89, 5.04, 5.11, 5.19, 5.22, 6.09, 6.00, 5.91, 5.90, 5.69, 5.69, 5.59, 5.56, 5.19, 4.91, 4.45 },
	{ 3.77, 3.74, 4.80, 5.02, 5.40, 5.54, 5.74, 6.05, 6.08, 6.18, 6.19, 6.21, 6.26, 6.16, 6.05, 5.92, 5.83, 5.69, 5.44, 5.22, 4.68 },
	{ 4.09, 4.62, 4.85, 5.21, 5.55, 5.74, 5.79, 6.08, 6.31, 6.25, 6.22, 6.22, 6.26, 6.23, 6.17, 6.00, 5.93, 5.75, 5.58, 5.39, 5.07 },
}
local HX, HZ = .8902, .4555
local function lionTop(s, c) local a, b = math.clamp((s + 3.5) * 2, 0, 8.99), math.clamp((c + 2.5) * 4, 0, 19.99) local i, j = math.floor(a), math.floor(b) local p, q = LION[i + 1], LION[i + 2] a -= i b -= j return (p[j + 1] * (1 - b) + p[j + 2] * b) * (1 - a) + (q[j + 1] * (1 - b) + q[j + 2] * b) * a end
-- on(k): his root, hips down on the lion's back, chest and cheek up on the mane. lay(o, side, k): the cape over him and down the lion's side; side 1 toward the pen, -1 toward the path. k: the breath, kick: a leg twitching under it
function W.onLion(o, k) local H = V(HX * .884, .467, HZ * .884).Unit local X = H:Cross(V(0, 1, 0)).Unit return CF(o + V(-.36, 6.13 * k, -.03)) * CFrame.fromMatrix(V(0, 0, 0), X, H, X:Cross(H).Unit) end
local ACR = { -1.3, -1.05, -.8, -.4, 0, .4, .75, .95, 1.1, 1.28, 1.48, 1.68, 1.9 }
function W.lionCape(o, side, k, kick) return function(x, v) local u = (1 - x) / 2 * NX local i = math.clamp(math.floor(u), 0, NX - 1) local c = ACR[i + 1] + (ACR[i + 2] - ACR[i + 1]) * (u - i) local s = .28 - .5 * math.clamp((c - .55) / .5, 0, 1) - 2.75 * v
	local y = math.max(6.72 + .53 * (s + .3), 6.33 + .25 * (s + 1) + (kick or 0) * math.clamp(-s - .8, 0, 1.6)) - math.max(0, math.abs(c) - .8) * 3.1 + .05 * sin(v * 9 + c * 5) y = math.max(y, lionTop(s, c * side) + .07 + .03 * sin(c * 9 + v * 4)) return o + V(-.1 + HX * s - HZ * c * side, y * k, .1 + HZ * s + HX * c * side) end end
-- a frozen hand on each arm (library/props/frost_hand): grow(k) 0 finger tips only .. 1 the whole hand
function W.frostHands(rig) local SS, u, L = game:GetService("ServerStorage"), rig:GetScale(), {} for _, n in { "Left Arm", "Right Arm" } do for _, l in require(SS.PaintedMesh:Clone()).build(SS.MeshData.frost_hand, rig) do for _, p in l do p.Anchored = true p.CanCollide = false p.CastShadow = false table.insert(L, { p, rig[n], p.Size * u, p:GetAttribute("Mid") * u }) end end end
	return function(k) local g = .12 + .88 * k for _, q in L do q[1].Size = q[3] * V(1, g, 1) q[1].CFrame = q[2].CFrame * CF(q[4].X, q[4].Y * g - 1.09 * u, q[4].Z) end end end
return W
