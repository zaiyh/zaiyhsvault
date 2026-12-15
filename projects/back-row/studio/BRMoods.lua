-- Back Row lighting moods (same format as SGMoods + Lat; Lighting is global, apply the set's mood before its shots).
-- Colour arc (stage 3): open brighter and warm-gold morning sun raking through the window wall; from the twist (s66) on,
-- colder and bluer; the ending darker. Sun angles found by search (GetSunDirection): "class" sun comes in from the
-- window wall (-X) and the front, beams rake back across the desks like zaiyh's ref 1.
-- Ambient is never cut after the mood (lighting-reference.md); faces get the STRONG ON CHARACTER fill in the driver.
local M = {}
M.moods = {
  -- classroom morning: low warm sun through the windows, pale blue-grey walls stay cool in the shade
  class     = { ClockTime = 16, Lat = -10, Brightness = 2.6, Ambient = { 132, 128, 124 }, OutdoorAmbient = { 150, 146, 150 }, Exposure = 0.0, Tint = { 255, 244, 232 }, Contrast = 0.06, Sat = 0.28, Haze = 0.6, AtmCol = { 230, 200, 170 }, Decay = { 200, 150, 120 }, Clouds = 0.25, SunCol = { 255, 214, 160 } },
  -- flashback (s71-s73, s81): the morning class, drained of colour and a touch flatter
  classfb   = { ClockTime = 16, Lat = -10, Brightness = 2.4, Ambient = { 132, 130, 128 }, OutdoorAmbient = { 150, 148, 150 }, Exposure = 0.0, Tint = { 240, 236, 228 }, Contrast = 0.02, Sat = -0.55, Haze = 0.8, AtmCol = { 210, 204, 196 }, Decay = { 180, 170, 160 }, Clouds = 0.25, SunCol = { 255, 236, 210 } },
  stairsfb  = { ClockTime = 17.6, Lat = -10, Brightness = 2.4, Ambient = { 140, 132, 124 }, OutdoorAmbient = { 150, 146, 150 }, Exposure = 0.0, Tint = { 240, 234, 226 }, Contrast = 0.02, Sat = -0.55, Haze = 0.8, AtmCol = { 210, 200, 190 }, Decay = { 180, 168, 156 }, Clouds = 0.25, SunCol = { 255, 220, 190 } },
  -- classroom after the twist: sun low and behind, colder light, more shade in the room
  classcold = { ClockTime = 17, Lat = 55, Brightness = 1.6, Ambient = { 112, 120, 136 }, OutdoorAmbient = { 120, 132, 160 }, Exposure = -0.35, Tint = { 222, 232, 255 }, Contrast = 0.08, Sat = 0.12, Haze = 0.8, AtmCol = { 150, 164, 196 }, Decay = { 110, 120, 160 }, Clouds = 0.5, SunCol = { 214, 222, 255 } },
  -- genkan: cool daylight through the glass doors, the sun on the yard outside
  genkan    = { ClockTime = 16, Lat = -10, Brightness = 2.6, Ambient = { 140, 146, 156 }, OutdoorAmbient = { 140, 148, 162 }, Exposure = -0.15, Tint = { 248, 244, 240 }, Contrast = 0.04, Sat = 0.5, Haze = 0.6, AtmCol = { 200, 210, 230 }, Decay = { 150, 160, 190 }, Clouds = 0.3, SunCol = { 250, 236, 214 } },
  -- back stairs at midday: warm light down through the landing window
  stairs    = { ClockTime = 14.5, Lat = -10, Brightness = 3.0, Ambient = { 136, 128, 118 }, OutdoorAmbient = { 150, 144, 136 }, Exposure = -0.35, Tint = { 255, 248, 240 }, Contrast = 0.12, Sat = 0.5, Haze = 0.5, AtmCol = { 230, 210, 180 }, Decay = { 200, 160, 130 }, Clouds = 0.25, SunCol = { 255, 236, 214 } },
  -- the secret (s47-s57): orange sunset straight through the landing window
  stairsset = { ClockTime = 17.6, Lat = -10, Brightness = 2.6, Ambient = { 140, 112, 96 }, OutdoorAmbient = { 160, 120, 100 }, Exposure = -0.25, Tint = { 255, 236, 216 }, Contrast = 0.12, Sat = 0.5, Haze = 1.0, AtmCol = { 255, 170, 120 }, Decay = { 220, 120, 90 }, Clouds = 0.3, SunCol = { 255, 196, 140 } },
  -- yard by day: the sun on the building front and the sakura
  yard      = { ClockTime = 16, Lat = -10, Brightness = 3.0, Ambient = { 130, 128, 126 }, OutdoorAmbient = { 150, 150, 156 }, Exposure = 0.0, Tint = { 255, 238, 214 }, Contrast = 0.06, Sat = 0.28, Haze = 0.7, AtmCol = { 210, 214, 230 }, Decay = { 180, 170, 190 }, Clouds = 0.35, SunCol = { 255, 214, 160 } },
  -- yard at dusk (the ending): sun gone under, purple-blue sky, the 2-A windows dark, cold
  yarddusk  = { ClockTime = 18.3, Lat = -10, Brightness = 0.8, Ambient = { 96, 96, 124 }, OutdoorAmbient = { 116, 110, 150 }, Exposure = 0.6, Tint = { 245, 228, 240 }, Contrast = 0.08, Sat = 0.15, Haze = 1.2, AtmCol = { 140, 120, 180 }, Decay = { 200, 120, 130 }, Clouds = 0.4, SunCol = { 255, 170, 140 } },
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
  -- sun colour: Lighting has no sun colour, so tint via ColorShift_Top (lit-side colour)
  if m.SunCol then L.ColorShift_Top = rgb(m.SunCol) end
end
return M
