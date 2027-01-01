-- Shot mix as the camera really frames it (zaiyh 2026-12-14: "you didn't show the scenery and nice set we've built").
-- For each shot, at its middle frame, finds the tallest on-screen person and the share of frame height they fill.
--   wide   < 0.35   person small, the set reads around them
--   full   0.35-0.75 head to feet in frame, set behind
--   waist  0.75-1.6  (feet out of frame)
--   close  > 1.6     head and shoulders or tighter
--   insert            no person in view
-- Old Souls targets: wide ~25%, full ~30%, waist ~20%, insert ~15%, close ~10%.
-- Usage: python scripts/roblox/run_luau.py scripts/roblox/shot_mix.luau 300 (needs ServerStorage.Shots pushed)
local M = require(game.ServerStorage.Shots:Clone())
local cam = workspace.CurrentCamera
local lines, tally = {}, { wide = 0, full = 0, waist = 0, close = 0, insert = 0 }
local cuts = {}
for l in M.cuts():gmatch("[^\n]+") do local c, f = l:match("^(%S+) (%d+)"); cuts[#cuts + 1] = { c, tonumber(f) } end
local N = M.count()
for k, c in cuts do
  local f1 = (cuts[k + 1] and cuts[k + 1][2] or N) - 1
  local mid = (c[2] + f1) // 2
  local ok, err = pcall(M.frame, mid)
  if not ok then lines[#lines + 1] = c[1] .. " 0 err " .. tostring(err):match("OSCam.-:[^(]*") ; continue end
  local cf = cam.CFrame * CFrame.Angles(0, 0, -math.rad(90))   -- frame() rolls 90 for the tiled recorder; undo
  local vf = math.rad(M.view.vfov)
  local best = 0
  local AF = M.ACTORS or workspace:FindFirstChild("Actors")   -- a shot module may name its own actor folder
  for _, r in AF and AF:GetChildren() or {} do
    local h, hrp = r:FindFirstChild("Head"), r:FindFirstChild("HumanoidRootPart")
    if h and hrp and hrp.Position.Y > -500 then
      local k = r:IsA("Model") and r:GetScale() or 1   -- a child is measured by its own height, not as a grown-up (2027-01-01: Gus at .52 read twice too close)
      local top, foot = h.Position + Vector3.new(0, 0.6 * k, 0), hrp.Position - Vector3.new(0, 3 * k, 0)
      local lt, lf = cf:PointToObjectSpace(top), cf:PointToObjectSpace(foot)
      local z = -(lt.Z + lf.Z) / 2
      if z > 0.5 then
        local hx = math.abs(((lt.X + lf.X) / 2) / z) / (math.tan(vf / 2) * 9 / 16)   -- horizontal, portrait frame is 9 wide
        local inView = hx < 1 and (lt.Y / -lt.Z) > -math.tan(vf / 2) and (lf.Y / -lf.Z) < math.tan(vf / 2)
        if inView then best = math.max(best, (6.2 * k / z) / (2 * math.tan(vf / 2))) end   -- R6 ~6.2 studs tall
      end
    end
  end
  local s = best == 0 and "insert" or best < 0.35 and "wide" or best < 0.75 and "full" or best < 1.6 and "waist" or "close"
  tally[s] += 1
  lines[#lines + 1] = string.format("%s %.2f %s", c[1], best, s)
end
M.finish()
local n = #cuts
local sum = string.format("wide %d%% full %d%% waist %d%% close %d%% insert %d%% (of %d)", 100 * tally.wide // n,
  100 * tally.full // n, 100 * tally.waist // n, 100 * tally.close // n, 100 * tally.insert // n, n)
return sum .. "\n" .. table.concat(lines, "\n")
