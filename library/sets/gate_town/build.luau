-- Castle gate + town street (Shield Summon s43-s45, 2026-12-15): guards drag Theo out under the portcullis and down a
-- cobbled street of timber-framed houses while the crowd throws rotten fruit. Overcast, cold.
-- Origin O = street level. Gatehouse at z 0 (town side +Z), curtain walls along x, castle courtyard behind (-Z).
-- Street x -6..6 from z 8 to 150; market square z 40..76 widens to x +-22 (fountain, stalls, carts).
local O = Vector3.new(26000, 0, 0)
local old = workspace:FindFirstChild("SetGateTown"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetGateTown"; root.Parent = workspace
-- @helpers
local stone, stoneDark, stoneLight = C(140, 134, 124), C(104, 98, 92), C(168, 160, 146)
local oak, oakDark, iron = C(108, 74, 46), C(66, 44, 30), C(44, 42, 42)
local red, gold, blue = C(132, 32, 36), C(200, 160, 70), C(48, 66, 110)
local plasterCols = { C(222, 210, 186), C(206, 196, 176), C(196, 184, 160), C(214, 200, 168), C(190, 196, 196) }
local roofCols = { C(96, 60, 46), C(80, 74, 72), C(110, 70, 50), C(70, 64, 66) }

-- ===== ground: cobbles + gutters =====
local gr = G("Ground")
P(gr, "Base", V(600, 2, 500), CF(at(0, 80, -1)), C(96, 104, 80), M.Grass)
P(gr, "Street", V(14, 0.3, 150), CF(at(0, 80, 0.05)), C(120, 114, 106), M.Cobblestone)
P(gr, "Square", V(46, 0.32, 38), CF(at(0, 58, 0.06)), C(126, 120, 110), M.Cobblestone)
P(gr, "Court", V(70, 0.3, 40), CF(at(0, -24, 0.05)), C(130, 124, 116), M.Cobblestone)
for _, s in { -1, 1 } do P(gr, "Gutter", V(0.8, 0.32, 150), CF(at(s * 5.6, 80, 0.07)), C(80, 78, 74), M.Slate) end
-- (puddles + fruit splats tried 2026-12-15: they read as coins/confetti; the throw shot adds its own mess)
task.wait()

-- ===== gatehouse: twin round-fronted towers, arched passage, portcullis (half raised), open oak gates =====
local gh = G("Gatehouse")
for _, s in { -1, 1 } do
  local tx = s * 11
  P(gh, "Tower", V(12, 34, 14), CF(at(tx, 0, 17)), stone, M.Cobblestone)
  cyl(gh, "TowerFront", 12, 34, CF(at(tx, 7, 17)), stone, M.Cobblestone)
  P(gh, "Plinth", V(13.5, 3, 15.5), CF(at(tx, 0, 1.5)), stoneDark, M.Slate)
  for k = -2, 2 do   -- crenellations on the tower
    P(gh, "Merlon", V(2, 3, 1.4), CF(at(tx + k * 2.6, 13, 35.5)), stoneLight, M.Slate)
  end
  P(gh, "Parapet", V(13, 1.2, 15), CF(at(tx, 0, 34.6)), stoneLight, M.Slate)
  for _, y in { 12, 22 } do   -- arrow slits + string course
    P(gh, "Slit", V(0.7, 3.4, 0.3), CF(at(tx, 13.05, y)), C(20, 20, 22), M.SmoothPlastic)
    P(gh, "Course", V(12.4, 0.6, 0.6), CF(at(tx, 13, y - 3)), stoneLight, M.Slate)
  end
  -- banner hanging on the tower front
  P(gh, "Banner", V(4, 12, 0.25), CF(at(tx, 13.3, 21)), red, M.Fabric)
  P(gh, "BannerCrest", V(2, 3, 0.27), CF(at(tx, 13.32, 22.5)), gold, M.Fabric)
  P(gh, "BannerPole", V(5, 0.35, 0.35), CF(at(tx, 13.5, 27.2)), iron, M.Metal)
  -- iron torch beside the arch
  local head = cyl(gh, "TorchHead", 0.6, 0.3, CF(at(s * 6.6, 12.6, 10.4)), C(190, 80, 30), M.Neon); head.CastShadow = false
  cyl(gh, "TorchCup", 0.8, 0.6, CF(at(s * 6.6, 12.6, 10)), iron, M.Metal)
  fire(gh, CF(at(s * 6.6, 12.6, 10.5)), 0.6, 0.7); light(head, C(255, 190, 130), 0.5, 14)
end
-- the passage block over the arch
P(gh, "ArchBlock", V(10, 14, 14), CF(at(0, 0, 23)), stone, M.Cobblestone)
for k = -3, 3 do P(gh, "Merlon", V(1.2, 2.6, 1.4), CF(at(k * 1.4, 6.3, 31.3)), stoneLight, M.Slate) end
P(gh, "ArchParapet", V(10, 1.2, 1.2), CF(at(0, 6.3, 30.4)), stoneLight, M.Slate)
for _, s in { -1, 1 } do P(gh, "PassageWall", V(1, 16, 14), CF(at(s * 5, 0, 8)), stoneDark, M.Cobblestone) end
P(gh, "PassageRoof", V(10, 1, 14), CF(at(0, 0, 16.5)), stoneDark, M.Slate)
-- arch voussoirs over the opening (a ring of wedges)
for i = 0, 8 do
  local a = math.pi * i / 8
  P(gh, "Voussoir", V(1.6, 1.4, 1.2), CFrame.new(at(math.cos(a) * 4.6, 7.1, 11 + math.sin(a) * 4.6)) * CFrame.Angles(0, 0, a - math.pi / 2), stoneLight, M.Slate)
end
P(gh, "Keystone", V(1.4, 2, 1.4), CF(at(0, 7.2, 15.8)), stoneLight, M.Slate)
-- portcullis: iron grid with spikes, raised so its teeth hang 2 studs above the guards' heads
local pc = G("Portcullis", gh)
for x = -3.6, 3.6, 1.2 do P(pc, "Bar", V(0.35, 9, 0.35), CF(at(x, 4, 13.5)), iron, M.Metal); Wd(pc, "Spike", V(0.35, 0.8, 0.35), CF(at(x, 4, 8.6)) * CFrame.Angles(math.pi, 0, 0), iron, M.Metal) end
for y = 9.5, 17, 1.5 do P(pc, "Rail", V(8, 0.35, 0.35), CF(at(0, 4, y)), iron, M.Metal) end
-- open oak gates folded against the passage walls
for _, s in { -1, 1 } do
  P(gh, "Gate", V(0.6, 9, 4.6), CF(at(s * 4.2, 1.5, 4.6)), oak, M.WoodPlanks)
  for y = 1.5, 8, 2 do P(gh, "GateBand", V(0.65, 0.35, 4.6), CF(at(s * 4.2, 1.5, y)), iron, M.Metal) end
end
-- curtain walls out to both sides, with a wall walk and merlons
for _, s in { -1, 1 } do
  P(gh, "CurtainWall", V(60, 24, 6), CF(at(s * 47, -2, 12)), stone, M.Cobblestone)
  for x = 19, 76, 3 do P(gh, "Merlon", V(1.6, 2.4, 1.2), CF(at(s * x, 0.7, 25.2)), stoneLight, M.Slate) end
  P(gh, "WallBase", V(60, 2, 7.4), CF(at(s * 47, -2, 1)), stoneDark, M.Slate)
  cyl(gh, "CornerTower", 14, 34, CF(at(s * 78, -2, 17)), stone, M.Cobblestone)
  Wd(gh, "TowerRoof", V(15, 10, 15), CF(at(s * 78, -2, 39)), C(70, 64, 70), M.Slate)
end
-- the castle keep rising behind the gate (so wides from the town see the castle)
P(gh, "Keep", V(40, 60, 30), CF(at(0, -48, 30)), stoneLight, M.Cobblestone)
for x = -18, 18, 3 do P(gh, "KeepMerlon", V(1.8, 2.6, 1.4), CF(at(x, -33.4, 61.3)), stoneLight, M.Slate) end
for _, wx in { -10, 0, 10 } do for _, wy in { 30, 42, 52 } do P(gh, "KeepWindow", V(2, 4, 0.3), CF(at(wx, -32.9, wy)), C(30, 28, 30), M.SmoothPlastic) end end
for _, s in { -1, 1 } do cyl(gh, "Spire", 10, 50, CF(at(s * 18, -40, 40)), stone, M.Cobblestone); Wd(gh, "SpireRoof", V(11, 14, 11), CF(at(s * 18, -40, 72)), blue, M.Slate) end
task.wait()

-- ===== timber-framed townhouse =====
local signs = { "BAKER", "SMITH", "THE RED BOAR", "TAILOR", "APOTHECARY", "CANDLES", "COBBLER", "GROCER" }
local si = 0
local function townhouse(cx, cz, side, w, i)
  -- side +1: house on +X, its front faces -X (toward the street); frame F: +z toward the street
  local F = CF(at(cx, cz, 0)) * CFrame.Angles(0, side > 0 and -math.pi / 2 or math.pi / 2, 0)
  local h = G("Townhouse", root)
  local D, pc, rc = 10, plasterCols[i % #plasterCols + 1], roofCols[i % #roofCols + 1]
  P(h, "Ground", V(w, 8, D), F * CF(0, 4, -D / 2), stoneLight, M.Cobblestone)
  P(h, "Upper", V(w + 0.8, 9, D + 0.8), F * CF(0, 12.5, -D / 2 + 0.4), pc, M.Plaster)   -- jettied out over the street
  P(h, "Jetty", V(w + 1, 0.8, 1.2), F * CF(0, 8.2, 0.4), oakDark, M.Wood)
  -- timber frame on the upper storey: posts, a rail, cross braces
  for x = -w / 2 + 0.3, w / 2 - 0.2, w / 4 do P(h, "Post", V(0.5, 9, 0.3), F * CF(x, 12.5, 0.85), oakDark, M.Wood) end
  P(h, "Rail", V(w + 0.8, 0.45, 0.3), F * CF(0, 12.5, 0.85), oakDark, M.Wood)
  P(h, "TopBeam", V(w + 0.8, 0.5, 0.3), F * CF(0, 16.8, 0.85), oakDark, M.Wood)
  for k = 0, 1 do local bx = -w / 2 + w / 8 + k * w * 3 / 4
    P(h, "Brace", V(0.35, 5.2, 0.25), F * CF(bx, 10.6, 0.88) * CFrame.Angles(0, 0, rad(k == 0 and 35 or -35)), oakDark, M.Wood) end
  -- windows with shutters + flower boxes (upper), shop front or door (ground)
  for _, wx in { -w / 4, w / 4 } do
    P(h, "Win", V(2, 2.6, 0.3), F * CF(wx, 14.6, 0.9), C(40, 46, 52), M.Glass).Reflectance = 0.2
    for _, s in { -1, 1 } do P(h, "Shutter", V(1, 2.8, 0.2), F * CF(wx + s * 1.6, 14.6, 0.95) * CFrame.Angles(0, rad(s * 25), 0), ({ C(70, 100, 80), C(110, 60, 50), C(60, 80, 110) })[i % 3 + 1], M.Wood) end
    P(h, "FlowerBox", V(2.4, 0.6, 0.7), F * CF(wx, 13, 1.2), oak, M.Wood)
    for j = -1, 1 do ball(h, "Flower", 0.55, F * CF(wx + j * 0.7, 13.5, 1.2), ({ C(200, 60, 70), C(230, 200, 80), C(200, 120, 200) })[(i + j + 2) % 3 + 1], M.Fabric) end
  end
  local shop = i % 2 == 0
  if shop then
    si += 1
    P(h, "ShopWin", V(w * 0.45, 3, 0.3), F * CF(-w / 5, 3.6, 0.1), C(60, 56, 50), M.Glass).Reflectance = 0.15
    P(h, "ShopSill", V(w * 0.5, 0.4, 1), F * CF(-w / 5, 1.9, 0.4), oak, M.Wood)
    for j = 0, 3 do cyl(h, "Ware", 0.6, 0.6, F * CF(-w / 5 - 1.2 + j * 0.8, 2.4, 0.5), ({ C(196, 140, 80), C(160, 120, 80), C(200, 180, 120) })[j % 3 + 1], M.Sand) end
    P(h, "Awning", V(w * 0.55, 0.25, 2.4), F * CF(-w / 5, 5.6, 1.3) * CFrame.Angles(rad(-18), 0, 0), ({ C(150, 50, 46), C(60, 90, 70), C(170, 140, 70) })[i % 3 + 1], M.Fabric)
    -- hanging sign on an iron bracket
    P(h, "SignArm", V(0.25, 0.25, 3), F * CF(w / 2 - 0.6, 9.2, 1.6), iron, M.Metal)
    sign(h, signs[(si - 1) % #signs + 1], V(0.2, 1.2, 2.4), F * CF(w / 2 - 0.6, 8.2, 2.4), C(110, 76, 48), C(236, 220, 180), Enum.NormalId.Right)
  end
  P(h, "Door", V(2.6, 5.6, 0.3), F * CF(shop and w / 4 or 0, 2.8, 0.1), oak, M.WoodPlanks)
  P(h, "DoorLintel", V(3.2, 0.5, 0.5), F * CF(shop and w / 4 or 0, 5.8, 0.2), oakDark, M.Wood)
  P(h, "Step", V(3, 0.4, 0.9), F * CF(shop and w / 4 or 0, 0.2, 0.5), stoneDark, M.Slate)
  -- steep gable roof running along the street + chimney
  for _, s in { -1, 1 } do
    Wd(h, "Roof", V(w + 1.4, 6, D / 2 + 1.4), F * CF(0, 20, -D / 2 + s * (D / 4 + 0.7)) * CFrame.Angles(0, s > 0 and 0 or math.pi, 0), rc, M.Slate)
  end
  P(h, "Ridge", V(w + 1.6, 0.4, 0.7), F * CF(0, 23.1, -D / 2), rc, M.Slate)
  P(h, "Chimney", V(1.6, 5, 1.6), F * CF(w / 3, 23, -D / 2 - 1.5), stoneDark, M.Cobblestone)
  if i % 4 == 0 then   -- thin pale chimney smoke (the default smoke is the burning-village black)
    local _, e = smoke(h, F * CF(w / 3, 25.6, -D / 2 - 1.5), 0.8, V(-0.3, 0, 0.15))
    e.Rate = 4; e.Color = ColorSequence.new(C(150, 146, 142), C(190, 188, 186)); e.Transparency = NS(0.4, 0.6, 1)
  end
  -- side walls are seen from the square: timber posts + a small window on both gable ends
  for _, sx in { -1, 1 } do
    for z = -D + 0.6, -0.2, D / 3 do P(h, "SidePost", V(0.3, 9, 0.5), F * CF(sx * (w / 2 + 0.45), 12.5, z + 0.4), oakDark, M.Wood) end
    P(h, "SideWin", V(0.3, 2.2, 1.8), F * CF(sx * (w / 2 + 0.45), 14.6, -D / 2), C(40, 46, 52), M.Glass)
    P(h, "SideRail", V(0.3, 0.45, D + 0.8), F * CF(sx * (w / 2 + 0.45), 12.5, -D / 2 + 0.4), oakDark, M.Wood)
  end
  return h
end
local i = 0
for _, side in { -1, 1 } do
  local z = 9
  while z < 148 do
    local w = rnd:NextInteger(9, 13)
    local inSquare = z + w > 40 and z < 76
    local cx = inSquare and side * 28 or side * 12
    townhouse(cx, z + w / 2, side, w, i); i += 1
    z += w + 0.3
    if i % 4 == 0 then task.wait() end
  end
end
task.wait()

-- ===== market square: fountain, stalls with fruit (the crowd's ammunition), carts, barrels, crates =====
local mk = G("Market")
local KIT = game.ServerStorage:FindFirstChild("SetKit")
if KIT then local f = KIT.Fountain:Clone(); f:PivotTo(CF(at(0, 58, 0))); f.Parent = mk end
local fruitCols = { C(190, 50, 40), C(120, 150, 60), C(230, 170, 60), C(120, 70, 110), C(110, 90, 50) }
local function stall(x, z, yaw, col)
  local F = CF(at(x, z, 0)) * CFrame.Angles(0, rad(yaw), 0)
  local s = G("Stall", mk)
  P(s, "Counter", V(6, 2.8, 2.4), F * CF(0, 1.4, 0), oak, M.WoodPlanks)
  P(s, "Top", V(6.4, 0.3, 2.8), F * CF(0, 2.95, 0), oakDark, M.Wood)
  for _, sx in { -3, 3 } do for _, sz in { -1.3, 1.3 } do P(s, "Pole", V(0.3, 7, 0.3), F * CF(sx, 3.5, sz), oakDark, M.Wood) end end
  for k = 0, 5 do P(s, "Stripe", V(1, 0.25, 3.8), F * CF(-2.5 + k, 7.1, 0.3) * CFrame.Angles(rad(-12), 0, 0), (k % 2 == 0) and col or C(230, 224, 210), M.Fabric) end
  for k = 0, 2 do   -- crates of fruit on the counter
    local cx = -2 + k * 2
    P(s, "Crate", V(1.6, 0.8, 1.4), F * CF(cx, 3.5, 0), C(150, 112, 70), M.WoodPlanks)
    for a = 0, 3 do ball(s, "Fruit", 0.55, F * CF(cx - 0.5 + (a % 2) * 1, 4.05, -0.3 + math.floor(a / 2) * 0.6), fruitCols[(k + a) % #fruitCols + 1], M.SmoothPlastic) end
  end
end
stall(-14, 48, 90, C(150, 50, 46)); stall(14, 50, -90, C(60, 90, 70)); stall(-15, 66, 90, C(170, 140, 70)); stall(15, 68, -90, C(70, 80, 130))
local function cart(x, z, yaw)
  local F = CF(at(x, z, 0)) * CFrame.Angles(0, rad(yaw), 0)
  local c = G("Cart", mk)
  P(c, "Bed", V(4, 0.5, 6), F * CF(0, 2.4, 0), oak, M.WoodPlanks)
  for _, s in { -1, 1 } do P(c, "Side", V(0.3, 1.4, 6), F * CF(s * 1.85, 3.3, 0), oakDark, M.WoodPlanks)
    P(c, "Wheel", V(0.4, 3.6, 3.6), F * CF(s * 2.3, 1.8, 0.6) * CFrame.Angles(0, 0, 0), oakDark, M.Wood, Enum.PartType.Cylinder) end
  for _, s in { -1, 1 } do P(c, "Shaft", V(0.25, 0.25, 5), F * CF(s * 1, 2.2, 5)  * CFrame.Angles(rad(-10), 0, 0), oakDark, M.Wood) end
  for k = 1, 3 do P(c, "Sack", V(1.6, 1.2, 1.4), F * CF(rnd:NextNumber(-0.8, 0.8), 3.2, -2 + k * 1.3), C(176, 156, 120), M.Fabric) end
end
cart(-9, 30, 10); cart(18, 74, -70); cart(8, 110, 180)
if KIT then
  for k = 1, 18 do
    local m = KIT[(k % 2 == 0) and "Barrel" or "Crate"]:Clone()
    local sx = (k % 4 < 2) and -1 or 1
    m:PivotTo(CF(at(sx * rnd:NextNumber(6.4, 7.2), rnd:NextNumber(10, 145), 0)) * CFrame.Angles(0, rnd:NextNumber(0, 3), 0)); m.Parent = mk
  end
  for z = 20, 140, 40 do for _, s in { -1, 1 } do local m = KIT.LampPost:Clone(); m:PivotTo(CF(at(s * 6.6, z + (s > 0 and 12 or 0), 0))); m.Parent = mk end end
end
-- squashed fruit on the cobbles where the crowd stands (the shot will add the throws)
-- the street's far end turns a corner into more roofs + the town wall, so the long lens never sees empty land
P(root, "EndHouses", V(60, 22, 10), CF(at(0, 156, 11)), C(200, 188, 166), M.Plaster)
for k = -2, 2 do Wd(root, "EndRoof", V(12, 6, 10), CF(at(k * 12, 156, 25)), roofCols[(k + 3) % #roofCols + 1], M.Slate) end
for k = -4, 4 do ball(root, "Hill", rnd:NextNumber(140, 200), CF(at(k * 100, 300, -50)), C(110, 120, 100), M.Grass) end
return "SetGateTown built: " .. #root:GetDescendants() .. " instances"
