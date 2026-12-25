-- Wickham interiors, part 1: the two rooms you can see into from the lane. Run: run_wick.py props+tableware+interiors.
-- Kitchen7 : the boy's kitchen inside H7_Boy. The counter where Mum packs his lunch is UNDER the front window, so her
--            hands and their own streetlight (Lamp_7) are in one frame.
-- Dining5  : next door's dining room inside H5_Family. Two chairs have their backs to the window: the family cannot
--            see their light (Lamp_5) go dark behind them.
-- Lining walls are Models named Flat_* so shot code can hide the one the lens stands behind.
-- STILL TO BUILD (after the town is approved): the lamplighter's hall and its wall of switches inside Works.
local I = reset("Interiors")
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
-- ================= KITCHEN (number 7) =================
do
  local b = B("H7_Boy")
  local fy, cy = 1.4, 9.0                                       -- floor top, ceiling under the bedroom floor
  local m, zf, zb = room(b, "Kitchen7", fy, cy, -5.64, 5.64, C(214, 200, 170), C(96, 120, 100), { { -4.9, -1.7, 0.4, 7.9 }, { 0.5, 5.1, 3.6, 8.4 } })
  local function at2(lx, ly, lz, yaw) return b.cf * CF(lx, fy + ly, lz) * A(0, rad(yaw or 0), 0) end
  P(m, "Lino", V(11.2, 0.06, 11.4), at2(0, 0.03, 0), C(150, 130, 100), M.SmoothPlastic)
  P(m, "LinoLight", V(11.2, 0.07, 11.2), at2(0, 0.035, 0), C(190, 180, 156), M.SmoothPlastic)
  for i = 0, 7 do for k = 0, 7 do if (i + k) % 2 == 1 then P(m, "LinoCheck", V(1.4, 0.074, 1.4), at2(-4.9 + i * 1.4, 0.037, -4.9 + k * 1.4), C(110, 122, 116), M.SmoothPlastic) end end end   -- a checked lino (it was four pale stripes nobody could see)
  -- THE COUNTER under the window: worn top, bread board, the lunch things laid out
  local ct = G("Counter", m)
  P(ct, "Body", V(6.4, 2.0, 1.9), at2(2.4, 1.0, zf + 1.05), C(96, 120, 100), M.WoodPlanks); P(ct, "Top", V(6.7, 0.2, 2.1), at2(2.4, 2.1, zf + 1.1), C(176, 150, 110), M.Wood)
  for k = 0, 2 do P(ct, "Drawer", V(1.8, 0.6, 0.06), at2(0.3 + k * 2.1, 1.55, zf + 2.02), C(84, 106, 88), M.Wood); ball(ct, "DrawerKnob", 0.2, at2(0.3 + k * 2.1, 1.55, zf + 2.1), brass, M.Metal) end
  -- She stands at x 2.4, facing the window. Straight in front of her the cloth with two slices on it (she wraps the
  -- bread there); to her left the open lunchbox, turned so its lid stands on the far side from her and from a lens at
  -- the window end of the counter (R6 arms are a stud wide: from either side of her an arm hides the box), and the
  -- apple; further left her tea going cold and two washed plates; to her right the board with the loaf, knife and jam.
  local top = 2.2
  local tw = at2(2.4, top + 0.015, zf + 1.45, -6)
  P(ct, "TeaTowel", V(1.25, 0.03, 0.95), tw, C(232, 226, 210), M.Fabric); for _, e in { -0.4, 0.4 } do P(ct, "TowelStripe", V(0.1, 0.032, 0.95), tw * CF(e, 0, 0), C(170, 60, 56), M.Fabric) end
  slice(ct, at2(2.3, top + 0.03, zf + 1.45), "Slice1"); slice(ct, at2(2.44, top + 0.14, zf + 1.5, 24), "Slice2")
  tinbox(ct, at2(0.85, top, zf + 1.1, 90)); apple(ct, at2(1.72, top, zf + 1.72))
  mug(ct, at2(-0.5, top, zf + 1.5, 150), C(96, 120, 100)); plate(ct, at2(-0.42, top, zf + 0.66), white, C(96, 120, 100)); plate(ct, at2(-0.42, top + 0.075, zf + 0.66), white, C(96, 120, 100))
  P(ct, "BreadBoard", V(1.7, 0.1, 1.15), at2(4.9, top + 0.05, zf + 1.35, 6), C(190, 150, 100), M.Wood); loaf(ct, at2(5.0, top + 0.1, zf + 1.3, 6))
  local kn = at2(4.3, top + 0.115, zf + 1.5, 20)
  P(ct, "BreadKnife", V(0.07, 0.03, 0.85), kn, C(196, 200, 206), M.Metal); P(ct, "KnifeHandle", V(0.1, 0.07, 0.42), kn * CF(0, 0.01, 0.62), C(84, 56, 34), M.Wood)
  jar(ct, at2(5.35, top, zf + 0.42))
  ct:SetAttribute("Top", fy + 2.2)
  -- the range on the back wall, kettle on, the one warm thing in the house
  local rg = G("Range", m)
  P(rg, "Body", V(4, 3, 1.8), at2(2.6, 1.5, zb - 1.0), C(73, 81, 85), M.Metal); P(rg, "Hood", V(4.4, 0.4, 2.2), at2(2.6, 5.4, zb - 1.1), C(78, 86, 90), M.Metal); P(rg, "Flue", V(0.9, 3, 0.9), at2(2.6, 6.6, zb - 0.6), C(78, 86, 90), M.Metal)
  P(rg, "Hob", V(4.2, 0.14, 2.0), at2(2.6, 3.07, zb - 1.0), C(81, 89, 93), M.Metal)
  for _, e in { -0.95, 0.95 } do cyl(rg, "HotPlate", 1.25, 0.04, at2(2.6 + e, 3.15, zb - 1.0), C(69, 77, 80), M.Metal) end
  P(rg, "OvenDoor", V(1.8, 1.7, 0.08), at2(3.5, 1.5, zb - 1.93), C(81, 89, 94), M.Metal); P(rg, "OvenHandle", V(1.3, 0.1, 0.12), at2(3.5, 2.15, zb - 2.02), brass, M.Metal)
  P(rg, "Rail", V(3.9, 0.07, 0.07), at2(2.6, 2.8, zb - 2.0), brass, M.Metal)
  local fg = P(rg, "FireDoor", V(1.2, 0.9, 0.1), at2(1.5, 1.4, zb - 1.92), C(255, 120, 50), M.Neon); fg.CastShadow = false; light(fg, C(255, 130, 60), 0.6, 9).Name = "RangeGlow"
  for k = -1, 1 do P(rg, "FireBar", V(0.1, 0.9, 0.06), at2(1.5 + k * 0.36, 1.4, zb - 1.99), C(22, 22, 24), M.Metal) end
  kettle(rg, at2(3.55, 3.17, zb - 1.0)); pan(rg, at2(1.65, 3.17, zb - 1.0, 160))
  -- table for two, set for one breakfast; his chair pushed out
  local tb = G("Table", m)
  P(tb, "Top", V(4.2, 0.25, 3), at2(-2.2, 2.6, 1.6), C(150, 112, 70), M.Wood); for _, e in { -1.8, 1.8 } do for _, f in { -1.2, 1.2 } do P(tb, "Leg", V(0.3, 2.5, 0.3), at2(-2.2 + e, 1.25, 1.6 + f), C(132, 96, 60), M.Wood) end end
  gingham(P(tb, "Cloth", V(1.8, 0.04, 2.6), at2(-2.2, 2.74, 1.6), C(196, 70, 80), M.Fabric), Enum.NormalId.Top, C(190, 50, 56), 18, 26); setting(tb, at2(-2.2, 2.762, 0.75, 180), white, C(96, 120, 100))
  chair(m, at2(-2.2, 0, -0.9, 180), C(132, 96, 60)); chair(m, at2(-2.2, 0, 4.0, 14), C(132, 96, 60))
  -- shelf with their few plates, two mugs on hooks, a calendar, the boy's drawing pinned up
  P(m, "Shelf", V(4.4, 0.2, 0.9), at2(-5.1, 5.2, 1.6, 90), C(132, 96, 60), M.Wood)
  for k = 0, 3 do plate(m, at2(-5.38, 5.86, 0.1 + k * 0.9) * A(0, 0, rad(-80)), white, C(96, 120, 100)) end
  mug(m, at2(-5.1, 5.3, 3.25, 90), C(96, 120, 100)); mug(m, at2(-5.05, 5.3, 3.72, 60), C(196, 70, 80))
  for k = 0, 3 do local z0 = 0.2 + k * 0.85   -- four mugs hung BY THEIR HANDLES under the shelf (upright on the wall they read as tins): that wall was bare from the shelf to the table
    P(m, "MugHook", V(0.3, 0.05, 0.05), at2(-5.42, 4.9, z0), brass, M.Metal); mug(m, at2(-5.3, 4.47, z0 - 0.25, 90) * A(0, 0, rad(90)), ({ white, C(60, 84, 130), C(196, 70, 80), C(226, 196, 110) })[k + 1]) end
  local dr = P(m, "Drawing", V(0.06, 1.4, 1.8), at2(5.52, 4.6, -1.2), white, M.SmoothPlastic)
  local dg = gui(dr, Enum.NormalId.Left, 60); frame(dg, 0.5, 0.74, 0.9, 0.2, C(90, 150, 80)); frame(dg, 0.3, 0.5, 0.26, 0.3, C(170, 80, 60)); frame(dg, 0.7, 0.36, 0.05, 0.56, C(30, 30, 34)); frame(dg, 0.7, 0.12, 0.16, 0.12, C(250, 210, 90), 0.5)   -- their house and its lamp
  coat(m, at2(-5.56, 5.6, -3.2, -90), 1.3, 3.3, C(84, 70, 100)); coat(m, at2(-5.56, 5.6, -4.72, -90), 0.95, 2.1, C(60, 110, 150))   -- hers and his, on two pegs
  satchel(m, at2(-5.1, 0, -2.0, -76), C(120, 84, 50))
  P(m, "Rug", V(3.4, 0.05, 2.2), at2(2.4, 0.075, zf + 3.4), C(150, 60, 50), M.Fabric); for _, e in { -1, 1 } do P(m, "RugBand", V(0.18, 0.052, 2.2), at2(2.4 + e * 1.4, 0.076, zf + 3.4), C(226, 206, 150), M.Fabric) end
  -- behind the range: white tiles; left of it a shelf of lettered tins; on the side wall pans on hooks and a sampler
  tiles(m, at2(2.6, 4.17, zb - 0.09), 4.4, 2.06, 0.44, C(232, 228, 216), C(142, 146, 138))
  P(m, "TinShelf", V(3.4, 0.16, 0.8), at2(-2.7, 4.9, zb - 0.46), C(132, 96, 60), M.Wood); for _, e in { -1.4, 1.4 } do P(m, "ShelfBracket", V(0.12, 0.5, 0.6), at2(-2.7 + e, 4.6, zb - 0.36), C(110, 78, 48), M.Wood) end
  for k, w in { "TEA", "SUGAR", "FLOUR" } do canister(m, at2(-3.75 + (k - 1) * 0.95, 4.98, zb - 0.5), ({ C(60, 96, 84), C(150, 50, 50), C(60, 84, 130) })[k], w) end
  for k, d in { 1.0, 0.8, 0.64 } do hangpan(m, at2(5.52, 6.7 - (k - 1) * 0.12, 2.5 + (k - 1) * 0.98, 90), d, C(190, 112, 62)) end
  local sp = P(m, "Sampler", V(0.08, 1.7, 2.3), at2(5.53, 5.3, 0.6), C(84, 56, 34), M.Wood)
  local sg = gui(sp, Enum.NormalId.Left, 90); frame(sg, 0.5, 0.5, 0.9, 0.86, C(232, 222, 198)); frame(sg, 0.5, 0.5, 0.82, 0.76, C(112, 40, 46))
  for k, w in { "BLESS", "THIS", "HOUSE" } do label(sg, w, 0.5, 0.25 + (k - 1) * 0.25, 0.7, 0.22, C(240, 230, 204), Enum.Font.Arcade) end
  local cal = P(m, "Calendar", V(0.05, 1.5, 1.05), at2(-5.55, 5.5, -1.5), C(238, 234, 222), M.SmoothPlastic)
  local cg = gui(cal, Enum.NormalId.Right, 90); frame(cg, 0.5, 0.26, 0.86, 0.4, C(96, 140, 170)); frame(cg, 0.5, 0.4, 0.86, 0.12, C(90, 130, 80)); frame(cg, 0.7, 0.2, 0.16, 0.14, C(250, 226, 140), 0.5)
  for i = 0, 6 do for k = 0, 3 do frame(cg, 0.14 + i * 0.12, 0.58 + k * 0.1, 0.07, 0.05, (i == 6) and C(170, 60, 56) or C(70, 70, 76)) end end
  pendant(m, at2(0, cy - fy - 0.05, 0.4), 1.1, 16, C(84, 110, 96), 1.0)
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
  P(tb, "Top", V(8.4, 0.3, 3.8), at2(3.6, 2.7, -1.6), C(96, 60, 40), M.Wood); P(tb, "Cloth", V(8.0, 0.05, 3.2), at2(3.6, 2.88, -1.6), C(224, 214, 192), M.Fabric); P(tb, "Runner", V(8.0, 0.012, 1.1), at2(3.6, 2.911, -1.6), C(150, 50, 46), M.Fabric)
  for _, e in { -3.7, 3.7 } do for _, f in { -1.5, 1.5 } do P(tb, "Leg", V(0.4, 2.6, 0.4), at2(3.6 + e, 1.3, -1.6 + f), C(84, 52, 36), M.Wood) end end
  tb:SetAttribute("Top", fy + 2.9)
  -- five places: two with their BACKS TO THE WINDOW, one each end, the youngest in a high chair
  local blue = C(84, 120, 170)
  for i, q in { { 1.8, -4.4, 180 }, { 5.4, -4.4, 180 }, { -1.4, -1.6, -90 }, { 8.4, -1.6, 90 }, { 3.6, 1.2, 0 } } do
    local c = at2(q[1], 0, q[2], q[3]); chair(m, c, C(84, 52, 36), i < 5 and C(110, 40, 44) or nil)
    if i < 5 then setting(tb, at2(q[1] + (q[3] == -90 and 1.6 or q[3] == 90 and -1.6 or 0), 2.906, q[2] + (q[3] == 180 and 1.6 or q[3] == 0 and -1.6 or 0), q[3]), white, blue) end
  end
  -- the youngest: a high chair tray, a bib, a small bowl and spoon
  P(m, "HighChairTray", V(1.6, 0.15, 1.0), at2(3.6, 2.9, 0.4), C(120, 84, 56), M.Wood); P(m, "Bib", V(0.7, 0.06, 0.5), at2(3.25, 3.0, 0.5, 12), C(160, 190, 230), M.Fabric)
  rcyl(m, "BabyBowl", 0.5, 0.2, at2(3.85, 2.975, 0.38), blue, M.SmoothPlastic, 0.04); P(m, "BabySpoon", V(0.07, 0.03, 0.4), at2(3.85, 3.19, 0.3, 30) * A(rad(20), 0, 0), C(190, 194, 200), M.Metal)
  -- down the middle, from Dad's end: the roast he carves, a candle, the soup, a candle; the bread by Mum, the milk by the baby
  local ty = 2.917
  roast(tb, at2(1.62, ty, -1.6, 90)); P(tb, "CarvingKnife", V(0.08, 0.03, 0.9), at2(0.95, ty + 0.015, -0.72, 70), C(196, 200, 206), M.Metal); P(tb, "CarvingFork", V(0.06, 0.03, 0.7), at2(0.95, ty + 0.015, -2.5, 110), C(196, 200, 206), M.Metal)
  candle(tb, at2(2.72, ty, -1.6)); tureen(tb, at2(3.9, ty, -1.6)); candle(tb, at2(5.12, ty, -1.6))
  basket(tb, at2(5.78, ty, -0.58), 1.2); jug(tb, at2(3.3, ty, -2.95, 200), C(228, 222, 206), blue)   -- on the window side: on the room side it stood in front of every lens
  -- the dresser on the back wall with the good plates, the fire in the side wall, family pictures
  local dz = zb - 0.9
  P(m, "DresserBase", V(6, 3, 1.6), at2(3.6, 1.5, dz), C(84, 52, 36), M.Wood); P(m, "DresserTop", V(6, 3.6, 0.8), at2(3.6, 5.0, dz + 0.4), C(84, 52, 36), M.Wood)
  for k = 0, 4 do plate(m, at2(1.4 + k * 1.1, 4.2 + (k % 2) * 1.4, dz - 0.05) * A(rad(-84), 0, 0), (k % 2 == 0) and C(226, 230, 240) or C(150, 176, 214), blue) end
  -- the hearth: a brick surround with a real opening, logs and a particle fire (it was a flat neon panel)
  local hb = C(110, 100, 96)
  for _, e in { -1, 1 } do P(m, "HearthJamb", V(0.9, 2.6, 0.9), at2(8.7, 1.3, 3.4 + e * 1.75), hb, M.Brick) end
  P(m, "HearthLintel", V(0.9, 1.4, 4.4), at2(8.7, 3.3, 3.4), hb, M.Brick); P(m, "HearthBack", V(0.14, 2.6, 2.6), at2(9.05, 1.3, 3.4), C(26, 22, 22), M.Brick)
  P(m, "HearthStone", V(1.7, 0.16, 3.6), at2(8.1, 0.08, 3.4), C(96, 92, 88), M.Slate); P(m, "Mantel", V(1.3, 0.3, 5), at2(8.6, 4.2, 3.4), C(84, 52, 36), M.Wood)
  for k = -1, 1 do P(m, "Log", V(1.7, 0.34, 0.34), at2(8.65, 0.3 + (k == 0 and 0.28 or 0), 3.4 + k * 0.22, 90 + k * 14), C(70, 46, 30), M.Wood, Enum.PartType.Cylinder) end
  local fa = fire(m, at2(8.62, 0.5, 3.4), 0.5, 1.2); light(fa, C(255, 130, 60), 0.9, 12).Name = "FireGlow"
  P(m, "MantelClock", V(0.6, 1.2, 1.0), at2(8.6, 4.95, 3.4), C(60, 40, 30), M.Wood); P(m, "MantelClockTop", V(0.7, 0.14, 1.14), at2(8.6, 5.62, 3.4), C(84, 52, 36), M.Wood)
  clockface(m, at2(8.29, 5.05, 3.4, 90), 0.8, 8, 20)   -- twenty past eight: supper time (the room is in one evening only, so the hands never have to move)
  for _, e in { -1, 1 } do rcyl(m, "MantelStick", 0.3, 0.7, at2(8.55, 4.35, 3.4 + e * 1.7), brass, M.Metal, 0.05) end
  -- striped paper above the dado: the flat red walls gave the lens nothing fine to hold
  local gold, sh = C(182, 142, 84), cy - fy - 2.6
  for i = 0, 16 do P(m.Flat_Back, "Stripe", V(0.05, sh, 0.02), at2(-2.2 + i * 0.7, 2.6 + sh / 2, zb - 0.07), gold, M.SmoothPlastic) end
  for i = 0, 18 do for _, w in { { m.Flat_Left, -2.6 + 0.07 }, { m.Flat_Right, 9.14 - 0.07 } } do P(w[1], "Stripe", V(0.02, sh, 0.05), at2(w[2], 2.6 + sh / 2, zf + 0.35 + i * 0.7), gold, M.SmoothPlastic) end end
  for k = 0, 2 do local pc = P(m, "Picture", V(0.08, 1.4 + (k % 2) * 0.4, 1.2), at2(-2.5, 5 + (k % 2) * 0.5, -3.4 + k * 2.6), C(60, 40, 30), M.Wood)
    local pg = gui(pc, Enum.NormalId.Right, 50); frame(pg, 0.5, 0.5, 0.8, 0.8, C(214, 200, 170)); frame(pg, 0.5, 0.42, 0.26, 0.3, C(120, 90, 80), 0.5); frame(pg, 0.5, 0.74, 0.44, 0.3, ({ C(60, 80, 110), C(110, 60, 60), C(70, 100, 80) })[k + 1]) end
  P(m, "ToyTrain", V(0.6, 0.6, 1.6), at2(7.4, 0.36, -4.6, 30), C(196, 70, 60), M.Wood)
  for _, e in { -1, 1 } do local cu = P(m, "Curtain", V(1.3, 5.6, 0.15), at2(3.6 + e * 3.5, 4.7, zf + 0.25), C(110, 40, 44), M.Fabric) end
  P(m, "CurtainPole", V(8.4, 0.2, 0.2), at2(3.6, 7.6, zf + 0.3), brass, M.Metal)
  pendant(m, at2(3.6, cy - fy - 0.05, -1.6), 1.4, 20, C(150, 60, 50), 1.5)
  -- the hall beyond the partition: stairs foot, coats for five
  for k = 0, 4 do P(m, "HallCoat", V(0.9, 2.2 + (k % 3) * 0.6, 0.35), b.cf * CF(-9.2 + k * 0.02, fy + 4.4 - (k % 3) * 0.3, -3 + k * 1.1), ({ C(84, 70, 100), C(60, 110, 150), C(150, 60, 50), C(230, 190, 90), C(84, 110, 96) })[k + 1], M.Fabric) end
  local hl = ball(m, "HallLamp", 0.5, b.cf * CF(-6, fy + 6.6, 0), C(255, 214, 150), M.Neon); hl.CastShadow = false; light(hl, C(255, 196, 130), 0.7, 12).Name = "HallLight"
end
return "interiors: " .. #I:GetDescendants() .. " instances"
