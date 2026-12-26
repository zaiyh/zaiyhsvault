local old = workspace:FindFirstChild("SET_CLASSROOM"); if old then old:Destroy() end
local root = G("SET_CLASSROOM"); root.Parent = nil
local W, E, S, NN, H = -3.75, 32, -28, 21, 13
local WIN = { { -3.2, 3.2 }, { -13, -7 }, { -23, -17 }, { 9, 15 } }
local COATS = { C(222, 164, 50), C(60, 128, 120), C(120, 92, 160), C(84, 128, 72), C(150, 100, 62), C(92, 130, 178), C(214, 128, 60) }
-- ================= shell
local sh = G("Shell", root)
for k = 0, 29 do local w = (E - W) / 30; B(sh, "Floorboard", W + (k + 0.5) * w, (S + NN) / 2, -0.4, w - 0.03, NN - S, 0.4, HONEY:Lerp(WOOD, ({ 0, 0.5, 0.2, 0.7, 0.35 })[k % 5 + 1]), M.Wood) end
B(sh, "Floor under", 14.1, -3.5, -0.7, E - W, NN - S, 0.3, DARK)
B(sh, "ceiling", 14.1, -3.5, H, E - W, NN - S, 0.5, CEIL)
for k = 0, 5 do B(sh, "ceiling beam", 14.1, S + 4.5 + k * 8, H - 0.7, E - W, 0.8, 0.7, RAIL, M.Wood) end
for k = 1, 11 do B(sh, "ceiling line", W + k * 3, -3.5, H - 0.04, 0.08, NN - S, 0.05, CEIL:Lerp(DARK, 0.3)) end
B(sh, "board wall", 14.1, NN + 0.3, 0, E - W, 0.6, H, CREAM); B(sh, "back wall", 14.1, S - 0.3, 0, E - W, 0.6, H, CREAM)
panel(sh, "x", W, E, NN, -1, 2.2); panel(sh, "x", W, E, S, 1, 2.2)
local ys = { S, -23, -17, -13, -7, -3.2, 3.2, 9, 15, NN }
for k = 1, #ys, 2 do B(sh, "window wall", W - 0.3, (ys[k] + ys[k + 1]) / 2, 0, 0.6, ys[k + 1] - ys[k], H, CREAM) end
B(sh, "door wall", E + 0.3, (S + 14.6) / 2, 0, 0.6, 14.6 - S, H, CREAM); B(sh, "door wall", E + 0.3, (18.6 + NN) / 2, 0, 0.6, NN - 18.6, H, CREAM); B(sh, "door head", E + 0.3, 16.6, 7.5, 0.6, 4, H - 7.5, CREAM)
panel(sh, "y", S, 14.2, E, -1, 1.7); panel(sh, "y", 19, NN, E, -1, 1.7)
for _, q in { { "x", NN, -1 }, { "x", S, 1 } } do B(sh, "Picture rail", 14.1, q[2] + q[3] * 0.08, 10.2, E - W, 0.16, 0.22, RAIL, M.Wood) end
B(sh, "Picture rail", E - 0.08, -3.5, 10.2, 0.16, NN - S, 0.22, RAIL, M.Wood)
-- ================= windows
local win = G("Windows", root)
for k, w in WIN do local mid, len = (w[1] + w[2]) / 2, w[2] - w[1]
  B(win, "sill wall", W - 0.3, mid, 0, 0.6, len, 1.6, CREAM); B(win, "window head", W - 0.3, mid, 11, 0.6, len, 2, CREAM)
  panel(win, "y", w[1], w[2], W, 1, 1.4); B(win, "Sill", W + 0.1, mid, 1.55, 0.9, len + 0.5, 0.16, PAPER)
  for _, y in { w[1] - 0.12, w[2] + 0.12 } do B(win, "Frame", W - 0.02, y, 1.6, 0.3, 0.3, 9.6, PAPER) end; B(win, "Frame", W - 0.02, mid, 11, 0.3, len + 0.7, 0.35, PAPER)
  for j = 1, 2 do B(win, "Mullion", W - 0.3, w[1] + j * len / 3, 1.6, 0.18, 0.16, 9.4, PAPER) end; for j = 1, 3 do B(win, "Glazing bar", W - 0.3, mid, 1.6 + j * 2.35, 0.18, len, 0.14, PAPER) end
  local g = B(win, "pane", W - 0.35, mid, 1.6, 0.06, len, 9.4, C(214, 236, 246)); g.Transparency = 0.9; g.CastShadow = false
  B(win, "Curtain rod", W + 0.45, mid, 11.5, 0.14, len + 2.6, 0.14, BRASS, M.Metal)
  for _, side in { -1, 1 } do local cu = G(k == 1 and "JunieCurtain" .. (side > 0 and "N" or "S") or "Curtain", win)   -- folds: thin rounded strips, deep and shallow
    for j = 0, 5 do local y = (side < 0 and w[1] or w[2]) + side * (0.95 - j * 0.24); local f = cyl(cu, "Fold", 0.3 + (j % 2) * 0.08, 10.4, CF(at(W + 0.42 + (j % 2) * 0.1, y, 6.3)), C(228, 160, 74):Lerp(C(196, 122, 50), (j % 2) * 0.55)); f.CastShadow = j % 2 == 0 end
    B(cu, "Tie", W + 0.46, (side < 0 and w[1] or w[2]) + side * 0.36, 4.6, 0.52, 1.45, 0.24, C(150, 86, 40)) end
end
for _, y in { -5.1, 6 } do local r = G("Radiator", win); for k = -4, 4 do B(r, "Fin", W + 0.5, y + k * 0.32, 0.4, 0.55, 0.24, 2.2, C(226, 214, 190), M.Metal) end; B(r, "Pipe", W + 0.5, y, 0.25, 0.16, 3, 0.16, C(180, 150, 110), M.Metal) end
local function plant(x, y, z, k) local p = G("Plant", win); cyl(p, "Pot", 0.72, 0.62, CF(at(x, y, z + 0.31)), ({ C(196, 112, 66), C(80, 130, 150), C(222, 176, 80) })[k % 3 + 1]); cyl(p, "Pot rim", 0.84, 0.16, CF(at(x, y, z + 0.6)), ({ C(176, 96, 54), C(66, 112, 132), C(204, 156, 66) })[k % 3 + 1]); cyl(p, "Soil", 0.66, 0.05, CF(at(x, y, z + 0.68)), C(70, 48, 36))
  for j = 1, 9 do local a = j * 2.4; ball(p, "Leaf", 0.2, 0.9 + (j % 3) * 0.24, 0.08, CF(at(x, y, z + 0.66)) * CFrame.Angles(0, a, 0) * CFrame.Angles(0, 0, rad(16 + (j % 3) * 18)) * CF(0, 0.45, 0), C(84, 150, 74):Lerp(C(150, 190, 80), (j % 3) * 0.25)) end end
plant(W + 0.05, 2.7, 1.71, 0); plant(W + 0.05, -2.7, 1.71, 2); plant(W + 0.05, 14, 1.71, 1); plant(W + 0.05, -8, 1.71, 1); plant(W + 0.05, -22, 1.71, 0); plant(W + 0.05, -12, 1.71, 2)
-- ================= lamps: glass globes on rods (their light is set by the mood)
local lamps = G("Lamps", root)
for _, x in { 6, 22 } do for _, y in { 12, -3.5, -19 } do cyl(lamps, "Rod", 0.1, 2.4, CF(at(x, y, 11.6)), BRASS, M.Metal); cyl(lamps, "Cap", 0.8, 0.3, CF(at(x, y, 10.4)), BRASS, M.Metal); local g = ball(lamps, "Globe", 1.5, 1.35, 1.5, CF(at(x, y, 9.75)), C(236, 190, 116), M.Neon); g.CastShadow = false; light(g, C(255, 206, 140), 0.5, 18) end end
-- ================= board wall
local bw = G("BoardWall", root)
B(bw, "Board frame", 14, NN - 0.1, 2.95, 16.6, 0.2, 6, WOOD, M.Wood); local bd = B(bw, "board", 14, NN - 0.22, 3.2, 16, 0.14, 5.5, C(46, 88, 66))
do local g = gui(bd, N.Back, 40)
  label(g, "Class Four", 0.26, 0.2, 0.4, 0.26, CHALK); label(g, "Monday", 0.82, 0.14, 0.2, 0.15, C(250, 220, 130)); frame(g, 0.26, 0.34, 0.36, 0.008, CHALK)
  label(g, "Today: photo day!", 0.27, 0.5, 0.42, 0.2, C(250, 220, 130)); label(g, "20 desks, 20 pegs,", 0.27, 0.68, 0.38, 0.15, CHALK); label(g, "20 of us", 0.2, 0.83, 0.22, 0.15, CHALK)
  for k = 0, 3 do label(g, ({ "4 + 7 = 11", "9 + 9 = 18", "12 + 8 = 20", "20 + 1 = ?" })[k + 1], 0.74, 0.38 + k * 0.15, 0.26, 0.14, CHALK) end end
B(bw, "Chalk tray", 14, NN - 0.5, 2.9, 16, 0.6, 0.14, WOOD, M.Wood); for k = 0, 4 do B(bw, "Chalk", 9 + k * 1.3, NN - 0.5, 3.04, 0.5, 0.14, 0.14, ({ CHALK, C(250, 220, 120), C(150, 200, 230), CHALK, C(180, 220, 150) })[k + 1]) end; B(bw, "Duster", 18, NN - 0.5, 3.04, 1, 0.4, 0.3, C(90, 76, 110)); B(bw, "Duster back", 18, NN - 0.5, 3.34, 1, 0.4, 0.12, WOOD, M.Wood)
for k = 0, 25 do local c = B(bw, "Letter card", 1.6 + k * 0.98, NN - 0.06, 9.1, 0.84, 0.06, 0.95, ({ C(250, 208, 96), C(150, 200, 226), C(170, 206, 130), C(240, 176, 110) })[k % 4 + 1]); label(gui(c, N.Back, 50), string.char(65 + k) .. string.char(97 + k), 0.5, 0.5, 0.9, 0.9, C(50, 44, 60), Enum.Font.GothamBold) end
do local cc = CF(at(3.2, NN - 0.12, 7.6)) * CFrame.Angles(rad(90), 0, 0); cyl(bw, "Clock rim", 2.1, 0.24, cc, DWOOD, M.Wood); local f = cyl(bw, "Clock face", 1.8, 0.28, cc, PAPER); f.CastShadow = false
  for k = 0, 11 do local a = k * math.pi / 6; P(bw, "Tick", V(0.06, 0.2, 0.05), CF(at(3.2 + math.sin(a) * 0.74, NN - 0.27, 7.6 + math.cos(a) * 0.74)) * CFrame.Angles(0, 0, -a), DARK) end
  P(bw, "HourHand", V(0.1, 0.55, 0.05), CF(at(3.03, NN - 0.29, 7.76)) * CFrame.Angles(0, 0, rad(45)), DARK); P(bw, "MinuteHand", V(0.07, 0.75, 0.05), CF(at(3.2, NN - 0.3, 7.95)), DARK) end
do local m = B(bw, "World map", 27.2, NN - 0.08, 4, 6.6, 0.08, 4.2, C(140, 194, 214)); local g = gui(m, N.Back, 40); for _, b in { { 0.2, 0.36, 0.2, 0.34 }, { 0.28, 0.72, 0.1, 0.34 }, { 0.52, 0.32, 0.14, 0.24 }, { 0.54, 0.62, 0.15, 0.36 }, { 0.74, 0.36, 0.3, 0.4 }, { 0.86, 0.76, 0.13, 0.17 } } do local f = frame(g, b[1], b[2], b[3], b[4], C(196, 190, 110), 0.35); f.Rotation = b[1] * 40 end
  for _, z in { 3.9, 8.2 } do B(bw, "Map rod", 27.2, NN - 0.14, z, 7, 0.2, 0.2, DWOOD, M.Wood) end end
-- ================= Miss Hale's desk (centre 23, 13.8; she sits at y 16)
local td = G("TeacherDesk", root); local dx, dy = 23, 13.8
B(td, "Top", dx, dy, 2.4, 6.7, 2.6, 0.22, WOOD, M.Wood); B(td, "Front", dx, dy - 1.05, 0.2, 6.2, 0.16, 2.2, DWOOD, M.Wood); for k = -1, 1 do B(td, "Front panel", dx + k * 2, dy - 1.16, 0.55, 1.6, 0.08, 1.5, WOOD, M.Wood) end
for _, o in { -2.6, 2.6 } do B(td, "Drawers", dx + o, dy, 0.15, 1.1, 2.1, 2.25, DWOOD, M.Wood); for j = 0, 2 do B(td, "Drawer", dx + o, dy + 1.08, 0.3 + j * 0.7, 0.95, 0.08, 0.6, WOOD, M.Wood); ball(td, "Knob", 0.14, 0.14, 0.14, CF(at(dx + o, dy + 1.16, 0.6 + j * 0.7)), BRASS, M.Metal) end end
B(td, "Register", dx - 0.2, dy + 0.4, 2.62, 1.5, 1.1, 0.14, C(56, 86, 74)); B(td, "Register pages", dx - 0.2, dy + 0.4, 2.76, 1.4, 1, 0.05, PAPER)
ball(td, "Green apple", 0.52, 0.48, 0.52, CF(at(dx + 1.5, dy - 0.3, 2.85)), C(128, 186, 60)).Reflectance = 0.06; cyl(td, "Apple stem", 0.05, 0.2, CF(at(dx + 1.5, dy - 0.3, 3.14)) * CFrame.Angles(0, 0, 0.3), DWOOD); ball(td, "Apple leaf", 0.26, 0.04, 0.14, CF(at(dx + 1.62, dy - 0.3, 3.2)), C(90, 150, 60))
cyl(td, "Mug", 0.46, 0.5, CF(at(dx - 1.9, dy - 0.3, 2.87)), C(84, 132, 170)); cyl(td, "Mug tea", 0.38, 0.03, CF(at(dx - 1.9, dy - 0.3, 3.12)), C(130, 80, 40)); B(td, "Mug handle", dx - 2.2, dy - 0.3, 2.74, 0.16, 0.08, 0.28, C(84, 132, 170))
cyl(td, "Pencil pot", 0.44, 0.55, CF(at(dx + 2.6, dy + 0.2, 2.9)), C(214, 160, 66)); for k = 0, 4 do cyl(td, "Pencil", 0.07, 0.8, CF(at(dx + 2.5 + k * 0.05, dy + 0.2, 3.3)) * CFrame.Angles(rad(k * 6 - 12), 0, rad(k * 7 - 14)), ({ C(250, 200, 60), C(60, 130, 200), C(110, 170, 80), C(240, 140, 50), C(140, 90, 170) })[k + 1]) end
do local b = CF(at(dx + 0.9, dy - 0.7, 2.62)); cyl(td, "Bell foot", 0.44, 0.08, b * CF(0, 0.04, 0), DWOOD, M.Wood); ball(td, "Bell", 0.44, 0.4, 0.44, b * CF(0, 0.2, 0), BRASS, M.Metal); ball(td, "Bell button", 0.1, 0.1, 0.1, b * CF(0, 0.42, 0), BRASS, M.Metal) end
for k = 0, 4 do P(td, "Exercise book", V(0.9, 0.09, 1.15), CF(at(dx - 2.7, dy + 0.4, 2.67 + k * 0.09)) * CFrame.Angles(0, k * 0.09, 0), ({ C(90, 140, 180), C(230, 180, 80), C(120, 160, 100) })[k % 3 + 1]) end
B(td, "Chair seat", 23, 16, 1.55, 2, 1.8, 0.2, WOOD, M.Wood); for _, o in { -0.85, 0.85 } do B(td, "Chair post", 23 + o, 16.9, 0, 0.18, 0.18, 4.4, DWOOD, M.Wood); B(td, "Chair leg", 23 + o, 15.3, 0, 0.18, 0.18, 1.6, DWOOD, M.Wood) end; for k = 0, 2 do B(td, "Chair slat", 23, 16.9, 2.4 + k * 0.7, 1.7, 0.14, 0.4, WOOD, M.Wood) end
-- ================= twenty desks and chairs
local COLS, ROWS = { 0, 8, 14, 20, 26 }, { 0, -8, -14, -20 }
local desks = G("Desks", root)
for r, y in ROWS do for c, x in COLS do local d = G(("r%dc%d"):format(r, c), desks); local yd, k = y + 2.4, r * 5 + c
  B(d, "desk", x, yd, 1.72, 4.2, 1.9, 0.18, HONEY:Lerp(WOOD, (k % 4) * 0.25), M.Wood); B(d, "Desk edge", x, yd - 0.96, 1.62, 4.2, 0.1, 0.3, DWOOD, M.Wood); B(d, "Desk edge", x, yd + 0.96, 1.62, 4.2, 0.1, 0.3, DWOOD, M.Wood); B(d, "Book shelf", x, yd + 0.1, 1.2, 3.7, 1.4, 0.08, IRON, M.Metal)
  for _, o in { -1.85, 1.85 } do B(d, "Desk leg", x + o, yd - 0.7, 0, 0.14, 0.14, 1.65, IRON, M.Metal); B(d, "Desk leg", x + o, yd + 0.7, 0, 0.14, 0.14, 1.65, IRON, M.Metal); B(d, "Desk foot", x + o, yd, 0, 0.2, 1.9, 0.12, IRON, M.Metal) end
  B(d, "seat", x, y, 0.56, 3.5, 1.7, 0.19, HONEY:Lerp(WOOD, (k % 3) * 0.3), M.Wood); for _, o in { -1.6, 1.6 } do B(d, "Chair post", x + o, y - 0.86, 0, 0.16, 0.16, 2.25, IRON, M.Metal); B(d, "Chair leg", x + o, y + 0.7, 0, 0.16, 0.16, 0.58, IRON, M.Metal) end
  for j = 0, 1 do B(d, "Chair slat", x, y - 0.9, 1.15 + j * 0.6, 3.5, 0.14, 0.42, HONEY:Lerp(WOOD, (k % 3) * 0.3), M.Wood) end
  B(d, "Books in desk", x - 0.9, yd + 0.1, 1.28, 1.3, 1, 0.26, ({ C(90, 140, 180), C(120, 160, 100), C(214, 160, 70) })[k % 3 + 1])
  if not (r == 1 and c == 1) then   -- Junie's desk has its own things
    if k % 4 ~= 1 then P(d, "Open book", V(0.75, 0.07, 1.05), CF(at(x - 0.4, yd - 0.1, 1.95)) * CFrame.Angles(0, 0, rad(4)), PAPER); P(d, "Open book", V(0.75, 0.07, 1.05), CF(at(x + 0.36, yd - 0.1, 1.95)) * CFrame.Angles(0, 0, rad(-4)), PAPER); P(d, "Book cover", V(1.64, 0.03, 1.15), CF(at(x - 0.02, yd - 0.1, 1.91)), ({ C(70, 110, 160), C(110, 150, 80), C(200, 130, 50) })[k % 3 + 1]) else P(d, "Paper", V(1, 0.02, 1.3), CF(at(x, yd - 0.1, 1.915)) * CFrame.Angles(0, 0.12, 0), PAPER) end
    P(d, "Pencil", V(0.9, 0.08, 0.08), CF(at(x + 1.35, yd, 1.94)) * CFrame.Angles(0, k * 0.7, 0), C(250, 190, 50))
    if k % 3 == 0 then P(d, "Pencil case", V(1, 0.22, 0.42), CF(at(x - 1.45, yd + 0.4, 2.01)) * CFrame.Angles(0, 0.3, 0), COATS[k % #COATS + 1]) elseif k % 3 == 1 then P(d, "Ruler", V(1.3, 0.04, 0.18), CF(at(x + 0.9, yd + 0.62, 1.92)), C(236, 206, 110)) end end
  if k % 2 == 0 then local b = G("Bag", d); local bc = COATS[(k + 2) % #COATS + 1]; B(b, "Bag body", x + 1.35, y - 1.35, 0.1, 1.1, 0.6, 1.3, bc); B(b, "Bag pocket", x + 1.35, y - 1.72, 0.2, 0.8, 0.2, 0.65, bc:Lerp(DARK, 0.25)); B(b, "Bag flap", x + 1.35, y - 1.4, 1.1, 1.16, 0.74, 0.34, bc:Lerp(DARK, 0.15)); B(b, "Bag buckle", x + 1.35, y - 1.8, 1.05, 0.2, 0.06, 0.2, BRASS, M.Metal) end
end end
-- Junie's desk: crayon tin and drawing board at the window-side front corner, folded name card at the front edge, facing the board
do local j = G("JunieDesk", root); local yd = 2.4
  local card = P(j, "Name card", V(1.3, 0.55, 0.04), CF(at(0.75, yd + 0.78, 2.14)) * CFrame.Angles(rad(12), 0, 0), PAPER); P(j, "Name card back", V(1.3, 0.55, 0.04), CF(at(0.75, yd + 0.66, 2.14)) * CFrame.Angles(rad(-12), 0, 0), PAPER); label(gui(card, N.Front, 90), "JUNIE", 0.5, 0.5, 0.86, 0.86, C(60, 90, 150))
  local tin = CF(at(-1.45, yd + 0.42, 1.9)); cyl(j, "Crayon tin", 0.52, 0.62, tin * CF(0, 0.31, 0), C(96, 150, 170), M.Metal); cyl(j, "Tin rim", 0.56, 0.07, tin * CF(0, 0.6, 0), C(200, 206, 208), M.Metal); for k = 0, 6 do cyl(j, "Crayon", 0.1, 0.5, tin * CF(math.cos(k) * 0.14, 0.72, math.sin(k) * 0.14) * CFrame.Angles(math.sin(k) * 0.2, 0, -math.cos(k) * 0.2), ({ C(250, 200, 60), C(60, 130, 200), C(110, 170, 80), C(240, 140, 50), C(140, 90, 170), C(240, 150, 180), C(100, 70, 50) })[k + 1]) end
  P(j, "Drawing board", V(1.3, 1, 0.07), CF(at(-1.35, yd + 0.78, 2.38)) * CFrame.Angles(rad(8), 0, 0), WOOD, M.Wood); local pp = P(j, "Drawing", V(1.2, 0.9, 0.02), CF(at(-1.35, yd + 0.825, 2.39)) * CFrame.Angles(rad(8), 0, 0), PAPER)
  local g = gui(pp, N.Front, 200); for k, col in { C(206, 44, 40), C(236, 190, 60) } do local x = k == 1 and 0.38 or 0.62; frame(g, x, 0.34, 0.12, 0.17, C(240, 200, 160), 0.5); frame(g, x, 0.25, 0.13, 0.07, C(110, 70, 44), 0.4); frame(g, x, 0.53, 0.14, 0.22, col, 0.2); for _, o in { -0.035, 0.035 } do frame(g, x + o, 0.72, 0.04, 0.18, C(110, 114, 124)) end end; frame(g, 0.5, 0.52, 0.14, 0.035, C(240, 200, 160)) end
-- ================= door wall: door, bare peg, class photo, card, twenty named coats
local dw = G("DoorWall", root)
for _, y in { 14.45, 18.75 } do B(dw, "Door frame", E - 0.05, y, 0, 0.9, 0.3, 7.7, RAIL, M.Wood) end; B(dw, "Door frame", E - 0.05, 16.6, 7.5, 0.9, 4.6, 0.35, RAIL, M.Wood)
do local d = G("Door", dw); local y = 18.75; B(d, "open door", E - 2, y, 0.05, 3.9, 0.24, 7.4, SAGE:Lerp(C(60, 110, 110), 0.4)); B(d, "Door glass frame", E - 2, y - 0.14, 4.2, 2.5, 0.08, 2.6, RAIL, M.Wood); B(d, "Door glass", E - 2, y - 0.17, 4.4, 2.1, 0.08, 2.2, C(206, 226, 226)); for k = 0, 1 do B(d, "Door panel", E - 2.9 + k * 1.8, y - 0.14, 0.7, 1.3, 0.08, 2.6, SAGE:Lerp(DARK, 0.25)) end; ball(d, "Door knob", 0.28, 0.28, 0.28, CF(at(E - 3.6, y - 0.3, 3.5)), BRASS, M.Metal); B(d, "Kick plate", E - 2, y - 0.14, 0.1, 3.7, 0.05, 0.45, BRASS, M.Metal); d.WorldPivot = CF(at(E, y, 0)) end
B(dw, "Peg rail", E - 0.08, -7.9, 4.15, 0.16, 32.6, 0.42, WOOD, M.Wood); B(dw, "Peg rail short", E - 0.08, 13.2, 4.15, 0.16, 1.1, 0.42, WOOD, M.Wood)
local function peg(name, y) local p = cyl(dw, name, 0.13, 0.5, CF(at(E - 0.38, y, 4.36)) * CFrame.Angles(0, 0, rad(78)), BRASS, M.Metal); ball(dw, "Peg tip", 0.2, 0.2, 0.2, CF(at(E - 0.64, y, 4.41)), BRASS, M.Metal); return p end
peg("bare peg", 13.2)
local NAMES = { "Ada", "Ben", "Cleo", "Dev", "Esme", "Finn", "Gus", "Hana", "Ivo", "Junie", "Kit", "Leo", "Mina", "Noor", "Otis", "Pip", "Quin", "Rosa", "Sam", "Tess" }
for i = 1, 20 do local y = 7.2 - 1.6 * (i - 1); local col = i == 10 and C(240, 196, 70) or COATS[(i * 3) % #COATS + 1]; peg("Peg", y)
  local tag = B(dw, "Name tag", E - 0.05, y, 4.68, 0.06, 1.1, 0.4, PAPER); label(gui(tag, N.Left, 90), NAMES[i], 0.5, 0.5, 0.9, 0.95, C(50, 70, 120))
  local c = G("Coat " .. i, dw); local l = 2 + (i % 3) * 0.2; local dk = col:Lerp(DARK, 0.28)
  P(c, "coat", V(0.42, l, 1), CF(at(E - 0.34, y, 4.2 - l / 2)), col); for _, o in { -0.56, 0.56 } do P(c, "Sleeve", V(0.34, l * 0.82, 0.3), CF(at(E - 0.34, y + o, 4.02 - l * 0.41)) * CFrame.Angles(rad(o * 9), 0, 0), col:Lerp(DARK, 0.1)); P(c, "Cuff", V(0.37, 0.2, 0.33), CF(at(E - 0.34, y + o * 1.24, 4.04 - l * 0.8)), dk) end
  ball(c, "Hood", 0.6, 0.55, 0.95, CF(at(E - 0.42, y, 4.12)), dk); P(c, "Opening", V(0.05, l - 0.2, 0.05), CF(at(E - 0.56, y, 4.1 - l / 2)), dk); for j = 0, 2 do ball(c, "Button", 0.07, 0.14, 0.14, CF(at(E - 0.58, y - 0.12, 3.6 - j * 0.5)), BRASS) end; for _, o in { -0.28, 0.28 } do B(c, "Pocket", E - 0.57, y + o, 4.2 - l + 0.35, 0.06, 0.34, 0.36, dk) end; B(c, "Hem", E - 0.34, y, 4.2 - l, 0.46, 1.04, 0.12, dk); c.WorldPivot = CF(at(E - 0.3, y, 4.3))
  if i % 3 == 0 then B(dw, "Shoe bag", E - 0.4, y, 0.5, 0.5, 0.8, 1, COATS[(i + 1) % #COATS + 1]:Lerp(PAPER, 0.3)) end end
B(dw, "Shoe shelf", E - 0.55, -7.9, 0.42, 0.9, 32.4, 0.1, WOOD, M.Wood)
do local f = G("ClassPhoto", dw); local y, z = 11, 3.15; B(f, "Frame back", E - 0.08, y, z - 1, 0.12, 2.75, 2.05, DWOOD, M.Wood); B(f, "Mount", E - 0.15, y, z - 0.89, 0.04, 2.5, 1.8, PAPER); B(f, "class photo", E - 0.18, y, z - 0.85, 0.04, 2.4, 1.7, C(206, 190, 160))
  for _, q in { { 0, 0.98, 2.8, 0.14 }, { 0, -0.98, 2.8, 0.14 }, { 1.33, 0, 0.14, 2.1 }, { -1.33, 0, 0.14, 2.1 } } do P(f, "Frame", V(0.22, q[4], q[3]), CF(at(E - 0.16, y + q[1], z + q[2])), WOOD, M.Wood) end
  local pl = B(f, "Plate", E - 0.1, y, 1.86, 0.08, 1.3, 0.24, BRASS, M.Metal); label(gui(pl, N.Left, 120), "CLASS FOUR", 0.5, 0.5, 0.92, 0.9, C(60, 40, 20), Enum.Font.GothamBold) end
do local c = B(dw, "card", E - 0.05, 8.8, 3.7, 0.06, 1.3, 1, C(252, 244, 214)); local g = gui(c, N.Left, 160); label(g, "PLEASE", 0.5, 0.2, 0.7, 0.26, C(50, 60, 100), Enum.Font.GothamBlack); label(g, "DON'T", 0.5, 0.47, 0.8, 0.32, C(50, 60, 100), Enum.Font.GothamBlack); label(g, "COUNT US", 0.5, 0.78, 0.9, 0.28, C(50, 60, 100), Enum.Font.GothamBlack); ball(dw, "Pin", 0.12, 0.12, 0.12, CF(at(E - 0.12, 8.8, 4.62)), BRASS, M.Metal) end
for k = 0, 9 do local y = 9.6 - k * 3.6; local p = B(dw, "Pinned drawing", E - 0.04, y, 6 + (k % 2) * 0.5, 0.05, 2.2, 1.7, PAPER); drawing(gui(p, N.Left, 60), k) end
do local b = B(dw, "Sign", E - 0.06, -4, 8.5, 0.08, 13, 1.1, C(70, 116, 150)); label(gui(b, N.Left, 50), "EVERYONE HAS A PLACE", 0.5, 0.5, 0.94, 0.8, C(252, 232, 170), Enum.Font.GothamBlack) end
-- ================= back wall: bookcases, cubbies, globe, paper chain
local bk = G("Back", root)
for q, x in { 2, 10, 18, 26 } do local col = q % 2 == 0 and DWOOD or WOOD; B(bk, "Case back", x, S + 0.15, 0, 6.6, 0.2, 5.2, DWOOD, M.Wood); for _, o in { -3.3, 0, 3.3 } do B(bk, "Case side", x + o, S + 0.75, 0, 0.18, 1.3, 5.2, col, M.Wood) end
  for z = 0, 3 do B(bk, "Shelf", x, S + 0.75, z * 1.68, 6.7, 1.34, 0.16, col, M.Wood) end
  for z = 0, 2 do for _, o in { -3.1, 0.2 } do if (z + q + (o > 0 and 1 or 0)) % 3 == 0 then B(bk, "Basket", x + o + 1.4, S + 0.8, z * 1.68 + 0.16, 2.2, 1, 0.85, C(196, 150, 90)); B(bk, "Basket rim", x + o + 1.4, S + 0.8, z * 1.68 + 0.95, 2.3, 1.1, 0.14, C(160, 112, 62)) else local bx = o; while bx < o + 2.7 do local w = rnd:NextNumber(0.18, 0.34); local h = rnd:NextNumber(0.95, 1.35); B(bk, "Book", x + bx + w / 2, S + 0.75, z * 1.68 + 0.16, w - 0.02, 0.9, h, COATS[rnd:NextInteger(1, #COATS)]:Lerp(PAPER, rnd:NextNumber(0, 0.35))); bx += w end end end end end
do local g = CF(at(10, S + 0.8, 5.2)); cyl(bk, "Globe foot", 0.9, 0.14, g * CF(0, 0.07, 0), DWOOD, M.Wood); cyl(bk, "Globe post", 0.14, 0.6, g * CF(0, 0.4, 0), BRASS, M.Metal); ball(bk, "Globe", 1.4, 1.4, 1.4, g * CF(0, 1.3, 0), C(74, 142, 190)); for k = 0, 4 do ball(bk, "Land", 0.8, 0.5, 0.6, g * CF(0, 1.3, 0) * CFrame.Angles(k * 1.3, k * 1.9, 0) * CF(0, 0.5, 0), C(130, 170, 86)) end end
for k = 0, 7 do local p = B(bk, "Painting", 1 + k * 3.7, S + 0.05, 6.8 + (k % 2) * 0.5, 2.7, 0.06, 2.1, PAPER); drawing(gui(p, N.Front, 60), k + 3) end
for k = 0, 35 do local u = k / 35; ball(root, "Paper chain", 0.16, 0.5, 0.42, CF(at(W + 0.5 + u * (E - W - 1), 4.4, H - 1.2 - math.sin(u * math.pi * 3) ^ 2 * 1.1)) * CFrame.Angles(k % 2 * 1.5, 0, 0.6), ({ C(250, 196, 70), C(110, 180, 200), C(150, 190, 100), C(236, 150, 80) })[k % 4 + 1]) end
-- ================= the hall seen through the open door, and the yard outside the windows
local hb = G("HallBeyond", root)
for i = 0, 6 do for j = 0, 11 do B(hb, "Tile", E + 1.6 + i * 2, 5 + j * 2, -0.4, 1.97, 1.97, 0.4, (i + j) % 2 == 0 and C(206, 190, 150) or C(110, 142, 134)) end end
B(hb, "hall beyond underfloor", E + 7.6, 16, -0.9, 15.4, 25, 0.5, DARK); B(hb, "hall beyond ceiling", E + 7.6, 16, H, 14, 24, 0.5, CEIL); B(hb, "hall beyond wall", E + 14.9, 16, 0, 0.6, 24, H, CREAM); panel(hb, "y", 4, 28, E + 14.6, -1, 3.4); for _, y in { 3.7, 28.3 } do B(hb, "hall beyond end", E + 7.6, y, 0, 14, 0.6, H, CREAM) end; B(hb, "threshold", E + 0.3, 16.6, -0.4, 0.8, 4, 0.42, DWOOD, M.Wood)
do local nb = B(hb, "Notice board", E + 14.4, 17, 4, 0.2, 6, 3.4, C(190, 140, 86)); for k = 0, 5 do local p = B(hb, "Notice", E + 14.27, 15 + (k % 3) * 1.9, 4.3 + math.floor(k / 3) * 1.5, 0.05, 1.3, 1.2, ({ PAPER, C(250, 220, 140), C(170, 206, 220) })[k % 3 + 1]); drawing(gui(p, N.Left, 60), k + 5) end
  local g = ball(hb, "Hall lamp", 1.2, 1.1, 1.2, CF(at(E + 7, 17, 9.6)), C(255, 224, 164), M.Neon); g.CastShadow = false; light(g, C(255, 206, 140), 0.9, 18) end
local yard = G("Yard", root)
B(yard, "Grass", W - 60, 0, -1, 119, 260, 0.9, C(104, 150, 66), M.LeafyGrass); B(yard, "Path", W - 7, 0, -0.98, 5, 120, 0.92, C(206, 178, 130)); B(yard, "Hedge", W - 34, 0, -0.1, 3, 130, 3, C(72, 118, 56), M.LeafyGrass)
for k = 0, 44 do B(yard, "Picket", W - 30, -66 + k * 3, -0.1, 0.24, 0.8, 3, PAPER) end; for _, z in { 0.8, 2.1 } do B(yard, "Fence bar", W - 29.8, 0, z, 0.16, 134, 0.24, PAPER) end
for k, q in { { -33, 13, 14 }, { -36, -17, 15 }, { -33, 32, 14 }, { -35, -42, 15 }, { -46, 2, 24 }, { -50, -28, 26 }, { -48, 34, 25 } } do tree(yard, W + q[1], q[2], q[3], ({ C(255, 160, 60), C(150, 196, 70), C(255, 196, 80) })[k % 3 + 1]) end
for k = 0, 5 do local y, h = -75 + k * 30, 9 + (k % 3) * 3; local c = ({ C(206, 150, 110), C(226, 206, 160), C(150, 170, 176) })[k % 3 + 1]; B(yard, "House", W - 82, y, 0, 16, 18, h, c); for _, s in { -1, 1 } do P(yard, "Roof", V(11.5, 0.8, 20), CF(at(W - 82 + s * 4.4, y, h + 2.6)) * CFrame.Angles(0, 0, rad(-s * 34)), C(122, 74, 56), M.Slate) end; for j = -1, 1 do B(yard, "House window", W - 73.9, y + j * 5, h * 0.45, 0.2, 2.2, 2.6, C(255, 226, 160)) end; B(yard, "Chimney", W - 80, y + 5, h, 2, 2, 7, C(150, 92, 70)) end
root.Parent = workspace
local n = 0; for _, d in root:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
-- photo-day lights: small warm bulbs on a wire, in swags over the windows and the coat wall (inside the room)
do local fl = G("PhotoDayLights", root)
  for y = S + 1, NN - 7, 6 do swag(fl, W + 0.95, y, y + 6, 11.2); swag(fl, E - 0.3, y, y + 6, 10.2) end
  for _, d in root:GetDescendants() do if d.Name == "Pinned drawing" or d.Name == "Painting" then local h = d.Size.Y / 2 - 0.12; local e = d.Name == "Painting"; ball(fl, "Drawing pin", 0.15, 0.15, 0.15, d.CFrame * (e and CF(0, h, -0.06) or CF(-0.06, h, 0)), BRASS, M.Metal) end end end
-- modelled board lines on the bare paint (stage 3: plain walls are never one flat sheet)
do local bl = G("BoardLines", root); for y = S + 0.7, NN - 0.7, 1.4 do if y < 14 or y > 19 then boardline(bl, E, -1, y, 2.4, 12.6) end end; for x = W + 0.7, E - 0.7, 1.4 do B(bl, "Board line", x, NN - 0.02, 2.4, 0.05, 0.05, 10.2, LINECOL); B(bl, "Board line", x, S + 0.02, 2.4, 0.05, 0.05, 10.2, LINECOL) end end
n = #root:GetDescendants()
return "classroom built: " .. n .. " parts"
