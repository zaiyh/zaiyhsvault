-- Streetlight lighting moods (same format as OMSMoods; Lighting is global: apply the set's mood before its shots).
-- Colour road: deep blue night with warm lamp pools -> warm kitchen -> warm amber shed -> grey-pink dawn -> bright
-- morning kitchen -> the coldest, bluest night for the last two shots. Tune one change at a time against stills.
local M = {}
M.moods = {
  lane      = { ClockTime = 0.4, Lat = 28, Brightness = 1.6, Ambient = { 50, 60, 98 }, OutdoorAmbient = { 66, 80, 128 }, Exposure = 0.1, Tint = { 236, 240, 255 }, Contrast = 0.06, Sat = 0.12, Haze = 1.4, AtmCol = { 70, 84, 130 }, Decay = { 50, 60, 100 }, Clouds = 0.25 },
  wick      = { ClockTime = 0.4, Lat = 28, Brightness = 3.0, Ambient = { 96, 90, 104 }, OutdoorAmbient = { 122, 120, 150 }, Exposure = 0.6, Tint = { 240, 244, 252 }, Contrast = 0.08, Sat = 0.16, Haze = 1.2, Density = 0.24, AtmCol = { 82, 100, 158 }, Decay = { 58, 74, 126 }, Clouds = 0.3 },   -- Wickham at night: bright moon, blue haze that lifts the sky and separates the hills (brief 5 and 6: never rely on darkness). look_deep 2026-12-24: the first version had median brightness 0.10 against Old Souls 0.32
  kitchen   = { ClockTime = 0.4, Lat = 28, Brightness = 0.6, Ambient = { 104, 98, 94 }, OutdoorAmbient = { 62, 74, 118 }, Exposure = 0.15, Tint = { 255, 250, 244 }, Contrast = 0.08, Sat = 0.05, Haze = 0.8, AtmCol = { 70, 84, 130 }, Decay = { 50, 60, 100 }, Clouds = 0.25 },
  shed      = { ClockTime = 0.4, Lat = 28, Brightness = 0.4, Ambient = { 74, 60, 50 }, OutdoorAmbient = { 62, 74, 118 }, Exposure = 0.2, Tint = { 255, 238, 214 }, Contrast = 0.1, Sat = 0.14, Haze = 0.8, AtmCol = { 70, 84, 130 }, Decay = { 50, 60, 100 }, Clouds = 0.25 },
  hall      = { ClockTime = 0.4, Lat = 28, Brightness = 0.4, Ambient = { 108, 96, 86 }, OutdoorAmbient = { 62, 74, 118 }, Exposure = 0.4, Tint = { 255, 246, 232 }, Contrast = 0.1, Sat = 0.06, Haze = 0.8, AtmCol = { 70, 84, 130 }, Decay = { 50, 60, 100 }, Clouds = 0.25 },   -- the lamplighter's hall: the shed mood lifted so the boy reads against the wall of bulbs
  dinner    = { ClockTime = 0.4, Lat = 28, Brightness = 0.6, Ambient = { 112, 102, 94 }, OutdoorAmbient = { 62, 74, 118 }, Exposure = 0.25, Tint = { 255, 248, 240 }, Contrast = 0.06, Sat = 0.08, Haze = 0.8, AtmCol = { 70, 84, 130 }, Decay = { 50, 60, 100 }, Clouds = 0.25 },
  dawn      = { ClockTime = 6.25, Lat = 28, Brightness = 1.2, Ambient = { 104, 96, 104 }, OutdoorAmbient = { 140, 126, 136 }, Exposure = 0.2, Tint = { 255, 240, 236 }, Contrast = 0.04, Sat = 0.08, Haze = 1.6, AtmCol = { 210, 170, 170 }, Decay = { 230, 170, 150 }, Clouds = 0.35 },
  morning   = { ClockTime = 8.6, Lat = 28, Brightness = 3.0, Ambient = { 132, 126, 116 }, OutdoorAmbient = { 160, 164, 170 }, Exposure = 0.15, Tint = { 255, 250, 240 }, Contrast = 0.06, Sat = 0.24, Haze = 0.6, AtmCol = { 210, 220, 235 }, Decay = { 190, 170, 140 }, Clouds = 0.3 },
  lastnight = { ClockTime = 0.4, Lat = 28, Brightness = 1.4, Ambient = { 36, 46, 84 }, OutdoorAmbient = { 50, 64, 116 }, Exposure = 0.45, Tint = { 222, 232, 255 }, Contrast = 0.1, Sat = 0.04, Haze = 1.8, AtmCol = { 56, 72, 124 }, Decay = { 40, 52, 96 }, Clouds = 0.35 },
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
  for _, e in L:GetChildren() do if e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
end
return M
