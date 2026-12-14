-- Girls full-figure check (zaiyh 2026-12-14 "the females have no pants"): 3D skirt, front and side, in the yard.
local F = 1 / 30
local L = { { "Hana", 0 }, { "Hana", 90 }, { "G1", 0 }, { "G3", 30 } }
for i, c in L do
  shot((i - 1) * F, F, "K" .. i, "yard", function(t)
    local r = rig(c[1]); local a = math.rad(c[2]); put(r, 15950, 0, 15950 - 10 * math.cos(a), 10 * math.sin(a)); clip(r, "breathing_idle", t)
    return still(V(15942.5, -9.2, 0), V(15950, -9.6, 0), 44, 7.5)()
  end)
end
