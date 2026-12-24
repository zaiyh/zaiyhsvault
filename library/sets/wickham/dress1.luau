-- Wickham dressing, part 1: the bridge, the market place, and the lower lane (1 ferryman, bakery, store, inn,
-- 3 widow, 4 carpenter). Run: run_wick.py props+dress1. Every object answers "who uses this, and why is it here?".
local D = reset("Dress1")
local function lp(b, lx, lz) local x, z = toPlan((b.cf * CF(lx, 0, lz)).Position); return { x, z } end
local red, yel, pink, white, blue = C(196, 70, 80), C(230, 190, 90), C(214, 120, 160), C(236, 232, 222), C(120, 110, 190)

-- ===== the bridge (stream at z about -26 where the lane crosses) =====
do
  local br = G("Bridge", D)
  local y0 = gy(0, -6)
  local function bw(x, z, y) return W(x, z, y0 + y) end
  P(br, "Deck", V(16, 1.4, 32), CF(bw(0, -26, -0.6)), C(112, 108, 104), M.Cobblestone)
  for _, e in { -1, 1 } do
    P(br, "Parapet", V(1.4, 3.4, 34), CF(bw(e * 8.4, -26, 1.4)), C(132, 126, 116), M.Cobblestone)
    P(br, "ParapetCap", V(1.8, 0.4, 34.4), CF(bw(e * 8.4, -26, 3.3)), stoneDark, M.Slate)
    P(br, "Face", V(0.9, 6, 32), CF(bw(e * 7.7, -26, -4.2)), C(120, 114, 106), M.Cobblestone)
    for _, zz in { -43.6, -8.4 } do P(br, "Pier", V(2.6, 5, 2.6), CF(bw(e * 8.4, zz, 2.0)), C(120, 114, 106), M.Cobblestone); P(br, "PierCap", V(3, 0.5, 3), CF(bw(e * 8.4, zz, 4.7)), stoneDark, M.Slate) end
  end
  for _, zz in { -38, -14 } do P(br, "Abutment", V(16, 9, 4), CF(bw(0, zz, -5.6)), C(104, 100, 96), M.Cobblestone) end
  P(br, "ArchDark", V(14, 5, 20), CF(bw(0, -26, -4)), C(26, 26, 30), M.Slate)
  local pq = P(br, "DatePlaque", V(0.2, 1.2, 3), CF(bw(7.6, -26, 2.2)), C(150, 148, 140), M.Slate)
  label(gui(pq, Enum.NormalId.Left, 60), "WICKHAM BRIDGE", 0.5, 0.5, 0.9, 0.6, C(40, 40, 44), F)
end
-- ===== the market place =====
do
  local mk = G("Market", D)
  Pr.trough(mk, gp(10, -1, 20)); dirt(12, -2, 2.4, Enum.Material.Mud)                     -- the horse trough by the bridge, wet ground round it
  -- the town notice board, where everyone passes: the rule
  local nb = gp(-9.5, 1, 90)
  for _, e in { -2.2, 2.2 } do cyl(mk, "Post", 0.4, 6.4, nb * CF(e, 3.2, 0), woodDark, M.Wood) end
  local bd = P(mk, "NoticeBoard", V(5, 4.2, 0.3), nb * CF(0, 4.4, 0), woodDark, M.Wood)
  P(mk, "BoardRoof", V(5.8, 0.3, 1.4), nb * CF(0, 6.8, 0) * A(rad(-14), 0, 0), slate, M.Slate)
  local ng = gui(bd, Enum.NormalId.Front, 50)
  frame(ng, 0.5, 0.5, 0.94, 0.92, C(226, 214, 186))
  label(ng, "TOWN NOTICE", 0.5, 0.16, 0.8, 0.16, C(120, 30, 30), F)
  label(ng, "WHEN YOUR LIGHT GOES OUT", 0.5, 0.42, 0.86, 0.16, C(30, 30, 34), F)
  label(ng, "STAY HOME. SAY GOODBYE.", 0.5, 0.64, 0.86, 0.14, C(30, 30, 34), F)
  label(ng, "Do not touch the lamps.", 0.5, 0.84, 0.7, 0.1, C(90, 84, 76), Enum.Font.Gotham)
  -- two stalls shut for the night by the store, their trestles and empty crates stacked under
  for k, q in { { -13, 8, 80 }, { -15, 15, 96 } } do
    local m = plant("MarketStall", q[1], q[2], 1.15, 0.2, mk, q[3])
    Pr.crate(mk, gp(q[1] - 2.6, q[2] + 2 - k, 10 * k), 1.8); if k == 1 then Pr.crate(mk, gp(q[1] - 2.2, q[2] + 0.2, 40), 1.5) end
  end
  Pr.signpost(mk, gp(-8.5, 39, 0), { { "LAMP LANE", 78 }, { "QUAY MILL", -100 }, { "CHAPEL", 60 } })
  -- drain down the middle of the cobbles, a grate, weeds at the kerb stones of the bridge end
  for k = 0, 5 do P(mk, "Drain", V(1.0, 0.2, 5.6), gp(0.5, -3 + k * 6.2, 0) * CF(0, 0.02, 0), C(84, 82, 84), M.Slate) end
  P(mk, "Grate", V(1.6, 0.25, 1.2), gp(0.5, 36, 0), iron, M.DiamondPlate)
  for _, q in { { 8, -7 }, { -8, -7.5 }, { 7.6, -5 }, { -20, 37 }, { 18, 39 } } do Pr.tuft(mk, gp(q[1], q[2], q[1] * 20), 1.1) end
end
-- ===== 1: the ferryman =====
do
  local b, p = B("H1_Ferryman"), G("P1", D)
  Pr.nets(p, bl(b, 4, -15, 12)); Pr.boat(p, gp(-45, -13, 70), true)                          -- nets drying, the boat upturned for tarring
  Pr.bucket(p, gp(-42, -9, 0), C(30, 30, 34)); P(p, "TarBrush", V(0.2, 0.2, 1.6), gp(-42, -9, 30) * CF(0, 1.2, 0.2) * A(rad(30), 0, 0), wood, M.Wood)
  Pr.tool(p, bl(b, 6.6, -5.9, 0), "spade")
  for k = 0, 1 do P(p, "Oar", V(0.25, 7.5, 0.25), b.face("F") * CF(-6.2 + k * 0.6, 3.7, -0.5) * A(rad(-7), 0, rad(k * 5 - 2)), C(170, 140, 90), M.Wood); P(p, "OarBlade", V(0.9, 2, 0.12), b.face("F") * CF(-6.2 + k * 0.6, 7.6, -1.0) * A(rad(-7), 0, 0), C(170, 140, 90), M.Wood) end
  P(p, "Jetty", V(3.4, 0.35, 9), gp(-38, -19, 12) * CF(0, 0.6, 0), woodDark, M.WoodPlanks)
  for _, e in { -1.5, 1.5 } do for _, f in { -3.6, 3.6 } do cyl(p, "JettyPile", 0.6, 4, gp(-38, -19, 12) * CF(e, -0.8, f), woodDark, M.Wood) end end
  Pr.boat(p, CF(W(-37, -26.5, gy(0, -6) - 4.4)) * A(0, rad(78), 0), false)                   -- the ferry itself, tied up
  stoneWall(p, { lp(b, -8.5, -8), lp(b, -8.5, -16), lp(b, 1, -18) }, 2.2)
  dirtAt(bl(b, -3.5, -8.5), 2.2); skirt(b, 4, 1.0, p)
  plant("Bush", -41, 5, 1.6, 0.5, p); plant("Tree", -44, -2, 1.3, 0.8, p)
end
-- ===== 2: the bakery: shut since the baker died =====
do
  local b, p = B("H2_Bakery"), G("P2", D)
  local st = b.face("F") * CF(4.6, 0, -2.4)                                               -- the doorstep: flowers and candles people left
  for k = 1, 7 do
    cyl(p, "Stem", 0.12, 1.0, st * CF(-2.2 + k * 0.6, 0.9, (k % 2) * 0.4) * A(rad(72), 0, rad(k * 11)), C(60, 110, 60), M.Fabric)
    ball(p, "Flower", 0.5, st * CF(-2.2 + k * 0.6, 0.85, (k % 2) * 0.4 - 0.5), ({ white, pink, yel })[k % 3 + 1], M.Fabric)
  end
  for _, x in { -1.4, 1.7 } do
    cyl(p, "Candle", 0.35, 0.7, st * CF(x, 1.0, 0.9), C(236, 228, 208), M.SmoothPlastic)
    local fl = ball(p, "CandleFlame", 0.22, st * CF(x, 1.5, 0.9), C(255, 190, 100), M.Neon); fl.CastShadow = false; light(fl, C(255, 170, 90), 0.5, 7)
  end
  local card = P(p, "Card", V(0.9, 0.05, 0.7), st * CF(0.4, 0.86, 0.5) * A(0, rad(20), 0), white, M.SmoothPlastic)
  -- the yard behind (east): the delivery that never got taken in
  local yd = G("Yard", p)
  Pr.sacks(yd, bl(b, 3.5, 11.5, 10), 4); Pr.sacks(yd, bl(b, -1, 12.5, 80), 2)                -- flour left out, one split
  P(yd, "FlourSpill", V(2.4, 0.08, 1.8), bl(b, -1.5, 14.2, 30) * CF(0, 0.06, 0), C(240, 238, 230), M.Sand)
  Pr.cart(yd, bl(b, 6, 18, 160)); for k = 0, 2 do P(yd, "BreadTray", V(2.8, 0.25, 1.8), bl(b, 6, 18, 160) * CF(0, 2.4 + k * 0.32, 0.6), C(170, 130, 86), M.WoodPlanks) end
  Pr.churn(yd, bl(b, -5, 9.6, 0)); Pr.churn(yd, bl(b, -6.5, 9.9, 0)); Pr.crate(yd, bl(b, 8.5, 9.6, 8), 2)
  Pr.firewood(yd, bl(b, -9.5, 15, 90), 4, 6)                                                -- oven wood, untouched
  stoneWall(yd, { lp(b, 10.5, 8.5), lp(b, 10.5, 24), lp(b, -14, 24), lp(b, -18, 9) }, 5)
  Pr.barrel(yd, bl(b, -11.8, -6, 0)); Pr.tool(yd, bl(b, -9.6, -4.3, 180), "broom")
  skirt(b, 6, 1.3, p)                                                                       -- a week of weeds already
  for _, q in { { 4.6, -4.4 }, { 6.6, -1.4 }, { 2.4, -1.3 } } do Pr.tuft(p, bl(b, q[1], -8 + q[2], q[1] * 30), 0.9) end
end
-- ===== the general store =====
do
  local b, p = B("Store"), G("PStore", D)
  Pr.barrel(p, bl(b, -8.2, -8.2)); Pr.barrel(p, bl(b, -9.6, -10.2), C(120, 90, 60)); Pr.crate(p, bl(b, 8.2, -8, 6), 2.4); Pr.crate(p, bl(b, 8.2, -8, 30) * CF(0.2, 2.4, 0), 1.8)
  Pr.tool(p, bl(b, -1.6, -6.9, 0), "broom"); Pr.planter(p, bl(b, 3, -8.2), { red, yel, white }, 5)
  Pr.churn(p, bl(b, -6.8, -7.4)); Pr.bench(p, bl(b, 9.6, -13, 90))
  Pr.firewood(p, bl(b, 5, 7.4, 180), 3, 5); Pr.coal(p, bl(b, -4, 8.5, 0))
  railFence(p, { lp(b, 7.5, 6.5), lp(b, 12, 14), lp(b, -10, 16), lp(b, -7.5, 6.5) })
  skirt(b, 3, 0.9, p); dirtAt(bl(b, -4.4, -8.6), 2)
end
-- ===== The Wick inn =====
do
  local b, p = B("Inn"), G("PInn", D)
  Pr.bench(p, bl(b, 0, -9.2, 180)); Pr.bench(p, bl(b, 6.4, -9.2, 180)); Pr.barrel(p, bl(b, 3.2, -10.2)); cyl(p, "Tankard", 0.5, 0.6, bl(b, 3.2, -10.2) * CF(0.3, 3.3, 0.2), C(170, 176, 182), M.Metal)
  for _, e in { -11.6, -9.2 } do P(p, "HitchPost", V(0.5, 3.6, 0.5), bl(b, e, -13.5) * CF(0, 1.8, 0), woodDark, M.Wood) end
  P(p, "HitchRail", V(3, 0.4, 0.4), bl(b, -10.4, -13.5) * CF(0, 3.2, 0), woodDark, M.Wood)
  Pr.planter(p, bl(b, -3.2, -8.3), { red, pink }, 2.4); Pr.cart(p, bl(b, 14.5, 4, 20)); Pr.barrel(p, bl(b, 11, 9)); Pr.barrel(p, bl(b, 12.6, 10.6), C(120, 90, 60)); Pr.crate(p, bl(b, -8, 9.2, 15), 2)
  for k = 0, 3 do cyl(p, "KegOnSide", 1.8, 2.4, bl(b, -4 + (k % 2) * 2.0, 9 + math.floor(k / 2) * 0.01, 0) * CF(0, 0.9 + math.floor(k / 2) * 1.6, (k % 2) * 0) * A(0, 0, rad(90)), C(104, 76, 50), M.WoodPlanks) end
  stoneWall(p, { lp(b, 10.5, -6), lp(b, 20, -6), lp(b, 20, 14), lp(b, 10, 16) }, 3)
  skirt(b, 3, 0.8, p); dirtAt(bl(b, -6.4, -9.5), 2.4); dirtAt(bl(b, 15, 2), 4)
  plant("Tree", 52, 44, 1.5, 0.8, p)
end
-- ===== 3: the widow: everything kept =====
do
  local b, p = B("H3_Widow"), G("P3", D)
  picket(p, { lp(b, -9, -5.5), lp(b, -9, -14.5), lp(b, -2.4, -14.5) }, white, 2.8); picket(p, { lp(b, 2.4, -14.5), lp(b, 9, -14.5), lp(b, 9, -5.5) }, white, 2.8)
  P(p, "Gate", V(3.6, 2.6, 0.25), bl(b, 0, -14.5) * CF(0, 1.5, 0), white, M.Wood)             -- shut and latched
  stones(p, { lp(b, 0, -13.5), lp(b, 0, -6.5) })
  for _, e in { -1, 1 } do                                                                    -- beds either side of the path, edged, in colour order
    P(p, "Bed", V(4.6, 0.5, 6.6), bl(b, e * 5.2, -10) * CF(0, 0.15, 0), C(64, 46, 34), M.Ground)
    for r = 0, 2 do for q = 0, 4 do
      local c = bl(b, e * 5.2 + (r - 1) * 1.4, -12.6 + q * 1.3)
      cyl(p, "Stem", 0.12, 1.0 + r * 0.5, c * CF(0, 0.7 + r * 0.25, 0), C(60, 120, 64), M.Fabric); ball(p, "Bloom", 0.65, c * CF(0, 1.3 + r * 0.5, 0), ({ pink, white, blue })[r + 1], M.Fabric)
    end end
    P(p, "BedEdge", V(4.9, 0.4, 0.3), bl(b, e * 5.2, -13.4) * CF(0, 0.3, 0), C(150, 84, 56), M.Brick)
  end
  Pr.birdtable(p, bl(b, 7.6, -7.2)); P(p, "PorchChair", V(1.6, 0.25, 1.6), b.face("F") * CF(-1.6, 2.4, -2.0), wood, M.Wood); P(p, "PorchChairBack", V(1.6, 2.2, 0.25), b.face("F") * CF(-1.6, 3.5, -1.3), wood, M.Wood)
  for _, e in { -0.7, 0.7 } do for _, f in { -0.7, 0.7 } do P(p, "ChairLeg", V(0.2, 1.4, 0.2), b.face("F") * CF(-1.6 + e, 1.6, -2.0 + f), wood, M.Wood) end end
  P(p, "Shawl", V(1.5, 0.12, 1.0), b.face("F") * CF(-1.6, 3.9, -1.3) * A(rad(-70), 0, 0), C(120, 60, 90), M.Fabric)
  cyl(p, "WateringCan", 1.1, 1.2, bl(b, 2.6, -6.4) * CF(0, 0.6, 0), C(84, 130, 110), M.Metal)
  Pr.washline(p, bl(b, 0, 10, 0), 9, { { white, 1.6, 2.0 }, { C(60, 60, 66), 2.2, 3.0 }, { white, 1.6, 1.6 } }, 6.8)   -- one person's washing, a black dress
  Pr.firewood(p, bl(b, -7.4, 3, 90), 3, 4); hedge(p, { lp(b, -9.5, 6), lp(b, -9.5, 14), lp(b, 9.5, 14), lp(b, 9.5, 6) }, 0.9)
  plant("Tree", lp(b, 6, 11)[1], lp(b, 6, 11)[2], 1.0, 0.6, p)
end
-- ===== 4: the carpenter =====
do
  local b, p = B("H4_Carpenter"), G("P4", D)
  local ws = B("H4_Workshop")
  Pr.timber(p, bl(b, -12, -12.5, 10), 9); Pr.timber(p, bl(b, -19.5, -6, 84), 5); Pr.sawhorse(p, bl(b, -8, -9.4, 16)); Pr.sawhorse(p, bl(b, -5, -9.9, 12))
  P(p, "PlankOnHorses", V(6, 0.3, 1.0), bl(b, -6.5, -9.65, 14) * CF(0, 2.82, 0), C(190, 150, 100), M.WoodPlanks)
  P(p, "Saw", V(2.0, 0.6, 0.06), bl(b, -6.2, -9.6, 14) * CF(0.4, 3.3, 0) * A(0, 0, rad(-18)), C(170, 176, 182), M.Metal)
  for k = 0, 2 do P(p, "Shavings", V(2.6 - k * 0.6, 0.12, 2.2 - k * 0.4), bl(b, -6.6 + k * 0.3, -8.4, k * 30) * CF(0, 0.06 + k * 0.08, 0), C(226, 200, 150), M.Sand) end
  -- a chair half made, on the bench inside the open front; a finished gate leaning, waiting to be collected (its label)
  local ch = bl(ws, -1.5, -7.2, 20)
  P(p, "ChairSeat", V(1.7, 0.25, 1.7), ch * CF(0, 1.9, 0), C(190, 150, 100), M.Wood); for _, e in { -0.7, 0.7 } do P(p, "ChairLeg", V(0.22, 1.8, 0.22), ch * CF(e, 0.9, -0.7), C(190, 150, 100), M.Wood) end
  P(p, "ChairLegLoose", V(0.22, 1.8, 0.22), ch * CF(1.6, 0.14, 0.4) * A(0, rad(30), rad(90)), C(190, 150, 100), M.Wood)
  local ng = bl(ws, 4.2, -6.2, 0) * A(rad(-12), 0, 0)
  P(p, "NewGate", V(3.4, 2.8, 0.25), ng * CF(0, 1.5, 0), C(190, 150, 100), M.WoodPlanks); for _, e in { -1, 0, 1 } do P(p, "NewGateBar", V(0.3, 2.8, 0.3), ng * CF(e * 1.3, 1.5, -0.1), C(170, 130, 86), M.Wood) end
  local tg = P(p, "GateTag", V(0.9, 0.6, 0.05), ng * CF(0.9, 2.6, -0.3), white, M.SmoothPlastic); label(gui(tg, Enum.NormalId.Front, 80), "No. 7", 0.5, 0.5, 0.9, 0.8, C(30, 30, 34), F)   -- the boy's mended gate
  stoneWall(p, { lp(b, 9, -6), lp(b, 9, -17), lp(b, 2, -17.5) }, 2.4)
  Pr.barrel(p, bl(b, 7.8, -7)); Pr.firewood(p, bl(b, 7.4, 4, 270), 3, 5); Pr.washline(p, bl(b, 2, 12, 8), 10, { { C(84, 110, 150), 2.2, 3 }, { white, 2, 2.4 }, { C(150, 112, 70), 2.4, 3 }, { white, 1.6, 1.8 } })
  skirt(b, 3, 1, p); skirt(ws, 2, 1.2, p); dirtAt(bl(b, -8, -11), 4.5); dirtAt(bl(b, 3.4, -8), 2)
  plant("BigOak", lp(b, 4, 20)[1], lp(b, 4, 20)[2], 0.46, 1, p)
end
return "dress1: " .. #D:GetDescendants() .. " instances"
