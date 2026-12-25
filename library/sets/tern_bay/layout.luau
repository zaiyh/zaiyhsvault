-- Tern Bay LAYOUT PASS (stage 3, "layout from Old Souls first"): PLAIN BLOCKS ONLY. This is what the first still zaiyh
-- sees is made of: land, sea, streets, and every building as a box with a roof in the right place and size. No
-- dressing, no windows, no interiors. Each block is replaced by a hand-built building after he has seen the layout.
-- The plots come from plots.py (the same list the paper map is drawn from), spliced in by run_bay.py:
-- @plots
local Lay = reset("Layout")
local tint = { shop = C(224, 196, 140), home = white, story = sky, com = C(196, 196, 210), shed = C(170, 148, 122) }
local qy = gy(0, 12)                                            -- the quay's real top
local n = 0
for _, p in PLOTS do
  local cf = plotCF(p)
  local m = G(p.name, Lay)
  P(m, "Body", V(p.w, p.h, p.d), cf * CF(0, p.h / 2, 0), tint[p.kind], M.SmoothPlastic)
  local rise = math.clamp(p.d * 0.3, 2.5, 6)
  Wd(m, "RoofF", V(p.w + 1, rise, p.d / 2 + 0.5), cf * CF(0, p.h + rise / 2, -p.d / 4 - 0.25), slate, M.Slate)
  Wd(m, "RoofB", V(p.w + 1, rise, p.d / 2 + 0.5), cf * CF(0, p.h + rise / 2, p.d / 4 + 0.25) * A(0, math.pi, 0), slate, M.Slate)
  if p.name ~= "ChapelTower" and p.name ~= "FishMarket" then P(m, "Door", V(2.6, 6.2, 0.3), cf * CF(0, 3.1, -p.d / 2 - 0.1), woodDark) end
  if p.kind == "shop" or p.name == "W3_Dunns" then                 -- sign band: bottom 8 studs up, 1.7 tall (read off his frame 00026)
    P(m, "SignBand", V(p.w - 2, 1.7, 0.3), cf * CF(0, 8.85, -p.d / 2 - 0.15), woodDark)
  end
  n += 1
end
-- pavements on the flat part of Shop Street: 3 wide each side, the fronts stand on their back edge
for _, e in { -1, 1 } do
  local y = gy(e * 9.5, 140)
  P(Lay, "Pavement", V(3, 0.5, 110), CF(W(e * 9.5, 143, y + 0.1)), stone, M.Concrete)
end
-- the sea wall along the top of the bank, open where Shop Street goes down
for _, s in { { -150, -11 }, { 11, 150 } } do
  local y = gy((s[1] + s[2]) / 2, 67)
  P(Lay, "SeaWall", V(s[2] - s[1], 3.4, 1.4), CF(W((s[1] + s[2]) / 2, 67, y + 1.7)), stone, M.Slate)
end
-- the steps from Shop Street up to High Row (a plain ramp here)
do
  local a, b = W(0, 199, gy(0, 199)), W(0, 217, gy(0, 217))
  P(Lay, "Steps", V(10, 0.6, (b - a).Magnitude), CFrame.lookAt((a + b) / 2, b), stone, M.Slate)
end
-- the pier: plank deck on piles, a T-head at the end
do
  local m = G("Pier", Lay)
  local len = -PIER.z0
  P(m, "Deck", V(PIER.x1 - PIER.x0, 0.8, len + 2), CF(W((PIER.x0 + PIER.x1) / 2, PIER.z0 / 2 + 1, qy - 0.4)), wood, M.WoodPlanks)
  local h = PIER.head
  P(m, "Head", V(h[2] - h[1], 0.8, h[4] - h[3]), CF(W((h[1] + h[2]) / 2, (h[3] + h[4]) / 2, qy - 0.4)), wood, M.WoodPlanks)
  for z = -6, PIER.z0, -11 do for _, x in { PIER.x0 + 0.6, PIER.x1 - 0.6 } do cyl(m, "Pile", 1.1, qy + 14, CF(W(x, z, (qy - 14) / 2 + 0.6)), woodDark, M.Wood) end end
end
-- the harbour clock: a stone tower at the pier's root, a face on each side
do
  local m = G("HarbourClock", Lay)
  local b = CF(W(CLOCK[1], CLOCK[2], qy))
  P(m, "Shaft", V(5, 16, 5), b * CF(0, 8, 0), stone, M.Slate)
  P(m, "Head", V(6, 5, 6), b * CF(0, 18.5, 0), cream, M.SmoothPlastic)
  P(m, "Cap", V(7, 1, 7), b * CF(0, 21.5, 0), slate, M.Slate)
end
-- boats as hull blocks; the one gap is Dad's mooring
for i, bt in BOATS do
  local big = bt[3] == "trawler"
  local along = math.abs(bt[1] - 41) < 20 and bt[2] < -8 and not big           -- beside the pier: bow to sea
  local sz = big and V(26, 6, 9) or (along and V(4.5, 2.2, 12) or V(12, 2.2, 4.5))
  P(Lay, "Boat" .. i, sz, CF(W(bt[1], bt[2], 0.6)), big and C(70, 140, 140) or white, M.Wood)
end
P(Lay, "EmptyMooring", V(5, 0.2, 13), CF(W(EMPTY_MOORING[1], EMPTY_MOORING[2], 0.3)), C(120, 190, 230), M.Neon).Transparency = 0.5
-- the lighthouse on the headland's tip
do
  local y = gy(LIGHTHOUSE[1], LIGHTHOUSE[2])
  cyl(Lay, "Lighthouse", 9, 34, CF(W(LIGHTHOUSE[1], LIGHTHOUSE[2], y + 17)), white, M.SmoothPlastic)
  cyl(Lay, "Lantern", 6, 5, CF(W(LIGHTHOUSE[1], LIGHTHOUSE[2], y + 36.5)), C(60, 70, 84), M.Glass)
end
-- back garden fences on High Row's north side, and the boy's bigger plot
local function fence(x0, x1, z0, z1)
  local y = gy((x0 + x1) / 2, (z0 + z1) / 2)
  for _, s in { { x0, x0, z0, z1 }, { x1, x1, z0, z1 }, { x0, x1, z1, z1 } } do
    P(Lay, "Fence", V(math.max(0.3, s[2] - s[1]), 3, math.max(0.3, s[4] - s[3])), CF(W((s[1] + s[2]) / 2, (s[3] + s[4]) / 2, y + 1.5)), wood, M.WoodPlanks)
  end
end
for _, x in { -126, -100, -74, -48, -22, 22, 48, 74 } do fence(x - 11, x + 11, 260, 298) end
fence(100, 142, 260, 299)
-- rulers: a 5-stud person standing at the marks the story uses (dark grey, never red)
for i, r in RULERS do
  local y = gy(r[1], r[2]); if r[2] < 0 then y = qy end
  P(Lay, "Person" .. i, V(2, 5, 1), CF(W(r[1], r[2], y + 2.5)), C(60, 62, 70), M.SmoothPlastic)
end
-- measured back from what was built, for layout-vs-old-souls.md
local street = 22                                              -- between the two shop front lines (x = -11 and +11)
return ("Tern Bay layout: %d building blocks; quay top %.1f; Shop Street %d between fronts (16 road + 3 + 3); terrace heights %.1f / %.1f / %.1f")
  :format(n, qy, street, gy(40, 140), gy(40, 250), gy(40, 345))
