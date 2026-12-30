-- THE LAKE. The same dusk as the kitchen window, huge and silent: pale ice, swept snow, black water where it breaks, frosted pines in haze, one jetty and the family's cabin. Gold and red are the only strong colours.
open("LAKE") local ICE, SNOW, DEEP = C(150, 180, 204), C(226, 234, 244), C(8, 18, 30) local rnd = Random.new(7)
B("Ice", -160, 160, -1, 0, -130, 90, ICE, MT.Ice)
local function drift(x, z, w, d, yaw, h) local p = B("Drift", -w / 2, w / 2, 0, 1, -d / 2, d / 2, SNOW, MT.Snow) p.Shape = Enum.PartType.Ball local m = Instance.new("SpecialMesh") m.MeshType = Enum.MeshType.Sphere m.Parent = p p.Shape = Enum.PartType.Block p.Size = V(w, h or .22, d) p.CFrame = CF(O + V(x, 0, z)) * A(0, rad(yaw), 0) return p end
for i = 1, 46 do local x, z = rnd:NextNumber(-60, 60), rnd:NextNumber(-60, 40) if math.abs(x) > 5 or z < -12 then drift(x, z, rnd:NextNumber(5, 16), rnd:NextNumber(2, 5), rnd:NextNumber(-25, 25), rnd:NextNumber(.1, .3)) end end
-- cracks: a jagged dark line that branches; black water shows through
local function crack(x, z, dir, len, w, deep) local px, pz, a = x, z, dir local n = math.ceil(len / 1.1) for i = 1, n do a += rnd:NextNumber(-34, 34) a = dir + (a - dir) * .7 local l = rnd:NextNumber(.7, 1.5) local qx, qz = px + math.sin(rad(a)) * l, pz + math.cos(rad(a)) * l local t = w * (1 - (i - 1) / n * .8)
	local p = B("Crack", -t / 2, t / 2, 0, .03, -l / 2 - .06, l / 2 + .06, DEEP) p.CFrame = CFrame.lookAt(O + V((px + qx) / 2, .012 + i * .0004, (pz + qz) / 2), O + V(qx, .012 + i * .0004, qz)) local e = B("Edge", -t / 2 - .04, t / 2 + .04, 0, .02, -l / 2, l / 2, C(196, 214, 232)) e.CFrame = p.CFrame - V(0, .009, 0)
	if deep > 0 and rnd:NextNumber() < .3 then crack(qx, qz, a + rnd:NextNumber(30, 65) * (rnd:NextNumber() < .5 and -1 or 1), len * .45, t * .7, deep - 1) end px, pz = qx, qz end end
local function hole(x, z, w, d) for i = 0, 5 do local p = B("Water", -w / 2, w / 2, 0, .04, -d / 2 * (1 - i * .03), d / 2 * (1 - i * .03), DEEP, MT.Glass) p.Reflectance = .08 p.Size = V(w * (1 - (i % 3) * .16), .04 + i * .002, d * (1 - ((i + 1) % 3) * .16)) p.CFrame = CF(O + V(x, .012, z)) * A(0, rad(i * 31), 0) end
	for i = 0, 8 do local a = i / 9 * 6.283 + rnd:NextNumber(-.2, .2) local s = B("Slab", 0, rnd:NextNumber(.8, 1.7), 0, .26, 0, rnd:NextNumber(.6, 1.2), C(196, 216, 232), MT.Ice) s.CFrame = CF(O + V(x + math.cos(a) * w * .5, .06, z + math.sin(a) * d * .5)) * A(rad(rnd:NextNumber(-14, 14)), a, rad(rnd:NextNumber(-12, 12))) end end
-- the shore
put(S["11138299907"], 3, -3.4, -33, 90, .62).Name = "JETTY" put(S["90949107656776"], -7.5, -.35, -27, 38, 1).Name = "BOAT"
for i, q in { { -52, -84, 20, .62 }, { 44, -92, 200, .7 }, { 2, -104, 95, .66 } } do put(S["13921533984"], q[1], -22 * q[4] / .62, q[2], q[3], q[4]) end put(S["98246423465513"], 19, -.6, -78, 180, .1).Name = "CABIN"
for i = 0, 26 do local x = -92 + i * 7.2 + rnd:NextNumber(-2, 2) local z = -76 - math.abs(x) * -.12 - rnd:NextNumber(0, 16) if math.abs(x - 19) > 10 or z < -76 then put(S["11590212184"], x, -.5, z, i * 71, rnd:NextNumber(.4, .8)) end end drift(0, -72, 210, 26, 0, 5) drift(-30, -62, 90, 12, 4, 2.4) drift(48, -62, 80, 12, -5, 2.8)
-- THE ENDING: Dad flat on the ice at the edge of the hole, head up, arm stretched to the lens
hole(-.2, 2.7, 5.2, 3.2) for _, q in { { -2, 1.2, 215 }, { 2.4, 1.6, 140 }, { .3, 4.2, 20 }, { -2.7, 3.4, 290 } } do crack(q[1], q[2], q[3], 7, .16, 1) end
local d = who("Dad", .35, .62, -2.5, 0, "shock") d.HumanoidRootPart.CFrame = CF(O + V(.35, .66, -2.5)) * A(rad(-90), 0, 0) * A(0, 0, 0) d.HumanoidRootPart.CFrame = CFrame.fromMatrix(O + V(.35, .72, -2.5), V(1, 0, 0) * -1, V(0, .1, 1).Unit) 
R.j(d, "NK", 66, -8, 6) R.j(d, "LA", 214, -10) R.j(d, "RA", 128, 38) R.j(d, "RL", -4, 10) R.j(d, "LL", 3, 12) wrist(d, "LA", "3", { cloth = C(48, 68, 46), light = .15 })
-- FROM ABOVE: Alfie on breaking ice
local AX, AZ = 30, 22 for i = 0, 6 do crack(AX + math.sin(i * .9) * .5, AZ + math.cos(i * .9) * .5, i * 51 + rnd:NextNumber(-10, 10), 9, .24, 1) end hole(AX + 1.6, AZ + .9, 2.2, 1.6)
local a = stand("Alfie", AX, AZ, 200, "scared") R.j(a, "RA", 20, 96) R.j(a, "LA", 12, 84) R.j(a, "RL", 10, 16) R.j(a, "LL", -12, 14) R.j(a, "NK", 34, 0, 8) a.HumanoidRootPart.CFrame *= A(rad(6), 0, rad(-9))
grade({ clock = 17.75, lat = 20, sun = 1.1, amb = C(92, 96, 134), out = C(122, 126, 168), env = .3, tint = C(250, 240, 250), con = .15, sat = .05, exp = .12, bloom = { .45, 26, 1.6 }, sunc = C(60, 24, 0) })
local LG = game.Lighting local at = LG:FindFirstChildOfClass("Atmosphere") or Instance.new("Atmosphere", LG) at.Density = .36 at.Offset = .35 at.Haze = 2.4 at.Glare = 1 at.Color = C(236, 196, 190) at.Decay = C(120, 124, 176)
light("PointLight", "CabinL", 17, 3, -70, 2.2, 24, C(255, 180, 90), false) light("SpotLight", "FaceL", 3, 3.4, 7, .8, 14, C(255, 226, 206), false, 60, V(.3, 1.4, -1.5)) light("SpotLight", "FaceA", AX + 4, 8, AZ + 8, .7, 18, C(255, 226, 206), true, 50, V(AX, 2, AZ))
return "lake built, dad head " .. tostring(d.Head.Position - O) .. " hand " .. tostring(d["Left Arm"].Position - O)
