-- Cast face lineup (stage 4 check, zaiyh 2026-12-14 "faces are boring"): one head-and-shoulders portrait per named
-- character in the open yard, facing the lens. Not part of the video.
local F = 1 / 30
local CASTROW = { "Hana", "MC", "Ryo", "RyoA", "RyoB", "Teacher" }
for i, n in CASTROW do
  shot((i - 1) * F, F, "L" .. i, "yard", function(t)
    local r = rig(n); put(r, 15950, 0, 15940, 0); clip(r, "breathing_idle", t)
    local hy = r.Head.Position.Y
    return still(V(15945.2, hy - 0.1, 0), V(15950, hy - 0.45, 0), 34, 4.8)()
  end)
end
