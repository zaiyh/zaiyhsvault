-- Tower stairs + upper hall (Shield Summon s26-s33, 2026-12-15): the long upper hall Vera shows Theo at dusk
-- (portraits, runner rug, arrow slits with low orange light, iron torches with particle fire, suits of armour, side
-- tables) and, at its -Z end, the round tower with the spiral stair going down: where Vera checks both ways and "trips".
-- Origin O = hall floor top. Hall x -7..7, z -36..40, height 16. Tower centre (0, -48), radius 10, stair to y -26.
local O = Vector3.new(24000, 30, 0)
local old = workspace:FindFirstChild("SetStairs"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetStairs"; root.Parent = workspace
-- @helpers
local stone, stoneDark, stoneLight = C(150, 138, 120), C(110, 100, 88), C(176, 164, 144)
local oak, oakDark, iron = C(110, 76, 48), C(72, 48, 32), C(48, 46, 46)
local red, gold = C(132, 32, 36), C(200, 160, 70)
local HW, H, Z0, Z1 = 7, 16, -36, 40
local TX, TZ, TR = 0, -48, 10

-- ===== upper hall shell =====
local hl = G("Hall")
P(hl, "Floor", V(HW * 2, 1, Z1 - Z0), CF(at(0, (Z0 + Z1) / 2, -0.5)), stoneDark, M.Slate)
for z = Z0 + 2, Z1 - 2, 4 do for x = -HW + 2, HW - 2, 4 do
  P(hl, "Flag", V(3.9, 0.06, 3.9), CF(at(x, z, 0.01)), ((x + z) / 4 % 2 == 0) and stone or C(140, 128, 112), M.Slate)
end end
P(hl, "Ceiling", V(HW * 2, 1, Z1 - Z0), CF(at(0, (Z0 + Z1) / 2, H + 0.5)), stoneDark, M.Slate)
for z = Z0 + 6, Z1 - 4, 8 do   -- stone ribs across the vault + wall pilasters
  P(hl, "Rib", V(HW * 2, 1.2, 1.2), CF(at(0, z, H - 0.6)), stoneLight, M.Slate)
  for _, s in { -1, 1 } do P(hl, "Pilaster", V(1.2, H, 1.4), CF(at(s * (HW - 0.6), z, H / 2)), stoneLight, M.Slate) end
end
-- -X wall: arrow slits (dusk light in), +X wall: plain for portraits
local holes = {}
for z = Z0 + 10, Z1 - 8, 8 do table.insert(holes, { z - 0.55 - (Z0 + Z1) / 2, z + 0.55 - (Z0 + Z1) / 2, 4, 11 }) end
wall(hl, "WallW", CF(at(-HW, (Z0 + Z1) / 2, 0)) * CFrame.Angles(0, -math.pi / 2, 0), Z1 - Z0, H, 2, holes, stone, M.Cobblestone)
wall(hl, "WallE", CF(at(HW, (Z0 + Z1) / 2, 0)) * CFrame.Angles(0, math.pi / 2, 0), Z1 - Z0, H, 2, {}, stone, M.Cobblestone)
-- +Z end: a big oak double door (closed), -Z end opens into the tower through an arch
wall(hl, "WallN", CF(at(0, Z1, 0)) * CFrame.Angles(0, math.pi, 0), HW * 2, H, 2, { { -3, 3, 0, 9 } }, stone, M.Cobblestone)
for _, s in { -1, 1 } do P(hl, "Door", V(2.9, 9, 0.5), CF(at(s * 1.5, Z1 - 0.4, 4.5)), oak, M.Wood)
  for y = 1.5, 8, 2.2 do P(hl, "Strap", V(2.9, 0.3, 0.1), CF(at(s * 1.5, Z1 - 0.7, y)), iron, M.Metal) end end
P(hl, "DoorArch", V(7, 1.2, 1.2), CF(at(0, Z1 - 0.8, 9.6)), stoneLight, M.Slate)
wall(hl, "WallS", CF(at(0, Z0, 0)), HW * 2, H, 2, { { -4, 4, 0, 11 } }, stone, M.Cobblestone)
P(hl, "ArchHead", V(8.4, 1.4, 2.4), CF(at(0, Z0, 11.7)), stoneLight, M.Slate)
for _, s in { -1, 1 } do P(hl, "ArchJamb", V(1, 11, 2.4), CF(at(s * 4.5, Z0, 5.5)), stoneLight, M.Slate) end
-- runner rug with border
P(hl, "Runner", V(4.4, 0.1, Z1 - Z0 - 6), CF(at(0, (Z0 + Z1) / 2 + 1, 0.06)), red, M.Fabric)
for _, s in { -1, 1 } do P(hl, "RunnerEdge", V(0.3, 0.12, Z1 - Z0 - 6), CF(at(s * 2, (Z0 + Z1) / 2 + 1, 0.07)), gold, M.Fabric) end
task.wait()

-- ===== arrow slits: deep splayed reveals, dusk sky beyond; torches between them =====
for z = Z0 + 10, Z1 - 8, 8 do
  local sl = G("Slit", hl)
  for _, s in { -1, 1 } do Wd(sl, "Splay", V(0.5, 7, 2), CF(at(-HW + 0.2, z + s * 1.1, 7.5)) * CFrame.Angles(0, s > 0 and math.pi or 0, 0), stoneLight, M.Slate) end
  P(sl, "SlitSill", V(2, 0.4, 2.6), CF(at(-HW + 0.3, z, 3.8)), stoneLight, M.Slate)
end
for z = Z0 + 6, Z1 - 4, 8 do for _, s in { -1, 1 } do
  if s < 0 then   -- torches only on the slit wall: 20 lit the stone orange (throne lesson)
    local tc = G("Torch", hl)
    local wx = s * (HW - 1.3)
    P(tc, "Bracket", V(0.8, 0.3, 0.3), CF(at(wx + (s > 0 and 0.5 or -0.5), z, 8.6)), iron, M.Metal)
    cyl(tc, "Cup", 0.7, 0.6, CF(at(wx, z, 9.2)), iron, M.Metal)
    cyl(tc, "Handle", 0.35, 1.6, CF(at(wx, z, 8.2)), oakDark, M.Wood)
    local head = cyl(tc, "Head", 0.5, 0.3, CF(at(wx, z, 9.55)), C(190, 80, 30), M.Neon); head.CastShadow = false
    fire(tc, CF(at(wx, z, 9.6)), 0.55, 0.6)
    light(head, C(255, 200, 150), 0.4, 14)
  end
end end
-- ===== portraits (+X wall) with gold frames: past kings and queens, one of Vera as a girl =====
local who = { C(90, 60, 50), C(60, 70, 100), C(100, 40, 40), C(70, 90, 70), C(110, 80, 60), C(80, 50, 80), C(120, 60, 50), C(60, 60, 70) }
local k = 0
for z = Z0 + 10, Z1 - 8, 8 do
  k += 1
  local pg = G("Portrait", hl)
  P(pg, "Frame", V(0.4, 5.6, 4.2), CF(at(HW - 1.2, z, 8.4)), gold, M.Metal)
  P(pg, "Canvas", V(0.42, 4.6, 3.2), CF(at(HW - 1.22, z, 8.4)), C(60, 52, 46), M.Fabric)
  P(pg, "Robe", V(0.44, 2, 2.4), CF(at(HW - 1.24, z, 7.0)), who[k % #who + 1], M.Fabric)
  P(pg, "Face", V(0.44, 1.2, 1.0), CF(at(HW - 1.24, z, 8.5)), C(220, 176, 140), M.SmoothPlastic)   -- painted, flat
  P(pg, "Hair", V(0.46, 0.5, 1.2), CF(at(HW - 1.26, z, 9.2)), (k == 3) and C(170, 40, 30) or C(70, 52, 40), M.Fabric)   -- k 3: Vera, red hair
  if k % 2 == 0 then P(pg, "Crown", V(0.48, 0.4, 0.9), CF(at(HW - 1.28, z, 9.6)), gold, M.Metal) end
  P(pg, "Plate", V(0.2, 0.3, 1.2), CF(at(HW - 1.05, z, 5.4)), gold, M.Metal)
end
-- ===== suits of armour + side tables with vases between portraits =====
local function armour(x, z, face)
  local a = G("Armour", hl)
  P(a, "Plinth", V(2, 0.6, 2), CF(at(x, z, 0.3)), stoneLight, M.Slate)
  for _, s in { -0.4, 0.4 } do P(a, "Leg", V(0.6, 2.4, 0.7), CF(at(x, z + s, 1.8)), C(150, 152, 156), M.Metal) end
  P(a, "Chest", V(1.4, 2, 2), CF(at(x, z, 4)), C(170, 172, 176), M.Metal)
  P(a, "Belt", V(1.45, 0.3, 2.05), CF(at(x, z, 3.1)), C(90, 60, 40), M.Leather)
  for _, s in { -1.25, 1.25 } do P(a, "Arm", V(0.6, 2, 0.6), CF(at(x, z + s, 3.9)), C(150, 152, 156), M.Metal) end
  P(a, "Helm", V(1.1, 1.3, 1.1), CF(at(x, z, 5.7)), C(170, 172, 176), M.Metal)
  P(a, "Visor", V(0.15, 0.2, 0.9), CF(at(x + face * 0.56, z, 5.8)), C(30, 30, 32), M.Metal)
  P(a, "Plume", V(0.3, 0.9, 0.3), CF(at(x, z, 6.8)), red, M.Fabric)
  cyl(a, "Halberd", 0.25, 9, CF(at(x + face * 0.4, z + 1.6, 4.5)), oakDark, M.Wood)
  Wd(a, "Blade", V(0.15, 1.6, 1.2), CF(at(x + face * 0.4, z + 2.1, 8.6)), C(190, 190, 196), M.Metal)
end
for z = Z0 + 14, Z1 - 10, 32 do armour(HW - 1.6, z, -1); armour(-HW + 1.6, z + 16, 1) end
for z = Z0 + 6, Z1 - 4, 16 do
  P(hl, "SideTable", V(1.4, 2.6, 3), CF(at(HW - 1.3, z, 1.3)), oak, M.Wood)
  cyl(hl, "Vase", 0.9, 1.6, CF(at(HW - 1.3, z, 3.4)), C(60, 90, 120), M.Slate)
  for j = 1, 3 do ball(hl, "Flower", 0.5, CF(at(HW - 1.3, z + (j - 2) * 0.3, 4.4 + j * 0.1)), ({ C(200, 60, 60), C(230, 200, 80), C(220, 220, 210) })[j], M.Fabric) end
end
task.wait()

-- ===== the tower: round wall, newel, spiral stair down to y -26 =====
local tw = G("Tower")
local SEG = 20
for i = 0, SEG - 1 do
  local a = i / SEG * math.pi * 2
  local ang = a + math.pi / SEG
  local cx, cz = TX + math.cos(ang) * (TR + 1), TZ + math.sin(ang) * (TR + 1)
  local w = 2 * (TR + 1) * math.tan(math.pi / SEG) + 0.3
  -- leave the arch to the hall open (the segments facing +Z near x 0, above the stair top)
  local open = math.abs(math.cos(ang)) < 0.35 and math.sin(ang) > 0
  if not open then
    P(tw, "TowerWall", V(w, H + 34, 2), CFrame.lookAt(at(cx, cz, (H - 34) / 2), at(TX, TZ, (H - 34) / 2)), stone, M.Cobblestone)
  else
    P(tw, "TowerWallLow", V(w, 26, 2), CFrame.lookAt(at(cx, cz, -13 - 4), at(TX, TZ, -17)), stone, M.Cobblestone)
    P(tw, "TowerWallHigh", V(w, H - 11, 2), CFrame.lookAt(at(cx, cz, 11 + (H - 11) / 2), at(TX, TZ, 11 + (H - 11) / 2)), stone, M.Cobblestone)
  end
end
cyl(tw, "Newel", 2.6, H + 30, CF(at(TX, TZ, (H - 30) / 2)), stoneLight, M.Slate)
P(tw, "TowerCap", V(TR * 2 + 4, 1, TR * 2 + 4), CF(at(TX, TZ, H + 0.5)), stoneDark, M.Slate)
P(tw, "TowerFloor", V(TR * 2 + 4, 1, TR * 2 + 4), CF(at(TX, TZ, -27)), stoneDark, M.Slate)
-- landing at hall level (where Vera stands and checks both ways), then steps spiral down clockwise
P(tw, "Landing", V(TR * 2, 1, 7), CF(at(TX, TZ + TR - 3.5, -0.5)), stoneDark, M.Slate)
local steps = 26
for i = 1, steps do
  local a = math.pi / 2 + i * (math.pi * 2 / 13)   -- start at the landing (+Z side), go round
  local y = -i
  local r0, r1 = 1.3, TR
  local mid = (r0 + r1) / 2
  local st = P(tw, "Step", V(r1 - r0, 1, 3.4), CFrame.lookAt(at(TX + math.cos(a) * mid, TZ + math.sin(a) * mid, y - 0.5), at(TX, TZ, y - 0.5)) * CFrame.Angles(0, math.pi / 2, 0), (i % 2 == 0) and stone or stoneLight, M.Slate)
  if i % 4 == 0 then   -- wall torches going down
    local tx2, tz2 = TX + math.cos(a + 0.3) * (TR - 0.4), TZ + math.sin(a + 0.3) * (TR - 0.4)
    local head = cyl(tw, "Head", 0.5, 0.3, CF(at(tx2, tz2, y + 5.5)), C(190, 80, 30), M.Neon); head.CastShadow = false
    cyl(tw, "Handle", 0.35, 1.4, CF(at(tx2, tz2, y + 4.7)), oakDark, M.Wood)
    fire(tw, CF(at(tx2, tz2, y + 5.6)), 0.5, 0.6)
    light(head, C(255, 180, 110), 0.5, 12)
  end
end
-- rope handrail on iron pins along the outer wall
for i = 1, steps - 1, 2 do
  local a = math.pi / 2 + i * (math.pi * 2 / 13)
  cyl(tw, "Pin", 0.2, 0.6, CF(at(TX + math.cos(a) * (TR - 0.6), TZ + math.sin(a) * (TR - 0.6), -i + 3)), iron, M.Metal)
  local a2 = math.pi / 2 + (i + 2) * (math.pi * 2 / 13)
  local p1 = at(TX + math.cos(a) * (TR - 0.8), TZ + math.sin(a) * (TR - 0.8), -i + 3)
  local p2 = at(TX + math.cos(a2) * (TR - 0.8), TZ + math.sin(a2) * (TR - 0.8), -(i + 2) + 3)
  P(tw, "Rope", V(0.25, 0.25, (p2 - p1).Magnitude), CFrame.lookAt((p1 + p2) / 2, p2), C(150, 120, 80), M.Fabric)
end
-- a small barred window in the tower (dusk light) + a banner
P(tw, "TowerSlitSill", V(2, 0.4, 2), CF(at(TX - TR, TZ, -6)), stoneLight, M.Slate)
P(tw, "Banner", V(0.2, 7, 3), CF(at(TX + TR - 0.2, TZ - 2, 6)), red, M.Fabric)
P(tw, "BannerCrest", V(0.22, 2, 1.6), CF(at(TX + TR - 0.22, TZ - 2, 7)), gold, M.Fabric)
task.wait()

-- ===== outside: dusk sky beyond the slits (a far ridge and the town roofs at the castle's foot) =====
local out = G("Outside")
P(out, "Ground", V(800, 2, 800), CF(at(-300, 0, -60)), C(90, 100, 76), M.Grass)
for k = -5, 5 do ball(out, "Ridge", rnd:NextNumber(180, 260), CF(at(-420, k * 140, -110 - rnd:NextNumber(0, 30))), C(100, 96, 110), M.Slate) end
local KIT = game.ServerStorage:FindFirstChild("SetKit")
if KIT then for row = 0, 4 do for k = -5, 5 do
  local m = KIT[(row + k) % 2 == 0 and "TownhouseB" or "TownhouseC"]:Clone()
  m:PivotTo(CF(at(-70 - row * 20, k * 18, -30)) * CFrame.Angles(0, rad(90 * rnd:NextInteger(0, 3)), 0)); m.Parent = out
end end end
P(out, "OuterWall", V(3, 30, Z1 - Z0 + 40), CF(at(-HW - 2.5, (Z0 + Z1) / 2, -15)), stone, M.Cobblestone)   -- castle face below the slits
return "SetStairs built: " .. #root:GetDescendants() .. " instances"
