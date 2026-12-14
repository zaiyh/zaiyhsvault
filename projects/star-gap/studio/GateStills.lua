-- Set-gate stills for studio_rec.py (portrait 1080x1920, camera rolled 90 like the real shots): 6 per set.
-- usage: REC_POLISH=0 python scripts/roblox/studio_rec.py projects/star-gap/studio/GateStills.lua <out> --frames 0,1,2,3,4,5
-- workspace attribute GateSet picks the set ("under" default, or "upper").
local Moods = require(game:GetService("ServerStorage").SGMoods:Clone())
local O = Vector3.new(12000, 0, 0)
local VF = 44   -- vertical fov of the portrait frame (story wides sit 38-50)
local SETS = {
  under = { mood = "under", cams = {
    { V = { 3, 3.2, 60 }, L = { -2, 3.6, 40 } },     -- main street towards the square
    { V = { 10, 3.2, 18 }, L = { -2, 3, 2 } },       -- the square, rubbish under the Gap
    { V = { -10, 3.2, -20 }, L = { 4, 3.6, -50 } },  -- shops, LAMP OIL
    { V = { 0, 3.2, 95 }, L = { -8, 4.5, 70 } },     -- street by the river bridge
    { V = { -18, 3.2, 20 }, L = { 2, 4.5, 0 } },     -- stilts round the square
    { V = { 0, 6, 150 }, L = { 0, 26, 60 } },        -- the reveal: Upper Town overhead
  } },
  upper = { mood = "upper", cams = {
    { V = { 0, 34.2, 95 }, L = { 0, 37, 40 } },
    { V = { -22, 34.2, 34 }, L = { -56, 40, 4 } },   -- W mansion
    { V = { 20, 35, -46 }, L = { 0, 35, -26 } },    -- fountain (keep clear of the mayor's house: x/z +-15 round 0,0)
    { V = { 24, 34.2, 28 }, L = { 56, 40, 66 } },     -- SE mansion garden
    { V = { -24, 34.2, -28 }, L = { -56, 40, -66 } }, -- NW mansion
    { V = { 0, 34.2, -55 }, L = { 0, 41, -96 } },     -- the avenue to the gate
  } },
}
local M = {}
local cam = workspace.CurrentCamera
local function set() return SETS[workspace:GetAttribute("GateSet") or "under"] end
function M.count() return #set().cams end
function M.frame(i)
  local s = set(); local c = s.cams[i + 1]
  Moods.apply(s.mood)
  local cf = CFrame.lookAt(O + Vector3.new(unpack(c.V)), O + Vector3.new(unpack(c.L)))
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, math.rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(math.rad(VF) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = VF }
  return string.format("%d %s", i, s.mood)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(math.rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
