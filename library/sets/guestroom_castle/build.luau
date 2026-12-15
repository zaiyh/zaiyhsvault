-- Castle guest room (Shield Summon s10-s23, 2026-12-15): Theo's room high in a tower. Plaster walls over an oak
-- wainscot, beamed ceiling, plank floor + rug, four-poster bed (shield leans by it: story prop, placed by the shots),
-- table by the window with soup, bread and Vera's sewing basket (clue 3), fireplace with particle fire, wardrobe,
-- chest, shelves, wash stand. The big window looks down on the town (kit houses + castle wall), so it's a world.
-- Origin O = floor top. Room x -13..13, z -10..10, height 14. Window on -Z wall, door on +Z wall, fire on -X wall.
local O = Vector3.new(23000, 40, 0)
local old = workspace:FindFirstChild("SetGuestRoom"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetGuestRoom"; root.Parent = workspace
-- @helpers
local plaster, oak, oakDark, stone = C(214, 200, 176), C(116, 80, 50), C(78, 52, 34), C(150, 140, 128)
local cloth, clothDark, linen, iron = C(112, 40, 44), C(80, 26, 30), C(226, 216, 196), C(50, 48, 48)
local W, D, H = 13, 10, 14

-- ===== shell =====
local sh = G("Shell")
P(sh, "Floor", V(W * 2, 1, D * 2), CF(at(0, 0, -0.5)), oak, M.WoodPlanks)
for x = -W + 1, W - 1, 2 do P(sh, "Board", V(0.08, 0.05, D * 2), CF(at(x, 0, 0.01)), oakDark, M.Wood) end
P(sh, "Ceiling", V(W * 2, 1, D * 2), CF(at(0, 0, H + 0.5)), plaster, M.Plaster)
for x = -W + 3, W - 3, 5 do P(sh, "Beam", V(1, 1.2, D * 2), CF(at(x, 0, H - 0.6)), oakDark, M.Wood) end
-- walls: -Z with the big window, +Z with the door, +-X plain (fireplace on -X)
wall(sh, "WallN", CF(at(0, -D, 0)), W * 2, H, 1, { { -4, 4, 3.2, 11.5 } }, plaster, M.Plaster)
wall(sh, "WallS", CF(at(0, D, 0)) * CFrame.Angles(0, math.pi, 0), W * 2, H, 1, { { 5, 9, 0, 8 } }, plaster, M.Plaster)
wall(sh, "WallW", CF(at(-W, 0, 0)) * CFrame.Angles(0, math.pi / 2, 0), D * 2, H, 1, {}, plaster, M.Plaster)
wall(sh, "WallE", CF(at(W, 0, 0)) * CFrame.Angles(0, -math.pi / 2, 0), D * 2, H, 1, {}, plaster, M.Plaster)
-- oak wainscot + rail, corner posts, skirting
for _, w in { { V(W * 2, 3.2, 0.3), CF(at(0, -D + 0.65, 1.6)) }, { V(W * 2, 3.2, 0.3), CF(at(0, D - 0.65, 1.6)) },
  { V(0.3, 3.2, D * 2), CF(at(-W + 0.65, 0, 1.6)) }, { V(0.3, 3.2, D * 2), CF(at(W - 0.65, 0, 1.6)) } } do
  P(sh, "Wainscot", w[1], w[2], oak, M.Wood)
  local rail = P(sh, "Rail", w[1] + V(0.1, -2.9, 0.1), w[2] * CF(0, 1.65, 0), oakDark, M.Wood)
end
for _, sx in { -1, 1 } do for _, sz in { -1, 1 } do P(sh, "Post", V(1, H, 1), CF(at(sx * (W - 0.9), sz * (D - 0.9), H / 2)), oakDark, M.Wood) end end
-- window: deep stone reveal, oak frame, leaded panes (thin bars, no glass part), seat cushion, curtains
local wg = G("Window", sh)
for _, s in { -1, 1 } do P(wg, "Reveal", V(0.6, 8.3, 1.4), CF(at(s * 4.3, -D, 7.35)), stone, M.Slate) end
P(wg, "Sill", V(9.2, 0.5, 2.2), CF(at(0, -D + 0.3, 3.0)), stone, M.Slate)
P(wg, "Seat", V(8, 0.6, 1.8), CF(at(0, -D + 1.4, 2.4)), cloth, M.Fabric)
P(wg, "Head", V(9.2, 0.6, 1.4), CF(at(0, -D, 11.6)), stone, M.Slate)
for x = -2.7, 2.7, 1.35 do P(wg, "Lead", V(0.12, 8.3, 0.12), CF(at(x, -D, 7.35)), iron, M.Metal) end
for y = 4.6, 11, 1.4 do P(wg, "LeadH", V(8, 0.12, 0.12), CF(at(0, -D, y)), iron, M.Metal) end
P(wg, "Mullion", V(0.45, 8.3, 0.5), CF(at(0, -D, 7.35)), oakDark, M.Wood)
P(wg, "Transom", V(8, 0.45, 0.5), CF(at(0, -D, 9.4)), oakDark, M.Wood)
for _, s in { -1, 1 } do
  P(wg, "Curtain", V(2.2, 10.6, 0.3), CF(at(s * 5.6, -D + 0.9, 7.0)), cloth, M.Fabric)
  P(wg, "Tieback", V(2.3, 0.3, 0.4), CF(at(s * 5.6, -D + 1.05, 6.0)), C(196, 156, 70), M.Fabric)
end
P(wg, "Rod", V(13, 0.25, 0.25), CF(at(0, -D + 0.9, 12.4)), iron, M.Metal)
-- door (+Z wall, x 5..9 in that wall's flipped frame = world x -9..-5)
P(sh, "Door", V(4, 8, 0.4), CF(at(-7, D - 0.3, 4)), oak, M.Wood)
for y = 1.5, 7, 2.6 do P(sh, "Strap", V(4, 0.3, 0.1), CF(at(-7, D - 0.55, y)), iron, M.Metal) end
ball(sh, "Ring", 0.5, CF(at(-5.6, D - 0.6, 4)), iron, M.Metal)
for _, s in { -1, 1 } do P(sh, "DoorFrame", V(0.5, 8.4, 0.9), CF(at(-7 + s * 2.2, D - 0.4, 4.2)), oakDark, M.Wood) end
P(sh, "DoorHead", V(4.9, 0.5, 0.9), CF(at(-7, D - 0.4, 8.2)), oakDark, M.Wood)
task.wait()

-- ===== fireplace (-X wall) =====
local fp = G("Fireplace", root)
P(fp, "Hearth", V(3, 0.4, 7), CF(at(-W + 2.1, 0, 0.2)), stone, M.Slate)
for _, s in { -1, 1 } do P(fp, "Jamb", V(1.6, 5, 1.2), CF(at(-W + 1.3, s * 3, 2.9)), stone, M.Cobblestone) end
P(fp, "Lintel", V(1.8, 1.2, 7.4), CF(at(-W + 1.4, 0, 6)), stone, M.Cobblestone)
P(fp, "Mantel", V(2.2, 0.5, 8.4), CF(at(-W + 1.6, 0, 6.85)), oakDark, M.Wood)
P(fp, "Breast", V(1.4, H - 7.1, 6), CF(at(-W + 1.2, 0, 7.1 + (H - 7.1) / 2)), stone, M.Cobblestone)
P(fp, "Back", V(0.4, 4.4, 4.8), CF(at(-W + 0.75, 0, 2.6)), C(40, 34, 30), M.Slate)
for k = -1, 1 do P(fp, "Log", V(0.6, 0.6, 3), CF(at(-W + 1.9 + k * 0.2, k * 0.5, 0.75 + math.abs(k) * 0.1)) * CFrame.Angles(0, rad(k * 20), 0), C(70, 46, 30), M.Wood) end
local embers = P(fp, "Embers", V(1.2, 0.15, 1.8), CF(at(-W + 2, 0, 0.55)), C(190, 70, 24), M.Neon); embers.CastShadow = false
fire(fp, CF(at(-W + 2, 0, 0.9)), 1.05, 1.8)
light(embers, C(255, 160, 90), 0.8, 16)
-- on the mantel: two pots, a small framed picture
cyl(fp, "Jar", 0.6, 0.9, CF(at(-W + 1.8, -3, 7.55)), C(110, 130, 150), M.Slate)
cyl(fp, "Jar", 0.5, 0.7, CF(at(-W + 1.8, 3.2, 7.45)), C(150, 96, 64), M.Slate)
P(fp, "Frame", V(0.2, 1.6, 2.2), CF(at(-W + 1.4, 0, 8.1)), C(196, 156, 70), M.Metal)
P(fp, "Picture", V(0.22, 1.2, 1.8), CF(at(-W + 1.42, 0, 8.1)), C(90, 120, 96), M.SmoothPlastic)
-- fire tools + log basket
for k = 0, 2 do P(fp, "Tool", V(0.15, 3, 0.15), CF(at(-W + 2.4, -4.4 - k * 0.35, 1.5)), iron, M.Metal) end
cyl(fp, "LogBasket", 1.8, 1.2, CF(at(-W + 2.6, 4.6, 0.6)), C(140, 104, 64), M.Fabric)
for k = 0, 2 do P(fp, "BasketLog", V(1.6, 0.5, 0.5), CF(at(-W + 2.6, 4.6 + (k - 1) * 0.5, 1.3)), C(96, 66, 42), M.Wood) end

-- ===== four-poster bed (+X wall, head against it) =====
local bd = G("Bed", root)
local bx, bz = W - 4.6, 3.2
P(bd, "Frame", V(7, 1.4, 5.4), CF(at(bx, bz, 1.4)), oakDark, M.Wood)
P(bd, "Mattress", V(6.6, 1, 5), CF(at(bx, bz, 2.6)), linen, M.Fabric)
P(bd, "Blanket", V(4.4, 0.35, 5.3), CF(at(bx - 1.2, bz, 3.15)), cloth, M.Fabric)
P(bd, "BlanketHem", V(0.3, 0.4, 5.32), CF(at(bx - 3.3, bz, 3.15)), C(196, 156, 70), M.Fabric)
P(bd, "Throw", V(1.6, 0.4, 5.4), CF(at(bx - 2.6, bz, 3.3)), C(60, 76, 96), M.Fabric)
for _, s in { -1, 1 } do P(bd, "Pillow", V(1.4, 0.7, 2.1), CF(at(bx + 2.5, bz + s * 1.2, 3.3)) * CFrame.Angles(0, 0, rad(-12)), C(236, 228, 212), M.Fabric) end
P(bd, "Headboard", V(0.5, 5, 5.6), CF(at(W - 1.0, bz, 3.4)), oakDark, M.Wood)
for k = -1, 1 do P(bd, "Carve", V(0.6, 1.8, 0.4), CF(at(W - 1.0, bz + k * 1.6, 4.6)), oak, M.Wood) end
for _, cx in { bx - 3.4, bx + 3.4 } do for _, s in { -1, 1 } do cyl(bd, "BedPost", 0.5, 11, CF(at(cx, bz + s * 2.6, 5.5)), oakDark, M.Wood) end end
P(bd, "Canopy", V(7.4, 0.4, 5.8), CF(at(bx, bz, 11)), clothDark, M.Fabric)
for _, s in { -1, 1 } do P(bd, "Drape", V(7, 3.5, 0.2), CF(at(bx, bz + s * 2.75, 9.1)), cloth, M.Fabric) end
for _, s in { -1, 1 } do P(bd, "TiedCurtain", V(0.8, 8, 0.8), CF(at(bx - 3.4, bz + s * 2.2, 6.6)), cloth, M.Fabric) end
-- chest at the foot of the bed, nightstand + oil lamp (low, warm, away from the white linen)
P(bd, "Chest", V(1.8, 1.8, 4.4), CF(at(bx - 4.6, bz, 0.9)), oak, M.Wood)
P(bd, "ChestLid", V(1.9, 0.3, 4.5), CF(at(bx - 4.6, bz, 1.95)), oakDark, M.Wood)
for _, s in { -1, 1 } do P(bd, "ChestBand", V(1.92, 1.82, 0.25), CF(at(bx - 4.6, bz + s * 1.5, 0.9)), iron, M.Metal) end
P(bd, "Nightstand", V(2, 2.4, 2), CF(at(W - 1.9, bz - 4.3, 1.2)), oak, M.Wood)
cyl(bd, "LampBase", 0.6, 0.4, CF(at(W - 1.9, bz - 4.3, 2.6)), C(150, 110, 50), M.Metal)
local lampGlass = cyl(bd, "LampGlass", 0.5, 0.8, CF(at(W - 1.9, bz - 4.3, 3.2)), C(255, 190, 110), M.Neon); lampGlass.CastShadow = false
light(lampGlass, C(255, 190, 130), 0.5, 10)
task.wait()

-- ===== table by the window: soup, bread, Vera's sewing basket (clue 3) =====
local tb = G("Table", root)
local tx, tz = -4.5, -5
P(tb, "Top", V(5, 0.35, 3.2), CF(at(tx, tz, 3)), oak, M.Wood)
for _, sx in { -1, 1 } do for _, sz in { -1, 1 } do P(tb, "Leg", V(0.35, 2.8, 0.35), CF(at(tx + sx * 2.1, tz + sz * 1.2, 1.4)), oakDark, M.Wood) end end
P(tb, "Runner", V(4.6, 0.05, 1), CF(at(tx, tz, 3.2)), clothDark, M.Fabric)
for _, s in { -1, 1 } do   -- two soup bowls + spoons
  cyl(tb, "Bowl", 1.1, 0.4, CF(at(tx + s * 1.3, tz + 0.4, 3.38)), C(176, 150, 120), M.Slate)
  cyl(tb, "Soup", 0.9, 0.05, CF(at(tx + s * 1.3, tz + 0.4, 3.6)), C(190, 120, 60), M.SmoothPlastic)
  P(tb, "Spoon", V(0.12, 0.06, 0.9), CF(at(tx + s * 1.3 + 0.7, tz + 0.4, 3.22)), C(170, 166, 160), M.Metal)
end
P(tb, "Board", V(1.6, 0.15, 1), CF(at(tx, tz - 0.6, 3.25)), C(150, 110, 70), M.Wood)
ball(tb, "Bread", 0.65, CF(at(tx, tz - 0.6, 3.55)) , C(196, 140, 80), M.Sand)
cyl(tb, "Jug", 0.6, 1, CF(at(tx - 2, tz - 0.8, 3.7)), C(130, 150, 170), M.Slate)
-- sewing basket: wicker, lid ajar, spools, a needle cushion
local sb = G("SewingBasket", tb)
cyl(sb, "Basket", 1.3, 0.7, CF(at(tx + 1.8, tz - 0.9, 3.55)), C(170, 130, 80), M.Fabric)
P(sb, "Lid", V(1.3, 0.12, 1.3), CF(at(tx + 1.8, tz - 1.3, 4.05)) * CFrame.Angles(rad(35), 0, 0), C(150, 112, 70), M.Fabric)
for k, col in { C(180, 40, 40), C(60, 90, 160), C(220, 210, 180) } do
  cyl(sb, "Spool", 0.3, 0.4, CF(at(tx + 1.6 + k * 0.2, tz - 0.8, 4.0)), col, M.Fabric)
end
ball(sb, "Cushion", 0.5, CF(at(tx + 2.4, tz - 0.4, 3.45)), C(160, 40, 60), M.Fabric)
-- two chairs
for _, s in { -1, 1 } do
  local cx = tx + s * 3.2
  P(tb, "Seat", V(1.8, 0.3, 1.8), CF(at(cx, tz, 1.9)), oak, M.Wood)
  P(tb, "ChairBack", V(0.3, 2.6, 1.8), CF(at(cx + s * 0.8, tz, 3.3)), oakDark, M.Wood)
  for _, a in { -0.7, 0.7 } do for _, b in { -0.7, 0.7 } do P(tb, "ChairLeg", V(0.25, 1.8, 0.25), CF(at(cx + a, tz + b, 0.9)), oakDark, M.Wood) end end
end
-- rug under the table and bed area
P(root, "Rug", V(9, 0.06, 6), CF(at(-1, 0.5, 0.04)), C(130, 52, 44), M.Fabric)
P(root, "RugBorder", V(8.2, 0.07, 5.2), CF(at(-1, 0.5, 0.05)), C(170, 120, 60), M.Fabric)
P(root, "RugCentre", V(7.6, 0.08, 4.6), CF(at(-1, 0.5, 0.06)), C(110, 40, 38), M.Fabric)

-- ===== wardrobe, shelves, wash stand, sword hooks (empty: Theo's weapon is the shield) =====
local fu = G("Furniture")
P(fu, "Wardrobe", V(2.6, 9, 5), CF(at(W - 2, -6.6, 4.5)), oak, M.Wood)
P(fu, "WardrobeTop", V(3, 0.6, 5.6), CF(at(W - 2, -6.6, 9.3)), oakDark, M.Wood)
P(fu, "Split", V(0.1, 8, 0.15), CF(at(W - 3.32, -6.6, 4.6)), oakDark, M.Wood)
for _, s in { -1, 1 } do ball(fu, "Knob", 0.35, CF(at(W - 3.4, -6.6 + s * 0.4, 4.6)), C(196, 156, 70), M.Metal) end
for k = 0, 2 do   -- shelf of books on the -X wall beside the fireplace
  local y = 6 + k * 1.8
  P(fu, "Shelf", V(1.2, 0.2, 4), CF(at(-W + 1.2, -7, y)), oakDark, M.Wood)
  local z = -8.6
  while z < -5.4 do local bw = rnd:NextNumber(0.25, 0.5)
    P(fu, "Book", V(0.9, rnd:NextNumber(0.9, 1.4), bw), CF(at(-W + 1.25, z + bw / 2, y + 0.7)), ({ C(110, 40, 40), C(50, 70, 110), C(70, 90, 60), C(150, 120, 70) })[rnd:NextInteger(1, 4)], M.Fabric)
    z += bw + 0.05 end
end
P(fu, "WashStand", V(2.2, 3, 1.8), CF(at(-W + 1.8, 7, 1.5)), oak, M.Wood)
cyl(fu, "Basin", 1.6, 0.4, CF(at(-W + 1.8, 7, 3.2)), C(200, 196, 186), M.Slate)
cyl(fu, "Pitcher", 0.6, 1.1, CF(at(-W + 1.6, 7.5, 3.8)), C(200, 196, 186), M.Slate)
P(fu, "Mirror", V(0.15, 2.4, 1.8), CF(at(-W + 0.6, 7, 5.8)), C(150, 160, 170), M.Glass).Reflectance = 0.4
P(fu, "MirrorFrame", V(0.12, 2.8, 2.2), CF(at(-W + 0.55, 7, 5.8)), oakDark, M.Wood)
-- tapestry of the kingdom's crest above the bed
P(fu, "Tapestry", V(0.2, 4, 3.4), CF(at(W - 0.6, bz, 8.6)), C(40, 60, 100), M.Fabric)
P(fu, "Crest", V(0.22, 1.8, 1.4), CF(at(W - 0.62, bz, 8.8)), C(196, 156, 70), M.Fabric)
P(fu, "TapRod", V(0.3, 0.3, 4), CF(at(W - 0.6, bz, 10.7)), iron, M.Metal)
task.wait()

-- ===== outside: tower wall, then the town far below (kit houses) under the window =====
local out = G("Outside")
P(out, "TowerWall", V(40, 60, 2), CF(at(0, -D - 1.5, -30.8)), C(140, 130, 118), M.Cobblestone)   -- outer face of the tower
-- the town starts at the castle's foot (world y 0 = 40 below the room) and runs out to hills that close the horizon
P(out, "Ground", V(900, 2, 700), CF(at(0, -380, -41)), C(96, 108, 78), M.Grass)
local KIT = game.ServerStorage:FindFirstChild("SetKit")
local names = { "TownhouseB", "TownhouseC", "Cottage", "TownhouseB" }
if KIT then
  for row = 0, 7 do for k = -9, 9 do
    if rnd:NextNumber() < 0.85 then
      local m = KIT[names[(row * 3 + k) % 4 + 1]]:Clone()
      m:PivotTo(CF(at(k * 17 + rnd:NextNumber(-3, 3), -46 - row * 19 - rnd:NextNumber(0, 4), -40)) * CFrame.Angles(0, rad(rnd:NextInteger(0, 3) * 90), 0))
      m.Parent = out
    end
  end task.wait() end
  for k = -6, 6 do local m = KIT.CastleWall:Clone(); m:ScaleTo(1.6); m:PivotTo(CF(at(k * 32, -34, -40))); m.Parent = out end
  for _, tx in { -150, -60, 40, 130 } do local m = KIT.BigPine:Clone(); m:PivotTo(CF(at(tx, -220, -40))); m.Parent = out end
end
for k = -4, 4 do   -- rolling hills: overlapping grass balls rising above the eye line, then a far blue ridge
  ball(out, "Hill", rnd:NextNumber(150, 220), CF(at(k * 110, -330 - rnd:NextNumber(0, 40), -110)), C(104 + rnd:NextInteger(-8, 8), 118, 88), M.Grass)
end
for k = -3, 3 do ball(out, "Ridge", 300, CF(at(k * 190, -520, -60)), C(120, 136, 150), M.Slate) end
return "SetGuestRoom built: " .. #root:GetDescendants() .. " instances"
