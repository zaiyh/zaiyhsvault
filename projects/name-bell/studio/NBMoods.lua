-- Name Bell lighting moods (Lighting is global: apply the set's mood before its shots). Same format as Sky Drill's
-- SetMoods; a separate module so re-recording Sky Drill is not changed. Warm and readable (MASTER-PROMPT), one mood per set.
local M = {}
M.moods = {
  -- ringing day, morning: warm low sun on the square, soft haze toward the mountain
  morning = { ClockTime = 8.6, Brightness = 2.4, Ambient = {118,110,102}, OutdoorAmbient = {136,126,116}, Exposure = 0, Tint = {255,244,228}, Contrast = 0.1, Sat = 0.08, Haze = 1.0, Clouds = 0.4 },
  -- the climax: the sun coming up behind the mountain
  dawn    = { ClockTime = 6.45, Brightness = 1.8, Ambient = {112,98,96}, OutdoorAmbient = {132,112,110}, Exposure = 0.05, Tint = {255,234,216}, Contrast = 0.14, Sat = 0.04, Haze = 1.6, Clouds = 0.5 },
  -- blue night with lit windows and lanterns (tower door, the walk to the mayor)
  night   = { ClockTime = 0, Brightness = 0.6, Ambient = {96,102,136}, OutdoorAmbient = {104,114,156}, Exposure = 0.4, Tint = {228,234,255}, Contrast = 0.14, Sat = -0.04, Haze = 0.4, Clouds = 0.3 },
  -- inside the cottage at night: fire and candle, warm
  home    = { ClockTime = 0, Brightness = 0, Ambient = {132,110,88}, OutdoorAmbient = {60,62,84}, Exposure = 0.1, Tint = {255,242,222}, Contrast = 0.12, Sat = 0.04, Haze = 0, Clouds = 0 },
  -- the stair shaft: torches in the dark
  stairs  = { ClockTime = 0, Brightness = 0, Ambient = {78,66,56}, OutdoorAmbient = {44,44,56}, Exposure = 0.2, Tint = {255,238,214}, Contrast = 0.18, Sat = 0.02, Haze = 0, Clouds = 0 },
  -- the belfry at night: candles under the bell, moonlight through the arches
  belfry  = { ClockTime = 0, Brightness = 0.6, Ambient = {132,116,116}, OutdoorAmbient = {104,110,150}, Exposure = 0.3, Tint = {248,240,248}, Contrast = 0.14, Sat = 0, Haze = 0.3, Clouds = 0.3 },
  -- Dad's mine (the Sky Drill shaft set)
  mine    = { ClockTime = 0, Brightness = 0, Ambient = {78,68,58}, OutdoorAmbient = {55,44,32}, Exposure = 0.1, Tint = {248,240,228}, Contrast = 0.18, Sat = 0.05, Haze = 0, Clouds = 0 },
}
local function rgb(t) return Color3.fromRGB(t[1], t[2], t[3]) end
function M.apply(name)
  local m = assert(M.moods[name], name); local L = game:GetService("Lighting")
  L.ClockTime = m.ClockTime; L.Brightness = m.Brightness; L.Ambient = rgb(m.Ambient); L.OutdoorAmbient = rgb(m.OutdoorAmbient)
  L.ExposureCompensation = m.Exposure
  local cc = L:FindFirstChildOfClass("ColorCorrectionEffect"); if cc then cc.TintColor = rgb(m.Tint); cc.Contrast = m.Contrast; cc.Saturation = m.Sat end
  local at = L:FindFirstChildOfClass("Atmosphere"); if at then at.Haze = m.Haze; at.Density = m.Haze > 0 and 0.3 or 0 end
  local cl = workspace.Terrain:FindFirstChildOfClass("Clouds") or Instance.new("Clouds", workspace.Terrain)
  cl.Cover = m.Clouds; cl.Enabled = m.Clouds > 0
  for _, e in L:GetChildren() do if e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
end
return M
