-- Head-size check (zaiyh 2026-12-14: "heads are so big"): MC, Hana, Ryo full figure, one frame each.
local F = 1 / 30
for i, n in { "MC", "Hana", "Ryo" } do
  shot((i - 1) * F, F, "Q" .. i, "yard", function(t)
    local r = rig(n); put(r, 15950, 0, 15940, 1); clip(r, "breathing_idle", t)
    return still(V(15942, -8.9, 0), V(15950, -9.3, 0), 44, 8)()
  end)
end
