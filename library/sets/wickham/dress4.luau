-- Wickham dressing, part 4: the homes and trades added after zaiyh's "not enough buildings ... empty" (2026-12-24).
-- Run: run_wick.py props+dress4. Same rule as parts 1-3: every object belongs to the people of that house.
local D = reset("Dress4")
local function lp(b, lx, lz) local x, z = toPlan((b.cf * CF(lx, 0, lz)).Position); return { offRoad(x, z) } end
local function fa(b, f, lx, out, yaw) return g(b.face(f) * CF(lx, 0, -(out or 0.9)) * A(0, rad(yaw or 0), 0)) end
local red, yel, pink, white, blue = C(196, 70, 80), C(230, 190, 90), C(214, 120, 160), C(236, 232, 222), C(120, 110, 190)
local function boots(p, c, n) for k = 0, n - 1 do local q = c * CF(k * 0.9, 0, 0); P(p, "BootFoot", V(0.5, 0.4, 1.0), q * CF(0, 0.2, -0.2), C(60 + (k % 3) * 20, 40, 28), M.Fabric); P(p, "BootLeg", V(0.5, 1.0, 0.5), q * CF(0, 0.7, 0.1), C(60 + (k % 3) * 20, 40, 28), M.Fabric) end end
local function basket(p, c, col) P(p, "Basket", V(2, 1.1, 1.4), c * CF(0, 0.55, 0), C(170, 130, 80), M.Fabric); P(p, "BasketLinen", V(1.8, 0.4, 1.2), c * CF(0, 1.2, 0), col or white, M.Fabric) end
do  -- the cobbler
  local b, p = B("Cobbler"), G("PCobbler", D)
  Pr.bench(p, fa(b, "F", 2.2, 4.4, 180)); boots(p, fa(b, "F", 0.6, 4.4, 180) * CF(0, 1.9, 0), 4)                 -- mended pairs waiting on the bench
  local hs = P(p, "BootSign", V(0.25, 2.0, 1.0), b.face("F") * CF(-5.2, 10.4, -2.2), C(70, 44, 30), M.Wood); P(p, "BootSignFoot", V(0.25, 0.8, 1.6), b.face("F") * CF(-5.2, 9.2, -2.5), C(70, 44, 30), M.Wood); hs:SetAttribute("Sway", 2)
  P(p, "BootSignArm", V(0.2, 0.2, 3.2), b.face("F") * CF(-5.2, 11.6, -1.6), iron, M.Metal)
  Pr.barrel(p, fa(b, "F", -5.4, 1.4)); Pr.firewood(p, fa(b, "B", 0, 1.0), 3, 5); Pr.crate(p, fa(b, "L", 2, 1.6, 10), 2); skirt(b, 2, 0.8, p); dirtAt(fa(b, "F", -3.4, 3), 2)
end
do  -- the midwife
  local b, p = B("Midwife"), G("PMidwife", D)
  picket(p, { lp(b, -7.5, -5), lp(b, -7.5, -11), lp(b, 0.8, -11) }, white, 2.6); picket(p, { lp(b, 5.2, -11), lp(b, 7.5, -11), lp(b, 7.5, -5) }, white, 2.6)
  stones(p, { lp(b, 3, -10.4), lp(b, 3, -5.8) }); Pr.veg(p, bl(b, -3.4, -8.2, 0), 3, 3, 3)                         -- herbs, in rows, labelled
  for k = 0, 2 do P(p, "HerbLabel", V(0.5, 0.7, 0.08), bl(b, -5.6 + k * 2.2, -10.2) * CF(0, 0.5, 0), white, M.Wood) end
  local bg = fa(b, "F", 5.2, 1.0); P(p, "MidwifeBag", V(1.6, 1.1, 0.9), bg * CF(0, 0.55, 0), C(60, 40, 30), M.Fabric); P(p, "BagHandle", V(0.9, 0.3, 0.12), bg * CF(0, 1.25, 0), C(40, 28, 20), M.Fabric)   -- packed by the door, always
  Pr.washline(p, bl(b, 0, 9, 0), 10, { { white, 2.6, 2.8 }, { white, 2.6, 2.8 }, { white, 1.4, 1.4 }, { white, 1.4, 1.4 } }, 6.6); Pr.barrel(p, fa(b, "B", 4, 1.4)); skirt(b, 2, 0.6, p)
end
do  -- Weavers' Row
  local p = G("PWeavers", D); local w1, w2, w3 = B("Weavers_1"), B("Weavers_2"), B("Weavers_3")
  stoneWall(p, { lp(w1, 5, -5.2), lp(w1, 5, -9), lp(w1, -0.4, -9) }, 2.2); stoneWall(p, { lp(w1, -3.8, -9), lp(w2, 0.2, -9.4) }, 2.2); stoneWall(p, { lp(w2, 3.8, -9.4), lp(w3, -0.4, -9.8) }, 2.2); stoneWall(p, { lp(w3, -3.8, -9.8), lp(w3, -5.4, -9.8), lp(w3, -5.4, -5.6) }, 2.2)
  Pr.planter(p, fa(w1, "F", 1.8, 1.0), { red, pink, red }, 2.6); Pr.bike(p, fa(w1, "F", 2.4, 3.4, 0) * A(0, rad(90), 0), C(150, 60, 50))
  local lm = fa(w2, "F", -1.6, 2.6, 20)                                                                           -- a yarn rack out to dry: hanks in four colours
  for _, e in { -1.3, 1.3 } do P(p, "RackPost", V(0.25, 4.2, 0.25), lm * CF(e, 2.1, 0), wood, M.Wood) end; P(p, "RackBar", V(3, 0.2, 0.2), lm * CF(0, 4.1, 0), wood, M.Wood)
  for k, col in { red, blue, yel, C(70, 126, 66) } do local hk = P(p, "Yarn", V(0.5, 2.0, 0.4), lm * CF(-1.3 + k * 0.52, 3.0, 0), col, M.Fabric); hk:SetAttribute("Sway", k) end
  Pr.crate(p, fa(w3, "F", 2.2, 1.6, 8), 1.8); for k = 0, 2 do cyl(p, "ClothBolt", 0.7, 2.6, fa(w3, "F", 2.2, 1.6, 8) * CF(-0.5 + k * 0.5, 2.2, 0) * A(rad(90), 0, 0), ({ blue, C(150, 60, 50), white })[k + 1], M.Fabric) end
  Pr.washline(p, bl(w2, 0, 10, 0), 16, { { white, 2, 2.4 }, { C(84, 110, 150), 1.8, 2.6 }, { red, 1.4, 1.6 }, { white, 2.2, 2.6 }, { yel, 1.4, 1.6 }, { C(84, 110, 96), 2, 3 } }, 7)
  Pr.firewood(p, fa(w1, "R", 0, 1.0), 3, 4); Pr.barrel(p, fa(w3, "B", 2, 1.4)); for _, b in { w1, w2, w3 } do skirt(b, 1, 0.7, p) end
end
do  -- the tailor and the chandler
  local b, p, c, ts = B("Tailor"), G("PTailor", D), B("Chandler"), B("Chandler_TallowShed")
  Pr.planter(p, fa(b, "F", -6, 1.0), { blue, white }, 1.6); Pr.planter(p, fa(b, "F", 6, 1.0), { blue, white }, 1.6)
  local dm = fa(b, "F", 3.6, 3.6, 180); cyl(p, "DummyStand", 0.3, 2.4, dm * CF(0, 1.2, 0), woodDark, M.Wood); P(p, "DummyBody", V(1.3, 2.2, 0.8), dm * CF(0, 3.4, 0), C(60, 60, 110), M.Fabric)                  -- a coat put out to air on the dummy
  Pr.washline(p, bl(b, 0, 10, 0), 11, { { C(60, 60, 110), 2.2, 3 }, { C(110, 60, 60), 2.2, 3 }, { white, 1.6, 2 } }); skirt(b, 2, 0.6, p)
  for k = 0, 2 do Pr.crate(p, fa(c, "F", 2.4 + (k % 2) * 2.1, 1.6 + math.floor(k / 2) * 0.01, k * 6) * CF(0, math.floor(k / 2) * 2.0, 0), 1.9) end
  for k = 0, 5 do cyl(p, "CandleBundle", 0.22, 1.3, fa(c, "F", 2.0 + (k % 3) * 0.35, 1.5) * CF(0, 2.55 + math.floor(k / 3) * 0.01, (math.floor(k / 3)) * 0.4), C(240, 232, 208), M.SmoothPlastic) end
  Pr.barrel(p, fa(ts, "F", 2.6, 1.5), C(84, 70, 60)); Pr.firewood(p, fa(c, "L", 0, 1.0), 4, 6); skirt(c, 2, 0.9, p); dirtAt(fa(c, "F", -2.4, 3), 2)
end
do  -- the doctor and the sexton
  local b, p, c = B("Doctor"), G("PDoctor", D), B("Sexton")
  picket(p, { lp(b, -7, -5.5), lp(b, -7, -8.6), lp(b, -2.4, -8.6) }, C(28, 30, 34), 3.2); picket(p, { lp(b, 2.4, -8.6), lp(b, 7, -8.6), lp(b, 7, -5.5) }, C(28, 30, 34), 3.2)   -- iron railings
  Pr.planter(p, fa(b, "F", -2.4, 1.0), { white, white }, 1.4); Pr.planter(p, fa(b, "F", 2.4, 1.0), { white, white }, 1.4); stones(p, { lp(b, 0, -8), lp(b, 0, -6) })
  Pr.cart(p, fa(b, "R", 0, 4, 90)); Pr.bench(p, fa(b, "L", 0, 1.4, 180)); skirt(b, 1, 0.5, p)                    -- his gig at the side, ready
  Pr.tool(p, fa(c, "F", 4.6, 0.9), "spade"); Pr.tool(p, fa(c, "F", 5.3, 0.9), "spade"); Pr.barrow(p, fa(c, "F", 0, 4, 60))
  Pr.sawhorse(p, fa(c, "L", -1, 3.4, 90)); Pr.sawhorse(p, fa(c, "L", 2.4, 3.4, 90)); P(p, "CoffinBoards", V(2.2, 0.3, 6.6), fa(c, "L", 0.7, 3.4, 90) * CF(0, 2.8, 0) * A(0, rad(90), 0), C(190, 150, 100), M.WoodPlanks)   -- his other trade
  Pr.veg(p, bl(c, 0, 9, 0), 3, 4, { 1, 3, 1 }); skirt(c, 2, 1, p)
end
do  -- the washerwoman, the clockmender, the bellringer
  local b, p = B("Washerwoman"), G("PWasher", D)
  for k = 0, 2 do Pr.washline(p, bl(b, -1 + k * 0.5, 9 + k * 4.4, k * 4 - 4), 15, { { white, 2.8, 3.2 }, { white, 2.8, 3.2 }, { ({ blue, red, yel })[k + 1], 1.6, 2 }, { white, 2, 2.4 }, { C(84, 110, 96), 1.8, 2.6 }, { white, 2.8, 3.2 } }, 7) end   -- the whole town's washing
  cyl(p, "Copper", 3, 2.4, fa(b, "B", -4.6, 2.2) * CF(0, 1.2, 0), C(170, 110, 70), M.Metal); P(p, "Mangle", V(1.6, 3.2, 1.0), fa(b, "B", -1.4, 1.2) * CF(0, 1.6, 0), C(60, 80, 70), M.Metal)
  basket(p, fa(b, "F", 1, 2.4, 20)); basket(p, fa(b, "F", 3.4, 2.0, -10), C(160, 190, 230)); basket(p, fa(b, "B", 3, 3, 30)); Pr.barrel(p, fa(b, "F", -6.2, 1.4)); skirt(b, 2, 0.8, p); dirtAt(fa(b, "F", -4, 3), 2)
  local c, q = B("Clockmender"), G("PClock", D)
  cyl(q, "SundialPost", 0.9, 2.8, fa(c, "F", 2.4, 5) * CF(0, 1.4, 0), C(150, 148, 140), M.Slate); cyl(q, "SundialPlate", 1.8, 0.15, fa(c, "F", 2.4, 5) * CF(0, 2.9, 0), brass, M.Metal); P(q, "Gnomon", V(0.08, 0.7, 1.0), fa(c, "F", 2.4, 5) * CF(0, 3.3, 0), brass, M.Metal)
  Pr.bench(q, fa(c, "F", 2.2, 1.4, 180)); P(q, "ClockCase", V(1.3, 4.6, 1.0), fa(c, "F", -4, 1.0) * CF(0, 2.3, 0), C(84, 52, 36), M.Wood); cyl(q, "CaseDial", 0.9, 0.1, fa(c, "F", -4, 1.55) * CF(0, 3.8, 0) * A(rad(90), 0, 0), C(240, 232, 208), M.SmoothPlastic)   -- a long-case clock waiting for its owner
  stoneWall(q, { lp(c, -5.5, -5.5), lp(c, -5.5, -9), lp(c, -3.8, -9) }, 2.2); Pr.firewood(q, fa(c, "R", 0, 1.0), 3, 4); skirt(c, 2, 0.7, q)
  local d, r = B("Bellringer"), G("PBell", D)
  Pr.firewood(r, fa(d, "L", 0, 1.0), 3, 5); Pr.bench(r, fa(d, "F", -2, 1.4, 180)); cyl(r, "RopeCoil", 1.6, 0.5, fa(d, "F", 4.4, 1.2) * CF(0, 0.25, 0), C(200, 190, 160), M.Fabric)
  Pr.veg(r, bl(d, 0, 8.6, 0), 3, 4, { 2, 1, 3 }); picket(r, { lp(d, -6, 5), lp(d, -6, 12), lp(d, 6, 12), lp(d, 6, 5) }, C(150, 120, 90), 2.8); skirt(d, 2, 0.8, r)
end
do  -- the woodcutter, the toll house, the miller's cottage
  local b, p = B("Woodcutter"), G("PWood", D)
  Pr.firewood(p, fa(b, "F", 3, 3.4, 180), 5, 9); Pr.firewood(p, fa(b, "R", 0, 1.0), 4, 6); Pr.sawhorse(p, fa(b, "F", -3, 5, 30)); cyl(p, "LogOnHorse", 1.1, 5, fa(b, "F", -3, 5, 30) * CF(0, 3.2, 0) * A(0, 0, rad(90)), C(110, 80, 52), M.Wood)
  for k = 0, 4 do cyl(p, "Trunk", 1.5, 11, fa(b, "L", -1 + (k % 3) * 1.6, 4 + math.floor(k / 3) * 0.8, 90) * CF(0, 0.8 + math.floor(k / 3) * 1.3, 0) * A(0, 0, rad(90)), C(96, 70, 46), M.Wood) end
  Pr.cart(p, fa(b, "L", 0, 5, 90)); dirtAt(fa(b, "F", 0, 4), 3); skirt(b, 3, 1.2, p)
  local t, q = B("TollHouse"), G("PToll", D)
  local gpst = fa(t, "F", 0, 6.2); P(q, "TollPost", V(0.8, 5, 0.8), gpst * CF(0, 2.5, 0), white, M.Wood); P(q, "TollBar", V(0.4, 0.4, 13), gpst * CF(0, 4.6, 0) * A(rad(64), 0, 0) * CF(0, 0, -6), white, M.Wood)   -- the bar, raised for the night
  for k = 0, 2 do P(q, "BarStripe", V(0.42, 0.42, 1.6), gpst * CF(0, 4.6, 0) * A(rad(64), 0, 0) * CF(0, 0, -3 - k * 3.6), red, M.Wood) end
  Pr.bench(q, fa(t, "F", 2.6, 1.4, 180)); Pr.barrel(q, fa(t, "L", 0, 1.4)); skirt(t, 2, 0.8, q)
  local m, r = B("MillerCottage"), G("PMiller", D)
  Pr.sacks(r, fa(m, "F", -5.4, 1.8, 10), 3); picket(r, { lp(m, -8, -4.5), lp(m, -8, -9.6), lp(m, 1.2, -9.6) }, C(206, 200, 184), 2.6); Pr.washline(r, bl(m, 0, 8.4, 0), 10, { { white, 2, 2.4 }, { C(214, 200, 170), 2.2, 3 }, { blue, 1.4, 1.6 } }, 6.6)
  Pr.planter(r, fa(m, "F", -2.6, 1.0), { yel, red, yel }, 3.4); skirt(m, 2, 0.7, r)
end
return "dress4: " .. #D:GetDescendants() .. " instances"
