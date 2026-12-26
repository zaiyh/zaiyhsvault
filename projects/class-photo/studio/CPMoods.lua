-- Class Photo lighting moods, one per set (Lighting is global: apply the set's mood before its shots). Same method as BRMoods.
-- class = warm morning sun raking in from the windows (west); hall = the same sun through high windows, cooler shade; halldim = the cloud from s15.
local M = {}
M.moods = {
  class   = { ClockTime = 15.6, Lat = 36, Brightness = 3.4, Ambient = { 88, 92, 108 }, OutdoorAmbient = { 112, 118, 138 }, Exposure = 0.12, Tint = { 238, 244, 255 }, Contrast = 0.12, Sat = 0.04, Haze = 0.6, AtmCol = { 230, 200, 170 }, Decay = { 200, 150, 120 }, Clouds = 0.3, SunCol = { 255, 206, 140 }, Lamp = 0.22 },
  hall    = { ClockTime = 15.9, Lat = 8, Brightness = 3.4, Ambient = { 112, 114, 128 }, OutdoorAmbient = { 108, 116, 140 }, Exposure = 0.2, Tint = { 250, 244, 236 }, Contrast = 0.03, Sat = 0.22, Haze = 0.6, AtmCol = { 210, 210, 214 }, Decay = { 170, 160, 170 }, Clouds = 0.3, SunCol = { 255, 220, 166 }, Lamp = 0.26 },
  halldim = { ClockTime = 15.9, Lat = 8, Brightness = 0.7, Ambient = { 112, 118, 140 }, OutdoorAmbient = { 112, 124, 152 }, Exposure = 0.22, Tint = { 234, 240, 255 }, Contrast = 0.03, Sat = 0.06, Haze = 0.8, AtmCol = { 180, 188, 206 }, Decay = { 140, 146, 170 }, Clouds = 0.75, SunCol = { 220, 220, 230 }, Lamp = 0.4 },
}
local function rgb(t) return Color3.fromRGB(t[1], t[2], t[3]) end
local function one(cls, parent) return parent:FindFirstChildOfClass(cls) or Instance.new(cls, parent) end
function M.apply(name)
  local m = assert(M.moods[name], name); local L = game:GetService("Lighting")
  L.ClockTime, L.GeographicLatitude, L.Brightness, L.ExposureCompensation = m.ClockTime, m.Lat, m.Brightness, m.Exposure
  L.Ambient, L.OutdoorAmbient, L.ColorShift_Top = rgb(m.Ambient), rgb(m.OutdoorAmbient), rgb(m.SunCol); L.GlobalShadows = true; L.ShadowSoftness = 0.15
  local cc = one("ColorCorrectionEffect", L); cc.TintColor = rgb(m.Tint); cc.Contrast = m.Contrast; cc.Saturation = m.Sat; cc.Enabled = true
  local bl = one("BloomEffect", L); bl.Intensity = 0.08; bl.Size = 24; bl.Threshold = 2.2
  local at = one("Atmosphere", L); at.Haze = m.Haze; at.Density = 0.22; at.Color = rgb(m.AtmCol); at.Decay = rgb(m.Decay)
  for _, e in L:GetChildren() do if e:IsA("SunRaysEffect") or e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
  local cl = one("Clouds", workspace.Terrain); cl.Cover = m.Clouds
  for _, s in { "SET_CLASSROOM", "SET_HALLWAY" } do local f = workspace:FindFirstChild(s); if f then for _, p in f:GetDescendants() do if p:IsA("PointLight") then p.Brightness = m.Lamp end end end end   -- lamps always back to their built value
end
return M
