-- Memory Shop moods, one per set and time (stage 3). Place-wide: applied before a still or a recording, put back after by
-- peek.py / peeks.py. Colour road: bright cool morning, gold at six, blue at seven, warm lamp indoors, cold dawn.
-- The shop fronts face plan EAST (Roblox -X), so the morning sun must stand on the -X side.
local M = {}
M.moods = {
  shop = { ClockTime = 15.6, Lat = 10, Brightness = 3.2, Ambient = { 116, 116, 122 }, OutdoorAmbient = { 150, 156, 166 }, Exposure = 0.0, Tint = { 252, 251, 250 }, Contrast = 0.08, Sat = 0.12, Haze = 0.6, AtmCol = { 205, 218, 235 }, Decay = { 190, 176, 150 }, Clouds = 0.3 },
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
