-- One More Second (2026-12-22): school corridor, lost-and-found nook, locker bay, Room 12 door. New set.
-- Corridor runs along Z: z -48..48, x -8..8, floor top y 0, ceiling 13. Window wall +X (six windows, morning sun).
-- Locker wall -X: 24 lockers z -20.4..20.4 (1.7 each), numbers 106..129, locker 114 is at z 5.95, numbers rise left to right (was: z -6.8). Bench opposite.
-- South end (z -48): lost-and-found counter with a glass hatch to the office, the bin in front. Room 12 door in the -X
-- wall at z 35 (the classroom, classroom.luau, sits behind it: x -48..-8, z 16..48). North end: stairwell double doors.
-- Rigged, found by name: Model "Locker<n>" (child Model "Door", pivot = hinge; attribute Paint), Model "Room12Door",
-- Model "WallBell" (child "Hammer"), Model "Clock" (child "SecondHand"), "TubeLight" parts (one has Flicker = true),
-- Folder "Dust", Model "Banner" (children "Half"), Model "StairDoorL/R".
-- Locker paint is ONE property: run LockerPaint(root, "blue" | "green") (bottom of this file returns it as an attribute map).
local O = Vector3.new(49000, 0, 0)
local old = workspace:FindFirstChild("SetSchoolOMS"); if old then old:Destroy() end
assert(#workspace:GetPartBoundsInBox(CFrame.new(O), Vector3.new(600, 400, 600)) == 0, "spot not empty")
local root = Instance.new("Model"); root.Name = "SetSchoolOMS"; root.Parent = workspace
-- @helpers
local BLUE, GREEN = C(46, 96, 170), C(58, 128, 84)
local WALL, BAND, CEIL, TRIM = C(232, 226, 210), C(96, 140, 168), C(226, 226, 220), C(240, 236, 226)
local F1, F2 = C(206, 200, 186), C(150, 168, 176)
local WOOD, DWOOD, STEEL, DARK = C(150, 110, 76), C(104, 74, 54), C(170, 174, 180), C(36, 38, 44)
local function B(parent, name, sx, sy, sz, x, y, z, col, mat) return P(parent, name, V(sx, sy, sz), CF(at(x, z, y)), col, mat) end
local function txt(part, face, s, col, font, ppu) local g = gui(part, face, ppu or 50); return label(g, s, 0.5, 0.5, 0.94, 0.86, col, font or Enum.Font.GothamBlack) end
local function paper(parent, cf, w, h, col) local p = P(parent, "Sheet", V(w, h, 0.04), cf, col or C(244, 240, 228)); p.CastShadow = false; return p end

-- ===================== shell =====================
local sh = G("Shell")
for x = -8, 4, 4 do for z = -48, 44, 4 do
  local p = B(sh, "Tile", 4, 0.4, 4, x + 2, -0.2, z + 2, ((x + z) / 4) % 2 == 0 and F1 or F2, M.SmoothPlastic); p.Reflectance = 0.05
end end
B(sh, "Ceiling", 16, 0.5, 96, 0, 13.25, 0, CEIL, M.Plastic)
for z = -44, 44, 4 do local l = B(sh, "CeilGrid", 16, 0.08, 0.14, 0, 12.98, z, C(196, 196, 190)); l.CastShadow = false end
for x = -4, 4, 4 do local l = B(sh, "CeilGrid", 0.14, 0.08, 96, x, 12.98, 0, C(196, 196, 190)); l.CastShadow = false end
-- east wall: six windows 8 wide, sill 3.2, head 11
local holesE = {}
for k = 0, 5 do local c = -37.5 + k * 15; table.insert(holesE, { c - 4, c + 4, 3.2, 11 }) end
wall(sh, "EastWall", CF(at(8.3, 0, 0)) * CFrame.Angles(0, rad(-90), 0), 96, 13, 0.6, holesE, WALL, M.Plaster)
for k = 0, 5 do
  local c = -37.5 + k * 15
  local g = B(sh, "WindowGlass", 0.12, 7.8, 8, 8.3, 7.1, c, C(190, 214, 230), M.Glass); g.Transparency = 0.7; g.CastShadow = false
  B(sh, "Sill", 1.4, 0.3, 8.6, 7.7, 3.05, c, TRIM, M.Wood)
  for _, o in { -4, 0, 4 } do B(sh, "Mullion", 0.4, 7.8, 0.3, 8.3, 7.1, c + o, TRIM, M.Wood) end
  B(sh, "Transom", 0.4, 0.3, 8, 8.3, 8.6, c, TRIM, M.Wood); B(sh, "Head", 0.8, 0.4, 8.6, 8.2, 11.2, c, TRIM, M.Wood)
  B(sh, "BandE", 0.1, 3.2, 15, 7.96, 1.6, c, BAND, M.Plaster)
end
-- west wall: Room 12 door (z 35) and an open classroom door (z -34)
wall(sh, "WestWall", CF(at(-8.3, 0, 0)) * CFrame.Angles(0, rad(-90), 0), 96, 13, 0.6, { { 32.8, 37.2, 0, 8.2 }, { -36.2, -31.8, 0, 8.2 } }, WALL, M.Plaster)
for _, seg in { { -48, -36.2 }, { -31.8, -21 }, { 21, 32.8 }, { 37.2, 48 } } do B(sh, "BandW", 0.1, 3.6, seg[2] - seg[1], -7.96, 1.8, (seg[1] + seg[2]) / 2, BAND, M.Plaster) end
for _, x in { -7.9, 7.9 } do B(sh, "Skirting", 0.16, 0.5, 96, x, 0.25, 0, DWOOD, M.Wood) end
-- tube lights
for k = 0, 4 do
  local z = -38 + k * 19
  B(sh, "TubeBox", 1.6, 0.3, 6.4, 0, 12.8, z, C(210, 210, 206), M.Metal)
  local t = B(sh, "TubeLight", 1.1, 0.16, 6, 0, 12.62, z, C(236, 244, 255), M.Neon); t.CastShadow = false
  local s = Instance.new("SurfaceLight"); s.Face = Enum.NormalId.Bottom; s.Angle = 140; s.Range = 18; s.Brightness = 0.7; s.Color = C(226, 236, 255); s.Parent = t
  if k == 3 then t:SetAttribute("Flicker", true) end
end
for _, z in { -28, 10 } do B(sh, "Vent", 2.4, 0.1, 2.4, -4.5, 12.95, z, C(180, 182, 184), M.Metal); for o = -0.9, 0.9, 0.45 do B(sh, "VentSlat", 2.2, 0.06, 0.12, -4.5, 12.9, z + o, C(120, 122, 126), M.Metal) end end
for k = 0, 7 do B(sh, "Cable", 0.1, 0.1, 0.5, 5 + math.sin(k) * 0.05, 12.9 - (k < 4 and k or 7 - k) * 0.35, 26 + k * 0.45, DARK) end   -- one hanging cable
task.wait()

-- ===================== lockers =====================
local bay = G("LockerBay")
B(bay, "Plinth", 1.9, 0.4, 41.2, -7.05, 0.2, 0, C(70, 72, 78), M.Concrete)
B(bay, "TopBox", 1.9, 0.5, 41.2, -7.05, 7.05, 0, C(200, 200, 196), M.Metal)
local STICK = { [108] = true, [111] = true, [117] = true, [120] = true, [124] = true, [127] = true }
local function locker(n, z, open)
  local L = G("Locker" .. n, bay); L:SetAttribute("Paint", "blue")
  local body = B(L, "Body", 1.7, 6.4, 1.66, -7.15, 3.6, z, BLUE:Lerp(C(0, 0, 0), 0.25), M.Metal); body.Name = "Body"
  if open then body.Transparency = 1; body.CanCollide = false
    for _, o in { -0.8, 0.8 } do B(L, "Side", 1.7, 6.4, 0.06, -7.15, 3.6, z + o, BLUE:Lerp(C(0, 0, 0), 0.25), M.Metal) end
    B(L, "BackPanel", 0.06, 6.4, 1.66, -7.95, 3.6, z, BLUE:Lerp(C(0, 0, 0), 0.4), M.Metal); B(L, "Shelf", 1.6, 0.08, 1.56, -7.15, 5.4, z, STEEL, M.Metal)
    for k = 0, 3 do B(L, "Book", 1.1, 1.3, 0.26, -7.2, 1.05 + 0, z - 0.5 + k * 0.3, ({ C(170, 60, 50), C(60, 110, 150), C(214, 170, 70), C(70, 130, 90) })[k + 1], M.SmoothPlastic) end
    B(L, "Jacket", 0.3, 2.6, 1.2, -7.4, 3.9, z, C(196, 120, 50), M.Fabric); B(L, "Hook", 0.2, 0.1, 0.1, -7.6, 5.25, z, STEEL, M.Metal)
    B(L, "Lunchbag", 0.9, 0.8, 0.7, -7.2, 5.85, z, C(150, 110, 76), M.Fabric)
  end
  local D = G("Door", L)
  local hinge = CF(at(-6.3, z - 0.83, 3.6))
  local cf = hinge * CF(0, 0, 0.83)
  local slab = P(D, "Slab", V(0.12, 6.3, 1.62), cf, BLUE, M.Metal); slab.Reflectance = 0.04
  for k = 0, 4 do P(D, "Vent", V(0.05, 0.12, 1.0), cf * CF(0.07, 2.85 - k * 0.23, 0), C(14, 16, 22)) end
  for k = 0, 2 do P(D, "VentLow", V(0.05, 0.12, 1.0), cf * CF(0.07, -2.3 - k * 0.3, 0), C(14, 16, 22)) end
  P(D, "Seam", V(0.03, 6.3, 0.05), cf * CF(0.07, 0, 0.74), C(20, 34, 70)); P(D, "Seam", V(0.03, 6.3, 0.05), cf * CF(0.07, 0, -0.74), C(20, 34, 70))
  for _, sy in { -3, 3 } do for _, sz in { -0.68, 0.68 } do cyl(D, "Rivet", 0.1, 0.06, cf * CF(0.08, sy, sz) * CFrame.Angles(0, 0, rad(90)), STEEL, M.Metal) end end
  P(D, "HandlePlate", V(0.06, 1.1, 0.3), cf * CF(0.09, 0.2, 0.52), STEEL, M.Metal); P(D, "Handle", V(0.2, 0.5, 0.12), cf * CF(0.2, 0.2, 0.52), C(120, 124, 130), M.Metal)
  local plate = P(D, "Plate", V(0.05, 0.42, 0.8), cf * CF(0.09, 1.4, 0), C(236, 204, 80), M.Metal)
  txt(plate, Enum.NormalId.Right, tostring(n), C(24, 26, 34), Enum.Font.GothamBlack, 80)

  if STICK[n] then
    for k = 1, 3 do local s = P(D, "Sticker", V(0.02, 0.5, 0.5), cf * CF(0.075, rnd:NextNumber(-1.2, 1), rnd:NextNumber(-0.45, 0.45)) * CFrame.Angles(rnd:NextNumber(-0.4, 0.4), 0, 0), ({ C(250, 210, 70), C(240, 110, 150), C(120, 220, 170), C(250, 140, 60) })[rnd:NextInteger(1, 4)]); s.Shape = k == 2 and Enum.PartType.Block or s.Shape end
  end
  if n == 114 then   -- E.K. scratched as bare-metal grooves at Eli's head height (y ~4.3)
    local sc = G("Scratch", D)
    local function g(dy, dz, len, ang) local p = P(sc, "Groove", V(0.02, len, 0.06), cf * CF(0.075, 0.5 + dy, dz - 0.12) * CFrame.Angles(rad(ang), 0, 0), C(200, 204, 210), M.Metal); p.CastShadow = false end
    g(0, 0.42, 0.8, 0); g(0.36, 0.28, 0.3, 90); g(0, 0.3, 0.26, 90); g(-0.36, 0.28, 0.3, 90)        -- E (viewer's left is +Z)
    cyl(sc, "Dot", 0.07, 0.02, cf * CF(0.075, 0.14, -0.06) * CFrame.Angles(0, 0, rad(90)), C(200, 204, 210), M.Metal)
    g(0, -0.1, 0.8, 0); g(0.2, -0.27, 0.5, -38); g(-0.2, -0.27, 0.5, 38)                                    -- K
    cyl(sc, "Dot", 0.07, 0.02, cf * CF(0.075, 0.14, -0.62) * CFrame.Angles(0, 0, rad(90)), C(200, 204, 210), M.Metal)
  end
  D.WorldPivot = hinge
  if open then D:PivotTo(hinge * CFrame.Angles(0, rad(-78), 0))
    local mir = P(D, "Mirror", V(0.03, 0.9, 0.7), D.Slab.CFrame * CF(-0.08, 1.6, 0), C(200, 220, 230), M.Glass); mir.Reflectance = 0.5 end
  return L
end
-- numbers rise left to right as seen from the corridor; 114 at z 5.95
for i = 0, 23 do locker(129 - i, -19.55 + i * 1.7, i == 4); if i % 8 == 7 then task.wait() end end
-- bench opposite 114 with Owen's things
do
  local b = G("Bench", root)
  B(b, "Seat", 1.6, 0.25, 6, 6.6, 1.9, 5.95, WOOD, M.Wood); for _, o in { -2.6, 2.6 } do B(b, "Leg", 1.4, 1.8, 0.25, 6.6, 0.9, 5.95 + o, DARK, M.Metal) end
  local tin = B(b, "PencilTin", 0.5, 0.35, 1.5, 6.5, 2.2, 7.55, C(196, 60, 50), M.Metal); B(b, "TinLid", 0.5, 0.06, 1.5, 6.1, 2.06, 7.45, C(170, 50, 44), M.Metal)
  for k = 0, 3 do cyl(b, "Pencil", 0.08, 1.3, CF(at(6.4 + k * 0.1, 7.55, 2.42)) * CFrame.Angles(rad(90), 0, 0), ({ C(250, 200, 60), C(60, 130, 200), C(214, 70, 60), C(70, 160, 90) })[k + 1]) end
  local sk = B(b, "Sketchbook", 1.3, 0.12, 1.7, 6.5, 2.09, 5.15, C(40, 44, 56), M.SmoothPlastic); local pg = B(b, "SketchPage", 1.2, 0.02, 1.6, 6.5, 2.16, 5.15, C(244, 240, 228))
  local g = gui(pg, Enum.NormalId.Top, 80); frame(g, 0.5, 0.42, 0.34, 0.3, C(60, 66, 80), 0.1); frame(g, 0.5, 0.2, 0.2, 0.14, C(60, 66, 80), 0.2); frame(g, 0.3, 0.5, 0.08, 0.3, C(60, 66, 80)); frame(g, 0.7, 0.5, 0.08, 0.3, C(60, 66, 80)); frame(g, 0.42, 0.76, 0.08, 0.3, C(60, 66, 80)); frame(g, 0.58, 0.76, 0.08, 0.3, C(60, 66, 80))
  B(b, "Eraser", 0.25, 0.14, 0.5, 6.2, 2.1, 3.85, C(240, 150, 170))
end
task.wait()

-- ===================== lost-and-found nook (south end) =====================
do
  local nk = G("Nook", root)
  wall(nk, "SouthWall", CF(at(0, -48.3, 0)), 16, 13, 0.6, { { -3.5, 3.5, 3.4, 8.2 } }, WALL, M.Plaster)
  B(nk, "Counter", 8.4, 0.35, 2.2, 0, 3.4, -47.6, WOOD, M.Wood); B(nk, "CounterFront", 8, 3.2, 0.3, 0, 1.6, -46.8, BAND, M.Wood)
  local hatch = B(nk, "HatchGlass", 7, 4.4, 0.1, 0, 6, -48.3, C(190, 214, 230), M.Glass); hatch.Transparency = 0.6
  B(nk, "HatchFrameT", 7.6, 0.4, 0.8, 0, 8.4, -48.3, TRIM, M.Wood); for _, o in { -3.7, 3.7 } do B(nk, "HatchFrameS", 0.4, 5, 0.8, o, 5.9, -48.3, TRIM, M.Wood) end
  local sg = B(nk, "LostFoundSign", 9, 1.7, 0.25, 0, 10.2, -47.9, C(40, 70, 110), M.Wood); txt(sg, Enum.NormalId.Back, "LOST & FOUND", C(250, 236, 190))
  local bell = G("CounterBell", nk); cyl(bell, "Base", 0.9, 0.12, CF(at(2.6, -47.3, 3.64)), DARK, M.Metal); ball(bell, "Dome", 0.8, CF(at(2.6, -47.3, 3.75)), C(214, 180, 90), M.Metal).Size = V(0.8, 0.5, 0.8); cyl(bell, "Pin", 0.12, 0.2, CF(at(2.6, -47.3, 4.08)), DARK, M.Metal)
  B(nk, "SlipTray", 1.6, 0.2, 1.1, -2.5, 3.68, -47.4, C(60, 64, 72), M.Metal); for k = 0, 2 do paper(nk, CF(at(-2.5 + k * 0.06, -47.4, 3.8 + k * 0.02)) * CFrame.Angles(rad(90), 0, k * 0.1), 1.3, 0.9, C(250, 244, 200)) end
  local db = B(nk, "DateBoard", 3.4, 2.4, 0.2, -5.6, 6.6, -47.9, C(50, 78, 60), M.Slate); B(nk, "DateFrame", 3.7, 2.7, 0.12, -5.6, 6.6, -47.98, WOOD, M.Wood)
  local g = gui(db, Enum.NormalId.Back, 50); label(g, "TODAY IS", 0.5, 0.26, 0.8, 0.3, C(236, 236, 226), Enum.Font.PatrickHand); label(g, "MON OCT 3", 0.5, 0.66, 0.92, 0.46, C(255, 244, 200), Enum.Font.PatrickHand)
  -- office behind the hatch: desk, lit lamp, chair, cabinet, clerk spot
  B(nk, "OfficeFloor", 20, 0.4, 14, 0, -0.2, -55.6, C(120, 96, 80), M.WoodPlanks); B(nk, "OfficeBack", 20, 13, 0.6, 0, 6.5, -62.6, C(214, 204, 180), M.Plaster)
  for _, x in { -10, 10 } do B(nk, "OfficeSide", 0.6, 13, 14, x, 6.5, -55.6, C(214, 204, 180), M.Plaster) end; B(nk, "OfficeCeil", 20, 0.4, 14, 0, 13.2, -55.6, CEIL, M.Plastic)
  B(nk, "Desk", 6, 0.3, 3, 1, 3, -56, DWOOD, M.Wood); for _, o in { -2.7, 2.7 } do B(nk, "DeskLeg", 0.3, 2.9, 2.8, 1 + o, 1.45, -56, DWOOD, M.Wood) end
  local lamp = G("OfficeLamp", nk); cyl(lamp, "Base", 0.8, 0.12, CF(at(3.2, -56.4, 3.2)), DARK, M.Metal); cyl(lamp, "Stem", 0.12, 1.4, CF(at(3.2, -56.4, 3.9)), DARK, M.Metal)
  local shade = cyl(lamp, "Shade", 1.2, 0.8, CF(at(3.2, -56.4, 4.9)), C(70, 130, 96), M.SmoothPlastic); local gl = B(lamp, "Glow", 0.7, 0.1, 0.7, 3.2, 4.5, -56.4, C(255, 220, 160), M.Neon); light(gl, C(255, 206, 140), 1.4, 14, true)
  B(nk, "Cabinet", 3, 6.4, 1.8, -7, 3.2, -61, C(120, 126, 132), M.Metal); for k = 0, 3 do B(nk, "Drawer", 2.7, 1.3, 0.08, -7, 0.9 + k * 1.55, -60.06, C(140, 146, 152), M.Metal) end
  B(nk, "Corkboard", 5, 3, 0.2, 4, 7.4, -62.2, C(170, 130, 90), M.Fabric); for k = 0, 5 do paper(nk, CF(at(2.2 + (k % 3) * 1.6, -62.05, 8.1 - math.floor(k / 3) * 1.4)), 1.1, 1.1, ({ C(250, 244, 200), C(200, 230, 250), C(250, 210, 210) })[k % 3 + 1]) end
  root:SetAttribute("Clerk", at(0, -51.5, 0))
  -- THE BIN: painted wood crate on wheels, stencilled, five nameable things inside
  local bin = G("LostBin", root); local bc = CF(at(0.6, -43.8, 0))
  for _, s in { -1, 1 } do P(bin, "Side", V(4.2, 2, 0.28), bc * CF(0, 1.5, s * 1.16), C(196, 150, 70), M.WoodPlanks); P(bin, "End", V(0.28, 2, 2.6), bc * CF(s * 2.1, 1.5, 0), C(196, 150, 70), M.WoodPlanks) end
  P(bin, "Bottom", V(4.2, 0.25, 2.6), bc * CF(0, 0.62, 0), C(150, 110, 60), M.WoodPlanks)
  for _, s in { -1, 1 } do P(bin, "Rim", V(4.6, 0.3, 0.5), bc * CF(0, 2.6, s * 1.16), C(170, 120, 56), M.Wood); P(bin, "RimEnd", V(0.5, 0.3, 2.8), bc * CF(s * 2.1, 2.6, 0), C(170, 120, 56), M.Wood) end
  for _, sx in { -1.7, 1.7 } do for _, sz in { -1, 1 } do cyl(bin, "Wheel", 0.5, 0.25, bc * CF(sx, 0.25, sz) * CFrame.Angles(rad(90), 0, 0), DARK, M.Rubber) end end
  local st = P(bin, "Stencil", V(3.6, 1.1, 0.04), bc * CF(0, 1.5, 1.32), C(196, 150, 70)); st.Transparency = 1; txt(st, Enum.NormalId.Front, "LOST & FOUND", C(60, 44, 30), Enum.Font.SpecialElite)
  P(bin, "Mitten", V(0.7, 0.35, 0.9), bc * CF(-1.4, 2.55, -0.3) * CFrame.Angles(0, 0.5, 0.2), C(214, 70, 70), M.Fabric); ball(bin, "MittenThumb", 0.34, bc * CF(-1.75, 2.55, 0), C(214, 70, 70), M.Fabric)
  for k = 0, 4 do P(bin, "Scarf", V(0.9, 0.22, 0.6), bc * CF(-0.4 + k * 0.5, 2.5 + math.sin(k) * 0.15, 0.5 - k * 0.12) * CFrame.Angles(0, k * 0.35, k % 2 * 0.3), k % 2 == 0 and C(60, 120, 170) or C(236, 228, 210), M.Fabric) end
  local boot = G("Boot", bin); P(boot, "Foot", V(0.7, 0.5, 1.4), bc * CF(1.3, 2.5, -0.4) * CFrame.Angles(0.5, 0.4, 0), C(220, 180, 40), M.Rubber); P(boot, "Shaft", V(0.7, 1.3, 0.7), bc * CF(1.35, 3, -0.05) * CFrame.Angles(0.5, 0.4, 0), C(220, 180, 40), M.Rubber)
  local lb = P(bin, "Lunchbox", V(1.3, 0.9, 0.9), bc * CF(0.3, 2.5, -0.55) * CFrame.Angles(0.2, -0.3, 0), C(196, 60, 50), M.Metal); P(bin, "LunchHandle", V(0.6, 0.22, 0.1), lb.CFrame * CF(0, 0.55, 0), C(236, 236, 230), M.Plastic)
  local um = G("Umbrella", bin); cyl(um, "Canopy", 0.5, 3, bc * CF(-0.6, 3, 0.2) * CFrame.Angles(0, 0, rad(18)), C(60, 150, 140), M.Fabric); cyl(um, "Handle", 0.14, 1, bc * CF(-0.95, 4.95, 0.2) * CFrame.Angles(0, 0, rad(18)), DWOOD, M.Wood); P(um, "Crook", V(0.5, 0.14, 0.14), bc * CF(-1.3, 5.4, 0.2), DWOOD, M.Wood)
  local ct = G("CableTangle", bin); for k = 0, 9 do P(ct, "Cable", V(1.2, 0.09, 0.09), bc * CF(0.9 + math.sin(k * 1.7) * 0.35, 2.62 + k * 0.02, 0.45 + math.cos(k * 2.3) * 0.3) * CFrame.Angles(k * 0.4, k * 1.1, k * 0.7), k % 3 == 0 and C(236, 236, 230) or DARK, M.Plastic) end
  P(bin, "PhoneBrick", V(0.5, 0.4, 0.7), bc * CF(1.5, 2.7, 0.6) * CFrame.Angles(0.2, 0.5, 0), C(236, 236, 230), M.Plastic)
  root:SetAttribute("Bin", bc.Position); root:SetAttribute("DeviceInBin", (bc * CF(0.9, 2.75, 0.45)).Position)
end
task.wait()

-- ===================== Room 12 door, the open classroom door, stairwell doors =====================
local function doorLeaf(name, hinge, w, h, col, glassTop, toward)
  local d = G(name, root); local cf = hinge * CF(0, h / 2, w / 2)
  if glassTop then
    P(d, "Lower", V(0.34, h * 0.48, w), cf * CF(0, -h * 0.26, 0), col); P(d, "Panel", V(0.4, h * 0.3, w - 1.2), cf * CF(0, -h * 0.24, 0), col:Lerp(C(0, 0, 0), 0.14))
    for _, o in { -1, 1 } do P(d, "Stile", V(0.34, h * 0.52, 0.5), cf * CF(0, h * 0.24, o * (w / 2 - 0.25)), col) end
    P(d, "TopRail", V(0.34, 0.5, w), cf * CF(0, h / 2 - 0.25, 0), col)
    local g = P(d, "WiredGlass", V(0.1, h * 0.52 - 0.5, w - 1), cf * CF(0, h * 0.24 - 0.25, 0), C(190, 210, 220), M.Glass); g.Transparency = 0.55; g.CastShadow = false
    for k = 1, 5 do local wv = P(d, "Wire", V(0.11, h * 0.52 - 0.5, 0.03), cf * CF(0, h * 0.24 - 0.25, -w / 2 + 0.5 + k * (w - 1) / 6), C(90, 96, 100)); wv.CastShadow = false end
    for k = 1, 5 do local wh = P(d, "Wire", V(0.11, 0.03, w - 1), cf * CF(0, k * (h * 0.52 - 0.5) / 6, 0), C(90, 96, 100)); wh.CastShadow = false end
  else P(d, "Slab", V(0.34, h, w), cf, col, M.Wood) end
  P(d, "KickPlate", V(0.38, 0.9, w - 0.3), cf * CF(0, -h / 2 + 0.6, 0), C(200, 170, 90), M.Metal)
  for _, s in { -1, 1 } do P(d, "HandleRose", V(0.08, 0.6, 0.24), cf * CF(s * 0.2, -0.3, w / 2 - 0.5), C(186, 150, 84), M.Metal); P(d, "Handle", V(0.22, 0.1, 0.6), cf * CF(s * 0.3, -0.3, w / 2 - 0.7), C(186, 150, 84), M.Metal) end
  local latch = P(d, "Latch", V(0.16, 0.3, 0.22), cf * CF(0, -0.3, w / 2 + 0.08), C(200, 200, 204), M.Metal)
  d.WorldPivot = hinge; return d, cf
end
do
  local hinge = CF(at(-8.3, 32.85, 0))
  local d, cf = doorLeaf("Room12Door", hinge, 4.3, 8.1, C(128, 88, 60), true)
  local notice = G("Notice", d); local np = paper(notice, cf * CF(0.2, 1.2, -0.6), 0.04, 1, C(250, 244, 200)); np.Size = V(0.04, 1, 1.5)
  txt(np, Enum.NormalId.Right, "LATE? SEE OFFICE", C(170, 40, 40), Enum.Font.PatrickHand, 60); for _, o in { -0.6, 0.6 } do ball(notice, "Pin", 0.12, cf * CF(0.24, 1.6, -0.6 + o), C(214, 60, 60)) end
  notice.WorldPivot = cf * CF(0.2, 1.7, -0.6)
  B(root, "Room12FrameT", 1, 0.5, 5.2, -8.3, 8.45, 35, DWOOD, M.Wood); for _, o in { -2.4, 2.4 } do B(root, "Room12FrameS", 1, 8.4, 0.4, -8.3, 4.2, 35 + o, DWOOD, M.Wood) end
  local sg = B(root, "Room12Sign", 0.12, 1.3, 3.6, -7.9, 9.6, 35, C(40, 46, 60), M.Metal); local g = gui(sg, Enum.NormalId.Right, 60)
  label(g, "ROOM 12", 0.5, 0.3, 0.9, 0.5, C(250, 236, 190), Enum.Font.GothamBlack); label(g, "MR. HARLAN", 0.5, 0.75, 0.8, 0.34, C(226, 226, 220), Enum.Font.GothamBold)
  root:SetAttribute("Room12Door", at(-6, 35, 0))
  -- open classroom door (z -34) with a dressed room behind it
  local d2 = doorLeaf("ClassDoorOpen", CF(at(-8.3, -36.15, 0)), 4.3, 8.1, C(128, 88, 60), true); d2:PivotTo(CF(at(-8.3, -36.15, 0)) * CFrame.Angles(0, rad(-100), 0))
  local r = G("SideClassroom", root)
  B(r, "Floor", 30, 0.4, 26, -23.6, -0.2, -34, C(170, 130, 90), M.WoodPlanks); B(r, "Back", 0.6, 13, 26, -38.6, 6.5, -34, C(222, 226, 206), M.Plaster)
  for _, z in { -47, -21 } do B(r, "Side", 30, 13, 0.6, -23.6, 6.5, z, C(222, 226, 206), M.Plaster) end; B(r, "Ceil", 30, 0.4, 26, -23.6, 13.2, -34, CEIL, M.Plastic)
  for i = 0, 2 do for j = 0, 2 do local x, z = -16 - i * 6, -41 + j * 6
    B(r, "DeskTop", 3, 0.2, 2, x, 3.1, z, WOOD, M.Wood); for _, o in { -1.3, 1.3 } do B(r, "DeskLeg", 0.16, 3, 1.6, x + o, 1.5, z, STEEL, M.Metal) end
    B(r, "ChairSeat", 1.6, 0.16, 1.6, x, 1.9, z + 2, C(60, 110, 150), M.Plastic); B(r, "ChairBack", 1.6, 1.6, 0.16, x, 3, z + 2.8, C(60, 110, 150), M.Plastic) end end
  local bd = B(r, "Board", 0.2, 5, 14, -38.2, 6.4, -34, C(40, 70, 56), M.Slate); txt(bd, Enum.NormalId.Right, "ROOM 9   ART", C(236, 236, 226), Enum.Font.PatrickHand, 20)
  local wl = B(r, "WindowGlow", 12, 6, 0.2, -24, 7, -46.6, C(206, 226, 240), M.Neon); wl.CastShadow = false
  -- stairwell double doors, north end
  wall(root, "NorthWall", CF(at(0, 48.3, 0)), 16, 13, 0.6, { { -4.5, 4.5, 0, 8.6 } }, WALL, M.Plaster)
  local dl = doorLeaf("StairDoorL", CF(at(-4.4, 48.3, 0)) * CFrame.Angles(0, rad(-90), 0), 4.35, 8.5, C(96, 110, 130), true)
  local dr = doorLeaf("StairDoorR", CF(at(4.4, 48.3, 0)) * CFrame.Angles(0, rad(90), 0), 4.35, 8.5, C(96, 110, 130), true)
  local ex = B(root, "ExitSign", 2.6, 1, 0.3, 0, 9.6, 47.8, C(30, 120, 60), M.Neon); txt(ex, Enum.NormalId.Front, "EXIT", C(236, 255, 236)); light(ex, C(120, 255, 160), 0.4, 8)
  local sw = G("Stairwell", root)
  B(sw, "Landing", 16, 0.4, 8, 0, -0.2, 52.6, C(150, 150, 150), M.Concrete); B(sw, "Back", 16, 26, 0.6, 0, 13, 68.6, WALL, M.Plaster)
  for _, x in { -8.3, 8.3 } do B(sw, "Side", 0.6, 26, 20, x, 13, 58.6, WALL, M.Plaster) end; B(sw, "Ceil", 16, 0.4, 20, 0, 26, 58.6, CEIL, M.Plastic)
  for k = 0, 11 do B(sw, "Stair", 7.4, 1, 1, -4, 0.5 + k * 1, 57 + k * 0.95, C(128, 128, 132), M.Concrete) end
  B(sw, "Rail", 0.2, 0.25, 13.5, -0.2, 9.5, 62.5, DARK, M.Metal).CFrame = CF(at(-0.2, 62.4, 9.7)) * CFrame.Angles(rad(-46.5), 0, 0)
  local lw = B(sw, "LandingWindow", 5, 8, 0.2, 4, 15, 68.2, C(214, 232, 246), M.Neon); lw.CastShadow = false
  root:SetAttribute("StairGlass", at(0, 50.5, 0))   -- s21: the mask stands here, behind the wired glass
end
task.wait()

-- ===================== dressing along the corridor =====================
local dr = G("Dressing")
do   -- Harvest Fair banner across the corridor (two hinged halves lift in a draught), ladder under one end, tape
  local bn = G("Banner", dr)
  for s = -1, 1, 2 do local h = P(bn, "Half", V(5.6, 2.2, 0.06), CF(at(s * 2.85, -14, 10.6)), C(236, 150, 50), M.Fabric); h.CastShadow = false
    txt(h, Enum.NormalId.Back, s < 0 and "SAT OCT 29" or "HARVEST FAIR", C(70, 36, 20), Enum.Font.GothamBlack, 40); txt(h, Enum.NormalId.Front, s < 0 and "HARVEST FAIR" or "SAT OCT 29", C(70, 36, 20), Enum.Font.GothamBlack, 40); h:SetAttribute("Hinge", at(s * 5.7, -14, 11.7)) end
  for s = -1, 1, 2 do B(bn, "Cord", 2.4, 0.05, 0.05, s * 6.9, 11.7, -14, DARK) end
  local ld = G("Ladder", dr); for _, o in { -0.9, 0.9 } do P(ld, "Rail", V(0.22, 9.6, 0.3), CF(at(6.2, -14 + o, 4.7)) * CFrame.Angles(0, 0, rad(-12)), C(214, 170, 60), M.Metal) end
  for k = 0, 6 do P(ld, "Rung", V(0.2, 0.2, 1.8), CF(at(5.4 + k * 0.28, -14, 1.2 + k * 1.25)), C(200, 200, 204), M.Metal) end
  cyl(dr, "TapeRoll", 0.7, 0.3, CF(at(5.3, -12.6, 0.15)), C(214, 190, 120), M.Plastic)
end
do   -- notice board with 12 sheets (west wall north of the lockers), trophy case, fountain, bell, clock, extinguisher, alarm
  local nb = G("NoticeBoard", dr); B(nb, "Cork", 0.2, 4.4, 7, -7.9, 6.2, 26, C(176, 136, 96), M.Fabric); B(nb, "Frame", 0.14, 4.8, 7.4, -7.96, 6.2, 26, DWOOD, M.Wood)
  local cols = { C(250, 244, 200), C(200, 230, 250), C(250, 210, 210), C(214, 240, 200), C(244, 240, 228) }
  for k = 0, 11 do local p = paper(nb, CF(at(-7.78, 23.4 + (k % 4) * 1.75, 7.6 - math.floor(k / 4) * 1.4)) * CFrame.Angles(rnd:NextNumber(-0.06, 0.06), rad(90), 0), 1.4, 1.1, cols[k % 5 + 1]); p.Name = "Sheet"
    ball(nb, "Pin", 0.1, p.CFrame * CF(0, 0.45, 0.04), C(214, 60, 60)) end
  local tc = G("TrophyCase", dr); B(tc, "Carcass", 1.6, 6.6, 7, -7.2, 4.3, -27, DWOOD, M.Wood); local g = B(tc, "Glass", 0.1, 5.4, 6.4, -6.36, 4.5, -27, C(200, 220, 230), M.Glass); g.Transparency = 0.7
  B(tc, "Inside", 1.2, 5.6, 6.4, -7.1, 4.5, -27, C(236, 226, 200), M.Fabric).Material = M.Fabric
  for k = -1, 1 do local cx = -27 + k * 2; cyl(tc, "CupBase", 0.7, 0.3, CF(at(-6.9, cx, 3.2)), DARK, M.Wood); cyl(tc, "CupStem", 0.2, 0.6, CF(at(-6.9, cx, 3.6)), C(226, 190, 90), M.Metal)
    cyl(tc, "Cup", 0.9 - math.abs(k) * 0.15, 1 + (k == 0 and 0.4 or 0), CF(at(-6.9, cx, 4.5)), C(226, 190, 90), M.Metal).Reflectance = 0.2 end
  B(tc, "Shelf", 1.3, 0.1, 6.4, -7.1, 5.6, -27, C(200, 190, 170), M.Wood); local ph = B(tc, "TeamPhoto", 0.08, 1.3, 2, -6.7, 6.4, -27, C(90, 130, 96)); B(tc, "PhotoFrame", 0.06, 1.5, 2.2, -6.74, 6.4, -27, DARK, M.Wood)
  local pg = gui(ph, Enum.NormalId.Right, 60); for k = 0, 5 do frame(pg, 0.14 + k * 0.145, 0.5, 0.1, 0.4, ({ C(214, 70, 60), C(236, 228, 210) })[k % 2 + 1], 0.2); frame(pg, 0.14 + k * 0.145, 0.24, 0.08, 0.16, C(230, 190, 150), 0.5) end
  local st = B(tc, "Strip", 0.2, 0.1, 6, -6.6, 7.2, -27, C(255, 236, 190), M.Neon); light(st, C(255, 226, 170), 0.6, 7)
  local fo = G("Fountain", dr); B(fo, "Body", 1.3, 2.6, 1.6, -7.3, 2.3, 23.2, C(200, 204, 208), M.Metal); B(fo, "Basin", 1.2, 0.2, 1.4, -7.2, 3.65, 23.2, C(150, 154, 160), M.Metal); cyl(fo, "Spout", 0.14, 0.4, CF(at(-7.5, 23.2, 3.95)), STEEL, M.Metal); B(fo, "Bar", 0.1, 0.4, 1.3, -6.62, 3.2, 23.2, STEEL, M.Metal)
  local wb = G("WallBell", dr); local bc = CF(at(-7.86, 12, 10.6)) * CFrame.Angles(0, 0, rad(90))
  cyl(wb, "BackPlate", 1.7, 0.2, bc, DARK, M.Metal); local dome = ball(wb, "Dome", 1.3, CF(at(-7.5, 12, 10.6)), C(196, 40, 36), M.Metal); dome.Size = V(0.7, 1.3, 1.3); dome.Reflectance = 0.15
  cyl(wb, "Nut", 0.24, 0.2, CF(at(-7.1, 12, 10.6)) * CFrame.Angles(0, 0, rad(90)), STEEL, M.Metal)
  local hm = G("Hammer", wb); P(hm, "Arm", V(0.12, 0.9, 0.12), CF(at(-7.5, 12.95, 10.25)) * CFrame.Angles(rad(-25), 0, 0), STEEL, M.Metal); ball(hm, "Head", 0.28, CF(at(-7.5, 12.78, 10.62)), STEEL, M.Metal); hm.WorldPivot = CF(at(-7.5, 13.15, 9.85))
  B(wb, "Coil", 0.4, 0.5, 0.6, -7.6, 9.7, 13.2, DARK, M.Metal)
  local ck = G("Clock", dr); local cc = CF(at(-7.86, -24.2, 10.4))
  cyl(ck, "Rim", 2.2, 0.24, cc * CFrame.Angles(0, 0, rad(90)), DARK, M.Metal); local face = cyl(ck, "Face", 1.96, 0.26, cc * CFrame.Angles(0, 0, rad(90)), C(244, 240, 228))
  for k = 0, 11 do P(ck, "Tick", V(0.02, 0.2, 0.06), cc * CF(0.14, 0, 0) * CFrame.Angles(k * 0.5236, 0, 0) * CF(0, 0.8, 0), DARK) end
  local function hand(name, len, w, ang, col) local m = G(name, ck); P(m, "Bar", V(0.03, len, w), cc * CF(0.16, 0, 0) * CFrame.Angles(ang, 0, 0) * CF(0, len / 2 - 0.1, 0), col); m.WorldPivot = cc * CF(0.16, 0, 0) * CFrame.Angles(ang, 0, 0); return m end
  hand("HourHand", 0.55, 0.1, rad(-255), DARK); hand("MinuteHand", 0.82, 0.07, rad(-180), DARK); hand("SecondHand", 0.9, 0.035, rad(-60), C(196, 40, 36))
  local fx = G("Extinguisher", dr); cyl(fx, "Tank", 0.7, 1.9, CF(at(7.5, 30, 3.4)), C(196, 40, 36), M.Metal); cyl(fx, "Neck", 0.3, 0.4, CF(at(7.5, 30, 4.5)), DARK, M.Metal); B(fx, "Lever", 0.6, 0.12, 0.2, 7.3, 4.75, 30, DARK, M.Metal); B(fx, "Bracket", 0.1, 1, 1, 7.9, 3.4, 30, STEEL, M.Metal)
  local fl = B(fx, "Label", 0.5, 0.6, 0.02, 7.5, 3.5, 29.64, C(244, 240, 228))
  local al = B(dr, "AlarmBox", 0.3, 1.1, 0.9, 7.85, 5.2, 33.5, C(196, 40, 36), M.Metal); txt(al, Enum.NormalId.Left, "FIRE", C(250, 244, 230), Enum.Font.GothamBlack, 60)
end
do   -- radiators under two windows, recycling bin, fern, stack of chairs, wet-floor sign, janitor's trolley + mop, pumpkin, trombone case
  for _, z in { -22.5, 22.5 } do local r = G("Radiator", dr); for k = -5, 5 do B(r, "Fin", 0.5, 2.2, 0.42, 7.6, 1.5, z + k * 0.5, C(226, 224, 216), M.Metal) end; B(r, "Pipe", 0.16, 0.16, 6.4, 7.6, 0.3, z, STEEL, M.Metal) end
  local rb = B(dr, "RecyclingBin", 1.6, 2.6, 1.6, 7, 1.3, 38.5, C(50, 120, 180), M.Plastic); txt(rb, Enum.NormalId.Left, "PAPER", C(240, 244, 250), Enum.Font.GothamBold, 40); B(dr, "RecyclingLid", 1.7, 0.2, 1.7, 7, 2.7, 38.5, C(40, 96, 150), M.Plastic)
  local fn = G("Fern", dr); cyl(fn, "Pot", 1.6, 1.5, CF(at(6.6, -44.5, 0.75)), C(170, 96, 70), M.Slate); for k = 0, 9 do P(fn, "Frond", V(0.18, 2.6, 0.8), CF(at(6.6, -44.5, 1.6)) * CFrame.Angles(0, k * 0.63, 0) * CFrame.Angles(rad(38 + (k % 3) * 10), 0, 0) * CF(0, 1.3, 0), C(64, 120, 62):Lerp(C(110, 150, 70), (k % 3) / 3), M.Grass) end
  local cs = G("ChairStack", dr); for k = 0, 4 do B(cs, "Seat", 1.7, 0.16, 1.7, 6.6, 1.8 + k * 0.42, 43.5, C(196, 96, 50), M.Plastic); B(cs, "Back", 0.16, 1.5, 1.7, 7.4, 2.7 + k * 0.42, 43.5, C(196, 96, 50), M.Plastic) end
  for _, o in { { -0.75, -0.75 }, { 0.75, -0.75 }, { -0.75, 0.75 }, { 0.75, 0.75 } } do B(cs, "Leg", 0.12, 1.8, 0.12, 6.6 + o[1], 0.9, 43.5 + o[2], STEEL, M.Metal) end
  local wf = G("WetFloorSign", dr); for s = -1, 1, 2 do local p = P(wf, "Panel", V(1.5, 2.6, 0.08), CF(at(1.5, 16 + s * 0.5, 1.25)) * CFrame.Angles(rad(s * -20), 0, 0), C(244, 204, 50), M.Plastic); txt(p, s > 0 and Enum.NormalId.Front or Enum.NormalId.Back, "WET FLOOR", C(30, 30, 34), Enum.Font.GothamBlack, 40) end
  local jt = G("JanitorTrolley", dr); local jc = CF(at(2.6, 21, 0))
  P(jt, "Bucket", V(1.8, 1.6, 2.4), jc * CF(0, 1.3, 0), C(236, 204, 60), M.Plastic); P(jt, "Water", V(1.6, 0.1, 2.2), jc * CF(0, 2, 0), C(120, 150, 170), M.Glass); P(jt, "Wringer", V(1.9, 0.8, 0.9), jc * CF(0, 2.4, 0.8), C(60, 100, 170), M.Plastic)
  for _, sx in { -0.8, 0.8 } do for _, sz in { -1, 1 } do cyl(jt, "Wheel", 0.5, 0.2, jc * CF(sx, 0.25, sz) * CFrame.Angles(0, 0, rad(90)), DARK, M.Rubber) end end
  local mop = G("Mop", dr); local mc = CF(at(0.6, 19, 0)); P(mop, "Head", V(3, 0.3, 0.9), mc * CF(0, 0.15, 0), C(214, 214, 220), M.Fabric); cyl(mop, "Handle", 0.16, 6.4, mc * CF(0, 2.9, -1.3) * CFrame.Angles(rad(-25), 0, 0), C(196, 160, 110), M.Wood); mop.WorldPivot = mc
  local wet = B(dr, "WetPatch", 6, 0.02, 9, 1, 0.012, 13, C(150, 170, 186), M.Glass); wet.Transparency = 0.6; wet.Reflectance = 0.25; wet.CastShadow = false
  root:SetAttribute("Janitor", at(0.6, 20.6, 0))
  local pk = G("PaperPumpkin", dr); local pc = CF(at(5, -30, 0)); for k = 0, 2 do local b = ball(pk, "Body", 2.6, pc * CF(0, 1.2, 0) * CFrame.Angles(0, k * 1.05, 0), C(232, 128, 44)); b.Size = V(2.6, 2.3, 1.7) end; cyl(pk, "Stem", 0.4, 0.7, pc * CF(0, 2.6, 0), C(96, 120, 60))
  local tb = G("TromboneCase", dr); local tcf = CF(at(-5.6, 41.5, 0)) * CFrame.Angles(0, rad(12), 0); P(tb, "Body", V(1.3, 1.5, 6), tcf * CF(0, 0.75, 0), DARK, M.Leather); P(tb, "Bell", V(1.5, 1.9, 2.2), tcf * CF(0, 0.95, -2.2), DARK, M.Leather)
  for _, o in { -1.5, 1.5 } do P(tb, "Clasp", V(0.1, 0.3, 0.3), tcf * CF(0.68, 1, o), C(214, 180, 90), M.Metal) end; P(tb, "Handle", V(0.2, 0.3, 1.2), tcf * CF(0.75, 0.9, 0), C(60, 60, 66), M.Leather)
end
-- dust in the sun
local dust = Instance.new("Folder"); dust.Name = "Dust"; dust.Parent = root
for i = 1, 30 do local p = P(dust, "Mote", V(0.06, 0.06, 0.06), CF(at(rnd:NextNumber(-4, 7), rnd:NextNumber(-40, 40), rnd:NextNumber(2, 10))), C(255, 244, 220), M.Neon); p.CastShadow = false; p.Transparency = 0.3; p:SetAttribute("Home", p.Position) end
task.wait()

-- ===================== outside the windows (east): yard, maples, flagpole, yellow bus =====================
do
  local yd = G("Yard", root)
  B(yd, "Grass", 220, 1, 260, 120, -0.9, 0, C(104, 146, 76), M.Grass); B(yd, "YardPath", 12, 0.1, 200, 20, -0.36, 0, C(170, 166, 158), M.Concrete); B(yd, "Road", 26, 0.1, 260, 62, -0.36, 0, C(70, 72, 78), M.Concrete)
  for k = 0, 6 do local z = -62 + k * 21; local cf = CF(at(32 + (k % 2) * 5, z, -0.4))
    cyl(yd, "Trunk", 1.5, 10, cf * CF(0, 5, 0), C(86, 64, 50), M.Wood); local cr = G("Crown", yd)
    for j = 1, 6 do ball(cr, "Leaves", rnd:NextNumber(6, 8), cf * CF(math.cos(j) * 3, 12 + (j % 3), math.sin(j) * 3), ({ C(226, 120, 44), C(236, 170, 60), C(196, 76, 44) })[j % 3 + 1], M.Grass) end; cr.WorldPivot = cf * CF(0, 9, 0) end
  local fp = G("Flagpole", yd); cyl(fp, "Pole", 0.4, 30, CF(at(20, -6, 14.6)), C(210, 212, 216), M.Metal); ball(fp, "Finial", 0.8, CF(at(20, -6, 29.8)), C(226, 190, 90), M.Metal)
  local fg = G("Flag", fp); for k = 0, 2 do B(fg, "Stripe", 0.08, 1.3, 6, 20, 27.9 - k * 1.3, -2.8, ({ C(40, 80, 150), C(240, 240, 236), C(196, 50, 44) })[k + 1], M.Fabric) end; fg.WorldPivot = CF(at(20, -6, 27))
  local bus = G("Bus", yd); local bc = CF(at(60, 18, -0.3))
  P(bus, "Body", V(9, 8, 30), bc * CF(0, 5.6, 0), C(240, 190, 40), M.SmoothPlastic); P(bus, "Hood", V(8.4, 4, 5), bc * CF(0, 3.6, -17.4), C(240, 190, 40), M.SmoothPlastic); P(bus, "Stripe", V(9.1, 0.5, 30), bc * CF(0, 4.4, 0), DARK)
  for k = -5, 5 do for _, s in { -1, 1 } do P(bus, "Window", V(0.1, 2.4, 2.1), bc * CF(s * 4.52, 7.2, k * 2.6), C(60, 80, 100), M.Glass) end end
  for _, sz in { -11, 10 } do for _, s in { -1, 1 } do cyl(bus, "Wheel", 3.2, 1.1, bc * CF(s * 4, 1.6, sz) * CFrame.Angles(0, 0, rad(90)), C(24, 24, 26), M.Rubber) end end
  local bs = P(bus, "Sign", V(0.1, 1, 9), bc * CF(-4.56, 9, 0), C(240, 190, 40)); txt(bs, Enum.NormalId.Left, "SCHOOL BUS", DARK, Enum.Font.GothamBlack, 30)
  for k = 0, 9 do B(yd, "FencePost", 0.4, 5, 0.4, 46, 2, -90 + k * 20, DARK, M.Metal) end; B(yd, "FenceRail", 0.2, 0.2, 200, 46, 4.3, 0, DARK, M.Metal); B(yd, "FenceRail", 0.2, 0.2, 200, 46, 0.6, 0, DARK, M.Metal)
  for k = 0, 5 do B(yd, "FarHouse", 20, 16 + (k % 3) * 5, 24, 96, 8 + (k % 3) * 2.5, -85 + k * 34, ({ C(170, 100, 80), C(206, 190, 160), C(140, 150, 170) })[k % 3 + 1], M.Brick) end
  B(yd, "SchoolFaceS", 60, 30, 0.6, -22, 15, -63, C(170, 110, 86), M.Brick); B(yd, "SchoolFaceN", 60, 30, 0.6, -22, 15, 69, C(170, 110, 86), M.Brick)
end

-- story spots
root:SetAttribute("Origin", O)
root:SetAttribute("Locker114", at(-5.2, 5.95, 0)); root:SetAttribute("Bench", at(5.4, 5.95, 0)); root:SetAttribute("EliAtBin", at(0.6, -41.4, 0))
root:SetAttribute("LensS4", at(-4.5, -30, 4.2)); root:SetAttribute("BellView", at(-2, 12, 0))
for _, d in root:GetDescendants() do if d:IsA("BasePart") and d.Material == M.Wood and d.Color == TRIM then d.Material = M.SmoothPlastic end end
local n = 0; for _, d in root:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
return "SetSchoolOMS corridor built: " .. n .. " parts"
