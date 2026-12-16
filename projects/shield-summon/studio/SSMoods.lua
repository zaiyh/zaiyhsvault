-- Shield Summon lighting moods (same format as BRMoods; Lighting is global, apply the set's mood before its shots).
-- Colour arc (stage 3): open brighter and cooler (the summoning), end darker and warmer/colder (cell, void).
-- shots.md light column: THRONE = bright cool daylight through the windows, circle glow, fire orange only on the horizon.
-- Ambient is never cut after the mood (lighting-reference.md); faces get the STRONG ON CHARACTER fill in the driver.
local M = {}
M.moods = {
  -- throne hall, the summoning: cool afternoon daylight through the aisle windows, cream stone reads cream (not orange);
  -- smoky haze outside so the burning villages sit in a grey-brown sky
  throne     = { ClockTime = 15.2, Lat = -10, Brightness = 2.8, Ambient = { 128, 128, 132 }, OutdoorAmbient = { 140, 140, 148 }, Exposure = 0.35, Tint = { 244, 246, 255 }, Contrast = 0.08, Sat = 0.05, Haze = 1.4, AtmCol = { 170, 160, 150 }, Decay = { 120, 96, 84 }, Clouds = 0.55, SunCol = { 236, 238, 250 } },
  thronelit = { ClockTime = 15.2, Lat = -10, Brightness = 2.8, Ambient = { 150, 148, 150 }, OutdoorAmbient = { 140, 140, 148 }, Exposure = 0.75, Tint = { 244, 246, 255 }, Contrast = 0.08, Sat = 0.05, Haze = 1.4, AtmCol = { 170, 160, 150 }, Decay = { 120, 96, 84 }, Clouds = 0.55, SunCol = { 236, 238, 250 } },   -- the throne after V1 (s14-s42): same light, its own brighter grade
  -- the replays in the cell: the throne hall drained and flatter
  thronecold = { ClockTime = 15.2, Lat = -10, Brightness = 2.2, Ambient = { 120, 124, 134 }, OutdoorAmbient = { 130, 136, 150 }, Exposure = -0.2, Tint = { 226, 232, 248 }, Contrast = 0.04, Sat = -0.55, Haze = 1.4, AtmCol = { 160, 162, 170 }, Decay = { 110, 112, 124 }, Clouds = 0.55, SunCol = { 220, 228, 250 } },
  -- modern street, s4-s5: grey overcast afternoon, soft shadows, neutral-cool; the white flash is an effect, not the mood
  street     = { ClockTime = 15.0, Lat = 35, Brightness = 1.7, Ambient = { 138, 140, 146 }, OutdoorAmbient = { 150, 152, 160 }, Exposure = 0.35, Tint = { 246, 248, 255 }, Contrast = 0.06, Sat = -0.05, Haze = 1.0, AtmCol = { 200, 204, 212 }, Decay = { 150, 156, 168 }, Clouds = 0.85, SunCol = { 230, 232, 240 } },
  -- guest room by day (s22): warm late-afternoon sun through the big window, the fire low; plaster stays cream
  guestroom  = { ClockTime = 16.4, Lat = -10, Brightness = 2.4, Ambient = { 132, 124, 116 }, OutdoorAmbient = { 146, 140, 136 }, Exposure = 0.5, Tint = { 255, 246, 236 }, Contrast = 0.08, Sat = 0.1, Haze = 0.8, AtmCol = { 220, 200, 176 }, Decay = { 170, 140, 120 }, Clouds = 0.3, SunCol = { 255, 226, 190 } },
  -- guest room at night (s12 alone with the shield): blue moonlight through the window, the fire and the oil lamp warm
  guestnight = { ClockTime = 0.5, Lat = -10, Brightness = 0.6, Ambient = { 96, 100, 120 }, OutdoorAmbient = { 80, 88, 118 }, Exposure = 0.7, Tint = { 236, 238, 255 }, Contrast = 0.1, Sat = 0.0, Haze = 0.6, AtmCol = { 90, 100, 140 }, Decay = { 60, 70, 110 }, Clouds = 0.2, SunCol = { 190, 206, 255 } },
  -- upper hall + tower stairs at dusk (s26-s33): low orange sun through the arrow slits, torches warm, stone grey-brown
  stairs     = { ClockTime = 17.7, Lat = -10, Brightness = 1.8, Ambient = { 118, 108, 104 }, OutdoorAmbient = { 140, 116, 104 }, Exposure = 0.9, Tint = { 255, 240, 226 }, Contrast = 0.1, Sat = 0.15, Haze = 1.0, AtmCol = { 240, 160, 110 }, Decay = { 200, 110, 90 }, Clouds = 0.35, SunCol = { 255, 190, 140 } },
  -- the stairs replay in the cell: drained, flatter
  stairsfb   = { ClockTime = 17.7, Lat = -10, Brightness = 1.6, Ambient = { 120, 118, 120 }, OutdoorAmbient = { 136, 130, 132 }, Exposure = 0.4, Tint = { 232, 232, 240 }, Contrast = 0.04, Sat = -0.55, Haze = 1.0, AtmCol = { 190, 180, 176 }, Decay = { 150, 140, 140 }, Clouds = 0.35, SunCol = { 236, 226, 220 } },
  -- gate + town street (s43-s45): overcast and cold, flat grey light, desaturated, blue-grey haze down the street
  gate       = { ClockTime = 14.0, Lat = 40, Brightness = 1.4, Ambient = { 130, 134, 142 }, OutdoorAmbient = { 140, 146, 158 }, Exposure = 0.05, Tint = { 236, 242, 255 }, Contrast = 0.08, Sat = -0.2, Haze = 1.6, AtmCol = { 170, 178, 190 }, Decay = { 120, 128, 142 }, Clouds = 0.95, SunCol = { 214, 222, 236 } },
  -- dungeon cell (s46-s56): night, almost no ambient, the one torch does the work; cold shadows
  cell       = { ClockTime = 0.0, Lat = -10, Brightness = 0.2, Ambient = { 92, 90, 100 }, OutdoorAmbient = { 50, 54, 70 }, Exposure = 0.9, Tint = { 255, 246, 236 }, Contrast = 0.06, Sat = 0.0, Haze = 0, Clouds = 0, SunCol = { 180, 190, 220 } },
  -- the wall open (s57-s67): cold blue-violet starlight floods in, the torch warmth stays behind him
  cellvoid   = { ClockTime = 0.0, Lat = -10, Brightness = 0.3, Ambient = { 100, 104, 136 }, OutdoorAmbient = { 80, 84, 130 }, Exposure = 0.9, Tint = { 230, 232, 255 }, Contrast = 0.08, Sat = 0.1, Haze = 0, Clouds = 0, SunCol = { 170, 180, 255 } },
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
