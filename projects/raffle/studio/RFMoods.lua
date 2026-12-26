-- Raffle light, one setting per set (stage 3). First values, taken from Memory Shop's approved moods and turned to Raffle's
-- weather. NOT YET SEEN in Studio: tune_check and look_check decide. Colour road: grey wet morning, sun only on the hill,
-- grey afternoon, warm lamp against blue water, black rain, pale dawn.
local M = {}
M.moods = {
  square = { ClockTime = 14.4, Lat = 12, Brightness = 1.9, Ambient = { 118, 122, 130 }, OutdoorAmbient = { 146, 152, 162 }, Exposure = 0.04, Tint = { 244, 248, 253 }, Contrast = 0.1, Sat = 0.06, Haze = 1.6, AtmCol = { 196, 204, 214 }, Decay = { 176, 184, 194 }, Clouds = 0.85, Water = { 74, 92, 96 }, Rain = 90 },
  hill = { ClockTime = 14.6, Lat = 14, Brightness = 3.2, Ambient = { 112, 116, 120 }, OutdoorAmbient = { 150, 160, 172 }, Exposure = 0.02, Tint = { 255, 252, 243 }, Contrast = 0.09, Sat = 0.16, Haze = 0.6, AtmCol = { 205, 222, 240 }, Decay = { 196, 186, 156 }, Clouds = 0.35, Water = { 74, 96, 104 } },
  street = { ClockTime = 15.4, Lat = 12, Brightness = 2.1, Ambient = { 118, 120, 126 }, OutdoorAmbient = { 146, 150, 158 }, Exposure = 0.03, Tint = { 250, 249, 246 }, Contrast = 0.09, Sat = 0.07, Haze = 1.2, AtmCol = { 200, 206, 214 }, Decay = { 184, 180, 170 }, Clouds = 0.7, Water = { 80, 88, 78 } },
  kitchen = { ClockTime = 18.2, Lat = 0, Brightness = 0.9, Ambient = { 74, 76, 94 }, OutdoorAmbient = { 78, 94, 138 }, Exposure = 0.05, Tint = { 252, 250, 250 }, Contrast = 0.1, Sat = 0.1, Haze = 1.4, AtmCol = { 100, 124, 170 }, Decay = { 120, 126, 160 }, Clouds = 0.8, Rain = 110 },
  roofnight = { ClockTime = 18.3, Lat = 0, Brightness = 1.1, Ambient = { 74, 86, 120 }, OutdoorAmbient = { 88, 104, 150 }, Exposure = 0.35, Tint = { 224, 233, 255 }, Contrast = 0.12, Sat = 0.06, Haze = 2.0, AtmCol = { 92, 112, 156 }, Decay = { 104, 112, 150 }, Clouds = 0.9, Water = { 34, 52, 78 }, Rain = 150 },
  roof = { ClockTime = 6.7, Lat = 16, Brightness = 1.7, Ambient = { 116, 122, 136 }, OutdoorAmbient = { 142, 152, 172 }, Exposure = 0.05, Tint = { 246, 248, 253 }, Contrast = 0.08, Sat = 0.05, Haze = 2.6, AtmCol = { 208, 214, 224 }, Decay = { 216, 202, 192 }, Clouds = 0.6, Water = { 92, 106, 108 } },
  ["flooded hill"] = { ClockTime = 8.2, Lat = 14, Brightness = 3.0, Ambient = { 116, 116, 116 }, OutdoorAmbient = { 152, 158, 166 }, Exposure = 0.03, Tint = { 255, 249, 236 }, Contrast = 0.08, Sat = 0.15, Haze = 1.0, AtmCol = { 212, 222, 234 }, Decay = { 226, 204, 168 }, Clouds = 0.4, Water = { 92, 108, 110 } },
}
local function rgb(t) return Color3.fromRGB(t[1], t[2], t[3]) end
function M.apply(name)
  local m = assert(M.moods[name], name); local L = game:GetService("Lighting")
  L.ClockTime = m.ClockTime; L.GeographicLatitude = m.Lat; L.Brightness = m.Brightness
  L.Ambient = rgb(m.Ambient); L.OutdoorAmbient = rgb(m.OutdoorAmbient); L.ExposureCompensation = m.Exposure
  local function one(class, par) local e = par:FindFirstChildOfClass(class); if not e then e = Instance.new(class); e.Parent = par end; return e end
  local cc = one("ColorCorrectionEffect", L); cc.TintColor = rgb(m.Tint); cc.Contrast = m.Contrast; cc.Saturation = m.Sat; cc.Enabled = true
  local bl = one("BloomEffect", L); bl.Intensity = 0.08; bl.Size = 24; bl.Threshold = 2.2; bl.Enabled = true
  local at = one("Atmosphere", L); at.Haze = m.Haze; at.Density = 0.22; at.Color = rgb(m.AtmCol); at.Decay = rgb(m.Decay)
  local sr = L:FindFirstChildOfClass("SunRaysEffect"); if sr then sr.Enabled = false end
  local T = workspace.Terrain; local cl = one("Clouds", T); cl.Cover = m.Clouds; cl.Enabled = true
  T.WaterColor = rgb(m.Water or { 74, 92, 96 }); T.WaterWaveSize = 0.15; T.WaterWaveSpeed = 9; T.WaterTransparency = 0.25; T.WaterReflectance = 0.45
  for _, e in ipairs(L:GetChildren()) do if e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
  return m
end
return M
