-- Shorts options on Hana (zaiyh 2026-12-14: "make it look like shorts and keep the leggings"): ShA..ShC, front + side.
local F = 1 / 30
local L = { { "ShA", 0 }, { "ShB", 0 }, { "ShC", 0 }, { "ShA", 70 } }
for i, c in L do
  shot((i - 1) * F, F, "H" .. i, "yard", function(t)
    local r = rig(c[1]); local a = math.rad(c[2]); put(r, 15950, 0, 15950 - 10 * math.cos(a), 10 * math.sin(a)); clip(r, "breathing_idle", t)
    return still(V(15942.5, -9.2, 0), V(15950, -9.6, 0), 44, 7.5)()
  end)
end
