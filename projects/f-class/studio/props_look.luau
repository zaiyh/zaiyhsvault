-- F Class: the two main props under real light, for looking at them (not the finished sets). mode = "mirror" | "chair"
local mode = "@MODE@"
local L, WS, SS, V, C, M = game.Lighting, workspace, game.ServerStorage, Vector3.new, Color3.fromRGB, Enum.Material
pcall(function() settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21 end)
local o = WS:FindFirstChild("LOOK") if o then o:Destroy() end o = Instance.new("Folder") o.Name = "LOOK" o.Parent = WS
for _, c in L:GetChildren() do c:Destroy() end
local function part(s, cf, col, mat, t) local p = Instance.new("Part") p.Anchored = true p.Size = s p.CFrame = typeof(cf) == "Vector3" and CFrame.new(cf) or cf p.Color = col p.Material = mat or M.SmoothPlastic p.TopSurface = 0 p.BottomSurface = 0 for k, v in t or {} do p[k] = v end p.Parent = o return p end
local function lamp(pos, look, col, b, r, a, sh) local p = part(V(.2, .2, .2), CFrame.lookAt(pos, look), col, nil, { Transparency = 1, CanCollide = false, CastShadow = false }) local s = Instance.new(a and "SpotLight" or "PointLight") s.Color = col s.Brightness = b s.Range = r s.Shadows = sh or false if a then s.Angle = a s.Face = Enum.NormalId.Front end s.Parent = p return p end
local function fx(c, t) local e = Instance.new(c) for k, v in t do e[k] = v end e.Parent = L end
pcall(function() L.LightingStyle = Enum.LightingStyle.Realistic L.PrioritizeLightingQuality = true end) L.ClockTime = 0 L.Brightness = 0 L.ExposureCompensation = 0 L.EnvironmentDiffuseScale = 0 L.EnvironmentSpecularScale = .25
local PM = require(SS.PaintedMesh:Clone()) local R = Random.new(4)
local function prop(n) local f = Instance.new("Folder") f.Name = n f.Parent = o return PM.build(SS.MeshData[n], f) end
local cam = WS.CurrentCamera cam.CameraType = Enum.CameraType.Scriptable
if mode == "mirror" or mode == "base" then
	L.Ambient = C(36, 38, 48) L.OutdoorAmbient = C(36, 38, 48)
	local P = prop("class_mirror")
	for _, n in { "mirror_frame", "mirror_letters", "mirror_base", "mirror_crown" } do for _, p in P[n] do p.Material = M.Metal p.Reflectance = .04 end end
	for _, p in P.mirror_glass do p.Material = M.SmoothPlastic p.Color = C(150, 150, 165) p.Reflectance = .03 end
	for _, p in P.mirror_marks do p.Material = M.Neon p.CastShadow = false end
	-- chapel: dark stone blocks, two steps, pointed niche behind, flagstones
	for x = -6, 6 do for z = -3, 5 do local g = R:NextInteger(-5, 5) part(V(3.94, .5, 3.94), V(x * 4, -1.45 + R:NextNumber(-.02, .02), -z * 4), C(66 + g, 68 + g, 86 + g), M.Slate) end end
	part(V(13, .6, 7), V(0, -.9, 0), C(92, 94, 114), M.Marble) part(V(11, .6, 5), V(0, -.3, 0), C(104, 106, 126), M.Marble)
	for y = 0, 12 do for x = -7, 7 do local w = (y % 2) * 1.9 local g = R:NextInteger(-6, 6) part(V(3.74, 2.34, 1), V(x * 3.8 + w, y * 2.4 - .2, 7 + R:NextNumber(-.06, .06)), C(52 + g, 54 + g, 76 + g), M.Limestone) end end
	for _, s in { -1, 1 } do for i = 0, 1 do local x, z = s * (8.4 + i * 4.6), 4.4 - i * 3 part(V(24, 1.9, 1.9), CFrame.new(x, 11, z) * CFrame.Angles(0, 0, math.pi / 2), C(84, 86, 108), M.Marble, { Shape = Enum.PartType.Cylinder }) part(V(2.8, .9, 2.8), V(x, -.8, z), C(98, 100, 122), M.Marble) part(V(2.4, .5, 2.4), V(x, -.15, z), C(88, 90, 112), M.Marble) end end
	lamp(V(0, 10, -2.4), V(0, 9, 0), C(190, 156, 255), .3, 15) lamp(V(-5, 5, -9), V(0, 2, 0), C(255, 232, 200), .5, 17)
	lamp(V(-5, 21, -11), V(0, 15.5, 0), C(236, 240, 255), 1.5, 24, 50)
	lamp(V(-9, 20, -14), V(0, 7, 0), C(238, 240, 255), 1.9, 52, 48, true) lamp(V(12, 12, -12), V(0, 9, 0), C(190, 206, 250), .6, 42, 54) lamp(V(0, 1.2, 4.6), V(0, 12, 6.6), C(108, 100, 190), .55, 22)
	fx("BloomEffect", { Intensity = .32, Size = 20, Threshold = 1.8 }) fx("ColorCorrectionEffect", { Contrast = .14, Saturation = .06, TintColor = C(240, 242, 255) })
	cam.FieldOfView = 42 cam.CFrame = CFrame.lookAt(V(-5.5, 3.6, -28.5), V(0, 8.9, 0)) if mode == "base" then cam.FieldOfView = 34 cam.CFrame = CFrame.lookAt(V(-4, 3.6, -13.5), V(0, 2.5, 0)) end cam.Focus = CFrame.new(0, mode == "base" and 2.5 or 8.9, 0)
else
	L.Ambient = C(50, 42, 38) L.OutdoorAmbient = C(50, 42, 38)
	local P = prop("toby_chair") for _, p in P.toby_chair do p.Material = M.SmoothPlastic end
	for i = -9, 9 do local g = R:NextInteger(-9, 9) part(V(1.17, .4, 22), V(i * 1.2, -.2 + R:NextNumber(-.012, .012), 0), C(122 + g, 92 + g, 68 + g), M.Wood) end           -- floor boards
	for i = -9, 9 do local g = R:NextInteger(-8, 8) part(V(1.26, 12, .4), V(i * 1.3, 6, 5.2 + R:NextNumber(-.03, .03)), C(104 + g, 78 + g, 58 + g), M.Wood) end part(V(26, .8, .7), V(0, .4, 4.9), C(84, 54, 34), M.Wood) part(V(26, .7, .8), V(0, 8.7, 4.8), C(84, 54, 34), M.Wood)
	-- a carpenter's corner: tools on a rail, half-made legs leaning, shavings where she carved
	for i, x in { -3.6, -2.9, -2.2 } do part(V(.18, 1.1 + i * .12, .18), V(x, 6.3 - i * .06, 4.82), C(150, 100, 58), M.Wood) part(V(.14, .7, .05), V(x, 5.45 - i * .12, 4.82), C(176, 180, 188), M.Metal) end part(V(3, .22, .3), V(-2.9, 6.95, 4.84), C(92, 60, 38), M.Wood)
	for i = 0, 3 do part(V(.3, 3.6 + i * .25, .3), CFrame.new(3.3 + i * .42, 1.85 + i * .1, 4.3) * CFrame.Angles(math.rad(-9), 0, math.rad(4 * i - 5)), C(190, 142, 92), M.Wood) end
	for i = 1, 30 do local a, d = R:NextNumber(0, 6.28), R:NextNumber(1.5, 3.8) local r0, n, w = R:NextNumber(.1, .17), R:NextInteger(20, 32), R:NextNumber(.12, .22) local at = CFrame.new(math.cos(a) * d, r0 * 1.15 + .02, math.sin(a) * d * .8) * CFrame.Angles(0, a * 5, 0) local col = C(222, 176, 120):Lerp(C(186, 134, 84), R:NextNumber())
		for k = 0, n do local q = k * .24 local rr = r0 * (1.15 - .018 * k) part(V(w, .014, rr * .3), at * CFrame.Angles(q, 0, 0) * CFrame.new(k * .009, rr, 0), col, M.SmoothPlastic, { CastShadow = k % 3 == 0 }) end end
	lamp(V(-4.4, 8.2, -4.6), V(0, 2, 0), C(255, 238, 214), 1.35, 30, 62, true) lamp(V(4.5, 4, -5), V(0, 2.4, 0), C(255, 200, 150), .16, 18) lamp(V(1.5, 7.6, 3.6), V(0, 3, 5), C(255, 196, 140), .4, 15)
	fx("BloomEffect", { Intensity = .3, Size = 22, Threshold = 1.9 }) fx("ColorCorrectionEffect", { Contrast = .14, Saturation = -.1, TintColor = C(250, 248, 244) })
	cam.FieldOfView = 34 cam.CFrame = CFrame.lookAt(V(-3.9, 3.5, -10.6), V(.05, 2.3, .4)) cam.Focus = CFrame.new(0, 2, 0)
end
return #o:GetDescendants()
