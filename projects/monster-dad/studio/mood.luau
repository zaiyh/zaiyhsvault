-- Light and grade for each set (one global setting per shot). mood.set("GARAGE")
local L, M = game.Lighting, {} local C = Color3.fromRGB
M.SETS = { GARAGE = { clock = 0, bright = 0, exp = .25, amb = C(50, 62, 68), bloom = { .4, 22, 1.8 }, tint = C(255, 248, 236), con = .12, sat = .08 },
	SQUARE = { clock = 11.4, lat = -32, bright = 2.2, exp = -.16, amb = C(84, 88, 104), out = C(100, 106, 124), env = .25, bloom = { .25, 20, 2.2 }, tint = C(255, 250, 240), con = .1, sat = .12 } }
function M.set(n) local s = M.SETS[n] L.GlobalShadows = true L.LightingStyle = Enum.LightingStyle.Realistic L.PrioritizeLightingQuality = true L.ShadowSoftness = .15 L.ClockTime = s.clock L.GeographicLatitude = s.lat or 0 L.Brightness = s.bright L.ExposureCompensation = s.exp L.Ambient = s.amb L.OutdoorAmbient = s.out or s.amb L.EnvironmentDiffuseScale = s.env or 0 L.EnvironmentSpecularScale = s.env or 0
	for _, k in { "BloomEffect", "ColorCorrectionEffect" } do if not L:FindFirstChildOfClass(k) then Instance.new(k, L) end end local b, c = L:FindFirstChildOfClass("BloomEffect"), L:FindFirstChildOfClass("ColorCorrectionEffect")
	b.Intensity, b.Size, b.Threshold = s.bloom[1], s.bloom[2], s.bloom[3] c.TintColor = s.tint c.Contrast = s.con c.Saturation = s.sat c.Brightness = 0 end
return M
