-- Star Gap lighting moods (same format as WLMoods/NBMoods; Lighting is global, apply the set's mood before its shots).
-- Old Souls nights: blue-purple world, warm yellow windows and lamps carry the light; faces get a warm key in the driver.
local M = {}
-- zaiyh 2026-12-14: "I like the dark lighting but make it brighter": every mood +0.65 EV (same mood and contrast)
M.moods = {
  -- Lower Town at night: always in Upper Town's shadow, cold teal-blue, door lanterns and windows are the only warmth
  -- gate v2: v1 measured p50 0.09 vs his 0.25-0.48 and too cold (warmth 0.06); his nights are bright blue-purple with warm pools
  under   = { ClockTime = 21, Brightness = 1.6, Ambient = {120,110,132}, OutdoorAmbient = {136,132,176}, Exposure = 1.80, Tint = {255,238,222}, Contrast = 0.16, Sat = 0.12, Haze = 1.0, AtmCol = {120,110,170}, Decay = {96,70,130}, Clouds = 0 },
  -- Lower Town by day, still in shadow: grey-blue, flat, no sun on the stones
  underday = { ClockTime = 10, Brightness = 1.1, Ambient = {96,104,124}, OutdoorAmbient = {110,120,146}, Exposure = 0.75, Tint = {226,234,250}, Contrast = 0.12, Sat = -0.08, Haze = 1.0, AtmCol = {150,164,190}, Decay = {110,120,150}, Clouds = 0.5 },
  -- Upper Town at night: gold lamps and marble against a deep blue starry sky
  upper   = { ClockTime = 21, Brightness = 1.8, Ambient = {126,116,128}, OutdoorAmbient = {140,134,170}, Exposure = 0.90, Tint = {255,236,214}, Contrast = 0.16, Sat = -0.05, Haze = 0.7, AtmCol = {96,100,160}, Decay = {70,56,120}, Clouds = 0 },
  -- the big two-level wides: purple night, so the gold deck and the yellow windows below both pop
  reveal  = { ClockTime = 21, Brightness = 1.2, Ambient = {64,60,100}, OutdoorAmbient = {92,90,150}, Exposure = 1.10, Tint = {236,230,255}, Contrast = 0.16, Sat = 0.12, Haze = 1.1, AtmCol = {104,96,170}, Decay = {84,60,130}, Clouds = 0 },
  -- the kid's room: candle and tin lanterns
  home    = { ClockTime = 0, Brightness = 0, Ambient = {120,100,84}, OutdoorAmbient = {50,56,84}, Exposure = 0.90, Tint = {255,242,226}, Contrast = 0.14, Sat = 0.06, Haze = 0, Clouds = 0 },
  -- the mayor's bedroom: rich gold
  mayor   = { ClockTime = 21, Brightness = 0.6, Ambient = {140,118,86}, OutdoorAmbient = {70,70,110}, Exposure = 0.40, Tint = {255,240,214}, Contrast = 0.14, Sat = 0.12, Haze = 0, Clouds = 0 },
}
local function rgb(t) return Color3.fromRGB(t[1], t[2], t[3]) end
function M.apply(name)
  local m = assert(M.moods[name], name); local L = game:GetService("Lighting")
  L.ClockTime = m.ClockTime; L.Brightness = m.Brightness; L.Ambient = rgb(m.Ambient); L.OutdoorAmbient = rgb(m.OutdoorAmbient)
  L.ExposureCompensation = m.Exposure
  local cc = L:FindFirstChildOfClass("ColorCorrectionEffect") or Instance.new("ColorCorrectionEffect", L)
  cc.TintColor = rgb(m.Tint); cc.Contrast = m.Contrast; cc.Saturation = m.Sat; cc.Enabled = true
  local bl = L:FindFirstChildOfClass("BloomEffect") or Instance.new("BloomEffect", L)
  bl.Intensity = 0.6; bl.Size = 28; bl.Threshold = 1.6; bl.Enabled = true   -- lamps glow, walls don't
  local at = L:FindFirstChildOfClass("Atmosphere") or Instance.new("Atmosphere", L)
  at.Haze = m.Haze; at.Density = m.Haze > 0 and 0.28 or 0
  if m.AtmCol then at.Color = rgb(m.AtmCol); at.Decay = rgb(m.Decay) end
  local cl = workspace.Terrain:FindFirstChildOfClass("Clouds") or Instance.new("Clouds", workspace.Terrain)
  cl.Cover = m.Clouds; cl.Enabled = m.Clouds > 0
  for _, e in L:GetChildren() do if e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
end
return M
