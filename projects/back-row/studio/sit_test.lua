-- Stair sit test (zaiyh 2026-12-14: "fix the sitting animation to look normal"): hips 90 / 55 / 42, 3/4 view
local function sitStep(r, k, z, t, hp)
  local s = r:GetScale(); local x = 15988 + 7 * (k + 0.5) / 9; local top = -6 + 6 * (k + 1) / 9
  put(r, x + 0.3, z, x - 10, z, { y = top, dy = -1.5 * s }); clip(r, "breathing_idle", t); r:SetAttribute("QA_Air", true)
  hips(r, hp)
  if hp < 90 then bend(r, 8); arm(r, "R", hp * 0.55, 0); arm(r, "L", hp * 0.55, 0) end
end
for i, hp in { 90, 55, 42 } do
  shot((i - 1) / 30, 1 / 30, "S" .. i, "stairs", function(t)
    sitStep(rig("MC"), 4, -33.4, t, hp); sitStep(rig("Hana"), 4, -35.6, t, hp)
    return still(V(15984.2, -1.6, -37.6), V(15991.4, -2.0, -34.5), 50, 8)()
  end)
end
