-- Candles lighting moods, one per set (Lighting is global: apply the set's mood before its shots). Night is green-grey, never blue (look.md).
local M = {}
M.moods = {
  lineup = { ClockTime = 14, Lat = 0, Brightness = 1.5, Ambient = { 150, 150, 150 }, OutdoorAmbient = { 150, 150, 150 }, Exposure = 0, Tint = { 255, 255, 255 }, Contrast = 0, Sat = 0, Haze = 0, AtmCol = { 200, 200, 200 }, Decay = { 200, 200, 200 }, SunCol = { 255, 255, 255 }, Clouds = 0 },   -- judging the cast only
  tea = { Bloom = 0.35, BloomT = 1.8, ClockTime = 18.6, Lat = 20, Brightness = 0, Ambient = { 92, 80, 74 }, OutdoorAmbient = { 92, 80, 74 }, Exposure = 0, Tint = { 255, 250, 244 }, Contrast = 0.1, Sat = -0.06, Haze = 0, AtmCol = { 200, 160, 140 }, Decay = { 130, 90, 90 }, SunCol = { 255, 220, 190 }, Clouds = 0 },
  morning = { Bloom = 0.2, BloomT = 1.9, ClockTime = 8.9, Lat = 66, Brightness = 2.1, Ambient = { 150, 138, 118 }, OutdoorAmbient = { 150, 138, 118 }, Exposure = 0, Tint = { 255, 251, 240 }, Contrast = 0.08, Sat = 0, Haze = 0, AtmCol = { 240, 232, 214 }, Decay = { 230, 214, 184 }, SunCol = { 255, 236, 200 }, Clouds = 0 },
  street = { ClockTime = 13.6, Lat = 42, Brightness = 2.4, Ambient = { 126, 116, 100 }, OutdoorAmbient = { 138, 126, 106 }, Exposure = 0, Tint = { 255, 248, 232 }, Contrast = 0.08, Sat = 0.02, Haze = 10, Dens = 0.36, AtmCol = { 246, 238, 220 }, Decay = { 236, 220, 190 }, SunCol = { 255, 240, 214 }, Clouds = 1 },
  night = { ClockTime = 0, Lat = 36, Brightness = 0, Ambient = { 26, 30, 29 }, OutdoorAmbient = { 26, 30, 29 }, Exposure = 0.2, Tint = { 250, 252, 250 }, Contrast = 0.14, Sat = 0.08, Haze = 0, AtmCol = { 150, 168, 146 }, Decay = { 90, 100, 88 }, SunCol = { 255, 255, 255 }, Clouds = 0 },
}
local function rgb(t) return Color3.fromRGB(t[1], t[2], t[3]) end
local function one(cls, parent) return parent:FindFirstChildOfClass(cls) or Instance.new(cls, parent) end
function M.apply(name)
  local m = assert(M.moods[name], name); local L = game:GetService("Lighting")
  L.ClockTime, L.GeographicLatitude, L.Brightness, L.ExposureCompensation = m.ClockTime, m.Lat, m.Brightness, m.Exposure
  L.Ambient, L.OutdoorAmbient, L.ColorShift_Top = rgb(m.Ambient), rgb(m.OutdoorAmbient), rgb(m.SunCol); L.GlobalShadows = true; L.ShadowSoftness = 0.15
  local cc = one("ColorCorrectionEffect", L); cc.TintColor = rgb(m.Tint); cc.Contrast = m.Contrast; cc.Saturation = m.Sat; cc.Enabled = true
  local bl = one("BloomEffect", L); bl.Intensity = m.Bloom or 0.08; bl.Size = 24; bl.Threshold = m.BloomT or 2.2
  local at = one("Atmosphere", L); at.Haze = m.Haze; at.Density = m.Dens or 0.22; at.Color = rgb(m.AtmCol); at.Decay = rgb(m.Decay)
  for _, e in L:GetChildren() do if e:IsA("SunRaysEffect") or e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
  local cl = one("Clouds", workspace.Terrain); cl.Cover = m.Clouds
end
return M
