-- Wickham interiors, part 1: the two rooms you can see into from the lane. Run: run_wick.py props+interiors.
-- Kitchen7 : the boy's kitchen inside H7_Boy. The counter where Mum packs his lunch is UNDER the front window, so her
--            hands and their own streetlight (Lamp_7) are in one frame.
-- Dining5  : next door's dining room inside H5_Family. Two chairs have their backs to the window: the family cannot
--            see their light (Lamp_5) go dark behind them.
-- Lining walls are Models named Flat_* so shot code can hide the one the lens stands behind.
-- STILL TO BUILD (after the town is approved): the lamplighter's hall and its wall of switches inside Works.
local I = reset("Interiors")
local white = C(236, 232, 222)
local function room(b, name, y0, y1, x0, x1, wallCol, dadoCol, holes)   -- lines the inside of a hollow building between local x0..x1
  local m = G(name, I)
  local zf, zb = -b.d / 2 + 0.86, b.d / 2 - 0.86
  local hs = {}; for _, o in holes or {} do table.insert(hs, { o[1] - (x0 + x1) / 2, o[2] - (x0 + x1) / 2, o[3] - y0, o[4] - y0 }) end
  wall(G("Flat_Front", m), "Wall", b.cf * CF((x0 + x1) / 2, y0, zf), x1 - x0, y1 - y0, 0.12, hs, wallCol, M.Plaster)
  P(G("Flat_Back", m), "Wall", V(x1 - x0, y1 - y0, 0.12), b.cf * CF((x0 + x1) / 2, (y0 + y1) / 2, zb), wallCol, M.Plaster)
  P(G("Flat_Left", m), "Wall", V(0.12, y1 - y0, zb - zf), b.cf * CF(x0, (y0 + y1) / 2, 0), wallCol, M.Plaster)
  P(G("Flat_Right", m), "Wall", V(0.12, y1 - y0, zb - zf), b.cf * CF(x1, (y0 + y1) / 2, 0), wallCol, M.Plaster)
  if dadoCol then
    P(m.Flat_Back, "Dado", V(x1 - x0, 2.6, 0.16), b.cf * CF((x0 + x1) / 2, y0 + 1.3, zb - 0.04), dadoCol, M.WoodPlanks)
    P(m.Flat_Left, "Dado", V(0.16, 2.6, zb - zf), b.cf * CF(x0 + 0.04, y0 + 1.3, 0), dadoCol, M.WoodPlanks)
    P(m.Flat_Right, "Dado", V(0.16, 2.6, zb - zf), b.cf * CF(x1 - 0.04, y0 + 1.3, 0), dadoCol, M.WoodPlanks)
  end
  return m, zf, zb
end
local function chair(p, c, col)   -- c on the floor; the sitter faces c's -z
  P(p, "Seat", V(1.7, 0.25, 1.7), c * CF(0, 2.0, 0), col, M.Wood); P(p, "Back", V(1.7, 2.4, 0.25), c * CF(0, 3.3, 0.74), col, M.Wood)
  for _, e in { -0.7, 0.7 } do for _, f in { -0.7, 0.7 } do P(p, "Leg", V(0.22, 1.9, 0.22), c * CF(e, 0.95, f), col, M.Wood) end end
end
local function pendant(p, c, b, r, shade)   -- c at the ceiling
  P(p, "Flex", V(0.08, 2.2, 0.08), c * CF(0, -1.1, 0), C(30, 30, 34), M.Metal)
  local s = P(p, "Shade", V(1.8, 0.7, 1.8), c * CF(0, -2.4, 0), shade, M.Metal)
  local bulb = ball(p, "Bulb", 0.6, c * CF(0, -2.8, 0), C(255, 214, 150), M.Neon); bulb.CastShadow = false
  local l = light(bulb, C(255, 196, 130), b, r); l.Name = "RoomLight"; l.Shadows = true
  return bulb
end
local function place(p, c, col)   -- a plate, cup and spoon
  cyl(p, "Plate", 1.1, 0.08, c * CF(0, 0.04, 0), col or white, M.SmoothPlastic); cyl(p, "Cup", 0.4, 0.45, c * CF(0.8, 0.22, -0.3), white, M.SmoothPlastic)
  P(p, "Spoon", V(0.1, 0.04, 0.7), c * CF(-0.75, 0.03, 0), C(190, 194, 200), M.Metal)
end
-- ================= KITCHEN (number 7) =================
do
  local b = B("H7_Boy")
  local fy, cy = 1.4, 9.0                                       -- floor top, ceiling under the bedroom floor
  local m, zf, zb = room(b, "Kitchen7", fy, cy, -5.64, 5.64, C(214, 200, 170), C(96, 120, 100), { { -4.9, -1.7, 0.4, 7.9 }, { 0.5, 5.1, 3.6, 8.4 } })
  local function at2(lx, ly, lz, yaw) return b.cf * CF(lx, fy + ly, lz) * A(0, rad(yaw or 0), 0) end
  P(m, "Lino", V(11.2, 0.06, 11.4), at2(0, 0.03, 0), C(150, 130, 100), M.SmoothPlastic)
  for k = 0, 3 do P(m, "LinoCheck", V(2.8, 0.07, 11.4), at2(-4.2 + k * 2.8 + ((k % 2 == 0) and 0 or 0), 0.035, 0), (k % 2 == 0) and C(150, 130, 100) or C(170, 152, 120), M.SmoothPlastic) end
  -- THE COUNTER under the window: worn top, bread board, the lunch things laid out
  local ct = G("Counter", m)
  P(ct, "Body", V(6.4, 2.0, 1.9), at2(2.4, 1.0, zf + 1.05), C(96, 120, 100), M.WoodPlanks); P(ct, "Top", V(6.7, 0.2, 2.1), at2(2.4, 2.1, zf + 1.1), C(176, 150, 110), M.Wood)
  for k = 0, 2 do P(ct, "Drawer", V(1.8, 0.6, 0.06), at2(0.3 + k * 2.1, 1.55, zf + 2.02), C(84, 106, 88), M.Wood); ball(ct, "DrawerKnob", 0.2, at2(0.3 + k * 2.1, 1.55, zf + 2.1), brass, M.Metal) end
  P(ct, "BreadBoard", V(1.6, 0.1, 1.1), at2(4.3, 2.25, zf + 1.1, 8), C(190, 150, 100), M.Wood); P(ct, "LoafEnd", V(0.9, 0.6, 0.7), at2(4.5, 2.6, zf + 1.1, 8), C(176, 122, 68), M.Sand)
  P(ct, "BreadKnife", V(0.08, 0.04, 1.3), at2(3.6, 2.33, zf + 1.2, 30), C(190, 194, 200), M.Metal)
  cyl(ct, "JamJar", 0.5, 0.6, at2(5.2, 2.5, zf + 0.7), C(150, 40, 50), M.Glass); ball(ct, "Apple", 0.5, at2(0.4, 2.45, zf + 0.9), C(170, 50, 40), M.SmoothPlastic)
  P(ct, "TeaTowel", V(1.2, 0.06, 0.8), at2(5.0, 2.24, zf + 1.6, -12), C(236, 232, 222), M.Fabric)
  ct:SetAttribute("Top", fy + 2.2)
  -- the range on the back wall, kettle on, the one warm thing in the house
  local rg = G("Range", m)
  P(rg, "Body", V(4, 3, 1.8), at2(2.6, 1.5, zb - 1.0), C(30, 30, 34), M.Metal); P(rg, "Hood", V(4.4, 0.4, 2.2), at2(2.6, 5.4, zb - 1.1), C(40, 40, 44), M.Metal); P(rg, "Flue", V(0.9, 3, 0.9), at2(2.6, 6.6, zb - 0.6), C(40, 40, 44), M.Metal)
  local fg = P(rg, "FireDoor", V(1.2, 0.9, 0.1), at2(1.8, 1.4, zb - 1.92), C(255, 120, 50), M.Neon); fg.CastShadow = false; light(fg, C(255, 130, 60), 0.6, 9).Name = "RangeGlow"
  cyl(rg, "Kettle", 1.1, 0.9, at2(3.4, 3.45, zb - 1.0), C(70, 72, 78), M.Metal); P(rg, "KettleSpout", V(0.2, 0.2, 0.7), at2(3.4, 3.6, zb - 1.7) * A(rad(30), 0, 0), C(70, 72, 78), M.Metal)
  cyl(rg, "Pan", 1.3, 0.5, at2(1.7, 3.25, zb - 1.0), C(50, 50, 54), M.Metal)
  -- table for two, set for one breakfast; his chair pushed out
  local tb = G("Table", m)
  P(tb, "Top", V(4.2, 0.25, 3), at2(-2.2, 2.6, 1.6), C(150, 112, 70), M.Wood); for _, e in { -1.8, 1.8 } do for _, f in { -1.2, 1.2 } do P(tb, "Leg", V(0.3, 2.5, 0.3), at2(-2.2 + e, 1.25, 1.6 + f), C(132, 96, 60), M.Wood) end end
  place(tb, at2(-2.2, 2.73, 0.8)); P(tb, "Cloth", V(1.8, 0.04, 2.6), at2(-2.2, 2.74, 1.6), C(196, 70, 80), M.Fabric)
  chair(m, at2(-2.2, 0, -0.9, 180), C(132, 96, 60)); chair(m, at2(-2.2, 0, 4.0, 14), C(132, 96, 60))
  -- shelf with their few plates, two mugs on hooks, a calendar, the boy's drawing pinned up
  P(m, "Shelf", V(4.4, 0.2, 0.9), at2(-5.1, 5.2, 1.6, 90), C(132, 96, 60), M.Wood)
  for k = 0, 3 do cyl(m, "ShelfPlate", 1.1, 0.12, at2(-5.3, 5.85, 0.1 + k * 0.9) * A(0, 0, rad(80)), white, M.SmoothPlastic) end
  local dr = P(m, "Drawing", V(0.06, 1.4, 1.8), at2(5.52, 4.6, -1.2), white, M.SmoothPlastic)
  local dg = gui(dr, Enum.NormalId.Left, 60); frame(dg, 0.5, 0.74, 0.9, 0.2, C(90, 150, 80)); frame(dg, 0.3, 0.5, 0.26, 0.3, C(170, 80, 60)); frame(dg, 0.7, 0.36, 0.05, 0.56, C(30, 30, 34)); frame(dg, 0.7, 0.12, 0.16, 0.12, C(250, 210, 90), 0.5)   -- their house and its lamp
  for k = 0, 1 do P(m, "CoatPeg", V(0.4, 0.15, 0.15), at2(-5.5, 5.6, -3.4 - k * 1.2), brass, M.Metal) end
  P(m, "BigCoat", V(0.4, 3.4, 1.3), at2(-5.36, 3.9, -3.4), C(84, 70, 100), M.Fabric); P(m, "SmallCoat", V(0.4, 2.2, 1.0), at2(-5.36, 4.5, -4.6), C(60, 110, 150), M.Fabric)
  P(m, "SchoolBag", V(1.1, 1.2, 0.5), at2(-4.9, 0.6, -2.2, 14), C(120, 84, 50), M.Fabric)
  P(m, "Rug", V(3.4, 0.05, 2.2), at2(2.4, 0.06, zf + 3.4), C(150, 60, 50), M.Fabric)
  pendant(m, at2(0, cy - fy - 0.1, 0.4), 1.1, 16, C(84, 110, 96))
  local nl = ball(m, "WindowFill", 0.2, at2(2.8, 5.6, zf + 2.6), C(255, 200, 140), M.SmoothPlastic); nl.Transparency = 1; nl.CanCollide = false; light(nl, C(255, 196, 130), 0.5, 10).Name = "CounterLight"
end
-- ================= DINING ROOM (number 5) =================
do
  local b = B("H5_Family")
  local fy, cy = 1.4, 9.15
  local m, zf, zb = room(b, "Dining5", fy, cy, -2.6, 9.14, C(150, 60, 56), C(84, 56, 40), { { 0.6, 6.6, 3.4, 8.4 } })
  local function at2(lx, ly, lz, yaw) return b.cf * CF(lx, fy + ly, lz) * A(0, rad(yaw or 0), 0) end
  P(m, "Carpet", V(9.6, 0.06, 9), at2(3.4, 0.03, -1.4), C(70, 90, 110), M.Fabric); P(m, "CarpetEdge", V(10.2, 0.05, 9.6), at2(3.4, 0.025, -1.4), C(196, 170, 110), M.Fabric)
  local tb = G("Table", m)
  P(tb, "Top", V(8.4, 0.3, 3.8), at2(3.6, 2.7, -1.6), C(96, 60, 40), M.Wood); P(tb, "Cloth", V(8.0, 0.05, 3.2), at2(3.6, 2.88, -1.6), white, M.Fabric)
  for _, e in { -3.7, 3.7 } do for _, f in { -1.5, 1.5 } do P(tb, "Leg", V(0.4, 2.6, 0.4), at2(3.6 + e, 1.3, -1.6 + f), C(84, 52, 36), M.Wood) end end
  tb:SetAttribute("Top", fy + 2.9)
  -- five places: two with their BACKS TO THE WINDOW, one each end, the youngest in a high chair
  for _, q in { { 1.8, -4.4, 180 }, { 5.4, -4.4, 180 }, { -1.4, -1.6, -90 }, { 8.4, -1.6, 90 }, { 3.6, 1.2, 0 } } do
    local c = at2(q[1], 0, q[2], q[3]); chair(m, c, C(84, 52, 36))
    place(tb, at2(q[1] + (q[3] == -90 and 1.6 or q[3] == 90 and -1.6 or 0), 2.91, q[2] + (q[3] == 180 and 1.6 or q[3] == 0 and -1.6 or 0), q[3]))
  end
  P(m, "HighChairTray", V(1.6, 0.15, 1.0), at2(3.6, 2.9, 0.4), C(120, 84, 56), M.Wood); P(m, "Bib", V(0.7, 0.06, 0.5), at2(3.6, 3.0, 0.4), C(160, 190, 230), M.Fabric)
  cyl(tb, "Tureen", 1.6, 1.0, at2(3.6, 3.4, -1.6), C(226, 220, 204), M.SmoothPlastic); cyl(tb, "TureenLid", 1.3, 0.3, at2(3.6, 4.05, -1.6), C(226, 220, 204), M.SmoothPlastic)
  P(tb, "BreadBasket", V(1.4, 0.5, 1.0), at2(5.6, 3.15, -1.5, 12), C(170, 130, 80), M.Fabric); cyl(tb, "Jug", 0.7, 1.2, at2(1.6, 3.5, -1.5), C(120, 150, 190), M.SmoothPlastic)
  for _, e in { -0.9, 0.9 } do cyl(tb, "Candlestick", 0.25, 1.2, at2(3.6 + e * 1.6, 3.5, -1.6), brass, M.Metal); local fl = ball(tb, "Flame", 0.2, at2(3.6 + e * 1.6, 4.25, -1.6), C(255, 190, 100), M.Neon); fl.CastShadow = false end
  -- the dresser on the back wall with the good plates, the fire in the side wall, family pictures
  local dz = zb - 0.9
  P(m, "DresserBase", V(6, 3, 1.6), at2(3.6, 1.5, dz), C(84, 52, 36), M.Wood); P(m, "DresserTop", V(6, 3.6, 0.8), at2(3.6, 5.0, dz + 0.4), C(84, 52, 36), M.Wood)
  for k = 0, 4 do cyl(m, "GoodPlate", 1.0, 0.1, at2(1.4 + k * 1.1, 4.2 + (k % 2) * 1.4, dz - 0.05) * A(rad(84), 0, 0), (k % 2 == 0) and C(226, 230, 240) or C(120, 150, 200), M.SmoothPlastic) end
  P(m, "Hearth", V(0.9, 4, 4.4), at2(8.7, 2, 3.4), C(110, 100, 96), M.Brick); P(m, "Mantel", V(1.3, 0.3, 5), at2(8.6, 4.2, 3.4), C(84, 52, 36), M.Wood)
  local fg = P(m, "Fire", V(0.2, 1.4, 2.2), at2(8.2, 1.0, 3.4), C(255, 120, 50), M.Neon); fg.CastShadow = false; light(fg, C(255, 130, 60), 0.9, 12).Name = "FireGlow"
  P(m, "MantelClock", V(0.6, 1.2, 1.0), at2(8.6, 4.95, 3.4), C(60, 40, 30), M.Wood)
  for k = 0, 2 do local pc = P(m, "Picture", V(0.08, 1.4 + (k % 2) * 0.4, 1.2), at2(-2.5, 5 + (k % 2) * 0.5, -3.4 + k * 2.6), C(60, 40, 30), M.Wood)
    local pg = gui(pc, Enum.NormalId.Right, 50); frame(pg, 0.5, 0.5, 0.8, 0.8, C(214, 200, 170)); frame(pg, 0.5, 0.42, 0.26, 0.3, C(120, 90, 80), 0.5); frame(pg, 0.5, 0.74, 0.44, 0.3, ({ C(60, 80, 110), C(110, 60, 60), C(70, 100, 80) })[k + 1]) end
  P(m, "ToyTrain", V(0.6, 0.6, 1.6), at2(7.4, 0.36, -4.6, 30), C(196, 70, 60), M.Wood)
  for _, e in { -1, 1 } do local cu = P(m, "Curtain", V(1.3, 5.6, 0.15), at2(3.6 + e * 3.5, 4.7, zf + 0.25), C(110, 40, 44), M.Fabric) end
  P(m, "CurtainPole", V(8.4, 0.2, 0.2), at2(3.6, 7.6, zf + 0.3), brass, M.Metal)
  pendant(m, at2(3.6, cy - fy - 0.1, -1.6), 1.4, 20, C(150, 60, 50))
  -- the hall beyond the partition: stairs foot, coats for five
  for k = 0, 4 do P(m, "HallCoat", V(0.9, 2.2 + (k % 3) * 0.6, 0.35), b.cf * CF(-9.2 + k * 0.02, fy + 4.4 - (k % 3) * 0.3, -3 + k * 1.1), ({ C(84, 70, 100), C(60, 110, 150), C(150, 60, 50), C(230, 190, 90), C(84, 110, 96) })[k + 1], M.Fabric) end
  local hl = ball(m, "HallLamp", 0.5, b.cf * CF(-6, fy + 6.6, 0), C(255, 214, 150), M.Neon); hl.CastShadow = false; light(hl, C(255, 196, 130), 0.7, 12).Name = "HallLight"
end
-- the works stays shut until its hall is built: two big doors across the opening
do
  local b = B("Works")
  local old = b.m:FindFirstChild("DoorLeaf"); if old then old:Destroy() end
  for _, e in { -1, 1 } do
    local d = P(I, "WorksDoorShut", V(3.0, 10.0, 0.35), b.face("F") * CF(e * 1.5, 5.4, 0.1), C(46, 60, 56), M.WoodPlanks)
    P(I, "WorksDoorBrace", V(0.3, 10.2, 0.1), b.face("F") * CF(e * 1.5, 5.4, -0.12) * A(0, 0, rad(e * 16)), C(36, 48, 44), M.Wood)
  end
end
return "interiors: " .. #I:GetDescendants() .. " instances"
