-- The Well lighting moods (Lighting is global: apply the set's mood before its shots). Same format as NBMoods.
-- Warm and readable (MASTER-PROMPT); key light 3/4 from above and to the side (sun), never a fill at the lens.
local M = {}
M.moods = {
  -- ordinary village day (opening, Gran, Ned at the well, the cracked voice): warm late-morning sun
  day     = { ClockTime = 10.2, Brightness = 2.4, Ambient = {118,110,102}, OutdoorAmbient = {136,126,116}, Exposure = 0, Tint = {255,244,228}, Contrast = 0.1, Sat = 0.08, Haze = 0.8, Clouds = 0.35 },
  -- Asking Day: bright morning, bunting up
  asking  = { ClockTime = 8.8, Brightness = 2.5, Ambient = {120,112,104}, OutdoorAmbient = {138,128,118}, Exposure = 0, Tint = {255,244,230}, Contrast = 0.1, Sat = 0.1, Haze = 0.9, Clouds = 0.4 },
  -- Saturday night: blue moonlight, lit windows and lamps
  night   = { ClockTime = 0, Brightness = 0.6, Ambient = {96,102,136}, OutdoorAmbient = {104,114,156}, Exposure = 0.4, Tint = {228,234,255}, Contrast = 0.14, Sat = -0.04, Haze = 0.4, Clouds = 0.3 },
  -- Gran's cottage in the evening: fire, candle, lantern
  home    = { ClockTime = 0, Brightness = 0, Ambient = {136,124,110}, OutdoorAmbient = {60,62,84}, Exposure = 0.25, Tint = {255,246,234}, Contrast = 0.12, Sat = 0.04, Haze = 0, Clouds = 0 },
  -- down the shaft at night: cold stone, moon circle above, Gran's lantern carries the light
  shaft   = { ClockTime = 0, Brightness = 0.5, Ambient = {84,84,100}, OutdoorAmbient = {90,96,130}, Exposure = 0.3, Tint = {236,238,255}, Contrast = 0.16, Sat = -0.02, Haze = 0, Clouds = 0.3 },
  -- the voice room: one candle, copper pipes catching it
  room    = { ClockTime = 0, Brightness = 0, Ambient = {150,138,124}, OutdoorAmbient = {50,48,48}, Exposure = 0.15, Tint = {255,246,236}, Contrast = 0.16, Sat = 0.04, Haze = 0, Clouds = 0 },
  -- the room on Asking Day: daylight down the shaft once the lid opens
  roomday = { ClockTime = 9, Brightness = 2.2, Ambient = {104,92,80}, OutdoorAmbient = {110,104,98}, Exposure = 0.2, Tint = {255,244,228}, Contrast = 0.14, Sat = 0.04, Haze = 0, Clouds = 0.4 },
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
