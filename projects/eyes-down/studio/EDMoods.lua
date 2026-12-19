-- Eyes Down lighting moods (same format as SSMoods; Lighting is global, apply the set's mood before its shots).
-- The sun never moves (the story): every mood keeps the SAME sun elevation (~29 deg, lat 10). Exteriors use clock 8
-- (sun down the street from +X, over the school); interiors use clock 16, the mirror angle, so the light comes through
-- the -X window walls at that same height. Roblox's own sun is hidden: the custom sun model (eyes-down/studio/sun.luau)
-- is the only sun in frame. Colour arc (stage 3): days 1-41 bright and clean, the last morning warmer and harsher.
local M = {}
M.moods = {
  -- the street, every morning: crisp clear sunny 8 am, soft blue haze down the block, warm sunlit side, cool shade
  street     = { ClockTime = 8.0, Lat = 10, Brightness = 3.0, Ambient = { 126, 126, 130 }, OutdoorAmbient = { 146, 150, 160 }, Exposure = 0.25, Tint = { 255, 251, 244 }, Contrast = 0.08, Sat = 0.08, Haze = 0.6, AtmCol = { 196, 212, 230 }, Decay = { 168, 188, 214 }, Clouds = 0.25, SunCol = { 255, 242, 220 } },
  -- the last morning (Mom's red eyes -> he looks up -> the sky breaks): same sun, warmer and harsher, heavier haze
  streetlast = { ClockTime = 8.0, Lat = 10, Brightness = 3.2, Ambient = { 130, 120, 112 }, OutdoorAmbient = { 160, 146, 132 }, Exposure = 0.15, Tint = { 255, 238, 216 }, Contrast = 0.14, Sat = 0.04, Haze = 1.1, AtmCol = { 236, 204, 168 }, Decay = { 210, 160, 120 }, Clouds = 0.15, SunCol = { 255, 216, 172 } },
  -- classroom: bright morning sun through the -X windows, the mullion shadow across Eli's desk; plaster stays cream
  -- class: sun 4.2 so the window's shadow reads on Eli's desk and ambient 96 (136 washed the soft sun band out, 2026-12-19); Eli's desk middle stays bare so the band reads
  class      = { ClockTime = 16.0, Lat = 10, Brightness = 4.2, Ambient = { 96, 92, 88 }, OutdoorAmbient = { 110, 110, 116 }, Exposure = 0.35, Tint = { 255, 250, 242 }, Contrast = 0.08, Sat = 0.05, Haze = 0.6, AtmCol = { 196, 212, 230 }, Decay = { 168, 188, 214 }, Clouds = 0.25, SunCol = { 255, 242, 220 } },
  -- cafeteria at lunch: flatter fluorescent feel, the window light on +Z tables, a touch cooler and greener
  cafeteria  = { ClockTime = 16.0, Lat = 10, Brightness = 2.2, Ambient = { 140, 142, 138 }, OutdoorAmbient = { 150, 152, 156 }, Exposure = 0.45, Tint = { 248, 252, 246 }, Contrast = 0.06, Sat = -0.02, Haze = 0.6, AtmCol = { 196, 212, 230 }, Decay = { 168, 188, 214 }, Clouds = 0.25, SunCol = { 250, 246, 236 } },
  -- behind the gym (Nate's confession): the gym's shadow over the pad, cooler and quieter than the street
  behindgym  = { ClockTime = 8.0, Lat = 10, Brightness = 2.6, Ambient = { 120, 124, 132 }, OutdoorAmbient = { 140, 146, 160 }, Exposure = 0.35, Tint = { 246, 248, 255 }, Contrast = 0.1, Sat = -0.05, Haze = 0.7, AtmCol = { 190, 204, 222 }, Decay = { 160, 178, 204 }, Clouds = 0.3, SunCol = { 250, 244, 232 } },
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
  local sky = L:FindFirstChildOfClass("Sky"); if sky then sky.CelestialBodiesShown = false end   -- our sun model only
end
return M
