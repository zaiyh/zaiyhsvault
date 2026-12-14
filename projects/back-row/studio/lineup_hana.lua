-- Hana hair options (zaiyh 2026-12-14: "why is her hair multicolored?"): HaA..HaC one-colour brown hairs, front + side.
local F = 1 / 30
local function portrait(n, ang)
  return function(t)
    local r = rig(n); local a = math.rad(ang); put(r, 15950, 0, 15950 - 10 * math.cos(a), 10 * math.sin(a)); clip(r, "breathing_idle", t)
    local hy = r.Head.Position.Y
    return still(V(15944.6, hy - 0.1, 0), V(15950, hy - 0.5, 0), 36, 5.4)()
  end
end
local k = 0
for _, n in { "HaA", "HaB", "HaC" } do for _, ang in { 0, 75 } do shot(k * F, F, "P" .. (k + 1), "yard", portrait(n, ang)); k += 1 end end
