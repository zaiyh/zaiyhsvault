-- Light face test (zaiyh 2026-12-14: sad/straight face, happy when talking to Hana): MC, MCs (sad), MCh (happy)
local F = 1 / 30
for i, n in { "MC", "MCs", "MCh" } do
  shot((i - 1) * F, F, "P" .. i, "class", function(t)
    local r = rig(n); put(r, 15950, 0, 15940, 0); clip(r, "breathing_idle", t)
    local hy = r.Head.Position.Y
    return still(V(15944.4, hy - 0.2, 0), V(15950, hy - 0.45, 0), 36, 5.6)()
  end)
end
