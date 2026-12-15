-- The school around classroom 2-A (Back Row, 2026-12-14): the building's yard front, the genkan (shoe-locker entrance)
-- and the concrete back stairwell, on the same grid as library/sets/classroom/build.luau (run that first).
-- Japanese school (notes.md): concrete building with a clock on the front, metal getabako with little doors and
-- indoor slippers, glass entrance doors onto the dirt yard, a back stairwell with a window on the landing.
-- Grid: the yard front is the plane x = 15983 (the classroom's window wall), bays 4.75 wide from z = -19,
-- floors: ground y -12..0, 2nd (2-A) 0..12, 3rd 12..24, roof 24. Yard ground y = -12 (classroom build).
-- Rebuilds workspace.SetSchool: Front, Genkan (ground floor, z 42..66), Stairs (z -45..-31).
-- MC's shoe locker: SetSchool.Genkan.MCLocker (Door is a model hinged on its left edge; Slippers inside).
local X = 16000
local FX = X - 16          -- the yard front plane (outer face at FX - 1)
local GY = -12
local SIGNS = { clock = { h = 8, m = 10 }, genkan = "昇降口", school = "桜ヶ丘高等学校", stairs = "2F" }
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material
local old = workspace:FindFirstChild("SetSchool"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetSchool"
local function P(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or root; return p
end
local function G(name, parent) local m = Instance.new("Model"); m.Name = name; m.Parent = parent or root; return m end
local function text(part, face, s, color, font)
  local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 60; g.LightInfluence = 1; g.Parent = part
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = s
  t.Font = font or Enum.Font.GothamBold; t.TextScaled = true; t.TextColor3 = color; t.Parent = g; return t
end
local function cyl(parent, name, d, h, cf, color, mat) return P(parent, name, V(h, d, d), cf * CFrame.Angles(0, 0, rad(90)), color, mat, Enum.PartType.Cylinder) end
local rnd = Random.new(1214)
local concrete, concreteDark, alu, glassC = C(214, 208, 196), C(184, 178, 166), C(196, 200, 204), C(120, 150, 170)
local wall, metalDark, wood = C(226, 222, 210), C(92, 96, 100), C(178, 132, 88)

-- ===== yard front: three floors of window bays, the real rooms' bays left open =====
local fr = G("Front")
local Z0, Z1, BAY = -71.25, 80.75, 4.75
local function open(z, floor)   -- bays where a real room shows through
  if floor == 1 and z > -19 and z < 19 then return "class" end
  if floor == 0 and z > 44 and z < 62 then return "door" end
  if floor <= 1 and z > -42 and z < -33 then return "stair" end
  return nil
end
for f = 0, 2 do
  local y0 = GY + f * 12
  P(fr, "Slab", V(1.4, 1, Z1 - Z0), CF(FX - 1.2, y0 + 12, (Z0 + Z1) / 2), concreteDark, M.Concrete)
  for z = Z0, Z1 - BAY + 0.01, BAY do
    local zc = z + BAY / 2
    local o = open(zc, f)
    if o ~= "door" then P(fr, "Pier", V(1.1, 12, 0.5), CF(FX - 1.05, y0 + 6, z), concrete, M.Concrete) end
    if o == "door" then
      P(fr, "Head", V(1, 3, BAY), CF(FX - 1, y0 + 10.5, zc), concrete, M.Concrete)
    elseif o == "class" then
      P(fr, "Spandrel", V(1, 3, BAY), CF(FX - 1.5, y0 + 1.5, zc), concrete, M.Concrete)
      P(fr, "Lintel", V(1, 3, BAY), CF(FX - 1.5, y0 + 10.5, zc), concrete, M.Concrete)
    elseif o ~= "stair" then
      P(fr, "Spandrel", V(1, 3, BAY), CF(FX - 1, y0 + 1.5, zc), concrete, M.Concrete)
      P(fr, "Lintel", V(1, 3, BAY), CF(FX - 1, y0 + 10.5, zc), concrete, M.Concrete)
      local g = P(fr, "Window", V(0.3, 6, BAY - 0.5), CF(FX - 0.9, y0 + 6, zc), glassC, M.Glass); g.Transparency = 0.15; g.Reflectance = 0.25
      P(fr, "Transom", V(0.4, 0.2, BAY - 0.5), CF(FX - 1, y0 + 7.2, zc), alu, M.Metal)
      if rnd:NextNumber() < 0.5 then P(fr, "CurtainIn", V(0.1, 5.6, 1.2), CF(FX - 0.6, y0 + 6, zc + (rnd:NextNumber() < 0.5 and -1.4 or 1.4)), C(234, 224, 198), M.Fabric) end
    end
    if f == 1 and not o then P(fr, "Balcony", V(2, 0.4, BAY), CF(FX - 2, y0 - 0.2, zc), concreteDark, M.Concrete) end
  end
end
-- the stair bay: ground and landing windows (landing at y -6)
for _, b in { { -9, 6 }, { 1.5, 3 }, { 10.5, 3 } } do   -- landing window y -6..0 (landing floor y -6), 2F window y 3..9
  P(fr, "StairPanel", V(1, b[2], 9.5), CF(FX - 1, b[1], -38.25), concrete, M.Concrete)
end
for _, y in { -3, 6 } do
  local g = P(fr, "StairGlass", V(0.2, 6, 9.5), CF(FX - 0.9, y, -38.25), C(200, 220, 230), M.Glass); g.Transparency = 0.85; g.CastShadow = false
end
P(fr, "Parapet", V(1.4, 2, Z1 - Z0), CF(FX - 1.2, GY + 37, (Z0 + Z1) / 2), concrete, M.Concrete)
P(fr, "Roof", V(30, 1, Z1 - Z0), CF(FX + 14, GY + 36.5, (Z0 + Z1) / 2), concreteDark, M.Concrete)
-- end walls + back so the building has a body from any yard angle
P(fr, "EndN", V(30, 38, 1), CF(FX + 14, GY + 18, Z0 - 0.5), concrete, M.Concrete)
P(fr, "EndS", V(30, 38, 1), CF(FX + 14, GY + 18, Z1 + 0.5), concrete, M.Concrete)
-- clock tower block over the middle of the front, and the school name plate
P(fr, "ClockBlock", V(6, 10, 12), CF(FX + 1, GY + 41, 0), concrete, M.Concrete)
P(fr, "ClockRoof", V(7, 0.8, 13), CF(FX + 1, GY + 46.4, 0), concreteDark, M.Concrete)
P(fr, "ClockFace", V(0.3, 7, 7), CF(FX - 2.1, GY + 41, 0), C(246, 244, 236), M.SmoothPlastic, Enum.PartType.Cylinder)   -- axis along X: faces the yard
P(fr, "ClockRim", V(0.25, 7.6, 7.6), CF(FX - 2.0, GY + 41, 0), metalDark, M.Metal, Enum.PartType.Cylinder)
for k = 0, 11 do
  local a = rad(k * 30)
  P(fr, "Tick", V(0.1, 0.6, 0.2), CF(FX - 2.3, GY + 41 + math.cos(a) * 2.9, math.sin(a) * 2.9) * CFrame.Angles(-a, 0, 0), C(30, 30, 30))
end
local function hand(len, ang, w)
  P(fr, "Hand", V(0.08, len, w), CF(FX - 2.4, GY + 41, 0) * CFrame.Angles(rad(ang), 0, 0) * CF(0, len / 2, 0), C(30, 30, 30))   -- +rad: clockwise seen from the yard
end
hand(1.9, (SIGNS.clock.h % 12 + SIGNS.clock.m / 60) * 30, 0.3); hand(2.8, SIGNS.clock.m * 6, 0.18)
local np = P(fr, "NamePlate", V(0.3, 2, 16), CF(FX - 1.9, GY + 34.4, 0), C(230, 226, 214))
text(np, Enum.NormalId.Left, SIGNS.school, C(40, 40, 50), Enum.Font.GothamBold)
-- the entrance canopy over the genkan doors
P(fr, "Canopy", V(6, 0.6, 18), CF(FX - 4, GY + 9.2, 53.5), concreteDark, M.Concrete)
for _, z in { 45.5, 61.5 } do cyl(fr, "CanopyPost", 0.6, 9, CF(FX - 6.4, GY + 4.5, z), alu, M.Metal) end
P(fr, "Step", V(6, 0.4, 18), CF(FX - 4, GY + 0.2, 53.5), concreteDark, M.Concrete)
-- yard life: sports-ground lines, a goal, a bench, bicycles by the wall, flower beds along the front
for _, x in { 60, 90 } do P(fr, "Line", V(0.4, 0.04, 80), CF(FX - x, GY + 0.02, 0), C(240, 238, 230)) end
P(fr, "Line", V(30, 0.04, 0.4), CF(FX - 75, GY + 0.02, -40), C(240, 238, 230))
for _, z in { -6, 6 } do cyl(fr, "GoalPost", 0.4, 8, CF(FX - 120, GY + 4, z), C(240, 240, 236), M.Metal) end
P(fr, "GoalBar", V(0.4, 0.4, 12), CF(FX - 120, GY + 8, 0), C(240, 240, 236), M.Metal)
for k = 0, 8 do
  local z = 22 + k * 2.2
  P(fr, "BikeWheel", V(0.2, 2, 2), CF(FX - 3, GY + 1, z - 0.6), C(40, 40, 40), M.Rubber, Enum.PartType.Cylinder)
  P(fr, "BikeFrame", V(0.2, 0.3, 2.4), CF(FX - 3, GY + 1.6, z), ({ C(180, 40, 40), C(40, 80, 160), C(200, 200, 200) })[k % 3 + 1], M.Metal)
end
for z = -66, 76, 8 do
  if not (z > 42 and z < 66) then
    P(fr, "Bed", V(2.4, 1, 6.5), CF(FX - 2.6, GY + 0.5, z), C(150, 120, 90), M.Brick)
    for k = 0, 3 do P(fr, "Flower", V(0.8, 0.8, 0.8), CF(FX - 2.6 + rnd:NextNumber(-0.6, 0.6), GY + 1.3, z - 2.4 + k * 1.6), ({ C(230, 80, 90), C(250, 220, 90), C(240, 240, 240) })[k % 3 + 1], M.Grass, Enum.PartType.Ball) end
  end
end
task.wait()

-- ===== genkan: ground floor z 42..66, entrance doors on the yard side =====
local gk = G("Genkan")
local gz0, gz1, gx1, H = 42, 66, X + 14, 11
P(gk, "Floor", V(gx1 - FX, 1, gz1 - gz0), CF((FX + gx1) / 2, GY - 0.5, (gz0 + gz1) / 2), C(160, 156, 148), M.Concrete)
P(gk, "Raised", V(gx1 - FX - 9, 0.5, gz1 - gz0), CF((FX + 9 + gx1) / 2, GY + 0.25, (gz0 + gz1) / 2), C(176, 140, 100), M.WoodPlanks)   -- the indoor-shoe floor, one step up
P(gk, "StepEdge", V(0.3, 0.52, gz1 - gz0), CF(FX + 9, GY + 0.26, (gz0 + gz1) / 2), C(120, 90, 60), M.Wood)
P(gk, "Ceiling", V(gx1 - FX, 1, gz1 - gz0), CF((FX + gx1) / 2, GY + H + 0.5, (gz0 + gz1) / 2), C(222, 222, 214))
P(gk, "WallN", V(gx1 - FX, H, 1), CF((FX + gx1) / 2, GY + H / 2, gz0 - 0.5), wall)
P(gk, "WallS", V(gx1 - FX, H, 1), CF((FX + gx1) / 2, GY + H / 2, gz1 + 0.5), wall)
P(gk, "WallBack", V(1, H, gz1 - gz0), CF(gx1 + 0.5, GY + H / 2, (gz0 + gz1) / 2), wall)
-- yard-side wall: glass double doors in the open bays (z 46..61), wall either side
P(gk, "FrontL", V(1, H, 4), CF(FX - 0.5, GY + H / 2, gz0 + 2), wall); P(gk, "FrontR", V(1, H, 5), CF(FX - 0.5, GY + H / 2, gz1 - 2.5), wall)
P(gk, "FrontTop", V(1, H - 8, 15), CF(FX - 0.5, GY + 8 + (H - 8) / 2, 53.5), wall)
for k = 0, 3 do
  local zc = 47.75 + k * 3.75
  local d = G("Door" .. (k + 1), gk)
  for _, f in { { V(0.4, 8, 0.3), CF(FX - 0.5, GY + 4, zc - 1.7) }, { V(0.4, 8, 0.3), CF(FX - 0.5, GY + 4, zc + 1.7) },
                { V(0.4, 0.4, 3.7), CF(FX - 0.5, GY + 7.8, zc) }, { V(0.4, 0.6, 3.7), CF(FX - 0.5, GY + 0.3, zc) } } do
    P(d, "Frame", f[1], f[2], alu, M.Metal)   -- a thin frame round the glass (was one solid slab)
  end
  local g = P(d, "Glass", V(0.45, 7.2, 3.1), CF(FX - 0.5, GY + 4, zc), C(210, 230, 240), M.Glass); g.Transparency = 0.82; g.CastShadow = false
  P(d, "Push", V(0.6, 0.2, 1.6), CF(FX - 0.5, GY + 3.6, zc), alu, M.Metal)
end
-- getabako: 4 double-sided rows of metal shoe lockers running across the room, little doors with name tags
local lk = G("Lockers", gk)
local MCROW, MCCOL, MCLEV = 2, 5, 3
for row = 1, 4 do
  local x = FX + 12 + (row - 1) * 4.6
  P(lk, "Body", V(1.8, 6.2, 16), CF(x, GY + 0.5 + 3.1, 54), C(128, 138, 140), M.Metal)
  P(lk, "Top", V(1.9, 0.12, 16.1), CF(x, GY + 6.66, 54), C(108, 116, 118), M.Metal)
  for side = -1, 1, 2 do
    for col = 0, 10 do
      for lev = 0, 4 do
        local z = 54 - 8 + 0.73 + col * 1.4545
        local y = GY + 0.9 + lev * 1.16 + 0.55
        local isMC = (row == MCROW and side == -1 and col == MCCOL and lev == MCLEV)
        if isMC then
          local m = G("MCLocker", gk)
          P(m, "Cubby", V(0.1, 1.0, 1.3), CF(x + side * 0.95, y, z), C(60, 58, 54), M.Metal).Transparency = 1
          local dm = G("Door", m)
          local dr = P(dm, "Panel", V(0.06, 1.0, 1.3), CF(x + side * 0.93, y, z), C(160, 170, 172), M.Metal); dm.PrimaryPart = dr
          P(dm, "Tag", V(0.03, 0.22, 0.8), CF(x + side * 0.98, y + 0.3, z), C(246, 244, 236))
          P(dm, "Pull", V(0.08, 0.12, 0.4), CF(x + side * 0.99, y - 0.25, z), metalDark, M.Metal)
          dm.WorldPivot = dr.CFrame * CF(0, 0, -0.65)   -- hinge on its left edge (seen from the aisle)
          local sl = G("Slippers", m)
          for s2 = -1, 1, 2 do
            P(sl, "Sole", V(0.8, 0.12, 0.34), CF(x + side * 0.4, y - 0.42, z + s2 * 0.2), C(250, 250, 246))
            P(sl, "Toe", V(0.3, 0.2, 0.34), CF(x + side * 0.7, y - 0.3, z + s2 * 0.2), C(60, 120, 200))
          end
        else
          P(lk, "Door", V(0.06, 1.0, 1.3), CF(x + side * 0.93, y, z), C(160, 170, 172), M.Metal)
          if rnd:NextNumber() < 0.7 then P(lk, "Tag", V(0.03, 0.22, 0.8), CF(x + side * 0.97, y + 0.3, z), C(246, 244, 236)) end
          P(lk, "Pull", V(0.08, 0.12, 0.4), CF(x + side * 0.98, y - 0.25, z), metalDark, M.Metal)
        end
      end
    end
  end
  task.wait()
end
-- outdoor shoes and slippers left on the floor, an umbrella stand, a sign, a plant, tubes in the ceiling
for k = 1, 8 do
  P(gk, "Shoe", V(0.9, 0.35, 0.4), CF(FX + 4 + rnd:NextNumber(0, 4), GY + 0.18, 44 + rnd:NextNumber(0, 20)) * CFrame.Angles(0, rad(rnd:NextNumber(0, 180)), 0), ({ C(40, 36, 34), C(230, 230, 226), C(90, 60, 40) })[k % 3 + 1])
end
P(gk, "UmbrellaStand", V(1.2, 1.8, 3), CF(FX + 2, GY + 0.9, gz0 + 2), C(120, 124, 128), M.Metal)
for k = 0, 3 do P(gk, "Umbrella", V(0.25, 3, 0.25), CF(FX + 2, GY + 2.2, gz0 + 1 + k * 0.7) * CFrame.Angles(rad(rnd:NextNumber(-6, 6)), 0, 0), ({ C(40, 60, 120), C(200, 60, 60), C(240, 240, 240), C(40, 40, 40) })[k + 1], M.Fabric) end
local sg = P(gk, "Sign", V(0.15, 1.2, 4), CF(gx1 - 0.1, GY + 8.6, 54), C(246, 244, 236))
text(sg, Enum.NormalId.Left, SIGNS.genkan, C(40, 40, 50))
local nbd = P(gk, "NoticeBoard", V(0.15, 3.2, 6), CF(gx1 - 0.1, GY + 4.6, 46), C(176, 136, 92), M.Fabric)
for k = 0, 3 do P(gk, "Notice", V(0.05, 1.2, 1.2), CF(gx1 - 0.2, GY + 5.2 - math.floor(k / 2) * 1.4, 44.6 + (k % 2) * 1.8), ({ C(246, 244, 236), C(250, 214, 214), C(214, 232, 250) })[k % 3 + 1]) end
P(gk, "Pot", V(1.4, 1.4, 1.4), CF(gx1 - 1.2, GY + 1.2, gz1 - 1.4), C(150, 90, 60), M.Slate)
P(gk, "Plant", V(2.4, 3, 2.4), CF(gx1 - 1.2, GY + 3.2, gz1 - 1.4), C(70, 120, 60), M.Grass, Enum.PartType.Ball)
for _, z in { 47, 54, 61 } do
  local t = P(gk, "Tube", V(8, 0.25, 0.25), CF(FX + 18, GY + H - 0.3, z), C(196, 204, 206), M.Neon)
  local l = Instance.new("SurfaceLight"); l.Face = Enum.NormalId.Bottom; l.Color = C(236, 242, 246); l.Brightness = 0.5; l.Range = 12; l.Angle = 110; l.Parent = t
end
task.wait()

-- ===== back stairwell: ground (y -12) to 2-A's floor (y 0), landing at y -6 by the yard-side window =====
local st = G("Stairs")
local sz0, sz1, sx1 = -45, -31, FX + 16
local sw = C(196, 192, 180)
P(st, "Floor", V(sx1 - FX, 1, sz1 - sz0), CF((FX + sx1) / 2, GY - 0.5, (sz0 + sz1) / 2), C(150, 160, 150), M.Concrete)
P(st, "WallN", V(sx1 - FX, 24, 1), CF((FX + sx1) / 2, GY + 12, sz0 - 0.5), sw, M.Concrete)
P(st, "WallS", V(sx1 - FX, 24, 1), CF((FX + sx1) / 2, GY + 12, sz1 + 0.5), sw, M.Concrete)
P(st, "WallBack", V(1, 24, sz1 - sz0), CF(sx1 + 0.5, GY + 12, (sz0 + sz1) / 2), sw, M.Concrete)
P(st, "Ceiling", V(sx1 - FX, 1, sz1 - sz0), CF((FX + sx1) / 2, GY + 24.5, (sz0 + sz1) / 2), C(226, 224, 216))
P(st, "Upper", V(5, 1, sz1 - sz0), CF(sx1 - 2.5, -0.5, (sz0 + sz1) / 2), C(150, 160, 150), M.Concrete)   -- 2F arrival at the top of flight 2
-- landing along the window (x FX..FX+5), flight 1 up along -Z side from the back, flight 2 back along +Z side
P(st, "Landing", V(4, 1, sz1 - sz0), CF(FX + 2, GY + 5.5, (sz0 + sz1) / 2), C(150, 160, 150), M.Concrete)   -- keep Concrete (not smoothed): detail under the s50-s52 inserts; Granite measured 3.6x, too noisy
local function flight(zc, fromX, toX, y0, y1, name)
  local n = 9
  for k = 0, n - 1 do
    local x = fromX + (toX - fromX) * (k + 0.5) / n
    local y = y0 + (y1 - y0) * (k + 1) / n
    P(st, name, V(math.abs(toX - fromX) / n + 0.02, y - GY, 6), CF(x, (y + GY) / 2, zc), C(126, 132, 126), M.Concrete)
    P(st, "Nosing", V(0.2, 0.1, 6), CF(x - (toX - fromX) / n / 2 * (toX > fromX and -1 or 1) * 0 , y + 0.03, zc), C(110, 116, 110), M.Rubber)
  end
  -- handrail along the open side
  local zr = zc + (zc < (sz0 + sz1) / 2 and 3 or -3)
  local a, b = V(fromX, y0 + 3.2, zr), V(toX, y1 + 3.2, zr)
  P(st, "Rail", V(0.25, 0.25, (b - a).Magnitude), CFrame.lookAt((a + b) / 2, b), alu, M.Metal)
  for k = 1, 3 do local p = a:Lerp(b, k / 4); P(st, "Baluster", V(0.15, 3.2, 0.15), CF(p - V(0, 1.6, 0)), alu, M.Metal) end
end
flight(-41.5, sx1, FX + 4, GY, GY + 6, "Step1")
flight(-34.5, FX + 4, sx1 - 5, GY + 6, 0, "Step2")
P(st, "Divider", V(sx1 - FX - 4, 12, 0.6), CF((FX + 4 + sx1) / 2, GY + 6, -38), sw, M.Concrete)
local fl = P(st, "FloorSign", V(0.1, 1.2, 1.6), CF(sx1 - 0.1, 3, -34.5), C(40, 90, 60))
text(fl, Enum.NormalId.Left, SIGNS.stairs, C(240, 240, 236))
P(st, "FireBox", V(0.4, 1.6, 1.2), CF(sx1 - 0.2, GY + 2.5, -44), C(200, 40, 40), M.Metal)
-- notice board + posters behind the pair on flight 2 (Back Row: stairs failed detail 0.74x on bare wall), a fill lamp
-- over the 2F arrival (crushed 13.5%: the seated pair sat in the dark)
local nb = P(st, "NoticeBoard", V(0.2, 3.2, 5.6), CF(sx1 - 0.1, 2.6, -35.2), C(176, 136, 92), M.Wood)
P(st, "NoticeFrame", V(0.15, 3.5, 5.9), CF(sx1 - 0.02, 2.6, -35.2), C(120, 92, 64), M.Wood)
local rng = Random.new(7)
local PAPER = { C(246, 244, 236), C(250, 226, 160), C(196, 224, 244), C(246, 200, 210), C(214, 238, 200), C(250, 250, 250) }
for k, q in { { 1.6, -37.2 }, { 3.4, -36.9 }, { 2.0, -35.7 }, { 3.6, -35.0 }, { 1.7, -34.0 }, { 3.3, -33.3 }, { 2.3, -32.9 } } do
  local w, h = rng:NextNumber(0.8, 1.15), rng:NextNumber(0.9, 1.3)
  local sh = P(st, "Poster", V(0.05, h, w), CF(sx1 - 0.25, q[1], q[2]) * CFrame.Angles(math.rad(rng:NextNumber(-4, 4)), 0, 0), PAPER[(k - 1) % #PAPER + 1], M.SmoothPlastic)
  for j = 1, 3 do P(st, "PosterLine", V(0.02, 0.07, w * rng:NextNumber(0.5, 0.8)), sh.CFrame * CFrame.new(-0.03, h * 0.3 - j * h * 0.18, 0), C(70, 70, 76), M.SmoothPlastic) end
  P(st, "Pin", V(0.08, 0.1, 0.1), sh.CFrame * CFrame.new(-0.05, h / 2 - 0.08, 0), k % 2 == 0 and C(220, 40, 40) or C(40, 90, 200), M.SmoothPlastic)
end
local nbs = P(st, "NoticeSign", V(0.1, 0.5, 2.0), CF(sx1 - 0.1, 4.6, -35.2), C(40, 90, 60)); text(nbs, Enum.NormalId.Left, "掲示板", C(240, 240, 236))
P(st, "Extinguisher", V(0.5, 1.4, 0.5), CF(sx1 - 0.4, 0.7, -31.8), C(200, 30, 30), M.SmoothPlastic)
local fill = P(st, "Lamp2F", V(3, 0.2, 0.5), CF(FX + 10, 7.8, -34.5), C(240, 240, 230), M.Neon)
local fl2 = Instance.new("SurfaceLight"); fl2.Face = Enum.NormalId.Bottom; fl2.Color = C(255, 244, 230); fl2.Brightness = 0.9; fl2.Range = 14; fl2.Angle = 120; fl2.Parent = fill
local lamp = P(st, "Lamp", V(1.2, 0.3, 1.2), CF(FX + 8, GY + 23.6, -38), C(240, 240, 230), M.Neon)
local pl = Instance.new("PointLight"); pl.Color = C(255, 236, 214); pl.Brightness = 0.6; pl.Range = 14; pl.Parent = lamp

-- ===== 2F corridor outside 2-A's sliding doors (x 16017..16026): the doorway showed sky in V1 s2 =====
local co = G("Corridor")
P(co, "Floor", V(9.5, 1, 44), CF(16021.75, -0.5, 0), C(150, 156, 150), M.SmoothPlastic)
P(co, "FarWall", V(1, 10, 44), CF(16026.5, 5, 0), C(214, 212, 202), M.SmoothPlastic)
P(co, "Ceiling", V(9.5, 1, 44), CF(16021.75, 10, 0), C(226, 224, 216), M.SmoothPlastic)
P(co, "Skirting", V(0.2, 0.5, 44), CF(16025.9, 0.25, 0), C(110, 116, 110), M.SmoothPlastic)
for _, z in { -14, -4, 6, 16 } do
  local t = P(co, "Tube", V(0.3, 0.2, 5), CF(16021.5, 9.4, z), C(240, 240, 232), M.Neon)
  local l = Instance.new("SurfaceLight"); l.Face = Enum.NormalId.Bottom; l.Color = C(240, 244, 248); l.Brightness = 0.6; l.Range = 12; l.Parent = t
end
for k, z in { -8, 2, 10 } do   -- notice boards + a window to the courtyard on the far wall
  P(co, "Board" .. k, V(0.15, 2.6, 3.6), CF(16025.9, 4.6, z), C(176, 136, 92), M.Wood)
  for j = 1, 3 do P(co, "Paper", V(0.05, 0.9, 0.8), CF(16025.8, 4.4 + (j % 2) * 0.5, z - 1.3 + j * 0.75), ({ C(246, 244, 236), C(196, 224, 244), C(246, 200, 210) })[j], M.SmoothPlastic) end
end
local wg = P(co, "Window", V(0.2, 3.2, 6), CF(16026, 5.4, -17), C(200, 220, 230), M.Glass); wg.Transparency = 0.5
local ow = workspace:FindFirstChild("SetClass") and workspace.SetClass:FindFirstChild("OuterWall", true); if ow then ow:Destroy() end   -- the front replaces it
-- stage-3 rule: smooth parts, texture only on big surfaces (busy small textures failed edges/detail on tune_check)
local KEEP = { [M.Glass] = true, [M.Neon] = true, [M.SmoothPlastic] = true, [M.Grass] = true, [M.Ground] = true }
for _, d in root:GetDescendants() do
  if d:IsA("BasePart") and not KEEP[d.Material] then
    local s = d.Size; local a, b, c = math.max(s.X, s.Y, s.Z), s.X + s.Y + s.Z, 0
    c = b - a - math.min(s.X, s.Y, s.Z)   -- middle dimension
    if a * c < 120 then d.Material = M.SmoothPlastic end
  end
end
root.Parent = workspace
local parts = 0; for _, d in root:GetDescendants() do if d:IsA("BasePart") then parts += 1 end end
return "SetSchool built: " .. parts .. " parts"
