-- Lamp Lane (Streetlight, 2026-12-24): an old storybook town street at night. Brick terraced houses on both sides of a
-- cobbled lane, ONE glass-headed streetlight in front of every house (the story's rule: a house's light goes out before
-- someone inside dies), a bakery on the near corner, the lamplighter's works and cottage closing the far end, and a
-- hill of lit houses with a clock tower behind. Built outward first: cross streets, hill rows, skyline.
-- Origin O = road level, lane runs along +Z from z 0 (bakery corner) to z 150 (lamplighter's yard). Left side x < 0
-- has odd numbers 1..15, right side even 2..16. The boy lives at 7 (left, z 66), next door are 5 and 9 (the baby).
-- Every lamp is a Model "Lamp_<n>" under root.Lamps with parts Glow (neon core + PointLight), Pool (SpotLight down),
-- Moths (emitter) so shot code can kill or relight one. Hollow houses: 7 and 5 get interiors from their own builders.
local O = Vector3.new(52000, 0, 0)
local old = workspace:FindFirstChild("SetLampLane"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetLampLane"; root.Parent = workspace
-- @helpers
local A = CFrame.Angles
local brickCols = { C(124, 62, 48), C(110, 58, 46), C(134, 74, 54), C(98, 56, 48), C(140, 84, 60), C(118, 70, 58) }
local doorCols = { C(44, 78, 62), C(96, 34, 34), C(38, 52, 86), C(70, 50, 34), C(28, 30, 34), C(86, 70, 30), C(60, 36, 66), C(34, 70, 84) }
local stone, stoneDark, slate, iron = C(150, 144, 132), C(96, 92, 88), C(52, 56, 66), C(30, 30, 34)
local cream, woodDark, warmPane, dimPane = C(214, 204, 182), C(58, 40, 28), C(214, 132, 52), C(120, 76, 40)
local F = Enum.Font.GothamBold
-- chimney smoke at night: thin, pale blue-grey, drifting (the helper default is a black fire plume)
local function softSmoke(e) e.Rate = 4; e.Transparency = NS(0.6, 0.75, 1); e.Color = ColorSequence.new(C(120, 128, 150), C(150, 156, 176)); e.LightInfluence = 1 end

-- ===== ground =====
local gr = G("Ground")
P(gr, "Base", V(700, 2, 700), CF(at(0, 75, -1.05)), C(44, 56, 46), M.Grass)
P(gr, "Road", V(14, 0.3, 190), CF(at(0, 75, 0.0)), C(92, 90, 92), M.Cobblestone)
for _, s in { -1, 1 } do
  P(gr, "Pavement", V(4, 0.7, 190), CF(at(s * 9, 75, 0.2)), C(128, 124, 118), M.Pavement)
  P(gr, "Kerb", V(0.5, 0.75, 190), CF(at(s * 7.1, 75, 0.22)), stoneDark, M.Slate)
  P(gr, "Gutter", V(0.7, 0.32, 190), CF(at(s * 6.5, 75, 0.02)), C(60, 60, 64), M.Slate)
end
P(gr, "CrossRoadNear", V(160, 0.3, 14), CF(at(0, -12, 0.0)), C(92, 90, 92), M.Cobblestone)
P(gr, "Yard", V(60, 0.3, 30), CF(at(0, 166, 0.0)), C(98, 94, 92), M.Cobblestone)
for i = 0, 9 do   -- drain grates and a few wet patches that catch the lamp light
  P(gr, "Grate", V(1.2, 0.34, 0.8), CF(at((i % 2 == 0) and -6.5 or 6.5, 8 + i * 15, 0.03)), iron, M.DiamondPlate)
end
task.wait()

-- ===== a streetlight =====
local lamps = G("Lamps")
local function lamp(n, x, z)
  local m = G("Lamp_" .. n, lamps)
  local b = CF(at(x, z, 0.55))
  cyl(m, "Base", 1.5, 0.5, b * CF(0, 0.25, 0), iron, M.Metal)
  cyl(m, "Foot", 1.0, 1.6, b * CF(0, 1.3, 0), iron, M.Metal)
  cyl(m, "Ring", 0.9, 0.3, b * CF(0, 2.3, 0), C(60, 56, 50), M.Metal)
  cyl(m, "Shaft", 0.42, 9.4, b * CF(0, 7.0, 0), iron, M.Metal)
  cyl(m, "Collar", 0.8, 0.35, b * CF(0, 10.2, 0), C(60, 56, 50), M.Metal)
  P(m, "LadderBar", V(0.25, 0.25, 3.0), b * CF(0, 10.6, 0), iron, M.Metal)        -- the lamplighter's ladder rests here
  for _, e in { -1.5, 1.5 } do ball(m, "BarKnob", 0.45, b * CF(0, 10.6, e), iron, M.Metal) end
  cyl(m, "Neck", 0.3, 1.2, b * CF(0, 11.4, 0), iron, M.Metal)
  P(m, "Tray", V(1.7, 0.2, 1.7), b * CF(0, 12.05, 0), iron, M.Metal)
  for _, dx in { -0.78, 0.78 } do for _, dz in { -0.78, 0.78 } do
    P(m, "Cage", V(0.14, 2.0, 0.14), b * CF(dx, 13.1, dz) * A(0, 0, rad(-dx * 9)), iron, M.Metal)
  end end
  for k = 0, 3 do
    local g = P(m, "Glass", V(1.5, 1.9, 0.06), b * A(0, rad(k * 90), 0) * CF(0, 13.1, 0.82), C(255, 232, 190), M.Glass)
    g.Transparency = 0.55; g.CastShadow = false
  end
  P(m, "Cap", V(2.2, 0.25, 2.2), b * CF(0, 14.2, 0), iron, M.Metal)
  P(m, "Cap2", V(1.5, 0.4, 1.5), b * CF(0, 14.5, 0), iron, M.Metal)
  P(m, "Cap3", V(0.8, 0.4, 0.8), b * CF(0, 14.9, 0), iron, M.Metal)
  ball(m, "Finial", 0.45, b * CF(0, 15.3, 0), C(60, 56, 50), M.Metal)
  local glow = ball(m, "Glow", 0.95, b * CF(0, 13.0, 0), C(255, 196, 110), M.Neon); glow.CastShadow = false
  local pl = light(glow, C(255, 190, 112), 0.9, 24, true); pl.Name = "Light"
  local pool = P(m, "Pool", V(0.3, 0.3, 0.3), b * CF(0, 12.2, 0), iron); pool.Transparency = 1; pool.CastShadow = false; pool.CanQuery = false
  local sp = Instance.new("SpotLight"); sp.Name = "Light"; sp.Face = Enum.NormalId.Bottom; sp.Angle = 118; sp.Range = 24
  sp.Brightness = 1.7; sp.Color = C(255, 184, 104); sp.Shadows = true; sp.Parent = pool
  local mo = emitter(m, "Moths", b * CF(0, 13.2, 0), V(1.6, 1.6, 1.6))
  local e = Instance.new("ParticleEmitter"); e.Name = "Moth"; e.Texture = "rbxasset://textures/particles/sparkles_main.dds"
  e.Rate = 5; e.Lifetime = NumberRange.new(1.4, 2.6); e.Speed = NumberRange.new(0.8, 2.2); e.SpreadAngle = Vector2.new(180, 180)
  e.Size = NS(0.16, 0.2, 0.12); e.Transparency = NS(0.3, 0.1, 1); e.Color = ColorSequence.new(C(250, 236, 200))
  e.Acceleration = V(0, 0.3, 0); e.Drag = 1.2; e.RotSpeed = NumberRange.new(-200, 200); e.LightEmission = 0.6; e.Parent = mo
  m:SetAttribute("House", n)
  return m
end

-- ===== a terraced house (hollow shell) =====
local houses = G("Houses")
local W, D, H1, H2 = 14, 14, 11, 22        -- width along z, depth, first floor, eaves
local function house(n, s, zc, o)
  o = o or {}
  local m = G("House_" .. n, houses)
  local brick = o.brick or brickCols[(n * 3) % #brickCols + 1]
  local fx = s * 11
  local fcf = CF(at(fx, zc, 0)) * A(0, rad(s * 90), 0)          -- facade: local x along the street, +z into the house
  local function onF(lx, ly, out) return fcf * CF(lx, ly, -(out or 0)) end
  local holes = { { -5.2, -1.8, 0.7, 8.4 }, { 1.0, 5.6, 3.2, 8.2 }, { -5.6, -1.6, 14, 19.4 }, { 1.6, 5.6, 14, 19.4 } }
  wall(m, "Front", fcf, W, H2, 0.8, holes, brick, M.Brick)
  wall(m, "Back", CF(at(s * (11 + D), zc, 0)) * A(0, rad(s * 90), 0), W, H2, 0.8, { { -3, 3, 3.2, 8 } }, brick, M.Brick)
  for _, e in { -1, 1 } do   -- party walls, rising above the roof as parapets with the chimney on top
    P(m, "Party", V(D, H2 + 7.2, 0.7), CF(at(s * (11 + D / 2), zc + e * (W / 2 - 0.35), (H2 + 7.2) / 2)), C(86, 58, 50), M.Brick)
  end
  P(m, "Floor0", V(D, 0.6, W), CF(at(s * (11 + D / 2), zc, 0.4)), C(112, 84, 58), M.WoodPlanks)
  P(m, "Floor1", V(D, 0.5, W), CF(at(s * (11 + D / 2), zc, H1)), C(96, 72, 50), M.WoodPlanks)
  P(m, "Plinth", V(W, 1.6, 0.5), onF(0, 0.8, 0.25), stoneDark, M.Slate)
  P(m, "Course", V(W, 0.5, 0.35), onF(0, H1 + 0.4, 0.18), stone, M.Slate)
  P(m, "Eaves", V(W, 0.5, 1.2), onF(0, H2 + 0.1, 0.6), woodDark, M.Wood)
  P(m, "GutterPipe", V(W, 0.4, 0.4), onF(0, H2 - 0.4, 1.0), iron, M.Metal)
  cyl(m, "Downpipe", 0.35, H2 - 1.4, onF(6.5, (H2 - 1.4) / 2 + 0.6, 0.6), iron, M.Metal)
  -- roof: two slate slabs up to the ridge
  local run, rise = D / 2, 6
  local len, ang = math.sqrt(run * run + rise * rise) + 1.2, math.deg(math.atan2(rise, run))
  P(m, "RoofF", V(len, 0.5, W - 1.4), CF(at(s * (11 + run / 2 - 0.5), zc, H2 + rise / 2 + 0.2)) * A(0, 0, rad(s * ang)), slate, M.Slate)
  P(m, "RoofB", V(len, 0.5, W - 1.4), CF(at(s * (11 + run * 1.5 + 0.5), zc, H2 + rise / 2 + 0.2)) * A(0, 0, rad(-s * ang)), slate, M.Slate)
  P(m, "Ridge", V(0.8, 0.5, W - 1.4), CF(at(s * (11 + run), zc, H2 + rise + 0.35)), C(40, 42, 50), M.Slate)
  -- chimney on the party wall, two pots, smoke from one
  local cz = zc + (W / 2 - 0.35)
  P(m, "Chimney", V(3.2, 5, 1.8), CF(at(s * (11 + run - 1.5), cz, H2 + 9)), C(92, 60, 50), M.Brick)
  P(m, "ChimCap", V(3.6, 0.4, 2.2), CF(at(s * (11 + run - 1.5), cz, H2 + 11.6)), stoneDark, M.Slate)
  for _, dx in { -0.8, 0.8 } do cyl(m, "Pot", 0.8, 1.3, CF(at(s * (11 + run - 1.5) + dx, cz, H2 + 12.4)), C(150, 84, 56), M.Slate) end
  if o.smoke ~= false and n % 2 == 1 then local _, e = smoke(m, CF(at(s * (11 + run - 1.5) - 0.8, cz, H2 + 13.2)), 0.7, V(0.5, 0, 0.35)); softSmoke(e) end
  -- windows: stone surround, sill, white frame + glazing bars, pane (lit or dark), curtains
  local function window(x0, x1, y0, y1, lit, up)
    local cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    P(m, "Lintel", V(w + 1, 0.7, 0.5), onF(cx, y1 + 0.35, 0.15), stone, M.Slate)
    P(m, "Sill", V(w + 1, 0.4, 0.9), onF(cx, y0 - 0.2, 0.35), stone, M.Slate)
    for _, e in { -1, 1 } do P(m, "FrameV", V(0.3, h, 0.3), onF(cx + e * (w / 2 - 0.15), cy, -0.1), cream, M.Wood) end
    P(m, "FrameMid", V(0.22, h, 0.22), onF(cx, cy, -0.1), cream, M.Wood)
    for _, yy in { y0 + 0.15, cy, y1 - 0.15 } do P(m, "FrameH", V(w, 0.26, 0.26), onF(cx, yy, -0.1), cream, M.Wood) end
    if lit then
      local pn = litPane(m, V(w - 0.3, h - 0.3, 0.1), onF(cx, cy, -0.5), lit == 2 and dimPane or warmPane); pn.Name = "Pane" .. (up and "Up" or "Down")
      for _, e in { -1, 1 } do P(m, "Curtain", V(w * 0.24, h - 0.2, 0.12), onF(cx + e * (w / 2 - w * 0.13), cy, -0.3), o.curtain or C(150, 60, 50), M.Fabric) end
    else
      local pn = P(m, "PaneDark", V(w - 0.3, h - 0.3, 0.1), onF(cx, cy, -0.3), C(24, 30, 44), M.Glass); pn.Reflectance = 0.15
      P(m, "Blind", V(w - 0.3, h * 0.45, 0.1), onF(cx, y1 - h * 0.24, -0.45), C(180, 170, 150), M.Fabric)
    end
    if rnd:NextNumber() < 0.5 then   -- window box with flowers
      P(m, "Box", V(w, 0.6, 0.7), onF(cx, y0 - 0.65, 0.75), woodDark, M.Wood)
      for k = 1, 5 do ball(m, "Bloom", 0.45, onF(cx - w / 2 + k * w / 6, y0 - 0.2, 0.75), ({ C(196, 70, 80), C(230, 190, 90), C(214, 120, 160) })[k % 3 + 1], M.Fabric) end
    end
  end
  local litSet = o.lit or { rnd:NextInteger(0, 2), rnd:NextInteger(0, 1), rnd:NextInteger(0, 2) }
  if not o.open then window(1.0, 5.6, 3.2, 8.2, litSet[1] ~= 0 and litSet[1], false) end
  window(-5.6, -1.6, 14, 19.4, litSet[2] ~= 0 and litSet[2], true)
  window(1.6, 5.6, 14, 19.4, litSet[3] ~= 0 and litSet[3], true)
  -- door: stone surround, fanlight, panelled door, knob, letterbox, number plaque, step
  local dc = o.door or doorCols[n % #doorCols + 1]
  P(m, "DoorHead", V(4.4, 0.8, 0.6), onF(-3.5, 8.8, 0.2), stone, M.Slate)
  for _, e in { -1, 1 } do P(m, "DoorJamb", V(0.5, 8.4, 0.6), onF(-3.5 + e * 1.95, 4.2, 0.2), stone, M.Slate) end
  local fan = litPane(m, V(3.2, 1.0, 0.1), onF(-3.5, 7.8, -0.2), dimPane); fan.Name = "Fanlight"
  if not o.open then
    local d = P(m, "Door", V(3.3, 6.5, 0.35), onF(-3.5, 3.95, -0.15), dc, M.Wood)
    for _, yy in { 2.4, 5.4 } do for _, e in { -0.75, 0.75 } do P(m, "Panel", V(1.1, 2.2, 0.1), onF(-3.5 + e, yy, 0.08), dc:Lerp(C(0, 0, 0), 0.25), M.Wood) end end
    ball(m, "Knob", 0.35, onF(-2.3, 3.9, 0.3), C(200, 164, 80), M.Metal)
    P(m, "Letterbox", V(1.2, 0.3, 0.1), onF(-3.5, 3.9, 0.08), C(200, 164, 80), M.Metal)
  end
  local pq = P(m, "Number", V(1.3, 1.0, 0.12), onF(-0.9, 6.6, 0.12), C(236, 228, 208), M.SmoothPlastic)
  label(gui(pq, s == -1 and Enum.NormalId.Right or Enum.NormalId.Left, 60), tostring(n), 0.5, 0.5, 0.9, 0.9, C(30, 30, 34), F)
  P(m, "Step", V(1.6, 0.5, 4.6), CF(at(s * 10.2, zc + s * 3.5, 0.8)), stone, M.Slate)
  -- doorstep life: milk bottles, a mat, a boot scraper or a bin
  P(m, "Mat", V(1.2, 0.08, 2.6), CF(at(s * 10.1, zc + s * 3.5, 1.1)), C(110, 86, 56), M.Fabric)
  for k = 0, rnd:NextInteger(1, 2) do
    local bz = zc + s * (5.9 + k * 0.5)
    cyl(m, "Milk", 0.38, 0.9, CF(at(s * 10.3, bz, 1.0)), C(240, 240, 232), M.Glass)
    cyl(m, "MilkTop", 0.2, 0.3, CF(at(s * 10.3, bz, 1.6)), C(196, 60, 50), M.Metal)
  end
  if n % 3 == 0 then
    cyl(m, "Bin", 1.5, 2.4, CF(at(s * 10.0, zc - s * 5.6, 1.75)), C(90, 96, 100), M.Metal)
    cyl(m, "BinLid", 1.7, 0.25, CF(at(s * 10.0, zc - s * 5.6, 3.05)), C(70, 76, 80), M.Metal)
  end
  m:SetAttribute("Z", zc); m:SetAttribute("Side", s)
  return m
end

-- ===== the two terraces and their lamps =====
local Z0 = 10
for i = 0, 7 do
  local zc = Z0 + W / 2 + i * W
  local nl, nr = 1 + i * 2, 2 + i * 2
  local ol, orr = {}, {}
  if nl == 7 then ol = { brick = C(126, 66, 50), door = C(44, 78, 62), lit = { 1, 0, 2 }, curtain = C(84, 110, 96) } end      -- the boy's house
  if nl == 5 then ol = { brick = C(138, 82, 58), door = C(96, 34, 34), lit = { 1, 2, 1 }, curtain = C(170, 120, 60) } end    -- next door: the family at dinner
  if nl == 9 then ol = { brick = C(112, 60, 48), door = C(38, 52, 86), lit = { 0, 1, 0 }, curtain = C(160, 180, 200) } end   -- the new baby: a night light upstairs
  house(nl, -1, zc, ol); house(nr, 1, zc, orr)
  lamp(nl, -8.2, zc + 3.6); lamp(nr, 8.2, zc - 3.6)
  task.wait()
end
for _, s in { -1, 1 } do   -- end piers that close each terrace
  for _, zz in { Z0 - 0.4, Z0 + 8 * W + 0.4 } do P(houses, "EndWall", V(D, H2 + 6, 0.8), CF(at(s * (11 + D / 2), zz, (H2 + 6) / 2)), C(86, 58, 50), M.Brick) end
end

-- ===== the bakery on the near corner (right side, across the cross road) =====
local bk = G("Bakery")
local bz = -30
P(bk, "Body", V(22, 20, 20), CF(at(22, bz, 10)), C(176, 150, 110), M.Plaster)
P(bk, "Plinth", V(22.6, 2, 20.6), CF(at(22, bz, 1)), stoneDark, M.Slate)
P(bk, "Roof", V(24, 1, 22), CF(at(22, bz, 20.5)), slate, M.Slate)
P(bk, "RoofTop", V(18, 3, 16), CF(at(22, bz, 22.5)), slate, M.Slate)
P(bk, "Chimney", V(3, 8, 3), CF(at(28, bz - 4, 27)), C(92, 60, 50), M.Brick)   -- cold: no smoke since the baker died
local shop = CF(at(22, bz + 10, 0))   -- shopfront faces +Z, toward the lane's corner
P(bk, "Fascia", V(18, 2.2, 0.5), shop * CF(0, 11.2, 0.3), C(54, 70, 64), M.Wood)
local fs = P(bk, "FasciaSign", V(16, 1.6, 0.2), shop * CF(0, 11.2, 0.6), C(54, 70, 64), M.Wood)
label(gui(fs, Enum.NormalId.Back, 50), "HOLT & SON  BAKERY", 0.5, 0.5, 0.94, 0.8, C(232, 214, 160), Enum.Font.Antique)
P(bk, "Awning", V(18, 0.25, 4), shop * CF(0, 9.6, 2.0) * A(rad(16), 0, 0), C(150, 60, 50), M.Fabric)
for k = -3, 3 do P(bk, "AwnStripe", V(1.2, 0.27, 4), shop * CF(k * 2.5, 9.62, 2.0) * A(rad(16), 0, 0), C(226, 214, 190), M.Fabric) end
for _, x in { -5.4, 5.4 } do    -- shuttered shop windows
  P(bk, "Shutter", V(6.4, 6.4, 0.3), shop * CF(x, 5.2, 0.25), C(86, 96, 92), M.DiamondPlate)
  P(bk, "ShutterSill", V(7, 0.5, 1), shop * CF(x, 1.9, 0.4), stone, M.Slate)
end
P(bk, "Door", V(3.6, 7.4, 0.3), shop * CF(0, 4.2, 0.2), C(54, 70, 64), M.Wood)
local cl = P(bk, "ClosedCard", V(2.0, 1.2, 0.1), shop * CF(0, 5.6, 0.42), C(236, 228, 208), M.SmoothPlastic)
label(gui(cl, Enum.NormalId.Back, 60), "CLOSED", 0.5, 0.5, 0.9, 0.8, C(150, 40, 40), F)
P(bk, "Step", V(5, 0.6, 1.6), shop * CF(0, 0.6, 1.0), stone, M.Slate)
for k = 1, 6 do    -- flowers and candles left on the step
  local fx, fz = -2.4 + k * 0.7, 1.2 + (k % 2) * 0.35
  cyl(bk, "Stem", 0.12, 0.9, shop * CF(fx, 1.3, fz) * A(rad(70), 0, rad(k * 11)), C(60, 110, 60), M.Fabric)
  ball(bk, "Flower", 0.5, shop * CF(fx, 1.2, fz + 0.5), ({ C(240, 236, 226), C(214, 120, 160), C(230, 190, 90) })[k % 3 + 1], M.Fabric)
end
for _, x in { -1.6, 1.9 } do
  cyl(bk, "Candle", 0.35, 0.7, shop * CF(x, 1.25, 0.6), C(236, 228, 208), M.SmoothPlastic)
  local fl = ball(bk, "CandleFlame", 0.22, shop * CF(x, 1.75, 0.6), C(255, 190, 100), M.Neon); fl.CastShadow = false
  light(fl, C(255, 170, 90), 0.5, 7)
end
local bl = lamp("Bakery", 14, bz + 15)   -- its lamp is dead: dark glass, no lights
bl.Glow.Material = M.Glass; bl.Glow.Color = C(30, 30, 34); bl.Glow.Light.Enabled = false; bl.Pool.Light.Enabled = false; bl.Moths.Moth.Enabled = false
for _, g in bl:GetChildren() do if g.Name == "Glass" then g.Color = C(60, 64, 70) end end
task.wait()

-- ===== the lamplighter's works (shed) and cottage, closing the far end =====
local lw = G("LampWorks")
local wz = 168
local wf = CF(at(8, wz - 9, 0)) * A(0, rad(180), 0)     -- works facade faces -Z, down the lane; local +z = into the works
wall(lw, "Front", wf, 26, 18, 0.8, { { -3.0, 3.0, 0.6, 10.5 }, { 6.5, 11, 4, 9.5 } }, C(104, 64, 52), M.Brick)
wall(lw, "Back", CF(at(8, wz + 9, 0)), 26, 18, 0.8, {}, C(96, 60, 50), M.Brick)
for _, e in { -1, 1 } do P(lw, "Side", V(0.8, 18, 18), CF(at(8 + e * 13, wz, 9)), C(96, 60, 50), M.Brick) end
P(lw, "Roof", V(28, 0.8, 20), CF(at(8, wz, 18.4)), slate, M.Slate)
P(lw, "RoofLantern", V(10, 2.5, 6), CF(at(8, wz, 20)), C(60, 62, 70), M.Metal)
P(lw, "Floor", V(26, 0.5, 18), CF(at(8, wz, 0.35)), C(84, 78, 74), M.Concrete)
P(lw, "DoorHead", V(7.4, 1, 0.6), wf * CF(0, 11, -0.3), stone, M.Slate)
local dl = P(lw, "DoorLeaf", V(3.0, 9.8, 0.4), wf * CF(-4.4, 5.5, -0.5) * A(0, rad(8), 0), C(46, 60, 56), M.WoodPlanks)   -- slid open: "his shed door was open"
P(lw, "DoorLeafR", V(3.0, 9.8, 0.4), wf * CF(1.5, 5.5, 0.1), C(46, 60, 56), M.WoodPlanks)
local pl = P(lw, "Plate", V(6.4, 1.3, 0.15), wf * CF(0, 12.4, -0.5), C(34, 34, 38), M.Metal)
label(gui(pl, Enum.NormalId.Back, 60), "LAMPLIGHTER", 0.5, 0.5, 0.92, 0.78, C(214, 178, 96), Enum.Font.Antique)
local wp = litPane(lw, V(4.3, 5.3, 0.1), wf * CF(8.75, 6.75, 0.3), C(170, 110, 56)); wp.Name = "WorksWindow"
for _, yy in { 4.1, 6.75, 9.4 } do P(lw, "WinBar", V(4.5, 0.25, 0.3), wf * CF(8.75, yy, -0.1), iron, M.Metal) end
P(lw, "WinBarV", V(0.25, 5.5, 0.3), wf * CF(8.75, 6.75, -0.1), iron, M.Metal)
for k = 0, 2 do   -- spare lamp heads and coils of wire by the door
  cyl(lw, "Drum", 1.8, 2.6, CF(at(-3 - k * 2.2, wz - 11, 1.5)), C(70 + k * 12, 64, 58), M.Metal)
end
P(lw, "Crate", V(2.6, 2.2, 2.6), CF(at(18, wz - 11.5, 1.3)), woodDark, M.WoodPlanks)
-- Mr. Pike's own cottage, left of the works, with his own lamp
local pk = G("PikeCottage")
local pf = CF(at(-16, wz - 7, 0)) * A(0, rad(180), 0)
wall(pk, "Front", pf, 16, 11, 0.8, { { -5.6, -2.4, 0.7, 7.6 }, { 0.6, 5, 3, 7.4 } }, C(160, 150, 130), M.Plaster)
wall(pk, "Back", CF(at(-16, wz + 7, 0)), 16, 11, 0.8, {}, C(150, 140, 122), M.Plaster)
for _, e in { -1, 1 } do P(pk, "Side", V(0.8, 11, 14), CF(at(-16 + e * 8, wz, 5.5)), C(150, 140, 122), M.Plaster) end
P(pk, "RoofF", V(17.5, 0.5, 9.6), CF(at(-16, wz - 3.8, 13.6)) * A(rad(-34), 0, 0), C(66, 50, 44), M.Slate)
P(pk, "RoofB", V(17.5, 0.5, 9.6), CF(at(-16, wz + 3.8, 13.6)) * A(rad(34), 0, 0), C(66, 50, 44), M.Slate)
P(pk, "Chimney", V(2.2, 7, 2.2), CF(at(-21, wz, 15)), C(92, 60, 50), M.Brick)
local _, pe = smoke(pk, CF(at(-21, wz, 18.8)), 0.6, V(0.5, 0, 0.35)); softSmoke(pe)
P(pk, "Door", V(3.0, 6.7, 0.3), pf * CF(-4, 4.05, -0.1), C(70, 50, 34), M.Wood)
local pn = litPane(pk, V(4.2, 4.2, 0.1), pf * CF(2.8, 5.2, 0.3), dimPane); pn.Name = "PikePane"
P(pk, "Sill", V(5.2, 0.4, 0.9), pf * CF(2.8, 2.8, -0.35), stone, M.Slate)
local pp = P(pk, "Number", V(1.3, 1.0, 0.12), pf * CF(-1.6, 6.2, -0.45), C(236, 228, 208), M.SmoothPlastic); pp.Name = "NoNumber"   -- a blank plaque: no name, no number
P(pk, "Bench", V(4.5, 0.4, 1.4), CF(at(-13, wz - 8.6, 1.6)), woodDark, M.Wood)
for _, e in { -1.9, 1.9 } do P(pk, "BenchLeg", V(0.4, 1.3, 1.2), CF(at(-13 + e, wz - 8.6, 0.8)), woodDark, M.Wood) end
lamp("Pike", -16, wz - 12)
task.wait()

-- ===== street furniture and things to read =====
local st = G("Street")
local function post(x, z, h) return cyl(st, "Post", 0.35, h, CF(at(x, z, h / 2 + 0.5)), iron, M.Metal) end
post(-8.4, 4, 9)
local ss = P(st, "StreetSign", V(0.15, 1.3, 6), CF(at(-8.4, 4, 9.2)), C(28, 40, 70), M.Metal)
for _, f in { Enum.NormalId.Left, Enum.NormalId.Right } do label(gui(ss, f, 60), "LAMP LANE", 0.5, 0.5, 0.92, 0.78, C(236, 232, 220), F) end
-- the town notice board: the rule, in the world
post(8.6, 6, 6); post(8.6, 10, 6)
local nb = P(st, "NoticeBoard", V(0.3, 4.2, 5), CF(at(8.6, 8, 4.6)), woodDark, M.Wood)
local ng = gui(nb, Enum.NormalId.Left, 50)
frame(ng, 0.5, 0.5, 0.94, 0.92, C(226, 214, 186))
label(ng, "TOWN NOTICE", 0.5, 0.16, 0.8, 0.16, C(120, 30, 30), F)
label(ng, "WHEN YOUR LIGHT GOES OUT", 0.5, 0.42, 0.86, 0.16, C(30, 30, 34), F)
label(ng, "STAY HOME. SAY GOODBYE.", 0.5, 0.64, 0.86, 0.14, C(30, 30, 34), F)
label(ng, "Do not touch the lamps.", 0.5, 0.84, 0.7, 0.1, C(90, 84, 76), Enum.Font.Gotham)
-- red pillar box
cyl(st, "PostBox", 1.8, 4.2, CF(at(8.8, 96, 2.65)), C(168, 36, 36), M.Metal)
cyl(st, "PostBoxCap", 2.0, 0.5, CF(at(8.8, 96, 5.0)), C(140, 30, 30), M.Metal)
P(st, "PostSlot", V(0.1, 0.3, 1.0), CF(at(7.88, 96, 3.9)), C(20, 20, 20), M.SmoothPlastic)
-- benches, a bicycle rack of handcarts, washing lines across the lane
for _, z in { 52, 124 } do
  P(st, "Bench", V(1.4, 0.4, 5), CF(at(-9.4, z, 1.9)), woodDark, M.Wood)
  P(st, "BenchBack", V(0.3, 1.8, 5), CF(at(-10.0, z, 2.9)), woodDark, M.Wood)
  for _, e in { -2.2, 2.2 } do P(st, "BenchLeg", V(1.2, 1.3, 0.3), CF(at(-9.4, z + e, 1.2)), iron, M.Metal) end
end
for _, z in { 38, 82, 110 } do
  local y = 17.5
  P(st, "Line", V(22, 0.08, 0.08), CF(at(0, z, y)), C(200, 196, 180), M.Fabric)
  for k = -3, 3 do
    local c = ({ C(226, 220, 204), C(150, 60, 50), C(84, 110, 150), C(214, 190, 110) })[(k + 4) % 4 + 1]
    local wsh = P(st, "Washing", V(1.8, 2.2 + (k % 2) * 0.8, 0.08), CF(at(k * 2.8, z, y - 1.3)) * A(rad(4 * (k % 3 - 1)), 0, 0), c, M.Fabric)
    wsh:SetAttribute("Sway", k)
  end
end
-- a handcart with lamp oil cans outside number 12, crates outside 4
P(st, "CartBed", V(3, 0.4, 5), CF(at(9.3, 86, 2.2)), woodDark, M.WoodPlanks)
for _, e in { -1, 1 } do local w = cyl(st, "CartWheel", 2.6, 0.3, CF(at(9.3 + e * 1.7, 86, 1.8)) * A(0, 0, rad(90)), woodDark, M.Wood) end
for k = 0, 2 do cyl(st, "OilCan", 1.0, 1.6, CF(at(9.3, 84.6 + k * 1.3, 3.2)), C(70, 90, 80), M.Metal) end
task.wait()

-- ===== built outward: side streets, the hill of lit houses, the clock tower, far lamps =====
local far = G("Beyond")
local function block(x, z, w, h, d, col, lit)
  local b = P(far, "FarHouse", V(w, h, d), CF(at(x, z, h / 2)), col, M.Brick)
  P(far, "FarRoof", V(w + 1, 2.4, d + 1), CF(at(x, z, h + 1.2)), slate, M.Slate)
  P(far, "FarRoofTop", V(w * 0.6, 2.4, d * 0.6), CF(at(x, z, h + 3.4)), slate, M.Slate)
  P(far, "FarChimney", V(2, 5, 2), CF(at(x + w * 0.3, z, h + 5)), C(92, 60, 50), M.Brick)
  if lit then
    for k = 1, lit do   -- neon window dots, no PointLights (cheap and never near a white surface)
      local wx, wy = x - w / 2 + (k * 2.7) % w, 4 + (k % 2) * 8
      for _, e in { -1, 1 } do
        local pz = litPane(far, V(1.8, 2.4, 0.15), CF(at(wx, z + e * (d / 2 + 0.05), wy)), (k % 3 == 0) and dimPane or warmPane); pz.Name = "FarPane"
      end
      for _, e in { -1, 1 } do
        local px = litPane(far, V(0.15, 2.4, 1.8), CF(at(x + e * (w / 2 + 0.05), z - d / 2 + (k * 3.1) % d, wy)), warmPane); px.Name = "FarPane"
      end
    end
  end
  return b
end
-- cross street by the bakery and the streets behind each terrace
for i = 0, 6 do
  for _, s in { -1, 1 } do
    block(s * (42 + (i % 2) * 3), 14 + i * 18, 14, 20 + (i % 3) * 3, 16, brickCols[i % #brickCols + 1], 3)
    block(s * (40 + i * 16), -34, 14, 18 + (i % 2) * 5, 14, brickCols[(i + 2) % #brickCols + 1], 3)
  end
end
-- the hill beyond the far end: terraces stepping up, each row higher and further
for row = 0, 4 do
  local zz, yy = 196 + row * 26, 6 + row * 9
  P(far, "Terrace", V(420, yy, 28), CF(at(0, zz, yy / 2 - 0.5)), C(40, 50, 44), M.Grass)
  for k = -7, 7 do
    local x = k * 26 + (row % 2) * 12 + rnd:NextNumber(-3, 3)
    local h = 14 + rnd:NextInteger(0, 8)
    local b = block(x, zz, 13, h, 12, brickCols[(k + row + 20) % #brickCols + 1], 3)
    for _, p in far:GetChildren() do end
  end
  for k = -6, 6 do   -- far streetlights: a neon bead on a thin post, one real light every third
    local x = k * 30 + row * 7
    cyl(far, "FarPost", 0.4, 12, CF(at(x, zz - 12, yy + 6)), iron, M.Metal)
    local g = ball(far, "FarGlow", 1.3, CF(at(x, zz - 12, yy + 12.4)), C(255, 196, 110), M.Neon); g.CastShadow = false
    if k % 3 == 0 then light(g, C(255, 190, 112), 1.0, 22) end
  end
  task.wait()
end
-- lift every hill house onto its terrace
for _, p in far:GetChildren() do
  local z = p.Position.Z - O.Z
  if z > 183 and (p.Name == "FarHouse" or p.Name == "FarRoof" or p.Name == "FarRoofTop" or p.Name == "FarChimney" or p.Name == "FarPane") then
    local row = math.floor((z - 183) / 26)
    p.CFrame = p.CFrame + V(0, 6 + row * 9 - 0.5, 0)
  end
end
-- the clock tower on the hill, right of the lane's axis so it sits over the lamplighter's roof in the long wide
local ct = G("ClockTower")
local tx, tz, ty = 46, 262, 24
P(ct, "Shaft", V(14, 70, 14), CF(at(tx, tz, ty + 35)), C(120, 112, 104), M.Cobblestone)
P(ct, "Band", V(15.5, 2, 15.5), CF(at(tx, tz, ty + 50)), stone, M.Slate)
P(ct, "Belfry", V(16, 14, 16), CF(at(tx, tz, ty + 77)), C(132, 124, 114), M.Cobblestone)
P(ct, "Spire1", V(13, 8, 13), CF(at(tx, tz, ty + 88)), slate, M.Slate)
P(ct, "Spire2", V(8, 9, 8), CF(at(tx, tz, ty + 96)), slate, M.Slate)
P(ct, "Spire3", V(3.5, 10, 3.5), CF(at(tx, tz, ty + 105)), slate, M.Slate)
local face = cyl(ct, "ClockFace", 11, 0.4, CF(at(tx, tz - 8.2, ty + 77)) * A(rad(90), 0, 0), C(244, 224, 170), M.Neon); face.CastShadow = false
light(face, C(255, 220, 150), 0.6, 30)
local hh = P(ct, "HourHand", V(0.5, 3.4, 0.2), CF(at(tx, tz - 8.5, ty + 77)) * A(0, 0, rad(-60)) * CF(0, 1.5, 0), C(30, 30, 34), M.Metal)
local mh = P(ct, "MinuteHand", V(0.35, 4.8, 0.2), CF(at(tx, tz - 8.55, ty + 77)) * A(0, 0, rad(40)) * CF(0, 2.2, 0), C(30, 30, 34), M.Metal)
for k = 0, 11 do P(ct, "Tick", V(0.4, 1.0, 0.15), CF(at(tx, tz - 8.45, ty + 77)) * A(0, 0, rad(k * 30)) * CF(0, 4.7, 0), C(30, 30, 34), M.Metal) end
-- moon
local moon = ball(far, "Moon", 46, CF(at(-170, 520, 300)), C(226, 232, 250), M.Neon); moon.CastShadow = false

local n = 0; for _ in root:GetDescendants() do n += 1 end
return "SetLampLane built: " .. n .. " instances, lamps " .. #lamps:GetChildren() .. ", houses " .. #houses:GetChildren()
