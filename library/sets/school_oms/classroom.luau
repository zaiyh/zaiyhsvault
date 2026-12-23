-- One More Second (2026-12-22): Room 12, the classroom behind the corridor's Room 12 door. Run AFTER corridor.luau
-- (it adds Model "Room12" inside SetSchoolOMS). Room: x -48..-8.6, z 16..48, floor y 0, ceiling 13.
-- Board wall north (z 48), windows west (x -48, afternoon sun), door east (the corridor's Room 12 door at z 35).
-- 5 rows x 4 desks: columns x -40, -33.5, -27, -20.5 (6.5 apart), rows z 39, 33.5, 28, 22.5, 17... rows face +Z (the board).
-- Eli sits in row 3 by the windows: desk "Desk_3_1" at x -40, z 28. Attributes SeatR_C give each seat's world position.
-- Rigged, found by name: Model "Clock" (SecondHand), Model "Blinds" (children "Slat"), Model "FishTank" (Fish1, Fish2,
-- Folder Bubbles), Model "Mobile" (pivot = string top), Model "Juice" on Eli's desk (Cup, Sheet, Spill).
local root = assert(workspace:FindFirstChild("SetSchoolOMS"), "run corridor.luau first")
local O = root:GetAttribute("Origin")
local old = root:FindFirstChild("Room12"); if old then old:Destroy() end
local room = Instance.new("Model"); room.Name = "Room12"; room.Parent = root
do local r0 = root; root = room; _G.__oms_school = r0 end
-- @helpers
local school = _G.__oms_school
local SAGE, CREAM, CEIL, TRIM = C(150, 172, 146), C(238, 230, 208), C(226, 226, 220), C(240, 236, 226)
local WOOD, DWOOD, STEEL, DARK = C(178, 134, 90), C(110, 78, 56), C(170, 174, 180), C(36, 38, 44)
local function B(parent, name, sx, sy, sz, x, y, z, col, mat) return P(parent, name, V(sx, sy, sz), CF(at(x, z, y)), col, mat) end
local function txt(part, face, s, col, font, ppu) local g = gui(part, face, ppu or 50); return label(g, s, 0.5, 0.5, 0.94, 0.86, col, font or Enum.Font.GothamBlack) end
local function paper(parent, cf, w, h, col) local p = P(parent, "Sheet", V(w, h, 0.04), cf, col or C(244, 240, 228)); p.CastShadow = false; return p end
local X0, X1, Z0, Z1 = -48, -8.6, 16, 48

-- ===================== shell =====================
local sh = G("Shell")
for x = X0, X1 - 1, 2.4 do local p = B(sh, "Plank", 2.36, 0.4, Z1 - Z0, x + 1.2, -0.2, (Z0 + Z1) / 2, C(176, 132, 88):Lerp(C(150, 110, 74), (math.floor(x) % 3) / 3), M.WoodPlanks) end
B(sh, "Ceiling", X1 - X0, 0.5, Z1 - Z0, (X0 + X1) / 2, 13.25, (Z0 + Z1) / 2, CEIL, M.Plastic)
-- north wall (board), south wall (cubbies, coats), west wall with four windows
B(sh, "NorthWall", X1 - X0, 13, 0.6, (X0 + X1) / 2, 6.5, Z1 + 0.3, CREAM, M.Plaster); B(sh, "NorthPanel", X1 - X0, 3.6, 0.1, (X0 + X1) / 2, 1.8, Z1 - 0.04, SAGE, M.Plaster)
B(sh, "SouthWall", X1 - X0, 13, 0.6, (X0 + X1) / 2, 6.5, Z0 - 0.3, CREAM, M.Plaster); B(sh, "SouthPanel", X1 - X0, 3.6, 0.1, (X0 + X1) / 2, 1.8, Z0 + 0.04, SAGE, M.Plaster)
local holes = {}; for k = 0, 3 do local c = 20.5 + k * 7.6; table.insert(holes, { c - 2.9, c + 2.9, 3.4, 11 }) end
for _, o in holes do o[1] -= 32; o[2] -= 32 end   -- wall() wants x from the wall's own centre (z 32)
wall(sh, "WestWall", CF(at(X0 - 0.3, 32, 0)) * CFrame.Angles(0, rad(-90), 0), 32, 13, 0.6, holes, CREAM, M.Plaster)
B(sh, "WestPanel", 0.1, 3.4, Z1 - Z0, X0 + 0.04, 1.7, (Z0 + Z1) / 2, SAGE, M.Plaster)
B(sh, "EastPanel", 0.1, 3.6, 16, X1 - 0.3, 1.8, 24.4, SAGE, M.Plaster); B(sh, "EastPanelN", 0.1, 3.6, 10, X1 - 0.3, 1.8, 42.6, SAGE, M.Plaster)
B(sh, "EastInner", 0.1, 9.4, 16, X1 - 0.3, 8.3, 24.4, CREAM, M.Plaster); B(sh, "EastInnerN", 0.1, 9.4, 10, X1 - 0.3, 8.3, 42.6, CREAM, M.Plaster); B(sh, "EastOverDoor", 0.1, 4.4, 5.4, X1 - 0.3, 10.8, 35, CREAM, M.Plaster)
for _, z in { Z0 + 0.1, Z1 - 0.1 } do B(sh, "Skirting", X1 - X0, 0.5, 0.16, (X0 + X1) / 2, 0.25, z, DWOOD, M.Wood) end
local blinds = G("Blinds", room)
for k = 0, 3 do
  local c = 20.5 + k * 7.6
  local g = B(sh, "WindowGlass", 0.12, 7.6, 5.8, X0 - 0.3, 7.2, c, C(190, 214, 230), M.Glass); g.Transparency = 0.7; g.CastShadow = false
  B(sh, "Sill", 1.5, 0.3, 6.4, X0 + 0.5, 3.25, c, TRIM); B(sh, "Head", 0.8, 0.4, 6.4, X0, 11.2, c, TRIM); B(sh, "Mullion", 0.4, 7.6, 0.3, X0 - 0.3, 7.2, c, TRIM)
  B(blinds, "BlindBox", 0.6, 0.4, 6.2, X0 + 0.4, 10.9, c, TRIM)
  for j = 0, 13 do local s = P(blinds, "Slat", V(0.5, 0.06, 5.9), CF(at(X0 + 0.45, c, 10.5 - j * 0.5)) * CFrame.Angles(0, 0, rad(-28)), C(236, 230, 214)); s:SetAttribute("Home", s.CFrame) end
  if k % 2 == 0 then for j = 0, 5 do local lf = paper(room, CF(at(X0 - 0.2, c - 2 + (j % 3) * 1.8, 5 + math.floor(j / 3) * 3.2)) * CFrame.Angles(rnd:NextNumber(-0.5, 0.5), rad(90), 0), 0.8, 0.9, ({ C(226, 120, 44), C(236, 170, 60), C(196, 76, 44) })[j % 3 + 1]); lf.Name = "PaperLeaf" end end
end
for _, z in { 24.3, 39.5 } do local r = G("Radiator", room); for k = -5, 5 do B(r, "Fin", 0.5, 2.2, 0.42, X0 + 0.7, 1.5, z + k * 0.5, C(226, 224, 216), M.Metal) end end
-- six hanging lamps
for i = 0, 1 do for j = 0, 2 do
  local x, z = -38 + i * 18, 21.5 + j * 10.5
  B(sh, "LampCord", 0.08, 2.4, 0.08, x, 11.8, z, DARK); local sd = cyl(sh, "LampShade", 2.4, 0.8, CF(at(x, z, 10.3)), C(60, 90, 80), M.Metal)
  local gl = cyl(sh, "LampGlow", 1.6, 0.14, CF(at(x, z, 9.92)), C(255, 236, 200), M.Neon); gl.CastShadow = false; light(gl, C(255, 228, 190), 0.5, 16)
end end
task.wait()

-- ===================== board wall =====================
do
  local bw = G("BoardWall", room)
  local bd = B(bw, "Board", 18, 5.6, 0.2, -30, 6.8, Z1 - 0.14, C(44, 76, 60), M.Slate); B(bw, "BoardFrame", 18.6, 6.2, 0.14, -30, 6.8, Z1 - 0.06, WOOD, M.Wood)
  local g = gui(bd, Enum.NormalId.Front, 30); label(g, "7 x 8 =", 0.34, 0.42, 0.5, 0.5, C(240, 240, 232), Enum.Font.PatrickHand); label(g, "MATH TEST FRI", 0.76, 0.2, 0.4, 0.22, C(255, 236, 160), Enum.Font.PatrickHand)
  B(bw, "ChalkTray", 18, 0.2, 0.5, -30, 3.9, Z1 - 0.4, WOOD, M.Wood); for k = 0, 3 do B(bw, "Chalk", 0.5, 0.14, 0.14, -34 + k * 2.2, 4.07, Z1 - 0.4, ({ C(244, 244, 240), C(250, 220, 120), C(240, 170, 190), C(244, 244, 240) })[k + 1]) end
  B(bw, "Duster", 1, 0.3, 0.5, -24, 4.15, Z1 - 0.4, C(60, 60, 66), M.Fabric)
  local st = B(bw, "AlphabetStrip", 30, 0.9, 0.08, -29, 11.3, Z1 - 0.06, C(244, 240, 228)); txt(st, Enum.NormalId.Front, "Aa Bb Cc Dd Ee Ff Gg Hh Ii Jj Kk Ll Mm Nn Oo Pp Qq Rr Ss Tt Uu Vv Ww Xx Yy Zz", C(40, 60, 120), Enum.Font.PatrickHand, 30)
  local mp = B(bw, "Map", 6, 4.4, 0.1, -14.5, 7.2, Z1 - 0.08, C(150, 196, 220)); local mg = gui(mp, Enum.NormalId.Front, 30)
  for k, b in { { 0.25, 0.4, 0.22, 0.36 }, { 0.32, 0.72, 0.12, 0.3 }, { 0.55, 0.36, 0.2, 0.3 }, { 0.6, 0.7, 0.14, 0.28 }, { 0.8, 0.45, 0.2, 0.3 } } do frame(mg, b[1], b[2], b[3], b[4], ({ C(120, 170, 96), C(214, 190, 120), C(170, 196, 120) })[k % 3 + 1], 0.3, k * 17) end
  B(bw, "MapRod", 6.4, 0.2, 0.2, -14.5, 9.5, Z1 - 0.12, DWOOD, M.Wood)
  local ps = B(bw, "Poster", 3.6, 4.6, 0.08, -44.4, 7.4, Z1 - 0.06, C(250, 226, 150)); local pg = gui(ps, Enum.NormalId.Front, 40)
  label(pg, "THINK", 0.5, 0.2, 0.9, 0.24, C(170, 50, 40), Enum.Font.GothamBlack); label(pg, "BEFORE", 0.5, 0.46, 0.9, 0.2, C(40, 50, 70), Enum.Font.GothamBlack); label(pg, "YOU ACT", 0.5, 0.72, 0.9, 0.22, C(170, 50, 40), Enum.Font.GothamBlack)
  local fl = G("Flag", bw); cyl(fl, "Pole", 0.16, 5, CF(at(-11, Z1 - 0.9, 9.4)) * CFrame.Angles(rad(-25), 0, 0), C(214, 180, 90), M.Metal); for k = 0, 2 do B(fl, "Stripe", 3, 0.7, 0.06, -12.6, 10.6 - k * 0.7, Z1 - 1.6, ({ C(40, 80, 150), C(240, 240, 236), C(196, 50, 44) })[k + 1], M.Fabric) end
  local ck = G("Clock", room); local cc = CF(at(-30, Z1 - 0.12, 11.4)) * CFrame.Angles(0, rad(90), 0)   -- faces -Z (into the room)
  cyl(ck, "Rim", 2, 0.24, cc * CFrame.Angles(0, 0, rad(90)), DARK, M.Metal); cyl(ck, "Face", 1.78, 0.26, cc * CFrame.Angles(0, 0, rad(90)), C(244, 240, 228))
  for k = 0, 11 do P(ck, "Tick", V(0.02, 0.18, 0.05), cc * CF(0.14, 0, 0) * CFrame.Angles(k * 0.5236, 0, 0) * CF(0, 0.74, 0), DARK) end
  local function hand(name, len, w, ang, col) local m = G(name, ck); P(m, "Bar", V(0.03, len, w), cc * CF(0.16, 0, 0) * CFrame.Angles(ang, 0, 0) * CF(0, len / 2 - 0.1, 0), col); m.WorldPivot = cc * CF(0.16, 0, 0) * CFrame.Angles(ang, 0, 0) end
  hand("HourHand", 0.5, 0.1, rad(105), DARK); hand("MinuteHand", 0.75, 0.07, rad(180), DARK); hand("SecondHand", 0.82, 0.035, rad(40), C(196, 40, 36))
  -- teacher's desk: mug, apple, stack of tests, pencil pot; projector on a cart
  local td = G("TeacherDesk", room)
  B(td, "Top", 7, 0.3, 3.2, -16, 3.3, 42.5, DWOOD, M.Wood); B(td, "Front", 7, 3, 0.2, -16, 1.7, 41, DWOOD, M.Wood); for _, o in { -3.3, 3.3 } do B(td, "Side", 0.2, 3.2, 3, -16 + o, 1.6, 42.5, DWOOD, M.Wood) end
  local mug = G("Mug", td); cyl(mug, "Body", 0.7, 0.8, CF(at(-13.8, 42, 3.85)), C(244, 240, 232)); cyl(mug, "Band", 0.74, 0.22, CF(at(-13.8, 42, 3.85)), C(60, 110, 170)); B(mug, "Handle", 0.14, 0.5, 0.3, -13.3, 3.85, 42, C(244, 240, 232))
  ball(td, "Apple", 0.7, CF(at(-15, 43.2, 3.8)), C(196, 44, 44)).Reflectance = 0.1; cyl(td, "AppleStem", 0.06, 0.24, CF(at(-15, 43.2, 4.22)), DWOOD)
  for k = 0, 7 do paper(td, CF(at(-17.6 + rnd:NextNumber(-0.05, 0.05), 42.4, 3.47 + k * 0.03)) * CFrame.Angles(rad(90), 0, rnd:NextNumber(-0.06, 0.06)), 1.6, 2.1) end
  cyl(td, "PencilPot", 0.6, 0.8, CF(at(-18.8, 43.3, 3.85)), C(70, 130, 96), M.Metal); for k = 0, 3 do cyl(td, "Pencil", 0.08, 1.1, CF(at(-18.8 + (k - 1.5) * 0.12, 43.3, 4.5)) * CFrame.Angles(rad(k * 6 - 9), 0, rad(k * 5 - 8)), ({ C(250, 200, 60), C(60, 130, 200), C(214, 70, 60), C(70, 160, 90) })[k + 1]) end
  B(td, "Chair", 2, 0.2, 2, -16, 2, 45.4, C(60, 60, 66), M.Fabric); B(td, "ChairBack", 2, 2.4, 0.2, -16, 3.3, 46.4, C(60, 60, 66), M.Fabric)
  local pj = G("Projector", room); B(pj, "Cart", 2.6, 0.2, 2, -23, 3, 40, STEEL, M.Metal); for _, o in { { -1.2, -0.9 }, { 1.2, -0.9 }, { -1.2, 0.9 }, { 1.2, 0.9 } } do B(pj, "Leg", 0.14, 3, 0.14, -23 + o[1], 1.5, 40 + o[2], STEEL, M.Metal) end
  B(pj, "Body", 1.8, 0.7, 1.5, -23, 3.45, 40, C(226, 226, 220), M.Plastic); cyl(pj, "Lens", 0.5, 0.4, CF(at(-23, 40.9, 3.5)) * CFrame.Angles(0, rad(90), 0), DARK, M.Glass)
  school:SetAttribute("Harlan", at(-26, 45.6, 0)); school:SetAttribute("HarlanDoor", at(-10.6, 35, 0))
end
task.wait()

-- ===================== desks, chairs, bags =====================
local COLS, ROWS = { -40, -33.5, -27, -20.5 }, { 39, 33.5, 28, 22.5, 18.6 }
local BAGS = { C(196, 60, 50), C(60, 110, 170), C(70, 140, 100), C(214, 170, 60), C(150, 90, 170), C(60, 60, 70) }
local desks = G("Desks", room)
for r, z in ROWS do for c, x in COLS do
  local d = G("Desk_" .. r .. "_" .. c, desks)
  B(d, "Top", 3.4, 0.22, 2.2, x, 3.09, z, WOOD, M.Wood); B(d, "Tray", 3, 0.5, 1.8, x, 2.7, z, C(120, 124, 130), M.Metal); B(d, "PencilGroove", 2, 0.03, 0.12, x, 3.205, z + 0.85, C(140, 104, 70))
  for _, o in { -1.5, 1.5 } do B(d, "Leg", 0.16, 2.9, 0.16, x + o, 1.45, z + 0.9, STEEL, M.Metal); B(d, "Leg", 0.16, 2.9, 0.16, x + o, 1.45, z - 0.9, STEEL, M.Metal); B(d, "Foot", 0.2, 0.14, 2.2, x + o, 0.07, z, STEEL, M.Metal) end
  local ch = G("Chair", d); local cz = z - 2.3
  B(ch, "Seat", 1.9, 0.18, 1.8, x, 1.9, cz, C(74, 122, 150), M.Plastic); B(ch, "Back", 1.9, 1.5, 0.18, x, 3.3, cz - 0.9, C(74, 122, 150), M.Plastic)
  for _, o in { -0.85, 0.85 } do B(ch, "Leg", 0.12, 1.85, 0.12, x + o, 0.92, cz + 0.8, STEEL, M.Metal); B(ch, "BackLeg", 0.12, 4, 0.12, x + o, 2, cz - 0.9, STEEL, M.Metal) end
  local bag = G("Bag", d); local bcol = BAGS[(r * 3 + c) % #BAGS + 1]
  B(bag, "Body", 1.5, 1.7, 0.7, x, 2.6, cz - 1.4, bcol, M.Fabric); B(bag, "Pocket", 1.1, 0.8, 0.2, x, 2.3, cz - 1.8, bcol:Lerp(C(0, 0, 0), 0.2), M.Fabric); B(bag, "Strap", 0.2, 0.9, 0.12, x, 3.7, cz - 1.1, DARK, M.Fabric)
  school:SetAttribute("Seat" .. r .. "_" .. c, at(x, cz, 1.99))
  if not (r == 3 and c == 1) and (r + c) % 2 == 0 then paper(d, CF(at(x - 0.3, z, 3.22)) * CFrame.Angles(rad(90), 0, rnd:NextNumber(-0.2, 0.2)), 1.5, 1.9) end
  if (r * 2 + c) % 3 == 0 then cyl(d, "Pencil", 0.08, 1.2, CF(at(x + 0.9, z + 0.2, 3.24)) * CFrame.Angles(rad(90), 0, rnd:NextNumber(-0.5, 0.5)), C(250, 200, 60)) end
  if (r + c) % 5 == 0 then B(d, "Ruler", 1.8, 0.04, 0.3, x + 0.6, 3.22, z - 0.6, C(230, 210, 120)) elseif (r + c) % 5 == 2 then B(d, "Eraser", 0.5, 0.16, 0.26, x - 1.1, 3.28, z + 0.5, C(240, 150, 170)) end
end; task.wait() end
-- Eli's desk (row 3, window column): homework sheet, pencil, the cup and the juice
do
  local x, z = COLS[1], ROWS[3]; local j = G("Juice", room)
  local sheet = P(j, "Sheet", V(1.7, 0.03, 2.2), CF(at(x - 0.35, z - 0.05, 3.215)) * CFrame.Angles(0, rad(186), 0), C(246, 242, 230)); sheet.CastShadow = false   -- turned so it reads from Eli's seat
  local g = gui(sheet, Enum.NormalId.Top, 90); label(g, "HOMEWORK", 0.42, 0.12, 0.6, 0.12, C(30, 34, 50), Enum.Font.GothamBlack); label(g, "Eli K.", 0.74, 0.25, 0.4, 0.1, C(40, 60, 140), Enum.Font.PatrickHand)
  for k = 0, 6 do frame(g, 0.48, 0.4 + k * 0.075, 0.8, 0.012, C(120, 130, 150)); if k < 5 then label(g, ({ "7 x 8 = 56", "9 x 6 = 54", "12 x 4 = 48", "8 x 8 = 64", "6 x 7 = 42" })[k + 1], 0.38, 0.375 + k * 0.075, 0.5, 0.06, C(40, 60, 140), Enum.Font.PatrickHand) end end
  local cup = G("Cup", j); local cc = CF(at(x + 1.05, z + 0.3, 3.2))
  cyl(cup, "Body", 0.9, 1.1, cc * CF(0, 0.55, 0), C(244, 240, 232)).Reflectance = 0.06; cyl(cup, "Band", 0.94, 0.3, cc * CF(0, 0.5, 0), C(240, 140, 40)); cyl(cup, "Juice", 0.76, 0.06, cc * CF(0, 1.02, 0), C(250, 160, 40)); cyl(cup, "Rim", 0.96, 0.08, cc * CF(0, 1.1, 0), C(250, 248, 242))
  cup.WorldPivot = cc
  -- the spill: one flat bevelled sheet that grows along a fixed outline (Shape 0..1 scales it), six drops, ink bloom layer. Hidden until the shot.
  local sp = G("Spill", j); local sc = CF(at(x - 0.1, z, 3.235))
  for k, b in { { 0, 0, 1.5, 1.2 }, { -0.5, 0.3, 1.1, 0.9 }, { -0.9, -0.2, 0.8, 0.7 }, { 0.3, -0.45, 0.9, 0.6 }, { -1.2, 0.5, 0.5, 0.45 } } do
    local p = cyl(sp, "Pool", 1, 0.035, sc * CF(b[1], 0, b[2]), C(250, 160, 40), M.Glass); p.Size = V(0.035, b[4], b[3]); p.Reflectance = 0.25; p.Transparency = 1; p.CastShadow = false; p:SetAttribute("Full", p.Size); p:SetAttribute("Order", k)
  end
  for k = 1, 6 do local d = ball(sp, "Drop", 0.16, sc * CF(-1.7 - k * 0.04, -0.3 - k * 0.4, 1.12), C(250, 160, 40), M.Glass); d.Transparency = 1; d.CastShadow = false end
  local ink = cyl(sp, "InkBloom", 0.9, 0.04, sc * CF(-0.5, 0.004, 0.1), C(60, 70, 150)); ink.Transparency = 1; ink.CastShadow = false
  sp.WorldPivot = sc
  cyl(j, "Pencil", 0.08, 1.2, CF(at(x - 1.3, z + 0.6, 3.24)) * CFrame.Angles(rad(90), 0, 0.4), C(250, 200, 60))
  school:SetAttribute("EliSeat", at(x, z - 2.3, 1.99)); school:SetAttribute("EliDesk", at(x, z, 3.2))
end

-- ===================== back wall and corners =====================
do
  local bk = G("Back", room)
  local cub = G("Cubbies", bk); B(cub, "Carcass", 14, 4.6, 1.6, -38, 2.3, Z0 + 0.85, WOOD, M.Wood)
  for i = 0, 5 do for j = 0, 1 do B(cub, "Hole", 1.9, 1.8, 0.1, -43.6 + i * 2.25, 1.25 + j * 2.2, Z0 + 1.68, C(96, 70, 50)); if (i + j) % 2 == 0 then B(cub, "Box", 1.5, 1.1, 1, -43.6 + i * 2.25, 0.95 + j * 2.2, Z0 + 1.3, BAGS[(i + j) % #BAGS + 1], M.Fabric) end end end
  B(bk, "HookRail", 16, 0.4, 0.2, -18, 6.2, Z0 + 0.14, DWOOD, M.Wood)
  for k = 0, 7 do B(bk, "Hook", 0.14, 0.14, 0.4, -25 + k * 2, 6.1, Z0 + 0.4, STEEL, M.Metal); if k % 3 ~= 1 then local c = B(bk, "Coat", 1.5, 3, 0.6, -25 + k * 2, 4.5, Z0 + 0.55, BAGS[k % #BAGS + 1], M.Fabric); B(bk, "CoatHood", 1, 0.7, 0.7, -25 + k * 2, 5.9, Z0 + 0.6, BAGS[k % #BAGS + 1], M.Fabric) end end
  local bc = G("Bookcase", bk); B(bc, "Carcass", 1.6, 7, 8, X1 - 1.2, 3.5, 21.5, DWOOD, M.Wood)
  for s = 0, 2 do B(bc, "ShelfBack", 0.1, 1.9, 7.4, X1 - 1.9, 1.5 + s * 2.2, 21.5, C(80, 58, 44)); for k = 0, 9 do B(bc, "Book", 1, 1.3 + (k % 3) * 0.2, 0.5 + (k % 2) * 0.16, X1 - 1.5, 1.25 + s * 2.2 + (k % 3) * 0.1, 18.3 + k * 0.7, BAGS[(k + s) % #BAGS + 1]:Lerp(C(230, 220, 200), (k % 4) * 0.12)) end end
  local gb = G("Globe", bc); cyl(gb, "Base", 0.9, 0.16, CF(at(X1 - 1.3, 24, 7.1)), DWOOD, M.Wood); ball(gb, "Sphere", 1.5, CF(at(X1 - 1.3, 24, 8.05)), C(70, 130, 190)).Reflectance = 0.1
  for k = 0, 3 do local l = ball(gb, "Land", 0.7, CF(at(X1 - 1.3, 24, 8.05)) * CFrame.Angles(k * 1.3, k * 1.9, 0) * CF(0, 0.48, 0), C(110, 160, 90)); l.Size = V(0.8, 0.5, 0.7) end
  local pk = G("ClassPumpkin", bc); for k = 0, 2 do local b = ball(pk, "Body", 1.4, CF(at(X1 - 1.3, 19.4, 7.6)) * CFrame.Angles(0, k * 1.05, 0), C(232, 128, 44)); b.Size = V(1.4, 1.2, 0.9) end; cyl(pk, "Stem", 0.22, 0.4, CF(at(X1 - 1.3, 19.4, 8.35)), C(96, 120, 60))
  -- fish tank on a stand, south-west corner by the windows
  local ft = G("FishTank", room); local fc = CF(at(X0 + 2, Z0 + 2.4, 0))
  P(ft, "Stand", V(2.4, 3.2, 4.4), fc * CF(0, 1.6, 0), DWOOD, M.Wood)
  local gl = P(ft, "Glass", V(2.2, 2.4, 4.2), fc * CF(0, 4.4, 0), C(120, 200, 220), M.Glass); gl.Transparency = 0.6; gl.CastShadow = false; light(gl, C(130, 220, 240), 0.7, 9)
  P(ft, "Gravel", V(2.1, 0.3, 4.1), fc * CF(0, 3.36, 0), C(214, 190, 140), M.Slate); P(ft, "Lid", V(2.3, 0.2, 4.3), fc * CF(0, 5.7, 0), DARK, M.Plastic)
  for k = 0, 2 do P(ft, "Weed", V(0.1, 1 + k * 0.3, 0.3), fc * CF(0.3, 4 + k * 0.15, -1.4 + k * 1.2), C(70, 150, 90), M.Grass) end
  for k = 1, 2 do local f = G("Fish" .. k, ft); local c0 = fc * CF(0, 4.2 + k * 0.4, -1 + k)
    local b = ball(f, "Body", 0.5, c0, k == 1 and C(250, 130, 40) or C(240, 220, 80)); b.Size = V(0.2, 0.36, 0.6); Wd(f, "Tail", V(0.06, 0.34, 0.3), c0 * CF(0, 0, 0.42), k == 1 and C(250, 130, 40) or C(240, 220, 80)); f.WorldPivot = c0; f:SetAttribute("Home", c0.Position) end
  local bub = Instance.new("Folder"); bub.Name = "Bubbles"; bub.Parent = ft
  for k = 1, 6 do local b = ball(bub, "Bubble", 0.12, fc * CF(0.5, 3.6 + k * 0.3, 1.5), C(230, 250, 255), M.Glass); b.Transparency = 0.4; b.CastShadow = false; b:SetAttribute("Home", b.Position) end
  -- planet mobile over the reading corner, rug, bin with paper balls, beanbag
  local mb = G("Mobile", room); local mc = CF(at(-13.5, 20.5, 12.9))
  P(mb, "String", V(0.04, 2, 0.04), mc * CF(0, -1, 0), DARK); for _, a in { 0, 1.5708 } do P(mb, "Bar", V(4.4, 0.08, 0.08), mc * CF(0, -2, 0) * CFrame.Angles(0, a, 0), DWOOD, M.Wood) end
  local PL = { { 2.1, 0, 1.1, C(240, 200, 80) }, { -2.1, 0, 0.7, C(196, 90, 60) }, { 0, 2.1, 0.9, C(80, 140, 200) }, { 0, -2.1, 1.2, C(214, 170, 120) }, { 0, 0, 1.4, C(250, 170, 50) } }
  for _, p in PL do P(mb, "Thread", V(0.03, 1.2, 0.03), mc * CF(p[1], -2.6, p[2]), DARK); local b = ball(mb, "Planet", p[3], mc * CF(p[1], -3.2 - p[3] / 2, p[2]), p[4]); b.CastShadow = false end
  local rg = cyl(mb, "SaturnRing", 2, 0.05, mc * CF(0, -3.8, -2.1) * CFrame.Angles(rad(20), 0, 0), C(230, 200, 150)); mb.WorldPivot = mc
  local rug = cyl(bk, "ReadingRug", 8, 0.1, CF(at(-13.5, 20.5, 0.05)), C(170, 70, 60), M.Fabric); cyl(bk, "RugRing", 5.6, 0.12, CF(at(-13.5, 20.5, 0.05)), C(236, 200, 120), M.Fabric)
  local bb = ball(bk, "Beanbag", 3.4, CF(at(-12.2, 19, 1)), C(70, 130, 150), M.Fabric); bb.Size = V(3.4, 2.2, 3.2)
  for k = 0, 2 do B(bk, "FloorBook", 1.3, 0.2, 1, -15 + k * 0.2, 0.2 + k * 0.2, 21.5 + k * 0.15, BAGS[k + 1]) end
  cyl(bk, "Bin", 1.6, 2, CF(at(-10.4, 31, 1)), C(70, 74, 82), M.Metal); for k = 0, 3 do ball(bk, "PaperBall", 0.45, CF(at(-10.4 + (k - 1.5) * 0.3, 31 + (k % 2) * 0.3, 2.1)), C(244, 240, 228)) end
  ball(bk, "PaperBall", 0.45, CF(at(-11.8, 30, 0.22)), C(244, 240, 228))
  local sh1 = B(bk, "Sharpener", 0.5, 0.6, 0.7, X1 - 0.7, 4.2, 28.5, C(196, 60, 50), M.Metal); B(bk, "SharpenerCrank", 0.1, 0.1, 0.5, X1 - 1.05, 4.3, 28.9, DARK, M.Metal)
end
task.wait()

-- ===================== outside the west windows: the yard from the other side, football pitch =====================
do
  local yd = G("WestYard", room)
  B(yd, "Grass", 160, 1, 200, -130, -0.9, 32, C(96, 150, 74), M.Grass)
  for k = -3, 3 do B(yd, "PitchStripe", 8, 0.04, 90, -110 + k * 16, -0.37, 32, C(110, 164, 84), M.Grass) end
  B(yd, "PitchLine", 0.5, 0.05, 90, -78, -0.36, 32, C(236, 236, 230)); B(yd, "PitchLine", 0.5, 0.05, 90, -150, -0.36, 32, C(236, 236, 230)); cyl(yd, "CentreCircle", 16, 0.04, CF(at(-114, 32, -0.38)), C(120, 172, 92), M.Grass)
  for _, z in { -13, 77 } do for _, o in { -5, 5 } do cyl(yd, "GoalPost", 0.4, 7, CF(at(-114 + o, z, 3.2)), C(240, 240, 236), M.Metal) end; B(yd, "GoalBar", 10.4, 0.4, 0.4, -114, 6.8, z, C(240, 240, 236), M.Metal) end
  local fb = ball(yd, "Football", 1.2, CF(at(-70, 34, 0.25)), C(240, 236, 228)); fb:SetAttribute("Home", fb.Position)
  for k = 0, 5 do local z = -20 + k * 22; local cf = CF(at(-58 - (k % 2) * 6, z, -0.4)); cyl(yd, "Trunk", 1.5, 10, cf * CF(0, 5, 0), C(86, 64, 50), M.Wood); local cr = G("Crown", yd)
    for j = 1, 6 do ball(cr, "Leaves", rnd:NextNumber(6, 8), cf * CF(math.cos(j) * 3, 12 + (j % 3), math.sin(j) * 3), ({ C(226, 120, 44), C(236, 170, 60), C(196, 76, 44) })[j % 3 + 1], M.Grass) end; cr.WorldPivot = cf * CF(0, 9, 0) end
  for k = 0, 5 do B(yd, "FarHouse", 20, 16 + (k % 3) * 5, 24, -196, 8 + (k % 3) * 2.5, -50 + k * 34, ({ C(170, 100, 80), C(206, 190, 160), C(140, 150, 170) })[k % 3 + 1], M.Brick) end
end
for _, d in room:GetDescendants() do if d:IsA("BasePart") and d.Material == M.Wood and d.Color == TRIM then d.Material = M.SmoothPlastic end end
local n = 0; for _, d in room:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
return "Room12 built: " .. n .. " parts"
