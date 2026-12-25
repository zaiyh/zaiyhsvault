-- Wickham dressing, part 2: the Green and the upper lane (5 family, 7 the boy and his mum, 6 empty, 9 new baby,
-- 8 teacher). Run: run_wick.py props+dress2. Every object answers "who uses this, and why is it here?".
local D = reset("Dress2")
local function lp(b, lx, lz) local x, z = toPlan((b.cf * CF(lx, 0, lz)).Position); return { offRoad(x, z) } end
local function fa(b, f, lx, out, yaw) return g(b.face(f) * CF(lx, 0, -(out or 0.9)) * A(0, rad(yaw or 0), 0)) end
local red, yel, pink, white, blue = C(196, 70, 80), C(230, 190, 90), C(214, 120, 160), C(236, 232, 222), C(120, 110, 190)
local function bottles(p, c, n) for k = 0, n - 1 do cyl(p, "MilkBottle", 0.4, 0.9, c * CF(k * 0.5, 0.45, 0), C(240, 240, 236), M.SmoothPlastic) end end
local function chalk(p, c)   -- hopscotch chalked on the cobbles
  for k = 0, 6 do
    local two = (k == 2 or k == 4)
    for _, e in (two and { -0.8, 0.8 } or { 0 }) do
      local q = P(p, "Chalk", V(1.5, 0.04, 1.5), c * CF(e, 0.05, k * 1.6), C(240, 238, 228), M.SmoothPlastic); q.Transparency = 0.45; q.CanCollide = false; q.CastShadow = false
    end
  end
end

-- ===== the Green: the well, the old oak with its seat, where the lane forks to the chapel =====
do
  local p = G("Green", D)
  local wc = gp(98, 139, 20)   -- v5: the green is the open ground before the chapel, at the end of Chapel Row
  cyl(p, "WellWall", 6, 3, wc * CF(0, 1.3, 0), C(128, 124, 114), M.Cobblestone); cyl(p, "WellRim", 6.6, 0.4, wc * CF(0, 2.9, 0), stoneDark, M.Slate)
  cyl(p, "WellDark", 4.6, 0.2, wc * CF(0, 2.86, 0), C(16, 18, 24), M.SmoothPlastic)
  for _, e in { -2.9, 2.9 } do P(p, "WellPost", V(0.5, 7, 0.5), wc * CF(e, 5.6, 0), woodDark, M.Wood) end
  cyl(p, "WellRoller", 0.6, 5.8, wc * CF(0, 7.6, 0) * A(0, 0, rad(90)), wood, M.Wood); P(p, "WellCrank", V(0.2, 1.4, 0.2), wc * CF(3.4, 7.2, 0), iron, M.Metal)
  P(p, "WellRoof", V(7.6, 0.3, 3), wc * CF(0, 9.6, 1.1) * A(rad(32), 0, 0), slate, M.Slate); P(p, "WellRoof", V(7.6, 0.3, 3), wc * CF(0, 9.6, -1.1) * A(rad(-32), 0, 0), slate, M.Slate)
  P(p, "WellRope", V(0.1, 4.4, 0.1), wc * CF(0.6, 5.4, 0), C(200, 190, 160), M.Fabric); Pr.bucket(p, wc * CF(0.6, 2.9, 1.9), C(120, 90, 60)); Pr.bucket(p, wc * CF(4.2, 0, 1.4))
  dirt(98, 139, 5.5, Enum.Material.Mud); stones(p, { { 95, 146 }, { 97, 143 } })
  local oak = plant("BigOak", 100, 168, 0.62, 1.2, p)
  for k = 0, 7 do   -- the seat built round the trunk, worn
    local c = gp(100, 168, k * 45) * CF(0, 0, 4.2)
    P(p, "OakSeat", V(3.6, 0.35, 1.5), c * CF(0, 1.7, 0), woodDark, M.Wood); P(p, "OakSeatLeg", V(0.3, 1.6, 1.2), c * CF(0, 0.85, 0), woodDark, M.Wood)
  end
  dirt(100, 168, 6); chalk(p, gp(-11.5, 124, 0)); ball(p, "Football", 1.3, gp(-12, 136, 0) * CF(0, 0.65, 0), C(170, 90, 50), M.Fabric)
  P(p, "MountingBlock", V(3, 1.4, 2), gp(11.5, 43, 90) * CF(0, 0.7, 0), C(128, 124, 114), M.Cobblestone); P(p, "MountingStep", V(1.4, 0.7, 2), gp(11.5, 43, 90) * CF(-2.2, 0.35, 0), C(128, 124, 114), M.Cobblestone)
  for _, q in { { 94, 134 }, { 104, 142 }, { 96, 173 }, { 106, 165 }, { 103, 146 } } do Pr.tuft(p, gp(q[1], q[2], q[1] * 31), 1.2) end
end
-- ===== 5 and 7 share a garden wall =====
local h5, h7 = B("H5_Family"), B("H7_Boy")
local Acorner = lp(h7, 11, -15.5)
do  -- 7: the boy and his mum. Small, cared for on no money: mended, patched, grown
  local b, p = h7, G("P7", D)
  stoneWall(p, { lp(b, -8, -6.5), lp(b, -8, -15.5), lp(b, -5.7, -15.5) }, 2.6)
  stoneWall(p, { lp(b, -0.9, -15.5), Acorner }, 2.6)
  stoneWall(p, { Acorner, lp(b, 11, 15) }, 3.4)                                              -- the wall they share with number 5
  for _, e in { -5.6, -1.0 } do P(p, "GatePost", V(1.2, 4, 1.2), bl(b, e, -15.5) * CF(0, 1.5, 0), C(128, 124, 114), M.Cobblestone) end
  P(p, "OldGate", V(3.2, 2.4, 0.25), bl(b, -5.2, -15.5) * CF(0, 1.3, 0) * A(0, rad(-90), rad(5)) * CF(1.6, 0, 0), C(84, 100, 84), M.Wood)   -- off one hinge; the joiner has the new one
  stones(p, { lp(b, -3.3, -14.5), lp(b, -3.3, -7.4) })
  bottles(p, fa(b, "F", -5.4, 0.7), 2); Pr.bike(p, gp(-12, 156.6, -90) * fa(b, "F", -0.9, 0.9, 0).Rotation, C(60, 110, 150))  -- his bike, leaning on the garden's north wall (by the door it stood in the way of anyone using the door: V1, 2026-12-24)
  Pr.veg(p, bl(b, 4.6, -11.6, 0), 3, 4, { 1, 3, 1 }); Pr.tool(p, bl(b, 10.0, -11, 90), "spade")
  for k = 0, 2 do cyl(p, "HerbPot", 0.9, 0.8, fa(b, "F", 1.2 + k * 1.5, 0.9) * CF(0, 0.4, 0), C(150, 84, 56), M.Slate); ball(p, "Herb", 0.9, fa(b, "F", 1.2 + k * 1.5, 0.9) * CF(0, 1.1, 0), C(70, 130 + k * 10, 70), M.Fabric) end
  P(p, "DoorMat", V(2.6, 0.12, 1.6), fa(b, "F", -3.3, 1.2) * CF(0, 0.06, 0), C(120, 90, 60), M.Fabric)
  P(p, "Boots", V(0.7, 1.0, 1.0), fa(b, "F", -1.6, 0.8) * CF(0, 0.5, 0), C(40, 36, 34), M.Fabric); P(p, "Boots", V(0.7, 1.0, 1.0), fa(b, "F", -0.8, 0.85, 14) * CF(0, 0.5, 0), C(40, 36, 34), M.Fabric)
  -- back: washing for two, coal, a rain barrel under the patched roof, a hutch
  Pr.washline(p, bl(b, 1, 12, 4), 10, { { white, 1.5, 1.8 }, { C(60, 110, 150), 1.5, 1.6 }, { C(150, 60, 50), 2.2, 3.0 }, { white, 2.4, 2.6 }, { C(84, 110, 96), 1.4, 1.5 } }, 6.8)
  Pr.barrel(p, fa(b, "B", 4.8, 1.4)); Pr.coal(p, fa(b, "B", -1, 1.6)); Pr.firewood(p, fa(b, "L", 0, 1.0, 0), 2, 4)
  P(p, "Hutch", V(3, 1.8, 1.6), bl(b, 8, 9, 90) * CF(0, 1.6, 0), C(150, 112, 70), M.WoodPlanks); for _, e in { -1.2, 1.2 } do P(p, "HutchLeg", V(0.25, 0.8, 1.4), bl(b, 8, 9, 90) * CF(e, 0.4, 0), woodDark, M.Wood) end
  P(p, "HutchMesh", V(1.4, 1.2, 0.08), bl(b, 8, 9, 90) * CF(-0.6, 1.6, -0.82), C(60, 60, 64), M.DiamondPlate)
  picket(p, { lp(b, -8, 6.5), lp(b, -8, 15), lp(b, 11, 15) }, C(120, 100, 76), 3.2)
  skirt(b, 3, 0.8, p); dirtAt(bl(b, -3.3, -11), 2)
  plant("Tree", lp(b, -5, 11)[1], lp(b, -5, 11)[2], 0.9, 0.6, p); plant("Bush", lp(b, 8.6, -8.6)[1], lp(b, 8.6, -8.6)[2], 1.0, 0.4, p)
end
do  -- 5: the big family. Loud, full, comfortable: toys left where they fell
  local b, p = h5, G("P5", D)
  stoneWall(p, { Acorner, lp(b, -8.4, -13.5) }, 2.6); stoneWall(p, { lp(b, -3.6, -13.5), lp(b, 12.5, -13.5), lp(b, 12.5, -7.5) }, 2.6)
  gate(p, bl(b, -6, -13.5), C(96, 34, 34), 62)
  stones(p, { lp(b, -6, -12.6), lp(b, -6, -8.4) }); hedge(p, { lp(b, -1.6, -11.4), lp(b, 10.6, -11.4) }, 0.8)
  Pr.planter(p, fa(b, "F", -8.6, 1.0), { red, yel }, 2.2); Pr.planter(p, fa(b, "F", -3.4, 1.0), { yel, white }, 2.2); bottles(p, fa(b, "F", -7.6, 0.7), 4)
  for k, col in { C(150, 60, 50), C(60, 110, 150), C(230, 190, 90) } do Pr.bike(p, fa(b, "L", -6.6 + k * 3.5, 0.9, 0), col) end   -- three bikes down the side passage
  local wag = bl(b, 6, -9.6, 24)
  P(p, "ToyWagon", V(1.4, 0.6, 2.4), wag * CF(0, 0.8, 0), red, M.Wood); for _, e in { -0.8, 0.8 } do for _, f in { -0.8, 0.8 } do cyl(p, "WagonWheel", 0.7, 0.15, wag * CF(e, 0.35, f) * A(0, 0, rad(90)), woodDark, M.Wood) end end
  ball(p, "Ball", 1.2, bl(b, 2.6, -9.4) * CF(0, 0.6, 0), yel, M.SmoothPlastic); P(p, "SkipRope", V(2.6, 0.1, 0.1), bl(b, 9, -9.2, 40) * CF(0, 0.06, 0), red, M.Fabric)
  P(p, "Doll", V(0.5, 0.4, 1.1), fa(b, "F", 3.6, 1.3, 30) * CF(0, 0.2, 0), pink, M.Fabric)
  -- back garden: swing, kennel, a long line of everybody's washing, the scullery tub
  Pr.swing(p, bl(b, -6, 19, 10)); dirtAt(bl(b, -6, 19), 2.6); Pr.kennel(p, bl(b, 10, 14, 200))
  Pr.washline(p, bl(b, 2, 24, -6), 18, { { white, 2.6, 3.2 }, { C(150, 60, 50), 1.4, 1.6 }, { C(60, 110, 150), 1.6, 2.0 }, { white, 1.2, 1.2 }, { C(230, 190, 90), 1.5, 1.8 }, { white, 2.4, 2.8 }, { C(84, 110, 96), 2.0, 3.0 }, { pink, 1.2, 1.4 } }, 7.4)
  cyl(p, "WashTub", 2.6, 1.3, bl(b, 9.6, 17.5) * CF(0, 0.65, 0), C(150, 156, 162), M.Metal); P(p, "Mangle", V(1.6, 3.2, 1.0), bl(b, 12, 17, 20) * CF(0, 1.6, 0), C(60, 80, 70), M.Metal)
  Pr.firewood(p, fa(b, "R", 2, 1.0), 4, 7); Pr.barrel(p, fa(b, "B", -7.4, 1.4))
  Pr.veg(p, bl(b, -1, 29, 4), 4, 5, { 2, 1, 1, 3 })
  stoneWall(p, { lp(b, 12.5, 7.5), lp(b, 13, 33), lp(b, -12, 34), lp(h7, 11, 15) }, 3.0)
  skirt(b, 2, 0.7, p); dirtAt(bl(b, -6, -10.5), 2.2)
  plant("Tree", lp(b, 9, 27)[1], lp(b, 9, 27)[2], 1.25, 0.8, p); plant("Bush", lp(b, -11, 12)[1], lp(b, -11, 12)[2], 1.2, 0.4, p)
end
-- ===== 6: nobody now =====
do
  local b, p = B("H6_Empty"), G("P6", D)
  picket(p, { lp(b, -6.5, -6), lp(b, -6.5, -9.4) }, C(120, 116, 108), 3); picket(p, { lp(b, -6.5, -9.6), lp(b, -1.8, -9.6) }, C(120, 116, 108), 3)   -- what is left of the fence
  for k = 0, 3 do P(p, "FallenPale", V(0.2, 3, 0.9), bl(b, 2 + k * 1.3, -10 + (k % 2) * 0.8, k * 23) * CF(0, 0.12, 0) * A(0, 0, rad(90)), C(120, 116, 108), M.Wood) end
  P(p, "GateHanging", V(3, 2.4, 0.25), bl(b, -1.8, -9.6) * CF(0, 1.0, 0) * A(0, rad(38), rad(-14)) * CF(1.5, 0, 0), C(120, 116, 108), M.Wood)
  local tl = bl(b, 4.6, -8.4, 8)
  P(p, "LetPost", V(0.4, 6, 0.4), tl * CF(0, 2.9, 0) * A(0, 0, rad(7)), woodDark, M.Wood)
  local tb = P(p, "LetBoard", V(3.4, 2, 0.2), tl * CF(-0.4, 5.2, -0.3) * A(0, 0, rad(7)), C(206, 200, 184), M.Wood)
  label(gui(tb, Enum.NormalId.Front, 50), "TO LET", 0.5, 0.5, 0.86, 0.6, C(110, 100, 96), F)
  Pr.barrow(p, bl(b, -4.6, -7.6, 130) * CF(0, 1.1, 0) * A(0, 0, rad(96)))                     -- tipped on its side, left
  for k = 0, 2 do P(p, "Ivy", V(0.2, 5 + k * 3, 2.4 - k * 0.5), b.face("L") * CF(-3 + k * 1.6, 2.5 + k * 1.5, -0.15) * A(0, rad(90), 0), C(52, 96, 56), M.Grass) end
  for k = 0, 4 do P(p, "Ivy", V(1.6 + (k % 2), 3 + (k % 3) * 1.6, 0.2), b.face("F") * CF(4.4 - (k % 2) * 0.8, 1.5 + k * 1.9, -0.15), C(52 + k * 4, 96, 56), M.Grass) end
  P(p, "Letters", V(1.4, 0.3, 1.0), fa(b, "F", -2.4, 0.9, 12) * CF(0, 0.15, 0), C(226, 220, 204), M.SmoothPlastic)   -- post nobody takes in
  P(p, "SlateFallen", V(1.2, 0.12, 0.9), fa(b, "F", 0.6, 2.2, 40) * CF(0, 0.06, 0), C(60, 60, 64), M.Slate); P(p, "SlateFallen", V(0.9, 0.12, 0.7), fa(b, "F", 1.6, 1.4, 10) * CF(0, 0.06, 0), C(60, 60, 64), M.Slate)
  skirt(b, 9, 1.9, p)
  for k = 0, 11 do Pr.tuft(p, bl(b, -5.5 + (k % 6) * 2.1, -7 - (k % 4) * 0.8 + math.floor(k / 6) * 16, k * 47), 1.5 + (k % 3) * 0.4) end
  plant("Bush", lp(b, 3, -7.8)[1], lp(b, 3, -7.8)[2], 1.5, 0.4, p); plant("Bush", lp(b, -2, 9)[1], lp(b, -2, 9)[2], 1.9, 0.5, p); plant("Tree", lp(b, 3.5, 12)[1], lp(b, 3.5, 12)[2], 1.1, 0.7, p)
end
-- ===== 9: the new baby =====
do
  local b, p = B("H9_Baby"), G("P9", D)
  picket(p, { lp(b, -8.5, -6), lp(b, -8.5, -13.5), lp(b, 1.6, -13.5) }, C(96, 120, 160), 2.8); picket(p, { lp(b, 5.6, -13.5), lp(b, 9, -13.5), lp(b, 9, -6) }, C(96, 120, 160), 2.8)
  P(p, "Gate", V(3.6, 2.6, 0.25), bl(b, 5.4, -13.5) * CF(0, 1.5, 0) * A(0, rad(-80), 0) * CF(-1.8, 0, 0), C(96, 120, 160), M.Wood)      -- left open: visitors all week
  stones(p, { lp(b, 3.6, -12.8), lp(b, 3.6, -10.6) })
  Pr.pram(p, b.face("F") * CF(5.0, 0.8, -2.2) * A(0, rad(-70), 0))                                -- on the porch
  for k = 0, 6 do   -- bunting across the porch
    local q = P(p, "Bunting", V(0.7, 0.8, 0.05), b.face("F") * CF(1.2 + k * 0.8, 7.5 - math.sin(k / 6 * math.pi) * 0.5, -3.7), ({ white, C(160, 190, 230), yel })[k % 3 + 1], M.Fabric); q:SetAttribute("Sway", k)
  end
  local bk = fa(b, "F", 1.9, 1.0)                                                                 -- a neighbour's basket left on the step
  P(p, "Basket", V(1.6, 0.9, 1.2), bk * CF(0, 0.45, 0), C(170, 130, 80), M.Fabric); P(p, "BasketCloth", V(1.5, 0.12, 1.1), bk * CF(0, 0.95, 0), C(196, 70, 80), M.Fabric)
  bottles(p, fa(b, "F", 5.6, 0.7), 3); Pr.planter(p, fa(b, "F", -3, 1.0), { white, C(160, 190, 230), white }, 4)
  Pr.washline(p, bl(b, -1, 11, 6), 13, { { white, 1.3, 1.3 }, { white, 1.3, 1.3 }, { white, 1.3, 1.3 }, { C(160, 190, 230), 0.9, 1.0 }, { white, 1.3, 1.3 }, { yel, 0.8, 0.9 }, { white, 1.3, 1.3 }, { white, 2.6, 2.4 } }, 6.6)   -- a line of nappies
  Pr.firewood(p, fa(b, "R", 0, 1.0), 3, 5); Pr.barrel(p, fa(b, "B", 5, 1.4))
  P(p, "CradleBox", V(2.4, 2.0, 3.6), bl(b, -9.5, 3, 12) * CF(0, 1.0, 0), C(190, 150, 100), M.WoodPlanks)                                   -- the crate the cradle came in
  hedge(p, { lp(b, -8.5, 6), lp(b, -8.5, 15), lp(b, 9, 15) }, 0.9)
  skirt(b, 2, 0.7, p); plant("Tree", lp(b, 6, 12)[1], lp(b, 6, 12)[2], 1.0, 0.6, p)
end
-- ===== 8: the schoolteacher =====
do
  local b, p = B("H8_Teacher"), G("P8", D)
  stoneWall(p, { lp(b, -6.5, -5.5), lp(b, -6.5, -9.5), lp(b, -4.6, -9.5) }, 2.4); stoneWall(p, { lp(b, -0.2, -9.5), lp(b, 6.5, -9.5), lp(b, 6.5, -5.5) }, 2.4)
  gate(p, bl(b, -2.4, -9.5), C(28, 30, 34), 0)
  Pr.bike(p, fa(b, "F", 2.4, 0.9, 0), C(28, 30, 34))
  local bs = fa(b, "F", -4.6, 1.0)
  for k = 0, 3 do P(p, "Book", V(1.0, 0.25, 0.7), bs * CF(0, 0.13 + k * 0.26, 0) * A(0, rad(k * 9), 0), ({ C(120, 40, 40), C(40, 70, 110), C(60, 100, 70), C(150, 120, 60) })[k + 1], M.Fabric) end   -- marking, left on the step
  local sl = P(p, "Slate", V(1.6, 2.0, 0.12), b.face("F") * CF(-4.3, 4.4, -0.2), C(34, 36, 40), M.Slate)
  label(gui(sl, Enum.NormalId.Front, 60), "BACK AT 4", 0.5, 0.5, 0.86, 0.5, C(236, 232, 222), Enum.Font.Gotham)
  Pr.planter(p, fa(b, "F", 2.2, 3.0), { blue, white }, 3); Pr.birdtable(p, bl(b, 4.4, -7.4))
  Pr.veg(p, bl(b, 1, 10.5, 0), 3, 4, { 2, 3, 1 }); Pr.tool(p, fa(b, "B", -3, 0.9), "rake"); Pr.barrel(p, fa(b, "B", 3.4, 1.4))
  Pr.bench(p, bl(b, 8.6, 1, -90)); picket(p, { lp(b, -6.5, 5.5), lp(b, -6.5, 15), lp(b, 7, 15), lp(b, 10.5, 5.5) }, C(206, 200, 184), 3)
  skirt(b, 2, 0.6, p); plant("Tree", lp(b, -3.6, 12.6)[1], lp(b, -3.6, 12.6)[2], 1.15, 0.7, p)
  for k = 0, 5 do ball(p, "Apple", 0.45, bl(b, -5 + (k % 3) * 1.3, 11 + math.floor(k / 3) * 1.6) * CF(0, 0.22, 0), (k % 2 == 0) and C(170, 50, 40) or C(150, 170, 60), M.SmoothPlastic) end
end
return "dress2: " .. #D:GetDescendants() .. " instances"
