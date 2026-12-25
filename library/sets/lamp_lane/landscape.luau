-- Lamp Lane landscape (Streetlight v2, 2026-12-24). Run LAST (after terrain.luau and build.luau): everything here is
-- seated on the land by raycast. Pine forest on the west ridge and the north knoll, scattered trees on the east
-- meadow, an oak or garden tree in every gap between houses, hedges on the lot lines, wildflowers on the verges,
-- the big oak on the green, and the old town across the stream: lit houses climbing its hill, far lamps, the clock tower.
local O = Vector3.new(52000, 2, 0)
local set = workspace:FindFirstChild("SetLampLane"); assert(set, "run build.luau first")
for _, n in { "Land", "Beyond", "ClockTower" } do local o = set:FindFirstChild(n); if o then o:Destroy() end end
local root = set
-- @helpers
local A = CFrame.Angles
local kit = game.ServerStorage.SetKit
local land = G("Land")
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = { workspace.Terrain }
local function ground(x, z)
  local r = workspace:Raycast(O + V(x, 500, z), V(0, -800, 0), rp)
  if r and r.Material ~= Enum.Material.Water then return r.Position.Y - O.Y, r.Material end
end
local function plant(name, x, z, scale, sink, parent)
  local gy = ground(x, z); if not gy then return end
  local m = kit[name]:Clone()
  m:ScaleTo(scale)
  m:PivotTo(CF(O + V(x, gy, z)) * A(0, rad(rnd:NextInteger(0, 359)), 0))
  local cf, size = m:GetBoundingBox()
  m:PivotTo(m:GetPivot() + V(0, (O.Y + gy - (sink or 0.6)) - (cf.Position.Y - size.Y / 2), 0))
  for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true; d.CanCollide = false end end
  m.Parent = parent or land
  return m, gy
end
-- pine forest: the west ridge (close, steep) and the knoll behind the works
local pines = G("Pines", land)
local np = 0
for i = 1, 400 do
  if np >= 150 then break end
  local x, z = rnd:NextNumber(-250, -50), rnd:NextNumber(-150, 430)
  local gy = ground(x, z)
  if gy and gy > 5 then plant("BigPine", x, z, rnd:NextNumber(0.55, 1.05), 1.5, pines); np += 1 end
  if i % 25 == 0 then task.wait() end
end
for i = 1, 200 do
  local x, z = rnd:NextNumber(-90, 130), rnd:NextNumber(252, 420)
  local gy = ground(x, z)
  if gy and gy > 3 and i <= 60 then plant("BigPine", x, z, rnd:NextNumber(0.6, 1.1), 1.5, pines) end
end
task.wait()
-- the east meadow: loose clumps of oaks and small trees, further out
local trees = G("Trees", land)
for i = 1, 46 do
  local x, z = rnd:NextNumber(70, 260), rnd:NextNumber(-120, 420)
  plant((i % 3 == 0) and "BigOak" or "Tree", x, z, (i % 3 == 0) and rnd:NextNumber(0.5, 0.8) or rnd:NextNumber(1.2, 2.0), 1, trees)
end
task.wait()
-- a tree in every gap between houses (left gaps at z 38, 74, 110, 146; right at 18, 54, 90, 126, 162), behind the garden wall
for i = 0, 4 do
  if i < 4 then
    plant((i % 2 == 0) and "BigOak" or "Tree", -36 + rnd:NextNumber(-3, 3), 38 + i * 36, (i % 2 == 0) and 0.5 or 1.7, 1, trees)
  end
  plant((i % 2 == 1) and "BigOak" or "Tree", 37 + rnd:NextNumber(-3, 3), 18 + i * 36, (i % 2 == 1) and 0.46 or 1.6, 1, trees)
end
plant("BigOak", -15, 203, 0.78, 1.2, trees).Name = "GreenOak"      -- the big oak on the green by the works
plant("BigOak", 52, 222, 0.6, 1, trees); plant("Tree", 44, 196, 1.5, 0.6, trees)
plant("BigOak", -40, -6, 0.55, 1, trees); plant("BigOak", 34, -4, 0.5, 1, trees)   -- by the bridge
task.wait()
-- hedges on the lot lines, bushes at wall ends and house corners, wildflowers on the verges and the stream banks
local green = G("Green", land)
for i = 0, 4 do
  for _, sd in { { -1, 20 + i * 36 }, { 1, 36 + i * 36 } } do
    local s, zc = sd[1], sd[2]
    for k = 0, 5 do plant("Bush", s * (15 + k * 4.6), zc + 18 + rnd:NextNumber(-0.6, 0.6), rnd:NextNumber(1.2, 1.6), 0.5, green) end
    plant("Bush", s * 26.4, zc + s * 6.4, 1.0, 0.4, green)
    plant("Bush", s * 14.6, zc - s * 15, 1.3, 0.4, green)
    plant("Wildflowers", s * 10.3, zc + s * 12, 0.5, 0.1, green)
  end
end
for k = 0, 9 do
  plant("Wildflowers", rnd:NextNumber(-80, 80), ({ -8, -36 })[k % 2 + 1] + rnd:NextNumber(-2, 2), 0.8, 0.1, green)
  plant("Bush", rnd:NextNumber(-90, 90), ({ -9, -35 })[k % 2 + 1], rnd:NextNumber(1, 1.8), 0.5, green)
end
for k = 0, 7 do plant("Wildflowers", 30 + math.cos(k) * 19, 206 + math.sin(k) * 19, 0.7, 0.1, green) end
task.wait()

-- ===== the old town across the stream: houses climbing the hill, far lamps, the clock tower =====
local far = G("Beyond")
local slate, iron = C(52, 56, 66), C(30, 30, 34)
local warmPane, dimPane = C(214, 132, 52), C(120, 76, 40)
local cols = { C(124, 62, 48), C(176, 150, 110), C(134, 74, 54), C(160, 150, 130), C(140, 84, 60), C(150, 140, 122) }
local function farHouse(x, z, w, h, d, col, yaw)
  local gy = ground(x, z); if not gy then return end
  local b = CF(O + V(x, gy - 1, z)) * A(0, rad(yaw or 0), 0)
  P(far, "FarHouse", V(w, h + 2, d), b * CF(0, h / 2, 0), col, M.Brick)
  P(far, "FarRoofA", V(w + 1.4, 0.6, d * 0.72), b * CF(0, h + 2.9, -d * 0.27) * A(rad(40), 0, 0), slate, M.Slate)
  P(far, "FarRoofB", V(w + 1.4, 0.6, d * 0.72), b * CF(0, h + 2.9, d * 0.27) * A(rad(-40), 0, 0), slate, M.Slate)
  P(far, "FarGable", V(w - 0.4, 3.4, d * 0.5), b * CF(0, h + 2.4, 0), col, M.Brick)
  P(far, "FarChimney", V(2, 6, 2), b * CF(w * 0.3, h + 5, 0), C(92, 60, 50), M.Brick)
  for k = 1, 3 do
    local wx, wy = -w / 2 + (k * 3.1) % (w - 2) + 1, 4 + (k % 2) * 7
    for _, e in { -1, 1 } do
      local pz = litPane(far, V(1.8, 2.4, 0.15), b * CF(wx, wy, e * (d / 2 + 0.06)), (k % 3 == 0) and dimPane or warmPane); pz.Name = "FarPane"
    end
  end
end
for row = 0, 5 do
  for k = -5, 5 do
    local x = 60 + k * 30 + (row % 2) * 14 + rnd:NextNumber(-5, 5)
    local z = -150 - row * 30 + rnd:NextNumber(-6, 6)
    if math.abs(x) > 16 or z < -160 then farHouse(x, z, 13 + rnd:NextInteger(0, 4), 14 + rnd:NextInteger(0, 8), 12, cols[(k + row + 20) % #cols + 1], rnd:NextInteger(-12, 12)) end
  end
  task.wait()
end
for _, sd in { -1, 1 } do      -- the old town's street by the bakery: a short row each side of the square
  for k = 0, 3 do farHouse(sd * (56 + k * 20), -72 - (k % 2) * 6, 15, 18 + (k % 3) * 3, 14, cols[(k + sd + 3) % #cols + 1], 0) end
end
farHouse(-22, -70, 18, 20, 16, cols[2], 0)       -- opposite the bakery
for i = 1, 26 do      -- far streetlights on the hill: a neon bead on a thin post, a real light on every third
  local x, z = rnd:NextNumber(-140, 260), rnd:NextNumber(-330, -110)
  local gy = ground(x, z)
  if gy and (math.abs(x) > 20 or z < -110) then
    cyl(far, "FarPost", 0.4, 12, CF(O + V(x, gy + 6, z)), iron, M.Metal)
    local g = ball(far, "FarGlow", 1.3, CF(O + V(x, gy + 12.4, z)), C(255, 196, 110), M.Neon); g.CastShadow = false
    if i % 3 == 0 then light(g, C(255, 190, 112), 1.0, 22) end
  end
end
-- far lamps along the lane's continuation into the old town
for k = 0, 3 do
  for _, sd in { -1, 1 } do
    local z = -52 - k * 24
    cyl(far, "FarPost", 0.4, 12, CF(at(sd * 10.2, z, 6)), iron, M.Metal)
    local g = ball(far, "FarGlow", 1.2, CF(at(sd * 10.2, z, 12.4)), C(255, 196, 110), M.Neon); g.CastShadow = false
    if k % 2 == 0 and not (sd == 1 and k == 0) then light(g, C(255, 190, 112), 1.0, 22) end
  end
end
-- the clock tower on the old town's hill, in line with the lane so it stands over the bridge in the long wide
local ct = G("ClockTower")
local tx, tz = 46, -252
local ty = (ground(tx, tz) or 40) - 4
local stone = C(150, 144, 132)
P(ct, "Shaft", V(14, 70, 14), CF(at(tx, tz, ty + 35)), C(120, 112, 104), M.Cobblestone)
P(ct, "Band", V(15.5, 2, 15.5), CF(at(tx, tz, ty + 50)), stone, M.Slate)
P(ct, "Belfry", V(16, 14, 16), CF(at(tx, tz, ty + 77)), C(132, 124, 114), M.Cobblestone)
P(ct, "Spire1", V(13, 8, 13), CF(at(tx, tz, ty + 88)), slate, M.Slate)
P(ct, "Spire2", V(8, 9, 8), CF(at(tx, tz, ty + 96)), slate, M.Slate)
P(ct, "Spire3", V(3.5, 10, 3.5), CF(at(tx, tz, ty + 105)), slate, M.Slate)
local face = cyl(ct, "ClockFace", 11, 0.4, CF(at(tx, tz + 8.2, ty + 77)) * A(rad(90), 0, 0), C(244, 224, 170), M.Neon); face.CastShadow = false
light(face, C(255, 220, 150), 0.6, 30)
P(ct, "HourHand", V(0.5, 3.4, 0.2), CF(at(tx, tz + 8.5, ty + 77)) * A(0, 0, rad(-60)) * CF(0, 1.5, 0), C(30, 30, 34), M.Metal)
P(ct, "MinuteHand", V(0.35, 4.8, 0.2), CF(at(tx, tz + 8.55, ty + 77)) * A(0, 0, rad(40)) * CF(0, 2.2, 0), C(30, 30, 34), M.Metal)
for k = 0, 11 do P(ct, "Tick", V(0.4, 1.0, 0.15), CF(at(tx, tz + 8.45, ty + 77)) * A(0, 0, rad(k * 30)) * CF(0, 4.7, 0), C(30, 30, 34), M.Metal) end
-- the moon, over the ridge
local moon = ball(far, "Moon", 46, CF(at(-260, 420, 330)), C(226, 232, 250), M.Neon); moon.CastShadow = false

local n = 0; for _, r in { land, far, ct } do n += #r:GetDescendants() end
return "landscape planted: " .. n .. " instances, pines " .. #pines:GetChildren() .. ", trees " .. #trees:GetChildren()
