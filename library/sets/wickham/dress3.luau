-- Wickham dressing, part 3: the top of the lane (forge, the lamplighter's works), Chapel Row (school, chapel and
-- graveyard), the mill, Ash Alley, the Wash Steps and the farm. Run: run_wick.py props+dress3.
local D = reset("Dress3")
local function lp(b, lx, lz) local x, z = toPlan((b.cf * CF(lx, 0, lz)).Position); return { x, z } end
local function fa(b, f, lx, out, yaw) return g(b.face(f) * CF(lx, 0, -(out or 0.9)) * A(0, rad(yaw or 0), 0)) end
local red, yel, pink, white, blue = C(196, 70, 80), C(230, 190, 90), C(214, 120, 160), C(236, 232, 222), C(120, 110, 190)
-- short grass where people live and work outside the town's own patch (4-stud meadow blades hid graves and yard props)
for _, q in { { 126, 160, 40 }, { -60, -120, 64 }, { 126, -58, 30 }, { 92, 62, 26 } } do
  local c = W(q[1], q[2], 0)
  T:ReplaceMaterial(Region3.new(c - V(q[3], 30, q[3]), c + V(q[3], 60, q[3])):ExpandToGrid(4), 4, Enum.Material.Grass, Enum.Material.LeafyGrass)
end
local function hay(p, c, n) for k = 0, (n or 3) - 1 do P(p, "HayBale", V(3, 1.8, 1.8), c * CF((k % 2) * 0.4, 0.9 + math.floor(k / 2) * 1.8, (k % 2) * 2.0 - 1) * A(0, rad(k * 5), 0), C(206, 174, 92), M.Fabric) end end
local function shoe(p, c) for _, e in { -0.35, 0.35 } do P(p, "Horseshoe", V(0.16, 0.8, 0.12), c * CF(e, 0, 0), C(70, 72, 78), M.Metal) end; P(p, "Horseshoe", V(0.86, 0.16, 0.12), c * CF(0, 0.4, 0), C(70, 72, 78), M.Metal) end

-- ===== 10: the farrier's forge =====
do
  local b, p, st = B("H10_Forge"), G("P10", D), B("H10_Stable")
  Pr.anvil(p, fa(b, "F", -4, 4.5, 20)); Pr.barrel(p, fa(b, "F", -8.4, 2.2), C(70, 72, 78)); Pr.coal(p, fa(b, "F", 0.6, 1.6)); Pr.trough(p, fa(b, "F", 2, 11, 80))
  for k = 0, 5 do shoe(p, b.face("F") * CF(-0.4 + (k % 3) * 1.1, 7.6 - math.floor(k / 3) * 1.2, -0.12)) end
  P(p, "Hammer", V(0.2, 1.4, 0.2), fa(b, "F", -4, 4.5, 20) * CF(0.4, 2.95, 0) * A(0, 0, rad(90)), C(150, 112, 70), M.Wood); P(p, "HammerHead", V(0.5, 0.4, 0.9), fa(b, "F", -4, 4.5, 20) * CF(1.1, 2.95, 0), C(60, 62, 68), M.Metal)
  local ct = fa(b, "F", -11, 9, 110); Pr.cart(p, ct * A(0, 0, rad(-7)))                         -- a cart in for a wheel
  cyl(p, "WheelOff", 3.2, 0.35, fa(b, "F", -9.2, 1.0) * CF(0, 1.6, 0) * A(rad(80), 0, 0), woodDark, M.Wood); P(p, "CartJack", V(1, 1.7, 1), ct * CF(-1.8, 0.85, 0.4), woodDark, M.Wood)
  for _, e in { -1.6, 1.6 } do P(p, "HitchPost", V(0.5, 3.6, 0.5), fa(st, "F", e, 5) * CF(0, 1.8, 0), woodDark, M.Wood) end
  P(p, "HitchRail", V(3.6, 0.4, 0.4), fa(st, "F", 0, 5) * CF(0, 3.2, 0), woodDark, M.Wood)
  P(st.m, "StableDark", V(5, 6.4, 0.3), st.face("F") * CF(-3, 3.5, 0.1), C(24, 20, 18), M.SmoothPlastic); P(st.m, "HalfDoor", V(5, 3.2, 0.3), st.face("F") * CF(-3, 1.9, -0.2), C(96, 72, 50), M.WoodPlanks)
  hay(p, fa(st, "F", 4, 2.2, 0), 5); Pr.bucket(p, fa(st, "F", 0.4, 1.4)); Pr.tool(p, fa(st, "F", 6.4, 0.9), "rake")
  Pr.firewood(p, fa(b, "B", 0, 1.0), 4, 8); skirt(b, 3, 1, p); skirt(st, 3, 1.1, p)
  dirtAt(fa(b, "F", -3, 6), 7); dirtAt(fa(st, "F", 0, 4), 4, Enum.Material.Mud)
  railFence(p, { lp(st, -7, 4.5), lp(st, -10, 17), lp(st, 10, 19), lp(st, 7, 4.5) })               -- the paddock, behind the stable and off the lane
  plant("Tree", lp(st, 1, 13)[1], lp(st, 1, 13)[2], 1.3, 0.8, p)
end
-- ===== the lamplighter's works, Pike's cottage, his own lamp =====
do
  local b, p, pc, os = B("Works"), G("PWorks", D), B("Works_PikeCottage"), B("Works_OilStore")
  for k = 0, 2 do   -- long ladders racked on the wall, one hook empty (the one he has out)
    if k ~= 1 then for _, e in { -0.5, 0.5 } do P(p, "RackLadderRail", V(9, 0.25, 0.3), b.face("F") * CF(-8.2, 4.6 + k * 1.6 + e, -0.5), C(150, 112, 70), M.Wood) end
      for q = 0, 7 do P(p, "RackRung", V(0.2, 1.0, 0.2), b.face("F") * CF(-12.2 + q * 1.14, 4.6 + k * 1.6, -0.5), C(132, 96, 60), M.Wood) end end
    for _, e in { -11.6, -4.8 } do P(p, "RackHook", V(0.25, 0.25, 0.9), b.face("F") * CF(e, 3.9 + k * 1.6, -0.5), iron, M.Metal) end
  end
  local hc = fa(b, "F", 5.4, 6.5, 200); Pr.cart(p, hc)                                          -- the round cart: spare lanterns, oil can, rags
  for k = 0, 2 do P(p, "SpareLantern", V(1.2, 1.5, 1.2), hc * CF(-0.9 + k * 0.9, 2.95, -1.4 + k * 1.2), C(40, 40, 44), M.Metal); P(p, "SpareGlass", V(0.9, 1.0, 1.24), hc * CF(-0.9 + k * 0.9, 2.95, -1.4 + k * 1.2), C(255, 232, 190), M.Glass) end
  cyl(p, "OilCan", 1.0, 1.4, hc * CF(0.9, 2.9, 2), C(150, 60, 50), M.Metal)
  for k = 0, 3 do Pr.barrel(p, fa(os, "F", -3 + (k % 2) * 2.5, 1.6 + math.floor(k / 2) * 2.4), C(60, 66, 74)) end                           -- lamp oil
  local sgn = P(p, "OilSign", V(4, 1.2, 0.15), os.face("F") * CF(0, 6.2, -0.15), C(236, 228, 208), M.Wood); label(gui(sgn, Enum.NormalId.Front, 50), "LAMP OIL  NO FLAME", 0.5, 0.5, 0.92, 0.6, C(150, 40, 40), F)
  for k = 0, 2 do cyl(p, "SparePost", 0.5, 12, bl(b, 19 + k * 0.2, -15 - k * 0.7, 8) * CF(0, 0.3 + (k == 2 and 0.5 or 0), 0) * A(0, 0, rad(90)), iron, M.Metal) end   -- spare lamp posts, laid by the wall
  P(p, "PostBearer", V(0.6, 0.4, 3), bl(b, 15, -15.4, 8) * CF(0, 0.1, 0), woodDark, M.Wood); P(p, "PostBearer", V(0.6, 0.4, 3), bl(b, 23, -15.4, 8) * CF(0, 0.1, 0), woodDark, M.Wood)
  -- the town's lamp book on a stand by the door: every house has a line in it
  local bk = fa(b, "F", -4.4, 1.6, 0)
  P(p, "BookStand", V(0.5, 3.6, 0.5), bk * CF(0, 1.8, 0), iron, M.Metal); local lb = P(p, "LampBook", V(2.2, 0.25, 1.6), bk * CF(0, 3.7, 0) * A(rad(-22), 0, 0), C(226, 214, 186), M.SmoothPlastic)
  -- Pike's cottage: one chair, one mug, a single row of leeks, no number on the door
  local ch = fa(pc, "F", 2.6, 1.6, 180)
  P(p, "PikeChair", V(1.8, 0.25, 1.8), ch * CF(0, 1.8, 0), woodDark, M.Wood); P(p, "PikeChairBack", V(1.8, 2.4, 0.25), ch * CF(0, 3.0, -0.8), woodDark, M.Wood); for _, e in { -0.75, 0.75 } do for _, f in { -0.75, 0.75 } do P(p, "ChairLeg", V(0.2, 1.7, 0.2), ch * CF(e, 0.85, f), woodDark, M.Wood) end end
  cyl(p, "PikeMug", 0.5, 0.6, fa(pc, "F", 4.6, 1.4) * CF(0, 0.3, 0), C(226, 220, 204), M.SmoothPlastic)
  Pr.veg(p, bl(pc, 0, -11.6, 90), 1, 6, 3); Pr.firewood(p, fa(pc, "L", 0, 1.0), 2, 4); Pr.bucket(p, fa(pc, "F", -4.6, 1.2))
  stoneWall(p, { lp(pc, -8, -5.5), lp(pc, -8, -15), lp(pc, 4, -15) }, 2.2)
  skirt(b, 3, 0.9, p); skirt(pc, 3, 1, p); skirt(os, 2, 1, p)
  plant("BigPine", lp(b, -24, 16)[1], lp(b, -24, 16)[2], 0.5, 1, p); plant("BigPine", lp(b, 22, 18)[1], lp(b, 22, 18)[2], 0.62, 1, p); plant("BigPine", lp(b, 4, 22)[1], lp(b, 4, 22)[2], 0.55, 1, p)
end
-- ===== the school =====
do
  local b, p = B("School"), G("PSchool", D)
  stoneWall(p, { lp(b, -14, -6), lp(b, -14, -15), lp(b, -9.4, -15) }, 2.6); stoneWall(p, { lp(b, -4.6, -15), lp(b, 13, -15), lp(b, 13, -6) }, 2.6)
  gate(p, bl(b, -7, -15), C(44, 78, 62), 70)
  for k = 0, 6 do local two = (k == 2 or k == 4); for _, e in (two and { -0.8, 0.8 } or { 0 }) do local q = P(p, "Chalk", V(1.5, 0.04, 1.5), bl(b, 4 + e, -13 + k * 0.01, 90) * CF(0, 0.05, k * 1.6 - 5), white, M.SmoothPlastic); q.Transparency = 0.45; q.CastShadow = false end end
  Pr.bench(p, fa(b, "F", 3.4, 1.4, 180)); ball(p, "Ball", 1.2, bl(b, 9, -10) * CF(0, 0.6, 0), red, M.SmoothPlastic)
  for k = 0, 3 do P(p, "CoatPeg", V(0.2, 0.2, 0.5), b.face("F") * CF(-10.6 + k * 0.7, 5, -0.3), iron, M.Metal) end
  P(p, "LostCap", V(0.9, 0.4, 0.9), b.face("F") * CF(-9.9, 4.7, -0.5), C(60, 110, 150), M.Fabric)                                              -- a cap left on a peg
  Pr.bike(p, fa(b, "F", 8.2, 0.9, 0), C(84, 110, 96)); dirtAt(bl(b, 2, -10), 6)
  Pr.coal(p, fa(b, "B", -4, 1.6)); Pr.firewood(p, fa(b, "B", 4, 1.0), 3, 6); skirt(b, 3, 0.8, p)
  plant("Tree", lp(b, 11, -11)[1], lp(b, 11, -11)[2], 1.5, 0.8, p); Pr.swing(p, bl(b, 17, 0, 80))
end
-- ===== the chapel and its graveyard =====
do
  local b, p = B("Chapel"), G("PChapel", D)
  stoneWall(p, { lp(b, -9, -24), lp(b, -26, -22), lp(b, -30, 4), lp(b, -22, 22), lp(b, 14, 24), lp(b, 20, -2), lp(b, 18, -24), lp(b, 9, -24) }, 3)
  for _, e in { -3.4, 3.4 } do P(p, "LychPost", V(0.7, 8, 0.7), bl(b, e, -27) * CF(0, 4, 0), woodDark, M.Wood) end
  P(p, "LychRoof", V(9, 0.4, 3.2), bl(b, 0, -27) * CF(0, 8.8, 1.2) * A(rad(34), 0, 0), slate, M.Slate); P(p, "LychRoof", V(9, 0.4, 3.2), bl(b, 0, -27) * CF(0, 8.8, -1.2) * A(rad(-34), 0, 0), slate, M.Slate)
  stones(p, { lp(b, 0, -26), lp(b, 0, -23) })
  for k, q in { { -15, -14, 8 }, { -19, -6, -5 }, { -14, -2, 12 }, { -23, 6, 4 }, { -17, 10, -9 }, { -12, 15, 6 }, { 12, -14, -4 }, { 14, -4, 10 }, { 11, 6, -6 }, { 13, 15, 3 }, { -24, -14, 14 } } do
    Pr.grave(p, bl(b, q[1], q[2], 180 + q[3]), false); if k % 3 == 0 then Pr.tuft(p, bl(b, q[1] + 0.8, q[2] - 0.6, k * 40), 1.2) end
  end
  for _, q in { { -20, 2 }, { 12, 10 } } do local c = bl(b, q[1], q[2], 180); P(p, "Cross", V(0.5, 4, 0.5), c * CF(0, 2, 0), C(140, 140, 132), M.Slate); P(p, "CrossArm", V(2.2, 0.5, 0.5), c * CF(0, 3, 0), C(140, 140, 132), M.Slate) end
  Pr.grave(p, bl(b, -11, -19, 196), true)                                                         -- the baker: new stone, fresh earth, a loaf left
  Pr.tool(p, g(bl(b, -8.2, -15.4, 90)), "spade"); P(p, "SpoilHeap", V(2.4, 0.9, 1.8), bl(b, -14.6, -20.4, 30) * CF(0, 0.3, 0), C(66, 48, 36), M.Ground)
  Pr.bench(p, bl(b, 9.2, -10, 90)); skirt(b, 4, 1.2, p)
  plant("BigPine", lp(b, -25, 14)[1], lp(b, -25, 14)[2], 0.42, 1, p); plant("BigPine", lp(b, 16, 18)[1], lp(b, 16, 18)[2], 0.5, 1, p); plant("BigOak", lp(b, -24, -8)[1], lp(b, -24, -8)[2], 0.5, 1, p)
end
-- ===== the mill: its wheel in the stream =====
do
  local b, p = B("Mill"), G("PMill", D)
  local ax = b.face("R") * CF(0, 1.5, -1.6)
  local wm = G("MillWheel", p)
  for _, e in { -0.9, 0.9 } do local rim = cyl(wm, "WheelRim", 13, 0.4, ax * CF(0, 0, e * 1.1 - 2.2) * A(rad(90), 0, 0), woodDark, M.Wood) end
  for k = 0, 11 do P(wm, "Paddle", V(0.25, 2.2, 2.6), ax * CF(0, 0, -2.2) * A(0, 0, rad(k * 30)) * CF(0, 5.6, 0), wood, M.WoodPlanks) end
  for k = 0, 3 do P(wm, "Spoke", V(0.4, 12.6, 0.4), ax * CF(0, 0, -2.2) * A(0, 0, rad(k * 45)), woodDark, M.Wood) end
  cyl(wm, "Axle", 1.0, 5, ax * CF(0, 0, -1.6) * A(rad(90), 0, 0), iron, M.Metal); wm:SetAttribute("Spin", 1)
  Pr.sacks(p, fa(b, "F", -3, 2.2, 10), 5); Pr.cart(p, fa(b, "F", 6, 7, 70)); Pr.sacks(p, fa(b, "F", 6, 7, 70) * CF(0, 2.2, 0.5), 2)
  cyl(p, "Millstone", 4.4, 0.9, fa(b, "F", -7.2, 1.0) * CF(0, 2.2, 0) * A(rad(78), 0, 0), C(150, 148, 140), M.Slate)                      -- a worn stone leaning by the door
  Pr.barrel(p, fa(b, "F", 7.6, 1.4)); skirt(b, 3, 1.1, p); dirtAt(fa(b, "F", 2, 6), 6)
  plant("Tree", 142, -66, 1.6, 0.8, p); plant("Tree", 112, -70, 1.2, 0.8, p)
end
-- ===== Ash Alley (the backs of the west side) and the Wash Steps down to the stream =====
do
  local p = G("PAlley", D)
  local cs, pv, hh, wh = B("Alley_CoalStore"), B("Alley_Privy"), B("Alley_HenHouse"), B("Alley_WashHouse")
  Pr.coal(p, fa(cs, "F", 2.6, 1.6)); Pr.barrow(p, fa(cs, "F", -2.6, 2.6, 40)); Pr.sacks(p, fa(cs, "R", 0, 1.4), 3, C(60, 56, 54))
  P(p, "PrivyMoon", V(0.5, 0.5, 0.06), pv.face("F") * CF(0, 5.9, -0.12), C(20, 18, 18), M.SmoothPlastic); Pr.bucket(p, fa(pv, "L", 0, 1.0)); Pr.tool(p, fa(pv, "R", 0, 0.8), "broom")
  railFence(p, { lp(hh, -4, -2.5), lp(hh, -5, -9), lp(hh, 5, -9), lp(hh, 4, -2.5) }); dirtAt(fa(hh, "F", 0, 4), 4.5)                      -- the hen run, scratched bare
  P(p, "HenRamp", V(1.2, 0.15, 3), fa(hh, "F", 1.5, 1.4) * CF(0, 0.9, 0) * A(rad(-30), 0, 0), wood, M.WoodPlanks); P(p, "HenDoor", V(1.2, 1.3, 0.1), hh.face("F") * CF(1.5, 2.3, -0.1), C(24, 20, 18), M.SmoothPlastic)
  cyl(p, "FeedPan", 1.4, 0.3, fa(hh, "F", -2, 4) * CF(0, 0.15, 0), C(150, 156, 162), M.Metal); for k = 0, 2 do ball(p, "Egg", 0.35, fa(hh, "F", -3 + k * 0.4, 1.2) * CF(0, 0.2, 0), C(236, 226, 206), M.SmoothPlastic) end
  cyl(p, "Copper", 3, 2.4, fa(wh, "F", 3.4, 2.4) * CF(0, 1.2, 0), C(170, 110, 70), M.Metal); Pr.washline(p, fa(wh, "F", 0, 8, 0), 12, { { white, 3, 3.4 }, { white, 3, 3.4 }, { C(214, 200, 170), 2.4, 3 } }, 7)   -- sheets
  P(p, "WashBoard", V(1.2, 2.2, 0.2), fa(wh, "F", -4, 0.8) * CF(0, 1.1, 0) * A(rad(-12), 0, 0), C(170, 140, 96), M.Wood)
  for _, q in { { -52, 60, 0 }, { -70, 100, 0 }, { -58, 128, 0 }, { -48, 158, 0 } } do Pr.tuft(p, gp(q[1], q[2], q[1] * 13), 1.4) end
  Pr.cart(p, gp(-56, 74, 200)); Pr.crate(p, gp(-70, 96, 30), 2); Pr.barrel(p, gp(-62, 134, 0))
  -- an ash heap at the alley's elbow: what gives it its name
  for k = 0, 5 do ball(p, "Ash", 2.4 - k * 0.2, gp(-70 + (k % 3) * 1.6, 108 + math.floor(k / 3) * 1.6, 0) * CF(0, 0.3 + (k % 2) * 0.4, 0), C(120, 118, 116), M.Sand) end
  -- Wash Steps: stone treads down the bank, a washing stone and a mooring ring at the water
  for k = 0, 8 do local t = k / 8; local x, z = -46 + (-72 + 46) * t, 30 + (-12 - 30) * t; P(p, "Step", V(5, 0.6, 2.6), gp(x, z, math.deg(math.atan2(26, -42))) * CF(0, 0.1, 0), C(132, 128, 120), M.Slate) end
  P(p, "WashStone", V(4, 1, 3), gp(-76, -14, 20) * CF(0, 0.2, 0), C(120, 118, 112), M.Slate); P(p, "WashBasket", V(2, 1.1, 1.4), gp(-73, -11, 40) * CF(0, 0.55, 0), C(170, 130, 80), M.Fabric)
  P(p, "BasketLinen", V(1.8, 0.4, 1.2), gp(-73, -11, 40) * CF(0, 1.2, 0), white, M.Fabric)
end
-- ===== the farm over the bridge, the orchard keeper =====
do
  local p, fh, barn, ok = G("PFarm", D), B("Farmhouse"), B("Barn"), B("Orchard_Keeper")
  stoneWall(p, { lp(fh, -11, -6), lp(fh, -11, -14), lp(fh, -4.4, -14) }, 2.6); stoneWall(p, { lp(fh, 0.4, -14), lp(fh, 11, -14), lp(fh, 11, -6) }, 2.6); gate(p, bl(fh, -2, -14), C(60, 90, 60), 40)
  Pr.churn(p, fa(fh, "F", 0.6, 1.0)); Pr.churn(p, fa(fh, "F", 1.9, 1.1)); Pr.kennel(p, bl(fh, 8, -10, 160)); Pr.planter(p, fa(fh, "F", 4.6, 1.0), { red, yel, white }, 3)
  Pr.washline(p, bl(fh, 0, 12, 0), 12, { { white, 2, 2.4 }, { C(84, 110, 150), 2.2, 3 }, { C(150, 112, 70), 2, 2.6 }, { white, 1.6, 1.8 } }); Pr.veg(p, bl(fh, 14, 10, 0), 4, 6, { 1, 2, 3, 1 })
  hay(p, fa(barn, "F", -9.5, 2.4), 6); Pr.cart(p, fa(barn, "F", 3, 9, 30)); hay(p, fa(barn, "F", 3, 9, 30) * CF(0, 2.2, 0.4), 2); Pr.trough(p, fa(barn, "F", 12, 12, 100)); Pr.tool(p, fa(barn, "F", -4.9, 0.8), "rake")
  P(p, "Plough", V(0.3, 1.8, 4.4), fa(barn, "R", 0, 3, 30) * CF(0, 1.2, 0) * A(rad(18), 0, 0), C(70, 72, 78), M.Metal); P(p, "PloughShare", V(0.2, 1.2, 1.6), fa(barn, "R", 0, 3, 30) * CF(0, 0.5, 1.4), C(110, 114, 120), M.Metal)
  dirtAt(fa(barn, "F", 0, 9), 12, Enum.Material.Mud); skirt(barn, 4, 1.3, p); skirt(fh, 2, 0.8, p)
  railFence(p, { { -24, -112 }, { -24, -170 }, { -110, -176 }, { -116, -110 }, { -92, -104 } })   -- the home field
  railFence(p, { { 16, -60 }, { 16, -140 }, { 90, -150 }, { 96, -76 }, { 16, -70 } })             -- the long meadow by the mill road
  for k, q in { { -50, -150 }, { -78, -160 }, { -96, -136 } } do cyl(p, "Haystack", 9, 6, gp(q[1], q[2], 0) * CF(0, 3, 0), C(206, 174, 92), M.Fabric); ball(p, "HaystackTop", 9, gp(q[1], q[2], 0) * CF(0, 6, 0), C(196, 164, 84), M.Fabric) end
  plant("BigOak", -20, -84, 0.6, 1, p); plant("Tree", -60, -84, 1.4, 0.8, p); plant("BigOak", 50, -108, 0.7, 1, p)
  -- orchard keeper: ladders and baskets of apples, the press
  Pr.ladder(p, fa(ok, "L", 0, 1.2), 9); Pr.barrel(p, fa(ok, "F", 5, 1.4)); for k = 0, 2 do local c = fa(ok, "F", -6 + k * 1.6, 2 + (k % 2)); P(p, "AppleBasket", V(1.4, 0.9, 1.4), c * CF(0, 0.45, 0), C(170, 130, 80), M.Fabric); for q = 0, 3 do ball(p, "Apple", 0.5, c * CF((q % 2) * 0.5 - 0.25, 1.0, math.floor(q / 2) * 0.5 - 0.25), (q % 2 == 0) and C(170, 50, 40) or C(150, 170, 60), M.SmoothPlastic) end end
  skirt(ok, 2, 0.9, p)
end
return "dress3: " .. #D:GetDescendants() .. " instances"
