---------------------------------------------------------------- gait test: Eli runs and walks past a side lens and a front lens
-- frames 0-11 run side, 12-23 run three-quarter front, 24-35 walk side, 36-47 walk front; 3 video frames apart (0.1 s)
local O = V(48000, 0, 0)
local Moods = Moods
local M = {}
function M.count() return 200 end
M.total, M.ACTORS = 200, A
function M.cuts() return "g 0" end
function M.frame(i)
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  Moods.apply("mapledusk")
  table.clear(used)
  for _, r in A:GetChildren() do r:PivotTo(CFrame.new(0, -900, 0)) end
  local sp = workspace:FindFirstChild("ShotProps"); if sp then for _, p in sp:GetChildren() do if p:IsA("PVInstance") then p:PivotTo(CFrame.new(0, -900, 0)) end end end   -- the V1 ball lay in the lane: the walkers stepped up onto it
  local step = workspace:GetAttribute("GaitStep") or 0.1   -- 0.1 s stills, or 1/30 for a played clip
  local per = step < 0.05 and 50 or 12
  local blk = i // per; local n = i % per; local t = n * step
  local kind = blk < 2 and "run" or "walk"
  local v = kind == "run" and 9 or 3.8
  local e = actor("Eli"); local x = -8 + v * t
  put(e, O.X + x, 3, 4, O.X + 90, 4); gait(e, kind, t, { ph = 0 })
  local m = actor("Mia"); put(m, O.X + x - 5.5, 3, 6.6, O.X + 90, 6.6); gait(m, kind, t, { ph = 0.5 })
  for r in used do solve(r) end
  local c = V(O.X + x - 2.6, 3.0, 5.3)
  local cf
  if blk % 2 == 0 then cf = CFrame.lookAt(c + V(0.5, 0.6, -19), c) else cf = CFrame.lookAt(c + V(15, 0.4, -5), c) end
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90)); cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(40) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = 40 }
  return string.format("%d g set=mapledusk", i)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return "40" end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
