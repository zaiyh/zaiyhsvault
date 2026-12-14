-- Hana options on Light's body (zaiyh 2026-12-14: "Everyone looks perfect except for Hana"): HaA..HaC beside Ryo
local names = { "HaA", "HaB", "HaC", "Ryo" }
shot(0, 1 / 30, "H1", "yard", function(t)
  for i, n in names do local r = rig(n); local x = 15950 + (i - 2.5) * 3.2; put(r, x, 0, x, 20); clip(r, "breathing_idle", t) end
  return still(V(15950, -8.0, 27), V(15950, -8.9, 0), 44, 27)()
end)
