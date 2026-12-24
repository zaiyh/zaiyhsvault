-- Wickham nature and the land beyond. Run: run_wick.py props+nature. Forest on the west and north ridges, the
-- orchard on the east slope, willows and reeds on the stream, hedgerows, meadow flowers, rocks. Woods are scattered
-- from hand-placed grove centres (a wood is not planted in rows); the orchard IS in rows, because people planted it.
local N = reset("Nature")
local R = Random.new(1224)
local function clear(x, z)   -- keep trees off roads, yards and roofs
  local _, mat = gy(x, z)
  if mat == Enum.Material.Cobblestone or mat == Enum.Material.Ground or mat == Enum.Material.Water or mat == Enum.Material.Sand or mat == Enum.Material.Mud then return false end
  local hit = workspace:Raycast(W(x, z, 200), V(0, -400, 0))
  return not (hit and hit.Instance ~= workspace.Terrain)
end
local function grove(parent, cx, cz, r, n, kinds)
  for i = 1, n do
    local a, d = R:NextNumber(0, math.pi * 2), r * math.sqrt(R:NextNumber())
    local x, z = cx + math.cos(a) * d, cz + math.sin(a) * d
    if clear(x, z) then
      local k = kinds[R:NextInteger(1, #kinds)]
      plant(k[1], x, z, k[2] * R:NextNumber(0.8, 1.25), 1.2, parent)
    end
  end
end
local pine, oak, tree, bush = { "BigPine", 0.7 }, { "BigOak", 0.7 }, { "Tree", 1.7 }, { "Bush", 1.6 }
-- ----- the west ridge: dark pinewood above Ash Alley -----
local Wd = G("WestWood", N)
for _, q in { { -112, 40, 26, 9 }, { -120, 84, 28, 11 }, { -128, 128, 30, 12 }, { -118, 172, 28, 10 }, { -150, 60, 34, 10 }, { -160, 110, 36, 12 }, { -152, 160, 34, 11 }, { -104, 206, 26, 8 }, { -190, 90, 40, 9 }, { -186, 150, 40, 9 }, { -130, -4, 26, 6 } } do
  grove(Wd, q[1], q[2], q[3], q[4], { pine, pine, pine, oak, tree })
end
for _, q in { { -92, 64 }, { -96, 102 }, { -90, 140 }, { -86, 172 } } do grove(Wd, q[1], q[2], 9, 3, { bush, tree }) end   -- the wood's ragged edge
-- ----- the north ridge behind the works: mixed, thinning toward the top lane -----
local Nw = G("NorthWood", N)
for _, q in { { -74, 262, 24, 8 }, { -10, 306, 30, 12 }, { 58, 304, 30, 12 }, { 104, 280, 32, 11 }, { 150, 250, 30, 9 }, { 10, 340, 40, 9 }, { 90, 336, 40, 9 }, { -70, 300, 34, 9 }, { 170, 310, 36, 7 } } do
  grove(Nw, q[1], q[2], q[3], q[4], { pine, oak, oak, tree })
end
-- ----- the orchard on the east slope: rows, one tree missing, one fallen -----
local Or = G("Orchard", N)
for r = 0, 4 do for c = 0, 5 do
  local x, z = 112 + c * 15 + r * 3, 40 + r * 15 - c * 2
  if not (r == 2 and c == 3) and clear(x, z) then
    local m = plant("Tree", x, z, 1.05 + ((r + c) % 3) * 0.1, 0.7, Or, (r * 40 + c * 70) % 360)
    if (r + c) % 2 == 0 then for k = 0, 3 do ball(Or, "Windfall", 0.5, gp(x + R:NextNumber(-3, 3), z + R:NextNumber(-3, 3), 0) * CF(0, 0.25, 0), (k % 2 == 0) and C(170, 50, 40) or C(150, 170, 60), M.SmoothPlastic) end end
  end
end end
cyl(Or, "FallenTrunk", 1.6, 9, gp(160, 68, 30) * CF(0, 0.7, 0) * A(0, 0, rad(90)), C(96, 70, 46), M.Wood); cyl(Or, "Stump", 2, 1.2, gp(164, 72, 0) * CF(0, 0.6, 0), C(110, 80, 52), M.Wood)
Pr.ladder(Or, gp(128, 52, 40) * CF(0, 0, 0), 8, 22)
railFence(Or, { { 104, 30 }, { 200, 22 }, { 214, 106 }, { 108, 112 } })
-- ----- the stream: willows leaning over, reeds, stones in the water -----
local St = G("Stream", N)
local bed = { { -300, 4 }, { -210, -5 }, { -120, -22 }, { -60, -34 }, { 0, -26 }, { 50, -20 }, { 120, -44 }, { 210, -60 }, { 320, -70 } }
local function along(t)   -- point on the stream polyline, t in 0..#bed-1
  local i = math.clamp(math.floor(t) + 1, 1, #bed - 1); local f = t - (i - 1)
  local a, b = bed[i], bed[i + 1]; local dx, dz = b[1] - a[1], b[2] - a[2]; local l = math.sqrt(dx * dx + dz * dz)
  return a[1] + dx * f, a[2] + dz * f, -dz / l, dx / l
end
for _, q in { { 1.3, 13, 1.5 }, { 1.8, -12, 1.3 }, { 2.5, 12, 1.6 }, { 3.25, -13, 1.2 }, { 4.5, 12, 1.5 }, { 5.3, 14, 1.4 }, { 5.7, -12, 1.7 }, { 6.4, 12, 1.3 }, { 0.6, -12, 1.5 }, { 7.3, -13, 1.6 } } do
  local x, z, nx, nz = along(q[1]); x, z = x + nx * q[2], z + nz * q[2]
  if clear(x, z) then plant("Tree", x, z, q[3], 0.9, St) end
end
for i = 0, 44 do   -- reeds in clumps at the water's edge (not every yard: where the bank is low)
  local t = 0.4 + i * 0.16 + R:NextNumber(-0.05, 0.05); local x, z, nx, nz = along(t)
  local side = (i % 3 == 0) and -1 or 1; x, z = x + nx * side * R:NextNumber(5.5, 7.5), z + nz * side * R:NextNumber(5.5, 7.5)
  if math.abs(x) > 12 and i % 4 ~= 3 then
    local y = gy(x, z)
    for k = 0, 4 do local rd = P(St, "Reed", V(0.16, 3.4 + (k % 3) * 0.8, 0.16), CF(W(x + (k % 3) * 0.5 - 0.5, z + math.floor(k / 3) * 0.5, y + 1.6)) * A(rad((k - 2) * 4), 0, rad((k % 2) * 6 - 3)), C(96, 130, 70), M.Fabric); rd.CanCollide = false; rd:SetAttribute("Sway", k)
      if k % 2 == 0 then P(St, "ReedHead", V(0.3, 0.9, 0.3), rd.CFrame * CF(0, rd.Size.Y / 2, 0), C(96, 70, 46), M.Fabric).CanCollide = false end end
  end
end
for _, q in { { 2.2, 1, 3 }, { 3.6, -2, 2.4 }, { 4.2, 1.5, 3.4 }, { 4.8, -1, 2.6 }, { 5.6, 2, 3 }, { 1.2, 0, 3.6 }, { 6.3, -1.5, 2.8 } } do
  local x, z, nx, nz = along(q[1]); x, z = x + nx * q[2], z + nz * q[2]
  local s = P(St, "StreamStone", V(q[3], q[3] * 0.7, q[3] * 0.8), CF(W(x, z, gy(0, -6) - 4.2)) * A(rad(R:NextNumber(-10, 10)), rad(R:NextNumber(0, 180)), 0), C(120, 122, 124), M.Slate)
end
-- ----- rocks and field boulders where the hills meet the valley floor -----
local Rk = G("Rocks", N)
for _, q in { { -88, 20, 5 }, { -94, 26, 3 }, { 74, 170, 4 }, { 150, 150, 6 }, { 156, 144, 3.4 }, { -30, 212, 4 }, { 84, 228, 5 }, { 196, 0, 6 }, { -150, -60, 5 }, { 70, -180, 5 }, { -84, 196, 3.6 }, { 100, 8, 3 } } do
  local y = gy(q[1], q[2])
  P(Rk, "Rock", V(q[3] * 1.3, q[3] * 0.8, q[3]), CF(W(q[1], q[2], y + q[3] * 0.2)) * A(rad(R:NextNumber(-14, 14)), rad(R:NextNumber(0, 180)), rad(R:NextNumber(-10, 10))), C(124, 124, 122), M.Slate)
  Pr.tuft(Rk, gp(q[1] + q[3] * 0.7, q[2], q[1]), 1.3)
end
-- ----- hedgerows and lone trees that divide the valley floor into fields -----
local Hd = G("Hedgerows", N)
hedge(Hd, { { 60, 2 }, { 96, -4 }, { 150, -12 }, { 196, -30 } }, 1.3)
hedge(Hd, { { -92, -4 }, { -130, 8 }, { -170, 12 } }, 1.3)
hedge(Hd, { { 64, 96 }, { 66, 70 }, { 58, 50 } }, 1.1)
hedge(Hd, { { 140, 122 }, { 176, 128 }, { 210, 120 } }, 1.3)
for _, q in { { 78, 20, "BigOak", 0.66 }, { -108, -30, "BigOak", 0.75 }, { 176, -18, "Tree", 1.8 }, { 70, 84, "Tree", 1.5 }, { -74, 222, "BigOak", 0.6 }, { 160, 190, "BigOak", 0.7 }, { 96, 200, "Tree", 1.6 }, { -40, 190, "Tree", 1.5 }, { 132, -110, "BigOak", 0.8 }, { -140, -110, "Tree", 1.9 }, { 40, 62, "Tree", 1.2 }, { 44, 96, "Tree", 1.35 }, { 96, 124, "Tree", 1.2 }, { -24, 50, "Tree", 1.1 }, { 24, 50, "Tree", 1.15 }, { -24, 113, "Tree", 1.2 }, { 24, 113, "Tree", 1.05 }, { -24, 189, "Tree", 1.15 }, { 24, 189, "Tree", 1.1 }, { -26, 222, "Tree", 1.2 }, { 28, 222, "Tree", 1.1 } } do
  if clear(q[1], q[2]) then plant(q[3], q[1], q[2], q[4], 1, Hd) end
end
-- ----- meadow flowers in drifts (the hay meadow, the chapel knoll, the bank above the wash steps) -----
local Fl = G("Flowers", N)
for _, q in { { 40, -100, 30, 9 }, { 70, -120, 24, 6 }, { 150, 176, 18, 5 }, { -84, 4, 14, 4 }, { 80, 30, 16, 5 }, { -46, 196, 14, 4 }, { 120, 200, 22, 5 }, { -150, -40, 30, 6 }, { 180, 60, 20, 4 } } do
  for i = 1, q[4] do
    local a, d = R:NextNumber(0, math.pi * 2), q[3] * math.sqrt(R:NextNumber()); local x, z = q[1] + math.cos(a) * d, q[2] + math.sin(a) * d
    if clear(x, z) then plant("Wildflowers", x, z, R:NextNumber(0.9, 1.5), 0.2, Fl) end
  end
end
-- ----- far woods on the south and east hills, for depth behind every view -----
local Fw = G("FarWoods", N)
for _, q in { { -120, -250, 50, 12 }, { 0, -270, 50, 12 }, { 130, -250, 50, 12 }, { 250, -120, 40, 9 }, { 262, 40, 40, 10 }, { 250, 170, 40, 9 }, { -250, -80, 40, 8 }, { 220, 270, 40, 7 } } do
  grove(Fw, q[1], q[2], q[3], q[4], { { "BigPine", 0.9 }, { "BigOak", 0.9 }, { "BigPine", 0.8 } })
end
local c = 0; for _, d in N:GetDescendants() do if d:IsA("BasePart") then c += 1 end end
return "nature: " .. c .. " parts, " .. #Wd:GetChildren() + #Nw:GetChildren() + #Fw:GetChildren() .. " forest trees"
