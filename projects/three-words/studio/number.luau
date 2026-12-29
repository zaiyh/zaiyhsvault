-- The wrist number, first hard sample. Number(arm, text, opts): glowing digits lying ON the skin of an R6 arm, a soft halo behind them, and a real gold light on whatever is near.
-- SHOT is put in front by number_test.py: "street" | "kitchen" | "lake2" | "lake0"
local V, C, A, RGB, rad = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB, math.rad local MT = Enum.Material
local old = workspace:FindFirstChild("NumberTest") if old then old:Destroy() end local F = Instance.new("Folder") F.Name = "NumberTest" F.Parent = workspace
local function part(n, s, cf, col, mat, sh) local p = Instance.new("Part") p.Name = n p.Size = s p.CFrame = cf p.Color = col p.Material = mat or MT.SmoothPlastic p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 if sh then p.Shape = sh end p.Parent = F return p end
local GOLD, DEAD = RGB(255, 186, 46), RGB(70, 74, 86)
local function Number(arm, face, text, o) o = o or {} local live = not o.dead
	local g = Instance.new("SurfaceGui") g.Face = face g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud local pps = o.pps or 260 g.PixelsPerStud = pps   -- text stops growing at 100 pixels, so one big digit needs about 105 a stud
 g.LightInfluence = live and 0 or 1 g.Brightness = live and (o.power or 2.2) or 1 g.Parent = arm
	local function lab(col, tr, stroke, st) local t = Instance.new("TextLabel") t.BackgroundTransparency = 1 t.AnchorPoint = Vector2.new(.5, .5) t.Size = UDim2.fromScale(o.w or .96, o.h or .46) t.Position = UDim2.fromScale(.5, o.y or .76) t.Rotation = o.rot or 180 t.Font = Enum.Font.FredokaOne t.Text = text t.TextScaled = true t.TextColor3 = col t.TextTransparency = tr t.Parent = g
		if stroke then local u = Instance.new("UIStroke") u.Thickness = stroke * pps / 260 * (o.big and 1.7 or 1) u.Color = col u.Transparency = st u.LineJoinMode = Enum.LineJoinMode.Round u.Parent = t end return t end
	if live then for i, w in { 34, 22, 11 } do lab(RGB(255, 120, 10), 1, w * (o.halo or 1), ({ .9, .8, .55 })[i]) end else lab(RGB(30, 30, 36), 1, 3, .1) end
	if live and o.edge then lab(RGB(150, 74, 0), 1, 9, .05) end
	lab(live and RGB(255, 206, 84) or DEAD, 0)
	if live then local n = arm.CFrame:VectorToWorldSpace(Vector3.fromNormalId(face)) local e = part("Glow", V(.05, .05, .05), arm.CFrame * C(0, -.6, 0) + n * (o.away or 2.2), GOLD) e.Transparency = 1 local l = Instance.new("PointLight") l.Color = GOLD l.Brightness = o.light or 1.4 l.Range = o.range or 6 l.Shadows = false l.Parent = e end end
local SKIN, GREEN, HAIR = RGB(232, 184, 142), RGB(44, 78, 60), RGB(62, 42, 30)
local function man(cf, top) part("Torso", V(2, 2, 1), cf * C(0, 3, 0), top) for _, x in { -.5, .5 } do part("Leg", V(1, 2, 1), cf * C(x, 1, 0), RGB(48, 54, 74)) end
	local h = part("Head", V(1.2, 1.2, 1.2), cf * C(0, 4.6, 0), SKIN) part("Hair", V(1.32, .5, 1.32), cf * C(0, 5.1, .03), HAIR) part("Hair", V(1.32, 1, .4), cf * C(0, 4.75, .5), HAIR)
	for _, x in { -.25, .25 } do part("Eye", V(.03, .2, .15), h.CFrame * C(x, .06, -.6) * A(0, rad(90), 0), RGB(20, 18, 22), nil, Enum.PartType.Cylinder) part("Brow", V(.3, .07, .04), h.CFrame * C(x, .32, -.61) * A(0, 0, rad(x > 0 and -12 or 12)), HAIR) end
	part("Beard", V(1.24, .42, .3), h.CFrame * C(0, -.42, -.48), HAIR) part("Mouth", V(.26, .05, .04), h.CFrame * C(0, -.3, -.64), RGB(120, 60, 54)) return h end
-- an arm from the shoulder towards a point; sleeve covers the upper half, the skin part is what carries the number
local function arm(sh, to, up, top, bare) local q = bare or 0 local cf = CFrame.lookAt(sh, to, up) * A(rad(90), 0, 0) local a = part("Skin", V(1, 2, 1), cf * C(0, -.6, 0), SKIN) part("Sleeve", V(1.08, .95 - q, 1.08), cf * C(0, -.1 + q / 2, 0), top) part("Cuff", V(1.14, .16, 1.14), cf * C(0, -.54 + q, 0), top:Lerp(RGB(0, 0, 0), .25)) return a end
local L = game.Lighting for _, x in L:GetChildren() do x:Destroy() end L.GlobalShadows = true pcall(function() L.LightingStyle = Enum.LightingStyle.Realistic L.PrioritizeLightingQuality = true end)
local function fx(k, t) local e = Instance.new(k) for a, v in t do e[a] = v end e.Parent = L return e end
local function mood(clock, br, amb, bloom, con, sat, tint) L.ClockTime = clock L.Brightness = br L.ExposureCompensation = 0 L.Ambient = amb L.OutdoorAmbient = amb L.EnvironmentDiffuseScale = .3 L.EnvironmentSpecularScale = .2 fx("BloomEffect", { Intensity = bloom, Size = 24, Threshold = 1.5 }) fx("ColorCorrectionEffect", { Contrast = con, Saturation = sat, TintColor = tint }) end
local function spot(p, at, b, r, ang, col, sh) local e = part("L", V(.1, .1, .1), CFrame.lookAt(p, at), col) e.Transparency = 1 local l = Instance.new("SpotLight") l.Face = Enum.NormalId.Front l.Brightness = b l.Range = r l.Angle = ang l.Color = col l.Shadows = sh or false l.Parent = e end
local function cam(p, at, fov, roll) local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = fov c.CFrame = CFrame.lookAt(p, at) * A(0, 0, rad(roll or 0)) c.Focus = C(at) end
if SHOT == "street" then mood(0, 0, RGB(70, 80, 118), .5, .12, .05, RGB(236, 240, 255)) part("Ground", V(120, 1, 120), C(0, -.5, 0), RGB(150, 166, 206), MT.Sand)
	for i = 0, 4 do for _, s in { -1, 1 } do part("House", V(8, 14, 11), C(s * 12, 7, 6 + i * 12), RGB(74, 72, 96), MT.Brick) part("Win", V(.2, 3, 3), C(s * 7.95, 3.4, 11 + i * 12), RGB(255, 196, 110), MT.Neon) end end
	man(C(0, 0, 0), GREEN) local a = arm(V(-1.5, 3.5, -.1), V(-1.55, 5.6, -.8), V(0, 0, 1), GREEN)
	Number(a, Enum.NormalId.Back, "3", { light = .4, range = 5, power = 2, edge = true, halo = 1, big = true, pps = 108 }) spot(V(5, 9, -9), V(0, 4, 0), 1.6, 30, 60, RGB(176, 194, 255), true) spot(V(3, 8, 9), V(0, 4.5, 0), 2.2, 24, 50, RGB(120, 160, 255)) cam(V(.75, 4.7, -6.6), V(-.72, 4.6, 0), 44, 10)
elseif SHOT == "kitchen" then mood(0, 0, RGB(74, 58, 46), .35, .12, 0, RGB(255, 244, 224)) part("Floor", V(40, 1, 40), C(0, -.5, 0), RGB(130, 86, 54), MT.WoodPlanks) part("Wall", V(40, 16, 1), C(0, 8, 8), RGB(196, 142, 92))
	man(C(0, 0, 0), RGB(206, 156, 60)) local a = arm(V(-1.5, 3.5, 0), V(-3.6, 4.5, -.6), V(0, 0, 1), RGB(206, 156, 60), .5) Number(a, Enum.NormalId.Back, "7,310,388", { rot = 90, light = .25, w = 1.45, h = .3, y = .62, edge = true, halo = .5, power = 1.7 })
	spot(V(4, 10, -7), V(0, 4, 0), .9, 40, 80, RGB(255, 222, 182), true) spot(V(-7, 9, 2), V(-3, 5, 8), 1.2, 30, 80, RGB(255, 172, 84)) cam(V(-.4, 4.8, -8.4), V(-1.35, 4.1, 0), 46)
else mood(15.5, 1.1, RGB(112, 122, 146), .25, .1, 0, RGB(244, 248, 255)) part("Ice", V(300, 1, 300), C(0, -.5, 0), RGB(150, 172, 192), MT.SmoothPlastic) for i = -9, 9 do part("Pine", V(3, 12 + i % 4 * 2, 3), C(i * 7, 6, 90), RGB(30, 52, 48)) end
	local two = SHOT == "lake2" part("Back", V(2, 1, 2.4), C(0, .6, 3), GREEN) local h = part("Head", V(1.2, 1.2, 1.2), C(0, 1.5, 1.4), SKIN) part("Hair", V(1.32, .5, 1.32), C(0, 2.0, 1.43), HAIR) part("Beard", V(1.24, .42, .3), h.CFrame * C(0, -.42, -.48), HAIR)
	for _, x in { -.25, .25 } do part("Eye", V(.03, .2, .15), h.CFrame * C(x, .06, -.6) * A(0, rad(90), 0), RGB(20, 18, 22), nil, Enum.PartType.Cylinder) end part("Mouth", V(.4, .3, .05), h.CFrame * C(0, -.34, -.64), RGB(90, 20, 24))
	local a = arm(V(-1.45, .9, .9), V(-1.35, 2.7, -.75), V(0, .62, .78), GREEN) Number(a, Enum.NormalId.Back, two and "2" or "0", { dead = not two, edge = true, light = .35, power = 1.9, halo = .9, big = true, pps = 108 }) cam(V(.3, 2.3, -6.4), V(-.62, 1.65, .6), 38) end
return "built " .. SHOT
