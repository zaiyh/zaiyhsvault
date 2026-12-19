-- Classroom 7, Maple Creek Middle School (the school on the suburb street set) ("Eyes Down", 2026-12-19): an American suburban middle-school classroom on a
-- too-perfect, bright, sunny Tuesday morning. Built the Old Souls way (lab/stages/3-sets-look.md): smooth painted props,
-- real materials on the big surfaces (marble-look linoleum tiles, plaster ceiling, slate chalkboard, cork boards), one
-- warm cheerful palette (butter walls, mint + sky-blue accents, honey wood, primary-colour posters and backpacks),
-- readable story signs (change SIGNS below), every wall + a ceiling, a corridor with lockers past the door, a schoolyard
-- and a street of houses past the windows.
-- Rebuilds workspace.SetClassUS. Origin O = (35000, 0, 0), floor top y = 0. Room interior x -22..22, z -18..18, ceiling 14.
-- Axes: students face -Z. Front wall (chalkboard, teacher) -Z; back wall (cubbies, sink, drawings) +Z; WINDOW WALL -X
--   (the students' left); corridor wall +X (door z -11.5..-8, propped open 95 deg into the corridor x 23..35, z -30..30).
-- Desks: columns from the window x = -14.5 -9.5 -4.5 2.5 7.5 12.5; rows from the front z = -7 -1.5 4 9.5.
--   Desk tops y 3.22, chair seat tops y 1.9 (R6 legs fit under the desk top when seated).
-- Attributes on the SetClassUS model (Vector3, world space):
--   EliSeat     (34985.5, 1.9, 5.95)   seat-top centre of Eli's chair, column 1 (the window seat), row 3
--   EliDesk     (34985.5, 3.22, 4)     Eli's desk-top centre (name tag "ELI"; the transom bar's shadow crosses it)
--   EmptyDesk   (34990.5, 3.22, 4)     the empty desk (column 2, between Eli and Nate): bare, chair pushed in
--   (2026-12-19: Eli moved from column 2: a 29 deg sun through a window topped at y 10.4 cannot reach column 2, ray-tested)
--   NateSeat    (34995.5, 1.9, 5.95)   Nate's seat (column 3, row 3, name tag "NATE")
--   TeacherSpot (35002.5, 0, -14.5)    floor spot in front of the board where Mrs. Kemp teaches
--   TeacherDesk (34986, 3.4, -12.5)    her desk-top centre (coffee mug on the open lesson book)
--   BoardCenter (35000, 7, -17.78)     centre of the chalkboard face
--   DoorOut     (35026, 0, -9.75)      corridor floor just outside the open door
-- Window wall (the shadow clue): glass plane x = 34977.5 (O.X - 22.5), opening z -15..15, y 3.2..10.4. Solid mullions
--   (0.6 wide in z, 0.8 deep, CastShadow) at z -14.7 -10 -5 0 5 10 14.7, y 3.5..10.0; transom bar y 8.0..8.4; head
--   y 10.0..10.4; bottom rail y 3.2..3.5. Panes are Glass, Transparency 0.65, no shadow. Blinds: the front two bays
--   (z -15..-5) are lowered to y 6.8 (slats cast shadows); the other four are raised (stack y 9.55..10.15).
-- Story props are named models: Desks.Eli / Desks.Nate / Desks.EmptyDesk, TeacherDesk.CoffeeMug, Props.PaperPlane,
--   Door (open; close it with Door:PivotTo(Door.WorldPivot * CFrame.Angles(0, math.rad(-95), 0))).
local O = Vector3.new(35000, 0, 0)
local SIGNS = {
  heading = "THE SUN", miles = "93,000,000 MILES AWAY", keeps = "IT KEEPS US WARM. IT KEEPS US SAFE.",
  day = "TUESDAY", homework = "Homework: p. 93", teacher = "MRS. KEMP", room = "ROOM 7", month = "SEPTEMBER",
  rules = { "1. Be on time", "2. Raise your hand", "3. Eyes on your own work", "4. Be kind", "5. Do it just like yesterday :)" },
  schedule = { "8:30  Pledge", "9:00  Science", "10:15  Math", "12:05  Lunch", "3:00  Home" },
  clock = { h = 9, m = 14, s = 31 },
}
local old = workspace:FindFirstChild("SetClassUS"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetClassUS"
-- @helpers

-- ===== palette + layout =====
local CREAM, OFFW, CEIL = C(240, 228, 188), C(236, 230, 214), C(232, 228, 214)
local MINT, MINT_DK, SKY = C(156, 208, 186), C(118, 176, 156), C(126, 184, 228)
local HONEY, HONEY_LT, HONEY_DK = C(206, 156, 92), C(224, 184, 126), C(150, 104, 58)
local STEEL, STEEL_DK, RUBBER = C(176, 180, 184), C(98, 102, 110), C(110, 96, 84)
local RED, BLUE, YEL, GRN, ORG, PURP, PINK = C(214, 66, 58), C(60, 112, 204), C(250, 206, 66), C(86, 170, 98), C(240, 140, 52), C(144, 98, 192), C(236, 130, 160)
local INK, PAPER, BROWN = C(46, 46, 58), C(244, 240, 226), C(120, 84, 56)
local BOARD, CHALK, CHALKY, CHALKP = C(48, 86, 68), C(238, 236, 226), C(246, 222, 120), C(240, 164, 176)
local CORK, FLOOR_A, FLOOR_B = C(198, 152, 102), C(234, 222, 192), C(216, 200, 162)
local W, D, H = 44, 36, 14
local X0, X1, Z0, Z1 = -W / 2, W / 2, -D / 2, D / 2
local DESK_TOP, SEAT_TOP = 3.22, 1.9
local DZ0, DZ1, DOOR_H = -11.5, -8, 7.6
local NAMES = { "MIA", "JAYDEN", "SOFIA", "LIAM", "AVA", "NOAH", "EMMA", "LUCAS", "ZOE", "MASON", "CHLOE", "OWEN", "LILY",
  "CALEB", "GRACE", "ETHAN", "HARPER", "LOGAN", "RUBY", "DYLAN", "ELLA", "TYLER", "NORA", "LEO" }
local PRIMS = { RED, BLUE, YEL, GRN, ORG, PURP, SKY, PINK }

-- ===== drawing helpers (SurfaceGui art: Wc x Hc canvas in studs, positions in studs from the top-left) =====
local function fz(g, z, x, y, w, h, col, round, rot) local f = frame(g, x, y, w, h, col, round, rot); f.ZIndex = z; return f end
local function stroke(f, col, t) local s = Instance.new("UIStroke"); s.Color = col; s.Thickness = t or 2; s.Parent = f; return s end
local function sunArt(g, Wc, Hc, cx, cy, r, col, n, filled, faceCol)
  local c = fz(g, 2, cx / Wc, cy / Hc, 2 * r / Wc, 2 * r / Hc, col, 0.5)
  if not filled then c.BackgroundTransparency = 1; stroke(c, col, 4) end
  for k = 0, n - 1 do
    local a = (k + 0.5) * 2 * math.pi / n
    fz(g, 2, (cx + math.cos(a) * r * 1.5) / Wc, (cy + math.sin(a) * r * 1.5) / Hc, r * 0.55 / Wc, r * 0.11 / Hc, col, nil, math.deg(a))
  end
  if faceCol then
    for _, sx in { -1, 1 } do fz(g, 3, (cx + sx * r * 0.36) / Wc, (cy - r * 0.18) / Hc, r * 0.2 / Wc, r * 0.2 / Hc, faceCol, 0.5) end
    local m = label(g, ")", cx / Wc, (cy + r * 0.28) / Hc, r * 0.7 / Wc, r * 0.9 / Hc, faceCol, Enum.Font.GothamBold)
    m.Rotation = 90; m.ZIndex = 3
  end
  return c
end
-- an eye looking down (iris low in the eye)
local function eyeArt(g, Wc, Hc, cx, cy, w, irisCol)
  local e = fz(g, 2, cx / Wc, cy / Hc, w / Wc, w * 0.5 / Hc, PAPER, 0.5); stroke(e, INK, 2)
  fz(g, 3, cx / Wc, (cy + w * 0.07) / Hc, w * 0.34 / Wc, w * 0.34 / Hc, irisCol, 0.5)
  fz(g, 4, cx / Wc, (cy + w * 0.1) / Hc, w * 0.15 / Wc, w * 0.15 / Hc, INK, 0.5)
end
local function leftText(t) t.TextXAlignment = Enum.TextXAlignment.Left; return t end
-- a thin poster on a wall face: F front, B back, D door wall, W window wall, N corridor near wall, R corridor far wall
local function poster(parent, side, u, y, w, h, bg, ppu, name)
  local size, pos, face
  if side == "F" then size, pos, face = V(w, h, 0.05), at(u, Z0 + 0.025, y), Enum.NormalId.Back
  elseif side == "B" then size, pos, face = V(w, h, 0.05), at(u, Z1 - 0.025, y), Enum.NormalId.Front
  elseif side == "D" then size, pos, face = V(0.05, h, w), at(X1 - 0.025, u, y), Enum.NormalId.Left
  elseif side == "W" then size, pos, face = V(0.05, h, w), at(X0 + 0.025, u, y), Enum.NormalId.Right
  elseif side == "N" then size, pos, face = V(0.05, h, w), at(X1 + 1.025, u, y), Enum.NormalId.Right
  else size, pos, face = V(0.05, h, w), at(X1 + 12.975, u, y), Enum.NormalId.Left end
  local p = P(parent, name or "Poster", size, CF(pos), bg)
  return p, gui(p, face, ppu or 40)
end
-- invisible carrier for a drawing that sits on another surface
local function carrier(parent, name, size, cf, face, ppu)
  local p = P(parent, name, size, cf, C(0, 0, 0)); p.Transparency = 1; p.CanQuery = false; p.CanCollide = false; p.CastShadow = false
  return p, gui(p, face, ppu)
end

-- ===== shell: tiled floor, plaster ceiling with a T-bar grid, four walls (window wall + door wall have openings) =====
local sh = G("Shell")
for i = 0, 10 do
  for j = 0, 8 do
    local t = P(sh, "FloorTile", V(4, 1, 4), CF(at(X0 + 2 + i * 4, Z0 + 2 + j * 4, -0.5)), (i + j) % 2 == 0 and FLOOR_A or FLOOR_B, M.Marble)
    t.Reflectance = 0.04
  end
end
P(sh, "Threshold", V(1, 1, DZ1 - DZ0), CF(at(X1 + 0.5, (DZ0 + DZ1) / 2, -0.5)), STEEL, M.Metal)
P(sh, "Ceiling", V(W + 2, 1, D + 2), CF(at(0, 0, H + 0.5)), CEIL, M.Plaster)
for x = X0 + 2, X1 - 2, 4 do P(sh, "TBar", V(0.12, 0.05, D), CF(at(x, 0, H - 0.025)), OFFW) end
for z = Z0 + 2, Z1 - 2, 4 do P(sh, "TBar", V(W, 0.05, 0.12), CF(at(0, z, H - 0.025)), OFFW) end
P(sh, "FrontWall", V(W + 2, H, 1), CF(at(0, Z0 - 0.5, H / 2)), CREAM)
P(sh, "BackWall", V(W + 2, H, 1), CF(at(0, Z1 + 0.5, H / 2)), CREAM)
wall(sh, "WindowWall", CF(at(X0 - 0.5, 0, 0)) * CFrame.Angles(0, rad(90), 0), D, H, 1, { { -15, 15, 3.2, 10.4 } }, CREAM)
wall(sh, "DoorWall", CF(at(X1 + 0.5, 0, 0)) * CFrame.Angles(0, rad(-90), 0), D, H, 1, { { DZ0, DZ1, 0, DOOR_H } }, CREAM)
P(sh, "Foundation", V(1, 1.2, D + 2), CF(at(X0 - 0.5, 0, -0.6)), C(170, 164, 150), M.Concrete)
-- mint wainscot band, honey chair rail and a rubber baseboard on every wall run (runs skip the door and the heater)
local function trimRun(side, a, b)
  local len, mid = b - a, (a + b) / 2
  local function put(name, h, depth, y, col)
    local inset = depth / 2 + (name == "Baseboard" and 0.06 or 0)
    if side == "F" then P(sh, name, V(len, h, depth), CF(at(mid, Z0 + inset, y)), col)
    elseif side == "B" then P(sh, name, V(len, h, depth), CF(at(mid, Z1 - inset, y)), col)
    elseif side == "D" then P(sh, name, V(depth, h, len), CF(at(X1 - inset, mid, y)), col)
    else P(sh, name, V(depth, h, len), CF(at(X0 + inset, mid, y)), col) end
  end
  put("Wainscot", 3.0, 0.06, 1.5, MINT)
  put("ChairRail", 0.2, 0.16, 3.1, HONEY)
  put("Baseboard", 0.45, 0.12, 0.225, RUBBER)
end
trimRun("F", X0, X1); trimRun("B", X0, X1)
trimRun("D", Z0 + 0.18, DZ0 - 0.35); trimRun("D", DZ1 + 0.35, Z1 - 0.18)
trimRun("W", Z0 + 0.18, -15.25); trimRun("W", 15.25, Z1 - 0.18)

-- ===== ceiling: light panels (SurfaceLights face down, low), supply vent, return grille, smoke detector =====
local lt = G("Ceiling")
for _, x in { -14, -6, 6, 14 } do
  for _, z in { -10, 2, 14 } do
    P(lt, "PanelFrame", V(3.6, 0.1, 3.6), CF(at(x, z, H - 0.05)), OFFW)
    local df = P(lt, "Diffuser", V(3.2, 0.04, 3.2), CF(at(x, z, H - 0.12)), C(222, 226, 218), M.Neon)
    local sl = Instance.new("SurfaceLight"); sl.Face = Enum.NormalId.Bottom; sl.Color = C(255, 248, 236); sl.Brightness = 0.45
    sl.Range = 13; sl.Angle = 120; sl.Shadows = false; sl.Parent = df
  end
end
P(lt, "VentFrame", V(2.6, 0.08, 2.6), CF(at(-2, -6, H - 0.04)), OFFW)
P(lt, "VentRing", V(1.8, 0.04, 1.8), CF(at(-2, -6, H - 0.1)), C(204, 200, 190))
P(lt, "VentCore", V(1.0, 0.04, 1.0), CF(at(-2, -6, H - 0.14)), STEEL)
P(lt, "ReturnFrame", V(2.6, 0.08, 2.6), CF(at(2, 10, H - 0.04)), OFFW)
for k = -2, 2 do P(lt, "ReturnSlot", V(2.2, 0.04, 0.12), CF(at(2, 10 + k * 0.42, H - 0.1)), STEEL_DK) end
cyl(lt, "SmokeDetector", 0.6, 0.15, CF(at(2, -2, H - 0.075)), OFFW)
cyl(lt, "SmokeLED", 0.08, 0.03, CF(at(2.12, -2, H - 0.165)), RED)
task.wait()

-- ===== window wall (-X): frame, panes, blinds; mint unit-heater under the sill with plants + a fish tank =====
local ww = G("Windows")
local FRAMEC = C(222, 218, 204)
local WX = X0 - 0.5
P(ww, "BottomRail", V(0.8, 0.3, 30), CF(at(WX, 0, 3.35)), FRAMEC)
P(ww, "Head", V(0.8, 0.4, 30), CF(at(WX, 0, 10.2)), FRAMEC)
local MUL = { -14.7, -10, -5, 0, 5, 10, 14.7 }
for _, z in MUL do P(ww, "Mullion", V(0.8, 6.5, 0.6), CF(at(WX, z, 6.75)), FRAMEC) end
-- casement split: a slim bar mid-bay in the lower panes. Its shadow + the transom's edge draw a cross on Eli's desk
for k = 1, #MUL - 1 do P(ww, "SashBar", V(0.6, 4.5, 0.28), CF(at(WX, (MUL[k] + MUL[k + 1]) / 2, 5.75)), FRAMEC) end
for k = 1, #MUL - 1 do
  local a, b = MUL[k] + 0.3, MUL[k + 1] - 0.3
  local zc, bw = (a + b) / 2, b - a
  P(ww, "Transom", V(0.8, 0.4, bw), CF(at(WX, zc, 8.2)), FRAMEC)
  for _, pane in { { 5.75, 4.5 }, { 9.2, 1.6 } } do
    local g = P(ww, "Pane", V(0.1, pane[2], bw), CF(at(WX, zc, pane[1])), C(206, 228, 238), M.Glass)
    g.Transparency = 0.65; g.CastShadow = false
  end
  -- blinds hang on the room side: head rail, then a raised stack or (front two bays) lowered tilted slats
  local bx = X0 + 0.15
  P(ww, "BlindRail", V(0.26, 0.3, bw + 0.4), CF(at(X0 + 0.13, zc, 10.3)), OFFW)
  if k <= 2 then
    for y = 10.0, 6.9, -0.28 do P(ww, "Slat", V(0.24, 0.03, bw + 0.3), CF(at(bx, zc, y)) * CFrame.Angles(0, 0, rad(35)), OFFW) end
    P(ww, "BlindBottom", V(0.24, 0.08, bw + 0.3), CF(at(bx, zc, 6.76)), OFFW)
    for _, s in { -1, 1 } do P(ww, "Ladder", V(0.02, 3.35, 0.02), CF(at(bx, zc + s * bw * 0.33, 8.47)), C(214, 210, 198)) end
  else
    P(ww, "BlindStack", V(0.22, 0.6, bw + 0.3), CF(at(bx, zc, 9.85)), OFFW)
    P(ww, "BlindBottom", V(0.24, 0.08, bw + 0.3), CF(at(bx, zc, 9.51)), OFFW)
  end
  P(ww, "Cord", V(0.03, 2.6, 0.03), CF(at(X0 + 0.3, b + 0.05, 8.85)), OFFW)
  P(ww, "Tassel", V(0.08, 0.2, 0.08), CF(at(X0 + 0.3, b + 0.05, 7.45)), OFFW)
end
local ht = G("Heater")
P(ht, "Body", V(1.6, 2.6, 30), CF(at(X0 + 0.8, 0, 1.7)), MINT_DK)
P(ht, "Kick", V(1.5, 0.4, 30), CF(at(X0 + 0.75, 0, 0.2)), RUBBER)
P(ht, "Cap", V(1.9, 0.2, 30.4), CF(at(X0 + 0.95, 0, 3.1)), HONEY_LT)
for k = 0, 2 do P(ht, "Louvre", V(0.05, 0.08, 28), CF(at(X0 + 1.625, 0, 2.35 + k * 0.18)), STEEL_DK) end
for _, z in { -7.5, 0, 7.5 } do P(ht, "Seam", V(0.04, 2.4, 0.06), CF(at(X0 + 1.62, z, 1.7)), MINT) end
P(ht, "Dial", V(0.06, 0.3, 0.3), CF(at(X0 + 1.63, 12, 1.2)), STEEL)
local function plant(z, kind)
  local px = X0 + 1.0
  cyl(ht, "Pot", 0.8, 0.7, CF(at(px, z, 3.55)), C(196, 112, 72))
  cyl(ht, "PotRim", 0.9, 0.1, CF(at(px, z, 3.95)), C(206, 124, 82))
  cyl(ht, "Soil", 0.7, 0.02, CF(at(px, z, 4.01)), C(90, 64, 46))
  if kind == "leafy" then
    for k = 1, 4 do ball(ht, "Leaves", rnd:NextNumber(0.6, 0.8), CF(at(px + rnd:NextNumber(-0.2, 0.2), z + rnd:NextNumber(-0.25, 0.25), 4.35 + k * 0.15)), C(76, 150, 84)) end
  elseif kind == "sun" then
    -- a sunflower that faces into the room, its back to the window
    P(ht, "Stem", V(0.1, 1.5, 0.1), CF(at(px - 0.06, z, 4.77)), C(86, 140, 70))
    P(ht, "Leaf", V(0.05, 0.12, 0.4), CF(at(px - 0.06, z + 0.25, 4.6)) * CFrame.Angles(rad(30), 0, 0), C(86, 150, 76))
    P(ht, "Petals", V(0.08, 0.95, 0.95), CF(at(px + 0.06, z, 5.6)), YEL, nil, Enum.PartType.Cylinder)
    P(ht, "Seeds", V(0.1, 0.42, 0.42), CF(at(px + 0.15, z, 5.6)), BROWN, nil, Enum.PartType.Cylinder)
  else
    cyl(ht, "Cactus", 0.4, 1.1, CF(at(px, z, 4.57)), C(90, 150, 90))
    ball(ht, "CactusTop", 0.4, CF(at(px, z, 5.12)), C(90, 150, 90))
    P(ht, "CactusArm", V(0.16, 0.16, 0.25), CF(at(px, z + 0.32, 4.6)), C(90, 150, 90))
    P(ht, "CactusArmUp", V(0.16, 0.4, 0.16), CF(at(px, z + 0.37, 4.88)), C(90, 150, 90))
  end
end
plant(-12.2, "leafy"); plant(-6.6, "sun"); plant(3.4, "cactus"); plant(8.6, "leafy"); plant(12.8, "sun")
-- the class goldfish
local tank = P(ht, "TankGlass", V(1.1, 0.9, 1.8), CF(at(X0 + 1.05, -1.8, 3.65)), C(200, 226, 236), M.Glass); tank.Transparency = 0.6
local water = P(ht, "TankWater", V(1.0, 0.62, 1.7), CF(at(X0 + 1.05, -1.8, 3.64)), SKY); water.Transparency = 0.6
P(ht, "TankGravel", V(1.0, 0.12, 1.7), CF(at(X0 + 1.05, -1.8, 3.27)), C(206, 176, 124))
P(ht, "TankLid", V(1.14, 0.08, 1.84), CF(at(X0 + 1.05, -1.8, 4.14)), INK)
P(ht, "Goldfish", V(0.12, 0.16, 0.26), CF(at(X0 + 1.05, -1.7, 3.7)), ORG)
Wd(ht, "GoldfishTail", V(0.04, 0.16, 0.12), CF(at(X0 + 1.05, -1.52, 3.7)), ORG)
task.wait()

-- ===== front wall: chalkboard with the lesson, map roller, clock at 9:14, PA speaker, flag, posters =====
local fr = G("Front")
P(fr, "Chalkboard", V(22, 6, 0.2), CF(at(0, Z0 + 0.1, 7)), BOARD, M.Slate)
P(fr, "BoardTop", V(22.6, 0.3, 0.3), CF(at(0, Z0 + 0.15, 10.15)), HONEY)
for _, x in { -11.15, 11.15 } do P(fr, "BoardSide", V(0.3, 6, 0.3), CF(at(x, Z0 + 0.15, 7)), HONEY) end
P(fr, "ChalkTray", V(22.6, 0.2, 0.7), CF(at(0, Z0 + 0.35, 3.9)), HONEY)
P(fr, "TrayLip", V(22.6, 0.25, 0.06), CF(at(0, Z0 + 0.73, 3.95)), HONEY_DK)
for i, c in { CHALK, CHALKY, CHALKP, CHALK, C(150, 200, 236) } do
  P(fr, "Chalk", V(0.5, 0.1, 0.1), CF(at(-7 + i * 0.75, Z0 + 0.45, 4.05)) * CFrame.Angles(0, rad(i * 9), 0), c)
end
P(fr, "EraserFelt", V(1, 0.12, 0.42), CF(at(5.5, Z0 + 0.4, 4.06)), C(70, 70, 80))
P(fr, "EraserBack", V(1, 0.2, 0.42), CF(at(5.5, Z0 + 0.4, 4.22)), HONEY_LT)
-- the lesson, in chalk
local _, bg = carrier(fr, "BoardText", V(22, 6, 0.02), CF(at(0, Z0 + 0.21, 7)), Enum.NormalId.Back, 40)
local BWc, BHc = 22, 6
label(bg, SIGNS.teacher .. "  -  " .. SIGNS.room, 0.12, 0.07, 0.2, 0.08, CHALK, Enum.Font.PatrickHand)
label(bg, SIGNS.heading, 0.5, 0.13, 0.32, 0.2, CHALK, Enum.Font.PatrickHand)
fz(bg, 1, 0.5, 0.245, 0.26, 0.012, CHALK)
label(bg, SIGNS.day, 0.87, 0.1, 0.2, 0.13, CHALKY, Enum.Font.PatrickHand)
fz(bg, 1, 0.87, 0.18, 0.15, 0.008, CHALKY)
sunArt(bg, BWc, BHc, 3.4, 3.4, 1.25, CHALKY, 12, false)
fz(bg, 1, 6.6 / BWc, 2.7 / BHc, 1.4 / BWc, 0.08 / BHc, CHALK)
fz(bg, 1, (7.35 - 0.164) / BWc, (2.7 - 0.115) / BHc, 0.4 / BWc, 0.07 / BHc, CHALK, nil, 35)
fz(bg, 1, (7.35 - 0.164) / BWc, (2.7 + 0.115) / BHc, 0.4 / BWc, 0.07 / BHc, CHALK, nil, -35)
label(bg, SIGNS.miles, 0.6, 0.45, 0.52, 0.17, CHALK, Enum.Font.PatrickHand)
label(bg, SIGNS.keeps, 0.62, 0.72, 0.62, 0.14, CHALK, Enum.Font.PatrickHand)
label(bg, SIGNS.homework, 0.86, 0.9, 0.24, 0.09, CHALKP, Enum.Font.PatrickHand)
fz(bg, 0, 0.75, 0.3, 0.18, 0.12, CHALK).BackgroundTransparency = 0.88
fz(bg, 0, 0.3, 0.9, 0.2, 0.1, CHALK).BackgroundTransparency = 0.9
-- pull-down map, rolled up above the board
P(fr, "MapCase", V(18.4, 0.6, 0.5), CF(at(0, Z0 + 0.25, 10.75)), C(210, 206, 196))
for _, x in { -9.35, 9.35 } do P(fr, "MapBracket", V(0.3, 0.8, 0.6), CF(at(x, Z0 + 0.3, 10.75)), STEEL_DK) end
P(fr, "MapEdge", V(17, 0.3, 0.04), CF(at(0, Z0 + 0.52, 10.3)), C(150, 196, 226))
P(fr, "MapSlat", V(17.2, 0.12, 0.12), CF(at(0, Z0 + 0.52, 10.09)), HONEY)
P(fr, "MapPull", V(0.06, 0.3, 0.06), CF(at(0, Z0 + 0.52, 9.88)), INK)
P(fr, "MapRing", V(0.04, 0.24, 0.24), CF(at(0, Z0 + 0.52, 9.64)) * CFrame.Angles(0, rad(90), 0), INK, nil, Enum.PartType.Cylinder)
-- wall clock: 9:14, every day
local CK = 12.4
P(fr, "ClockRim", V(0.25, 2.0, 2.0), CF(at(0, Z0 + 0.125, CK)) * CFrame.Angles(0, rad(90), 0), RED, nil, Enum.PartType.Cylinder)
P(fr, "ClockFace", V(0.1, 1.76, 1.76), CF(at(0, Z0 + 0.3, CK)) * CFrame.Angles(0, rad(90), 0), OFFW, nil, Enum.PartType.Cylinder)
local _, cg = carrier(fr, "ClockNumbers", V(1.7, 1.7, 0.01), CF(at(0, Z0 + 0.355, CK)), Enum.NormalId.Back, 60)
for k = 1, 12 do
  local a = rad(k * 30)
  label(cg, tostring(k), 0.5 + 0.38 * math.sin(a), 0.5 - 0.38 * math.cos(a), 0.16, 0.16, INK, Enum.Font.GothamBold)
end
local function hand(len, ang, w, col, dz)
  P(fr, "Hand", V(w, len, 0.03), CF(at(0, Z0 + dz, CK)) * CFrame.Angles(0, 0, -rad(ang)) * CF(0, len / 2 - 0.08, 0), col).CanQuery = false
end
hand(0.55, (SIGNS.clock.h % 12 + SIGNS.clock.m / 60) * 30, 0.1, INK, 0.37)
hand(0.8, SIGNS.clock.m * 6, 0.06, INK, 0.4)
hand(0.8, SIGNS.clock.s * 6, 0.025, RED, 0.43)
P(fr, "ClockPin", V(0.05, 0.14, 0.14), CF(at(0, Z0 + 0.47, CK)) * CFrame.Angles(0, rad(90), 0), INK, nil, Enum.PartType.Cylinder)
-- PA speaker
P(fr, "Speaker", V(1.6, 1.6, 0.4), CF(at(18, Z0 + 0.2, 12.2)), C(226, 220, 204))
P(fr, "SpeakerGrille", V(0.05, 1.2, 1.2), CF(at(18, Z0 + 0.425, 12.2)) * CFrame.Angles(0, rad(90), 0), C(90, 90, 96), M.Fabric, Enum.PartType.Cylinder)
-- flag on a floor stand in the front corner by the door
local fl = G("Flag", fr)
local FP = at(20.4, -16.4, 0)
cyl(fl, "FlagBase", 1.3, 0.25, CF(FP + V(0, 0.125, 0)), STEEL_DK)
cyl(fl, "FlagPole", 0.14, 7.6, CF(FP + V(0, 4.05, 0)), C(196, 160, 80), M.Metal)
ball(fl, "Finial", 0.35, CF(FP + V(0, 8.0, 0)), C(214, 176, 70), M.Metal)
do
  local d0 = V(-1, 0, 1).Unit
  local s = FP + d0 * 0.08
  for k, yaw in { 20, -25, 20 } do
    local d = (CFrame.Angles(0, rad(yaw), 0) * d0)
    local c = s + d * 0.5 + V(0, 6.6 - 0.12 * (k - 1), 0)
    local sl = P(fl, "Flag", V(0.03, 2.0, 1.0), CFrame.lookAt(c, c + d), PAPER)
    for _, face in { Enum.NormalId.Left, Enum.NormalId.Right } do
      local g = gui(sl, face, 40)
      for i = 0, 12, 2 do fz(g, 2, 0.5, (i + 0.5) / 13, 1, 1 / 13, RED) end
      if k == 1 then
        fz(g, 3, 0.5, 3.5 / 13, 1, 7 / 13, C(40, 60, 140))
        for r = 0, 3 do for cc = 0, 2 do fz(g, 4, (cc + 0.5) / 3, (r * 1.6 + 0.9) / 13, 0.12, 0.06, PAPER, 0.5) end end
      end
    end
    s += d * 1.0
  end
end
-- posters: sun safety, today's schedule, class rules
do
  local _, g = poster(fr, "F", -17, 7.6, 4, 4.8, SKY)
  local t = label(g, "NEVER LOOK AT\nTHE SUN!", 0.5, 0.14, 0.9, 0.22, INK, Enum.Font.FredokaOne); t.TextWrapped = true
  sunArt(g, 4, 4.8, 2.95, 1.95, 0.55, YEL, 10, true)
  eyeArt(g, 4, 4.8, 1.1, 3.05, 1.4, BLUE)
  for k = 0, 3 do fz(g, 1, (1.75 + k * 0.22) / 4, (2.82 - k * 0.15) / 4.8, 0.12 / 4, 0.06 / 4.8, INK, nil, -34) end
  local ring = fz(g, 5, 2.05 / 4, 2.6 / 4.8, 1.1 / 4, 1.1 / 4.8, RED, 0.5); ring.BackgroundTransparency = 1; stroke(ring, RED, 5)
  fz(g, 5, 2.05 / 4, 2.6 / 4.8, 1.1 / 4, 0.1 / 4.8, RED, nil, -45)
  label(g, "SUN SAFETY WEEK", 0.5, 0.92, 0.8, 0.08, INK, Enum.Font.GothamBold)
end
do
  local _, g = poster(fr, "F", -13.2, 7.5, 3, 4.4, MINT)
  label(g, "TODAY", 0.5, 0.11, 0.7, 0.14, INK, Enum.Font.FredokaOne)
  for i, s in SIGNS.schedule do leftText(label(g, s, 0.5, 0.28 + (i - 1) * 0.14, 0.84, 0.09, INK, Enum.Font.GothamBold)) end
end
do
  local _, g = poster(fr, "F", 14.6, 7.5, 4.2, 5, C(250, 234, 160))
  label(g, "CLASS RULES", 0.5, 0.1, 0.86, 0.13, RED, Enum.Font.FredokaOne)
  for i, s in SIGNS.rules do leftText(label(g, s, 0.5, 0.27 + (i - 1) * 0.145, 0.88, 0.09, INK, Enum.Font.PatrickHand)) end
  for _, x in { 0.1, 0.9 } do sunArt(g, 4.2, 5, x * 4.2, 0.5, 0.18, ORG, 8, true) end
end
-- low shelf in the window-side front corner with the globe on top
local sf = G("GlobeShelf", fr)
for _, x in { -21.425, -17.575 } do P(sf, "Side", V(0.15, 3.05, 1.4), CF(at(x, -17.1, 1.525)), HONEY) end
P(sf, "Top", V(4, 0.15, 1.4), CF(at(-19.5, -17.1, 3.125)), HONEY)
P(sf, "Bottom", V(3.7, 0.15, 1.4), CF(at(-19.5, -17.1, 0.075)), HONEY_DK)
P(sf, "Shelf", V(3.7, 0.12, 1.32), CF(at(-19.5, -17.06, 1.56)), HONEY)
P(sf, "Back", V(3.7, 2.9, 0.08), CF(at(-19.5, -17.76, 1.6)), HONEY_DK)
for k, c in { RED, BLUE, YEL } do P(sf, "PaperBin", V(1.1, 0.8, 1.1), CF(at(-20.7 + (k - 1) * 1.2, -17.05, 0.55)), c) end
for k = 0, 6 do P(sf, "Book", V(0.3, 1.0 + (k % 3) * 0.1, 1.0), CF(at(-21.0 + k * 0.4, -17.1, 2.12 + (k % 3) * 0.05)), PRIMS[k % #PRIMS + 1]) end
local GL = at(-19.9, -17.1, 3.2)
cyl(sf, "GlobeBase", 0.7, 0.1, CF(GL + V(0, 0.05, 0)), C(196, 160, 80), M.Metal)
P(sf, "GlobePost", V(0.08, 0.4, 0.08), CF(GL + V(0, 0.3, 0)), C(196, 160, 80), M.Metal)
local GC = GL + V(0, 1.15, 0)
ball(sf, "Globe", 1.3, CF(GC), C(70, 140, 200))
for _, dvec in { V(1, 0.3, 0.2), V(-0.5, -0.2, 0.8), V(0.2, 0.6, -0.8), V(-0.6, 0.5, -0.3) } do ball(sf, "Land", 0.5, CF(GC + dvec.Unit * 0.47), C(110, 176, 96)) end
for _, a in { -60, -30, 0, 30, 60 } do
  P(sf, "Meridian", V(0.06, 0.42, 0.06), CF(GC + V(math.cos(rad(a)) * 0.78, math.sin(rad(a)) * 0.78, 0)) * CFrame.Angles(0, 0, rad(a)), C(196, 160, 80), M.Metal)
end
P(sf, "TissueBox", V(0.9, 0.5, 0.5), CF(at(-18.3, -17.1, 3.45)), SKY)
P(sf, "Tissue", V(0.3, 0.2, 0.25), CF(at(-18.3, -17.1, 3.8)), PAPER)
for k = 0, 2 do P(sf, "Workbook", V(1.1, 0.12, 1.3), CF(at(-20.8, -17.1, 3.26 + k * 0.12)) * CFrame.Angles(0, rad(k * 7 - 5), 0), PRIMS[k + 2]) end
task.wait()

-- ===== teacher's desk (front, window side): open lesson book with a coffee stain, the mug on it, papers, apple =====
local td = G("TeacherDesk")
local T = CF(at(-14, -12.5, 0))   -- +Z faces the class; Mrs. Kemp sits on the -Z side
local function t(n, s, off, c, mt) return P(td, n, s, T * CF(off), c, mt) end
t("Top", V(6.2, 0.2, 3.2), V(0, 3.3, 0), HONEY)
for _, sx in { -2.1, 2.1 } do
  t("Pedestal", V(1.8, 3.2, 2.9), V(sx, 1.6, 0), HONEY_DK)
  for k = 0, 2 do
    t("Drawer", V(1.6, 0.92, 0.05), V(sx, 0.55 + k * 1.0, -1.475), HONEY)
    t("Pull", V(0.6, 0.08, 0.06), V(sx, 0.75 + k * 1.0, -1.53), STEEL)
  end
end
t("Modesty", V(2.4, 2.2, 0.15), V(0, 2.1, 1.3), HONEY_DK)
-- name block facing the class
t("NameBlock", V(2.4, 0.5, 0.2), V(0, 3.65, 1.45), HONEY_DK)
local np = t("NamePlate", V(2.2, 0.36, 0.02), V(0, 3.65, 1.56), C(214, 182, 96), M.Metal)
label(gui(np, Enum.NormalId.Back, 80), SIGNS.teacher, 0.5, 0.5, 0.92, 0.8, INK, Enum.Font.GothamBold)
-- the open lesson book; old coffee rings on the left page from all the other 9:14s
local BK = T * CF(-0.8, 3.4, -0.2)
P(td, "BookCover", V(2.3, 0.05, 1.6), BK * CF(0, 0.025, 0), RED)
local lp = P(td, "Page", V(1.08, 0.08, 1.5), BK * CF(-0.56, 0.09, 0), PAPER)
local rp = P(td, "Page", V(1.08, 0.08, 1.5), BK * CF(0.56, 0.09, 0), PAPER)
P(td, "Gutter", V(0.04, 0.02, 1.5), BK * CF(0, 0.06, 0), C(200, 190, 170))
do
  local g = gui(lp, Enum.NormalId.Top, 100)
  label(g, "THE SUN  - Lesson 1", 0.5, 0.1, 0.8, 0.08, INK, Enum.Font.PatrickHand)
  for k = 0, 7 do fz(g, 1, 0.5, 0.22 + k * 0.09, 0.8, 0.006, C(150, 170, 200)) end
  local ring = fz(g, 3, 0.45, 0.55, 0.5, 0.36, BROWN, 0.5); ring.BackgroundTransparency = 1; stroke(ring, C(150, 100, 60), 3)
  local ring2 = fz(g, 3, 0.58, 0.48, 0.42, 0.3, BROWN, 0.5); ring2.BackgroundTransparency = 1; stroke(ring2, C(170, 120, 72), 2)
  fz(g, 2, 0.4, 0.72, 0.55, 0.32, C(166, 112, 62), 0.5).BackgroundTransparency = 0.35
  fz(g, 2, 0.62, 0.86, 0.2, 0.14, C(166, 112, 62), 0.5).BackgroundTransparency = 0.4
  local g2 = gui(rp, Enum.NormalId.Top, 100)
  for k = 0, 9 do fz(g2, 1, 0.5, 0.12 + k * 0.085, 0.8, 0.006, C(150, 170, 200)) end
  label(g2, "93,000,000 mi", 0.45, 0.2, 0.7, 0.08, INK, Enum.Font.PatrickHand)
  label(g2, "keeps us safe", 0.45, 0.37, 0.7, 0.08, INK, Enum.Font.PatrickHand)
end
-- the coffee mug (with a handle) on the right page
local mug = G("CoffeeMug", td)
local MC = BK * CF(0.6, 0.13, 0.15)
local mb = cyl(mug, "Mug", 0.5, 0.6, MC * CF(0, 0.3, 0), YEL)
cyl(mug, "Coffee", 0.42, 0.02, MC * CF(0, 0.61, 0), C(92, 56, 32))
for _, y in { 0.13, 0.47 } do P(mug, "HandleStub", V(0.2, 0.07, 0.1), MC * CF(0.33, y, 0), YEL) end
P(mug, "Handle", V(0.07, 0.41, 0.1), MC * CF(0.465, 0.3, 0), YEL)
cyl(mug, "Stripe", 0.52, 0.08, MC * CF(0, 0.3, 0), RED)
mug.PrimaryPart = mb
-- graded papers, apple, pencil cup, stapler, desk lamp (off)
local lastPaper
for k = 0, 3 do lastPaper = P(td, "Paper", V(1.1, 0.03, 1.4), T * CF(1.4 + k * 0.03, 3.415 + k * 0.03, -0.2) * CFrame.Angles(0, rad(k * 4 - 6), 0), PAPER) end
do
  local g = gui(lastPaper, Enum.NormalId.Top, 80)
  label(g, "A+", 0.75, 0.15, 0.3, 0.18, RED, Enum.Font.PermanentMarker)
  for k = 0, 5 do fz(g, 1, 0.45, 0.35 + k * 0.1, 0.7, 0.012, C(150, 150, 160)) end
end
ball(td, "Apple", 0.55, T * CF(2.5, 3.675, 0.9), RED)
t("AppleStem", V(0.05, 0.16, 0.05), V(2.5, 4.03, 0.9), BROWN)
t("AppleLeaf", V(0.18, 0.02, 0.1), V(2.6, 4.06, 0.9), GRN)
cyl(td, "PencilCup", 0.45, 0.6, T * CF(-2.6, 3.7, -0.9), BLUE)
for k = 0, 3 do
  local o = CF(-2.6 + math.cos(k * 1.6) * 0.1, 4.05, -0.9 + math.sin(k * 1.6) * 0.1) * CFrame.Angles(rad(math.sin(k) * 8), 0, rad(math.cos(k) * 8))
  P(td, "CupPencil", V(0.07, 1.0, 0.07), T * o, ({ YEL, RED, BLUE, GRN })[k + 1])
  P(td, "CupEraser", V(0.075, 0.08, 0.075), T * o * CF(0, 0.54, 0), PINK)
end
t("StaplerBase", V(0.25, 0.08, 0.9), V(1.6, 3.44, 1.05), INK)
t("Stapler", V(0.25, 0.14, 0.85), V(1.6, 3.55, 1.05), RED)
cyl(td, "LampBase", 0.7, 0.1, T * CF(2.6, 3.45, -1.0), GRN, M.Metal)
t("LampPost", V(0.1, 1.2, 0.1), V(2.6, 4.1, -1.0), STEEL_DK, M.Metal)
t("LampArm", V(0.9, 0.08, 0.08), V(2.2, 4.66, -1.0), STEEL_DK, M.Metal)
cyl(td, "LampShade", 0.6, 0.4, T * CF(1.75, 4.42, -1.0), GRN, M.Metal)
-- her chair
local TC = T * CF(0, 0, -2.5)
local NAVY = C(54, 70, 120)
P(td, "ChairSeat", V(1.8, 0.3, 1.7), TC * CF(0, 2.0, 0), NAVY)
P(td, "ChairBack", V(1.7, 1.6, 0.25), TC * CF(0, 2.95, -0.8), NAVY)
cyl(td, "ChairColumn", 0.2, 1.55, TC * CF(0, 1.075, 0), STEEL_DK, M.Metal)
for k = 0, 4 do
  local a = rad(k * 72)
  P(td, "ChairLeg", V(0.14, 0.12, 0.95), TC * CF(math.sin(a) * 0.45, 0.25, math.cos(a) * 0.45) * CFrame.Angles(0, a, 0), INK)
  ball(td, "Caster", 0.2, TC * CF(math.sin(a) * 0.9, 0.1, math.cos(a) * 0.9), INK)
end
for _, sx in { -0.95, 0.95 } do P(td, "Armrest", V(0.12, 0.12, 1.0), TC * CF(sx, 2.75, 0.05), INK); P(td, "ArmPost", V(0.1, 0.6, 0.1), TC * CF(sx, 2.45, -0.3), INK) end
task.wait()

-- ===== student desks: 6 x 4, desk + separate chair (students face -Z) =====
local dk = G("Desks")
local COLS, ROWS = { -14.5, -9.5, -4.5, 2.5, 7.5, 12.5 }, { -7, -1.5, 4, 9.5 }
local ELI_DZ, ELI_DX = 0.5, -1.0   -- sash bar's shadow down Eli's desk; 1 stud nearer the window: 2/3 of the top in sun, the transom's shadow edge across the rest (white test sheet, 2026-12-19)
local CHAIR = C(54, 102, 186)
local function desk(name, x, z, jit, chairYaw, pushIn)
  local m = G(name, dk)
  local cf = CF(at(x, z, 0)) * CFrame.Angles(0, rad(jit), 0)
  local function p(n, s, off, c, mt) return P(m, n, s, cf * CF(off), c, mt) end
  p("Core", V(2.8, 0.18, 2.0), V(0, DESK_TOP - 0.11, 0), HONEY_DK)
  m.PrimaryPart = p("Top", V(2.74, 0.02, 1.94), V(0, DESK_TOP - 0.01, 0), HONEY_LT)
  for _, sx in { -1.25, 1.25 } do
    for _, sz in { -0.85, 0.85 } do p("Leg", V(0.14, 2.88, 0.14), V(sx, 1.58, sz), STEEL) end
    p("Foot", V(0.16, 0.14, 1.98), V(sx, 0.07, 0), STEEL_DK)
  end
  p("Brace", V(2.36, 0.1, 0.1), V(0, 1.1, -0.85), STEEL)
  local cc = cf * CF(0, 0, pushIn and 1.25 or 1.95) * CFrame.Angles(0, rad(chairYaw), 0)
  local function q(n, s, off, c, mt) return P(m, n, s, cc * CF(off), c, mt) end
  q("Seat", V(1.6, 0.14, 1.5), V(0, SEAT_TOP - 0.07, 0), CHAIR)
  q("Backrest", V(1.6, 0.75, 0.12), V(0, 2.65, 0.83), CHAIR)
  for _, sx in { -0.68, 0.68 } do
    q("ChairLeg", V(0.1, 1.76, 0.1), V(sx, 0.88, -0.6), STEEL); q("ChairLeg", V(0.1, 1.76, 0.1), V(sx, 0.88, 0.62), STEEL)
    q("BackPost", V(0.1, 1.15, 0.1), V(sx, 2.475, 0.72), STEEL)
  end
  q("Basket", V(1.2, 0.3, 1.0), V(0, 1.25, 0), STEEL_DK)
  return m, cf, cc
end
local function onTop(m, cf, n, size, x, z, yaw, col, lift)
  return P(m, n, size, cf * CF(x, DESK_TOP + (lift or 0) + size.Y / 2, z) * CFrame.Angles(0, rad(yaw or 0), 0), col)
end
local function notebook(m, cf, x, z, yaw, col)
  local base = cf * CF(x, DESK_TOP, z) * CFrame.Angles(0, rad(yaw), 0)
  P(m, "NotebookCover", V(1.26, 0.02, 0.9), base * CF(0, 0.01, 0), col)
  local l = P(m, "Page", V(0.58, 0.03, 0.85), base * CF(-0.32, 0.035, 0), PAPER)
  local r = P(m, "Page", V(0.58, 0.03, 0.85), base * CF(0.32, 0.035, 0), PAPER)
  P(m, "Spiral", V(0.05, 0.06, 0.82), base * CF(0, 0.05, 0), STEEL_DK)
  return l, r, base
end
local function pencil(m, base, yaw)
  local b = base * CFrame.Angles(0, rad(yaw), 0)
  P(m, "Pencil", V(0.08, 0.08, 0.8), b * CF(0, 0.04, 0), YEL)
  P(m, "PencilTip", V(0.06, 0.06, 0.12), b * CF(0, 0.04, -0.46), C(214, 180, 130))
  P(m, "PencilEraser", V(0.08, 0.08, 0.1), b * CF(0, 0.04, 0.45), PINK)
end
local function textbook(m, cf, x, z, yaw, col)
  local base = cf * CF(x, DESK_TOP, z) * CFrame.Angles(0, rad(yaw), 0)
  P(m, "Textbook", V(1.0, 0.22, 1.3), base * CF(0, 0.11, 0), col)
  P(m, "PageEdge", V(0.03, 0.16, 1.22), base * CF(0.515, 0.11, 0), PAPER)
end
local function chairBag(m, cc, col)
  P(m, "Backpack", V(1.3, 1.4, 0.55), cc * CF(0, 2.3, 1.165), col)
  P(m, "BagPocket", V(0.9, 0.6, 0.16), cc * CF(0, 1.95, 1.52), col:Lerp(C(0, 0, 0), 0.15))
  for _, sx in { -0.4, 0.4 } do P(m, "Strap", V(0.14, 0.08, 0.36), cc * CF(sx, 3.065, 0.95), C(40, 40, 46)) end
end
local function floorBag(m, cf, col, side)
  local b = cf * CF(side * 1.78, 0, 0.3) * CFrame.Angles(0, rad(90 + rnd:NextNumber(-12, 12)), 0)
  P(m, "Backpack", V(1.2, 1.35, 0.55), b * CF(0, 0.675, 0), col)
  P(m, "BagPocket", V(0.85, 0.55, 0.16), b * CF(0, 0.45, 0.355 * side), col:Lerp(C(0, 0, 0), 0.15))
  P(m, "BagHandle", V(0.4, 0.12, 0.1), b * CF(0, 1.41, 0), C(40, 40, 46))
end
local function nameTag(m, cf, s, col)
  local tag = onTop(m, cf, "NameTag", V(1.5, 0.02, 0.42), 0, -0.7, 0, col)
  local g = gui(tag, Enum.NormalId.Top, 60)
  fz(g, 1, 0.5, 0.1, 1, 0.2, col:Lerp(C(0, 0, 0), 0.2))
  label(g, s, 0.5, 0.58, 0.9, 0.72, INK, Enum.Font.FredokaOne)
end
local TAGC = { C(250, 226, 130), C(176, 212, 240), C(184, 226, 200), C(246, 196, 210) }
local ni = 0
for r, z in ROWS do
  for c, x in COLS do
    local isEli, isEmpty, isNate = (c == 1 and r == 3), (c == 2 and r == 3), (c == 3 and r == 3)   -- Eli at the window: only column 1 gets the sun at 29 deg
    local special = isEli or isEmpty or isNate
    local name = isEli and "Eli" or isEmpty and "EmptyDesk" or isNate and "Nate" or string.format("D%d_%d", r, c)
    local m, cf, cc = desk(name, x + (isEli and ELI_DX or 0), z + (isEli and ELI_DZ or 0), special and 0 or rnd:NextNumber(-2, 2), special and 0 or rnd:NextNumber(-6, 6), isEmpty)
    if isEli then
      nameTag(m, cf, "ELI", TAGC[2])
      local l, rpg, base = notebook(m, cf, -0.68, 0.3, 0, RED)   -- window side (-x): the window's shadow falls across the tallies
      pencil(m, base * CF(0.32, 0.05, 0.05), 20)
      -- his notebook: 41 tallies, and "Tuesday" again and again
      local g = gui(l, Enum.NormalId.Top, 200)
      label(g, "days:", 0.3, 0.08, 0.5, 0.1, INK, Enum.Font.PatrickHand)
      for gi = 0, 8 do
        local gx, gy = 0.2 + (gi % 3) * 0.3, 0.22 + math.floor(gi / 3) * 0.16
        local n = gi < 8 and 4 or 1
        for k = 0, n - 1 do fz(g, 2, gx - 0.075 + k * 0.05, gy, 0.02, 0.1, INK) end
        if gi < 8 then fz(g, 3, gx, gy, 0.26, 0.015, INK, nil, -30) end
      end
      local g2 = gui(rpg, Enum.NormalId.Top, 200)
      for k = 0, 6 do
        fz(g2, 1, 0.5, 0.14 + k * 0.12, 0.9, 0.006, C(150, 170, 200))
        label(g2, "Tuesday", 0.45, 0.09 + k * 0.12, 0.7, 0.09, INK, Enum.Font.PatrickHand)
      end
    elseif isNate then
      nameTag(m, cf, "NATE", TAGC[3])
      local _, _, base = notebook(m, cf, 0.68, 0.3, -6, GRN)
      pencil(m, base * CF(-0.3, 0.05, 0), -15)
      -- his cow eraser (the cow joke)
      local cw = cf * CF(-0.65, DESK_TOP, 0.3) * CFrame.Angles(0, rad(-30), 0)
      P(m, "Cow", V(0.5, 0.28, 0.3), cw * CF(0, 0.22, 0), C(240, 236, 228))
      for _, lx in { -0.18, 0.18 } do for _, lz in { -0.1, 0.1 } do P(m, "CowLeg", V(0.07, 0.08, 0.07), cw * CF(lx, 0.04, lz), C(240, 236, 228)) end end
      P(m, "CowHead", V(0.22, 0.22, 0.22), cw * CF(-0.36, 0.33, 0), C(240, 236, 228))
      P(m, "CowSnout", V(0.06, 0.12, 0.16), cw * CF(-0.5, 0.28, 0), PINK)
      P(m, "CowSpot", V(0.14, 0.12, 0.02), cw * CF(0.08, 0.24, 0.16), INK)
      P(m, "CowSpot", V(0.14, 0.02, 0.12), cw * CF(-0.1, 0.37, 0.02), INK)
      floorBag(m, cf, ORG, 1)
    elseif not isEmpty then
      ni += 1
      nameTag(m, cf, NAMES[ni], TAGC[ni % #TAGC + 1])
      local col = PRIMS[rnd:NextInteger(1, #PRIMS)]
      if rnd:NextNumber() < 0.55 then textbook(m, cf, -0.7, 0.3, rnd:NextNumber(-6, 6), PRIMS[rnd:NextInteger(1, #PRIMS)]) end
      local roll = rnd:NextNumber()
      if roll < 0.45 then
        local _, _, base = notebook(m, cf, 0.68, 0.3, rnd:NextNumber(-8, 8), PRIMS[rnd:NextInteger(1, #PRIMS)])
        pencil(m, base * CF(0.32, 0.05, 0), rnd:NextNumber(-30, 30))
      elseif roll < 0.8 then
        local cs = onTop(m, cf, "PencilCase", V(1.1, 0.28, 0.42), 0.68, 0.3, rnd:NextNumber(-10, 10), PRIMS[rnd:NextInteger(1, #PRIMS)])
        P(m, "Zip", V(1.1, 0.03, 0.05), cs.CFrame * CF(0, 0.155, 0), STEEL_DK)
        pencil(m, cf * CF(0.4, DESK_TOP, -0.18), 75)
      else
        pencil(m, cf * CF(0.4, DESK_TOP, -0.18), 75 + rnd:NextNumber(-10, 10))
      end
      if rnd:NextNumber() < 0.35 then
        cyl(m, "Bottle", 0.38, 0.95, cf * CF(1.1, DESK_TOP + 0.475, -0.6), PRIMS[rnd:NextInteger(1, #PRIMS)])
        cyl(m, "BottleCap", 0.28, 0.16, cf * CF(1.1, DESK_TOP + 1.03, -0.6), INK)
      end
      local b = rnd:NextNumber()
      if b < 0.4 then chairBag(m, cc, col) elseif b < 0.7 then floorBag(m, cf, col, c >= 4 and -1 or 1) end
    end
  end
  task.wait()
end
-- the paper plane, landed in the aisle (moveable model)
local pr = G("Props")
local pp = G("PaperPlane", pr)
local pcf = CF(at(10.2, -3.6, 0.3)) * CFrame.Angles(0, rad(35), 0) * CFrame.Angles(0, 0, rad(6))
pp.PrimaryPart = Wd(pp, "Wing", V(0.03, 0.55, 1.4), pcf * CF(-0.275, 0, 0) * CFrame.Angles(0, 0, rad(90)), PAPER)
Wd(pp, "Wing", V(0.03, 0.55, 1.4), pcf * CF(0.275, 0, 0) * CFrame.Angles(0, 0, rad(-90)), PAPER)
Wd(pp, "Keel", V(0.04, 0.25, 1.2), pcf * CF(0, -0.125, 0.1) * CFrame.Angles(0, 0, rad(180)), C(232, 228, 214))
task.wait()

-- ===== back wall: bookcase, cubbies + coat hooks, drawings board, library shelf, sink corner, bins, alphabet =====
local bk = G("Back")
-- bookcase (window corner)
local bc = G("Bookcase", bk)
for _, x in { -21.425, -16.575 } do P(bc, "Side", V(0.15, 5.6, 1.4), CF(at(x, 17.1, 2.8)), HONEY) end
P(bc, "Top", V(5, 0.15, 1.4), CF(at(-19, 17.1, 5.675)), HONEY)
P(bc, "Back", V(4.7, 5.6, 0.08), CF(at(-19, 17.76, 2.8)), HONEY_DK)
for _, y in { 0.06, 1.9, 3.75 } do
  P(bc, "Shelf", V(4.7, 0.12, 1.4), CF(at(-19, 17.1, y)), HONEY)
  local x = -21.3
  while x < -16.95 do
    local w, h = rnd:NextNumber(0.25, 0.42), rnd:NextNumber(1.05, 1.5)
    if x + w > -16.7 then break end
    if rnd:NextNumber() < 0.08 then x += 0.35 else
      P(bc, "Book", V(w, h, 1.0), CF(at(x + w / 2, 17.15, y + 0.06 + h / 2)), PRIMS[rnd:NextInteger(1, #PRIMS)])
      x += w + 0.03
    end
  end
end
cyl(bc, "Basket", 1.4, 0.8, CF(at(-20.2, 17.1, 6.15)), C(196, 150, 96))
cyl(bc, "TopPot", 0.8, 0.7, CF(at(-17.8, 17.1, 6.1)), C(196, 112, 72))
for k = 1, 3 do ball(bc, "Leaves", 0.7, CF(at(-17.8 + (k - 2) * 0.25, 17.1, 6.65 + (k % 2) * 0.2)), C(76, 150, 84)) end
-- cubbies with backpacks, lunchboxes and hoodies
local cb = G("Cubbies", bk)
P(cb, "Plinth", V(12, 0.3, 1.4), CF(at(-8, 17.1, 0.15)), HONEY_DK)
for _, x in { -13.94, -2.06 } do P(cb, "Side", V(0.12, 4.5, 1.5), CF(at(x, 17.05, 2.55)), HONEY) end
for _, y in { 0.35, 1.85, 3.35, 4.75 } do P(cb, "Board", V(11.76, 0.1, 1.44), CF(at(-8, 17.02, y)), HONEY) end
P(cb, "BackPanel", V(11.76, 4.5, 0.06), CF(at(-8, 17.77, 2.55)), HONEY_DK)
local ci = 0
for row = 0, 2 do
  local ylo = 0.4 + row * 1.5
  for k = 1, 7 do P(cb, "Divider", V(0.08, 1.4, 1.44), CF(at(-13.88 + k * 1.47, 17.02, ylo + 0.7)), HONEY) end
  local _, sg = carrier(cb, "NameStrip", V(11.76, 0.16, 0.02), CF(at(-8, 16.29, ylo + 1.4)), Enum.NormalId.Front, 150)
  sg.Parent.Transparency = 0; sg.Parent.Color = PAPER
  for k = 1, 8 do
    ci += 1
    local cx = -13.88 + (k - 0.5) * 1.47
    label(sg, NAMES[(ci - 1) % #NAMES + 1], (k - 0.5) / 8, 0.5, 0.9 / 8, 0.9, INK, Enum.Font.GothamBold)
    local r = rnd:NextNumber()
    local col = PRIMS[rnd:NextInteger(1, #PRIMS)]
    if r < 0.45 then
      P(cb, "Backpack", V(1.05, 0.85, 0.75), CF(at(cx, 17.2, ylo + 0.425)), col)
      P(cb, "BagPocket", V(0.75, 0.42, 0.12), CF(at(cx, 16.765, ylo + 0.3)), col:Lerp(C(0, 0, 0), 0.15))
    elseif r < 0.62 then
      P(cb, "Lunchbox", V(0.95, 0.65, 0.45), CF(at(cx, 17.3, ylo + 0.325)), col)
      P(cb, "LunchHandle", V(0.5, 0.08, 0.1), CF(at(cx, 17.3, ylo + 0.69)), INK)
    elseif r < 0.8 then
      P(cb, "Hoodie", V(1.05, 0.3, 1.0), CF(at(cx, 17.1, ylo + 0.15)) * CFrame.Angles(0, rad(rnd:NextNumber(-6, 6)), 0), col)
    else
      for j = 0, 1 do P(cb, "Book", V(0.18, 0.9, 0.7), CF(at(cx - 0.3 + j * 0.2, 17.2, ylo + 0.45)), PRIMS[rnd:NextInteger(1, #PRIMS)]) end
    end
  end
end
P(cb, "HookRail", V(12, 0.4, 0.12), CF(at(-8, 17.94, 7.0)), HONEY)
for k = 0, 7 do
  local hx = -13.25 + k * 1.5
  P(cb, "Hook", V(0.1, 0.1, 0.4), CF(at(hx, 17.68, 6.9)), STEEL_DK)
  P(cb, "HookTip", V(0.1, 0.22, 0.08), CF(at(hx, 17.44, 7.01)), STEEL_DK)
  if k ~= 2 and k ~= 5 and k ~= 7 then
    local col = ({ RED, SKY, GRN, ORG, PURP, BLUE, YEL, PINK })[k + 1]
    P(cb, "Hood", V(0.8, 0.5, 0.42), CF(at(hx, 17.55, 6.7)), col)
    P(cb, "Jacket", V(1.2, 1.6, 0.34), CF(at(hx, 17.6, 5.65)), col)
    for _, s in { -1, 1 } do P(cb, "Sleeve", V(0.28, 1.3, 0.3), CF(at(hx + s * 0.74, 17.6, 5.75)), col:Lerp(C(0, 0, 0), 0.1)) end
  end
end
-- kids' drawings of the sun
local bb = G("Drawings", bk)
P(bb, "Cork", V(12, 5, 0.12), CF(at(6, Z1 - 0.06, 6.9)), CORK, M.Fabric)
for _, y in { 9.525, 4.275 } do P(bb, "Border", V(12.5, 0.25, 0.14), CF(at(6, 17.93, y)), RED) end
for _, x in { -0.125, 12.125 } do P(bb, "Border", V(0.25, 5.5, 0.14), CF(at(x, 17.93, 6.9)), RED) end
local hd = P(bb, "Header", V(6, 0.8, 0.03), CF(at(6, 17.865, 8.85)), YEL)
label(gui(hd, Enum.NormalId.Front, 40), "OUR SUNNY DAYS!", 0.5, 0.5, 0.94, 0.86, RED, Enum.Font.FredokaOne)
for i = 0, 9 do
  local x, y = 1.3 + (i % 5) * 2.35, (i < 5) and 7.4 or 5.45
  local pa = P(bb, "Drawing", V(1.5, 1.8, 0.02), CF(at(x, 17.87, y)) * CFrame.Angles(0, 0, rad(rnd:NextNumber(-4, 4))), PAPER)
  ball(bb, "Pin", 0.14, CF(at(x, 17.84, y + 0.78)), PRIMS[i % #PRIMS + 1])
  local g = gui(pa, Enum.NormalId.Front, 60)
  local Wc, Hc = 1.5, 1.8
  fz(g, 1, 0.5, 0.9, 1, 0.2, GRN)
  sunArt(g, Wc, Hc, (i % 2 == 0) and 0.45 or 1.05, 0.45, 0.26, (i % 4 == 3) and ORG or YEL, 8, true, (i % 3 ~= 1) and INK or nil)
  local kind = i % 3
  if kind == 0 then
    fz(g, 1, 0.5, 1.12 / Hc, 0.38 / Wc, 0.38 / Hc, BROWN, nil, 45)
    fz(g, 2, 0.5, 1.38 / Hc, 0.5 / Wc, 0.4 / Hc, RED)
    fz(g, 3, 0.5, 1.48 / Hc, 0.14 / Wc, 0.2 / Hc, BROWN)
  elseif kind == 1 then
    fz(g, 1, 0.75 / Wc, 1.3 / Hc, 0.08 / Wc, 0.4 / Hc, BROWN)
    fz(g, 2, 0.75 / Wc, 1.0 / Hc, 0.45 / Wc, 0.45 / Hc, C(60, 150, 70), 0.5)
  else
    fz(g, 2, 0.75 / Wc, 0.95 / Hc, 0.2 / Wc, 0.2 / Hc, C(240, 200, 160), 0.5)
    fz(g, 2, 0.75 / Wc, 1.2 / Hc, 0.04 / Wc, 0.32 / Hc, INK)
    fz(g, 2, 0.75 / Wc, 1.12 / Hc, 0.36 / Wc, 0.04 / Hc, INK)
    fz(g, 2, 0.69 / Wc, 1.46 / Hc, 0.04 / Wc, 0.22 / Hc, INK, nil, 20)
    fz(g, 2, 0.81 / Wc, 1.46 / Hc, 0.04 / Wc, 0.22 / Hc, INK, nil, -20)
  end
  label(g, "by " .. NAMES[(i * 3) % #NAMES + 1], 0.5, 0.92, 0.8, 0.1, PAPER, Enum.Font.PatrickHand).ZIndex = 4
end
-- low library shelf under the drawings, book tubs on top
local ls = G("LibraryShelf", bk)
P(ls, "Body", V(7, 2.2, 1.2), CF(at(4.5, 17.2, 1.1)), HONEY)
for k = 0, 5 do
  P(ls, "BinFront", V(1.6, 0.8, 0.05), CF(at(1.9 + (k % 3) * 2.6, 16.575, (k >= 3) and 1.6 or 0.6)), PRIMS[k + 1])
  local tx = 1.3 + k * 1.1
  P(ls, "Tub", V(1.0, 0.55, 0.9), CF(at(tx, 17.2, 2.475)), PRIMS[(k + 3) % #PRIMS + 1])
  for j = 0, 1 do P(ls, "TubBook", V(0.8, 0.5, 0.1), CF(at(tx, 17.0 + j * 0.3, 2.65)) * CFrame.Angles(rad(-8), 0, 0), PRIMS[(k + j) % #PRIMS + 1]) end
end
-- sink corner
local sk = G("Sink", bk)
P(sk, "Cabinet", V(7, 2.8, 2), CF(at(18, 16.8, 1.6)), HONEY)
P(sk, "Kick", V(6.8, 0.2, 1.8), CF(at(18, 16.9, 0.1)), RUBBER)
P(sk, "Counter", V(7.2, 0.2, 2.1), CF(at(18, 16.75, 3.1)), C(196, 214, 206))
P(sk, "Backsplash", V(7.2, 1.0, 0.2), CF(at(18, 17.9, 3.7)), MINT)
for _, x in { 15.85, 18, 20.15 } do
  P(sk, "CabDoor", V(2.1, 2.5, 0.05), CF(at(x, 15.775, 1.6)), HONEY_LT)
  P(sk, "CabHandle", V(0.08, 0.5, 0.06), CF(at(x + 0.8, 15.72, 2.2)), STEEL)
end
P(sk, "SinkRim", V(2.2, 0.04, 1.5), CF(at(17.2, 16.7, 3.22)), STEEL, M.Metal)
P(sk, "SinkBowl", V(1.9, 0.02, 1.2), CF(at(17.2, 16.7, 3.25)), STEEL_DK, M.Metal)
cyl(sk, "Faucet", 0.15, 0.7, CF(at(17.2, 17.6, 3.55)), STEEL, M.Metal)
P(sk, "Spout", V(0.12, 0.12, 0.6), CF(at(17.2, 17.3, 3.86)), STEEL, M.Metal)
for _, x in { 16.8, 17.6 } do P(sk, "Tap", V(0.12, 0.12, 0.25), CF(at(x, 17.6, 3.3)), STEEL, M.Metal) end
cyl(sk, "Soap", 0.3, 0.5, CF(at(18.8, 17.4, 3.45)), PINK)
P(sk, "SoapPump", V(0.08, 0.12, 0.25), CF(at(18.8, 17.35, 3.76)), PAPER)
P(sk, "TowelBox", V(1.4, 1.5, 0.6), CF(at(20.5, 17.7, 5.2)), C(226, 220, 204))
P(sk, "Towel", V(0.9, 0.3, 0.05), CF(at(20.5, 17.38, 4.5)), PAPER)
do
  local _, g = poster(sk, "B", 16.5, 5.4, 2.4, 1.2, SKY)
  label(g, "WASH YOUR HANDS!", 0.5, 0.5, 0.9, 0.6, INK, Enum.Font.FredokaOne)
end
-- bins
cyl(bk, "TrashCan", 1.3, 2.0, CF(at(12.9, 16.9, 1.0)), STEEL)
cyl(bk, "TrashRim", 1.36, 0.12, CF(at(12.9, 16.9, 2.06)), INK)
P(bk, "Recycle", V(1.3, 1.8, 1.3), CF(at(11.2, 17.0, 0.9)), BLUE)
P(bk, "RecycleLid", V(1.36, 0.12, 1.36), CF(at(11.2, 17.0, 1.86)), C(40, 80, 160))
-- alphabet strip along the top of the back wall
do
  local _, g = poster(bk, "B", 0, 12.6, 40, 1.1, PAPER, 30, "Alphabet")
  for i = 1, 26 do
    fz(g, 1, (i - 0.5) / 26, 0.5, 0.9 / 26, 0.86, PRIMS[(i - 1) % 6 + 1])
    label(g, string.char(64 + i) .. string.char(96 + i), (i - 0.5) / 26, 0.5, 0.8 / 26, 0.8, PAPER, Enum.Font.FredokaOne).ZIndex = 2
  end
end
task.wait()

-- ===== door wall (+X): the open door, casings, sharpener, calendar (every day TUE), banner, number line =====
local dw = G("DoorWall")
for _, side in { { X1 - 0.06 }, { X1 + 1.06 } } do
  local x = side[1]
  P(dw, "Casing", V(0.12, 7.95, 0.35), CF(at(x, DZ0 - 0.175, 3.975)), MINT_DK)
  P(dw, "Casing", V(0.12, 7.95, 0.35), CF(at(x, DZ1 + 0.175, 3.975)), MINT_DK)
  P(dw, "CasingHead", V(0.12, 0.35, 4.2), CF(at(x, (DZ0 + DZ1) / 2, 7.775)), MINT_DK)
end
local dr = G("Door", root)
local OPEN = 95
local hinge = CF(at(X1 + 1, DZ0 + 0.1, 0))
local dcf = hinge * CFrame.Angles(0, rad(OPEN), 0)
local function dp(n, s, off, c, mt) return P(dr, n, s, dcf * CF(off), c, mt) end
dr.PrimaryPart = dp("Slab", V(0.2, 3.95, 3.3), V(-0.1, 2.025, 1.65), HONEY, M.Wood)
dp("Slab", V(0.2, 0.85, 3.3), V(-0.1, 7.025, 1.65), HONEY, M.Wood)
dp("Slab", V(0.2, 2.6, 2.2), V(-0.1, 5.3, 1.1), HONEY, M.Wood)
dp("Slab", V(0.2, 2.6, 0.5), V(-0.1, 5.3, 3.05), HONEY, M.Wood)
local dg = dp("DoorGlass", V(0.06, 2.6, 0.6), V(-0.1, 5.3, 2.5), C(200, 226, 236), M.Glass); dg.Transparency = 0.5
for _, s in { 1, -1 } do
  local fx = s > 0 and 0 or -0.2
  dp("Rose", V(0.08, 0.3, 0.3), V(fx + s * 0.04, 3.5, 2.95), STEEL, M.Metal)
  dp("Lever", V(0.1, 0.1, 0.5), V(fx + s * 0.13, 3.5, 2.75), STEEL, M.Metal)
  dp("KickPlate", V(0.02, 0.8, 3.1), V(fx + s * 0.01, 0.5, 1.65), STEEL, M.Metal)
end
for _, y in { 1, 4, 6.8 } do dp("Hinge", V(0.12, 0.4, 0.12), V(0, y, -0.04), STEEL_DK, M.Metal) end
dr.WorldPivot = dcf
dr:SetAttribute("OpenDegrees", OPEN)
-- light switch, fire-exit map, pencil sharpener
P(dw, "Switch", V(0.06, 0.5, 0.3), CF(at(X1 - 0.03, -7.2, 3.9)), OFFW)
P(dw, "Toggle", V(0.06, 0.12, 0.06), CF(at(X1 - 0.08, -7.2, 3.95)), OFFW)
do
  local _, g = poster(dw, "D", -5.6, 6.5, 1.6, 2, PAPER)
  label(g, "FIRE EXIT", 0.5, 0.1, 0.9, 0.14, RED, Enum.Font.GothamBlack)
  local mp = fz(g, 1, 0.5, 0.55, 0.8, 0.6, PAPER); stroke(mp, INK, 2)
  fz(g, 2, 0.5, 0.55, 0.6, 0.04, RED); fz(g, 2, 0.78, 0.55, 0.12, 0.08, RED, nil, 45)
end
local SP = at(X1, -3.6, 3.8)
P(dw, "SharpPlate", V(0.06, 0.7, 0.9), CF(SP + V(-0.03, 0, 0)), STEEL_DK)
P(dw, "Sharpener", V(0.5, 0.55, 0.7), CF(SP + V(-0.31, 0, 0)), C(150, 150, 160), M.Metal)
P(dw, "SharpDrum", V(0.6, 0.5, 0.5), CF(SP + V(-0.36, -0.36, 0)), C(220, 220, 226), nil, Enum.PartType.Cylinder)
P(dw, "SharpHole", V(0.02, 0.1, 0.1), CF(SP + V(-0.57, 0.08, 0)), INK)
P(dw, "Crank", V(0.06, 0.45, 0.06), CF(SP + V(-0.31, 0.05, 0.4)), STEEL_DK, M.Metal)
ball(dw, "CrankKnob", 0.16, CF(SP + V(-0.31, -0.2, 0.46)), RED)
-- calendar: every day of the month says TUE
do
  local _, g = poster(dw, "D", 2.5, 7.2, 5, 4.4, PAPER)
  fz(g, 1, 0.5, 0.08, 1, 0.16, RED)
  label(g, SIGNS.month, 0.5, 0.08, 0.6, 0.12, PAPER, Enum.Font.FredokaOne).ZIndex = 2
  for c = 0, 6 do label(g, "TUE", (c + 0.5) / 7, 0.21, 0.8 / 7, 0.06, RED, Enum.Font.GothamBold) end
  for r = 0, 4 do
    for c = 0, 6 do
      local cell = fz(g, 1, (c + 0.5) / 7, 0.27 + (r + 0.5) * 0.14, 1 / 7, 0.14, PAPER); stroke(cell, C(170, 170, 176), 1)
      label(g, "TUE", (c + 0.5) / 7, 0.27 + (r + 0.5) * 0.14, 0.7 / 7, 0.07, INK, Enum.Font.GothamBold).ZIndex = 2
      if (r * 7 + c) % 9 == 4 then fz(g, 3, (c + 0.8) / 7, 0.27 + (r + 0.25) * 0.14, 0.025, 0.028, YEL, 0.5) end
    end
  end
end
-- banner
do
  local _, g = poster(dw, "D", 11.5, 10.6, 8.5, 1.6, MINT)
  label(g, "EYES ON YOUR OWN WORK", 0.5, 0.5, 0.72, 0.62, INK, Enum.Font.GothamBlack)
  eyeArt(g, 8.5, 1.6, 0.6, 0.8, 0.9, BLUE); eyeArt(g, 8.5, 1.6, 7.9, 0.8, 0.9, BLUE)
end
-- number line along the top of the door wall
do
  local _, g = poster(dw, "D", 5, 12.6, 22, 0.9, PAPER, 30, "NumberLine")
  for i = 0, 20 do
    fz(g, 1, (i + 0.5) / 21, 0.5, 0.6 / 21, 0.8, PRIMS[i % 6 + 1], 0.5)
    label(g, tostring(i), (i + 0.5) / 21, 0.5, 0.5 / 21, 0.6, PAPER, Enum.Font.FredokaOne).ZIndex = 2
  end
end
task.wait()

-- ===== corridor (x 23..35, z -30..30): lockers, bulletin board, water fountain, other rooms' doors, exit, trophies =====
local co = G("Corridor")
local CX0, CX1, CZ0, CZ1, CH = X1 + 1, X1 + 13, -30, 30, 12
for i = 0, 2 do
  for j = 0, 14 do
    local tl = P(co, "FloorTile", V(4, 1, 4), CF(at(CX0 + 2 + i * 4, CZ0 + 2 + j * 4, -0.5)), (i + j) % 2 == 0 and FLOOR_A or FLOOR_B, M.Marble)
    tl.Reflectance = 0.04
  end
end
P(co, "Ceiling", V(12, 1, 60), CF(at(CX0 + 6, 0, CH + 0.5)), CEIL, M.Plaster)
P(co, "NearWallS", V(1, CH, 12), CF(at(X1 + 0.5, -24, CH / 2)), CREAM)
P(co, "NearWallN", V(1, CH, 12), CF(at(X1 + 0.5, 24, CH / 2)), CREAM)
P(co, "FarWall", V(1, CH, 62), CF(at(CX1 + 0.5, 0, CH / 2)), CREAM)
P(co, "EndWallS", V(12, CH, 1), CF(at(CX0 + 6, CZ0 - 0.5, CH / 2)), CREAM)
P(co, "EndWallN", V(12, CH, 1), CF(at(CX0 + 6, CZ1 + 0.5, CH / 2)), CREAM)
for _, x in { CX0 + 0.03, CX1 - 0.03 } do P(co, "Stripe", V(0.06, 0.4, 60), CF(at(x, 0, 8.6)), MINT_DK) end
for z = -26, 26, 8.6667 do
  P(co, "PanelFrame", V(2.4, 0.08, 4), CF(at(CX0 + 6, z, CH - 0.04)), OFFW)
  local df = P(co, "Diffuser", V(2.0, 0.04, 3.6), CF(at(CX0 + 6, z, CH - 0.1)), C(222, 226, 218), M.Neon)
  local sl = Instance.new("SurfaceLight"); sl.Face = Enum.NormalId.Bottom; sl.Color = C(255, 248, 236); sl.Brightness = 0.45
  sl.Range = 12; sl.Angle = 120; sl.Shadows = false; sl.Parent = df
end
local LOCK, LOCKD = C(70, 122, 206), C(50, 96, 178)
local function lockers(face, s, z0, n)
  local len = n * 1.4
  local zc = z0 + len / 2
  P(co, "LockerKick", V(1.4, 0.4, len), CF(at(face + s * 0.7, zc, 0.2)), RUBBER)
  P(co, "LockerBody", V(1.5, 6.0, len), CF(at(face + s * 0.75, zc, 3.4)), LOCKD)
  P(co, "LockerCap", V(1.55, 0.1, len), CF(at(face + s * 0.775, zc, 6.45)), STEEL_DK)
  for k = 0, n - 1 do
    local z = z0 + 0.7 + k * 1.4
    P(co, "LockerDoor", V(0.06, 5.5, 1.3), CF(at(face + s * 1.53, z, 3.4)), LOCK)
    P(co, "LockerVent", V(0.02, 0.45, 0.85), CF(at(face + s * 1.57, z, 5.55)), C(40, 60, 110))
    P(co, "LockerHandle", V(0.08, 0.55, 0.14), CF(at(face + s * 1.6, z + 0.45, 3.3)), STEEL, M.Metal)
  end
end
lockers(CX0, 1, -17.6, 3); lockers(CX0, 1, 5, 9)
lockers(CX1, -1, -29.6, 24); lockers(CX1, -1, 10.2, 13)
local function sideDoor(x, z, s, room)
  P(co, "Door", V(0.2, 7.4, 3.3), CF(at(x + s * 0.1, z, 3.7)), HONEY, M.Wood)
  local g = P(co, "DoorGlass", V(0.04, 2.2, 0.7), CF(at(x + s * 0.21, z + 0.9, 5.0)), C(60, 78, 92), M.Glass); g.Transparency = 0.15
  P(co, "Handle", V(0.16, 0.12, 0.5), CF(at(x + s * 0.28, z - 1.2, 3.5)), STEEL, M.Metal)
  for _, dz in { -1.8, 1.8 } do P(co, "Casing", V(0.12, 7.75, 0.3), CF(at(x + s * 0.06, z + dz, 3.875)), MINT_DK) end
  P(co, "CasingHead", V(0.12, 0.3, 3.9), CF(at(x + s * 0.06, z, 7.6)), MINT_DK)
  local pl = P(co, "RoomPlate", V(0.05, 0.6, 1.4), CF(at(x + s * 0.025, z - 2.6, 5.6)), BLUE)
  label(gui(pl, s > 0 and Enum.NormalId.Right or Enum.NormalId.Left, 60), room, 0.5, 0.5, 0.9, 0.8, PAPER, Enum.Font.GothamBold)
end
sideDoor(CX0, -24, 1, "ROOM 6"); sideDoor(CX0, 24, 1, "ROOM 9"); sideDoor(CX1, 7.75, -1, "ROOM 8")
do
  local pl = P(co, "RoomPlate", V(0.05, 0.9, 1.3), CF(at(CX0 + 0.025, -12.7, 5.6)), BLUE)
  local g = gui(pl, Enum.NormalId.Right, 60)
  label(g, SIGNS.room, 0.5, 0.3, 0.9, 0.42, PAPER, Enum.Font.GothamBold)
  label(g, SIGNS.teacher, 0.5, 0.75, 0.9, 0.36, PAPER, Enum.Font.GothamBold)
end
-- corridor bulletin board (near wall, z -6.6..0.4)
P(co, "Cork", V(0.12, 3.4, 7), CF(at(CX0 + 0.06, -3.1, 5.6)), CORK, M.Fabric)
for _, y in { 7.425, 3.775 } do P(co, "Border", V(0.14, 0.25, 7.5), CF(at(CX0 + 0.07, -3.1, y)), BLUE) end
for _, z in { -6.725, 0.525 } do P(co, "Border", V(0.14, 3.65, 0.25), CF(at(CX0 + 0.07, z, 5.6)), BLUE) end
for k, f in { { "BAKE SALE\nFRIDAY!", ORG, -5.6, 6.3 }, { "PICTURE DAY\nSMILE!", SKY, -3.6, 6.5 }, { "SPIRIT WEEK\nHAT DAY", YEL, -1.5, 6.2 },
  { "LOST:\nBLUE HOODIE", PAPER, -4.7, 4.6 }, { "CHESS CLUB\n3:15", C(184, 226, 200), -2.4, 4.6 } } do
  local fl2 = P(co, "Flyer", V(0.02, 1.3, 1.6), CF(at(CX0 + 0.13, f[3], f[4])) * CFrame.Angles(rad(rnd:NextNumber(-4, 4)), 0, 0), f[2])
  local t2 = label(gui(fl2, Enum.NormalId.Right, 40), f[1], 0.5, 0.5, 0.9, 0.8, INK, Enum.Font.FredokaOne); t2.TextWrapped = true
  ball(co, "Pin", 0.14, CF(at(CX0 + 0.13, f[3], f[4] + 0.6)), RED)
end
-- water fountain
P(co, "Fountain", V(1.0, 0.7, 1.4), CF(at(CX0 + 0.5, 2.6, 3.0)), STEEL, M.Metal)
P(co, "FountainBowl", V(0.7, 0.02, 1.0), CF(at(CX0 + 0.55, 2.6, 3.36)), STEEL_DK, M.Metal)
cyl(co, "Bubbler", 0.1, 0.12, CF(at(CX0 + 0.4, 2.6, 3.43)), STEEL, M.Metal)
P(co, "FountainButton", V(0.06, 0.2, 0.3), CF(at(CX0 + 1.03, 2.6, 3.0)), C(220, 60, 50))
P(co, "FountainApron", V(0.5, 0.9, 1.0), CF(at(CX0 + 0.25, 2.6, 2.2)), STEEL_DK, M.Metal)
-- south end: trophy case + school banner (the Maple Creek Sunbeams)
local TZ = CZ0
P(co, "TrophyBase", V(7, 1.4, 1.4), CF(at(29, TZ + 0.7, 0.7)), HONEY_DK)
P(co, "TrophyBack", V(7, 2.6, 0.1), CF(at(29, TZ + 0.05, 2.7)), C(60, 70, 120))
P(co, "TrophyTop", V(7, 0.2, 1.4), CF(at(29, TZ + 0.7, 4.1)), HONEY_DK)
for _, x in { 25.575, 32.425 } do P(co, "TrophySide", V(0.15, 2.6, 1.4), CF(at(x, TZ + 0.7, 2.7)), HONEY_DK) end
P(co, "TrophyShelf", V(6.7, 0.08, 1.2), CF(at(29, TZ + 0.65, 2.7)), PAPER)
local tg = P(co, "TrophyGlass", V(6.7, 2.6, 0.05), CF(at(29, TZ + 1.375, 2.7)), C(206, 228, 238), M.Glass); tg.Transparency = 0.7
for k = 0, 5 do
  local bx, by = 26.4 + (k % 3) * 2.6, (k < 3) and 1.4 or 2.74
  local GOLD = C(222, 182, 70)
  P(co, "TrophyFoot", V(0.45, 0.2, 0.45), CF(at(bx, TZ + 0.7, by + 0.1)), INK)
  cyl(co, "TrophyStem", 0.12, 0.35, CF(at(bx, TZ + 0.7, by + 0.375)), GOLD, M.Metal)
  cyl(co, "TrophyCup", 0.45, 0.4, CF(at(bx, TZ + 0.7, by + 0.75)), GOLD, M.Metal)
end
do
  local bn =P(co, "Banner", V(10, 3, 0.05), CF(at(29, CZ0 + 0.025, 8.2)), C(250, 226, 130))
  local bg2 = gui(bn, Enum.NormalId.Back, 40)
  sunArt(bg2, 10, 3, 1.6, 1.5, 0.75, ORG, 12, true, INK)
  label(bg2, "GO SUNBEAMS!", 0.6, 0.38, 0.7, 0.42, RED, Enum.Font.FredokaOne)
  label(bg2, "MAPLE CREEK MIDDLE SCHOOL", 0.6, 0.78, 0.7, 0.2, INK, Enum.Font.GothamBold)
end
-- north end: exit doors
for _, x in { 27.8, 30.2 } do
  P(co, "ExitDoor", V(2.4, 7.4, 0.15), CF(at(x, CZ1 - 0.075, 3.7)), BLUE)
  P(co, "PushBar", V(1.8, 0.18, 0.18), CF(at(x, CZ1 - 0.24, 3.5)), STEEL, M.Metal)
  local eg = P(co, "ExitGlass", V(0.9, 2.2, 0.02), CF(at(x, CZ1 - 0.16, 5.2)), C(60, 78, 92), M.Glass); eg.Transparency = 0.15
end
for _, x in { 26.45, 31.55 } do P(co, "ExitCasing", V(0.3, 7.8, 0.12), CF(at(x, CZ1 - 0.06, 3.9)), MINT_DK) end
P(co, "ExitCasingHead", V(5.4, 0.3, 0.12), CF(at(29, CZ1 - 0.06, 7.65)), MINT_DK)
local ex = P(co, "ExitSign", V(2.2, 0.8, 0.3), CF(at(29, CZ1 - 0.15, 9.0)), PAPER)
local eg2 = gui(ex, Enum.NormalId.Front, 40); eg2.LightInfluence = 0
label(eg2, "EXIT", 0.5, 0.5, 0.8, 0.8, RED, Enum.Font.GothamBlack)
task.wait()

-- ===== outside the windows: schoolyard, hedge, swings, flagpole, fence, street, houses, trees =====
-- shadow note: everything tall is kept off the straight-out line from the windows (z -15..15) or beyond x -70, so a
-- sun low from -X throws a clean mullion shadow into the room.
do
local out = G("Outside")
local GY = -0.6
local LEAF = { C(76, 150, 84), C(92, 164, 90), C(66, 136, 78) }
P(out, "Lawn", V(260, 1, 320), CF(at(X0 - 1 - 130, 0, GY - 0.5)), C(120, 178, 96), M.Grass)
P(out, "Walkway", V(5, 0.3, 120), CF(at(X0 - 3.5, 0, GY + 0.15)), C(206, 200, 186), M.Concrete)
for z = -42, 42, 6.5 do P(out, "Hedge", V(2.2, 2.2, 5.6), CF(at(X0 - 8, z, GY + 1.1)), C(70, 140, 80)) end
-- swing set
local sw = G("Swings", out)
for _, z in { -9, 1 } do
  for _, s in { -1, 1 } do P(sw, "SwingLeg", V(0.3, 9.2, 0.3), CF(at(-52 + s * 0.72, z, GY + 4.4)) * CFrame.Angles(0, 0, rad(s * 9)), RED, M.Metal) end
end
P(sw, "SwingBar", V(0.4, 0.4, 10.6), CF(at(-52, -4, GY + 8.95)), YEL, M.Metal)
for _, z in { -6.5, -1.5 } do
  for _, dz in { -0.55, 0.55 } do P(sw, "Chain", V(0.06, 6.2, 0.06), CF(at(-52, z + dz, GY + 5.65)), STEEL_DK, M.Metal) end
  P(sw, "SwingSeat", V(0.6, 0.15, 1.4), CF(at(-52, z, GY + 2.5)), INK)
end
-- picnic table and bike rack
local pt = G("PicnicTable", out)
P(pt, "TableTop", V(3, 0.2, 6), CF(at(-38, 18, GY + 2.6)), HONEY, M.WoodPlanks)
for _, s in { -1, 1 } do
  P(pt, "Bench", V(1, 0.2, 6), CF(at(-38 + s * 2.1, 18, GY + 1.5)), HONEY, M.WoodPlanks)
  for _, dz in { -2.4, 2.4 } do P(pt, "TableLeg", V(0.25, 2.5, 0.25), CF(at(-38 + s * 0.9, 18 + dz, GY + 1.25)), HONEY_DK) end
end
local br = G("BikeRack", out)
P(br, "Rack", V(0.2, 1.6, 7), CF(at(-31, -22, GY + 0.8)), STEEL, M.Metal)
for k, col in { RED, BLUE } do
  local z = -24 + k * 2.5
  for _, o in { -1, 1 } do P(br, "Wheel", V(0.2, 2.1, 2.1), CF(at(-31.6 + o * 1.3, z, GY + 1.05)) * CFrame.Angles(0, math.pi / 2, 0), C(30, 30, 32), M.Rubber, Enum.PartType.Cylinder) end
  P(br, "BikeFrame", V(2.6, 0.2, 0.2), CF(at(-31.6, z, GY + 1.6)), col, M.Metal)
  P(br, "BikeSeat", V(0.7, 0.2, 0.35), CF(at(-32.2, z, GY + 2.2)), INK, M.Leather)
  P(br, "Bars", V(0.2, 0.2, 1.4), CF(at(-30.5, z, GY + 2.4)), STEEL_DK, M.Metal)
end
-- flagpole (off to the side so its shadow misses the windows)
local fp = G("Flagpole", out)
P(fp, "FlagBase", V(3, 0.8, 3), CF(at(-46, 36, GY + 0.4)), C(190, 184, 172), M.Concrete)
cyl(fp, "Pole", 0.6, 30, CF(at(-46, 36, GY + 15.8)), STEEL, M.Metal)
ball(fp, "PoleTop", 0.9, CF(at(-46, 36, GY + 31.1)), C(214, 176, 70), M.Metal)
P(fp, "Rope", V(0.05, 29, 0.05), CF(at(-45.65, 36, GY + 15.5)), PAPER)
for k = 1, 2 do
  local fx = -46 + (k - 0.5) * 2.6 * -0.9
  local sl = P(fp, "Flag", V(2.6, 3.4, 0.05), CF(at(fx, 36 + (k - 1) * 0.6, GY + 27.6 - (k - 1) * 0.2)) * CFrame.Angles(0, rad(k == 1 and 8 or -14), 0), PAPER)
  for _, face in { Enum.NormalId.Front, Enum.NormalId.Back } do
    local g = gui(sl, face, 20)
    for i = 0, 12, 2 do fz(g, 2, 0.5, (i + 0.5) / 13, 1, 1 / 13, RED) end
    if k == 1 then fz(g, 3, 0.5, 3.5 / 13, 1, 7 / 13, C(40, 60, 140)) end
  end
end
-- chain-link fence, street, sidewalk
for z = -120, 120, 10 do P(out, "FencePost", V(0.35, 5, 0.35), CF(at(-68, z, GY + 2.5)), C(70, 96, 80), M.Metal) end
P(out, "FenceRail", V(0.25, 0.25, 240), CF(at(-68, 0, GY + 4.6)), C(70, 96, 80), M.Metal)
local mesh = P(out, "FenceMesh", V(0.12, 4.4, 240), CF(at(-68, 0, GY + 2.3)), C(90, 120, 100), M.DiamondPlate); mesh.Transparency = 0.55
P(out, "Street", V(14, 0.2, 320), CF(at(-80, 0, GY + 0.1)), C(96, 96, 100), M.Asphalt)
for z = -150, 150, 8 do P(out, "LaneMark", V(0.3, 0.04, 4), CF(at(-80, z, GY + 0.22)), C(236, 210, 90)) end
P(out, "Sidewalk", V(4, 0.3, 320), CF(at(-89, 0, GY + 0.15)), C(206, 200, 186), M.Concrete)
-- houses across the street (facades face +X toward the school)
local SIDING = { C(176, 212, 236), C(246, 224, 160), C(190, 226, 200), C(240, 196, 200), C(226, 214, 192) }
local ROOFC = { C(110, 80, 70), C(80, 90, 110), C(96, 96, 100) }
for i = -3, 3 do
  local hz, hx = i * 32, -104
  local hm = G("House", out)
  local sc = SIDING[(i + 3) % #SIDING + 1]
  P(hm, "Body", V(12, 10, 16), CF(at(hx, hz, GY + 5)), sc, M.WoodPlanks)
  for _, s in { 1, -1 } do Wd(hm, "Roof", V(17, 4, 6.5), CF(at(hx + s * 3.25, hz, GY + 12)) * CFrame.Angles(0, s > 0 and rad(-90) or rad(90), 0), ROOFC[(i + 3) % #ROOFC + 1], M.Slate) end
  P(hm, "Door", V(0.2, 4, 2), CF(at(hx + 6.1, hz - 3, GY + 2)), RED, M.Wood)
  for _, w in { { 3, 3.2 }, { -4, 7.5 }, { 3, 7.5 } } do
    P(hm, "Window", V(0.2, 2, 2.4), CF(at(hx + 6.1, hz + w[1], GY + w[2])), C(90, 110, 130), M.Glass)
    P(hm, "Shutter", V(0.15, 2, 0.5), CF(at(hx + 6.08, hz + w[1] + 1.5, GY + w[2])), C(60, 80, 120))
  end
  P(hm, "Driveway", V(10, 0.2, 5), CF(at(hx + 11, hz + 4.5, GY + 0.1)), C(186, 180, 170), M.Concrete)
end
-- trees: chunky blob crowns
local function tree(x, z, s)
  local tm = G("Tree", out)
  P(tm, "Trunk", V(1.2 * s, 7 * s, 1.2 * s), CF(at(x, z, GY + 3.5 * s)), C(120, 88, 60), M.Wood)
  for k = 1, 6 do
    local q = rnd:NextNumber(3.6, 5.2) * s
    P(tm, "Leaves", V(q, q * 0.8, q), CF(at(x + rnd:NextNumber(-2, 2) * s, z + rnd:NextNumber(-2, 2) * s, GY + (7.5 + rnd:NextNumber(-0.5, 2.5)) * s))
      * CFrame.Angles(rad(rnd:NextNumber(-20, 20)), rad(rnd:NextNumber(0, 90)), rad(rnd:NextNumber(-20, 20))), LEAF[rnd:NextInteger(1, #LEAF)], M.Grass)
  end
end
tree(-40, -42, 1.5); tree(-42, 46, 1.6); tree(-60, -62, 1.4); tree(-60, 64, 1.5)
for _, z in { -80, -48, -16, 16, 48, 80 } do tree(-104, z, rnd:NextNumber(1.4, 1.8)) end
for z = -160, 160, 36 do
  local q = rnd:NextNumber(24, 32)
  P(out, "TreeLine", V(q, q * 0.7, q * 1.3), CF(at(-190, z, GY + q * 0.3)) * CFrame.Angles(0, rad(rnd:NextNumber(0, 40)), 0), LEAF[rnd:NextInteger(1, #LEAF)], M.Grass)
end

end

-- ===== finish: tiny clutter, glass and neon throw no shadows; story attributes; parent =====
for _, d in root:GetDescendants() do
  if d:IsA("BasePart") then
    d.Anchored = true
    if d.Material == M.Glass or d.Material == M.Neon or d.Transparency >= 0.99 or d.Size.Magnitude < 1.2 then d.CastShadow = false end
  end
end
root:SetAttribute("EliSeat", at(COLS[1] + ELI_DX, ROWS[3] + ELI_DZ + 1.95, SEAT_TOP))
root:SetAttribute("EliDesk", at(COLS[1] + ELI_DX, ROWS[3] + ELI_DZ, DESK_TOP))
root:SetAttribute("EmptyDesk", at(COLS[2], ROWS[3], DESK_TOP))
root:SetAttribute("NateSeat", at(COLS[3], ROWS[3] + 1.95, SEAT_TOP))
root:SetAttribute("TeacherSpot", at(2.5, -14.5, 0))
root:SetAttribute("TeacherDesk", at(-14, -12.5, 3.4))
root:SetAttribute("BoardCenter", at(0, Z0 + 0.22, 7))
root:SetAttribute("DoorOut", at(X1 + 4, (DZ0 + DZ1) / 2, 0))
root.Parent = workspace
local parts, lights = 0, 0
for _, d in root:GetDescendants() do if d:IsA("BasePart") then parts += 1 elseif d:IsA("Light") then lights += 1 end end
return string.format("SetClassUS built: %d parts, %d lights", parts, lights)
