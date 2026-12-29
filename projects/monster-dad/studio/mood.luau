-- Light and grade for each set (one global setting per shot). mood.set("GARAGE")
local L, M = game.Lighting, {} local C = Color3.fromRGB
M.SETS = { MORNING = { clock = 9.2, lat = -32, bright = 2.3, exp = .08, amb = C(80, 78, 82), out = C(116, 114, 120), env = .12, bloom = { .3, 22, 2.1 }, tint = C(255, 244, 222), con = .1, sat = .1 },
	NIGHT = { clock = 0, bright = .5, exp = .55, amb = C(52, 60, 92), out = C(62, 72, 110), env = .1, bloom = { .5, 24, 1.5 }, tint = C(214, 226, 255), con = .14, sat = .06 },
	LIVING = { clock = 13, lat = -20, bright = 1.1, exp = -.1, amb = C(84, 76, 70), out = C(120, 118, 112), env = .1, bloom = { .35, 22, 1.9 }, tint = C(255, 248, 236), con = .12, sat = .08 },
	GARAGE = { clock = 0, bright = 0, exp = .42, amb = C(82, 76, 66), bloom = { .4, 22, 1.8 }, tint = C(255, 243, 222), con = .12, sat = .08 },
	SQUARE = { clock = 11.4, lat = -32, bright = 2.2, exp = .1, amb = C(78, 78, 86), out = C(112, 116, 126), env = .12, bloom = { .25, 20, 2.2 }, tint = C(255, 248, 234), con = .11, sat = .1, haze = .3 } }
function M.set(n) local s = M.SETS[n] M.windows(n == "NIGHT") L.GlobalShadows = true L.LightingStyle = Enum.LightingStyle.Realistic L.PrioritizeLightingQuality = true L.ShadowSoftness = .15 L.ClockTime = s.clock L.GeographicLatitude = s.lat or 0 L.Brightness = s.bright L.ExposureCompensation = s.exp L.Ambient = s.amb L.OutdoorAmbient = s.out or s.amb L.EnvironmentDiffuseScale = s.env or 0 L.EnvironmentSpecularScale = s.env or 0
	for _, k in { "BloomEffect", "ColorCorrectionEffect" } do if not L:FindFirstChildOfClass(k) then Instance.new(k, L) end end local b, c = L:FindFirstChildOfClass("BloomEffect"), L:FindFirstChildOfClass("ColorCorrectionEffect")
	b.Intensity, b.Size, b.Threshold = s.bloom[1], s.bloom[2], s.bloom[3] c.TintColor = s.tint c.Contrast = s.con c.Saturation = s.sat c.Brightness = 0
	local at = L:FindFirstChildOfClass("Atmosphere") or Instance.new("Atmosphere", L) at.Density = s.haze or 0 at.Offset = .1 at.Haze = s.haze and .6 or 0 at.Glare = 0 at.Color = C(204, 220, 238) at.Decay = C(150, 176, 206) end      -- soft air: the far city sits behind the people
-- windows: lit at night, back to day glass for every other set. { share lit, how far toward the lamp colour }
local WIN = { Glass = { .6, 1 }, WinGlass = { .7, 1 }, DormerWin = { 1, 1 }, RoundGlass = { .5, 1 }, ShopWin = { 1, 1 }, TramWin = { 1, 1 }, FarWin = { .5, .6 }, Floor = { .55, .5 } }
local LAMP = { C(255, 206, 112), C(255, 188, 88), C(255, 222, 158), C(244, 170, 84) }
function M.windows(on) for _, root in { "CITY", "SQUARE" } do local F = workspace:FindFirstChild(root) if F and (F:GetAttribute("Lit") or false) ~= on then F:SetAttribute("Lit", on)
	for _, p in F:GetDescendants() do local w = p:IsA("BasePart") and WIN[p.Name] if w then
		if on then local q = p.Position local h = math.abs(math.sin(q.X * 12.9898 + q.Y * 78.233 + q.Z * 37.719) * 43758.5453) % 1
			if h < w[1] then p:SetAttribute("DayC", p.Color) p:SetAttribute("DayM", p.Material.Name) p.Color = p.Color:Lerp(LAMP[math.floor(h * 997) % 4 + 1], w[2]) p.Material = Enum.Material.Neon end
		elseif p:GetAttribute("DayC") then p.Color = p:GetAttribute("DayC") p.Material = Enum.Material[p:GetAttribute("DayM")] p:SetAttribute("DayC", nil) p:SetAttribute("DayM", nil) end end end end end end
return M
