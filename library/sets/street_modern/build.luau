-- Modern street (Shield Summon s4-s5 "walking home from school", 2026-12-15): a lived-in suburban street, grey
-- afternoon. Road along X (z -7..7), sidewalks z 7..12 / -12..-7, two-storey houses both sides behind garden walls,
-- utility poles + wires, vending machine, road mirror, crosswalk, school-zone paint, apartment blocks as the skyline.
-- Origin O, ground top y = 0. Theo walks the north sidewalk (z 9.5) along +X; side-track lens from the road looks +Z.
local O = Vector3.new(22000, 0, 0)
local old = workspace:FindFirstChild("SetStreet"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetStreet"; root.Parent = workspace
-- @helpers
local asphalt, curbC, paveA, paveB = C(98, 96, 94), C(150, 148, 142), C(168, 162, 152), C(148, 142, 134)
local white, yellow = C(226, 226, 220), C(214, 180, 60)
local LEN = 110

-- ===== road + sidewalks =====
local rd = G("Road")
P(rd, "Ground", V(LEN * 2 + 60, 1, 200), CF(at(0, 0, -0.62)), C(92, 100, 78), M.Grass)
P(rd, "Asphalt", V(LEN * 2, 0.2, 14), CF(at(0, 0, 0)), asphalt, M.Concrete)
for x = -LEN + 3, LEN - 3, 8 do P(rd, "Centre", V(4, 0.04, 0.3), CF(at(x, 0, 0.11)), white, M.SmoothPlastic) end
for _, s in { -1, 1 } do
  P(rd, "EdgeLine", V(LEN * 2, 0.04, 0.25), CF(at(0, s * 6.3, 0.11)), white, M.SmoothPlastic)
  P(rd, "Curb", V(LEN * 2, 0.5, 0.6), CF(at(0, s * 7.3, 0.25)), curbC, M.Concrete)
  P(rd, "Walk", V(LEN * 2, 0.4, 4.8), CF(at(0, s * 10, 0.2)), paveB, M.Concrete)
  for x = -LEN + 1, LEN - 1, 2 do   -- paving slabs with joints
    P(rd, "Slab", V(1.92, 0.05, 4.7), CF(at(x, s * 10, 0.42)), (math.floor(x / 2) % 3 == 0) and paveA or C(160, 154, 145), M.Concrete)
  end
  for x = -LEN + 6, LEN - 6, 14 do P(rd, "Grate", V(1.6, 0.05, 0.8), CF(at(x, s * 6.7, 0.12)), C(40, 40, 42), M.DiamondPlate) end
end
-- crosswalk + "SCHOOL ZONE" paint
for z = -5.5, 5.5, 1.6 do P(rd, "Zebra", V(5, 0.04, 0.9), CF(at(46, z, 0.11)), white, M.SmoothPlastic) end
local zp = P(rd, "ZonePaint", V(10, 0.04, 4), CF(at(18, -3, 0.12)), asphalt, M.Asphalt); zp.Transparency = 1
local zg = Instance.new("SurfaceGui"); zg.Face = Enum.NormalId.Top; zg.PixelsPerStud = 30; zg.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; zg.Parent = zp
label(zg, "SCHOOL ZONE", 0.5, 0.5, 0.95, 0.7, C(230, 200, 80), Enum.Font.GothamBlack)
for _, mx in { -64, -8, 70 } do cyl(rd, "Manhole", 2.2, 0.06, CF(at(mx, 2.5, 0.12)), C(56, 54, 52), M.DiamondPlate) end
task.wait()

-- ===== a house =====
local walls = { C(226, 220, 204), C(200, 204, 206), C(214, 198, 172), C(186, 196, 204), C(222, 210, 190), C(170, 160, 150) }
local roofs = { C(64, 66, 74), C(96, 66, 50), C(70, 80, 92), C(54, 54, 56) }
local function win(parent, cf, w, h, rail)   -- cf at the window centre on the wall face, +Z out
  P(parent, "Frame", V(w + 0.5, h + 0.5, 0.3), cf * CF(0, 0, 0.05), C(70, 70, 72), M.Metal)
  local g = P(parent, "Glass", V(w, h, 0.32), cf * CF(0, 0, 0.08), C(74, 88, 100), M.Glass); g.Reflectance = 0.25
  P(parent, "Mullion", V(0.18, h, 0.36), cf * CF(0, 0, 0.1), C(70, 70, 72), M.Metal)
  P(parent, "Sill", V(w + 0.9, 0.25, 0.7), cf * CF(0, -h / 2 - 0.3, 0.3), C(150, 146, 140), M.Concrete)
  if rnd:NextNumber() < 0.55 then   -- curtain inside, pale
    P(parent, "Curtain", V(w * 0.45, h * 0.95, 0.05), cf * CF(-w * 0.27, 0, -0.1), rnd:NextNumber() < 0.5 and C(220, 214, 196) or C(170, 186, 196), M.Fabric)
  end
  if rail then for k = -1, 1 do P(parent, "Rail", V(w + 0.6, 0.15, 0.15), cf * CF(0, -h / 2 + 0.6 + k * 0.5, 0.6), C(50, 50, 52), M.Metal) end end
end
local function house(cx, side, w, i)
  local h = G("House", root)
  local zf = side * 20                         -- front wall plane
  local yaw = side > 0 and math.pi or 0        -- +Z of the frame points at the road
  local F = CF(at(cx, zf, 0)) * CFrame.Angles(0, yaw, 0)   -- local frame: x along street, +z toward road
  local wc, rc, D = walls[i % #walls + 1], roofs[i % #roofs + 1], 11
  -- body
  P(h, "Plinth", V(w + 0.4, 1, D + 0.4), F * CF(0, 0.5, -D / 2), C(120, 118, 114), M.Concrete)
  P(h, "Body", V(w, 18, D), F * CF(0, 10, -D / 2), wc, M.Plaster)
  P(h, "Band", V(w + 0.3, 0.4, D + 0.3), F * CF(0, 9.6, -D / 2), C(150, 146, 140), M.Concrete)
  -- roof: gable along x (two wedges) or flat with parapet
  if i % 3 ~= 2 then
    for _, s in { -1, 1 } do
      Wd(h, "Roof", V(w + 1.6, 4.2, D / 2 + 1), F * CF(0, 21.1, -D / 2 + s * (D / 4 + 0.5)) * CFrame.Angles(0, s > 0 and 0 or math.pi, 0), rc, M.Slate)
    end
    P(h, "Ridge", V(w + 1.8, 0.4, 0.6), F * CF(0, 23.2, -D / 2), rc, M.Slate)
    P(h, "Gutter", V(w + 1.6, 0.3, 0.4), F * CF(0, 18.9, 1.1), C(90, 90, 92), M.Metal)
  else
    P(h, "Parapet", V(w + 0.4, 1.2, 0.5), F * CF(0, 19.6, 0), wc, M.Plaster)
    P(h, "TankStand", V(3, 2, 3), F * CF(w / 4, 20, -D / 2), C(120, 120, 124), M.Metal)
  end
  P(h, "Downpipe", V(0.3, 19, 0.3), F * CF(w / 2 - 0.4, 9.5, 0.3), C(90, 90, 92), M.Metal)
  -- door + awning + light (warm, small, away from white walls: lamp below the awning, low brightness)
  local dx = (i % 2 == 0) and -w / 4 or w / 4
  P(h, "Door", V(3, 6.6, 0.3), F * CF(dx, 3.8, 0.1), (i % 2 == 0) and C(96, 70, 52) or C(60, 66, 74), M.Wood)
  P(h, "Handle", V(0.2, 0.9, 0.2), F * CF(dx + 1.1, 3.8, 0.35), C(190, 180, 160), M.Metal)
  P(h, "Step", V(4, 0.5, 1.4), F * CF(dx, 0.75, 0.7), C(150, 146, 140), M.Concrete)
  P(h, "Awning", V(4.4, 0.3, 1.8), F * CF(dx, 7.6, 0.9), C(90, 92, 96), M.Metal)
  -- windows: ground floor beside the door, two upstairs (one with a little balcony)
  win(h, F * CF(-dx, 4.6, 0.02), 3.6, 3)
  win(h, F * CF(-w / 4, 13.4, 0.02), 3.2, 3, false)
  win(h, F * CF(w / 4, 13.4, 0.02), 3.2, 3, i % 2 == 1)
  -- AC unit on the side + pipes
  P(h, "AC", V(2.4, 1.6, 0.9), F * CF(-w / 2 + 1.5, 11, 0.5), C(222, 222, 218), M.SmoothPlastic)
  P(h, "ACGrille", V(1.4, 1.2, 0.05), F * CF(-w / 2 + 1.2, 11, 0.97), C(90, 90, 92), M.DiamondPlate)
  -- garden wall with a gate gap, nameplate, mailbox, intercom; yard path + plants
  local gw = 6.5      -- yard depth (front wall plane to garden wall)
  for _, seg in { { -w / 2, dx - 2 }, { dx + 2, w / 2 } } do
    local a, b = seg[1], seg[2]
    if b - a > 0.2 then
      P(h, "GardenWall", V(b - a, 3, 0.7), F * CF((a + b) / 2, 1.5, gw), C(176, 170, 160), M.Concrete)
      P(h, "WallCap", V(b - a + 0.1, 0.25, 0.9), F * CF((a + b) / 2, 3.1, gw), C(140, 136, 130), M.Concrete)
    end
  end
  for _, s in { -1, 1 } do P(h, "SideWall", V(0.7, 3, gw), F * CF(s * w / 2, 1.5, gw / 2), C(176, 170, 160), M.Concrete) end
  P(h, "Mailbox", V(1.1, 1.3, 0.6), F * CF(dx + 2.8, 2.2, gw + 0.6), C(170, 40, 36), M.Metal)
  P(h, "Intercom", V(0.5, 0.8, 0.2), F * CF(dx - 2.6, 2.2, gw + 0.45), C(60, 60, 62), M.SmoothPlastic)
  sign(h, ({ "SATO", "MORI", "KANE", "ITO", "ARAI", "OKA" })[i % 6 + 1], V(1.6, 0.6, 0.1), F * CF(dx - 2.6, 1.3, gw + 0.4), C(214, 204, 180), C(50, 44, 40), Enum.NormalId.Back)
  P(h, "Path", V(3, 0.1, gw), F * CF(dx, 0.05, gw / 2), C(150, 140, 126), M.Slate)
  for k = 1, 2 do
    local px = (k == 1) and -dx * 1.4 or dx - 3.3
    cyl(h, "Pot", 1.2, 1.1, F * CF(px, 0.55, gw - 1.2), C(150, 86, 60), M.Slate)
    ball(h, "Shrub", 1.9, F * CF(px, 1.7, gw - 1.2), C(70, 104, 60), M.Grass)
  end
  if i % 2 == 0 then   -- bicycle in the yard
    local b = G("Bike", h)
    for _, o in { -1, 1 } do P(b, "Wheel", V(0.2, 2.1, 2.1), F * CF(-dx * 0.6 + o * 1.3, 1.05, gw - 2.4) * CFrame.Angles(0, math.pi / 2, 0), C(30, 30, 32), M.Rubber, Enum.PartType.Cylinder) end
    P(b, "Frame", V(2.6, 0.2, 0.2), F * CF(-dx * 0.6, 1.6, gw - 2.4), C(170, 50, 50), M.Metal)
    P(b, "Seat", V(0.7, 0.2, 0.35), F * CF(-dx * 0.6 - 0.6, 2.2, gw - 2.4), C(30, 30, 32), M.Leather)
    P(b, "Bars", V(0.2, 0.2, 1.4), F * CF(-dx * 0.6 + 1.1, 2.4, gw - 2.4), C(60, 60, 62), M.Metal)
  end
  -- yard ground
  P(h, "Yard", V(w, 0.1, gw), F * CF(0, 0.02, gw / 2), C(120, 128, 96), M.Grass)
  return h
end
local i = 0
for _, side in { 1, -1 } do
  local x = -LEN + 10
  while x < LEN - 10 do
    local w = rnd:NextInteger(12, 16)
    house(x + w / 2, side, w, i); i += 1; x += w + rnd:NextInteger(2, 4)
    if i % 4 == 0 then task.wait() end
  end
end
-- the gap between house walls and the sidewalk (z 12..13.5) is a narrow planted strip
for _, s in { -1, 1 } do P(root, "Strip", V(LEN * 2, 0.15, 1.5), CF(at(0, s * 12.75, 0.05)), C(110, 104, 92), M.Ground) end

-- ===== street furniture =====
local fu = G("Furniture")
local function pole(x, s)
  local p = G("UtilityPole", fu)
  cyl(p, "Pole", 0.9, 30, CF(at(x, s * 12.2, 15)), C(150, 146, 136), M.Concrete)
  for k, y in { 27.5, 25.5 } do P(p, "Arm", V(0.4, 0.4, 5 - k), CF(at(x, s * 12.2, y)), C(80, 80, 82), M.Metal) end
  cyl(p, "Transformer", 1.6, 2.4, CF(at(x + 1.2, s * 12.2, 22)), C(120, 124, 120), M.Metal)
  P(p, "Tag", V(0.05, 1.4, 0.6), CF(at(x, s * 12.2 - s * 0.48, 6)) * CFrame.Angles(0, math.pi / 2, 0), C(214, 200, 60), M.SmoothPlastic)
  return p
end
local poles = {}
for x = -LEN + 14, LEN - 10, 26 do table.insert(poles, pole(x, -1)); table.insert(poles, pole(x + 13, 1)) end
-- wires between poles on each side (sagging = two segments)
for _, s in { -1, 1 } do
  local xs = {}
  for x = (s < 0) and (-LEN + 14) or (-LEN + 27), LEN - 10, 26 do table.insert(xs, x) end
  for k = 1, #xs - 1 do for _, y in { 27.5, 25.5 } do
    local a, b = at(xs[k], s * 12.2, y), at(xs[k + 1], s * 12.2, y)
    local mid = (a + b) / 2 - V(0, 0.9, 0)
    for _, pr in { { a, mid }, { mid, b } } do
      local d = (pr[2] - pr[1]).Magnitude
      local w = P(fu, "Wire", V(0.08, 0.08, d), CFrame.lookAt((pr[1] + pr[2]) / 2, pr[2]), C(30, 30, 30), M.SmoothPlastic); w.CastShadow = false
    end
  end end
end
-- street lamps (off in the afternoon), road mirror, vending machine, bins, sign
for x = -LEN + 26, LEN - 10, 40 do
  cyl(fu, "LampPole", 0.4, 12, CF(at(x, 8.2, 6)), C(110, 112, 114), M.Metal)
  P(fu, "LampArm", V(0.3, 0.3, 2.6), CF(at(x, 6.9, 11.8)), C(110, 112, 114), M.Metal)
  P(fu, "LampHead", V(0.9, 0.4, 1.6), CF(at(x, 5.8, 11.6)), C(200, 200, 196), M.SmoothPlastic)
end
local mir = G("RoadMirror", fu)
cyl(mir, "Pole", 0.35, 9, CF(at(44, 8, 4.5)), C(220, 110, 40), M.Metal)
cyl(mir, "Ring", 2.6, 0.3, CF(at(44, 7.6, 9.4)) * CFrame.Angles(math.rad(90), 0, 0), C(220, 110, 40), M.Metal)
local mg = P(mir, "Glass", V(0.12, 2.2, 2.2), CF(at(44, 7.4, 9.4)) * CFrame.Angles(0, math.pi / 2, 0), C(170, 180, 186), M.Glass, Enum.PartType.Cylinder); mg.Reflectance = 0.5
local vm = G("VendingMachine", fu)
P(vm, "Body", V(3.2, 6.2, 2.4), CF(at(-36, 11.4, 3.1)), C(40, 110, 170), M.SmoothPlastic)
P(vm, "Display", V(2.6, 2.6, 0.1), CF(at(-36, 10.15, 4.3)), C(28, 32, 38), M.Glass)   -- dark glass, cans behind it
for r = 0, 2 do for c = -1, 1 do P(vm, "Can", V(0.5, 0.7, 0.05), CF(at(-36 + c * 0.8, 10.09, 3.45 + r * 0.85)), ({ C(200, 60, 50), C(60, 140, 200), C(230, 210, 90) })[(r + c + 2) % 3 + 1], M.SmoothPlastic) end end
for c = -1, 1 do P(vm, "Button", V(0.3, 0.15, 0.05), CF(at(-36 + c * 0.8, 10.09, 3.0)), C(220, 220, 214), M.Neon) end
P(vm, "Slot", V(2, 0.6, 0.1), CF(at(-36, 10.15, 0.9)), C(20, 20, 22), M.SmoothPlastic)
for k, col in { C(70, 120, 70), C(60, 80, 140) } do P(fu, "Bin", V(1.6, 2.4, 1.4), CF(at(-33.5 + k * 1.8, 10.8, 1.2)), col, M.SmoothPlastic) end
local sp = G("ZoneSign", fu)
cyl(sp, "Pole", 0.3, 7, CF(at(8, -12.2, 3.5)), C(150, 150, 152), M.Metal)
sign(sp, "SCHOOL ROUTE", V(2.8, 1.4, 0.15), CF(at(8, -12.2, 6.6)), C(240, 240, 236), C(30, 60, 140))
-- trees in sidewalk pits
for x = -LEN + 20, LEN - 10, 32 do for _, s in { -1, 1 } do
  local tx = x + (s > 0 and 9 or 0)
  P(fu, "TreePit", V(2.6, 0.1, 2.6), CF(at(tx, s * 8.9, 0.43)), C(70, 60, 50), M.Ground)
  cyl(fu, "Trunk", 0.7, 8, CF(at(tx, s * 8.9, 4.4)), C(92, 74, 58), M.Wood)
  for k = 1, 4 do ball(fu, "Leaves", rnd:NextNumber(3.6, 4.6), CF(at(tx + rnd:NextNumber(-1.4, 1.4), s * 8.9 + rnd:NextNumber(-1.2, 1.2), 9 + rnd:NextNumber(-0.6, 1.4))), C(86 + rnd:NextInteger(-10, 10), 118, 70), M.Grass) end
end end
-- a parked car and a kei van (simple, chunky)
local function car(x, s, col, tall)
  local c = G("Car", fu); local z = s * 5
  P(c, "Body", V(8, 1.8, 3.6), CF(at(x, z, 1.5)), col, M.SmoothPlastic)
  P(c, "Cabin", V(tall and 7 or 4.6, tall and 2.6 or 1.8, 3.4), CF(at(x - (tall and 0.4 or 0.4), z, tall and 3.7 or 3.3)), col, M.SmoothPlastic)
  local g = P(c, "Windows", V(tall and 7.1 or 4.7, tall and 1.6 or 1.2, 3.5), CF(at(x - 0.4, z, tall and 4.1 or 3.4)), C(50, 60, 70), M.Glass); g.Reflectance = 0.3
  for _, wx in { -2.8, 2.8 } do for _, wz in { -1.7, 1.7 } do
    P(c, "Wheel", V(0.6, 1.6, 1.6), CF(at(x + wx, z + wz, 0.8)) * CFrame.Angles(0, math.pi / 2, 0), C(26, 26, 28), M.Rubber, Enum.PartType.Cylinder)
  end end
  for _, wz in { -1.2, 1.2 } do P(c, "Lamp", V(0.1, 0.4, 0.8), CF(at(x + 4.02, z + wz, 1.9)), C(230, 226, 210), M.SmoothPlastic) end
end
car(-58, -1, C(200, 200, 204), false); car(28, -1, C(150, 40, 40), true); car(84, 1, C(70, 90, 120), false)
task.wait()

-- ===== skyline: apartment blocks behind the houses, both sides =====
local sk = G("Skyline")
for _, s in { -1, 1 } do
  local x = -LEN - 20
  while x < LEN + 20 do
    local w, hgt = rnd:NextInteger(18, 30), rnd:NextInteger(26, 52)
    local z = s * rnd:NextInteger(50, 64)
    local b = P(sk, "Block", V(w, hgt, 14), CF(at(x + w / 2, z, hgt / 2)), C(176 + rnd:NextInteger(-20, 14), 174 + rnd:NextInteger(-16, 10), 170), M.Concrete)
    for y = 4, hgt - 3, 4 do   -- balconies: a band and a dark window line on the face toward the street
      P(sk, "Balcony", V(w + 0.2, 0.4, 1.2), CF(at(x + w / 2, z - s * 7.4, y)), C(204, 200, 194), M.Concrete)
      P(sk, "WinLine", V(w - 2, 1.6, 0.2), CF(at(x + w / 2, z - s * 7.05, y + 1.4)), C(70, 80, 92), M.SmoothPlastic)
    end
    x += w + rnd:NextInteger(2, 8)
  end
end
-- close both ends of the street: apartment blocks across the T-junctions, so no shot sees empty horizon
for _, e in { -1, 1 } do
  local x0 = e * (LEN + 14)
  P(rd, "JunctionRoad", V(14, 0.2, 80), CF(at(x0 - e * 2, 0, 0)), asphalt, M.Concrete)
  for k = -2, 2 do
    local hgt = rnd:NextInteger(30, 48)
    local b = P(sk, "EndBlock", V(14, hgt, 16), CF(at(x0 + e * 14, k * 17, hgt / 2)), C(184, 180, 172), M.Concrete)
    for y = 4, hgt - 3, 4 do P(sk, "EndBal", V(1.2, 0.4, 16.2), CF(at(x0 + e * 6.4, k * 17, y)), C(206, 202, 196), M.Concrete)
      P(sk, "EndWin", V(0.2, 1.6, 13), CF(at(x0 + e * 6.95, k * 17, y + 1.4)), C(70, 80, 92), M.SmoothPlastic) end
  end
end
return "SetStreet built: " .. #root:GetDescendants() .. " instances"
