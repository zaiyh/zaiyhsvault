-- Maple Creek Middle School cafeteria ("Eyes Down", 2026-12-19): a bright, too-cheerful American school lunchroom where
-- it is always Tuesday and always fish sticks. Built the Old Souls way (lab/stages/3-sets-look.md): smooth painted props,
-- real materials on the big surfaces (marble-look tiles, plaster ceiling, quarry-tile kitchen, cork boards), the same
-- warm palette as the classroom (butter walls, mint + sky-blue accents, honey wood, primary colours), readable story signs
-- (change SIGNS below), every wall + a ceiling, a working kitchen behind the pass-through, a corridor past the doors and
-- a schoolyard + street past the windows.
-- Rebuilds workspace.SetCafeteria. Origin O = (37000, 0, 0), floor top y = 0. Hall interior x -30..30, z -22..22, ceiling 16.
-- Axes: SERVING LINE along the -Z wall (customers face -Z, so their left is -X; the lunch lady stands behind it at z -18.5);
--   KITCHEN behind the -Z wall (x -22..10, z -35..-23, ceiling 12), seen through the pass-through (x -16..-2, y 3.4..7.4)
--   and its door (x 4..7.5); big WINDOWS on the +Z wall (x -26..26, y 3.2..12.2) onto the schoolyard; double doors to a
--   corridor on +X (z -2.4..2.4); vending machine + tray return on -X.
-- Serving line, customer's left to right: tray cart (x -22.4), cutlery, pans FishSticks (x -15.7), TaterTots (-12.9),
--   Peas (-10.1), Corn (-7.3), Mashed (-4.5), MilkCooler (x 1.6), Register (x 5.4), condiment cart (x 9.5, z -13.2).
--   Counter top y 3.0. The fish-stick pan's front-row (+Z, customer side) LEFT-END stick (-X) is the burnt one.
-- Tables: 8 fold-out tables with attached stools, long axis X, columns x = -13 and 13, rows z = -6 1.5 9 16.5. Tops y 3.22,
--   stool tops y 1.9 (same as the classroom desks, so seated R6 legs fit under). Stools at table-local x -4.6 0 4.6 (4.6 apart, zaiyh 2026-12-19),
--   z +-2.4. Eli + Nate share "EliTable" (column x -13, last row, by the windows).
-- Attributes on the SetCafeteria model (Vector3, world space):
--   LunchLadySpot (36984.3, 0, -18.5)    floor behind the fish-stick pan; she can lean over the counter toward +Z
--   CounterTop    (36984.3, 3, -16)      counter top at the fish-stick pan
--   EliSeat       (36987, 1.9, 14.1)     Eli's stool top; he faces +Z (the windows, the sun)
--   NateSeat      (36987, 1.9, 18.9)     Nate's stool top, opposite; back to the windows, faces -Z
--   EliTray       (36987, 3.22, 15.7)    Eli's tray (4 fish sticks; his LEFT one = the +X end, at x 36987.69, is burnt)
--   NateTray      (36987, 3.22, 17.3)    Nate's tray (4 fish sticks, chocolate milk)
--   DoorOut       (37032, 0, 0)          corridor floor just outside the double doors
-- Story props are named models: ServingLine.FishSticks (BurntFishStick inside), EliTable.EliTray / EliTable.NateTray,
--   ServingLine.MenuBoard / WeeklyMenu / DaySign, EastWall clock at 12:05.
local O = Vector3.new(37000, 0, 0)
local SIGNS = {
  today = "TODAY:", dish = "FISH STICKS", side = "with tater tots & peas",
  week = { "MON", "TUE", "WED", "THU", "FRI" }, weekDish = "FISH STICKS",
  dayTop = "TODAY IS", day = "TUESDAY",
  greens = "EAT YOUR GREENS!", chew = "EYES DOWN, CHEW SLOW",
  sun = { "SUN SMART!", "Hats on.", "Eyes down.", "Never look up." },
  school = "MAPLE CREEK SUNBEAMS", trays = "TRAYS START HERE", stack = "STACK TRAYS HERE",
  rules = { "1. Wait your turn", "2. Inside voices", "3. Eyes down", "4. Clean your spot", "5. Smile!" },
  flyers = { "LUNCH MONEY DUE FRIDAY", "PIZZA DAY: CANCELLED", "PICTURE DAY: SMILE!", "LOST: BLUE HOODIE" },
  clock = { h = 12, m = 5, s = 12 },
}
local old = workspace:FindFirstChild("SetCafeteria"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetCafeteria"
-- @helpers

-- ===== palette + layout =====
local CREAM, OFFW, CEIL = C(240, 228, 188), C(236, 230, 214), C(232, 228, 214)
local MINT, MINT_DK, SKY = C(156, 208, 186), C(118, 176, 156), C(126, 184, 228)
local HONEY, HONEY_LT, HONEY_DK = C(206, 156, 92), C(224, 184, 126), C(150, 104, 58)
local STEEL, STEEL_DK, RUBBER = C(176, 180, 184), C(98, 102, 110), C(110, 96, 84)
local STAIN, STAIN_DK = C(190, 194, 198), C(132, 136, 142)
local RED, BLUE, YEL, GRN, ORG, PURP, PINK = C(214, 66, 58), C(60, 112, 204), C(250, 206, 66), C(86, 170, 98), C(240, 140, 52), C(144, 98, 192), C(236, 130, 160)
local INK, PAPER, BROWN, CARD = C(46, 46, 58), C(244, 240, 226), C(120, 84, 56), C(196, 160, 112)
local CHALK, CHALKY, FELT = C(238, 236, 226), C(246, 222, 120), C(40, 44, 52)
local BURNT, TOT, PEA, CORN, MASH = C(78, 48, 28), C(204, 146, 66), C(112, 172, 72), C(246, 206, 84), C(236, 226, 196)
local FLOOR_A, FLOOR_B = C(234, 224, 194), C(208, 214, 196)
local PRIMS = { RED, BLUE, YEL, GRN, ORG, PURP, SKY, PINK }
local TRAYC = { C(214, 190, 150), C(150, 176, 206), C(206, 160, 150), C(176, 200, 160) }
local MILKC = { BLUE, BROWN, RED, PINK }
local W, D, H = 60, 44, 16
local X0, X1, Z0, Z1 = -W / 2, W / 2, -D / 2, D / 2
local TOP, SEAT, CTOP, LZ = 3.22, 1.9, 3.0, -16
local FISHX = -15.7

-- ===== drawing + prop helpers =====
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
local function carrier(parent, name, size, cf, face, ppu)
  local p = P(parent, name, size, cf, C(0, 0, 0)); p.Transparency = 1; p.CanQuery = false; p.CanCollide = false; p.CastShadow = false
  return p, gui(p, face, ppu)
end
-- a thin poster on a wall face: S serving wall (-Z), W west wall (-X), E east wall (+X), K corridor far wall
local function poster(parent, side, u, y, w, h, bg, ppu, name)
  local size, pos, face
  if side == "S" then size, pos, face = V(w, h, 0.05), at(u, Z0 + 0.025, y), Enum.NormalId.Back
  elseif side == "W" then size, pos, face = V(0.05, h, w), at(X0 + 0.025, u, y), Enum.NormalId.Right
  elseif side == "E" then size, pos, face = V(0.05, h, w), at(X1 - 0.025, u, y), Enum.NormalId.Left
  else size, pos, face = V(0.05, h, w), at(X1 + 12.975, u, y), Enum.NormalId.Left end
  local p = P(parent, name or "Poster", size, CF(pos), bg)
  return p, gui(p, face, ppu or 40)
end
-- ceiling light panel: neon diffuser + a low SurfaceLight facing down (no strong light near pale surfaces)
local function panel(parent, x, z, y)
  P(parent, "PanelFrame", V(3.6, 0.1, 3.6), CF(at(x, z, y - 0.05)), OFFW)
  local df = P(parent, "Diffuser", V(3.2, 0.04, 3.2), CF(at(x, z, y - 0.12)), C(222, 226, 218), M.Neon)
  local sl = Instance.new("SurfaceLight"); sl.Face = Enum.NormalId.Bottom; sl.Color = C(255, 248, 236); sl.Brightness = 0.45
  sl.Range = 14; sl.Angle = 120; sl.Shadows = false; sl.Parent = df
end
local function fishCol() return C(212 + rnd:NextInteger(-10, 8), 148 + rnd:NextInteger(-12, 8), 64 + rnd:NextInteger(-8, 8)) end
-- one breaded fish stick lying flat, long side along local Z
local function stick(parent, cf, burnt)
  return P(parent, burnt and "BurntFishStick" or "FishStick", V(0.17, 0.11, 0.6), cf, burnt and BURNT or fishCol())
end
-- a printed case of frozen fish sticks (label on its +Z face)
local function caseBox(parent, cf)
  local b = P(parent, "FishStickCase", V(1.5, 0.95, 1.1), cf, CARD)
  local g = gui(b, Enum.NormalId.Back, 60)
  label(g, "FISH STICKS", 0.5, 0.32, 0.9, 0.34, C(150, 60, 40), Enum.Font.GothamBlack)
  label(g, "40 LB - KEEP FROZEN", 0.5, 0.72, 0.9, 0.2, INK, Enum.Font.GothamBold)
  return b
end
-- half-pint milk carton with a gable top; cf = its base centre
local function carton(parent, cf, col, fin)
  P(parent, "Carton", V(0.32, 0.42, 0.32), cf * CF(0, 0.21, 0), C(236, 232, 220))
  P(parent, "CartonBand", V(0.33, 0.16, 0.33), cf * CF(0, 0.3, 0), col)
  Wd(parent, "CartonRoof", V(0.32, 0.12, 0.16), cf * CF(0, 0.48, -0.08), col)
  Wd(parent, "CartonRoof", V(0.32, 0.12, 0.16), cf * CF(0, 0.48, 0.08) * CFrame.Angles(0, math.pi, 0), col)
  if fin then P(parent, "CartonFin", V(0.32, 0.08, 0.03), cf * CF(0, 0.58, 0), col) end
end
-- a divided lunch tray on a table top: cf = tray centre at table-top height, the eater looks along local -Z, so local -X
-- is the eater's LEFT. Big compartment (left): 4 fish sticks; right-back: peas; right-front: tater tots; milk beside it.
local function tray(parent, cf, col, o)
  o = o or {}
  local m = o.name and G(o.name, parent) or parent
  local base = P(m, "Tray", V(1.9, 0.06, 1.4), cf * CF(0, 0.03, 0), col)
  for _, s in { -1, 1 } do
    P(m, "TrayRim", V(1.9, 0.1, 0.06), cf * CF(0, 0.08, s * 0.67), col)
    P(m, "TrayRim", V(0.06, 0.1, 1.28), cf * CF(s * 0.92, 0.08, 0), col)
  end
  P(m, "TrayDivider", V(0.05, 0.08, 1.28), cf * CF(0.25, 0.07, 0), col)
  P(m, "TrayDivider", V(0.62, 0.08, 0.05), cf * CF(0.585, 0.07, 0), col)
  for k = 0, 3 do stick(m, cf * CF(-0.69 + k * 0.24, 0.115, 0.02) * CFrame.Angles(0, rad(rnd:NextNumber(-4, 4)), 0), o.burnt and k == 0) end
  P(m, "Peas", V(0.5, 0.05, 0.5), cf * CF(0.58, 0.085, -0.33), PEA)
  local nTots = o.hero and 3 or 2
  for k = 1, nTots do
    P(m, "Tot", V(0.22, 0.16, 0.16), cf * CF(0.45 + (k % 2) * 0.24, 0.14, k > 2 and 0.44 or 0.2) * CFrame.Angles(0, rad(rnd:NextNumber(-30, 30)), 0), TOT, nil, Enum.PartType.Cylinder)
  end
  carton(m, cf * CF(1.25, 0, -0.35) * CFrame.Angles(0, rad(rnd:NextNumber(-20, 20)), 0), o.milk or MILKC[rnd:NextInteger(1, #MILKC)], o.hero)
  if o.hero then
    for k = 1, 5 do ball(m, "Pea", 0.12, cf * CF(0.45 + rnd:NextNumber(0, 0.26), 0.14, -0.5 + rnd:NextNumber(0, 0.34)), PEA) end
    cyl(m, "KetchupCup", 0.26, 0.12, cf * CF(0.45, 0.12, 0.44), C(236, 232, 220))
    cyl(m, "Ketchup", 0.22, 0.02, cf * CF(0.45, 0.185, 0.44), C(186, 40, 34))
    P(m, "Napkin", V(0.6, 0.02, 0.6), cf * CF(1.3, 0.01, 0.35) * CFrame.Angles(0, rad(12), 0), PAPER)
    P(m, "Spork", V(0.08, 0.03, 0.62), cf * CF(1.3, 0.035, 0.35) * CFrame.Angles(0, rad(8), 0), C(236, 220, 150))
  end
  if o.name then m.PrimaryPart = base end
  return m
end
local function lunchbox(parent, cf)
  local col = PRIMS[rnd:NextInteger(1, #PRIMS)]
  local b = cf * CF(rnd:NextNumber(-0.2, 0.2), 0, -0.1) * CFrame.Angles(0, rad(rnd:NextNumber(-15, 15)), 0)
  P(parent, "Lunchbox", V(1.1, 0.75, 0.5), b * CF(0, 0.375, 0), col)
  P(parent, "LunchboxSeam", V(1.12, 0.05, 0.52), b * CF(0, 0.55, 0), col:Lerp(C(0, 0, 0), 0.25))
  P(parent, "LunchboxHandle", V(0.5, 0.08, 0.12), b * CF(0, 0.79, 0), INK)
  P(parent, "JuiceBox", V(0.26, 0.42, 0.18), b * CF(0.85, 0.21, 0.3), PRIMS[rnd:NextInteger(1, #PRIMS)])
  P(parent, "Straw", V(0.03, 0.3, 0.03), b * CF(0.9, 0.52, 0.3) * CFrame.Angles(0, 0, rad(15)), C(236, 232, 220))
  if rnd:NextNumber() < 0.5 then P(parent, "Sandwich", V(0.6, 0.16, 0.6), b * CF(-0.3, 0.08, 0.55) * CFrame.Angles(0, rad(30), 0), C(226, 196, 140)) end
end
local function brownBag(parent, cf)
  local b = cf * CF(rnd:NextNumber(-0.3, 0.3), 0, -0.1) * CFrame.Angles(0, rad(rnd:NextNumber(-20, 20)), 0)
  P(parent, "PaperBag", V(0.7, 0.85, 0.45), b * CF(0, 0.425, 0), CARD)
  P(parent, "BagFold", V(0.72, 0.1, 0.3), b * CF(0, 0.9, 0), C(180, 144, 98))
  ball(parent, "Apple", 0.45, b * CF(0.7, 0.225, 0.3), RED)
end
local LOCK, LOCKD = C(70, 122, 206), C(50, 96, 178)
local function lockers(parent, face, s, z0, n)
  local len = n * 1.4
  local zc = z0 + len / 2
  P(parent, "LockerKick", V(1.4, 0.4, len), CF(at(face + s * 0.7, zc, 0.2)), RUBBER)
  P(parent, "LockerBody", V(1.5, 6.0, len), CF(at(face + s * 0.75, zc, 3.4)), LOCKD)
  P(parent, "LockerCap", V(1.55, 0.1, len), CF(at(face + s * 0.775, zc, 6.45)), STEEL_DK)
  for k = 0, n - 1 do
    local z = z0 + 0.7 + k * 1.4
    P(parent, "LockerDoor", V(0.06, 5.5, 1.3), CF(at(face + s * 1.53, z, 3.4)), LOCK)
    P(parent, "LockerVent", V(0.02, 0.45, 0.85), CF(at(face + s * 1.57, z, 5.55)), C(40, 60, 110))
    P(parent, "LockerHandle", V(0.08, 0.55, 0.14), CF(at(face + s * 1.6, z + 0.45, 3.3)), STEEL, M.Metal)
  end
end

-- ===== shell: tiled floor, plaster ceiling + T-bars, four walls (serving wall, window wall and east wall have openings) =====
local sh = G("Shell")
for i = 0, 14 do
  for j = 0, 10 do
    local t = P(sh, "FloorTile", V(4, 1, 4), CF(at(X0 + 2 + i * 4, Z0 + 2 + j * 4, -0.5)), (i + j) % 2 == 0 and FLOOR_A or FLOOR_B, M.Marble)
    t.Reflectance = 0.04
  end
end
P(sh, "Threshold", V(1, 1, 4.8), CF(at(X1 + 0.5, 0, -0.5)), STEEL, M.Metal)
P(sh, "Ceiling", V(W + 2, 1, D + 2), CF(at(0, 0, H + 0.5)), CEIL, M.Plaster)
for x = -28, 28, 4 do P(sh, "TBar", V(0.12, 0.05, D), CF(at(x, 0, H - 0.025)), OFFW) end
for z = -20, 20, 4 do P(sh, "TBar", V(W, 0.05, 0.12), CF(at(0, z, H - 0.025)), OFFW) end
wall(sh, "ServeWall", CF(at(0, Z0 - 0.5, 0)), W + 2, H, 1, { { -16, -2, 3.4, 7.4 }, { 4, 7.5, 0, 7.6 } }, CREAM)
wall(sh, "WindowWall", CF(at(0, Z1 + 0.5, 0)) * CFrame.Angles(0, math.pi, 0), W + 2, H, 1, { { -26, 26, 3.2, 12.2 } }, CREAM)
wall(sh, "EastWall", CF(at(X1 + 0.5, 0, 0)) * CFrame.Angles(0, rad(-90), 0), D, H, 1, { { -2.4, 2.4, 0, 8 } }, CREAM)
P(sh, "WestWall", V(1, H, D), CF(at(X0 - 0.5, 0, H / 2)), CREAM)
P(sh, "Foundation", V(W + 2, 1.2, 1), CF(at(0, Z1 + 0.5, -0.6)), C(170, 164, 150), M.Concrete)
-- mint wainscot, honey chair rail, rubber baseboard (the window wall uses the sill instead of a rail)
local function trimRun(side, a, b, rail)
  local len, mid = b - a, (a + b) / 2
  local function put(name, h, depth, y, col)
    local inset = depth / 2 + (name == "Baseboard" and 0.06 or 0)
    if side == "S" then P(sh, name, V(len, h, depth), CF(at(mid, Z0 + inset, y)), col)
    elseif side == "N" then P(sh, name, V(len, h, depth), CF(at(mid, Z1 - inset, y)), col)
    elseif side == "E" then P(sh, name, V(depth, h, len), CF(at(X1 - inset, mid, y)), col)
    else P(sh, name, V(depth, h, len), CF(at(X0 + inset, mid, y)), col) end
  end
  put("Wainscot", 3.0, 0.06, 1.5, MINT)
  if rail ~= false then put("ChairRail", 0.2, 0.16, 3.1, HONEY) end
  put("Baseboard", 0.45, 0.12, 0.225, RUBBER)
end
trimRun("S", X0, 3.65); trimRun("S", 7.85, X1); trimRun("N", X0, X1, false)
trimRun("W", Z0 + 0.18, Z1 - 0.18)
trimRun("E", Z0 + 0.18, -2.75); trimRun("E", 2.75, Z1 - 0.18)
P(sh, "Sill", V(W, 0.2, 0.9), CF(at(0, Z1 - 0.45, 3.1)), HONEY_LT)

-- ===== ceiling: light panels, vents, smoke detectors =====
local lt = G("Ceiling")
for _, x in { -22, -14, -6, 6, 14, 22 } do for _, z in { -14, -2, 10 } do panel(lt, x, z, H) end end
for _, x in { -14, -6 } do panel(lt, x, -18, H) end
for _, v in { { 2, 6 }, { -10, 18 } } do
  P(lt, "VentFrame", V(2.6, 0.08, 2.6), CF(at(v[1], v[2], H - 0.04)), OFFW)
  for k = -2, 2 do P(lt, "VentSlot", V(2.2, 0.04, 0.12), CF(at(v[1], v[2] + k * 0.42, H - 0.1)), STEEL_DK) end
end
for _, v in { { -2, 2 }, { 18, 14 } } do
  cyl(lt, "SmokeDetector", 0.6, 0.15, CF(at(v[1], v[2], H - 0.075)), OFFW)
  cyl(lt, "SmokeLED", 0.08, 0.03, CF(at(v[1] + 0.12, v[2], H - 0.165)), RED)
end
task.wait()

-- ===== windows (+Z): frame, mullions, transoms, panes; plants on the sill =====
local ww = G("Windows")
do
  local FRAMEC = C(222, 218, 204)
  local WZ = Z1 + 0.5
  P(ww, "BottomRail", V(52, 0.3, 0.8), CF(at(0, WZ, 3.35)), FRAMEC)
  P(ww, "Head", V(52, 0.4, 0.8), CF(at(0, WZ, 12.0)), FRAMEC)
  local MUL = { -25.7, -19.5, -13, -6.5, 0, 6.5, 13, 19.5, 25.7 }
  for _, x in MUL do P(ww, "Mullion", V(0.6, 8.3, 0.8), CF(at(x, WZ, 7.65)), FRAMEC) end
  for k = 1, #MUL - 1 do
    local a, b = MUL[k] + 0.3, MUL[k + 1] - 0.3
    local xc, bw = (a + b) / 2, b - a
    P(ww, "Transom", V(bw, 0.4, 0.8), CF(at(xc, WZ, 9.4)), FRAMEC)
    for _, pane in { { 6.35, 5.7 }, { 10.7, 2.2 } } do
      local g = P(ww, "Pane", V(bw, pane[2], 0.1), CF(at(xc, WZ, pane[1])), C(206, 228, 238), M.Glass)
      g.Transparency = 0.65; g.CastShadow = false
    end
  end
  for _, x in { -22, -3.5, 17 } do
    cyl(ww, "Pot", 0.8, 0.7, CF(at(x, Z1 - 0.45, 3.55)), C(196, 112, 72))
    cyl(ww, "PotRim", 0.9, 0.1, CF(at(x, Z1 - 0.45, 3.95)), C(206, 124, 82))
    for k = 1, 4 do ball(ww, "Leaves", rnd:NextNumber(0.6, 0.8), CF(at(x + rnd:NextNumber(-0.25, 0.25), Z1 - 0.45 + rnd:NextNumber(-0.15, 0.15), 4.3 + k * 0.15)), C(76, 150, 84)) end
  end
  -- somebody's forgotten lunchbox on the sill
  P(ww, "Lunchbox", V(1.1, 0.75, 0.5), CF(at(8, Z1 - 0.45, 3.575)) * CFrame.Angles(0, rad(8), 0), PURP)
  P(ww, "LunchboxHandle", V(0.5, 0.08, 0.12), CF(at(8, Z1 - 0.45, 3.99)) * CFrame.Angles(0, rad(8), 0), INK)
end
task.wait()

-- ===== serving line (-Z): counter, steam-table pans, sneeze guard, tray slide, cutlery, cooler, register =====
local sv = G("ServingLine")
do
  local A, B = -19, -0.5
  local CL, CC = B - A, (A + B) / 2
  P(sv, "CounterKick", V(CL - 0.2, 0.3, 2.2), CF(at(CC, LZ, 0.15)), STEEL_DK)
  P(sv, "CounterBody", V(CL, CTOP - 0.45, 2.4), CF(at(CC, LZ, 0.3 + (CTOP - 0.45) / 2)), STAIN, M.Metal)
  P(sv, "TopFront", V(CL + 0.2, 0.15, 0.55), CF(at(CC, LZ + 1.025, CTOP - 0.075)), STAIN, M.Metal)
  P(sv, "TopBack", V(CL + 0.2, 0.15, 0.55), CF(at(CC, LZ - 1.025, CTOP - 0.075)), STAIN, M.Metal)
  P(sv, "TopLeft", V(2.0, 0.15, 1.5), CF(at(-18.1, LZ, CTOP - 0.075)), STAIN, M.Metal)
  P(sv, "TopRight", V(2.7, 0.15, 1.5), CF(at(-1.75, LZ, CTOP - 0.075)), STAIN, M.Metal)
  -- tray slide in front of the counter and the cooler
  for _, z in { -14.55, -14.25, -13.95 } do P(sv, "TrayRail", V(23.1, 0.08, 0.08), CF(at(-7.95, z, 2.75)), STEEL, M.Metal) end
  for x = -19, 3.5, 4.5 do P(sv, "RailBracket", V(0.1, 0.4, 1.0), CF(at(x, -14.3, 2.55)), STEEL_DK, M.Metal) end
  P(sv, "FrontStripe", V(CL, 0.25, 0.02), CF(at(CC, LZ + 1.21, 2.25)), MINT)
  local _, fg = carrier(sv, "CounterFront", V(CL, 1.4, 0.01), CF(at(CC, LZ + 1.205, 1.25)), Enum.NormalId.Back, 30)
  label(fg, "MAPLE CREEK CAFE", 0.5, 0.5, 0.36, 0.5, MINT_DK, Enum.Font.FredokaOne)
  for _, u in { 0.25, 0.75 } do sunArt(fg, CL, 1.4, u * CL, 0.7, 0.3, ORG, 10, true, INK) end
end
-- steam-table pans set into the counter; food surface at FY
local function pan(x, name)
  local m = G(name, sv)
  P(m, "PanFloor", V(2.7, 0.07, 1.46), CF(at(x, LZ, CTOP - 0.115)), STAIN_DK, M.Metal)
  for _, s in { -1, 1 } do
    P(m, "PanRim", V(2.7, 0.17, 0.06), CF(at(x, LZ + s * 0.7, CTOP - 0.065)), STAIN, M.Metal)
    P(m, "PanRim", V(0.06, 0.17, 1.34), CF(at(x + s * 1.32, LZ, CTOP - 0.065)), STAIN, M.Metal)
  end
  return m, CTOP - 0.08
end
do
  -- fish sticks: two rows of ten; the front row's leftmost stick (customer's left = -X) is burnt, every day
  local m, FY = pan(FISHX, "FishSticks")
  for row, dz in { 0.34, -0.34 } do
    for k = 0, 9 do
      stick(m, CF(at(FISHX - 1.08 + k * 0.24, LZ + dz, FY + 0.055)) * CFrame.Angles(0, rad(rnd:NextNumber(-5, 5)), 0), row == 1 and k == 0)
    end
  end
  for k = 0, 2 do
    stick(m, CF(at(FISHX - 1.0 + k * 0.5, LZ + rnd:NextNumber(-0.3, 0.3), FY + 0.165)) * CFrame.Angles(0, rad(rnd:NextNumber(70, 110)), rad(rnd:NextNumber(-5, 5))), false)
  end
  for _, dx in { 1.15, 1.25 } do P(m, "Tongs", V(0.05, 0.05, 1.1), CF(at(FISHX + dx, LZ - 0.1, FY + 0.14)) * CFrame.Angles(0, rad(dx * 40 - 50), 0), STEEL, M.Metal) end
end
do
  local m, FY = pan(-12.9, "TaterTots")
  for k = 1, 26 do
    local layer = k > 18 and 1 or 0
    P(m, "Tot", V(0.22, 0.16, 0.16), CF(at(-12.9 + rnd:NextNumber(-1.1, 1.1), LZ + rnd:NextNumber(-0.55, 0.55), FY + 0.08 + layer * 0.14)) * CFrame.Angles(0, rad(rnd:NextNumber(0, 180)), 0),
      C(204 + rnd:NextInteger(-12, 8), 146 + rnd:NextInteger(-10, 8), 66), nil, Enum.PartType.Cylinder)
  end
  P(m, "ScoopHandle", V(0.08, 0.06, 1.0), CF(at(-12.0, LZ - 0.2, FY + 0.3)) * CFrame.Angles(rad(12), rad(10), 0), STEEL, M.Metal)
end
do
  local m, FY = pan(-10.1, "Peas")
  P(m, "PeaFill", V(2.56, 0.08, 1.32), CF(at(-10.1, LZ, FY + 0.04)), PEA)
  for k = 1, 14 do ball(m, "Pea", 0.12, CF(at(-10.1 + rnd:NextNumber(-1.15, 1.15), LZ + rnd:NextNumber(-0.58, 0.58), FY + 0.11)), C(104 + rnd:NextInteger(-10, 10), 168, 70)) end
  P(m, "SpoonHandle", V(0.08, 0.05, 1.0), CF(at(-9.4, LZ - 0.25, FY + 0.32)) * CFrame.Angles(rad(14), 0, 0), STEEL, M.Metal)
  P(m, "SpoonBowl", V(0.4, 0.04, 0.5), CF(at(-9.4, LZ + 0.4, FY + 0.12)), STEEL, M.Metal)
end
do
  local m, FY = pan(-7.3, "Corn")
  P(m, "CornFill", V(2.56, 0.08, 1.32), CF(at(-7.3, LZ, FY + 0.04)), CORN)
  for k = 1, 12 do P(m, "Kernel", V(0.1, 0.08, 0.1), CF(at(-7.3 + rnd:NextNumber(-1.15, 1.15), LZ + rnd:NextNumber(-0.58, 0.58), FY + 0.11)), C(250, 214, 96)) end
  cyl(m, "LadleBowl", 0.42, 0.12, CF(at(-7.7, LZ + 0.2, FY + 0.12)), STEEL, M.Metal)
  P(m, "LadleHandle", V(0.07, 0.05, 1.1), CF(at(-7.7, LZ - 0.4, FY + 0.38)) * CFrame.Angles(rad(22), 0, 0), STEEL, M.Metal)
end
do
  local m, FY = pan(-4.5, "MashedPotatoes")
  P(m, "MashFill", V(2.56, 0.08, 1.32), CF(at(-4.5, LZ, FY + 0.04)), MASH)
  for k, d in { 0.9, 0.7, 0.6 } do cyl(m, "Mound", d, 0.22, CF(at(-5.3 + k * 0.5, LZ + (k % 2) * 0.25 - 0.1, FY + 0.19)), MASH) end
  cyl(m, "Gravy", 0.45, 0.03, CF(at(-4.8, LZ - 0.1, FY + 0.31)), C(130, 86, 50))
  ball(m, "ScoopBall", 0.36, CF(at(-3.7, LZ + 0.3, FY + 0.2)), STEEL, M.Metal)
  P(m, "ScoopHandle", V(0.08, 0.06, 0.9), CF(at(-3.7, LZ - 0.25, FY + 0.35)) * CFrame.Angles(rad(18), 0, 0), RED)
end
do
  local sg = G("SneezeGuard", sv)
  for _, x in { -17.25, -10.1, -2.95 } do P(sg, "Post", V(0.12, 1.95, 0.12), CF(at(x, -14.95, CTOP + 0.975)), STEEL, M.Metal) end
  local fgl = P(sg, "FrontGlass", V(14.2, 1.2, 0.06), CF(at(-10.1, -15.2, CTOP + 1.35)) * CFrame.Angles(rad(-25), 0, 0), C(206, 228, 238), M.Glass)
  fgl.Transparency = 0.7
  local tgl = P(sg, "TopGlass", V(14.6, 0.06, 1.1), CF(at(-10.1, -15.4, CTOP + 1.98)), C(206, 228, 238), M.Glass)
  tgl.Transparency = 0.6
  P(sg, "TopEdge", V(14.6, 0.08, 0.08), CF(at(-10.1, -14.88, CTOP + 1.98)), STEEL, M.Metal)
  P(sg, "HeatStrip", V(13.8, 0.06, 0.16), CF(at(-10.1, -15.7, CTOP + 1.92)), C(214, 120, 70), M.Neon)
end
do
  -- cutlery bins + napkins at the left of the counter
  P(sv, "CutleryBin", V(1.5, 0.45, 0.6), CF(at(-18.2, LZ + 0.3, CTOP + 0.225)), C(70, 90, 140))
  for g = 0, 2 do
    for k = 0, 3 do
      P(sv, g == 0 and "Fork" or g == 1 and "Spoon" or "Spork", V(0.05, 0.55, 0.06),
        CF(at(-18.65 + g * 0.45 + (k % 2) * 0.12, LZ + 0.22 + math.floor(k / 2) * 0.15, CTOP + 0.6)) * CFrame.Angles(rad(rnd:NextNumber(-10, 10)), 0, rad(rnd:NextNumber(-10, 10))), STEEL, M.Metal)
    end
  end
  P(sv, "NapkinBox", V(0.8, 0.5, 0.6), CF(at(-18.4, LZ - 0.45, CTOP + 0.25)), STEEL_DK, M.Metal)
  P(sv, "Napkins", V(0.6, 0.06, 0.45), CF(at(-18.4, LZ - 0.45, CTOP + 0.53)), PAPER)
  -- tray cart where the line starts
  local tc = G("TrayCart", sv)
  P(tc, "CartTop", V(2.2, 0.1, 1.7), CF(at(-22.4, LZ, 2.4)), STEEL, M.Metal)
  P(tc, "CartShelf", V(2.2, 0.1, 1.7), CF(at(-22.4, LZ, 0.5)), STEEL, M.Metal)
  for _, sx in { -1.05, 1.05 } do
    for _, sz in { -0.8, 0.8 } do
      P(tc, "CartPost", V(0.1, 2.3, 0.1), CF(at(-22.4 + sx, LZ + sz, 1.4)), STEEL, M.Metal)
      ball(tc, "Caster", 0.25, CF(at(-22.4 + sx, LZ + sz, 0.125)), INK)
    end
  end
  for k = 0, 11 do P(tc, "Tray", V(1.9, 0.06, 1.4), CF(at(-22.4 + rnd:NextNumber(-0.04, 0.04), LZ, 2.48 + k * 0.065)) * CFrame.Angles(0, rad(rnd:NextNumber(-2, 2)), 0), TRAYC[k % 2 + 1]) end
  for k = 0, 5 do P(tc, "Tray", V(1.9, 0.06, 1.4), CF(at(-22.4, LZ, 0.58 + k * 0.065)), TRAYC[k % 2 + 3]) end
end
do
  -- milk cooler: a chest with sliding glass lids, half-pints inside
  local mc = G("MilkCooler", sv)
  local MX = 1.6
  P(mc, "Kick", V(3.6, 0.25, 2.2), CF(at(MX, LZ, 0.125)), STEEL_DK)
  local body = P(mc, "Body", V(3.8, 2.15, 2.4), CF(at(MX, LZ, 1.325)), C(210, 220, 226))
  for _, s in { -1, 1 } do
    P(mc, "Wall", V(3.8, 0.6, 0.2), CF(at(MX, LZ + s * 1.1, 2.7)), C(210, 220, 226))
    P(mc, "Wall", V(0.2, 0.6, 2.0), CF(at(MX + s * 1.8, LZ, 2.7)), C(210, 220, 226))
  end
  P(mc, "Liner", V(3.4, 0.02, 2.0), CF(at(MX, LZ, 2.41)), C(150, 170, 190))
  for i = 0, 5 do
    for j = 0, 2 do
      local col = MILKC[(i + j) % #MILKC + 1]
      P(mc, "Carton", V(0.3, 0.36, 0.3), CF(at(MX - 1.45 + i * 0.58, LZ - 0.6 + j * 0.6, 2.6)), C(236, 232, 220))
      P(mc, "CartonTop", V(0.31, 0.08, 0.31), CF(at(MX - 1.45 + i * 0.58, LZ - 0.6 + j * 0.6, 2.82)), col)
    end
  end
  for k, x in { MX - 0.85, MX + 0.85 } do
    local lid = P(mc, "LidGlass", V(1.9, 0.04, 2.2), CF(at(x, LZ, 3.02 + k * 0.04)), C(206, 228, 238), M.Glass); lid.Transparency = 0.55
  end
  local g = gui(body, Enum.NormalId.Back, 40)
  label(g, "ICE COLD MILK", 0.5, 0.3, 0.8, 0.22, BLUE, Enum.Font.FredokaOne)
  for k, col in MILKC do fz(g, 2, 0.2 + (k - 1) * 0.2, 0.68, 0.08, 0.3, col, 0.2) end
  mc.PrimaryPart = body
  -- register where the line finishes (cashier side -Z, customer side +Z)
  local rg = G("Register", sv)
  local RX = 5.4
  P(rg, "Stand", V(2.4, 2.7, 1.8), CF(at(RX, LZ, 1.35)), STAIN, M.Metal)
  P(rg, "StandTop", V(2.5, 0.12, 1.9), CF(at(RX, LZ, 2.76)), C(70, 74, 82))
  P(rg, "RegBase", V(1.3, 0.3, 1.0), CF(at(RX, LZ - 0.2, 2.97)), C(60, 62, 70))
  Wd(rg, "Keypad", V(1.1, 0.25, 0.6), CF(at(RX, LZ - 0.3, 3.245)), C(40, 42, 48))
  P(rg, "ScreenPost", V(0.12, 0.6, 0.12), CF(at(RX, LZ + 0.2, 3.42)), C(60, 62, 70))
  local scr = P(rg, "Screen", V(1.0, 0.7, 0.08), CF(at(RX, LZ + 0.2, 3.95)), C(30, 32, 38))
  local sgui = gui(scr, Enum.NormalId.Front, 80)
  label(sgui, "TOTAL  $2.75", 0.5, 0.35, 0.9, 0.3, C(120, 220, 140), Enum.Font.Code)
  label(sgui, "FISH STICKS x1", 0.5, 0.7, 0.9, 0.22, C(120, 220, 140), Enum.Font.Code)
  local cus = P(rg, "CustomerDisplay", V(0.6, 0.3, 0.06), CF(at(RX, LZ + 0.27, 4.45)), C(30, 32, 38))
  label(gui(cus, Enum.NormalId.Back, 80), "$2.75", 0.5, 0.5, 0.9, 0.8, C(120, 220, 140), Enum.Font.Code)
  P(rg, "PinPad", V(0.45, 0.12, 0.6), CF(at(RX + 0.8, LZ + 0.6, 2.88)) * CFrame.Angles(rad(-10), 0, 0), C(40, 42, 48))
  P(rg, "CashDrawer", V(1.6, 0.3, 0.06), CF(at(RX, LZ - 0.93, 2.4)), C(70, 74, 82))
  -- condiment cart past the register
  local cd = G("Condiments", sv)
  P(cd, "Cart", V(3.2, 2.8, 1.4), CF(at(9.5, -13.2, 1.4)), HONEY)
  P(cd, "CartTop", V(3.3, 0.12, 1.5), CF(at(9.5, -13.2, 2.86)), STAIN, M.Metal)
  for i, col in { RED, YEL } do
    local px = 8.3 + (i - 1) * 0.8
    cyl(cd, "Pump", 0.55, 0.8, CF(at(px, -13.2, 3.32)), col)
    cyl(cd, "PumpHead", 0.2, 0.3, CF(at(px, -13.2, 3.87)), STAIN)
    P(cd, "Nozzle", V(0.08, 0.08, 0.35), CF(at(px, -13.0, 3.98)), STAIN)
  end
  P(cd, "NapkinDisp", V(0.8, 0.6, 0.6), CF(at(10.2, -13.2, 3.22)), STEEL_DK, M.Metal)
  P(cd, "Napkin", V(0.5, 0.25, 0.04), CF(at(10.2, -12.88, 3.3)), PAPER)
  cyl(cd, "StrawCup", 0.4, 0.6, CF(at(11.0, -13.2, 3.22)), SKY)
  for k = 0, 4 do P(cd, "Straw", V(0.04, 0.8, 0.04), CF(at(11.0 + math.cos(k) * 0.08, -13.2 + math.sin(k) * 0.08, 3.6)) * CFrame.Angles(rad(math.sin(k * 2) * 8), 0, rad(math.cos(k * 2) * 8)), PRIMS[k + 1]) end
  -- "wait here" sun stickers on the floor in front of the line (everyone looks at the floor)
  for _, x in { -16, -12, -8, -4 } do
    local st = P(sv, "FloorSticker", V(1.3, 0.02, 1.3), CF(at(x, -12.2, 0.01)), C(250, 226, 130))
    local g2 = gui(st, Enum.NormalId.Top, 60)
    sunArt(g2, 1.3, 1.3, 0.65, 0.5, 0.25, ORG, 10, true, INK)
    label(g2, "WAIT HERE", 0.5, 0.88, 0.8, 0.16, INK, Enum.Font.GothamBold)
  end
end
task.wait()
do
  -- behind the counter: mat, back counter, cases of fish sticks, heated holding cabinet full of fish sticks
  local bc = G("BehindCounter", sv)
  P(bc, "Mat", V(17, 0.05, 1.8), CF(at(-9.75, -18.6, 0.025)), C(52, 52, 58), M.Rubber)
  P(bc, "BackCounter", V(2.8, 2.85, 1.5), CF(at(-18.2, Z0 + 0.75, 1.425)), STAIN, M.Metal)
  P(bc, "BackTop", V(2.9, 0.15, 1.6), CF(at(-18.2, Z0 + 0.8, 2.925)), STAIN, M.Metal)
  for k = 0, 3 do cyl(bc, "Bowl", 0.7, 0.16, CF(at(-18.9, Z0 + 0.8, 3.08 + k * 0.13)), C(226, 214, 190)) end
  P(bc, "GloveBox", V(0.9, 0.45, 0.5), CF(at(-17.6, Z0 + 0.7, 3.225)), BLUE)
  P(bc, "GloveTuft", V(0.3, 0.1, 0.2), CF(at(-17.6, Z0 + 0.7, 3.5)), C(160, 190, 230))
  for k = 0, 2 do caseBox(bc, CF(at(-21.2, Z0 + 0.7, 0.475 + k * 0.95)) * CFrame.Angles(0, rad(k * 7 - 5), 0)) end
  local hc = G("HoldingCabinet", bc)
  local HX, HZ = 1.6, Z0 + 1.1
  for _, s in { -1, 1 } do P(hc, "Side", V(0.1, 5.6, 2.2), CF(at(HX + s * 1.25, HZ, 3.1)), STAIN, M.Metal) end
  P(hc, "Back", V(2.6, 5.6, 0.1), CF(at(HX, Z0 + 0.05, 3.1)), STAIN_DK, M.Metal)
  P(hc, "Top", V(2.6, 0.3, 2.2), CF(at(HX, HZ, 6.05)), STAIN, M.Metal)
  P(hc, "Bottom", V(2.6, 0.5, 2.2), CF(at(HX, HZ, 0.55)), STAIN, M.Metal)
  for _, sx in { -1.1, 1.1 } do for _, sz in { -0.9, 0.9 } do ball(hc, "Caster", 0.3, CF(at(HX + sx, HZ + sz, 0.15)), INK) end end
  for k, y in { 1.6, 3.0, 4.4 } do
    P(hc, "Pan", V(2.3, 0.08, 1.9), CF(at(HX, HZ, y)), STAIN_DK, M.Metal)
    for i = 0, 6 do stick(hc, CF(at(HX - 0.84 + i * 0.28, HZ + 0.5, y + 0.095)) * CFrame.Angles(0, rad(rnd:NextNumber(-6, 6)), 0), false) end
  end
  local glass = P(hc, "DoorGlass", V(2.3, 5.0, 0.04), CF(at(HX, HZ + 1.12, 3.15)), C(214, 190, 160), M.Glass); glass.Transparency = 0.5
  for _, s in { -1, 1 } do
    P(hc, "DoorFrame", V(2.5, 0.2, 0.08), CF(at(HX, HZ + 1.14, 3.15 + s * 2.6)), STAIN, M.Metal)
    P(hc, "DoorFrame", V(0.12, 5.4, 0.08), CF(at(HX + s * 1.19, HZ + 1.14, 3.15)), STAIN, M.Metal)
  end
  P(hc, "Handle", V(0.1, 1.4, 0.12), CF(at(HX + 1.0, HZ + 1.26, 3.4)), STEEL_DK, M.Metal)
  local hp = P(hc, "HotPlate", V(1.0, 0.24, 0.02), CF(at(HX, HZ + 1.11, 5.95)), RED)
  label(gui(hp, Enum.NormalId.Back, 80), "HOT", 0.5, 0.5, 0.9, 0.8, PAPER, Enum.Font.GothamBlack)
  -- pass-through to the kitchen: sill, heat lamps, a sheet pan of fish sticks waiting
  local pt = G("PassThrough", sv)
  P(pt, "Sill", V(14.4, 0.15, 2.2), CF(at(-9, Z0 - 0.5, 3.325)), STAIN, M.Metal)
  P(pt, "LampHousing", V(13.6, 0.35, 0.8), CF(at(-9, Z0 - 0.5, 7.2)), STAIN, M.Metal)
  for _, dz in { -0.2, 0.2 } do P(pt, "HeatLamp", V(13, 0.05, 0.12), CF(at(-9, Z0 - 0.5 + dz, 7.0)), C(214, 120, 70), M.Neon) end
  P(pt, "SheetPan", V(2.4, 0.08, 1.6), CF(at(-6, Z0 - 0.5, 3.44)), STAIN_DK, M.Metal)
  for r = 0, 1 do for k = 0, 7 do stick(pt, CF(at(-6.84 + k * 0.24, Z0 - 0.5 + (r - 0.5) * 0.7, 3.535)), false) end end
  P(pt, "OrderTicket", V(0.4, 0.02, 0.6), CF(at(-12.5, Z0 - 0.3, 3.41)) * CFrame.Angles(0, rad(10), 0), PAPER)
  -- kitchen door (closed, swinging), with a window
  local kd = G("KitchenDoor", sv)
  local KDX, KDZ = 5.75, Z0 - 0.5
  P(kd, "Slab", V(3.3, 4.75, 0.2), CF(at(KDX, KDZ, 2.425)), HONEY, M.Wood)
  P(kd, "Slab", V(3.3, 1.45, 0.2), CF(at(KDX, KDZ, 6.725)), HONEY, M.Wood)
  for _, s in { -1, 1 } do P(kd, "Slab", V(1.05, 1.2, 0.2), CF(at(KDX + s * 1.125, KDZ, 5.4)), HONEY, M.Wood) end
  local kg = P(kd, "DoorGlass", V(1.2, 1.2, 0.04), CF(at(KDX, KDZ, 5.4)), C(200, 226, 236), M.Glass); kg.Transparency = 0.45
  P(kd, "PushPlate", V(0.5, 1.0, 0.02), CF(at(KDX + 1.1, KDZ + 0.11, 4.0)), STEEL, M.Metal)
  P(kd, "KickPlate", V(3.1, 0.8, 0.02), CF(at(KDX, KDZ + 0.11, 0.45)), STEEL, M.Metal)
  local ks = P(kd, "StaffSign", V(1.8, 0.4, 0.02), CF(at(KDX, KDZ + 0.11, 6.7)), RED)
  label(gui(ks, Enum.NormalId.Back, 60), "STAFF ONLY", 0.5, 0.5, 0.9, 0.8, PAPER, Enum.Font.GothamBold)
  for _, x in { 3.825, 7.675 } do P(kd, "Casing", V(0.35, 7.95, 0.12), CF(at(x, Z0 + 0.06, 3.975)), MINT_DK) end
  P(kd, "CasingHead", V(4.2, 0.35, 0.12), CF(at(KDX, Z0 + 0.06, 7.775)), MINT_DK)
end
do
  -- the boards: today's menu above the pass-through, the week's menu above the kitchen door, the day sign
  local mb = P(sv, "MenuBoard", V(13, 4.2, 0.12), CF(at(-9, Z0 + 0.06, 10.6)), FELT, M.Fabric)
  P(sv, "MenuFrame", V(13.4, 0.2, 0.2), CF(at(-9, Z0 + 0.1, 12.8)), HONEY)
  P(sv, "MenuFrame", V(13.4, 0.2, 0.2), CF(at(-9, Z0 + 0.1, 8.4)), HONEY)
  for _, x in { -15.6, -2.4 } do P(sv, "MenuFrame", V(0.2, 4.6, 0.2), CF(at(x, Z0 + 0.1, 10.6)), HONEY) end
  local g = gui(mb, Enum.NormalId.Back, 30)
  local Wc, Hc = 13, 4.2
  label(g, SIGNS.today, 0.56, 0.15, 0.3, 0.18, CHALKY, Enum.Font.FredokaOne)
  label(g, SIGNS.dish, 0.58, 0.5, 0.64, 0.38, CHALK, Enum.Font.FredokaOne)
  label(g, SIGNS.side, 0.58, 0.83, 0.6, 0.14, CHALK, Enum.Font.PatrickHand)
  -- the fish-stick mascot, smiling, eyes down
  fz(g, 2, 1.9 / Wc, 2.3 / Hc, 2.6 / Wc, 1.0 / Hc, C(212, 148, 64), 0.35, -10)
  for _, e in { { 1.45, 2.15 }, { 2.25, 2.0 } } do
    fz(g, 3, e[1] / Wc, e[2] / Hc, 0.42 / Wc, 0.42 / Hc, PAPER, 0.5)
    fz(g, 4, e[1] / Wc, (e[2] + 0.1) / Hc, 0.2 / Wc, 0.2 / Hc, INK, 0.5)
  end
  local sm = label(g, ")", 1.95 / Wc, 2.55 / Hc, 0.4 / Wc, 0.5 / Hc, INK, Enum.Font.GothamBold); sm.Rotation = 80; sm.ZIndex = 4
  sunArt(g, Wc, Hc, 12.0, 0.9, 0.35, YEL, 10, true, INK)
  local _, wg = poster(sv, "S", 5.75, 10.5, 6.4, 4.4, C(250, 234, 160), 40, "WeeklyMenu")
  label(wg, "THIS WEEK", 0.5, 0.1, 0.7, 0.14, RED, Enum.Font.FredokaOne)
  for i, d in SIGNS.week do
    local y = 0.27 + (i - 1) * 0.155
    if d == "TUE" then fz(wg, 1, 0.5, y, 0.94, 0.14, YEL, 0.3) end
    leftText(label(wg, d, 0.2, y, 0.2, 0.1, INK, Enum.Font.GothamBold)).ZIndex = 2
    leftText(label(wg, SIGNS.weekDish, 0.62, y, 0.6, 0.1, INK, Enum.Font.PatrickHand)).ZIndex = 2
  end
  local ds = P(sv, "DaySign", V(6, 1.9, 0.12), CF(at(-24.5, Z0 + 0.06, 10.4)), FELT, M.Fabric)
  for _, y in { 9.375, 11.425 } do P(sv, "DaySignFrame", V(6.3, 0.15, 0.16), CF(at(-24.5, Z0 + 0.08, y)), HONEY) end
  for _, x in { -27.575, -21.425 } do P(sv, "DaySignFrame", V(0.15, 2.2, 0.16), CF(at(x, Z0 + 0.08, 10.4)), HONEY) end
  local dg = gui(ds, Enum.NormalId.Back, 40)
  label(dg, SIGNS.dayTop, 0.5, 0.22, 0.4, 0.26, CHALKY, Enum.Font.GothamBold)
  label(dg, SIGNS.day, 0.5, 0.64, 0.86, 0.5, CHALK, Enum.Font.GothamBlack)
  local _, tg = poster(sv, "S", -22.4, 6.0, 3.8, 1.3, RED, 40, "TraySign")
  label(tg, SIGNS.trays, 0.45, 0.5, 0.8, 0.6, PAPER, Enum.Font.FredokaOne)
  local ar = label(tg, ">", 0.93, 0.55, 0.1, 0.7, PAPER, Enum.Font.GothamBlack); ar.Rotation = 90
  -- cafe news board and lunch rules on the open stretch of the serving wall
  P(sv, "Cork", V(9, 3.8, 0.12), CF(at(18.5, Z0 + 0.06, 6.2)), C(198, 152, 102), M.Fabric)
  for _, y in { 8.225, 4.175 } do P(sv, "CorkBorder", V(9.5, 0.25, 0.14), CF(at(18.5, Z0 + 0.07, y)), BLUE) end
  for _, x in { 13.875, 23.125 } do P(sv, "CorkBorder", V(0.25, 4.3, 0.14), CF(at(x, Z0 + 0.07, 6.2)), BLUE) end
  local hd = P(sv, "CorkHeader", V(3.4, 0.6, 0.03), CF(at(18.5, Z0 + 0.135, 7.65)), YEL)
  label(gui(hd, Enum.NormalId.Back, 40), "CAFE NEWS", 0.5, 0.5, 0.9, 0.8, RED, Enum.Font.FredokaOne)
  for k, f in SIGNS.flyers do
    local fx, fy = 15.6 + (k - 1) * 1.95, (k % 2 == 0) and 6.1 or 5.8
    local fl = P(sv, "Flyer", V(1.6, 2.0, 0.02), CF(at(fx, Z0 + 0.13, fy)) * CFrame.Angles(0, 0, rad(rnd:NextNumber(-4, 4))), ({ PAPER, SKY, C(250, 234, 160), C(184, 226, 200) })[k])
    local t2 = label(gui(fl, Enum.NormalId.Back, 40), f, 0.5, 0.5, 0.86, 0.8, INK, Enum.Font.FredokaOne); t2.TextWrapped = true
    ball(sv, "Pin", 0.14, CF(at(fx, Z0 + 0.16, fy + 0.9)), PRIMS[k])
  end
  local _, rgui = poster(sv, "S", 26, 6.5, 3.4, 4.4, C(184, 226, 200), 40, "LunchRules")
  label(rgui, "LUNCH RULES", 0.5, 0.1, 0.86, 0.13, RED, Enum.Font.FredokaOne)
  for i, s in SIGNS.rules do leftText(label(rgui, s, 0.5, 0.27 + (i - 1) * 0.145, 0.86, 0.09, INK, Enum.Font.PatrickHand)) end
end
task.wait()

-- ===== kitchen behind the serving wall (x -22..10, z -35..-23, ceiling 12) =====
local kt = G("Kitchen")
do
  local KX0, KX1, KZ0, KH = -22, 10, -35, 12
  local KWALL, KTILE = C(228, 230, 218), C(184, 214, 200)
  for i = 0, 7 do
    for j = 0, 2 do P(kt, "FloorTile", V(4, 1, 4), CF(at(KX0 + 2 + i * 4, KZ0 + 2 + j * 4, -0.5)), (i + j) % 2 == 0 and C(178, 98, 74) or C(162, 88, 66), M.Slate) end
  end
  P(kt, "Ceiling", V(34, 1, 14), CF(at(-6, -29, KH + 0.5)), CEIL, M.Plaster)
  P(kt, "BackWall", V(34, KH, 1), CF(at(-6, KZ0 - 0.5, KH / 2)), KWALL)
  P(kt, "SideWall", V(1, KH, 13), CF(at(KX0 - 0.5, -29, KH / 2)), KWALL)
  P(kt, "SideWall", V(1, KH, 13), CF(at(KX1 + 0.5, -29, KH / 2)), KWALL)
  P(kt, "TileBand", V(32, 4.5, 0.06), CF(at(-6, KZ0 + 0.03, 2.25)), KTILE)
  for _, x in { KX0 + 0.03, KX1 - 0.03 } do P(kt, "TileBand", V(0.06, 4.5, 12), CF(at(x, -29, 2.25)), KTILE) end
  for _, x in { -12, 0 } do panel(kt, x, -29, KH) end
  -- wire shelving: pots, cans, sheet pans, cases of fish sticks
  local SHX, SHZ = -19.6, KZ0 + 0.85
  for _, sx in { -1.95, 1.95 } do for _, sz in { -0.75, 0.75 } do P(kt, "ShelfPost", V(0.1, 6.6, 0.1), CF(at(SHX + sx, SHZ + sz, 3.3)), STEEL_DK, M.Metal) end end
  for _, y in { 0.5, 2.3, 4.1, 5.9 } do P(kt, "WireShelf", V(4, 0.06, 1.6), CF(at(SHX, SHZ, y)), STEEL, M.DiamondPlate) end
  for k = 0, 1 do caseBox(kt, CF(at(SHX - 1.0 + k * 1.8, SHZ, 1.005)) * CFrame.Angles(0, rad(k * 4 - 2), 0)) end
  for k, d in { 1.1, 0.9, 0.9 } do
    local px = SHX - 1.3 + (k - 1) * 1.2
    cyl(kt, "StockPot", d, 0.9, CF(at(px, SHZ, 2.78)), STAIN, M.Metal)
    cyl(kt, "PotLid", d + 0.05, 0.06, CF(at(px, SHZ, 3.26)), STAIN_DK, M.Metal)
  end
  for k = 0, 4 do cyl(kt, "Can", 0.45, 0.55, CF(at(SHX - 1.5 + k * 0.72, SHZ + 0.2, 4.405)), ({ RED, GRN, ORG, YEL, RED })[k + 1]) end
  for k = 0, 3 do P(kt, "SheetPan", V(1.8, 0.05, 1.3), CF(at(SHX - 0.9, SHZ, 5.96 + k * 0.06)), STAIN, M.Metal) end
  cyl(kt, "Colander", 0.8, 0.4, CF(at(SHX + 1.1, SHZ, 6.13)), STAIN_DK, M.Metal)
  -- double-stack convection ovens
  local OX, OZ = -14.75, KZ0 + 1.5
  for _, sx in { -1.6, 1.6 } do for _, sz in { -1.3, 1.3 } do P(kt, "OvenLeg", V(0.15, 1.0, 0.15), CF(at(OX + sx, OZ + sz, 0.5)), STEEL_DK, M.Metal) end end
  for k = 0, 1 do
    local y0 = 1.0 + k * 2.7
    P(kt, "Oven", V(3.5, 2.7, 3.0), CF(at(OX, OZ, y0 + 1.35)), STAIN, M.Metal)
    P(kt, "OvenDoor", V(2.7, 2.1, 0.1), CF(at(OX - 0.3, OZ + 1.55, y0 + 1.3)), STAIN_DK, M.Metal)
    P(kt, "OvenWindow", V(1.7, 1.0, 0.03), CF(at(OX - 0.3, OZ + 1.61, y0 + 1.4)), C(40, 36, 34), M.Glass)
    P(kt, "OvenHandle", V(2.2, 0.12, 0.12), CF(at(OX - 0.3, OZ + 1.7, y0 + 2.2)), STEEL, M.Metal)
    P(kt, "OvenPanel", V(0.5, 2.3, 0.06), CF(at(OX + 1.45, OZ + 1.53, y0 + 1.35)), C(50, 54, 62))
    for j = 0, 2 do P(kt, "Knob", V(0.18, 0.18, 0.1), CF(at(OX + 1.45, OZ + 1.6, y0 + 0.7 + j * 0.6)), INK) end
  end
  -- range with a stock pot and a sauce pan, hood above
  local RX2 = -10.3
  P(kt, "Range", V(4, 2.9, 3), CF(at(RX2, OZ, 1.45)), STAIN, M.Metal)
  P(kt, "RangeTop", V(4, 0.1, 3), CF(at(RX2, OZ, 2.95)), C(40, 40, 44))
  for _, b in { { -1, -0.7 }, { 1, -0.7 }, { -1, 0.7 }, { 1, 0.7 } } do cyl(kt, "Burner", 0.9, 0.06, CF(at(RX2 + b[1], OZ + b[2], 3.03)), C(24, 24, 26)) end
  P(kt, "RangeRiser", V(4, 1.0, 0.3), CF(at(RX2, KZ0 + 0.15, 3.5)), STAIN, M.Metal)
  P(kt, "RangeDoor", V(3.4, 1.6, 0.08), CF(at(RX2, OZ + 1.54, 1.2)), STAIN_DK, M.Metal)
  P(kt, "RangeHandle", V(3.0, 0.12, 0.12), CF(at(RX2, OZ + 1.65, 2.15)), STEEL, M.Metal)
  for j = 0, 5 do P(kt, "Knob", V(0.18, 0.18, 0.1), CF(at(RX2 - 1.5 + j * 0.6, OZ + 1.55, 2.6)), INK) end
  cyl(kt, "StockPot", 1.4, 1.3, CF(at(RX2 - 1, OZ - 0.7, 3.71)), STAIN, M.Metal)
  cyl(kt, "PotLid", 1.45, 0.08, CF(at(RX2 - 1, OZ - 0.7, 4.4)), STAIN_DK, M.Metal)
  P(kt, "LidKnob", V(0.2, 0.15, 0.2), CF(at(RX2 - 1, OZ - 0.7, 4.51)), INK)
  for _, s in { -1, 1 } do P(kt, "PotHandle", V(0.3, 0.12, 0.4), CF(at(RX2 - 1 + s * 0.8, OZ - 0.7, 4.1)), STAIN_DK, M.Metal) end
  cyl(kt, "SaucePan", 0.9, 0.5, CF(at(RX2 + 1, OZ + 0.7, 3.31)), STAIN, M.Metal)
  P(kt, "PanHandle", V(1.0, 0.1, 0.15), CF(at(RX2 + 1.95, OZ + 0.7, 3.4)), INK)
  P(kt, "Hood", V(5, 1.6, 2.6), CF(at(RX2, KZ0 + 1.3, 8.8)), STAIN, M.Metal)
  P(kt, "HoodFilter", V(4.6, 0.05, 2.2), CF(at(RX2, KZ0 + 1.3, 7.98)), STAIN_DK, M.Metal)
  P(kt, "HoodDuct", V(1.6, 2.4, 1.2), CF(at(RX2, KZ0 + 0.8, 10.8)), STAIN, M.Metal)
  -- combi steamer on a stand
  P(kt, "SteamerStand", V(3, 2.4, 2.8), CF(at(-6, KZ0 + 1.4, 1.2)), STAIN_DK, M.Metal)
  P(kt, "Steamer", V(3, 2.8, 2.8), CF(at(-6, KZ0 + 1.4, 3.8)), STAIN, M.Metal)
  P(kt, "SteamerDoor", V(2.2, 2.2, 0.08), CF(at(-6.3, KZ0 + 2.84, 3.8)), STAIN_DK, M.Metal)
  P(kt, "SteamerWindow", V(1.5, 1.4, 0.03), CF(at(-6.3, KZ0 + 2.9, 3.8)), C(40, 36, 34), M.Glass)
  P(kt, "SteamerHandle", V(0.12, 1.4, 0.12), CF(at(-5.1, KZ0 + 2.98, 3.8)), STEEL, M.Metal)
  -- prep sink with a gooseneck tap, wall shelf of pots above
  for _, sx in { -1.7, 1.7 } do for _, sz in { -0.95, 0.95 } do P(kt, "SinkLeg", V(0.15, 2.1, 0.15), CF(at(-2 + sx, KZ0 + 1.2 + sz, 1.05)), STAIN, M.Metal) end end
  P(kt, "SinkTub", V(3.6, 0.9, 2.2), CF(at(-2, KZ0 + 1.2, 2.55)), STAIN, M.Metal)
  for _, sx in { -0.85, 0.85 } do P(kt, "Basin", V(1.5, 0.02, 1.6), CF(at(-2 + sx, KZ0 + 1.3, 3.01)), STAIN_DK, M.Metal) end
  P(kt, "Backsplash", V(3.6, 0.8, 0.12), CF(at(-2, KZ0 + 0.06, 3.4)), STAIN, M.Metal)
  cyl(kt, "Tap", 0.15, 1.2, CF(at(-2, KZ0 + 0.3, 3.6)), STEEL, M.Metal)
  P(kt, "Spout", V(0.12, 0.12, 0.8), CF(at(-2, KZ0 + 0.65, 4.15)), STEEL, M.Metal)
  P(kt, "WallShelf", V(8, 0.12, 1.2), CF(at(-4, KZ0 + 0.6, 6.6)), STAIN, M.Metal)
  for _, x in { -7.5, -4, -0.5 } do P(kt, "Bracket", V(0.1, 0.6, 1.0), CF(at(x, KZ0 + 0.5, 6.24)), STAIN_DK, M.Metal) end
  for k, d in { 1.0, 0.8, 1.2, 0.7 } do
    local px = -7.2 + (k - 1) * 2.0
    cyl(kt, "ShelfPot", d, d * 0.8, CF(at(px, KZ0 + 0.6, 6.66 + d * 0.4)), STAIN, M.Metal)
    P(kt, "ShelfPotHandle", V(0.25, 0.1, 0.35), CF(at(px + d / 2 + 0.1, KZ0 + 0.6, 6.66 + d * 0.6)), STAIN_DK, M.Metal)
  end
  -- reach-in fridge and a mixer
  P(kt, "Fridge", V(4, 7, 2.6), CF(at(3, KZ0 + 1.3, 3.5)), STAIN, M.Metal)
  for _, s in { -1, 1 } do
    P(kt, "FridgeDoor", V(1.95, 6.2, 0.08), CF(at(3 + s * 1.0, KZ0 + 2.64, 3.4)), STAIN, M.Metal)
    P(kt, "FridgeHandle", V(0.12, 1.6, 0.12), CF(at(3 + s * 0.2, KZ0 + 2.74, 4.2)), STEEL_DK, M.Metal)
  end
  P(kt, "FridgeGrille", V(3.8, 0.5, 0.06), CF(at(3, KZ0 + 2.63, 6.75)), C(60, 62, 70))
  P(kt, "MixerStand", V(2, 2.6, 2), CF(at(7.5, KZ0 + 1.1, 1.3)), STAIN, M.Metal)
  P(kt, "MixerBase", V(1.0, 0.3, 1.2), CF(at(7.5, KZ0 + 1.0, 2.75)), C(236, 232, 220))
  P(kt, "MixerColumn", V(0.5, 1.6, 0.5), CF(at(7.5, KZ0 + 0.6, 3.7)), C(236, 232, 220))
  P(kt, "MixerHead", V(0.6, 0.5, 1.3), CF(at(7.5, KZ0 + 1.05, 4.6)), C(236, 232, 220))
  cyl(kt, "MixerBowl", 0.9, 0.7, CF(at(7.5, KZ0 + 1.3, 3.25)), STAIN, M.Metal)
  -- prep table in the middle with a sheet pan of breaded sticks; more cases underneath
  for _, sx in { -3.85, 3.85 } do for _, sz in { -1.15, 1.15 } do P(kt, "TableLeg", V(0.15, 2.85, 0.15), CF(at(-9 + sx, -28.5 + sz, 1.425)), STAIN, M.Metal) end end
  P(kt, "PrepTop", V(8, 0.15, 2.6), CF(at(-9, -28.5, 2.925)), STAIN, M.Metal)
  P(kt, "UnderShelf", V(7.6, 0.08, 2.2), CF(at(-9, -28.5, 0.6)), STAIN, M.Metal)
  P(kt, "SheetPan", V(2.4, 0.08, 1.7), CF(at(-11, -28.5, 3.04)), STAIN_DK, M.Metal)
  for r = 0, 1 do for k = 0, 7 do P(kt, "RawStick", V(0.17, 0.11, 0.6), CF(at(-11.84 + k * 0.24, -28.5 + (r - 0.5) * 0.7, 3.135)), C(226, 190, 124)) end end
  P(kt, "CuttingBoard", V(1.6, 0.1, 1.0), CF(at(-7.5, -28.5, 3.05)), HONEY_LT)
  P(kt, "Knife", V(0.1, 0.04, 0.9), CF(at(-7.3, -28.4, 3.12)) * CFrame.Angles(0, rad(20), 0), STEEL, M.Metal)
  for k = 0, 1 do caseBox(kt, CF(at(-10.5 + k * 3, -28.5, 1.115)) * CFrame.Angles(0, rad(k * 6 - 3), 0)) end
  -- cook's counter right behind the pass-through
  P(kt, "PassCounter", V(14, 3.1, 2), CF(at(-9, -24, 1.55)), STAIN, M.Metal)
  P(kt, "PassCounterTop", V(14.2, 0.15, 2.1), CF(at(-9, -24.05, 3.175)), STAIN, M.Metal)
  for k = 0, 2 do P(kt, "HotelPan", V(1.8, 0.12, 1.2), CF(at(-14.5, -24, 3.31 + k * 0.12)), STAIN_DK, M.Metal) end
  cyl(kt, "Crock", 0.6, 0.7, CF(at(-3.5, -24.2, 3.6)), C(226, 214, 190))
  for k = 0, 2 do P(kt, "Utensil", V(0.06, 1.0, 0.06), CF(at(-3.5 + (k - 1) * 0.12, -24.2, 4.2)) * CFrame.Angles(0, 0, rad((k - 1) * 10)), STEEL, M.Metal) end
  -- mop bucket by the door
  cyl(kt, "MopBucket", 1.2, 1.0, CF(at(8.4, -25, 0.5)), YEL)
  P(kt, "Wringer", V(0.9, 0.4, 0.5), CF(at(8.4, -25.3, 1.2)), C(60, 62, 70))
  P(kt, "MopHandle", V(0.12, 4.5, 0.12), CF(at(8.6, -24.8, 2.6)) * CFrame.Angles(rad(-8), 0, rad(-10)), HONEY)
end
task.wait()

-- ===== tables: two columns of four fold-out tables with attached stools; trays, lunchboxes, the hero table =====
local tb = G("Tables")
local TX, TZ = { -13, 13 }, { -6, 1.5, 9, 16.5 }
local SX, SZ = { -4.6, 0, 4.6 }, 2.4   -- 3 stools a side, 4.6 apart: seated R6 kids (~4 studs with arms) never touch (zaiyh 2026-12-19: "fit in the chairs without being squished")
do
  local TOPC, EDGE = C(226, 200, 150), C(70, 112, 170)
  local STOOLC = { BLUE, RED, GRN, YEL }
  local function cafTable(name, x, z, scol)
    local m = G(name, tb)
    local cf = CF(at(x, z, 0))
    local function p(n, s, off, c, mt) return P(m, n, s, cf * CF(off), c, mt) end
    p("Edge", V(14, 0.18, 3.2), V(0, TOP - 0.11, 0), EDGE)
    m.PrimaryPart = p("Top", V(13.94, 0.02, 3.14), V(0, TOP - 0.01, 0), TOPC)
    for _, sx in { -6.3, 6.3 } do
      for _, sz in { -0.3, 0.3 } do p("FoldLeg", V(0.14, 2.88, 0.14), V(sx, 1.58, sz), STEEL) end
      p("FoldFoot", V(0.18, 0.14, 1.6), V(sx, 0.27, 0), STEEL_DK)
      for _, sz in { -0.7, 0.7 } do ball(m, "Caster", 0.2, cf * CF(sx, 0.1, sz), INK) end
      p("FoldHinge", V(0.3, 0.3, 0.8), V(sx, 1.2, 0), STEEL_DK)
    end
    p("Beam", V(12.6, 0.14, 0.14), V(0, 1.2, 0), STEEL)
    for _, s in { -1, 1 } do
      for _, sx in SX do
        p("StoolArm", V(0.1, 0.1, SZ - 0.1), V(sx, 1.2, s * (SZ / 2 + 0.05)), STEEL)
        p("StoolPost", V(0.12, 0.55, 0.12), V(sx, 1.475, s * SZ), STEEL)
        cyl(m, "Stool", 1.3, 0.15, cf * CF(sx, SEAT - 0.075, s * SZ), scol)
      end
    end
    return m, cf
  end
  for ci, x in TX do
    for ri, z in TZ do
      local isEli = ci == 1 and ri == 4
      local m, cf = cafTable(isEli and "EliTable" or string.format("Table%d_%d", ci, ri), x, z, STOOLC[(ci + ri) % #STOOLC + 1])
      for _, s in { -1, 1 } do
        for k, sx in SX do
          -- the eater on side s looks toward the table centre: side +Z looks -Z (no turn), side -Z looks +Z (half turn)
          local tcf = cf * CF(sx, TOP, s * 0.8) * CFrame.Angles(0, s < 0 and math.pi or 0, 0)
          if isEli and k == 2 then
            if s < 0 then tray(m, tcf, TRAYC[2], { name = "EliTray", burnt = true, hero = true, milk = BLUE })
            else tray(m, tcf, TRAYC[1], { name = "NateTray", hero = true, milk = BROWN }) end
          else
            local r = rnd:NextNumber()
            local jig = tcf * CFrame.Angles(0, rad(rnd:NextNumber(-6, 6)), 0)
            if r < 0.36 then tray(m, jig, TRAYC[rnd:NextInteger(1, #TRAYC)])
            elseif r < 0.48 then lunchbox(m, jig)
            elseif r < 0.56 then brownBag(m, jig) end
          end
        end
      end
      task.wait()
    end
  end
end

-- ===== west wall (-X): school banner, vending machine, greens poster, extinguisher, tray return + bins =====
local wwl = G("WestWall")
do
  local bn = P(wwl, "Banner", V(0.05, 3, 16), CF(at(X0 + 0.025, 1, 12.6)), C(250, 226, 130))
  local bg = gui(bn, Enum.NormalId.Right, 30)
  sunArt(bg, 16, 3, 2.0, 1.5, 0.8, ORG, 12, true, INK)
  label(bg, SIGNS.school, 0.58, 0.4, 0.72, 0.42, RED, Enum.Font.FredokaOne)
  label(bg, "GO SUNBEAMS!", 0.58, 0.8, 0.5, 0.22, INK, Enum.Font.GothamBold)
  -- vending machine (front faces +X; snack window left, keypad right as you face it)
  local vm = G("VendingMachine", wwl)
  local VZ = -6
  local VCOL = C(196, 58, 52)
  P(vm, "BackBody", V(2.0, 7, 3.6), CF(at(X0 + 1.0, VZ, 3.5)), VCOL)
  P(vm, "KeyColumn", V(0.8, 7, 1.0), CF(at(X0 + 2.4, VZ - 1.3, 3.5)), VCOL)
  P(vm, "SidePanel", V(0.8, 7, 0.2), CF(at(X0 + 2.4, VZ + 1.7, 3.5)), VCOL)
  local hdr = P(vm, "Header", V(0.8, 0.6, 2.4), CF(at(X0 + 2.4, VZ + 0.4, 6.7)), VCOL)
  label(gui(hdr, Enum.NormalId.Right, 40), "SNACKS", 0.5, 0.5, 0.8, 0.8, PAPER, Enum.Font.GothamBlack)
  P(vm, "BottomFrame", V(0.8, 1.8, 2.4), CF(at(X0 + 2.4, VZ + 0.4, 0.9)), VCOL)
  P(vm, "Flap", V(0.04, 0.6, 1.8), CF(at(X0 + 2.82, VZ + 0.4, 1.0)), C(30, 30, 34))
  for k, y in { 2.2, 3.05, 3.9, 4.75, 5.6 } do
    P(vm, "Shelf", V(0.75, 0.05, 2.4), CF(at(X0 + 2.4, VZ + 0.4, y)), STEEL_DK, M.Metal)
    for i = 0, 4 do P(vm, "Snack", V(0.25, 0.6, 0.38), CF(at(X0 + 2.55, VZ - 0.55 + i * 0.47, y + 0.325)), PRIMS[(k * 3 + i) % #PRIMS + 1]) end
  end
  local vg = P(vm, "Window", V(0.05, 4.6, 2.4), CF(at(X0 + 2.83, VZ + 0.4, 4.1)), C(206, 228, 238), M.Glass); vg.Transparency = 0.5
  P(vm, "KeyScreen", V(0.04, 0.3, 0.6), CF(at(X0 + 2.82, VZ - 1.3, 5.4)), C(60, 120, 90))
  local kp = P(vm, "Keypad", V(0.04, 1.0, 0.6), CF(at(X0 + 2.82, VZ - 1.3, 4.6)), STEEL)
  local kpg = gui(kp, Enum.NormalId.Right, 60)
  for r = 0, 3 do for c = 0, 2 do fz(kpg, 1, (c + 0.5) / 3, (r + 0.5) / 4, 0.24, 0.17, C(60, 62, 70), 0.2) end end
  P(vm, "CoinSlot", V(0.04, 0.3, 0.1), CF(at(X0 + 2.82, VZ - 1.3, 3.8)), INK)
  P(vm, "Kick", V(2.8, 0.3, 3.5), CF(at(X0 + 1.4, VZ, 0.15)), C(40, 40, 44))
  -- eat your greens
  local _, gg = poster(wwl, "W", -14, 7, 4.2, 5.2, C(184, 226, 200))
  label(gg, SIGNS.greens, 0.5, 0.12, 0.9, 0.16, RED, Enum.Font.FredokaOne)
  fz(gg, 1, 0.38, 0.7, 0.1, 0.3, C(90, 150, 70))
  for _, c in { { 0.28, 0.48 }, { 0.48, 0.44 }, { 0.38, 0.36 } } do fz(gg, 2, c[1], c[2], 0.26, 0.2, C(70, 150, 76), 0.5) end
  fz(gg, 3, 0.34, 0.47, 0.04, 0.03, INK, 0.5); fz(gg, 3, 0.42, 0.47, 0.04, 0.03, INK, 0.5)
  local bs = label(gg, ")", 0.38, 0.52, 0.06, 0.06, INK, Enum.Font.GothamBold); bs.Rotation = 90; bs.ZIndex = 4
  fz(gg, 1, 0.72, 0.68, 0.36, 0.12, C(120, 180, 80), 0.5)
  for k = 0, 2 do fz(gg, 2, 0.62 + k * 0.1, 0.68, 0.08, 0.06, PEA, 0.5) end
  label(gg, "Clean plates = happy days", 0.5, 0.92, 0.86, 0.08, INK, Enum.Font.PatrickHand)
  -- fire extinguisher cabinet
  P(wwl, "FireCabinet", V(0.3, 1.6, 1.0), CF(at(X0 + 0.15, 4, 4.5)), RED)
  local fcg = P(wwl, "FireGlass", V(0.02, 1.2, 0.7), CF(at(X0 + 0.31, 4, 4.4)), C(206, 228, 238), M.Glass); fcg.Transparency = 0.5
  cyl(wwl, "Extinguisher", 0.35, 0.9, CF(at(X0 + 0.15, 4, 4.3)), C(180, 30, 30))
  -- tray return rack, trash, recycling
  local RZ = 12.8
  for _, sx in { 0.25, 1.75 } do
    for _, sz in { -1.05, 1.05 } do
      P(wwl, "RackPost", V(0.1, 4.0, 0.1), CF(at(X0 + sx, RZ + sz, 2.25)), STEEL, M.Metal)
      ball(wwl, "Caster", 0.25, CF(at(X0 + sx, RZ + sz, 0.125)), INK)
    end
  end
  P(wwl, "RackTop", V(1.7, 0.08, 2.3), CF(at(X0 + 1.0, RZ, 4.29)), STEEL, M.Metal)
  for k = 0, 5 do
    P(wwl, "RackTray", V(1.5, 0.06, 2.0), CF(at(X0 + 1.0, RZ, 0.6 + k * 0.6)), TRAYC[k % #TRAYC + 1])
    if k % 2 == 0 then P(wwl, "Crumbs", V(0.3, 0.04, 0.2), CF(at(X0 + 1.1, RZ + 0.3, 0.65 + k * 0.6)), C(212, 148, 64)) end
  end
  for _, z in { 9.0, 10.6 } do
    cyl(wwl, "TrashCan", 1.4, 2.6, CF(at(X0 + 0.9, z, 1.3)), C(120, 126, 134))
    cyl(wwl, "TrashLid", 1.5, 0.2, CF(at(X0 + 0.9, z, 2.7)), C(100, 106, 114))
    P(wwl, "TrashFlap", V(0.6, 0.06, 0.5), CF(at(X0 + 1.1, z, 2.83)), C(60, 64, 70))
  end
  local rc = P(wwl, "Recycle", V(1.4, 2.6, 1.4), CF(at(X0 + 0.9, 7.2, 1.3)), BLUE)
  P(wwl, "RecycleLid", V(1.46, 0.12, 1.46), CF(at(X0 + 0.9, 7.2, 2.66)), C(40, 80, 160))
  label(gui(rc, Enum.NormalId.Right, 40), "RECYCLE", 0.5, 0.3, 0.9, 0.16, PAPER, Enum.Font.GothamBold)
  local _, sg = poster(wwl, "W", RZ, 5.4, 2.8, 1.0, SKY)
  label(sg, SIGNS.stack, 0.5, 0.5, 0.9, 0.7, INK, Enum.Font.FredokaOne)
  -- the quiet one
  local _, cg = poster(wwl, "W", 9.8, 6.1, 2.6, 1.6, PAPER)
  eyeArt(cg, 2.6, 1.6, 0.55, 0.8, 0.7, C(90, 120, 160))
  label(cg, SIGNS.chew, 0.6, 0.5, 0.64, 0.5, INK, Enum.Font.GothamBold).TextWrapped = true
end
task.wait()

-- ===== east wall (+X): double doors, exit sign, clock at 12:05, water fountains, sun poster, trophy case =====
local ew = G("EastWall")
do
  local dr = G("DoubleDoors", ew)
  for _, s in { -1, 1 } do
    local zc = s * 1.2
    P(dr, "DoorLeaf", V(0.2, 3.8, 2.36), CF(at(X1 + 0.5, zc, 1.9)), BLUE)
    P(dr, "DoorLeaf", V(0.2, 1.1, 2.36), CF(at(X1 + 0.5, zc, 7.35)), BLUE)
    for _, t in { -1, 1 } do P(dr, "DoorLeaf", V(0.2, 3.0, 0.83), CF(at(X1 + 0.5, zc + t * 0.765, 5.3)), BLUE) end
    local g = P(dr, "DoorGlass", V(0.06, 3.0, 0.7), CF(at(X1 + 0.5, zc, 5.3)), C(176, 200, 214), M.Glass); g.Transparency = 0.35
    P(dr, "PushBar", V(0.1, 0.18, 1.9), CF(at(X1 + 0.32, zc, 3.6)), STEEL, M.Metal)
    for _, t in { -0.85, 0.85 } do P(dr, "BarBracket", V(0.12, 0.2, 0.1), CF(at(X1 + 0.36, zc + t, 3.6)), STEEL_DK, M.Metal) end
    P(dr, "KickPlate", V(0.02, 0.8, 2.3), CF(at(X1 + 0.39, zc, 0.45)), STEEL, M.Metal)
    P(dr, "PullHandle", V(0.1, 1.2, 0.1), CF(at(X1 + 0.66, zc - s * 0.9, 3.8)), STEEL, M.Metal)
  end
  for _, z in { -2.575, 2.575 } do P(ew, "Casing", V(0.12, 8.35, 0.35), CF(at(X1 - 0.06, z, 4.175)), MINT_DK) end
  P(ew, "CasingHead", V(0.12, 0.35, 5.5), CF(at(X1 - 0.06, 0, 8.175)), MINT_DK)
  local ex = P(ew, "ExitSign", V(0.3, 0.8, 2.2), CF(at(X1 - 0.15, 0, 9.3)), PAPER)
  local eg = gui(ex, Enum.NormalId.Left, 40); eg.LightInfluence = 0
  label(eg, "EXIT", 0.5, 0.5, 0.8, 0.8, RED, Enum.Font.GothamBlack)
  -- clock above the doors: 12:05, lunch, every day
  local CKY = 11.6
  P(ew, "ClockRim", V(0.25, 2.0, 2.0), CF(at(X1 - 0.125, 0, CKY)), RED, nil, Enum.PartType.Cylinder)
  P(ew, "ClockFace", V(0.1, 1.76, 1.76), CF(at(X1 - 0.3, 0, CKY)), OFFW, nil, Enum.PartType.Cylinder)
  local _, ckg = carrier(ew, "ClockNumbers", V(0.01, 1.7, 1.7), CF(at(X1 - 0.355, 0, CKY)), Enum.NormalId.Left, 60)
  for k = 1, 12 do
    local a = rad(k * 30)
    label(ckg, tostring(k), 0.5 + 0.38 * math.sin(a), 0.5 - 0.38 * math.cos(a), 0.16, 0.16, INK, Enum.Font.GothamBold)
  end
  local function hand(len, ang, w, col, dx)
    P(ew, "Hand", V(0.03, len, w), CF(at(X1 - dx, 0, CKY)) * CFrame.Angles(rad(ang), 0, 0) * CF(0, len / 2 - 0.08, 0), col).CanQuery = false
  end
  hand(0.55, (SIGNS.clock.h % 12 + SIGNS.clock.m / 60) * 30, 0.1, INK, 0.37)
  hand(0.8, SIGNS.clock.m * 6, 0.06, INK, 0.4)
  hand(0.8, SIGNS.clock.s * 6, 0.025, RED, 0.43)
  P(ew, "ClockPin", V(0.05, 0.14, 0.14), CF(at(X1 - 0.47, 0, CKY)), INK, nil, Enum.PartType.Cylinder)
  -- hi-lo water fountains
  for _, f in { { -8, 3.0 }, { -9.6, 2.3 } } do
    local z, y = f[1], f[2]
    P(ew, "Fountain", V(1.2, 0.6, 1.3), CF(at(X1 - 0.6, z, y)), STEEL, M.Metal)
    P(ew, "FountainBowl", V(0.9, 0.02, 1.0), CF(at(X1 - 0.65, z, y + 0.31)), STEEL_DK, M.Metal)
    cyl(ew, "Bubbler", 0.1, 0.12, CF(at(X1 - 0.5, z, y + 0.38)), STEEL, M.Metal)
    P(ew, "FountainButton", V(0.06, 0.2, 0.3), CF(at(X1 - 1.23, z, y)), RED)
    P(ew, "FountainApron", V(0.6, 0.8, 1.0), CF(at(X1 - 0.3, z, y - 0.7)), STEEL_DK, M.Metal)
  end
  -- sun safety
  local _, sgu = poster(ew, "E", -14, 7, 4, 5, SKY)
  label(sgu, SIGNS.sun[1], 0.5, 0.1, 0.86, 0.14, RED, Enum.Font.FredokaOne)
  sunArt(sgu, 4, 5, 2.9, 1.5, 0.45, YEL, 10, true, INK)
  fz(sgu, 2, 0.28, 0.36, 0.34, 0.04, BLUE, 0.4)
  fz(sgu, 2, 0.28, 0.31, 0.2, 0.08, BLUE, 0.3)
  eyeArt(sgu, 4, 5, 1.1, 2.3, 1.0, BLUE)
  for i = 2, 4 do leftText(label(sgu, SIGNS.sun[i], 0.5, 0.56 + (i - 2) * 0.12, 0.8, 0.09, INK, Enum.Font.GothamBold)) end
  -- trophy case
  local TZc = 13
  P(ew, "TrophyBase", V(1.4, 1.4, 7), CF(at(X1 - 0.7, TZc, 0.7)), HONEY_DK)
  P(ew, "TrophyBack", V(0.1, 2.6, 7), CF(at(X1 - 0.05, TZc, 2.7)), C(60, 70, 120))
  P(ew, "TrophyTop", V(1.4, 0.2, 7), CF(at(X1 - 0.7, TZc, 4.1)), HONEY_DK)
  for _, s in { -1, 1 } do P(ew, "TrophySide", V(1.4, 2.6, 0.15), CF(at(X1 - 0.7, TZc + s * 3.425, 2.7)), HONEY_DK) end
  P(ew, "TrophyShelf", V(1.2, 0.08, 6.7), CF(at(X1 - 0.65, TZc, 2.7)), PAPER)
  local tgl = P(ew, "TrophyGlass", V(0.05, 2.6, 6.7), CF(at(X1 - 1.375, TZc, 2.7)), C(206, 228, 238), M.Glass); tgl.Transparency = 0.7
  for k = 0, 5 do
    local bz, by = TZc - 2.6 + (k % 3) * 2.6, (k < 3) and 1.4 or 2.74
    local GOLD = C(222, 182, 70)
    P(ew, "TrophyFoot", V(0.45, 0.2, 0.45), CF(at(X1 - 0.7, bz, by + 0.1)), INK)
    cyl(ew, "TrophyStem", 0.12, 0.35, CF(at(X1 - 0.7, bz, by + 0.375)), GOLD, M.Metal)
    cyl(ew, "TrophyCup", 0.45, 0.4, CF(at(X1 - 0.7, bz, by + 0.75)), GOLD, M.Metal)
  end
end
task.wait()

-- ===== corridor past the double doors (x 31..43, z -14..14): lockers you see through the door glass =====
local co = G("Corridor")
do
  local CX0, CX1, CH = X1 + 1, X1 + 13, 12
  for i = 0, 2 do
    for j = 0, 6 do
      local t = P(co, "FloorTile", V(4, 1, 4), CF(at(CX0 + 2 + i * 4, -14 + 2 + j * 4, -0.5)), (i + j) % 2 == 0 and FLOOR_A or FLOOR_B, M.Marble)
      t.Reflectance = 0.04
    end
  end
  P(co, "Ceiling", V(12, 1, 28), CF(at(CX0 + 6, 0, CH + 0.5)), CEIL, M.Plaster)
  P(co, "FarWall", V(1, CH, 30), CF(at(CX1 + 0.5, 0, CH / 2)), CREAM)
  for _, s in { -1, 1 } do P(co, "EndWall", V(12, CH, 1), CF(at(CX0 + 6, s * 14.5, CH / 2)), CREAM) end
  P(co, "Stripe", V(0.06, 0.4, 28), CF(at(CX1 - 0.03, 0, 8.6)), MINT_DK)
  lockers(co, CX1, -1, -12.6, 18)
  for _, z in { -7, 7 } do panel(co, CX0 + 6, z, CH) end
  local _, bg = poster(co, "K", 0, 9.8, 8, 1.8, C(250, 226, 130))
  label(bg, "GO SUNBEAMS!", 0.5, 0.5, 0.8, 0.7, RED, Enum.Font.FredokaOne)
end
task.wait()

-- ===== outside the windows: schoolyard (court, play structure), trees, fence, street, houses =====
do
  local out = G("Outside")
  local GY = -0.6
  local LEAF = { C(76, 150, 84), C(92, 164, 90), C(66, 136, 78) }
  P(out, "Lawn", V(320, 1, 300), CF(at(0, Z1 + 1 + 150, GY - 0.5)), C(120, 178, 96), M.Grass)
  P(out, "Walkway", V(70, 0.3, 4), CF(at(0, 26, GY + 0.15)), C(206, 200, 186), M.Concrete)
  -- basketball court
  P(out, "Court", V(26, 0.2, 16), CF(at(-18, 48, GY + 0.1)), C(96, 98, 104), M.Asphalt)
  P(out, "CourtLine", V(0.2, 0.04, 16), CF(at(-18, 48, GY + 0.22)), C(236, 232, 220))
  P(out, "CourtLine", V(4, 0.04, 0.2), CF(at(-29, 46, GY + 0.22)), C(236, 232, 220))
  P(out, "CourtLine", V(4, 0.04, 0.2), CF(at(-29, 50, GY + 0.22)), C(236, 232, 220))
  P(out, "HoopPole", V(0.4, 9, 0.4), CF(at(-31.5, 48, GY + 4.5)), STEEL_DK, M.Metal)
  P(out, "HoopArm", V(1.2, 0.3, 0.3), CF(at(-30.9, 48, GY + 8.6)), STEEL_DK, M.Metal)
  P(out, "Backboard", V(0.2, 2.4, 3.4), CF(at(-30.2, 48, GY + 8.6)), C(230, 230, 222))
  cyl(out, "Rim", 1.1, 0.06, CF(at(-29.5, 48, GY + 7.7)), ORG)
  ball(out, "Basketball", 0.8, CF(at(-20, 46, GY + 0.6)), ORG)
  -- play structure with a slide
  local PX, PZ = 14, 50
  for _, sx in { -2, 2 } do for _, sz in { -2, 2 } do P(out, "PlayPost", V(0.4, 7.5, 0.4), CF(at(PX + sx, PZ + sz, GY + 3.75)), BLUE, M.Metal) end end
  P(out, "Platform", V(4.4, 0.3, 4.4), CF(at(PX, PZ, GY + 3.6)), C(140, 140, 146), M.DiamondPlate)
  for _, s in { 1, -1 } do Wd(out, "PlayRoof", V(4.8, 1.6, 2.4), CF(at(PX, PZ + s * 1.2, GY + 8.3)) * CFrame.Angles(0, s > 0 and math.pi or 0, 0), RED) end
  Wd(out, "Slide", V(1.6, 3.6, 6), CF(at(PX + 5.2, PZ, GY + 1.8)) * CFrame.Angles(0, rad(-90), 0), YEL)
  for _, z in { -0.5, 0.5 } do P(out, "LadderRail", V(0.2, 4, 0.2), CF(at(PX - 2.6, PZ + z, GY + 2)), YEL, M.Metal) end
  for k = 1, 4 do P(out, "Rung", V(0.15, 0.15, 1.0), CF(at(PX - 2.6, PZ, GY + k * 0.85)), YEL, M.Metal) end
  for _, z in { -2, 2 } do P(out, "Railing", V(4.2, 0.15, 0.15), CF(at(PX, PZ + z, GY + 5.0)), RED, M.Metal) end
  -- chain-link fence, street, sidewalk
  for x = -100, 100, 10 do P(out, "FencePost", V(0.35, 5, 0.35), CF(at(x, 90, GY + 2.5)), C(70, 96, 80), M.Metal) end
  P(out, "FenceRail", V(200, 0.25, 0.25), CF(at(0, 90, GY + 4.6)), C(70, 96, 80), M.Metal)
  local mesh = P(out, "FenceMesh", V(200, 4.4, 0.12), CF(at(0, 90, GY + 2.3)), C(90, 120, 100), M.DiamondPlate); mesh.Transparency = 0.55
  P(out, "Street", V(320, 0.2, 14), CF(at(0, 104, GY + 0.1)), C(96, 96, 100), M.Asphalt)
  for x = -150, 150, 12 do P(out, "LaneMark", V(4, 0.04, 0.3), CF(at(x, 104, GY + 0.22)), C(236, 210, 90)) end
  P(out, "Sidewalk", V(320, 0.3, 4), CF(at(0, 113, GY + 0.15)), C(206, 200, 186), M.Concrete)
  -- houses across the street, facades toward the school (-Z)
  local SIDING = { C(176, 212, 236), C(246, 224, 160), C(190, 226, 200), C(240, 196, 200), C(226, 214, 192) }
  local ROOFC = { C(110, 80, 70), C(80, 90, 110), C(96, 96, 100) }
  for i = -3, 3 do
    local hx, hz = i * 32, 126
    local hm = G("House", out)
    P(hm, "Body", V(16, 10, 12), CF(at(hx, hz, GY + 5)), SIDING[(i + 3) % #SIDING + 1], M.WoodPlanks)
    for _, s in { -1, 1 } do Wd(hm, "Roof", V(17, 4, 6.5), CF(at(hx, hz + s * 3.25, GY + 12)) * CFrame.Angles(0, s > 0 and math.pi or 0, 0), ROOFC[(i + 3) % #ROOFC + 1], M.Slate) end
    P(hm, "Door", V(2, 4, 0.2), CF(at(hx - 3, hz - 6.1, GY + 2)), RED, M.Wood)
    for _, w in { { 3, 3.2 }, { -4, 7.5 }, { 3, 7.5 } } do
      P(hm, "Window", V(2.4, 2, 0.2), CF(at(hx + w[1], hz - 6.1, GY + w[2])), C(90, 110, 130), M.Glass)
      P(hm, "Shutter", V(0.5, 2, 0.15), CF(at(hx + w[1] + 1.5, hz - 6.08, GY + w[2])), C(60, 80, 120))
    end
    P(hm, "Driveway", V(5, 0.2, 8), CF(at(hx + 4.5, hz - 10, GY + 0.1)), C(186, 180, 170), M.Concrete)
  end
  local function tree(x, z, s)
    local tm = G("Tree", out)
    P(tm, "Trunk", V(1.2 * s, 7 * s, 1.2 * s), CF(at(x, z, GY + 3.5 * s)), C(120, 88, 60), M.Wood)
    for k = 1, 6 do
      local q = rnd:NextNumber(3.6, 5.2) * s
      P(tm, "Leaves", V(q, q * 0.8, q), CF(at(x + rnd:NextNumber(-2, 2) * s, z + rnd:NextNumber(-2, 2) * s, GY + (7.5 + rnd:NextNumber(-0.5, 2.5)) * s))
        * CFrame.Angles(rad(rnd:NextNumber(-20, 20)), rad(rnd:NextNumber(0, 90)), rad(rnd:NextNumber(-20, 20))), LEAF[rnd:NextInteger(1, #LEAF)], M.Grass)
    end
  end
  for _, t in { { -44, 34, 1.5 }, { 40, 36, 1.6 }, { -4, 72, 1.5 }, { 34, 76, 1.4 }, { -52, 74, 1.6 }, { 58, 52, 1.4 } } do tree(t[1], t[2], t[3]) end
  for _, x in { -80, -48, -16, 16, 48, 80 } do tree(x, 128, rnd:NextNumber(1.4, 1.8)) end
  for x = -160, 160, 36 do
    local q = rnd:NextNumber(24, 32)
    P(out, "TreeLine", V(q * 1.3, q * 0.7, q), CF(at(x, 210, GY + q * 0.3)) * CFrame.Angles(0, rad(rnd:NextNumber(0, 40)), 0), LEAF[rnd:NextInteger(1, #LEAF)], M.Grass)
  end
end

-- ===== finish: tiny clutter, glass and neon throw no shadows; story attributes; parent =====
for _, d in root:GetDescendants() do
  if d:IsA("BasePart") then
    d.Anchored = true
    if d.Material == M.Glass or d.Material == M.Neon or d.Transparency >= 0.99 or d.Size.Magnitude < 1.2 then d.CastShadow = false end
  end
end
root:SetAttribute("LunchLadySpot", at(FISHX, -18.5, 0))
root:SetAttribute("CounterTop", at(FISHX, LZ, CTOP))
root:SetAttribute("EliSeat", at(TX[1] + SX[2], TZ[4] - SZ, SEAT))
root:SetAttribute("NateSeat", at(TX[1] + SX[2], TZ[4] + SZ, SEAT))
root:SetAttribute("EliTray", at(TX[1] + SX[2], TZ[4] - 0.8, TOP))
root:SetAttribute("NateTray", at(TX[1] + SX[2], TZ[4] + 0.8, TOP))
root:SetAttribute("DoorOut", at(X1 + 2, 0, 0))
root.Parent = workspace
local parts, lights = 0, 0
for _, d in root:GetDescendants() do if d:IsA("BasePart") then parts += 1 elseif d:IsA("Light") then lights += 1 end end
return string.format("SetCafeteria built: %d parts, %d lights", parts, lights)
