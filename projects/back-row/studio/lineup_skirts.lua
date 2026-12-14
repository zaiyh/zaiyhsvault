-- Skirt options on Hana for zaiyh to pick (2026-12-14 "not a fan of the skirt"): SkA..SkD are Hana clones (option builds).
local F = 1 / 30
for i, n in { "SkA", "SkB", "SkC", "SkD" } do
  shot((i - 1) * F, F, "S" .. i, "yard", function(t)
    local r = rig(n); put(r, 15950, 0, 15940, 1.5); clip(r, "breathing_idle", t)
    return still(V(15942.5, -9.2, 0), V(15950, -9.6, 0), 44, 7.5)()
  end)
end
