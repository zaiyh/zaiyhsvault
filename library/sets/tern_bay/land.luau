-- Tern Bay LAND (2026-12-25), part of the layout pass: what stands between and around the houses. The first above still
-- showed bare hills and empty lawns; Old Souls frame 00008 is closed by forest and has no plain grass. Run after layout.
local Ld = reset("Land")
local kit = game:GetService("ServerStorage").SetKit
local R = Random.new(1225)
local M_ = Enum.Material
local n = 0
local function plant(p, name, x, z, scale, sink, yaw)
  local y, mat = gy(x, z)
  if mat ~= M_.LeafyGrass and mat ~= M_.Grass then return end                 -- never on road, sand, rock or in the sea
  local m = kit[name]:Clone(); m:ScaleTo(scale)
  m:PivotTo(CF(W(x, z, y)) * A(0, math.rad(yaw or R:NextInteger(0, 359)), 0))
  local cf, size = m:GetBoundingBox()
  m:PivotTo(m:GetPivot() + V(0, (y - sink) - (cf.Position.Y - size.Y / 2), 0))
  for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true; d.CanCollide = false end end
  m.Parent = p; n += 1; if n % 40 == 0 then task.wait() end
  return m
end
-- woods: jittered points, thinned toward the town so the edge is ragged; kept out of the town's own ground
local function town(x, z) return x > -152 and x < 152 and z < 372 end
local woods = G("Woods", Ld)
local function forest(x0, x1, z0, z1, step, keep)
  for x = x0, x1, step do for z = z0, z1, step do
    local px, pz = x + R:NextNumber(-0.42, 0.42) * step, z + R:NextNumber(-0.42, 0.42) * step
    if not town(px, pz) and R:NextNumber() < keep then
      local k = R:NextNumber()
      if k < 0.74 then plant(woods, "BigPine", px, pz, R:NextNumber(0.55, 0.95), 1.5)
      elseif k < 0.9 then plant(woods, "BigOak", px, pz, R:NextNumber(0.5, 0.75), 1.2)
      else plant(woods, "Tree", px, pz, R:NextNumber(1.3, 1.8), 0.8) end
    end
  end end
end
forest(-450, -205, 40, 470, 24, 0.92)       -- west ridge
forest(-205, 205, 392, 500, 22, 0.95)       -- north hills
forest(212, 450, 90, 470, 24, 0.92)         -- east ridge
forest(-200, -156, 60, 380, 20, 0.5); forest(156, 208, 60, 380, 20, 0.5)          -- the woods thin out toward the houses
-- gardens behind Sea Row: one per home, fenced, a tree or a vegetable bed in each
local gd = G("SeaGardens", Ld)
for i, x in { -30, -52, -74, -96, -118, 30, 52, 74, 96, 118 } do
  if math.abs(x) > 40 then                                                    -- the inner two back onto the shops' yards
    local y = gy(x, 100)
    for _, s in { { x - 10.6, x - 10.6, 88, 112 }, { x + 10.6, x + 10.6, 88, 112 }, { x - 10.6, x + 10.6, 112, 112 } } do
      P(gd, "Fence", V(math.max(0.3, s[2] - s[1]), 2.6, math.max(0.3, s[4] - s[3])), CF(W((s[1] + s[2]) / 2, (s[3] + s[4]) / 2, y + 1.3)), wood, M.WoodPlanks)
    end
    if i % 2 == 0 then plant(gd, "Tree", x + 4, 104, 0.8, 0.6)
    else P(gd, "Bed", V(12, 0.5, 6), CF(W(x, 104, y + 0.2)), C(98, 72, 50), M.Ground) end
  end
end
-- west of Shop Street: the allotments, beds in rows with a path between and a hut each side
local al = G("Allotments", Ld)
for r = 0, 3 do for c = 0, 4 do
  local x, z = -126 + c * 17, 128 + r * 17
  P(al, "Bed", V(13, 0.6, 10), CF(W(x, z, gy(x, z) + 0.2)), (r + c) % 3 == 0 and C(112, 84, 58) or C(92, 68, 48), M.Ground)
  for k = -1, 1 do P(al, "Crop", V(11.5, 0.9 + ((r + c + k) % 3) * 0.5, 1.2), CF(W(x, z + k * 3, gy(x, z) + 0.9)), (r * 2 + c) % 2 == 0 and C(96, 140, 74) or C(128, 160, 88), M.Grass) end
end end
for _, h in { { -138, 190 }, { -44, 190 } } do local y = gy(h[1], h[2]); P(al, "Hut", V(6, 6, 5), CF(W(h[1], h[2], y + 3)), C(170, 148, 122), M.WoodPlanks); Wd(al, "HutRoof", V(6.6, 1.8, 5.6), CF(W(h[1], h[2], y + 6.9)), slate, M.Slate) end
-- east of Shop Street: an orchard in rows (people planted it)
local orc = G("Orchard", Ld)
for r = 0, 4 do for c = 0, 6 do if not (r == 2 and c == 4) then plant(orc, "Tree", 46 + c * 14, 126 + r * 15, 0.95 + ((r + c) % 3) * 0.1, 0.7) end end end
-- gorse on the two banks and along the sea wall, trees in High Row's front gaps and round the chapel
local bk = G("Banks", Ld)
for x = -146, 146, 7 do
  if math.abs(x) > 14 then
    if R:NextNumber() < 0.62 then plant(bk, "Bush", x + R:NextNumber(-2, 2), R:NextNumber(34, 60), R:NextNumber(1.1, 2.1), 0.4) end
    if R:NextNumber() < 0.55 then plant(bk, "Bush", x + R:NextNumber(-2, 2), R:NextNumber(204, 213), R:NextNumber(1.1, 1.9), 0.4) end
    if R:NextNumber() < 0.6 and math.abs(x - 60) > 7 then plant(bk, "Bush", x + R:NextNumber(-2, 2), R:NextNumber(303, 314), R:NextNumber(1.2, 2.2), 0.4) end
  end
end
for _, t in { { -140, 46, 1.2 }, { -92, 50, 1.0 }, { 88, 48, 1.1 }, { 140, 50, 1.3 }, { -64, 364, 1.5 }, { -18, 366, 1.4 }, { -66, 334, 1.2 }, { 100, 362, 1.5 }, { 34, 366, 1.3 }, { 124, 334, 1.4 }, { -110, 334, 1.5 }, { -90, 356, 1.3 }, { -134, 350, 1.6 } } do plant(bk, "Tree", t[1], t[2], t[3], 0.7) end
return "Tern Bay land: " .. n .. " trees and bushes, " .. #Ld:GetDescendants() .. " instances"
