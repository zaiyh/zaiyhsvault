-- ROUGH CUT CAST: plain R6 figures made from parts only (nothing from the store). ServerStorage.Outfits.<name>. Real June and the copy are the same child: wild hair and boots, or brushed flat and spotless.
local SS, V, CF, A, C, rad = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB, math.rad local F = require(SS.Faces:Clone()) local SP, BALL, CYL = Enum.Material.SmoothPlastic, Enum.PartType.Ball, Enum.PartType.Cylinder
local OUT = SS:FindFirstChild("Outfits") if OUT then OUT:Destroy() end OUT = Instance.new("Folder") OUT.Name = "Outfits" OUT.Parent = SS
local function add(r, limb, n, size, cf, col, round) local p = Instance.new("Part") p.Name = n p.Size = size p.Color = col p.Material = SP p.CanCollide = false p.CanQuery = false p.Massless = true p.TopSurface = 0 p.BottomSurface = 0 if round then local m = Instance.new("SpecialMesh") m.MeshType = Enum.MeshType.Sphere m.Parent = p end
	local w = Instance.new("Weld") w.Part0 = r[limb] w.Part1 = p w.C0 = cf w.Parent = p p.Parent = r return p end
local function body(q) local r = Instance.new("Model") r.Name = q.n local h = Instance.new("Humanoid") h.RigType = Enum.HumanoidRigType.R6 h.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None h.Parent = r
	local function part(n, s, y, x, col) local p = Instance.new("Part") p.Name = n p.Size = s p.CFrame = CF(x, y, 0) p.Color = col p.Material = SP p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 p.Parent = r return p end
	local root = part("HumanoidRootPart", V(2, 2, 1), 3, 0, q.top) root.Transparency = 1 root.Anchored = true part("Torso", V(2, 2, 1), 3, 0, q.top) part("Left Arm", V(1, 2, 1), 3, -1.5, q.skin) part("Right Arm", V(1, 2, 1), 3, 1.5, q.skin) part("Left Leg", V(1, 2, 1), 1, -.5, q.legs) part("Right Leg", V(1, 2, 1), 1, .5, q.legs)
	local hd = part("Head", V(2, 1, 1), 4.5, 0, q.skin) local m = Instance.new("SpecialMesh") m.MeshType = Enum.MeshType.Head m.Scale = V(1.25, 1.25, 1.25) m.Parent = hd
	local function joint(n, p0, p1, c0, c1) local j = Instance.new("Motor6D") j.Name = n j.Part0 = r[p0] j.Part1 = r[p1] j.C0 = c0 j.C1 = c1 j.Parent = r[p0] end local up = A(rad(-90), 0, rad(180)) local R, L = A(0, rad(90), 0), A(0, rad(-90), 0)
	joint("RootJoint", "HumanoidRootPart", "Torso", up, up) joint("Neck", "Torso", "Head", CF(0, 1, 0) * up, CF(0, -.5, 0) * up) joint("Right Shoulder", "Torso", "Right Arm", CF(1, .5, 0) * R, CF(-.5, .5, 0) * R) joint("Left Shoulder", "Torso", "Left Arm", CF(-1, .5, 0) * L, CF(.5, .5, 0) * L) joint("Right Hip", "Torso", "Right Leg", CF(1, -1, 0) * R, CF(.5, 1, 0) * R) joint("Left Hip", "Torso", "Left Leg", CF(-1, -1, 0) * L, CF(-.5, 1, 0) * L)
	r.PrimaryPart = root for _, s in { "Left", "Right" } do add(r, s .. " Arm", "Sleeve", V(1.04, 1.5, 1.04), CF(0, .27, 0), q.sleeve or q.top) add(r, s .. " Leg", "Shoe", V(1.06, q.boot or .4, 1.1), CF(0, -1 + (q.boot or .4) / 2, -.02), q.shoe) end
	if q.stripe then for i = 0, 2 do add(r, "Torso", "Stripe", V(2.03, .26, 1.03), CF(0, .66 - i * .66, 0), q.stripe) for _, s in { "Left", "Right" } do add(r, s .. " Arm", "Stripe", V(1.07, .22, 1.07), CF(0, .7 - i * .5, 0), q.stripe) add(r, s .. " Leg", "Stripe", V(1.03, .22, 1.03), CF(0, .75 - i * .5, 0), q.stripe) end end end
	if q.coat then add(r, "Torso", "Coat", V(2.12, .9, 1.16), CF(0, -1.2, 0), q.coat) add(r, "Torso", "Collar", V(1.5, .3, 1.14), CF(0, .9, 0), q.coat:Lerp(C(255, 255, 255), .2)) end
	local a, hc = "Head", q.hair local rnd = Random.new(q.seed or 4)
	add(r, a, "Hair", V(1.42, 1.1, 1.42), CF(0, .36, .08), hc, true)
	if q.style == "wild" then for i = 1, 30 do local y, e = rnd:NextNumber(0, 360), rnd:NextNumber(-12, 78) if y > 60 and y < 300 then e = (y < 118 or y > 242) and e * .6 - 34 or -44 - e * .4 end local d = A(0, rad(y), 0) * A(rad(e), 0, 0) add(r, a, "Hair", V(.3, .3, rnd:NextNumber(.75, 1.15)), CF(0, .22, .05) * d * CF(0, 0, .72) * A(0, 0, rad(rnd:NextNumber(0, 90))), hc:Lerp(C(0, 0, 0), rnd:NextNumber(0, .2))) end
		for i = -2, 2 do add(r, a, "Hair", V(.26, .5, .2), CF(i * .22, .5, -.6) * A(0, 0, rad(i * 16 + (i % 2) * 20)), hc) end
	elseif q.style == "flat" then for _, s in { -1, 1 } do add(r, a, "Hair", V(.24, 1.5, 1.1), CF(s * .66, -.18, .16), hc) end add(r, a, "Hair", V(1.3, 1.6, .24), CF(0, -.2, .66), hc) add(r, a, "Hair", V(1.16, .26, .2), CF(0, .46, -.58), hc)
	elseif q.style == "bun" then add(r, a, "Hair", V(.8, .75, .75), CF(0, .98, .34), hc, true) add(r, a, "Hair", V(1.34, .8, .4), CF(0, .05, .5), hc, true)
	elseif q.style == "long" then add(r, a, "Hair", V(1.4, 1.9, .5), CF(0, -.3, .5), hc, true) for _, s in { -1, 1 } do add(r, a, "Hair", V(.34, 1.4, .8), CF(s * .62, -.1, .1), hc, true) end
	elseif q.style == "scarf" then add(r, a, "Hair", V(1.5, 1.35, 1.4), CF(0, .16, .16), q.scarf, true) add(r, a, "Hair", V(.8, .3, .6), CF(0, -.6, -.2), q.scarf, true)
	else for i = -2, 2 do add(r, a, "Hair", V(.3, .34, .6), CF(i * .24, .58, -.42) * A(rad(20), rad(i * 14), rad(i * 10)), hc) end end
	F.add(r, { up = q.up or .03 }) r:ScaleTo(q.k) r.Parent = OUT return r end
local SK, SK2, SK3, SK4 = C(240, 200, 170), C(206, 156, 120), C(150, 104, 76), C(248, 218, 198) local JH, PY, WH = C(140, 82, 54), C(112, 158, 150), C(236, 230, 218)
body { n = "Brother", k = .9, skin = SK, top = C(52, 92, 120), legs = C(62, 60, 74), shoe = C(90, 70, 58), hair = C(74, 46, 34) }
body { n = "June", k = .72, skin = SK, top = PY, legs = PY, stripe = WH, shoe = C(52, 78, 62), boot = 1.0, hair = JH, style = "wild" }
body { n = "Copy", k = .72, skin = SK4, top = PY, legs = PY, stripe = WH, shoe = WH, hair = JH:Lerp(C(0, 0, 0), .16), style = "flat" }
body { n = "Mum", k = 1.08, skin = SK, top = C(120, 62, 108), legs = C(52, 48, 66), coat = C(120, 62, 108), shoe = C(40, 34, 44), hair = C(48, 34, 36), style = "bun" }
body { n = "Shopper", k = 1.06, skin = SK2, top = C(70, 116, 88), legs = C(78, 66, 60), coat = C(70, 116, 88), shoe = C(56, 42, 36), hair = C(60, 40, 32), style = "scarf", scarf = C(150, 118, 104) }
body { n = "Boy", k = .85, skin = SK3, top = C(168, 104, 74), legs = C(60, 74, 96), shoe = C(230, 226, 216), hair = C(34, 26, 26) }
body { n = "Small", k = .62, skin = SK3, top = C(150, 176, 196), legs = C(150, 176, 196), shoe = C(240, 236, 226), hair = C(34, 26, 26), style = "bun" }
body { n = "Teacher", k = 1.14, skin = SK4, top = C(96, 100, 116), legs = C(66, 68, 82), coat = C(66, 68, 82), shoe = C(40, 40, 48), hair = C(168, 168, 174), style = "bun" }
for i, q in { { C(92, 124, 166), C(44, 32, 30), nil, SK }, { C(176, 116, 92), C(206, 170, 120), "long", SK4 }, { C(110, 142, 104), C(36, 28, 28), "bun", SK3 }, { C(140, 110, 158), C(120, 74, 44), "wild", SK2 }, { C(196, 190, 178), C(60, 42, 34), "flat", SK2 } } do body { n = "K" .. i, k = .84 + .02 * (i % 3), skin = q[4], top = q[1], legs = C(70, 72, 90), shoe = C(60, 50, 48), hair = q[2], style = q[3], seed = i } end
return #OUT:GetChildren() .. " outfits, " .. #OUT:GetDescendants() .. " objects"
