-- Shield Summon lighting moods (same format as BRMoods; Lighting is global, apply the set's mood before its shots).
-- Colour arc (stage 3): open brighter and cooler (the summoning), end darker and warmer/colder (cell, void).
-- shots.md light column: THRONE = bright cool daylight through the windows, circle glow, fire orange only on the horizon.
-- Ambient is never cut after the mood (lighting-reference.md); faces get the STRONG ON CHARACTER fill in the driver.
local M = {}
M.moods = {
  -- throne hall, the summoning: cool afternoon daylight through the aisle windows, cream stone reads cream (not orange);
  -- smoky haze outside so the burning villages sit in a grey-brown sky
  throne     = { ClockTime = 15.2, Lat = -10, Brightness = 2.8, Ambient = { 128, 128, 132 }, OutdoorAmbient = { 140, 140, 148 }, Exposure = -0.1, Tint = { 244, 246, 255 }, Contrast = 0.08, Sat = 0.05, Haze = 1.4, AtmCol = { 170, 160, 150 }, Decay = { 120, 96, 84 }, Clouds = 0.55, SunCol = { 236, 238, 250 } },
  -- the replays in the cell: the throne hall drained and flatter
  thronecold = { ClockTime = 15.2, Lat = -10, Brightness = 2.2, Ambient = { 120, 124, 134 }, OutdoorAmbient = { 130, 136, 150 }, Exposure = -0.2, Tint = { 226, 232, 248 }, Contrast = 0.04, Sat = -0.55, Haze = 1.4, AtmCol = { 160, 162, 170 }, Decay = { 110, 112, 124 }, Clouds = 0.55, SunCol = { 220, 228, 250 } },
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
