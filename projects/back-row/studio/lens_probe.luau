-- Lens probe for the gate stills: pose each frame through ServerStorage.Shots, then report what blocks the lens.
-- For each frame: parts within 0.9 studs of the lens, and the first hit along the aim line vs the aim distance.
-- usage: run_luau.py projects/back-row/studio/lens_probe.luau  (push first: push_module.py projects/back-row/studio/Shots.lua BRShots)
local Shots = require(game.ServerStorage.BRShots:Clone())
local out = {}
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude
for i = 0, Shots.count() - 1 do
  local info = Shots.frame(i)
  local cf = Shots.view.cf
  local near = workspace:GetPartBoundsInRadius(cf.Position, 0.9)
  local names = {}
  for _, p in near do if p.Transparency < 0.6 then names[#names + 1] = p:GetFullName():gsub("^Workspace%.", "") end end
  rp.FilterDescendantsInstances = { workspace:FindFirstChild("ShotProps") }
  local hit = workspace:Raycast(cf.Position, cf.LookVector * 60, rp)
  out[#out + 1] = string.format("%s | near %d %s | hit %.1f %s", info:match("^%d+ %S+"), #names, table.concat(names, ",", 1, math.min(#names, 2)),
    hit and hit.Distance or -1, hit and hit.Instance:GetFullName():gsub("^Workspace%.", "") or "-")
  if i % 6 == 5 then task.wait() end
end
if Shots.finish then Shots.finish() end
return table.concat(out, "\n")
