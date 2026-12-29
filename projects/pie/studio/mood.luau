-- Light and grade for each set of the pie video (one global setting per shot). Mood.set("DAY")
local L, M, C = game.Lighting, {}, Color3.fromRGB
-- lamps: { brightness, range, colour, shadows, angle }
M.SETS = {
	DAY = { set = "KITCHEN", clock = 15.4, lat = -24, bright = 2.4, exp = .05, amb = C(92, 78, 60), out = C(126, 116, 100), env = .12, bloom = { .3, 22, 2.0 }, tint = C(255, 246, 226), con = .13, sat = .1,
		lamps = { WinKey = { 2.0, 30, C(255, 226, 170), true, 74 }, DoorKey = { .7, 26, C(255, 232, 190), false, 80 }, FillN = { .45, 30, C(255, 222, 176), false, 100 }, FillS = { .45, 30, C(255, 222, 176), false, 100 }, StairL = { .6, 16, C(255, 210, 150) }, LaneL = { 1.3, 46, C(255, 236, 200), true, 56 } } },
	NIGHT = { set = "KITCHEN", clock = 0, bright = .4, exp = .3, amb = C(34, 44, 82), out = C(44, 56, 100), env = .1, bloom = { .5, 24, 1.5 }, tint = C(224, 230, 250), con = .15, sat = .02,
		lamps = { FridgeL = { .85, 24, C(196, 226, 255), true, 96 }, Moon = { 1.3, 30, C(130, 164, 255), true, 70 }, NightFill = { .8, 30, C(120, 150, 250), false, 90 } } },
	MORNING = { set = "KITCHEN", clock = 8.6, lat = -24, bright = 2.4, exp = -.02, amb = C(92, 80, 64), out = C(130, 120, 102), env = .14, bloom = { .35, 24, 1.9 }, tint = C(255, 246, 220), con = .13, sat = .1,
		lamps = { DoorKey = { 1.5, 30, C(255, 226, 170), true, 80 }, WinKey = { .5, 28, C(255, 238, 206), false, 78 }, FillN = { .3, 30, C(255, 230, 190), false, 100 }, FillS = { .3, 30, C(255, 230, 190), false, 100 }, StairL = { 1.0, 20, C(255, 226, 170) } } },
	BANK = { set = "BANK", at = Vector3.new(0, 0, -1000), clock = 0, bright = 0, exp = .1, amb = C(92, 60, 60), env = .05, bloom = { .3, 18, 2.0 }, tint = C(255, 232, 226), con = .2, sat = .15,
		lamps = { Vault = { 1.2, 40, C(255, 236, 224), true, 74 }, VIn = { .8, 14, C(255, 248, 240) }, RedL = { 1.7, 40, C(255, 206, 190), true, 80 }, RedR = { .5, 40, C(255, 150, 140), false, 90 } } },
	OVEN = { set = "OVEN", at = Vector3.new(500, 0, -1000), clock = 0, bright = 0, exp = .12, amb = C(64, 52, 46), env = .05, bloom = { .5, 24, 1.6 }, tint = C(255, 234, 204), con = .16, sat = .1,
		lamps = { Fire = { .55, 16, C(255, 170, 96) }, FireS = { .95, 30, C(255, 190, 128), true, 100 }, Pie = { .8, 6, C(255, 70, 50) }, FillW = { .45, 26, C(255, 220, 184), false, 80 } } },
	POND = { set = "POND", at = Vector3.new(1200, 0, -1000), clock = 14.2, lat = 40, bright = 2.2, exp = .1, amb = C(130, 76, 74), out = C(150, 92, 88), env = .08, bloom = { .3, 22, 2.0 }, tint = C(255, 226, 220), con = .16, sat = .14, lamps = { Key = { .8, 30, C(255, 236, 226), false, 70 } } },
	GOLD = { set = "GARDEN", at = Vector3.new(0, 0, 1000), clock = 15.8, lat = -30, bright = 2.6, exp = .22, amb = C(110, 92, 70), out = C(154, 132, 102), env = .12, bloom = { .4, 24, 1.9 }, tint = C(255, 232, 184), con = .13, sat = .14, haze = .3 },
	GREY = { set = "GARDEN", at = Vector3.new(0, 0, 1000), clock = 12.4, lat = -40, bright = 1.0, exp = .12, amb = C(104, 110, 120), out = C(140, 146, 156), env = .2, bloom = { .2, 20, 2.4 }, tint = C(232, 240, 250), con = .1, sat = -.42, haze = .42 },
	ROAD = { set = "ROAD", at = Vector3.new(3000, 0, 1000), clock = 0, bright = 0, exp = .5, amb = C(40, 48, 72), env = .1, bloom = { .7, 28, 1.3 }, tint = C(214, 226, 255), con = .16, sat = .05, haze = .12, lamps = { Moon = { .45, 60, C(130, 160, 230), true, 80 }, Moon2 = { .3, 60, C(110, 140, 220), false, 80 }, Rim1 = { 1.6, 60, C(140, 170, 235), false, 80 }, Rim2 = { 1.6, 60, C(140, 170, 235), false, 80 } } },
}
function M.set(n) local s = M.SETS[n] L.GlobalShadows = true L.LightingStyle = Enum.LightingStyle.Realistic L.PrioritizeLightingQuality = true L.ShadowSoftness = .15 L.ClockTime = s.clock L.GeographicLatitude = s.lat or 0 L.Brightness = s.bright L.ExposureCompensation = s.exp L.Ambient = s.amb L.OutdoorAmbient = s.out or s.amb L.EnvironmentDiffuseScale = s.env or 0 L.EnvironmentSpecularScale = s.env or 0
	for _, k in { "BloomEffect", "ColorCorrectionEffect", "Atmosphere" } do if not L:FindFirstChildOfClass(k) then Instance.new(k, L) end end local b, c, at = L:FindFirstChildOfClass("BloomEffect"), L:FindFirstChildOfClass("ColorCorrectionEffect"), L:FindFirstChildOfClass("Atmosphere")
	b.Intensity, b.Size, b.Threshold = s.bloom[1], s.bloom[2], s.bloom[3] c.TintColor = s.tint c.Contrast = s.con c.Saturation = s.sat c.Brightness = 0 at.Density = s.haze or 0 at.Haze = s.haze and .8 or 0 at.Glare = 0 at.Offset = .1
	for _, l in workspace:GetDescendants() do if l:IsA("Light") and l.Name == "L" then local q = s.lamps and l:FindFirstAncestor(s.set or "") and s.lamps[l.Parent.Name] l.Enabled = q ~= nil and q ~= false if q then l.Brightness = q[1] l.Range = q[2] l.Color = q[3] l.Shadows = q[4] or false if q[5] then l.Angle = q[5] end end end end
	local K = workspace:FindFirstChild("KITCHEN") local d = K and K:FindFirstChild("StreetDoor") if d then d:PivotTo(d:GetAttribute(n == "NIGHT" and "Shut" or "Open")) end end
return M
