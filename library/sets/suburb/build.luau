-- Eyes Down (2026-12-19): the suburb, a whole too-perfect American neighbourhood on a sunny morning.
-- Main road along X (z -8..8), curbs z +-8.3, grass parkway z 8.6..11, sidewalks z 11..15, lawns, house fronts z +-30,
-- backyard privacy fences z +-56, a back row of rooftops, hills far away. Side street x -62..-46 (corner market on its
-- NE corner), west T-junction x -166..-150, school cross street x 100..116, school front x 140 facing -X, gym wing
-- x 140..190 z 64..110, "behind the gym" pad x 190..212. Eli lives on the north side at x -100 and walks the NORTH
-- sidewalk (z ~12.5) toward the school (+X), i.e. toward the sun (mood: lat 10, clock 8 => sun from +X, slightly -Z).
-- Origin O, ground top y = 0.3, sidewalk top 0.56. No Asphalt/Pavement: this place overrides them (Gravel MV, Flagstone MV). Attributes on the model give every story spot (see the end).
local O = Vector3.new(32000, 0, 0)
local old = workspace:FindFirstChild("SetSuburb"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetSuburb"; root.Parent = workspace
-- @helpers
local GRASS, GRASS2 = C(104, 150, 74), C(94, 140, 66)
local ASPH, CURB, WALK, JOINT = C(62, 64, 68), C(172, 170, 164), C(178, 174, 166), C(150, 146, 140)   -- toned: full sun clipped the first ones
local TRIM, LINEW, LINEY = C(246, 242, 232), C(236, 234, 226), C(232, 196, 70)
local SID = { C(150, 186, 214), C(232, 214, 170), C(196, 214, 186), C(236, 226, 206), C(214, 176, 156), C(180, 196, 214),
  C(244, 236, 216), C(176, 192, 164), C(226, 200, 200), C(210, 206, 196) }
local ROOF = { C(70, 72, 80), C(96, 74, 62), C(84, 92, 104), C(60, 62, 66), C(120, 92, 72) }
local DOORS = { C(170, 40, 46), C(40, 70, 120), C(60, 96, 70), C(30, 30, 34), C(196, 150, 60), C(120, 70, 50) }
local SHUT = { C(40, 60, 90), C(30, 30, 34), C(70, 100, 70), C(120, 50, 50), false }
local FLOW = { C(220, 70, 80), C(250, 200, 70), C(240, 140, 180), C(250, 250, 240), C(160, 110, 220) }
local XA, XB, S0, S1 = -150, 100, -62, -46
local function spot(name, x, z, y) root:SetAttribute(name, at(x, z, y or 0.56)) end
local function tree(parent, cf, s)   -- chunky round-canopy tree, s = scale (1 = ~18 studs tall)
  local t = G("Tree", parent)
  cyl(t, "Trunk", 1.1 * s, 9 * s, cf * CF(0, 4.5 * s, 0), C(96, 74, 56), M.Wood)
  local g0 = C(78 + rnd:NextInteger(-8, 8), 128 + rnd:NextInteger(-10, 10), 62)
  for k = 1, 6 do
    local a = k * 1.05
    ball(t, "Leaves", rnd:NextNumber(5.5, 7.5) * s, cf * CF(math.cos(a) * 2.6 * s, (11 + rnd:NextNumber(-1, 2.2)) * s, math.sin(a) * 2.6 * s), g0:Lerp(C(120, 160, 80), rnd:NextNumber(0, 0.35)), M.Grass)
  end
  ball(t, "Top", 6.5 * s, cf * CF(0, 14 * s, 0), g0, M.Grass)
  return t
end
local function bush(parent, cf, d, col) return ball(parent, "Bush", d, cf, col or C(70, 112, 58), M.Grass) end

-- ===================== ground, roads, sidewalks =====================
local gnd = G("Ground")
P(gnd, "Grass", V(1000, 1, 760), CF(at(-20, 0, -0.2)), GRASS, M.Grass)
local function road(name, x0, x1, z0, z1) return P(gnd, name, V(x1 - x0, 0.2, z1 - z0), CF(at((x0 + x1) / 2, (z0 + z1) / 2, 0.26)), ASPH, M.Concrete) end
road("MainRoad", XA, XB, -8.3, 8.3)
road("WestCross", -166, XA, -200, 200); road("SchoolCross", XB, 116, -200, 200)
road("SideN", S0, S1, 8.3, 230); road("SideS", S0, S1, -230, -8.3)
for _, seg in { { XA, S0 }, { S1, XB } } do
  for _, zz in { -0.25, 0.25 } do P(gnd, "YellowLine", V(seg[2] - seg[1] - 4, 0.03, 0.22), CF(at((seg[1] + seg[2]) / 2, zz, 0.37)), LINEY, M.SmoothPlastic) end
  for _, s in { -1, 1 } do P(gnd, "ParkLine", V(seg[2] - seg[1] - 4, 0.03, 0.2), CF(at((seg[1] + seg[2]) / 2, s * 5.2, 0.37)), LINEW, M.SmoothPlastic) end
end
-- curbs + sidewalks with slab joints, both sides, cut at the side street
local function walkStrip(x0, x1, z)
  P(gnd, "Curb", V(x1 - x0, 0.5, 0.6), CF(at((x0 + x1) / 2, z > 0 and 8.6 or -8.6, 0.37)), CURB, M.Concrete)
  P(gnd, "Sidewalk", V(x1 - x0, 0.3, 4), CF(at((x0 + x1) / 2, z, 0.41)), WALK, M.Concrete)
  for x = x0 + 4, x1 - 1, 4 do P(gnd, "Joint", V(0.12, 0.03, 4), CF(at(x, z, 0.57)), JOINT, M.Concrete) end
end
for _, z in { -13, 13 } do walkStrip(XA, S0, z); walkStrip(S1, XB, z) end
-- side-street sidewalks (x -66 / -42) and curbs
for _, sx in { -66, -42 } do for _, zs in { { 15, 220 }, { -220, -15 } } do
  P(gnd, "SideWalkN", V(4, 0.3, zs[2] - zs[1]), CF(at(sx, (zs[1] + zs[2]) / 2, 0.41)), WALK, M.Concrete)
  P(gnd, "SideCurb", V(0.6, 0.5, zs[2] - zs[1]), CF(at(sx + (sx < -54 and 3.7 or -3.7), (zs[1] + zs[2]) / 2, 0.37)), CURB, M.Concrete)
end end
-- crosswalks: side street (both mouths) and the school crosswalk at x 90
for _, cz in { -10.5, 10.5 } do for x = S0 + 1, S1 - 1, 1.8 do P(gnd, "Zebra", V(1, 0.03, 4), CF(at(x, cz, 0.37)), LINEW, M.SmoothPlastic) end end
for z = -7.2, 7.2, 1.8 do P(gnd, "Zebra", V(6, 0.03, 1), CF(at(90, z, 0.37)), LINEW, M.SmoothPlastic) end
for _, s in { -1, 1 } do
  local zp = P(gnd, "SchoolPaint", V(5, 0.03, 6), CF(at(72, s * 2.8, 0.375)), ASPH, M.Concrete); zp.Transparency = 1
  local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Top; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 30; g.Parent = zp
  local t = label(g, "SCHOOL", 0.5, 0.5, 0.95, 0.9, LINEW, Enum.Font.GothamBlack); t.Rotation = s > 0 and 90 or -90
end
P(gnd, "StopBar", V(0.6, 0.03, 7.6), CF(at(84, -4.1, 0.37)), LINEW, M.SmoothPlastic)
for x = 101, 115, 1.8 do P(gnd, "Zebra", V(1, 0.03, 4), CF(at(x, 13, 0.37)), LINEW, M.SmoothPlastic) end   -- Eli's crossing to the school
P(gnd, "StopBar", V(0.6, 0.03, 7.6), CF(at(96, 4.1, 0.37)), LINEW, M.SmoothPlastic)
-- driveway aprons / walks will cross the parkway per lot; manholes + drains on the road
for _, mx in { -120, -20, 40 } do cyl(gnd, "Manhole", 2.4, 0.06, CF(at(mx, -2.5, 0.37)), C(60, 60, 62), M.DiamondPlate) end
for x = XA + 10, XB - 6, 34 do for _, s in { -1, 1 } do P(gnd, "Drain", V(2, 0.05, 0.7), CF(at(x, s * 7.7, 0.37)), C(40, 40, 42), M.DiamondPlate) end end
task.wait()

-- ===================== houses =====================
local function win(h, F, x, y, w, ht, shut, flowers)
  P(h, "WinTrim", V(w + 0.6, ht + 0.6, 0.26), F * CF(x, y, 0.12), TRIM, M.Wood)
  local g = P(h, "WinGlass", V(w, ht, 0.3), F * CF(x, y, 0.16), C(92, 116, 136), M.Glass); g.Reflectance = 0.25; g.CastShadow = false
  P(h, "WinBar", V(w, 0.16, 0.36), F * CF(x, y, 0.18), TRIM, M.Wood)
  P(h, "WinBarV", V(0.16, ht, 0.36), F * CF(x, y, 0.18), TRIM, M.Wood)
  P(h, "Curtain", V(w * 0.38, ht * 0.9, 0.06), F * CF(x - w * 0.3, y, 0.02), C(236, 226, 200), M.Fabric)
  P(h, "Sill", V(w + 1, 0.25, 0.6), F * CF(x, y - ht / 2 - 0.35, 0.32), TRIM, M.Wood)
  if shut then for _, s in { -1, 1 } do P(h, "Shutter", V(1.1, ht + 0.3, 0.2), F * CF(x + s * (w / 2 + 0.95), y, 0.16), shut, M.Wood) end end
  if flowers then
    P(h, "FlowerBox", V(w + 0.4, 0.7, 0.8), F * CF(x, y - ht / 2 - 0.95, 0.6), C(150, 96, 64), M.Wood)
    for k = -2, 2 do ball(h, "Flower", 0.6, F * CF(x + k * w / 5.2, y - ht / 2 - 0.45, 0.6), FLOW[(k + 3) % #FLOW + 1], M.Fabric) end
  end
end
local function railing(h, F, x0, x1, z, y)
  P(h, "RailTop", V(x1 - x0, 0.25, 0.3), F * CF((x0 + x1) / 2, y + 2.6, z), TRIM, M.Wood)
  P(h, "RailBot", V(x1 - x0, 0.2, 0.25), F * CF((x0 + x1) / 2, y + 0.35, z), TRIM, M.Wood)
  for x = x0 + 0.35, x1 - 0.2, 0.7 do P(h, "Baluster", V(0.18, 2.3, 0.18), F * CF(x, y + 1.45, z), TRIM, M.Wood) end
end
local function bike(parent, cf, col)
  local b = G("Bike", parent)
  for _, o in { -1.3, 1.3 } do P(b, "Wheel", V(0.2, 2.1, 2.1), cf * CF(o, 1.05, 0) * CFrame.Angles(0, math.pi / 2, 0), C(30, 30, 32), M.Rubber, Enum.PartType.Cylinder) end
  P(b, "Frame", V(2.6, 0.2, 0.2), cf * CF(0, 1.6, 0), col, M.Metal)
  P(b, "Down", V(0.2, 1.2, 0.2), cf * CF(-0.4, 1.1, 0) * CFrame.Angles(0, 0, math.rad(30)), col, M.Metal)
  P(b, "Seat", V(0.8, 0.22, 0.4), cf * CF(-0.6, 2.25, 0), C(30, 30, 32), M.Leather)
  P(b, "Bars", V(0.2, 0.2, 1.5), cf * CF(1.1, 2.45, 0), C(60, 60, 62), M.Metal)
  return b
end

-- one lot. F: frame at the middle of the house's front wall, ground level, local +Z toward the street,
-- 15 studs of lawn in front (to the back of the sidewalk). w = house width, lotW = lot width.
local function house(F, w, lotW, i, spec)
  spec = spec or {}
  local h = G(spec.name or "House", root)
  local sid, rc = spec.siding or SID[i % #SID + 1], spec.roof or ROOF[i % #ROOF + 1]
  local two = spec.two; if two == nil then two = (i % 3 ~= 1) end
  local H, D, rh = two and 19 or 11, 18, two and 6 or 7
  local dx = spec.dx or (((i % 2 == 0) and -1 or 1) * w / 4)
  local shut = spec.shutters; if shut == nil then shut = SHUT[i % #SHUT + 1] end
  local garage = spec.garage; if garage == nil then garage = (i % 2 == 0) end
  local gx = -dx / math.abs(dx) * (w / 2 + 5)   -- 10-wide garage on the side away from the door
  P(h, "Foundation", V(w + 0.4, 1.2, D + 0.4), F * CF(0, 0.6, -D / 2), C(150, 146, 138), M.Concrete)
  if spec.openDoor then   -- hollow ground floor around a foyer behind an open door (Eli's house)
    local fw = 9
    wall(h, "FrontWall", F * CF(0, 1.2, -0.4), w, 9, 0.8, { { dx - 1.7, dx + 1.7, 0.2, 7.4 } }, sid, M.WoodPlanks)
    local lx0, lx1 = -w / 2, dx - fw / 2
    local rx0, rx1 = dx + fw / 2, w / 2
    P(h, "BodyL", V(lx1 - lx0, 9, D - 0.8), F * CF((lx0 + lx1) / 2, 5.7, -D / 2 - 0.4), sid, M.WoodPlanks)
    P(h, "BodyR", V(rx1 - rx0, 9, D - 0.8), F * CF((rx0 + rx1) / 2, 5.7, -D / 2 - 0.4), sid, M.WoodPlanks)
    P(h, "BodyBack", V(fw, 9, D - 9), F * CF(dx, 5.7, -9 - (D - 9) / 2), sid, M.WoodPlanks)
    P(h, "BodyUp", V(w, H - 9, D), F * CF(0, 10.2 + (H - 9) / 2, -D / 2), sid, M.WoodPlanks)
    -- the foyer: warm cream walls, wood floor, stairs, coat hooks, photo, table + lamp, rug
    local fy = G("Foyer", h)
    P(fy, "Floor", V(fw, 0.3, 8.2), F * CF(dx, 1.35, -4.9), C(170, 120, 80), M.WoodPlanks)
    P(fy, "Rug", V(3.4, 0.06, 5), F * CF(dx, 1.53, -4.4), C(150, 60, 56), M.Fabric)
    for _, s in { -1, 1 } do P(fy, "WallIn", V(0.2, 8.6, 8.2), F * CF(dx + s * (fw / 2 - 0.1), 5.6, -4.9), C(240, 228, 204), M.Plaster) end
    P(fy, "WallBack", V(fw, 8.6, 0.2), F * CF(dx, 5.6, -8.9), C(240, 228, 204), M.Plaster)
    P(fy, "Ceiling", V(fw, 0.3, 8.2), F * CF(dx, 10.05, -4.9), C(244, 238, 226), M.Plaster)
    for k = 0, 6 do P(fy, "Stair", V(3, 0.6 + k * 1.15, 1.1), F * CF(dx + fw / 2 - 1.7, 1.5 + (0.6 + k * 1.15) / 2, -2.2 - k * 1.05), C(160, 112, 76), M.Wood) end
    P(fy, "Banister", V(0.25, 0.25, 8.4), F * CF(dx + fw / 2 - 3.3, 6.6, -4.9) * CFrame.Angles(math.rad(-40), 0, 0), C(120, 80, 54), M.Wood)
    P(fy, "Hooks", V(2.8, 0.3, 0.2), F * CF(dx - fw / 2 + 0.25, 6.6, -3.2) * CFrame.Angles(0, math.pi / 2, 0), C(120, 80, 54), M.Wood)
    P(fy, "Jacket", V(0.6, 2.4, 1.3), F * CF(dx - fw / 2 + 0.55, 5.3, -2.6), C(200, 60, 50), M.Fabric)
    P(fy, "Jacket2", V(0.6, 2.2, 1.2), F * CF(dx - fw / 2 + 0.55, 5.4, -3.9), C(60, 90, 150), M.Fabric)
    P(fy, "Table", V(1.4, 2.6, 3), F * CF(dx - fw / 2 + 0.9, 2.8, -6.6), C(130, 90, 60), M.Wood)
    P(fy, "LampBase", V(0.5, 1.2, 0.5), F * CF(dx - fw / 2 + 0.9, 4.7, -7.4), C(200, 180, 140), M.SmoothPlastic)
    P(fy, "LampShade", V(1.2, 0.9, 1.2), F * CF(dx - fw / 2 + 0.9, 5.6, -7.4), C(244, 230, 200), M.Fabric)
    P(fy, "Keys", V(0.4, 0.08, 0.3), F * CF(dx - fw / 2 + 0.9, 4.15, -5.9), C(200, 190, 120), M.Metal)
    local ph = P(fy, "Photo", V(0.15, 2, 2.6), F * CF(dx - fw / 2 + 0.25, 7, -6.6), C(90, 60, 40), M.Wood)
    local pg = gui(ph, Enum.NormalId.Right, 30); frame(pg, 0.5, 0.5, 0.86, 0.86, C(150, 190, 220))
    frame(pg, 0.36, 0.58, 0.22, 0.5, C(240, 200, 150), 0.4); frame(pg, 0.64, 0.62, 0.18, 0.42, C(230, 190, 140), 0.4)
    local fl = light(P(fy, "FoyerGlow", V(0.5, 0.2, 0.5), F * CF(dx, 9.8, -5), C(255, 236, 200), M.SmoothPlastic), C(255, 226, 180), 0.6, 12)
    -- the door, open inward ~75 deg on its left hinge
    local hinge = F * CF(dx - 1.6, 0, -0.5)
    P(h, "Door", V(3.2, 7, 0.3), hinge * CFrame.Angles(0, math.rad(78), 0) * CF(1.6, 4.9, 0), spec.door or DOORS[i % #DOORS + 1], M.Wood)
  else
    P(h, "Body", V(w, H, D), F * CF(0, 1.2 + H / 2, -D / 2), sid, M.WoodPlanks)
    P(h, "Door", V(3.2, 7, 0.3), F * CF(dx, 4.9, 0.12), spec.door or DOORS[i % #DOORS + 1], M.Wood)
    P(h, "DoorWin", V(1.5, 1.5, 0.34), F * CF(dx, 6.9, 0.14), C(120, 140, 160), M.Glass)
    ball(h, "Knob", 0.35, F * CF(dx + 1.1, 4.6, 0.35), C(210, 190, 120), M.Metal)
  end
  for y = 2.4, H, 1.3 do
    if spec.openDoor and y < 7.6 then   -- keep the open doorway clear
      for _, seg in { { -w / 2, dx - 1.7 }, { dx + 1.7, w / 2 } } do P(h, "Lap", V(seg[2] - seg[1], 0.1, 0.14), F * CF((seg[1] + seg[2]) / 2, 1.2 + y, 0.03), sid:Lerp(C(0, 0, 0), 0.13), M.Wood) end
    else P(h, "Lap", V(w + 0.05, 0.1, 0.14), F * CF(0, 1.2 + y, 0.03), sid:Lerp(C(0, 0, 0), 0.13), M.Wood) end
  end
  for _, s in { -1, 1 } do for _, zc in { 0, -D } do P(h, "CornerBoard", V(0.6, H, 0.6), F * CF(s * w / 2, 1.2 + H / 2, zc), TRIM, M.SmoothPlastic) end end
  P(h, "DoorTrim", V(4.1, 7.8, 0.22), F * CF(dx, 5.0, 0.04), TRIM, M.SmoothPlastic)   -- painted trim: Wood's bold grain behind Mom measured detail 2.5x Old Souls (Eyes Down V1, zaiyh 2026-12-20)
  -- roof: two sloped slabs, gable ends in siding, ridge, gutter, chimney
  local half = D / 2 + 1.2
  local ang = math.atan2(rh, half)
  local len = math.sqrt(rh * rh + half * half)
  for _, s in { -1, 1 } do
    P(h, "Roof", V(w + 1.8, 0.6, len + 0.2), F * CF(0, 1.2 + H + rh / 2, -D / 2 + s * half / 2) * CFrame.Angles(s * ang, 0, 0), rc, M.RoofShingles)
    Wd(h, "Gable", V(w, rh, D / 2), F * CF(0, 1.2 + H + rh / 2, -D / 2 + s * D / 4) * CFrame.Angles(0, s > 0 and math.pi or 0, 0), sid, M.WoodPlanks)   -- wedge tall side toward the ridge
  end
  P(h, "Ridge", V(w + 2, 0.5, 0.9), F * CF(0, 1.2 + H + rh + 0.15, -D / 2), rc:Lerp(C(0, 0, 0), 0.25), M.RoofShingles)
  P(h, "Gutter", V(w + 1.8, 0.35, 0.4), F * CF(0, 1.2 + H - 0.2, 1.3), C(236, 234, 228), M.Metal)
  P(h, "Downspout", V(0.35, H, 0.35), F * CF(w / 2 + 0.5, 1.2 + H / 2, 1.1), C(236, 234, 228), M.Metal)
  P(h, "Chimney", V(2.4, rh + 4, 2.4), F * CF(-w / 2 + 3, 1.2 + H + (rh + 4) / 2 - 0.6, -D / 2 - 3.5), C(156, 84, 66), M.Brick)
  -- windows
  win(h, F, -dx, 6.2, 4.6, 3.8, shut, i % 3 == 0)
  if two then for _, wx in { -w / 4, w / 4 } do win(h, F, wx, 1.2 + H - 5, 3.4, 3.6, shut, false) end end
 -- porch: floor, steps, columns, beam, roof, railings, lamp, mat, plants, chair
  local pc = TRIM
  P(h, "PorchFloor", V(10.5, 0.6, 6.2), F * CF(dx, 1.1, 3.1), C(196, 186, 168), M.WoodPlanks)
  P(h, "Step1", V(4.2, 0.45, 1.1), F * CF(dx, 0.62, 6.75), C(196, 186, 168), M.WoodPlanks)
  for _, s in { -1, 1 } do P(h, "Column", V(0.7, 8.4, 0.7), F * CF(dx + s * 4.8, 5.6, 5.8), pc, M.SmoothPlastic) end
  P(h, "Beam", V(10.6, 0.7, 0.7), F * CF(dx, 9.9, 5.8), pc, M.SmoothPlastic)
  P(h, "PorchRoof", V(11.6, 0.5, 7), F * CF(dx, 10.5, 3.0) * CFrame.Angles(math.rad(8), 0, 0), rc, M.RoofShingles)
  railing(h, F, dx - 4.8, dx - 2.1, 5.8, 1.4); railing(h, F, dx + 2.1, dx + 4.8, 5.8, 1.4)
  P(h, "PorchLamp", V(0.6, 1, 0.6), F * CF(dx + 2.5, 7.2, 0.55), C(240, 224, 170), M.SmoothPlastic)
  P(h, "Mat", V(2.6, 0.06, 1.4), F * CF(dx, 1.43, 1.3), C(130, 90, 60), M.Fabric)
  P(h, "HouseNo", V(1.6, 0.7, 0.1), F * CF(dx - 2.6, 7.4, 0.2), C(40, 40, 44), M.Metal)
  for _, s in { -1, 1 } do
    cyl(h, "Pot", 1.3, 1.2, F * CF(dx + s * 3.4, 2.0, 5.0), C(170, 96, 64), M.Slate)
    bush(h, F * CF(dx + s * 3.4, 3.1, 5.0), 1.6, C(80, 130, 64))
  end
  if i % 2 == 1 then   -- porch rocking chair
    local cx = dx + (dx > 0 and 3.2 or -3.2)
    P(h, "ChairSeat", V(1.6, 0.25, 1.6), F * CF(cx, 3.0, 2.4), C(250, 246, 236), M.Wood)
    P(h, "ChairBack", V(1.6, 2.2, 0.25), F * CF(cx, 4.2, 1.6), C(250, 246, 236), M.Wood)
    for _, s in { -1, 1 } do P(h, "Rocker", V(0.15, 0.2, 2.2), F * CF(cx + s * 0.7, 1.6, 2.4), C(240, 236, 226), M.Wood) end
  end
  -- front yard: mowing stripes, walk, mailbox, foundation bushes, flower bed, maybe a picket fence, tree, bins
  for k = 0, 5 do P(h, "Mow", V(lotW / 6 - 0.1, 0.02, 14.6), F * CF(-lotW / 2 + (k + 0.5) * lotW / 6, 0.31, 7.5), (k % 2 == 0) and GRASS or GRASS2, M.Grass) end
  P(h, "FrontWalk", V(3, 0.14, 7.4), F * CF(dx, 0.37, 11.2), WALK, M.Concrete)
  local mx = dx + 3.4
  P(h, "MailPost", V(0.4, 3.4, 0.4), F * CF(mx, 1.9, 14.3), C(250, 248, 240), M.Wood)
  P(h, "Mailbox", V(1, 0.8, 1.8), F * CF(mx, 3.9, 14.3), C(44, 44, 48), M.Metal)
  P(h, "MailTop", V(1.8, 1, 1), F * CF(mx, 4.3, 14.3) * CFrame.Angles(0, math.pi / 2, 0), C(44, 44, 48), M.Metal, Enum.PartType.Cylinder)
  P(h, "MailFlag", V(0.1, 0.9, 0.25), F * CF(mx + 0.56, 4.4, 14.7), C(200, 40, 40), M.Metal)
  for x = -w / 2 + 1.2, w / 2 - 1.2, 2.3 do if math.abs(x - dx) > 2.6 then bush(h, F * CF(x, 1.3, 1.3), rnd:NextNumber(1.8, 2.4)) end end
  P(h, "Bed", V(w * 0.35, 0.25, 1.4), F * CF(-dx, 0.42, 3.2), C(90, 64, 44), M.Ground)
  for k = 1, 5 do ball(h, "Flower", 0.7, F * CF(-dx + (k - 3) * w * 0.06, 0.8, 3.2), FLOW[(i + k) % #FLOW + 1], M.Fabric) end
  if spec.fence or (spec.fence == nil and i % 3 == 0) then
    local fz = 14.6
    local gaps = { { dx - 1.8, dx + 1.8 } }
    if garage then table.insert(gaps, { gx - 5, gx + 5 }) end
    for x = -lotW / 2 + 0.3, lotW / 2 - 0.3, 0.65 do
      local inGap = false
      for _, g in gaps do if x > g[1] and x < g[2] then inGap = true end end
      if not inGap then P(h, "Picket", V(0.35, 2.6, 0.15), F * CF(x, 1.6, fz), C(250, 248, 242), M.Wood) end
    end
    for _, y in { 1.1, 2.3 } do P(h, "FenceRail", V(lotW - 0.4, 0.22, 0.12), F * CF(0, y, fz - 0.14), C(244, 242, 234), M.Wood) end
  end
  if i % 2 == 1 then tree(h, F * CF(-dx * 1.6, 0.3, 9), rnd:NextNumber(0.75, 0.95)) end
  local bx = dx - 4.2
  for k, col in { C(40, 86, 60), C(48, 72, 140) } do
    P(h, "Bin", V(1.9, 3.2, 1.9), F * CF(bx - (k - 1) * 2.3, 1.9, 19.8), col, M.Plastic)
    P(h, "BinLid", V(2.1, 0.3, 2.1), F * CF(bx - (k - 1) * 2.3, 3.65, 19.8), col:Lerp(C(0, 0, 0), 0.2), M.Plastic)
  end
  if i % 4 == 2 then P(h, "Newspaper", V(1.2, 0.4, 0.4), F * CF(dx + 2.5, 0.5, 9.5) * CFrame.Angles(0, 0.6, 0), C(220, 214, 196), M.SmoothPlastic, Enum.PartType.Cylinder) end
  if i % 5 == 3 then bike(h, F * CF(-dx * 0.7, 0.3, 10) * CFrame.Angles(0, 0.4, math.rad(10)), C(60, 120, 200)) end
  -- garage + driveway + apron + basketball hoop
  if garage then
    P(h, "Garage", V(10, 10, D - 3), F * CF(gx, 6.2, -(D - 3) / 2 - 0.5), sid, M.WoodPlanks)
    P(h, "GarageRoof", V(11, 0.6, D - 1), F * CF(gx, 11.3, -(D - 3) / 2 - 0.2) * CFrame.Angles(math.rad(5), 0, 0), rc, M.RoofShingles)
    P(h, "GarageDoor", V(8, 7.4, 0.3), F * CF(gx, 4.8, -0.35), C(246, 244, 238), M.SmoothPlastic)
    for y = 2.2, 7.6, 1.8 do P(h, "GDGroove", V(8, 0.12, 0.34), F * CF(gx, y, -0.33), C(214, 212, 204), M.SmoothPlastic) end
    P(h, "Driveway", V(8.6, 0.14, 15), F * CF(gx, 0.37, 7.0), C(196, 192, 184), M.Concrete)
    P(h, "Apron", V(8.6, 0.16, 6.4), F * CF(gx, 0.38, 18.7), C(196, 192, 184), M.Concrete)
    if i % 4 == 0 then
      cyl(h, "HoopPole", 0.5, 11, CF((F * CF(gx + 5.2, 5.8, 11)).Position), C(60, 60, 64), M.Metal)
      P(h, "Backboard", V(3.6, 2.4, 0.2), F * CF(gx + 5.2, 11, 10.4), C(250, 250, 248), M.SmoothPlastic)
      P(h, "Rim", V(1.6, 0.12, 1.4), F * CF(gx + 5.2, 10, 9.6), C(230, 90, 30), M.Metal)
    end
    if i % 3 ~= 0 then   -- a family car in the driveway
      local c = G("Car", h); local col = ({ C(200, 200, 204), C(150, 40, 40), C(60, 80, 120), C(40, 40, 44) })[i % 4 + 1]
      P(c, "Body", V(4.2, 1.8, 9), F * CF(gx, 1.6, 7.6), col, M.SmoothPlastic)
      P(c, "Cabin", V(3.9, 1.7, 5), F * CF(gx, 3.3, 7.2), col, M.SmoothPlastic)
      local gl = P(c, "Glass", V(4.0, 1.2, 5.1), F * CF(gx, 3.45, 7.2), C(50, 60, 72), M.Glass); gl.Reflectance = 0.3
      for _, ox in { -2, 2 } do for _, oz in { 4.6, 10.6 } do
        P(c, "Wheel", V(0.6, 1.6, 1.6), F * CF(gx + ox, 1.1, oz - 1.6), C(26, 26, 28), M.Rubber, Enum.PartType.Cylinder)
      end end
    end
  else
    P(h, "SideYard", V(6, 0.02, 14), F * CF(-dx * 1.9, 0.31, 7.5), GRASS2, M.Grass)
  end
  P(h, "WalkApron", V(3, 0.16, 6.4), F * CF(dx, 0.38, 18.7), WALK, M.Concrete)
  return h
end
local function lotFrame(cx, side) return CF(at(cx, side * 30)) * CFrame.Angles(0, side > 0 and math.pi or 0, 0) end

-- Eli's house: north side, x -100, baby blue, white porch, door open on the foyer
local eli = house(lotFrame(-100, 1), 24, 30, 0, { name = "EliHouse", siding = C(150, 188, 218), door = C(196, 60, 56),
  two = true, dx = 5, openDoor = true, shutters = C(250, 248, 242), garage = true, fence = true })
do local F = lotFrame(-100, 1)
  root:SetAttribute("MomSpot", (F * CF(5, 1.4, 1.6)).Position)
  root:SetAttribute("EliPorch", (F * CF(5, 1.4, 3.4)).Position)
  root:SetAttribute("EliWalkStart", (F * CF(5, 0.56, 16.8)).Position)
end
local hi = 1
for _, side in { 1, -1 } do
  local x = XA + 4
  while x < XB - 22 do
    local garage = (hi % 2 == 0)   -- garage lots are wider so house + garage stay inside the lot
    local lw = garage and rnd:NextInteger(40, 44) or rnd:NextInteger(28, 32)
    local cx = x + lw / 2
    local blocked = (cx + lw / 2 > S0 - 7 and cx - lw / 2 < S1 + 5)                  -- side street + its sidewalks
      or (side == 1 and cx + lw / 2 > -44 and cx - lw / 2 < -3)                      -- the corner market
      or (side == 1 and cx + lw / 2 > -118 and cx - lw / 2 < -74)                    -- Eli's lot + garage
      or (cx + lw / 2 > XB - 4)                                                      -- school cross street
    if blocked then x += 6 else
      house(lotFrame(cx, side), lw - (garage and 20 or 6), lw, hi); hi += 1; x += lw
      if hi % 3 == 0 then task.wait() end
    end
  end
end
-- the west end: three houses across the T-junction, facing +X
for k, z in { -34, 0, 34 } do house(CF(at(-196, z)) * CFrame.Angles(0, math.pi / 2, 0), 22, 32, 40 + k, { garage = false }) end
task.wait()

-- ===================== the corner market (NE corner of the side street) =====================
do
  local mk = G("CornerMarket", root)
  local F = CF(at(-22, 21)) * CFrame.Angles(0, math.pi, 0)   -- front plane at z 21 facing the road, x -39..-5
  P(mk, "Forecourt", V(36, 0.3, 6), F * CF(0, 0.41, 3), WALK, M.Concrete)
  local w, D, H = 34, 26, 24
  local brick, trimG = C(168, 86, 66), C(40, 92, 64)
  wall(mk, "ShopFront", F * CF(0, 0, -0.4), w, 10, 0.8, { { -15, -4, 2.2, 8.6 }, { -2.2, 2.2, 0.2, 8.2 }, { 4, 15, 2.2, 8.6 } }, brick, M.Brick)
  P(mk, "Upper", V(w, H - 10, D), F * CF(0, 10 + (H - 10) / 2, -D / 2), brick, M.Brick)
  P(mk, "Back", V(w, 10, D - 9), F * CF(0, 5, -9 - (D - 9) / 2), brick, M.Brick)
  for _, s in { -1, 1 } do P(mk, "Side", V(0.8, 10, 8.2), F * CF(s * (w / 2 - 0.4), 5, -4.9), brick, M.Brick) end
  P(mk, "Cornice", V(w + 1.2, 1.2, 1.6), F * CF(0, H - 0.4, 0.2), C(236, 228, 210), M.Concrete)
  P(mk, "Base", V(w + 0.2, 1.4, 0.3), F * CF(0, 0.7, 0.05), C(120, 116, 110), M.Concrete)
  for _, wx in { -10, 0, 10 } do win(mk, F, wx, 16.5, 4, 4.4, false, wx == 0) end
  -- shop windows + door + interior
  for _, wx in { -9.5, 9.5 } do
    local g = P(mk, "ShopGlass", V(11, 6.4, 0.2), F * CF(wx, 5.4, -0.2), C(170, 196, 210), M.Glass); g.Transparency = 0.55; g.CastShadow = false
    P(mk, "ShopFrame", V(11.3, 0.4, 0.5), F * CF(wx, 8.7, -0.1), trimG, M.Metal)
  end
  local dg = P(mk, "DoorGlass", V(4, 7.8, 0.2), F * CF(0, 4.2, -0.15), C(170, 196, 210), M.Glass); dg.Transparency = 0.5; dg.CastShadow = false
  P(mk, "DoorBar", V(3.2, 0.3, 0.4), F * CF(0, 4.2, 0.1), C(200, 200, 204), M.Metal)
  local inn = G("Inside", mk)
  P(inn, "Floor", V(w - 1.6, 0.2, 8.4), F * CF(0, 0.45, -4.6), C(214, 206, 190), M.Marble)
  P(inn, "Ceil", V(w - 1.6, 0.3, 8.4), F * CF(0, 9.85, -4.6), C(236, 232, 222), M.Plaster)
  local shelfCols = { C(220, 60, 50), C(250, 200, 60), C(60, 130, 200), C(240, 240, 230), C(70, 160, 90), C(230, 120, 40) }
  for _, sx in { -12, -5, 5, 12 } do
    P(inn, "Shelf", V(4.6, 6, 1.6), F * CF(sx, 3.4, -7.6), C(200, 196, 188), M.Metal)
    for r = 0, 3 do for c = -2, 2 do P(inn, "Goods", V(0.7, 0.9, 0.8), F * CF(sx + c * 0.85, 1.6 + r * 1.45, -6.9), shelfCols[(r * 5 + c + 3 + sx) % #shelfCols + 1], M.SmoothPlastic) end end
  end
  P(inn, "Counter", V(6, 3.2, 2), F * CF(-10, 2.0, -3.2), C(150, 106, 70), M.Wood)
  P(inn, "Register", V(1.4, 1, 1.2), F * CF(-11, 4.1, -3.2), C(50, 50, 54), M.SmoothPlastic)
  P(inn, "Fridge", V(5, 7, 1.4), F * CF(10, 4.0, -3.4) * CFrame.Angles(0, math.pi / 2, 0), C(230, 236, 240), M.Metal)
  light(P(inn, "ShopLight", V(6, 0.2, 1), F * CF(0, 9.6, -4.6), C(250, 248, 236), M.SmoothPlastic), C(255, 246, 226), 0.8, 14)
  -- sign board + awning (green/white stripes) + valance
  local sb = P(mk, "SignBoard", V(26, 3.2, 0.5), F * CF(0, 12.2, 0.3), trimG, M.Wood)
  local sg = gui(sb, Enum.NormalId.Front, 30); label(sg, "LUCKY'S MARKET", 0.5, 0.52, 0.94, 0.8, C(250, 240, 214), Enum.Font.FredokaOne)
  local aw = G("Awning", mk)
  local alen, aang = math.sqrt(5.2 ^ 2 + 1.8 ^ 2), math.atan2(1.8, 5.2)
  for k = 0, 23 do
    local x = -w / 2 + 0.7 + k * (w - 1.4) / 24 + (w - 1.4) / 48
    P(aw, "Stripe", V((w - 1.4) / 24, 0.2, alen), F * CF(x, 9.95, 2.55) * CFrame.Angles(aang, 0, 0), (k % 2 == 0) and trimG or C(246, 244, 236), M.Fabric)
    P(aw, "Valance", V((w - 1.4) / 24, 0.9, 0.12), F * CF(x, 8.65, 5.15), (k % 2 == 0) and trimG or C(246, 244, 236), M.Fabric)
  end
  for _, s in { -1, 1 } do P(aw, "AwnArm", V(0.15, 0.15, 5.4), F * CF(s * (w / 2 - 1), 9.8, 2.6) * CFrame.Angles(aang, 0, 0), C(60, 60, 64), M.Metal) end
  -- window posters
  local function poster(txt, x, y, ww, hh, bg, fg)
    local p = P(mk, "Poster", V(ww, hh, 0.05), F * CF(x, y, -0.05), bg, M.SmoothPlastic)
    label(gui(p, Enum.NormalId.Front, 40), txt, 0.5, 0.5, 0.92, 0.86, fg, Enum.Font.FredokaOne)
  end
  poster("FRESH ORANGES\n3 FOR $1", -12, 6.6, 4.4, 2.4, C(250, 160, 40), C(255, 255, 250))
  poster("TUESDAY\nSPECIAL", -6.4, 6.9, 3, 1.8, C(250, 240, 200), C(200, 50, 40))
  poster("MILK  EGGS\nBREAD", 12, 6.8, 3.6, 2, C(240, 246, 250), C(40, 70, 140))
  local op = P(mk, "OpenSign", V(2.6, 1.1, 0.1), F * CF(6.5, 7.6, -0.12), C(30, 20, 20), M.SmoothPlastic)
  label(gui(op, Enum.NormalId.Front, 50), "OPEN", 0.5, 0.5, 0.9, 0.8, C(255, 90, 80), Enum.Font.GothamBlack)
  -- produce stands on the sidewalk under the awning (oranges first, by the door: the hook)
  local function crate(x, fruit, d, n)
    local c = G("Produce", mk)
    for _, s in { -1, 1 } do P(c, "Leg", V(0.25, 2.6, 2.4), F * CF(x + s * 2, 1.6, 2.4) * CFrame.Angles(math.rad(-18), 0, 0), C(120, 86, 56), M.Wood) end
    local top = F * CF(x, 3.0, 2.4) * CFrame.Angles(math.rad(-18), 0, 0)
    P(c, "Crate", V(4.6, 0.8, 2.6), top, C(176, 132, 84), M.WoodPlanks)
    for _, s in { -1, 1 } do P(c, "CrateLip", V(4.8, 0.7, 0.15), top * CF(0, 0.5, s * 1.3), C(150, 110, 70), M.Wood) end
    for r = 0, n[2] - 1 do for q = 0, n[1] - 1 do
      ball(c, "Fruit", d * rnd:NextNumber(0.92, 1.05), top * CF(-2.05 + d / 2 + q * (4.1 - d) / math.max(1, n[1] - 1), 0.4 + d / 2, -1.05 + d / 2 + r * (2.1 - d) / math.max(1, n[2] - 1)), fruit, M.SmoothPlastic)
    end end
    return c
  end
  crate(-12.5, C(246, 140, 30), 0.62, { 7, 4 })   -- oranges
  crate(-6.8, C(196, 40, 44), 0.6, { 7, 4 })      -- apples
  crate(6.8, C(246, 214, 70), 0.55, { 8, 4 })     -- lemons
  crate(12.5, C(120, 190, 70), 0.6, { 7, 4 })     -- green apples
  for k = 0, 2 do ball(mk, "Melon", 1.5, F * CF(9.5 + k * 1.3, 1.05, 4.4 + (k % 2) * 0.6), C(60, 120, 60), M.SmoothPlastic) end
  P(mk, "MelonBin", V(4.4, 1.1, 2.4), F * CF(10.8, 0.85, 4.6), C(176, 132, 84), M.WoodPlanks)
  local cb = P(mk, "PriceBoard", V(2.2, 2.8, 0.2), F * CF(-15.8, 2.0, 4.6) * CFrame.Angles(math.rad(-12), 0, 0), C(36, 40, 38), M.Slate)
  label(gui(cb, Enum.NormalId.Front, 40), "ORANGES\n3 / $1", 0.5, 0.5, 0.9, 0.8, C(250, 246, 236), Enum.Font.PatrickHand)
  P(mk, "IceChest", V(4, 3.6, 2.2), F * CF(15.4, 2.1, 1.4), C(240, 244, 248), M.Metal)
  label(gui(P(mk, "IceLabel", V(3, 1, 0.05), F * CF(15.4, 2.8, 2.52), C(240, 244, 248), M.SmoothPlastic), Enum.NormalId.Front, 40), "ICE", 0.5, 0.5, 0.9, 0.9, C(40, 110, 200), Enum.Font.GothamBlack)
  P(mk, "NewsBox", V(1.6, 3.2, 1.4), F * CF(-16.4, 1.9, 9.6), C(40, 90, 170), M.Metal)
  P(mk, "Bench", V(5, 0.3, 1.4), F * CF(3.2, 1.9, 9.4), C(120, 86, 56), M.WoodPlanks)
  for _, s in { -1, 1 } do P(mk, "BenchLeg", V(0.3, 1.4, 1.2), F * CF(3.2 + s * 2.2, 1.1, 9.4), C(50, 50, 54), M.Metal) end
  P(mk, "CrateStack", V(2.6, 1.6, 2), F * CF(-16, 1.1, 1.6), C(176, 132, 84), M.WoodPlanks)
  P(mk, "CrateStack2", V(2.2, 1.4, 1.8), F * CF(-16, 2.6, 1.6) * CFrame.Angles(0, 0.2, 0), C(160, 120, 76), M.WoodPlanks)
  -- the back lot (parking + dumpster) so the side street view isn't empty
  P(mk, "Lot", V(w, 0.14, 20), F * CF(0, 0.37, -D - 10), C(90, 92, 96), M.Concrete)
  P(mk, "Dumpster", V(7, 4.4, 4), F * CF(-10, 2.5, -D - 4), C(40, 90, 60), M.Metal)
  root:SetAttribute("OrangeDoor", (F * CF(0, 0.56, 1.6)).Position)
  root:SetAttribute("OrangeDrop", (F * CF(-1, 0.56, 3.6)).Position)
  root:SetAttribute("EliStopRoad", at(-24, 2, 0.36))
end
task.wait()

-- ===================== street furniture =====================
local fu = G("Furniture")
for x = XA + 14, XB - 8, 26 do for _, s in { -1, 1 } do   -- parkway trees (skip the market front + crosswalk)
  local tx = x + (s > 0 and 11 or 0)
  if not (s > 0 and tx > S1 and tx < -3) and math.abs(tx - 90) > 8 and (tx < S0 - 3 or tx > S1 + 3) then tree(fu, CF(at(tx, s * 9.8, 0.3)), rnd:NextNumber(0.85, 1.05)) end
end end
for x = XA + 30, XB - 10, 44 do   -- cobra-head street lights, north parkway
  cyl(fu, "LightPole", 0.5, 16, CF(at(x, 10.4, 8.3)), C(150, 150, 154), M.Metal)
  P(fu, "LightArm", V(0.3, 0.3, 4.4), CF(at(x, 8.4, 16)), C(150, 150, 154), M.Metal)
  P(fu, "LightHead", V(1, 0.5, 1.8), CF(at(x, 6.4, 15.8)), C(170, 170, 174), M.Metal)
end
local function pole(x)   -- utility poles + wires on the south parkway
  local p = G("UtilityPole", fu)
  cyl(p, "Pole", 1, 30, CF(at(x, -10.2, 15.3)), C(120, 96, 72), M.Wood)
  P(p, "CrossArm", V(0.5, 0.5, 6), CF(at(x, -10.2, 27.6)), C(110, 88, 66), M.Wood)
  cyl(p, "Transformer", 1.7, 2.6, CF(at(x + 1.1, -10.2, 23.5)), C(130, 134, 130), M.Metal)
end
local px = {}
for x = XA + 6, XB - 4, 34 do if x < S0 - 2 or x > S1 + 2 then pole(x); table.insert(px, x) end end
for k = 1, #px - 1 do for _, oz in { -2.6, 0, 2.6 } do
  local a, b = at(px[k], -10.2 + oz, 27.9), at(px[k + 1], -10.2 + oz, 27.9)
  local mid = (a + b) / 2 - V(0, 1.1, 0)
  for _, pr in { { a, mid }, { mid, b } } do
    local wpt = P(fu, "Wire", V(0.08, 0.08, (pr[2] - pr[1]).Magnitude), CFrame.lookAt((pr[1] + pr[2]) / 2, pr[2]), C(30, 30, 30), M.SmoothPlastic); wpt.CastShadow = false
  end
end end
local function hydrant(x, z)
  local hd = G("Hydrant", fu)
  cyl(hd, "Body", 0.9, 2, CF(at(x, z, 1.3)), C(200, 40, 36), M.Metal)
  ball(hd, "Cap", 1, CF(at(x, z, 2.35)), C(200, 40, 36), M.Metal)
  P(hd, "Nozzle", V(1.6, 0.4, 0.4), CF(at(x, z, 1.6)), C(200, 40, 36), M.Metal, Enum.PartType.Cylinder)
end
hydrant(-80, 9.6); hydrant(20, -9.6); hydrant(64, 9.6)
local function stopSign(x, z, yaw)
  local s = G("StopSign", fu)
  cyl(s, "Pole", 0.3, 8, CF(at(x, z, 4.3)), C(150, 150, 152), M.Metal)
  local face = P(s, "Face", V(0.15, 2.6, 2.6), CF(at(x, z, 8.2)) * CFrame.Angles(0, yaw, 0), C(200, 36, 36), M.SmoothPlastic, Enum.PartType.Cylinder)
  local g = gui(face, Enum.NormalId.Right, 60); label(g, "STOP", 0.5, 0.5, 0.8, 0.5, C(255, 255, 255), Enum.Font.GothamBlack)
end
stopSign(-64.5, 16, -math.pi / 2); stopSign(-43.5, -16, math.pi / 2)
local function zoneSign(x, z, txt)   -- yellow school-zone sign
  local s = G("ZoneSign", fu)
  cyl(s, "Pole", 0.3, 8, CF(at(x, z, 4.3)), C(150, 150, 152), M.Metal)
  local face = P(s, "Face", V(2.6, 3, 0.15), CF(at(x, z, 8.6)) * CFrame.Angles(0, math.pi / 2, 0), C(220, 230, 60), M.SmoothPlastic)
  label(gui(face, Enum.NormalId.Front, 50), txt, 0.5, 0.5, 0.9, 0.86, C(20, 20, 20), Enum.Font.GothamBlack)
  label(gui(face, Enum.NormalId.Back, 50), txt, 0.5, 0.5, 0.9, 0.86, C(20, 20, 20), Enum.Font.GothamBlack)
end
zoneSign(52, 10, "SCHOOL\nZONE\n20 MPH"); zoneSign(86, -10.4, "SCHOOL\nCROSSING")
-- parked cars along the curbs
local function car(x, s, col, tall)
  local c = G("ParkedCar", fu); local z = s * 6.3
  P(c, "Body", V(9, 1.9, 4), CF(at(x, z, 1.7)), col, M.SmoothPlastic)
  P(c, "Cabin", V(tall and 7.4 or 5, tall and 2.4 or 1.8, 3.7), CF(at(x - 0.5, z, tall and 3.85 or 3.5)), col, M.SmoothPlastic)
  local g = P(c, "Windows", V(tall and 7.5 or 5.1, tall and 1.5 or 1.2, 3.8), CF(at(x - 0.5, z, tall and 4.2 or 3.6)), C(50, 60, 72), M.Glass); g.Reflectance = 0.3
  for _, wx in { -3, 3 } do for _, wz in { -1.85, 1.85 } do
    P(c, "Wheel", V(0.6, 1.7, 1.7), CF(at(x + wx, z + wz, 1.15)) * CFrame.Angles(0, math.pi / 2, 0), C(26, 26, 28), M.Rubber, Enum.PartType.Cylinder)
  end end
  for _, wz in { -1.3, 1.3 } do P(c, "HeadLamp", V(0.1, 0.5, 0.9), CF(at(x + 4.52, z + wz, 2.1)), C(240, 236, 220), M.SmoothPlastic)
    P(c, "TailLamp", V(0.1, 0.5, 0.7), CF(at(x - 4.52, z + wz, 2.1)), C(190, 40, 40), M.SmoothPlastic) end
end
car(-128, -1, C(214, 214, 218), false); car(-84, -1, C(60, 90, 140), true); car(10, -1, C(150, 40, 40), false)
car(30, 1, C(40, 40, 44), true); car(-136, 1, C(196, 170, 120), false)
task.wait()

-- ===================== the school =====================
local sc = G("School", root)
local BRICK, BRICK2 = C(176, 92, 70), C(160, 82, 64)
P(sc, "Sidewalk", V(4, 0.3, 300), CF(at(118, 0, 0.41)), WALK, M.Concrete)
P(sc, "FrontWalk", V(20, 0.16, 10), CF(at(129, 0, 0.38)), WALK, M.Concrete)
P(sc, "Plaza", V(6, 0.18, 34), CF(at(137, 0, 0.39)), C(214, 206, 192), M.Concrete)
P(sc, "Main", V(36, 26, 128), CF(at(158, 0, 13.3)), BRICK, M.Brick)
P(sc, "Base", V(36.4, 1.6, 128.4), CF(at(158, 0, 1.1)), C(150, 146, 140), M.Concrete)
P(sc, "Cornice", V(37.4, 1.2, 129.4), CF(at(158, 0, 26.6)), C(236, 230, 214), M.Concrete)
P(sc, "Band", V(36.6, 0.7, 128.6), CF(at(158, 0, 13.6)), C(236, 230, 214), M.Concrete)
for z = -60, 60, 6.4 do if math.abs(z) > 11 then for _, y in { 7.2, 19.6 } do
  P(sc, "WinTrim", V(0.3, 5.6, 4.4), CF(at(139.9, z, y)), C(240, 236, 226), M.Concrete)
  local g = P(sc, "WinGlass", V(0.3, 5, 3.8), CF(at(139.8, z, y)), C(70, 96, 120), M.Glass); g.Reflectance = 0.3; g.CastShadow = false
  P(sc, "WinMull", V(0.4, 5, 0.2), CF(at(139.7, z, y)), C(240, 236, 226), M.Concrete)
  P(sc, "WinSill", V(0.9, 0.3, 4.6), CF(at(139.6, z, y - 2.9)), C(236, 230, 214), M.Concrete)
end end end
-- entrance: vestibule, glass doors, canopy on two posts, letters, clock
P(sc, "Vestibule", V(6, 14, 20), CF(at(137, 0, 7.3)), BRICK2, M.Brick)
for _, z in { -2.1, 2.1 } do
  local d = P(sc, "DoorGlass", V(0.3, 7.4, 3.8), CF(at(133.9, z, 4.1)), C(150, 180, 196), M.Glass); d.Transparency = 0.35; d.CastShadow = false
  P(sc, "DoorFrame", V(0.4, 7.8, 0.3), CF(at(133.8, z + (z > 0 and 1.9 or -1.9), 4.2)), C(70, 70, 74), M.Metal)
  P(sc, "PushBar", V(0.4, 0.25, 3), CF(at(133.6, z, 4.0)), C(200, 200, 204), M.Metal)
end
P(sc, "Canopy", V(12, 0.7, 24), CF(at(130, 0, 14.6)), C(236, 230, 214), M.Concrete)
for _, z in { -10, 10 } do cyl(sc, "CanopyPost", 0.8, 14, CF(at(125, z, 7.4)), C(236, 230, 214), M.Concrete) end
do
  local lp = P(sc, "Letters", V(0.2, 3.4, 60), CF(at(139.7, 0, 22.4)), BRICK, M.SmoothPlastic); lp.Transparency = 1
  local g = gui(lp, Enum.NormalId.Left, 30); label(g, "MAPLE CREEK MIDDLE SCHOOL", 0.5, 0.5, 0.98, 0.95, C(250, 246, 232), Enum.Font.GothamBlack)
  local ck = P(sc, "Clock", V(0.4, 4.2, 4.2), CF(at(133.8, 0, 17.8)) * CFrame.Angles(0, 0, 0), C(250, 248, 240), M.SmoothPlastic, Enum.PartType.Cylinder)
  P(sc, "ClockRim", V(0.3, 4.6, 4.6), CF(at(133.9, 0, 17.8)), C(60, 60, 64), M.Metal, Enum.PartType.Cylinder)
  P(sc, "HourHand", V(0.1, 1.2, 0.25), CF(at(133.55, 0, 17.8)) * CFrame.Angles(math.rad(-240), 0, 0) * CF(0, 0.6, 0), C(30, 30, 34), M.Metal)   -- 8:00
  P(sc, "MinHand", V(0.1, 1.8, 0.2), CF(at(133.55, 0, 17.8)) * CF(0, 0.9, 0), C(30, 30, 34), M.Metal)
end
-- flagpole + flag, monument sign (the dark-comedy marquee), hedges, bike rack, benches, backpacks
cyl(sc, "FlagPole", 0.45, 32, CF(at(126, -18, 16.3)), C(200, 200, 204), M.Metal)
ball(sc, "FlagBall", 0.9, CF(at(126, -18, 32.5)), C(220, 190, 90), M.Metal)
do
  local fl = P(sc, "Flag", V(0.08, 3.6, 6), CF(at(126, -21.1, 30)), C(250, 250, 250), M.Fabric)
  for _, face in { Enum.NormalId.Left, Enum.NormalId.Right } do
    local g = gui(fl, face, 30)
    for k = 0, 6 do frame(g, 0.5, (k + 0.5) / 7, 1, 1 / 7, (k % 2 == 0) and C(190, 40, 50) or C(250, 250, 250)) end
    frame(g, face == Enum.NormalId.Left and 0.8 or 0.2, 0.28, 0.4, 0.56, C(40, 50, 110))
  end
end
do
  local mo = G("Monument", sc)
  P(mo, "Base", V(2.4, 4.4, 16), CF(at(121, 22, 2.5)), BRICK2, M.Brick)
  P(mo, "Cap", V(2.8, 0.5, 16.4), CF(at(121, 22, 4.9)), C(236, 230, 214), M.Concrete)
  local pnl = P(mo, "Panel", V(0.3, 3.2, 14), CF(at(119.7, 22, 2.6)), C(30, 34, 40), M.SmoothPlastic)
  label(gui(pnl, Enum.NormalId.Left, 40), "MAPLE CREEK MIDDLE\nHAVE A BRIGHT TUESDAY!", 0.5, 0.5, 0.95, 0.9, C(250, 200, 70), Enum.Font.GothamBlack)
end
for _, zs in { { -60, -13 }, { 13, 60 } } do P(sc, "Hedge", V(3, 3, zs[2] - zs[1]), CF(at(141.8 - 3.5, (zs[1] + zs[2]) / 2, 1.8)), C(70, 112, 58), M.Grass) end
for k = 0, 2 do bike(sc, CF(at(131, -14 - k * 2.2, 0.3)) * CFrame.Angles(0, math.pi / 2, 0), ({ C(200, 60, 50), C(60, 120, 200), C(240, 200, 60) })[k + 1]) end
P(sc, "BikeRack", V(0.3, 2, 8), CF(at(132.2, -16.2, 1.3)), C(150, 150, 154), M.Metal)
for _, z in { 16, 26 } do P(sc, "Bench", V(1.6, 0.3, 5), CF(at(131, z, 1.9)), C(120, 86, 56), M.WoodPlanks) end
for k, col in { C(200, 60, 50), C(60, 90, 160), C(70, 140, 90) } do P(sc, "Backpack", V(1.2, 1.6, 0.8), CF(at(135.5, 6 + k * 1.8, 1.4)) * CFrame.Angles(0, rnd:NextNumber(-0.4, 0.4), 0), col, M.Fabric) end
-- school bus at the cross-street curb
do
  local bs = G("SchoolBus", sc); local Y = C(246, 186, 30)
  P(bs, "Body", V(4.6, 6, 30), CF(at(112.6, 30, 4.2)), Y, M.SmoothPlastic)
  P(bs, "Hood", V(4.4, 3.6, 4), CF(at(112.6, 13.2, 2.9)), Y, M.SmoothPlastic)
  for _, y in { 2.6, 4.3 } do P(bs, "Stripe", V(4.7, 0.3, 30), CF(at(112.6, 30, y)), C(30, 30, 30), M.SmoothPlastic) end
  for z = 18, 42, 3.2 do local g = P(bs, "BusWin", V(4.7, 1.8, 2.6), CF(at(112.6, z, 5.9)), C(40, 50, 60), M.Glass); g.Reflectance = 0.2 end
  local bl = P(bs, "Label", V(0.1, 1.2, 10), CF(at(110.25, 30, 7.6)), Y, M.SmoothPlastic)
  label(gui(bl, Enum.NormalId.Left, 30), "SCHOOL BUS", 0.5, 0.5, 0.95, 0.9, C(20, 20, 20), Enum.Font.GothamBlack)
  for _, z in { 16, 22, 40 } do for _, s in { -1, 1 } do P(bs, "Wheel", V(0.8, 2.6, 2.6), CF(at(112.6 + s * 2.2, z, 1.6)), C(26, 26, 28), M.Rubber, Enum.PartType.Cylinder) end end
end
task.wait()
-- the gym wing + its sun mascot mural + behind the gym
do
  local gy = G("Gym", sc)
  P(gy, "Gym", V(50, 32, 46), CF(at(165, 87, 16.3)), BRICK2, M.Brick)
  P(gy, "GymCap", V(51, 1, 47), CF(at(165, 87, 32.6)), C(236, 230, 214), M.Concrete)
  for z = 70, 104, 5 do local g = P(gy, "HighWin", V(0.3, 3, 3.6), CF(at(139.9, z, 26)), C(70, 96, 120), M.Glass); g.CastShadow = false end
  -- mural on the -X face: the school mascot, a smiling cartoon sun (planted; pays off at the end)
  local mu = P(gy, "Mural", V(0.2, 20, 26), CF(at(139.8, 86, 12.6)), BRICK2, M.SmoothPlastic); mu.Transparency = 1
  local g = gui(mu, Enum.NormalId.Left, 20)
  for k = 0, 11 do frame(g, 0.5, 0.42, 0.05, 0.62, C(250, 190, 40), nil, k * 15) end
  frame(g, 0.5, 0.42, 0.42, 0.55, C(252, 214, 60), 0.5)
  for _, ex in { 0.43, 0.57 } do frame(g, ex, 0.36, 0.04, 0.07, C(60, 40, 30), 0.5) end
  for k = -2, 2 do frame(g, 0.5 + k * 0.03, 0.5 + math.abs(k) ^ 1.6 * -0.012, 0.035, 0.015, C(60, 40, 30), 0.5, k * 14) end
  label(g, "GO SUNBEAMS!", 0.5, 0.88, 0.95, 0.18, C(250, 246, 232), Enum.Font.GothamBlack)
  -- behind the gym: pad, dumpsters, back door, AC units, pallets, fence, weeds, a ball
  local bh = G("BehindGym", gy)
  P(bh, "Pad", V(22, 0.16, 50), CF(at(201, 87, 0.38)), C(96, 98, 102), M.Concrete)
  local dor = P(bh, "BackDoor", V(0.3, 7.4, 3.6), CF(at(190.1, 86, 4.0)), C(110, 120, 130), M.Metal)
  label(gui(dor, Enum.NormalId.Right, 40), "GYM\nSTAFF ONLY", 0.5, 0.25, 0.9, 0.3, C(240, 240, 236), Enum.Font.GothamBold)
  P(bh, "DoorLamp", V(0.8, 0.8, 1.4), CF(at(190.5, 86, 9.2)), C(230, 226, 210), M.SmoothPlastic)
  for k, z in { 72, 100 } do
    local col = k == 1 and C(40, 96, 66) or C(40, 70, 130)
    P(bh, "Dumpster", V(5, 4.6, 8), CF(at(194, z, 2.8)), col, M.Metal)
    P(bh, "DumpLid", V(5.4, 0.3, 8.4), CF(at(194, z, 5.3)) * CFrame.Angles(0, 0, math.rad(6)), col:Lerp(C(0, 0, 0), 0.25), M.Plastic)
    for _, s in { -1, 1 } do for _, t in { -1, 1 } do ball(bh, "Caster", 0.8, CF(at(194 + s * 2, z + t * 3.4, 0.7)), C(30, 30, 32), M.Rubber) end end
  end
  for k = 0, 1 do
    P(bh, "ACUnit", V(4, 3.4, 4), CF(at(193, 80 + k * 5, 2.2)), C(196, 198, 196), M.Metal)
    cyl(bh, "ACFan", 3, 0.15, CF(at(193, 80 + k * 5, 4.0)), C(60, 62, 64), M.DiamondPlate)
  end
  for k = 0, 2 do P(bh, "Pallet", V(4, 0.5, 4), CF(at(205, 76, 0.7 + k * 0.55)) * CFrame.Angles(0, k * 0.1, 0), C(160, 122, 80), M.WoodPlanks) end
  ball(bh, "Ball", 1, CF(at(203, 94, 0.95)), C(220, 110, 40), M.Rubber)
  for z = 64, 110, 0.9 do P(bh, "FenceBar", V(0.12, 8, 0.12), CF(at(212, z, 4.3)), C(150, 154, 156), M.Metal) end
  for _, y in { 0.6, 8.2 } do P(bh, "FenceRail", V(0.25, 0.25, 46), CF(at(212, 87, y)), C(140, 144, 146), M.Metal) end
  for z = 66, 108, 3.1 do bush(bh, CF(at(190.9, z + rnd:NextNumber(-1, 1), 0.6)), rnd:NextNumber(0.8, 1.4), C(100, 130, 60)) end
  root:SetAttribute("BehindGym", at(200, 88, 0.46))
end
-- staff parking south of the school + its cars
P(sc, "Parking", V(50, 0.15, 44), CF(at(165, -88, 0.38)), C(90, 92, 96), M.Concrete)
for z = -106, -70, 6 do P(sc, "BayLine", V(10, 0.03, 0.2), CF(at(150, z, 0.47)), LINEW, M.SmoothPlastic) end
task.wait()

-- ===================== back rows, fences, far trees, water tower, hills =====================
local bk = G("Backdrop")
for _, s in { -1, 1 } do
  for _, seg in { { XA, -68 }, { -40, XB } } do P(bk, "PrivacyFence", V(seg[2] - seg[1], 6, 0.4), CF(at((seg[1] + seg[2]) / 2, s * 56, 3.3)), C(150, 112, 78), M.WoodPlanks) end
  local x = XA + 2
  while x < XB - 26 do
    local w = rnd:NextInteger(20, 26)
    if x + w < S0 - 2 or x > S1 + 2 then
      local col, rc = SID[rnd:NextInteger(1, #SID)], ROOF[rnd:NextInteger(1, #ROOF)]
      P(bk, "BackHouse", V(w, 12, 16), CF(at(x + w / 2, s * 78, 6.3)), col, M.WoodPlanks)
      Wd(bk, "BackRoof", V(w + 1, 6, 8.6), CF(at(x + w / 2, s * 78 - s * 4.3, 15.3)) * CFrame.Angles(0, s > 0 and 0 or math.pi, 0), rc, M.RoofShingles)
      Wd(bk, "BackRoof2", V(w + 1, 6, 8.6), CF(at(x + w / 2, s * 78 + s * 4.3, 15.3)) * CFrame.Angles(0, s > 0 and math.pi or 0, 0), rc, M.RoofShingles)
      if rnd:NextNumber() < 0.6 then tree(bk, CF(at(x + rnd:NextNumber(0, w), s * rnd:NextNumber(62, 70), 0.3)), rnd:NextNumber(1.0, 1.3)) end
    end
    x += w + rnd:NextInteger(4, 8)
  end
  for x2 = XA + 4, XB - 6, 18 do if x2 < S0 - 8 or x2 > S1 + 8 then tree(bk, CF(at(x2 + rnd:NextNumber(-4, 4), s * rnd:NextNumber(100, 130), 0.3)), rnd:NextNumber(1.2, 1.6)) end end
end
for z = -150, 150, 16 do tree(bk, CF(at(-230 + rnd:NextNumber(-6, 6), z, 0.3)), rnd:NextNumber(1.2, 1.6)); tree(bk, CF(at(232 + rnd:NextNumber(-6, 6), z, 0.3)), rnd:NextNumber(1.2, 1.6)) end
do -- water tower behind the north houses
  local wt = G("WaterTower", bk)
  for _, o in { { -5, -5 }, { 5, -5 }, { -5, 5 }, { 5, 5 } } do cyl(wt, "Leg", 0.8, 40, CF(at(-30 + o[1], 170 + o[2], 20.3)), C(170, 176, 180), M.Metal) end
  local tk = cyl(wt, "Tank", 18, 12, CF(at(-30, 170, 46)), C(196, 204, 210), M.Metal)
  ball(wt, "Dome", 18, CF(at(-30, 170, 52)), C(196, 204, 210), M.Metal)
  local lb = P(wt, "TownName", V(0.2, 4, 14), CF(at(-30, 160.7, 46)) * CFrame.Angles(0, math.pi / 2, 0), C(196, 204, 210), M.SmoothPlastic); lb.Transparency = 1
  label(gui(lb, Enum.NormalId.Right, 20), "MAPLE CREEK", 0.5, 0.5, 0.95, 0.8, C(40, 70, 130), Enum.Font.GothamBlack)
  label(gui(lb, Enum.NormalId.Left, 20), "MAPLE CREEK", 0.5, 0.5, 0.95, 0.8, C(40, 70, 130), Enum.Font.GothamBlack)
end
for k = 0, 9 do   -- low green hills on every side
  local a = k / 10 * math.pi * 2
  ball(bk, "Hill", rnd:NextNumber(220, 300), CF(at(-20 + math.cos(a) * 470, math.sin(a) * 400, -70)), C(96, 140, 80):Lerp(C(150, 180, 160), 0.35), M.Grass)
end

-- story spots (world positions) for cameras and actors
spot("SchoolDoor", 132, 0); spot("Crosswalk", 108, 13); spot("GuardSpot", 101, 16)
spot("SideStreetCorner", -44, 13)
local n = 0; for _, d in root:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
root:SetAttribute("PartCount", n)
return "SetSuburb built: " .. n .. " parts, " .. #root:GetDescendants() .. " instances"
