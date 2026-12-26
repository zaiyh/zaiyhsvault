-- Memory Shop moods, one per set and time (stage 3). Place-wide: applied before a still or a recording, put back after by
-- peek.py / peeks.py. Colour road: bright cool morning, gold at six, blue at seven, warm lamp indoors, cold dawn.
-- The shop fronts face plan EAST (Roblox -X), so the morning sun must stand on the -X side.
local M = {}
M.moods = {
  shop = { ClockTime = 15.6, Lat = 10, Brightness = 3.2, Ambient = { 116, 116, 122 }, OutdoorAmbient = { 150, 156, 166 }, Exposure = 0.0, Tint = { 252, 251, 250 }, Contrast = 0.08, Sat = 0.12, Haze = 0.6, AtmCol = { 205, 218, 235 }, Decay = { 190, 176, 150 }, Clouds = 0.3 },
  street = { ClockTime = 15.2, Lat = 10, Brightness = 3.0, Ambient = { 112, 114, 122 }, OutdoorAmbient = { 142, 150, 164 }, Exposure = 0.0, Tint = { 253, 251, 248 }, Contrast = 0.08, Sat = 0.12, Haze = 0.8, AtmCol = { 205, 218, 235 }, Decay = { 190, 176, 150 }, Clouds = 0.35 },
  early = { ClockTime = 16.7, Lat = 14, Brightness = 2.7, Ambient = { 112, 118, 134 }, OutdoorAmbient = { 140, 152, 176 }, Exposure = 0.02, Tint = { 246, 250, 255 }, Contrast = 0.08, Sat = 0.1, Haze = 1.2, AtmCol = { 208, 220, 238 }, Decay = { 206, 188, 160 }, Clouds = 0.4 },
  gold = { ClockTime = 6.95, Lat = 12, Brightness = 3.0, Ambient = { 124, 106, 100 }, OutdoorAmbient = { 158, 136, 124 }, Exposure = 0.08, Tint = { 255, 233, 204 }, Contrast = 0.08, Sat = 0.16, Haze = 1.8, AtmCol = { 255, 214, 170 }, Decay = { 255, 188, 128 }, Clouds = 0.5, Water = { 86, 120, 132 } },
  blue = { ClockTime = 18.12, Lat = 0, Brightness = 1.4, Ambient = { 100, 112, 150 }, OutdoorAmbient = { 112, 130, 178 }, Exposure = 0.5, Tint = { 226, 234, 255 }, Contrast = 0.1, Sat = 0.12, Haze = 2.0, AtmCol = { 118, 142, 196 }, Decay = { 150, 140, 180 }, Clouds = 0.4, Water = { 34, 66, 104 } },
  kitchen = { ClockTime = 18.12, Lat = 0, Brightness = 1.1, Ambient = { 104, 96, 90 }, OutdoorAmbient = { 92, 104, 146 }, Exposure = -0.06, Tint = { 255, 250, 243 }, Contrast = 0.09, Sat = 0.1, Haze = 1.2, AtmCol = { 118, 142, 196 }, Decay = { 150, 140, 180 }, Clouds = 0.4 },
  sheddark = { ClockTime = 18.12, Lat = 0, Brightness = 0.8, Ambient = { 40, 44, 66 }, OutdoorAmbient = { 86, 102, 152 }, Exposure = 0.4, Tint = { 226, 234, 255 }, Contrast = 0.1, Sat = 0.06, Haze = 1.2, AtmCol = { 118, 142, 196 }, Decay = { 150, 140, 180 }, Clouds = 0.4 },
  shed = { ClockTime = 18.35, Lat = 0, Brightness = 1.0, Ambient = { 98, 92, 92 }, OutdoorAmbient = { 86, 102, 152 }, Exposure = 0.0, Tint = { 255, 251, 246 }, Contrast = 0.11, Sat = 0.08, Haze = 1.2, AtmCol = { 118, 142, 196 }, Decay = { 150, 140, 180 }, Clouds = 0.4 },
  dawn = { ClockTime = 6.25, Lat = 16, Brightness = 1.5, Ambient = { 104, 116, 142 }, OutdoorAmbient = { 128, 146, 180 }, Exposure = 0.05, Tint = { 236, 243, 255 }, Contrast = 0.08, Sat = 0.04, Haze = 3.0, AtmCol = { 200, 212, 234 }, Decay = { 220, 196, 190 }, Clouds = 0.5 },
  shopdawn = { ClockTime = 6.25, Lat = 16, Brightness = 1.6, Ambient = { 98, 106, 126 }, OutdoorAmbient = { 128, 146, 180 }, Exposure = 0.3, Tint = { 238, 244, 255 }, Contrast = 0.09, Sat = 0.04, Haze = 1.4, AtmCol = { 200, 212, 234 }, Decay = { 220, 196, 190 }, Clouds = 0.5 },
}
local function rgb(t) return Color3.fromRGB(t[1], t[2], t[3]) end
function M.apply(name)
  local m = assert(M.moods[name], name); local L = game:GetService("Lighting")
  L.ClockTime = m.ClockTime; L.GeographicLatitude = m.Lat or 0; L.Brightness = m.Brightness
  L.Ambient = rgb(m.Ambient); L.OutdoorAmbient = rgb(m.OutdoorAmbient); L.ExposureCompensation = m.Exposure
  local cc = L:FindFirstChildOfClass("ColorCorrectionEffect") or Instance.new("ColorCorrectionEffect", L)
  cc.TintColor = rgb(m.Tint); cc.Contrast = m.Contrast; cc.Saturation = m.Sat; cc.Enabled = true
  local bl = L:FindFirstChildOfClass("BloomEffect") or Instance.new("BloomEffect", L)
  bl.Intensity = 0.08; bl.Size = 24; bl.Threshold = 2.2; bl.Enabled = true   -- stage 3: bloom low
  local at = L:FindFirstChildOfClass("Atmosphere") or Instance.new("Atmosphere", L)
  at.Haze = m.Haze; at.Density = m.Density or (m.Haze > 0 and 0.22 or 0)
  if m.AtmCol then at.Color = rgb(m.AtmCol); at.Decay = rgb(m.Decay) end
  local sr = L:FindFirstChildOfClass("SunRaysEffect"); if sr then sr.Enabled = false end
  local cl = workspace.Terrain:FindFirstChildOfClass("Clouds") or Instance.new("Clouds", workspace.Terrain)
  cl.Cover = m.Clouds or 0; cl.Enabled = (m.Clouds or 0) > 0
  local T = workspace.Terrain
  T.WaterColor = rgb(m.Water or { 52, 118, 146 }); T.WaterWaveSize = 0.15; T.WaterWaveSpeed = 9; T.WaterTransparency = 0.3; T.WaterReflectance = 0.45
  for _, e in L:GetChildren() do if e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
end
return M
