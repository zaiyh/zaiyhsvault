-- Whole-cast lineup on Light's body (zaiyh 2026-12-14: rebuild the bodies on Light's), 4 per frame
local G = { { "MC", "Hana", "Ryo", "RyoA" }, { "RyoB", "Teacher", "S1", "G1" } }
for k, names in G do
  shot((k - 1) / 30, 1 / 30, "L" .. k, "yard", function(t)
    for i, n in names do local r = rig(n); local x = 15950 + (i - 2.5) * 3.2; put(r, x, 0, x, 20); clip(r, "breathing_idle", t) end
    return still(V(15950, -8.0, 27), V(15950, -8.9, 0), 44, 27)()
  end)
end
