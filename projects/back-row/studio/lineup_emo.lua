-- Emotion face test (zaiyh 2026-12-14: faces must act): each named character x neutral/sad/happy/worried/shocked
local E = { "neutral", "sad", "happy", "worried", "shocked" }
local k = 0
for _, n in { "MC", "Hana", "Ryo", "RyoA", "RyoB", "Teacher" } do
  for _, e in E do
    shot(k / 30, 1 / 30, "E" .. (k + 1), "yard", function(t)
      local r = rig(n); put(r, 15950, 0, 15940, 0); clip(r, "breathing_idle", t)
      local hy = r.Head.Position.Y
      return still(V(15945.0, hy - 0.15, 0), V(15950, hy - 0.4, 0), 32, 5)()
    end, { [n] = e })
    k += 1
  end
end
