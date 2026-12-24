-- One More Second lighting moods (same format as SSMoods; Lighting is global, apply the set's mood before its shots).
-- Colour road: cold dusk hook -> bright cool school -> gold and violet street -> warm lamp-lit home -> dim warm hall
-- -> dark blue storage with one sliver of warm light -> device white and steel edge only. Start values from
-- production-plan.md; tune one change at a time against stills.
local M = {}
M.moods = {
  corridor    = { ClockTime = 8.5, Lat = -10, Brightness = 3.2, Ambient = { 118, 126, 138 }, OutdoorAmbient = { 150, 160, 176 }, Exposure = 0.1, Tint = { 240, 247, 255 }, Contrast = 0.08, Sat = 0.22, Haze = 0.8, AtmCol = { 200, 215, 235 }, Decay = { 150, 170, 200 }, Clouds = 0.2, SunCol = { 255, 240, 214 } },
  room12      = { ClockTime = 15.5, Lat = -10, Brightness = 3.6, Ambient = { 108, 106, 104 }, OutdoorAmbient = { 146, 150, 160 }, Exposure = 0.2, Tint = { 252, 248, 240 }, Contrast = 0.08, Sat = 0.26, Haze = 0.6, AtmCol = { 220, 215, 205 }, Decay = { 190, 165, 140 }, Clouds = 0.2, SunCol = { 255, 232, 196 } },
  mapledusk   = { ClockTime = 17.85, Lat = -10, Brightness = 1.7, Ambient = { 140, 118, 118 }, OutdoorAmbient = { 170, 138, 136 }, Exposure = 1.65, Tint = { 255, 228, 204 }, Contrast = -0.02, Sat = 0.0, Haze = 1.3, AtmCol = { 190, 140, 160 }, Decay = { 235, 140, 100 }, Clouds = 0.45, SunCol = { 255, 180, 120 } },
  entry       = { ClockTime = 18.4, Lat = -10, Brightness = 0.4, Ambient = { 90, 80, 72 }, OutdoorAmbient = { 104, 98, 130 }, Exposure = -0.45, Tint = { 255, 246, 236 }, Contrast = 0.10, Sat = 0.24, Haze = 0.8, AtmCol = { 170, 130, 150 }, Decay = { 200, 130, 110 }, Clouds = 0.4, SunCol = { 255, 180, 120 } },
  hall        = { ClockTime = 19, Lat = -10, Brightness = 0.2, Ambient = { 96, 82, 74 }, OutdoorAmbient = { 84, 84, 116 }, Exposure = 0.05, Tint = { 255, 242, 228 }, Contrast = 0.12, Sat = 0.18, Haze = 0.6, AtmCol = { 140, 110, 130 }, Decay = { 150, 110, 110 }, Clouds = 0.4, SunCol = { 220, 170, 150 } },
  storage     = { ClockTime = 20, Lat = -10, Brightness = 0.1, Ambient = { 62, 64, 80 }, OutdoorAmbient = { 60, 68, 100 }, Exposure = 0.35, Tint = { 232, 236, 255 }, Contrast = 0.14, Sat = 0.10, Haze = 0.4, AtmCol = { 90, 100, 140 }, Decay = { 80, 80, 120 }, Clouds = 0.5, SunCol = { 170, 180, 220 } },
  storagedark = { ClockTime = 20, Lat = -10, Brightness = 0.1, Ambient = { 32, 36, 48 }, OutdoorAmbient = { 60, 68, 100 }, Exposure = 0.25, Tint = { 226, 238, 244 }, Contrast = 0.14, Sat = 0.05, Haze = 0.4, AtmCol = { 90, 100, 140 }, Decay = { 80, 80, 120 }, Clouds = 0.5, SunCol = { 170, 180, 220 } },
  grey        = { ClockTime = 14, Lat = 20, Brightness = 2.2, Ambient = { 130, 130, 134 }, OutdoorAmbient = { 140, 140, 146 }, Exposure = 0.2, Tint = { 255, 255, 255 }, Contrast = 0.04, Sat = 0, Haze = 0, Clouds = 0, SunCol = { 255, 250, 240 } },   -- prop and animation tests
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
  at.Haze = m.Haze; at.Density = m.Haze > 0 and 0.22 or 0
  if m.AtmCol then at.Color = rgb(m.AtmCol); at.Decay = rgb(m.Decay) end
  local sr = L:FindFirstChildOfClass("SunRaysEffect"); if sr then sr.Enabled = false end
  local cl = workspace.Terrain:FindFirstChildOfClass("Clouds") or Instance.new("Clouds", workspace.Terrain)
  cl.Cover = m.Clouds; cl.Enabled = m.Clouds > 0
  for _, e in L:GetChildren() do if e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
  if m.SunCol then L.ColorShift_Top = rgb(m.SunCol) end   -- Lighting has no sun colour: tint the lit side
end
return M
