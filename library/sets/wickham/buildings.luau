-- Wickham buildings (stage 2). Every one is designed by hand for the household or trade in town-plan.md.
-- Nothing here is placed by a loop over houses: setbacks, turns, sizes, roofs and openings are all per building.
for _, n in { "Buildings", "Lamps" } do local o = root:FindFirstChild(n); if o then o:Destroy() end end
Blds = G("Buildings")
local brickA, brickB, brickC, brickD = C(126, 66, 50), C(138, 82, 58), C(104, 60, 52), C(118, 96, 88)
local plA, plB, plC, plD = C(214, 200, 170), C(176, 188, 182), C(226, 220, 204), C(196, 170, 140)
local stA, stB = C(140, 134, 124), C(122, 118, 110)
local thatch, tile, slateB = C(104, 86, 58), C(120, 64, 48), C(66, 60, 64)
local function toPlan(p) return -(p.X - O.X), p.Z end
local function wins(b, f, list, ww, hh, o) for _, q in list do b.win(f, q[1], q[2], q[4] or ww, q[5] or hh, q[3], o) end end
local function dormer(b, lx, lit, col, rcol)
  local c = b.cf * CF(lx, b.h + 1.6, -b.d / 4 + 0.4)
  P(b.m, "Dormer", V(3.6, 3.4, 3.4), c * CF(0, 1.2, 0), col, M.Plaster)
  roofOn(b.m, c * CF(0, -0.5, 0), 4.2, 4.0, 3.4, { kind = "front", rise = 1.8, over = 0.3, col = rcol, wall = col, wmat = M.Plaster })
  local pn = lit and lit > 0 and litPane(b.m, V(2.4, 2.4, 0.1), c * CF(0, 1.3, -1.72), lit == 2 and dimPane or warmPane) or P(b.m, "PaneDark", V(2.4, 2.4, 0.1), c * CF(0, 1.3, -1.72), C(24, 30, 44), M.Glass)
  pn.Name = "DormerPane"
  P(b.m, "DormerBar", V(0.18, 2.4, 0.14), c * CF(0, 1.3, -1.8), cream, M.Wood)
end
local function bay(b, lx, ww, hh, y, lit, col)
  local c = b.face("F") * CF(lx, y, -0.9)
  P(b.m, "BayBase", V(ww + 0.6, 1.2, 2.0), c * CF(0, -hh / 2 - 0.6, 0), col, M.Brick)
  P(b.m, "BayBody", V(ww, hh, 1.6), c, cream, M.Wood)
  P(b.m, "BayRoof", V(ww + 0.8, 0.4, 2.6), c * CF(0, hh / 2 + 0.5, 0.2) * A(rad(-18), 0, 0), slate, M.Slate)
  local n = math.max(2, math.floor(ww / 2.2))
  for k = 1, n do
    local px = -ww / 2 + (k - 0.5) * ww / n
    local pn = lit == 3 and P(b.m, "PaneGlass", V(ww / n - 0.4, hh - 0.6, 0.08), c * CF(px, 0, -0.82), C(200, 220, 235), M.Glass) or (lit > 0 and litPane(b.m, V(ww / n - 0.4, hh - 0.6, 0.1), c * CF(px, 0, -0.8), lit == 2 and dimPane or warmPane) or P(b.m, "PaneDark", V(ww / n - 0.4, hh - 0.6, 0.1), c * CF(px, 0, -0.8), C(24, 30, 44), M.Glass))
    if lit == 3 then pn.Transparency = 0.82; pn.CastShadow = false end
  end
  for _, e in { -1, 1 } do local sp = (lit and lit > 0 and lit < 3) and litPane(b.m, V(0.1, hh - 0.6, 1.1), c * CF(e * (ww / 2 + 0.02), 0, 0), warmPane) end
  return c
end
local function sign(b, f, lx, ly, ww, text, bg, fg, font)
  local s = P(b.m, "Sign", V(ww, 1.6, 0.25), b.face(f) * CF(lx, ly, -0.3), bg, M.Wood)
  label(gui(s, Enum.NormalId.Front, 50), text, 0.5, 0.5, 0.94, 0.8, fg, font or Enum.Font.Antique)
  return s
end
local function lampFor(n, b, lx, out, dead) local px, pz = toPlan((b.face("F") * CF(lx, 0, -out)).Position); return lamp(n, px, pz, dead) end
local function wing(name, b, lx, lz, turn, s)   -- a smaller building set against b at its local (lx, lz); turn in degrees
  local p = b.cf * CF(lx, 0, lz)
  local fwd = (b.cf * A(0, rad(turn or 0), 0)).LookVector
  local px, pz = toPlan(p.Position); local qx, qz = toPlan(p.Position + fwd * 10)
  s.y = s.y or b.cf.Position.Y
  return bld(name, px, pz, qx, qz, s)
end

-- ===== v5 PLOTS (zaiyh 2026-12-24: "the houses need to be lined up like a regular neighborhood") =====
-- Every building stands on a plot: { x, z of the middle of its FRONT wall, the way it faces }. Lamp Street is x = 0;
-- every front on it is exactly 16 from the centre line (west row faces E, east row faces W). Chapel Row is z = 152.5;
-- every front on it is exactly 13 from its centre line. The x/z written at each bld() call below are the old scattered
-- positions and are ignored for any building named here.
local PLOT = {
  -- Lamp Street, west row, bottom to top
  H1_Ferryman = { -16, 4, "E" }, Store = { -16, 22.5, "E" }, Cobbler = { -16, 37, "E" },
  H3_Widow = { -16, 63, "E" }, Midwife = { -16, 79, "E" }, Washerwoman = { -16, 97, "E" },
  H5_Family = { -16, 131, "E" }, H7_Boy = { -16, 150, "E" }, H8_Teacher = { -16, 165, "E" }, Bellringer = { -16, 177, "E" },
  Woodcutter = { -16, 205, "E" },
  -- Lamp Street, east row, bottom to top
  H2_Bakery = { 16, 8, "W" }, Inn = { 16, 31, "W" },
  H4_Carpenter = { 16, 73, "W" }, Weavers_1 = { 16, 86, "W" }, Weavers_2 = { 16, 94.2, "W" }, Weavers_3 = { 16, 102.4, "W" },
  H6_Empty = { 16, 124.5, "W" }, H9_Baby = { 16, 139, "W" }, Clockmender = { 16, 164, "W" }, Tailor = { 16, 177, "W" },
  Chandler = { 16, 205, "W" },
  -- the lamplighter's works closes the top of the street, square across it
  Works = { -1, 240, "S" },
  -- Chapel Row, north side then south side, then the chapel closing its end
  Doctor = { 42, 165.5, "S" }, School = { 62, 165.5, "S" }, Sexton = { 84, 165.5, "S" },
  H10_Forge = { 44, 139.5, "N" }, Orchard_Keeper = { 76, 139.5, "N" },
  Chapel = { 128, 152.5, "W" },
  -- back-yard sheds, on one line behind the west row
  Alley_CoalStore = { -50, 22.5, "E" }, Alley_Privy = { -50, 79, "E" }, Alley_WashHouse = { -50, 97, "E" }, Alley_HenHouse = { -50, 150, "E" },
  -- over the bridge
  TollHouse = { -12, -52, "E" }, Farmhouse = { -16, -92, "E" },
}
local DIRV = { E = { 1, 0 }, W = { -1, 0 }, N = { 0, 1 }, S = { 0, -1 } }
local bld0 = bld
local function bld(name, x, z, fx, fz, s)
  local q = PLOT[name]
  if q then local v = DIRV[q[3]]; x, z = q[1] - v[1] * s.d / 2, q[2] - v[2] * s.d / 2; fx, fz = x + v[1] * 40, z + v[2] * 40 end
  return bld0(name, x, z, fx, fz, s)
end
-- a streetlight stands on the verge in front of its house, never on the cobbles: 10 from the centre of Lamp Street,
-- 8 from the centre of Chapel Row. Its place along the house front (lx) is kept.
local function lampFor(n, b, lx, out, dead)
  local px, pz = toPlan((b.face("F") * CF(lx, 0, -out)).Position)
  local q = PLOT[b.m.Name]
  if q and math.abs(q[1]) == 16 and (q[3] == "E" or q[3] == "W") then px = (q[1] < 0) and -10 or 10
  elseif q and (q[3] == "N" or q[3] == "S") and q[2] > 100 and q[2] < 200 then pz = 152.5 + ((q[2] > 152.5) and 8 or -8)
  elseif q and b.m.Name == "Works" then pz = 236
  elseif b.m.Name == "Chapel_Tower" then px, pz = 102, 160.5 end
  return lamp(n, px, pz, dead)
end

-- ---------- 1: the ferryman. Low stone cottage tucked by the bridge, boat shed on its river side ----------
do
  local b = bld("H1_Ferryman", -30, -1, 0, -3, { w = 15, d = 11, h = 9, col = stA, mat = M.Cobblestone, roof = { rise = 6.5, col = thatch, mat = M.Fabric, over = 1.4 } })
  b.door("F", -3.5, 3.0, 6.6, C(46, 70, 84))
  wins(b, "F", { { 2.6, 5, 1 } }, 4, 3.6, { curtain = C(84, 110, 150), shut = C(46, 70, 84) })
  wins(b, "L", { { 0, 5, 2 } }, 3, 3.4)
  b.chim(5, 0, 5, 1, stB)
  wing("H1_BoatShed", b, 12.5, 2, 0, { w = 9, d = 9, h = 6.5, col = C(96, 78, 60), mat = M.WoodPlanks, roof = { kind = "lean", rise = 2.6, col = slateB } })
  lampFor(1, b, 5.5, 9)
end
-- ---------- 2: Holt & Son, the bakery. Plaster over a brick base, gable to the market, tall oven chimney, side delivery door ----------
do
  local b = bld("H2_Bakery", 27, 12, 0, 12, { w = 18, d = 16, h = 18, col = plA, mat = M.Plaster, lower = { 7.4, brickC, M.Brick }, band = 9.4,
    roof = { kind = "front", rise = 8, col = slate } })
  local c = bay(b, -4.2, 7.4, 5.2, 5.4, 0, brickC)
  for k = 0, 2 do P(b.m, "Shutter", V(2.4, 5.0, 0.2), c * CF(-2.5 + k * 2.5, 0, -0.95), C(86, 96, 92), M.DiamondPlate) end   -- shutters down
  b.door("F", 4.6, 3.6, 7.2, C(54, 70, 64))
  local cl = P(b.m, "ClosedCard", V(2.0, 1.2, 0.1), b.face("F") * CF(4.6, 5.4, -0.25), C(236, 228, 208), M.SmoothPlastic)
  label(gui(cl, Enum.NormalId.Front, 60), "CLOSED", 0.5, 0.5, 0.9, 0.8, C(150, 40, 40), F)
  sign(b, "F", 0, 10.6, 15, "HOLT & SON  BAKERY", C(54, 70, 64), C(232, 214, 160))
  wins(b, "F", { { -4.5, 14.2, 0 }, { 4.5, 14.2, 0 } }, 3.6, 4.4, { shut = C(54, 70, 64) })      -- every window dark
  wins(b, "L", { { -3, 14, 0 }, { 4, 14, 0 } }, 3.2, 4.2)
  b.door("B", 3.5, 4.6, 7.6, C(70, 56, 44))                                                      -- delivery door to the yard behind
  P(b.m, "Hoist", V(0.4, 0.4, 3.6), b.face("B") * CF(3.5, 16.6, -1.6), woodDark, M.Wood)
  b.chim(-5, 5.5, 13, 2)                                                                         -- the oven stack: cold, no smoke
  wing("H2_Store", b, -13.5, 3, 0, { w = 9, d = 8, h = 7, col = brickC, roof = { kind = "lean", rise = 2.4, col = slate } })
  lampFor("Bakery", b, 9.5, 8, true)
end
-- ---------- the general store: dark brick, awning, a ladder of small upstairs windows ----------
do
  local b = bld("Store", -31, 23, 0, 22, { w = 15, d = 13, h = 17, col = brickC, band = 9, roof = { rise = 6, col = slateB } })
  local c = bay(b, 3, 7, 5, 5.2, 2, brickC)
  P(b.m, "Awning", V(8.4, 0.25, 3.6), c * CF(0, 3.6, -1.6) * A(rad(-20), 0, 0), C(60, 90, 110), M.Fabric)
  for k = -1, 1 do P(b.m, "AwnStripe", V(1.3, 0.27, 3.6), c * CF(k * 2.8, 3.62, -1.6) * A(rad(-20), 0, 0), C(226, 214, 190), M.Fabric) end
  b.door("F", -4.4, 3.2, 7, C(60, 90, 110))
  sign(b, "F", 0, 10.4, 12, "WICKHAM STORES", C(28, 40, 70), C(236, 232, 220), F)
  wins(b, "F", { { -4.4, 13.6, 1 }, { 0, 13.6, 0 }, { 4.4, 13.6, 2 } }, 2.6, 3.8, { curtain = C(150, 60, 50) })
  wins(b, "R", { { 0, 13.6, 1 } }, 2.6, 3.8)
  b.chim(-5, 0, 6, 2)
  lampFor("Store", b, -8.4, 7)
end
-- ---------- The Wick: the inn. Biggest building on the market, lit downstairs, a carriage arch, hanging sign ----------
do
  local b = bld("Inn", 37, 33, 2, 31, { w = 20, d = 15, h = 20, col = plC, mat = M.Plaster, lower = { 3, stB }, band = 10.4, bandCol = woodDark,
    roof = { rise = 7.5, col = tile } })
  for _, x in { -9.7, -3.2, 3.2, 9.7 } do P(b.m, "Timber", V(0.6, 20, 0.3), b.face("F") * CF(x, 10, -0.1), woodDark, M.Wood) end
  b.door("F", -6.4, 3.6, 7.4, C(96, 34, 34))
  wins(b, "F", { { 0, 5.6, 1 }, { 6.5, 5.6, 1 } }, 4.6, 4.6, { curtain = C(150, 60, 50), frame = woodDark })
  wins(b, "F", { { -6.4, 15, 2 }, { 0, 15, 0 }, { 6.5, 15, 1 } }, 3.6, 4.4, { frame = woodDark, box = { C(196, 70, 80), C(230, 190, 90) } })
  wins(b, "L", { { 0, 5.6, 1 }, { 0, 15, 2 } }, 3.4, 4.4, { frame = woodDark })
  b.chim(-7, 0, 7, 2); b.chim(7, 2, 6, 1)
  local arm = P(b.m, "SignArm", V(0.3, 0.3, 4), b.face("F") * CF(-10.6, 13, -2), iron, M.Metal)
  local hs = P(b.m, "HangSign", V(3.4, 3.0, 0.25), b.face("F") * CF(-10.6, 11, -3.2) * A(0, rad(90), 0), C(40, 34, 30), M.Wood); hs:SetAttribute("Sway", 2)
  for _, f in { Enum.NormalId.Front, Enum.NormalId.Back } do label(gui(hs, f, 50), "THE WICK", 0.5, 0.5, 0.9, 0.5, C(236, 200, 110), Enum.Font.Antique) end
  wing("Inn_Stable", b, 4, 13.5, 180, { w = 12, d = 9, h = 8, col = stB, mat = M.Cobblestone, roof = { rise = 4, col = tile } })
  lampFor("Inn", b, -11.5, 7.5)
end
-- ---------- 3: the widow. One storey and an attic, deep roof, a porch seat, everything kept ----------
do
  local b = bld("H3_Widow", -35, 66, -13, 64, { w = 13, d = 11, h = 9.5, col = plC, mat = M.Plaster, lower = { 2.4, stA }, roof = { rise = 7.5, col = thatch, mat = M.Fabric, over = 1.3 } })
  b.door("F", 0, 3.0, 6.6, C(120, 60, 90))
  wins(b, "F", { { -4.2, 5.2, 1 }, { 4.2, 5.2, 0 } }, 3.0, 3.6, { curtain = C(226, 220, 204), shut = C(120, 60, 90), box = { C(214, 120, 160), C(236, 232, 222), C(196, 70, 80) } })
  dormer(b, 0, 2, plC, thatch)
  P(b.m, "PorchRoof", V(5.4, 0.3, 3.4), b.face("F") * CF(0, 8.4, -1.6) * A(rad(-16), 0, 0), thatch, M.Fabric)
  for _, e in { -2.4, 2.4 } do P(b.m, "PorchPost", V(0.35, 7.6, 0.35), b.face("F") * CF(e, 4.2, -3.0), cream, M.Wood) end
  b.chim(4.5, 0, 5, 1, stB)
  lampFor(3, b, 4.6, 14)
end
-- ---------- 4: the carpenter. Brick house, open-fronted workshop built along one side ----------
do
  local b = bld("H4_Carpenter", 13, 68, -14, 66, { w = 13, d = 12, h = 16.5, col = brickB, band = 8.6, roof = { kind = "front", rise = 6.5, col = slateB } })
  b.door("F", 3.4, 3.2, 6.8, C(86, 70, 30))
  wins(b, "F", { { -2.8, 5.4, 1 }, { -2.8, 13, 0 }, { 3.2, 13, 2 } }, 3.6, 4.2, { curtain = C(170, 120, 60) })
  b.chim(0, 4, 6, 1)
  local w2 = wing("H4_Workshop", b, -11.5, -1, 0, { w = 10, d = 11, h = 8, col = C(110, 84, 60), mat = M.WoodPlanks, roof = { kind = "lean", rise = 3, col = slateB } })
  P(w2.m, "OpenFront", V(7.6, 6.4, 0.3), w2.face("F") * CF(0, 3.6, 0.2), C(24, 20, 18), M.SmoothPlastic)
  sign(w2, "F", 0, 7.4, 8, "J. ALDER  JOINER", C(110, 84, 60), C(236, 228, 208))
  lampFor(4, b, 7.6, 13)
end
-- ---------- 5: the family at dinner. The biggest house: bay window, dormer, two chimneys. Hollow: the dining room is inside ----------
do
  local b = bld("H5_Family", -47, 106, -16, 108, { w = 20, d = 15, h = 18.5, col = brickB, band = 9.6,
    hollow = { holes = { { -7.7, -4.3, 0.4, 8.2 }, { 0.6, 6.6, 3.4, 8.4 } }, upper = 9.4 }, roof = { rise = 7, col = slate } })
  b.door("F", -6, 3.4, 7.4, C(96, 34, 34))
  b.win("F", 3.6, 5.9, 6.0, 5.0, 3)                                   -- the dining room window: clear glass, you see the family and they could see their lamp
  wins(b, "F", { { -6, 14, 1 }, { 0, 14, 2 }, { 6, 14, 1 } }, 3.6, 4.4, { curtain = C(170, 120, 60) })
  wins(b, "L", { { 2, 5.8, 1 }, { 2, 14, 0 } }, 3.4, 4.4); wins(b, "R", { { -2, 14, 2 } }, 3.4, 4.4)
  dormer(b, -4, 1, brickB, slate)
  b.chim(-8, 0, 6.5, 2); b.chim(8, 0, 6.5, 1)
  local w2 = wing("H5_Scullery", b, 3, 11.5, 180, { w = 10, d = 8, h = 8, col = brickB, roof = { kind = "lean", rise = 2.8, col = slate } })
  w2.win("F", 0, 5, 3, 3.4, 2)
  lampFor(5, b, 3.6, 14.5)
end
-- ---------- 7: the boy and his mum. Small brick house, patched roof. Hollow: the kitchen is inside, its window faces its own lamp ----------
do
  local b = bld("H7_Boy", -43, 132, -11, 133, { w = 13, d = 13, h = 16.5, col = brickA, band = 8.8,
    hollow = { holes = { { -4.9, -1.7, 0.4, 7.9 }, { 0.5, 5.1, 3.6, 8.4 } }, upper = 9.2 }, roof = { rise = 6, col = slateB } })
  b.door("F", -3.3, 3.2, 7.1, C(44, 78, 62))
  b.win("F", 2.8, 6.0, 4.6, 4.8, 3, { box = { C(196, 70, 80), C(230, 190, 90) } })     -- the kitchen window
  wins(b, "F", { { -3.2, 13, 0 }, { 2.8, 13, 2 } }, 3.4, 4.2, { curtain = C(84, 110, 96) })    -- his bedroom: dim
  wins(b, "R", { { 0, 13, 0 } }, 3, 4)
  for _, q in { { -2.5, 0.42 }, { 3.5, 0.7 } } do                                               -- roof patches in a different slate
    P(b.m, "RoofPatch", V(2.2, 0.12, 1.8), b.cf * CF(q[1], b.h + 6 * (1 - q[2]) + 0.72, -6.5 * q[2]) * A(-math.atan2(6, 6.5), 0, 0), C(96, 100, 112), M.Slate)
  end
  b.chim(4.6, 0, 6, 1)
  wing("H7_Outhouse", b, -4, 9.6, 180, { w = 5, d = 5, h = 6.4, col = brickA, roof = { kind = "lean", rise = 1.6, col = slateB } })
  local l = lampFor(7, b, 2.8, 17.5)                                   -- straight out from the kitchen window, at the lane's edge
  l:SetAttribute("Story", "ours")
end
-- ---------- 6: nobody now. Narrow grey house, one shutter hanging, a window boarded, its lamp already dark ----------
do
  local b = bld("H6_Empty", 17, 110, -16, 114, { w = 10, d = 12, h = 17.5, col = brickD, band = 9, roof = { kind = "front", rise = 6, col = C(60, 60, 64) } })
  b.door("F", -2.4, 3.0, 6.8, C(70, 66, 60))
  b.win("F", 2.2, 5.4, 3.2, 4.2, 0, { board = true })
  b.win("F", -2.2, 13.2, 3.0, 4.2, 0, { shut = C(84, 90, 86), hang = true })
  b.win("F", 2.4, 13.2, 3.0, 4.2, 0)
  b.chim(0, 3, 5, 1, C(90, 84, 80))
  lampFor(6, b, 4.2, 9, true)
end
-- ---------- 9: the new baby. Pale plaster, a painted upstairs window with a night light, a porch for the pram ----------
do
  local b = bld("H9_Baby", 23, 142, -7, 139, { w = 14, d = 12, h = 16.5, col = plB, mat = M.Plaster, lower = { 2.6, stA }, band = 8.8, roof = { rise = 6.5, col = slate } })
  b.door("F", 3.6, 3.2, 7, C(38, 52, 86))
  wins(b, "F", { { -3, 5.6, 1 } }, 4.2, 4.4, { curtain = C(160, 180, 200), shut = C(38, 52, 86) })
  b.win("F", -3, 13.2, 3.6, 4.2, 2, { pane = C(150, 130, 170), frame = C(236, 200, 110) })            -- the nursery: painted frame, soft night light
  b.win("F", 3.4, 13.2, 3.0, 4.2, 0)
  P(b.m, "PorchRoof", V(6, 0.3, 4), b.face("F") * CF(3.6, 8.6, -1.9) * A(rad(-14), 0, 0), slate, M.Slate)
  for _, e in { -2.7, 2.7 } do P(b.m, "PorchPost", V(0.35, 7.8, 0.35), b.face("F") * CF(3.6 + e, 4.3, -3.6), cream, M.Wood) end
  P(b.m, "PorchFloor", V(6.2, 0.6, 4.2), b.face("F") * CF(3.6, 0.5, -2.0), wood, M.WoodPlanks)
  b.chim(-5, 0, 5.5, 1)
  lampFor(9, b, -4.5, 16)
end
-- ---------- 8: the schoolteacher. Tall and thin with a dormer, books in the lit window ----------
do
  local b = bld("H8_Teacher", -15, 163, 8, 158, { w = 10, d = 11, h = 19, col = brickC, band = 10, roof = { rise = 6.5, col = slate } })
  b.door("F", -2.4, 3.0, 7, C(28, 30, 34))
  b.win("F", 2.2, 5.6, 3.4, 4.4, 1, { curtain = C(96, 34, 34) })
  wins(b, "F", { { -2.3, 14.4, 0 }, { 2.3, 14.4, 1 } }, 3.0, 4.6)
  dormer(b, 0, 2, brickC, slate)
  b.chim(3.6, 0, 6, 1)
  lampFor(8, b, -5.5, 9)
end
-- ---------- 10: the farrier. A low stone forge open to its yard with the fire still in, a stable at right angles ----------
do
  local b = bld("H10_Forge", 71, 201, 43, 194, { w = 18, d = 13, h = 11, col = stB, mat = M.Cobblestone, roof = { rise = 6, col = slateB } })
  P(b.m, "ForgeMouth", V(7, 7.4, 0.4), b.face("F") * CF(-4, 4.1, 0.25), C(22, 18, 16), M.SmoothPlastic)
  local glow = P(b.m, "ForgeGlow", V(2.6, 1.6, 0.3), b.face("F") * CF(-4, 2.2, 0.5), C(255, 110, 40), M.Neon); glow.CastShadow = false
  light(glow, C(255, 120, 50), 0.9, 16).Name = "ForgeLight"
  b.door("F", 5.2, 3.2, 6.8, C(70, 50, 34))
  wins(b, "F", { { 1.4, 5.4, 2 } }, 2.6, 3.4)
  b.chim(-4, 2, 9, 1, stA)
  wing("H10_Stable", b, 16.2, -2, 0, { w = 14, d = 9, h = 8.5, col = C(104, 80, 58), mat = M.WoodPlanks, roof = { rise = 4, col = slateB } })
  lampFor(10, b, 9.5, 10)
end
-- ---------- the lamplighter's works: the tallest building in town, on the hilltop. Hollow: the wall of switches is inside ----------
do
  local b = bld("Works", 46, 246, 42, 222, { w = 26, d = 18, h = 24, col = C(104, 64, 52), band = 12,
    hollow = { holes = { { -3.0, 3.0, 0.4, 10.6 }, { 6.5, 11, 4, 9.5 } } }, roof = { rise = 5, col = slate } })
  b.door("F", 0, 6.0, 10.2, C(46, 60, 56), { open = true })
  P(b.m, "DoorLeaf", V(3.0, 9.8, 0.4), b.face("F") * CF(-4.6, 5.4, -0.5) * A(0, rad(10), 0), C(46, 60, 56), M.WoodPlanks)   -- slid open
  b.win("F", 8.75, 6.75, 4.5, 5.5, 3, { frame = iron })                 -- Pike's window, onto his own lamp
  local pl = P(b.m, "Plate", V(6.4, 1.3, 0.15), b.face("F") * CF(0, 12.6, -0.5), C(34, 34, 38), M.Metal)
  label(gui(pl, Enum.NormalId.Front, 60), "LAMPLIGHTER", 0.5, 0.5, 0.92, 0.78, C(214, 178, 96), Enum.Font.Antique)
  wins(b, "F", { { -8.5, 17.5, 0 }, { 0, 18.5, 2 }, { 8.5, 17.5, 0 } }, 3.4, 4.6, { frame = iron })
  wins(b, "L", { { 0, 17, 0 } }, 3.4, 4.6, { frame = iron }); wins(b, "R", { { 0, 17, 0 } }, 3.4, 4.6, { frame = iron })
  b.chim(-9, 3, 7, 2)
  local c = wing("Works_PikeCottage", b, -18.5, -2, 0, { w = 11, d = 11, h = 9.5, col = plD, mat = M.Plaster, lower = { 2.4, stB }, roof = { rise = 5.5, col = slateB } })
  c.door("F", -2.6, 3.0, 6.6, C(70, 50, 34)); c.win("F", 2.4, 5.2, 3.2, 3.8, 2); c.chim(3, 0, 5, 1)
  P(c.m, "NoNumber", V(1.3, 1.0, 0.12), c.face("F") * CF(-0.4, 6.4, -0.1), C(236, 228, 208), M.SmoothPlastic)       -- a blank plaque: no name, no number
  wing("Works_OilStore", b, 17.5, 3, 0, { w = 9, d = 10, h = 7.5, col = C(96, 60, 50), roof = { kind = "lean", rise = 2.6, col = slate } })
  lampFor("Pike", b, 8.75, 11)                                          -- right outside his window
end
-- ---------- the school: long and low, big windows, a bell cote ----------
do
  local b = bld("School", 84, 114, 84, 134, { w = 20, d = 12, h = 12, col = brickA, lower = { 3, stA }, roof = { rise = 7, col = slate } })
  b.door("F", -7, 3.4, 7, C(44, 78, 62))
  wins(b, "F", { { -1.5, 6.6, 0 }, { 3.5, 6.6, 0 }, { 8.2, 6.6, 0 } }, 3.4, 6)
  P(b.m, "BellCote", V(2.4, 4, 2.4), b.cf * CF(-7, 20.6, 0), brickA, M.Brick)
  P(b.m, "BellCap", V(3.2, 0.5, 3.2), b.cf * CF(-7, 22.8, 0), slate, M.Slate)
  ball(b.m, "Bell", 1.3, b.cf * CF(-7, 20.4, -1.3), brass, M.Metal)
  sign(b, "F", 3.4, 10.6, 9, "WICKHAM SCHOOL", C(28, 40, 70), C(236, 232, 220), F)
  lampFor("School", b, -11, 9)
end
-- ---------- the chapel: stone nave, a square tower with a short spire at the road end ----------
do
  local b = bld("Chapel", 126, 160, 104, 146, { w = 14, d = 26, h = 16, col = stA, mat = M.Cobblestone, roof = { kind = "front", rise = 9, col = slate } })
  wins(b, "L", { { -8, 8, 2 }, { 0, 8, 2 }, { 8, 8, 2 } }, 2.6, 8, { pane = C(120, 110, 170) })
  wins(b, "R", { { -8, 8, 2 }, { 0, 8, 0 }, { 8, 8, 2 } }, 2.6, 8, { pane = C(170, 110, 70) })
  local t = wing("Chapel_Tower", b, 0, -17, 0, { w = 10, d = 10, h = 32, col = stB, mat = M.Cobblestone, band = 22, roof = { kind = "front", rise = 12, col = slate, over = 0.2 } })
  t.door("F", 0, 4, 8.4, woodDark)
  t.win("F", 0, 26, 2.6, 5, 1); t.win("L", 0, 26, 2.6, 5, 0); t.win("R", 0, 26, 2.6, 5, 0)
  lampFor("Chapel", t, 7.5, 8)
end
-- ---------- the mill on the stream, downstream of the bridge ----------
do
  local b = bld("Mill", 126, -58, 106, -56, { w = 17, d = 13, h = 19, col = stA, mat = M.Cobblestone, band = 10, roof = { rise = 7, col = tile } })
  b.door("F", 4, 3.6, 7, C(70, 50, 34))
  wins(b, "F", { { -3.5, 5.6, 2 }, { -3.5, 14, 1 }, { 3.6, 14, 0 } }, 3.2, 4.2)
  sign(b, "F", 0, 10.4, 8, "QUAY MILL", C(54, 70, 64), C(232, 214, 160))
  b.chim(6, 0, 5, 1, stB)
  lampFor("Mill", b, -9, 8)
end
-- ---------- Ash Alley: back buildings, each a different use ----------
do
  local s1 = bld("Alley_CoalStore", -58, 48, -50, 50, { w = 7, d = 6, h = 6, col = C(70, 60, 56), roof = { kind = "lean", rise = 2, col = slateB } })
  s1.door("F", 0, 2.6, 5, C(40, 36, 34))
  local s2 = bld("Alley_Privy", -70, 86, -64, 86, { w = 4.4, d = 4.6, h = 7, col = C(110, 84, 60), mat = M.WoodPlanks, roof = { kind = "lean", rise = 1.4, col = slateB } })
  s2.door("F", 0, 2.4, 5.6, C(84, 110, 96))
  local s3 = bld("Alley_HenHouse", -74, 116, -66, 116, { w = 8, d = 5, h = 4.6, col = C(126, 100, 70), mat = M.WoodPlanks, roof = { rise = 2.4, col = C(120, 64, 48) } })
  local s4 = bld("Alley_WashHouse", -66, 144, -58, 140, { w = 9, d = 8, h = 8, col = brickC, roof = { rise = 3.6, col = slateB } })
  s4.door("F", -2, 2.8, 6, C(60, 90, 110)); s4.win("F", 2.4, 5, 2.4, 3, 2); s4.chim(3, 0, 5, 1)
end
-- ---------- beyond the town: the farm over the bridge, the orchard keeper on the east slope ----------
do
  local b = bld("Farmhouse", -48, -96, -8, -92, { w = 19, d = 12, h = 10.5, col = stA, mat = M.Cobblestone, roof = { rise = 7, col = thatch, mat = M.Fabric, over = 1.3 } })
  b.door("F", -2, 3.2, 6.8, C(60, 90, 60)); wins(b, "F", { { -7, 5.4, 1 }, { 4.6, 5.4, 2 } }, 3.4, 3.6, { shut = C(60, 90, 60) }); b.chim(-7.5, 0, 5, 1, stB); b.chim(7.5, 0, 5, 1, stB)
  dormer(b, 3, 0, plC, thatch)
  local barn = bld("Barn", -78, -128, -50, -116, { w = 24, d = 16, h = 14, col = C(120, 52, 44), mat = M.WoodPlanks, lower = { 3, stB }, roof = { rise = 9, col = slateB } })
  P(barn.m, "BarnDoorDark", V(9, 10, 0.3), barn.face("F") * CF(0, 5.2, 0.1), C(24, 20, 18), M.SmoothPlastic)
  for _, e in { -1, 1 } do P(barn.m, "BarnDoor", V(4.6, 10, 0.3), barn.face("F") * CF(e * 6.9, 5.2, -0.3), C(104, 44, 38), M.WoodPlanks); P(barn.m, "BarnBrace", V(0.4, 10.6, 0.1), barn.face("F") * CF(e * 6.9, 5.2, -0.5) * A(0, 0, rad(e * 24)), cream, M.Wood) end
  P(barn.m, "HayDoor", V(3, 3, 0.2), barn.face("F") * CF(0, 12.4, -0.15), C(24, 20, 18), M.SmoothPlastic)
  wing("Farm_Byre", barn, 17, 2, 0, { w = 10, d = 10, h = 7, col = stB, mat = M.Cobblestone, roof = { kind = "lean", rise = 2.6, col = slateB } })
  lampFor("Farm", b, 11, 9)
  local k = bld("Orchard_Keeper", 92, 62, 60, 50, { w = 12, d = 10, h = 9, col = plD, mat = M.Plaster, lower = { 2.4, stA }, roof = { rise = 6, col = tile } })
  k.door("F", -2.6, 3, 6.4, C(96, 34, 34)); k.win("F", 2.6, 5, 3, 3.4, 1); k.chim(4, 0, 5, 1)
  wing("Orchard_Press", k, 10.5, 1, 0, { w = 8, d = 8, h = 6.5, col = C(110, 84, 60), mat = M.WoodPlanks, roof = { kind = "lean", rise = 2.2, col = tile } })
end
-- ---------- zaiyh 2026-12-24: "there isn't enough buildings ... empty". The lanes are filled in: more homes and trades, each its own ----------
do
  -- the cobbler, where the market narrows into the lane (west): a narrow shop, boot sign, living over it
  local b = bld("Cobbler", -31, 46, -5, 46, { w = 11, d = 11, h = 16, col = plD, mat = M.Plaster, lower = { 7.6, brickD, M.Brick }, band = 8.4, roof = { kind = "front", rise = 6, col = tile } })
  bay(b, 2.2, 5, 4.6, 5, 1, brickD); b.door("F", -3.4, 2.8, 6.8, C(120, 70, 40)); sign(b, "F", 0, 9.6, 9, "T. PELL  BOOTS", C(60, 40, 30), C(236, 214, 160))
  wins(b, "F", { { 0, 13, 1 } }, 3.4, 3.8, { curtain = C(170, 120, 60) }); wins(b, "R", { { 0, 13, 2 }, { 0, 5, 1 } }, 3, 3.8); wins(b, "B", { { 0, 13, 0 }, { 2, 5, 1 } }, 3, 3.8)
  b.chim(-3.5, 3, 5, 1); lampFor("Cobbler", b, -7, 7)
end
do
  -- the midwife: low, wide, whitewashed, lantern always by the door, herb garden
  local b = bld("Midwife", -43, 86, -14, 86, { w = 12, d = 10, h = 9, col = C(232, 230, 222), mat = M.Plaster, lower = { 2.2, stB }, roof = { rise = 6, col = slateB, over = 1 } })
  b.door("F", 3, 3, 6.6, C(40, 90, 96)); wins(b, "F", { { -2.6, 5, 1 } }, 4, 3.6, { curtain = C(236, 232, 222), shut = C(40, 90, 96) }); dormer(b, -2, 1, C(232, 230, 222), slateB)
  wins(b, "B", { { 0, 5, 2 } }, 3, 3.4); wins(b, "R", { { 0, 5, 0 } }, 3, 3.4); b.chim(-4, 0, 5, 1, stB); lampFor("Midwife", b, 7, 12)
end
do
  -- Weavers' Row: three joined cottages stepping up the slope, three doors, three ways of keeping a house
  local cols = { brickA, plB, brickC }; local doors = { C(150, 60, 50), C(60, 90, 60), C(40, 52, 86) }
  for k = 0, 2 do
    local b = bld("Weavers_" .. (k + 1), 23 + k * 0.6, 82 + k * 8.2, -6, 82 + k * 8.2, { w = 8.2, d = 10 + k, h = 14.5 + k * 1.1, col = cols[k + 1], mat = k == 1 and M.Plaster or M.Brick, band = 8, roof = { rise = 4.6 + k * 0.5, col = k == 1 and tile or slate } })
    b.door("F", k == 1 and 2 or -2, 2.6, 6.4, doors[k + 1]); wins(b, "F", { { k == 1 and -1.8 or 1.8, 5, k == 2 and 2 or 1 }, { 0, 11.6, k == 0 and 2 or (k == 1 and 0 or 1) } }, 2.8, 3.6, k == 0 and { curtain = C(196, 70, 80) } or (k == 2 and { shut = doors[3] } or nil))
    wins(b, "B", { { 0, 11.6, k % 2 }, { 0, 5, 1 } }, 2.6, 3.4); b.chim(k == 1 and -2 or 2, 0, 4.5 + k * 0.5, 1)
    if k == 0 then wins(b, "R", { { 0, 11.6, 0 } }, 2.6, 3.4) end
    if k == 2 then wins(b, "L", { { 0, 12, 1 }, { 0, 5, 0 } }, 2.6, 3.4); lampFor("Weavers", b, 6.5, 12) end
  end
end
do
  -- Chapel Row, south side: the tailor (double-fronted, mannequin window) and the chandler (candles; tallow shed behind)
  local b = bld("Tailor", 41, 109, 41, 126, { w = 13, d = 11, h = 16.5, col = brickB, band = 8.6, roof = { rise = 6, col = slate } })
  bay(b, -3.6, 4.4, 4.6, 5, 1, brickB); bay(b, 3.6, 4.4, 4.6, 5, 2, brickB); b.door("F", 0, 2.6, 6.8, C(70, 40, 80)); sign(b, "F", 0, 9.8, 10, "M. FENN  TAILOR", C(70, 40, 80), C(236, 228, 208))
  wins(b, "F", { { -3.4, 13.2, 0 }, { 3.4, 13.2, 1 } }, 3.2, 3.8); wins(b, "B", { { -3, 13.2, 1 }, { 3, 5.2, 2 } }, 3, 3.6); wins(b, "L", { { 0, 13.2, 2 } }, 3, 3.6); wins(b, "R", { { 0, 5.2, 0 } }, 3, 3.6); b.chim(4.6, 0, 5.5, 2)
  local c = bld("Chandler", 59, 111, 60, 128, { w = 10, d = 12, h = 10, col = stA, mat = M.Cobblestone, roof = { kind = "front", rise = 6.5, col = slateB } })
  c.door("F", -2.4, 2.8, 6.4, C(150, 120, 50)); wins(c, "F", { { 2, 5, 1 }, { 0, 12.4, 2 } }, 3.2, 3.4); sign(c, "F", 0, 8.8, 8, "CANDLES", C(60, 56, 40), C(240, 220, 150)); wins(c, "R", { { 0, 5, 1 } }, 3, 3.4); wins(c, "L", { { 0, 5, 0 } }, 3, 3.4); c.chim(0, 3, 6, 1, stB)
  wing("Chandler_TallowShed", c, 0, 10, 180, { w = 8, d = 7, h = 6.4, col = C(104, 84, 64), mat = M.WoodPlanks, roof = { kind = "lean", rise = 2, col = slateB } })
  lampFor("ChapelRow", b, 9.2, 9)
end
do
  -- Chapel Row, north side: the doctor (tall, formal, railings) and the sexton's cottage by the churchyard
  local b = bld("Doctor", 48, 143, 49, 128, { w = 12, d = 11, h = 19, col = C(206, 198, 180), mat = M.Plaster, lower = { 3, stA }, band = 10, roof = { rise = 5.5, col = slate } })
  b.door("F", 0, 3, 7.2, C(24, 40, 30)); wins(b, "F", { { -4, 5.8, 1 }, { 4, 5.8, 0 }, { -4, 14.6, 2 }, { 0, 14.6, 1 }, { 4, 14.6, 0 } }, 2.6, 4.4)
  local pl = P(b.m, "BrassPlate", V(1.4, 0.9, 0.1), b.face("F") * CF(2.4, 5, -0.15), brass, M.Metal); label(gui(pl, Enum.NormalId.Front, 90), "Dr HALE", 0.5, 0.5, 0.9, 0.7, C(30, 30, 34), F)
  wins(b, "B", { { -3, 14.6, 1 }, { 3, 5.8, 1 } }, 2.6, 4); wins(b, "L", { { 0, 14.6, 0 } }, 2.6, 4); wins(b, "R", { { 0, 5.8, 2 }, { 0, 14.6, 0 } }, 2.6, 4); b.chim(-4.6, 0, 6, 2); b.chim(4.6, 0, 6, 2)
  local c = bld("Sexton", 72, 150, 74, 134, { w = 11, d = 9, h = 8.6, col = stB, mat = M.Cobblestone, roof = { rise = 6, col = thatch, mat = M.Fabric, over = 1.2 } })
  c.door("F", -2.6, 2.8, 6.2, C(58, 40, 28)); wins(c, "F", { { 2.4, 4.8, 1 } }, 3.2, 3.2); wins(c, "B", { { 0, 4.8, 0 } }, 3, 3.2); wins(c, "R", { { 0, 4.8, 2 } }, 2.6, 3.2); c.chim(4, 0, 4.6, 1, stA)
  lampFor("Doctor", b, -8.4, 8)
end
do
  -- the upper lane: the washerwoman (west, long low house), the clockmender (east, tall thin, big dial), the woodcutter's at the wood's edge
  local b = bld("Washerwoman", 2, 188, 28, 184, { w = 14, d = 10, h = 9, col = brickA, lower = { 2.4, stB }, roof = { rise = 5.5, col = tile } })
  b.door("F", -4, 2.8, 6.4, C(60, 110, 150)); wins(b, "F", { { 0.6, 5, 1 }, { 4.8, 5, 2 } }, 3, 3.4); wins(b, "B", { { -3, 5, 1 }, { 3, 5, 0 } }, 3, 3.4); wins(b, "L", { { 0, 5, 0 } }, 3, 3.4); b.chim(5, 0, 5, 1); b.chim(-5, 0, 5, 1)
  lampFor("Washerwoman", b, 8.5, 11)
  local c = bld("Clockmender", 45, 167, 20, 171, { w = 9, d = 10, h = 20, col = C(150, 132, 120), mat = M.Brick, band = 9.4, roof = { kind = "front", rise = 6, col = slateB } })
  c.door("F", -2, 2.6, 6.8, C(28, 40, 70)); wins(c, "F", { { 2, 5.4, 1 }, { 0, 12.6, 2 } }, 2.8, 3.8)
  local dial = cyl(c.m, "ClockDial", 3.6, 0.3, c.face("F") * CF(0, 18.4, -0.2) * A(rad(90), 0, 0), C(240, 232, 208), M.SmoothPlastic)
  local dl = light(dial, C(255, 220, 160), 0.5, 8); dl.Name = "DialLight"
  P(c.m, "HandHour", V(0.2, 1.1, 0.1), c.face("F") * CF(0.3, 18.7, -0.4) * A(0, 0, rad(-30)), C(20, 20, 24), M.Metal); P(c.m, "HandMin", V(0.14, 1.6, 0.1), c.face("F") * CF(-0.1, 19.1, -0.4) * A(0, 0, rad(8)), C(20, 20, 24), M.Metal)
  wins(c, "L", { { 0, 12.6, 1 }, { 0, 5.4, 0 } }, 2.6, 3.6); wins(c, "R", { { 0, 12.6, 0 } }, 2.6, 3.6); wins(c, "B", { { 0, 5.4, 1 } }, 2.6, 3.6); c.chim(0, 3.4, 5, 1)
  lampFor("Clockmender", c, 6.5, 11)
  local d = bld("Bellringer", 12, 214, 38, 212, { w = 10, d = 9, h = 14, col = plA, mat = M.Plaster, lower = { 6.6, stA }, roof = { rise = 5, col = slate } })
  d.door("F", 2.4, 2.6, 6.2, C(96, 34, 34)); wins(d, "F", { { -2, 4.8, 1 }, { -2, 10.8, 0 }, { 2.4, 10.8, 2 } }, 2.6, 3.2); wins(d, "B", { { 0, 10.8, 1 } }, 2.6, 3.2); wins(d, "L", { { 0, 4.8, 2 } }, 2.6, 3.2); d.chim(-3, 0, 5, 1)
  local w2 = bld("Woodcutter", -86, 130, -64, 128, { w = 12, d = 9, h = 8, col = C(104, 80, 58), mat = M.WoodPlanks, lower = { 2, stB }, roof = { rise = 6, col = C(84, 70, 52), mat = M.WoodPlanks, over = 1.2 } })
  w2.door("F", -3, 2.8, 6, C(60, 80, 50)); wins(w2, "F", { { 2.4, 4.6, 1 } }, 3.2, 3); wins(w2, "R", { { 0, 4.6, 2 } }, 2.6, 3); w2.chim(4, 0, 5, 1, stA)
end
do
  -- over the bridge: the toll house (hexagon-ended in spirit: a small square tower by the road), and the miller's cottage on the mill road
  local b = bld("TollHouse", -15, -52, 0, -52, { w = 9, d = 9, h = 13, col = stA, mat = M.Cobblestone, band = 7, roof = { rise = 5, col = slate, over = 1 } })
  b.door("F", -2, 2.6, 6.4, C(40, 60, 90)); wins(b, "F", { { 2, 4.8, 1 }, { 0, 10.4, 2 } }, 2.6, 3.2); wins(b, "L", { { 0, 4.8, 1 } }, 2.6, 3.2); wins(b, "R", { { 0, 10.4, 0 } }, 2.6, 3.2)
  local tb = P(b.m, "TollBoard", V(3.4, 2.4, 0.15), b.face("F") * CF(2, 8.4, -0.15), C(236, 228, 208), M.Wood); label(gui(tb, Enum.NormalId.Front, 50), "TOLL  CART 2d  HORSE 1d", 0.5, 0.5, 0.9, 0.8, C(30, 30, 34), F)
  b.chim(-2.6, 2, 4.6, 1, stB); lampFor("Toll", b, 5.5, 6)
  local c = bld("MillerCottage", 90, -51, 90, -64, { w = 13, d = 9, h = 8.6, col = plC, mat = M.Plaster, lower = { 2.2, stA }, roof = { rise = 5.5, col = tile } })
  c.door("F", 3.4, 2.8, 6.2, C(54, 70, 64)); wins(c, "F", { { -2.6, 4.8, 1 } }, 3.6, 3.2, { shut = C(54, 70, 64) }); dormer(c, -2, 2, plC, tile); wins(c, "L", { { 0, 4.8, 1 } }, 2.6, 3.2); wins(c, "B", { { 0, 4.8, 0 } }, 2.6, 3.2); c.chim(-5, 0, 4.6, 1)
end
-- ---------- the sides and backs: no house in Wickham has a blank wall. { face, lx, ly, lit, ww, hh } per building, by hand ----------
for name, list in {
  H1_Ferryman = { { "B", -3.5, 5, 0 }, { "B", 4, 5, 2 } },
  H2_Bakery = { { "B", -4.5, 14, 0 }, { "B", 4.5, 14, 0 }, { "B", -4.5, 5.4, 0 }, { "R", -3, 14, 0 }, { "R", 3, 5.4, 0 } },
  Store = { { "B", -3.5, 13.6, 1 }, { "B", 3.5, 13.6, 0 }, { "B", 3, 5.2, 2 }, { "L", 0, 13.6, 0 }, { "L", 0, 5.2, 1 } },
  Inn = { { "R", 0, 5.6, 1 }, { "R", 0, 15, 1 }, { "B", -6, 15, 2 }, { "B", 0, 15, 0 }, { "B", 6, 15, 1 } },
  H3_Widow = { { "L", 0, 5.2, 2 }, { "R", 0, 5.2, 0 }, { "B", -3.5, 5.2, 1 }, { "B", 3.5, 5.2, 0 } },
  H4_Carpenter = { { "R", 0, 5.4, 1 }, { "R", 0, 13, 0 }, { "B", -3, 5.4, 2 }, { "B", 3, 13, 1 }, { "B", -3, 13, 0 } },
  H5_Family = { { "B", -6, 14, 1 }, { "B", 0, 14, 0 }, { "B", 6, 14, 2 }, { "B", -6, 5.8, 1 } },
  H7_Boy = { { "B", -3, 13, 0 }, { "B", 3, 13, 2 }, { "B", 3, 5.6, 1 }, { "L", 0, 13, 0 }, { "L", 1, 5.6, 1 }, { "R", -1, 5.6, 2 } },
  H6_Empty = { { "L", 0, 13.2, 0 }, { "L", 0, 5.4, 0 }, { "R", 0, 13.2, 0 }, { "B", -2, 13.2, 0 }, { "B", 2.2, 5.4, 0 } },
  H9_Baby = { { "L", 0, 5.6, 1 }, { "L", 0, 13.2, 0 }, { "R", 0, 13.2, 2 }, { "R", 0, 5.6, 0 }, { "B", -3, 5.6, 1 }, { "B", 3, 13.2, 2 }, { "B", -3, 13.2, 0 } },
  H8_Teacher = { { "L", 0, 14.4, 0 }, { "L", 0, 5.6, 1 }, { "R", 0, 14.4, 2 }, { "R", 0, 5.6, 0 }, { "B", -2, 14.4, 0 }, { "B", 2, 5.6, 1 } },
  H10_Forge = { { "B", -4, 5.4, 0 }, { "B", 4, 5.4, 2 }, { "L", 0, 5.4, 1 } },
  Works = { { "B", -8, 17, 0 }, { "B", 0, 17, 0 }, { "B", 8, 17, 0 } },
  School = { { "L", 0, 6.6, 0, 3.4, 6 }, { "R", 0, 6.6, 0, 3.4, 6 }, { "B", -6, 6.6, 0, 3.4, 6 }, { "B", 0, 6.6, 0, 3.4, 6 }, { "B", 6, 6.6, 0, 3.4, 6 } },
  Mill = { { "B", -4, 14, 0 }, { "B", 4, 5.6, 2 }, { "L", 0, 14, 1 }, { "L", 0, 5.6, 0 } },
  Farmhouse = { { "B", -5, 5.4, 1 }, { "B", 5, 5.4, 0 }, { "L", 0, 5.4, 2 } },
  Orchard_Keeper = { { "L", 0, 5, 2 }, { "B", 0, 5, 0 } },
  Works_PikeCottage = { { "L", 0, 5.2, 0 }, { "B", 0, 5.2, 0 } },
} do
  local b = B(name)
  for _, q in list do b.win(q[1], q[2], q[3], q[5] or 3.0, q[6] or 3.8, q[4], name == "H6_Empty" and q[1] == "B" and { board = true } or nil) end
end
-- wall lanterns: the only light Ash Alley has (wash house, coal store), and one at the inn's yard arch
for _, q in { { "Alley_WashHouse", "F", -4, 6.4 }, { "Alley_CoalStore", "F", 2.6, 5.2 }, { "Inn_Stable", "F", 0, 7 } } do
  local b = B(q[1])
  local c = b.face(q[2]) * CF(q[3], q[4], -0.6)
  P(b.m, "LanternArm", V(0.15, 0.15, 1.0), c * CF(0, 0.7, 0.2), iron, M.Metal)
  local body = P(b.m, "LanternBody", V(0.8, 1.1, 0.8), c, C(255, 204, 132), M.Neon); body.Transparency = 0.3; body.CastShadow = false
  P(b.m, "LanternCap", V(1.0, 0.2, 1.0), c * CF(0, 0.65, 0), iron, M.Metal).CastShadow = false
  local l = light(body, C(255, 184, 104), 1.2, 24, true); l.Name = "Light"
end
task.wait()
local n = #Blds:GetDescendants() + #root.Lamps:GetDescendants()
return "Wickham buildings: " .. #Blds:GetChildren() .. " buildings, " .. #root.Lamps:GetChildren() .. " lamps, " .. n .. " instances"
