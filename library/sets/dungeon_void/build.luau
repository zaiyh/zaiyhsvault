-- Dungeon cell + the void (Shield Summon s46-s67, 2026-12-15). A stone corridor (x -40..12, z 0..8) with four barred
-- cells on its -Z side (depth 12); Theo's is the last one (x -4..8). One torch burns down the corridor, a guard's
-- table at the far end. Theo's back wall (z -12) is built from loose stones: CellTheo.Crack.Plug fills the hole, hide
-- it (Transparency 1 + CanCollide off) for "the wall cracked open". Beyond it: the VOID, stars all round, a faint
-- violet nebula (particles, within 200 studs: particles cull ~250), and broken stones drifting out.
-- Origin O = cell floor top. Moods: "cell" (dark, warm torch), "cellvoid" (cold starlight after the wall opens).
local O = Vector3.new(25000, 0, 0)
local old = workspace:FindFirstChild("SetCellVoid"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetCellVoid"; root.Parent = workspace
-- @helpers
local stone, stoneDark, stoneWet = C(110, 104, 96), C(76, 72, 68), C(88, 86, 84)
local iron, ironDark, wood, woodDark = C(56, 54, 54), C(36, 34, 34), C(98, 72, 50), C(64, 46, 32)
local straw = C(176, 150, 86)
local CX0, CX1, CW, CD, H = -40, 12, 8, 12, 10

-- ===== corridor =====
local cor = G("Corridor")
P(cor, "Floor", V(CX1 - CX0, 1, CW + CD + 2), CF(at((CX0 + CX1) / 2, (CW - CD) / 2, -0.5)), stoneDark, M.Slate)
for x = CX0 + 1, CX1 - 1, 2 do for z = 1, CW - 1, 2 do
  P(cor, "Flag", V(1.94, 0.06, 1.94), CF(at(x, z, 0.02)), (((x + z) // 2) % 3 == 0) and stoneWet or stone, M.Slate)
end end
P(cor, "Ceiling", V(CX1 - CX0, 1, CW + CD + 2), CF(at((CX0 + CX1) / 2, (CW - CD) / 2, H + 0.5)), stoneDark, M.Slate)
for x = CX0 + 4, CX1 - 2, 6 do P(cor, "Arch", V(1, 1.2, CW), CF(at(x, CW / 2, H - 0.6)), stone, M.Cobblestone) end
P(cor, "WallN", V(CX1 - CX0, H, 1.4), CF(at((CX0 + CX1) / 2, CW + 0.7, H / 2)), stone, M.Cobblestone)
P(cor, "EndW", V(1.4, H, CW + CD + 2), CF(at(CX0 - 0.7, (CW - CD) / 2, H / 2)), stone, M.Cobblestone)
-- the +X end: stairs going up out of the dungeon (the way they brought him in)
for k = 0, 7 do P(cor, "Stair", V(1.4, 1, CW - 1), CF(at(CX1 + 0.7 + k * 1.4, CW / 2, 0.5 + k)), stone, M.Slate) end
P(cor, "StairWallA", V(12, H + 8, 1), CF(at(CX1 + 6, -0.5, (H + 8) / 2)), stone, M.Cobblestone)
P(cor, "StairCeil", V(11.96, 1, CW + 1.96), CF(at(CX1 + 6, CW / 2, H + 7.5)), stoneDark, M.Slate)
P(cor, "StairEnd", V(1, H + 8, CW + 2), CF(at(CX1 + 12, CW / 2, (H + 8) / 2)), stone, M.Cobblestone)
-- damp stains + moss at the wall feet
for k = 1, 14 do
  P(cor, "Moss", V(rnd:NextNumber(1, 3), rnd:NextNumber(0.4, 1.2), 0.1), CF(at(rnd:NextNumber(CX0 + 1, CX1 - 1), CW - 0.02 - k * 0.004, rnd:NextNumber(0.2, 0.8))), C(70, 86, 60), M.Grass)
end
-- the torch (the only light): on the north wall, two cells down from Theo's
local tx = -18
P(cor, "TorchBracket", V(0.4, 0.3, 1), CF(at(tx, CW - 0.4, 6)), iron, M.Metal)
cyl(cor, "TorchHandle", 0.35, 1.6, CF(at(tx, CW - 0.9, 6.2)), woodDark, M.Wood)
local head = cyl(cor, "TorchHead", 0.5, 0.3, CF(at(tx, CW - 0.9, 7.1)), C(190, 80, 30), M.Neon); head.CastShadow = false
fire(cor, CF(at(tx, CW - 0.9, 7.2)), 0.55, 0.6)
light(head, C(255, 170, 100), 0.9, 22, true)
-- a second, smaller torch opposite Theo's cell, and cold daylight spilling down the stairs (so his end isn't black)
P(cor, "TorchBracket2", V(0.4, 0.3, 1), CF(at(2, CW - 0.4, 6)), iron, M.Metal)
cyl(cor, "TorchHandle2", 0.35, 1.6, CF(at(2, CW - 0.9, 6.2)), woodDark, M.Wood)
local head2 = cyl(cor, "TorchHead2", 0.5, 0.3, CF(at(2, CW - 0.9, 7.1)), C(190, 80, 30), M.Neon); head2.CastShadow = false
fire(cor, CF(at(2, CW - 0.9, 7.2)), 0.5, 0.5)
light(head2, C(255, 184, 120), 0.6, 18, true)
local spill = P(cor, "StairSpill", V(0.2, 0.2, 0.2), CF(at(CX1 + 8, CW / 2, 12)), C(0, 0, 0)); spill.Transparency = 1
light(spill, C(170, 186, 220), 0.7, 26, true)
-- guard's corner at the west end: table, stool, dice, a jug, the key ring on a nail
P(cor, "GuardTable", V(3, 0.3, 2), CF(at(CX0 + 3, 4, 2.6)), wood, M.Wood)
for _, a in { -1.3, 1.3 } do for _, b in { -0.8, 0.8 } do P(cor, "TLeg", V(0.25, 2.5, 0.25), CF(at(CX0 + 3 + a, 4 + b, 1.25)), woodDark, M.Wood) end end
P(cor, "Stool", V(1.2, 0.3, 1.2), CF(at(CX0 + 3, 6.2, 1.6)), wood, M.Wood)
for k = 1, 2 do P(cor, "Die", V(0.25, 0.25, 0.25), CF(at(CX0 + 2.4 + k * 0.4, 4, 2.9)), C(220, 214, 200), M.SmoothPlastic) end
cyl(cor, "Jug", 0.5, 0.8, CF(at(CX0 + 4, 3.6, 3.15)), C(120, 90, 70), M.Slate)
P(cor, "Nail", V(0.15, 0.15, 0.4), CF(at(CX0 + 6, CW - 0.2, 5.5)), iron, M.Metal)
cyl(cor, "KeyRing", 0.7, 0.1, CF(at(CX0 + 6, CW - 0.35, 5.0)) * CFrame.Angles(math.rad(90), 0, 0), C(150, 130, 80), M.Metal)
for k = 0, 2 do P(cor, "Key", V(0.12, 0.7, 0.12), CF(at(CX0 + 5.8 + k * 0.2, CW - 0.35, 4.5)), C(150, 130, 80), M.Metal) end
task.wait()

-- ===== cells =====
local function strawPile(parent, cx, cz, n, spread)
  -- a flat matted bed under the loose stalks, so it reads as a straw heap, not sticks
  P(parent, "StrawBed", V(0.25, spread * 2.2, spread * 1.6), CF(at(cx, cz, 0.12)) * CFrame.Angles(0, rnd:NextNumber(-0.3, 0.3), math.pi / 2), C(150, 126, 72), M.Fabric, Enum.PartType.Cylinder)
  for k = 1, n do
    P(parent, "Straw", V(rnd:NextNumber(0.6, 1.2), 0.05, 0.07), CF(at(cx + rnd:NextNumber(-spread, spread), cz + rnd:NextNumber(-spread * 0.7, spread * 0.7), 0.05 + rnd:NextNumber(0, 0.3)))
      * CFrame.Angles(0, rnd:NextNumber(0, math.pi), rnd:NextNumber(-0.3, 0.3)), (k % 3 == 0) and C(150, 126, 70) or straw, M.Fabric)
  end
end
local function cell(x0, x1, theo)
  local c = G(theo and "CellTheo" or "Cell", root)
  local mx = (x0 + x1) / 2
  -- dividing wall on the x0 side (and x1 for the last cell)
  P(c, "SideWall", V(1, H, CD), CF(at(x0, -CD / 2, H / 2)), stone, M.Cobblestone)
  if theo then P(c, "SideWall", V(1, H, CD), CF(at(x1, -CD / 2, H / 2)), stone, M.Cobblestone) end
  -- bars along z 0 with a hinged door (closed), top + bottom rails
  for x = x0 + 0.9, x1 - 0.7, 0.8 do cyl(c, "Bar", 0.22, H - 0.4, CF(at(x, 0, H / 2 - 0.2)), iron, M.Metal) end
  for _, y in { 0.3, 6.6, H - 0.4 } do P(c, "BarRail", V(x1 - x0, 0.35, 0.35), CF(at(mx, 0, y)), ironDark, M.Metal) end
  P(c, "Lock", V(0.6, 0.8, 0.5), CF(at(x1 - 1.6, 0.1, 3.6)), ironDark, M.Metal)
  -- back wall, stone texture; Theo's has the crack (built from loose blocks)
  if not theo then
    P(c, "BackWall", V(x1 - x0, H, 1.4), CF(at(mx, -CD - 0.7, H / 2)), stone, M.Cobblestone)
  else
    local ck = G("Crack", c); local plug = G("Plug", ck)
    local cx0, cy0 = mx, 4.6                 -- hole centre; stones overlap (1.54 on a 1.5 grid) or the void shows through
    for bx = x0 + 0.75, x1 - 0.6, 1.5 do for by = 0.6, H - 0.5, 1.2 do
      local dx, dy = (bx - cx0) / 3.3, (by - cy0) / 3.6
      local r = math.sqrt(dx * dx + dy * dy) + rnd:NextNumber(-0.35, 0.35)   -- ragged edge
      local col = (r < 1 and stone) or ((rnd:NextNumber() < 0.5) and stone or stoneWet)
      local b = P(r < 1 and plug or ck, r < 1 and "PlugStone" or "WallStone", V(1.54, 1.24, 1.4), CF(at(bx, -CD - 0.7, by)), col, M.Cobblestone)
      if r >= 1 and r < 1.25 then b.Color = C(96, 90, 84) end   -- broken edge reads a shade darker
    end end
    -- the crack lines across the plug (the first sign, before it opens)
    for k = 1, 6 do
      local a = rnd:NextNumber(0, math.pi)
      P(plug, "CrackLine", V(rnd:NextNumber(1.5, 3.5), 0.12, 0.1), CF(at(cx0 + rnd:NextNumber(-1.5, 1.5), -CD - 0.02 + 0.03, cy0 + rnd:NextNumber(-1.8, 1.8))) * CFrame.Angles(0, 0, a), C(30, 28, 28), M.SmoothPlastic)
    end
    -- a faint cold glow leaking through the cracks (off until the crack shot turns it on)
    local leak = P(plug, "Leak", V(0.3, 0.3, 0.3), CF(at(cx0, -CD + 0.3, cy0)), C(140, 160, 255), M.Neon); leak.Transparency = 1
    local ll = light(leak, C(150, 170, 255), 0.0, 14); ll.Name = "LeakLight"
  end
  -- soft warm bounce from the torches so the cell reads (shadowless fill)
  local fill = P(c, "Fill", V(0.2, 0.2, 0.2), CF(at(mx, -CD / 2, 6)), C(0, 0, 0)); fill.Transparency = 1
  light(fill, C(255, 196, 150), theo and 0.45 or 0.25, 13)
  -- what's in the cell: straw, a cot, a bucket, a chain + shackle on the back wall, a high barred window
  strawPile(c, mx - 1, -CD + 3, theo and 46 or 24, 2.6)
  P(c, "Cot", V(4.6, 0.4, 2.2), CF(at(mx + 1.6, -CD + 1.6, 1.4)), wood, M.WoodPlanks)
  for _, a in { -2, 2 } do for _, b in { -0.9, 0.9 } do P(c, "CotLeg", V(0.3, 1.2, 0.3), CF(at(mx + 1.6 + a, -CD + 1.6 + b, 0.6)), woodDark, M.Wood) end end
  P(c, "Blanket", V(3, 0.2, 2.3), CF(at(mx + 2.2, -CD + 1.6, 1.7)), C(96, 90, 76), M.Fabric)
  cyl(c, "Bucket", 1.1, 1.2, CF(at(x0 + 1.3, -2.2, 0.6)), C(110, 84, 58), M.WoodPlanks)
  P(c, "BucketBand", V(1.15, 0.15, 1.15), CF(at(x0 + 1.3, -2.2, 0.8)), iron, M.Metal)
  local wallX = theo and (x0 + 1.2) or (mx + 3)
  P(c, "ChainPlate", V(0.6, 0.6, 0.2), CF(at(wallX, -CD + 0.1, 5.5)), ironDark, M.Metal)
  for k = 0, 7 do   -- links hang down in a lazy curve
    local p = P(c, "Link", V(0.12, 0.45, 0.3), CF(at(wallX + k * 0.12, -CD + 0.25 + k * 0.05, 5.2 - k * 0.42)) * CFrame.Angles(0, (k % 2) * math.pi / 2, 0), iron, M.Metal)
  end
  cyl(c, "Shackle", 0.7, 0.25, CF(at(wallX + 1, -CD + 0.65, 1.7)) * CFrame.Angles(0, 0, math.rad(90)), ironDark, M.Metal)
  if not theo then   -- small barred window high up (moonlight slot) in the plain cells
    P(c, "WindowHole", V(2, 1.2, 0.2), CF(at(mx, -CD + 0.02, 8.4)), C(16, 18, 26), M.SmoothPlastic)
    for k = -1, 1 do P(c, "WBar", V(0.15, 1.2, 0.25), CF(at(mx + k * 0.6, -CD + 0.1, 8.4)), iron, M.Metal) end
  end
  return c
end
cell(-40, -28, false); cell(-28, -16, false); cell(-16, -4, false); cell(-4, 8, true)
P(root, "CellsEnd", V(4, H, CD + 1), CF(at(10, -CD / 2, H / 2)), stone, M.Cobblestone)
-- 0.1 behind the cell back walls: in the same plane they z-fought (zaiyh 2026-12-19: "back wall keeps glitching")
P(root, "CellsBack", V(46, H, 1.4), CF(at(-23, -CD - 0.8, H / 2)), stone, M.Cobblestone)
task.wait()

-- ===== the void: beyond Theo's back wall (-Z), stars on a shell all round, nebula, drifting stones =====
local vd = G("Void")
local VC = at(2, -CD - 2, 4.6)   -- just outside the hole
for k = 1, 520 do
  -- directions biased to -Z (what the opening and the reverse shot see), some everywhere
  local d = V(rnd:NextNumber(-1, 1), rnd:NextNumber(-0.7, 1), rnd:NextNumber(-1, k % 4 == 0 and 1 or -0.15)).Unit
  local r = rnd:NextNumber(110, 230)
  local s = rnd:NextNumber() < 0.08 and rnd:NextNumber(2.4, 3.6) or rnd:NextNumber(0.9, 1.8)
  local col = ({ C(255, 250, 240), C(210, 224, 255), C(255, 236, 210), C(190, 200, 255) })[k % 4 + 1]
  local st = P(vd, "Star", V(s, s, s), CF(VC + d * r), col, M.Neon, Enum.PartType.Ball); st.CastShadow = false; st.CanQuery = false
  if k % 40 == 0 then task.wait() end
end
-- nebula: slow, huge, faint particle clouds (violet + blue) between 120 and 180 studs out
for k, spec in { { V(-60, 20, -150), C(80, 46, 130) }, { V(50, -10, -140), C(40, 60, 140) }, { V(0, 50, -170), C(100, 54, 120) } } do
  local a, e = smoke(vd, CF(VC + spec[1]), 18, V(0, 0, 0))
  e.Rate = 1.5; e.Lifetime = NumberRange.new(30, 40); e.Speed = NumberRange.new(0.5, 1.5); e.SpreadAngle = Vector2.new(180, 180)
  e.Size = NS(40, 70, 90); e.Transparency = NS(0.96, 0.92, 1); e.Color = ColorSequence.new(spec[2]); e.LightEmission = 0.3; e.LightInfluence = 0
  e:Emit(8)
end
-- a far planet, half lit, to give the void scale
local pl = P(vd, "Planet", V(40, 40, 40), CF(VC + V(70, 35, -200)), C(80, 96, 150), M.SmoothPlastic, Enum.PartType.Ball); pl.CastShadow = false
local rim = P(vd, "PlanetRim", V(41, 41, 41), CF(VC + V(68, 37, -199)), C(170, 190, 255), M.Neon, Enum.PartType.Ball); rim.Transparency = 0.85
-- broken stones drifting out of the opening (Anchored; the shot can move them)
for k = 1, 9 do
  local b = P(vd, "DriftStone", V(rnd:NextNumber(0.8, 1.6), rnd:NextNumber(0.6, 1.2), rnd:NextNumber(0.8, 1.4)), CF(VC + V(rnd:NextNumber(-6, 6), rnd:NextNumber(-3, 5), -rnd:NextNumber(3, 22)))
    * CFrame.Angles(rnd:NextNumber(0, 3), rnd:NextNumber(0, 3), rnd:NextNumber(0, 3)), stone, M.Cobblestone)
end
return "SetCellVoid built: " .. #root:GetDescendants() .. " instances"
