-- Lamp Lane v2 (Streetlight, 2026-12-24): a valley village lane at night. Run AFTER terrain.luau, BEFORE landscape.luau.
-- v1 (two brick terraces 22 studs apart) was rejected by zaiyh: "the street is like super small... the houses are too
-- close. There's no type of like landscape to it. It's just houses." Layout numbers now come from the Old Souls
-- channel's town frames (projects/streetlight/layout-vs-old-souls.md):
--   lane 16 wide, grass verge 4, low garden wall, front garden 16 deep, house fronts 56 apart across the lane,
--   DETACHED houses 14 wide on 36-stud lots (22-stud gaps of trees, hedges, washing), the two sides staggered,
--   a stream and stone bridge at the south end with the old town beyond, the lamplighter's works on a green with a
--   pond and an oak at the north end, a wooded ridge to the west, meadow hills to the east.
-- ONE glass-headed streetlight stands at every garden gate (the story's rule). Left side odd numbers 1..9 (the boy
-- lives at 7, zc 128; next door 5 has the family at dinner; 9 has the new baby), right side even 2..10.
-- Every lamp is a Model "Lamp_<n>" under root.Lamps with parts Glow (neon core + PointLight), Pool (SpotLight down),
-- Moths (emitter) so shot code can kill or relight one. Houses are hollow; 7 and 5 get rooms from interiors.luau.
local O = Vector3.new(52000, 2, 0)      -- y 2 = the top of the terrain floor (measured by raycast)
local FX = 28                           -- house fronts stand this far from the lane's centre line
local old = workspace:FindFirstChild("SetLampLane"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetLampLane"; root.Parent = workspace
root:SetAttribute("FX", FX)
-- @helpers
local A = CFrame.Angles
local brickCols = { C(124, 62, 48), C(110, 58, 46), C(134, 74, 54), C(98, 56, 48), C(140, 84, 60), C(118, 70, 58) }
local doorCols = { C(44, 78, 62), C(96, 34, 34), C(38, 52, 86), C(70, 50, 34), C(28, 30, 34), C(86, 70, 30), C(60, 36, 66), C(34, 70, 84) }
local stone, stoneDark, slate, iron = C(150, 144, 132), C(96, 92, 88), C(52, 56, 66), C(30, 30, 34)
local cream, woodDark, warmPane, dimPane = C(214, 204, 182), C(58, 40, 28), C(214, 132, 52), C(120, 76, 40)
local F = Enum.Font.GothamBold
-- chimney smoke at night: thin, pale blue-grey, drifting (the helper default is a black fire plume)
local function softSmoke(e) e.Rate = 4; e.Transparency = NS(0.6, 0.75, 1); e.Color = ColorSequence.new(C(120, 128, 150), C(150, 156, 176)); e.LightInfluence = 1 end
local wallCol = C(128, 124, 114)

-- ===== the bridge over the stream (z -32..-12) =====
local gr = G("Ground")
P(gr, "BridgeDeck", V(18, 1.2, 28), CF(at(0, -22, -0.75)), C(110, 106, 104), M.Cobblestone)
for _, s in { -1, 1 } do
  P(gr, "Parapet", V(1.4, 3.2, 30), CF(at(s * 9.6, -22, 1.2)), C(132, 126, 116), M.Cobblestone)
  P(gr, "ParapetCap", V(1.8, 0.4, 30.4), CF(at(s * 9.6, -22, 3.0)), stoneDark, M.Slate)
  P(gr, "BridgeFace", V(0.8, 5.5, 28), CF(at(s * 9.0, -22, -4.0)), C(120, 114, 106), M.Cobblestone)
  for _, zz in { -35.5, -8.5 } do
    P(gr, "Pier", V(2.6, 4.6, 2.6), CF(at(s * 9.6, zz, 1.9)), C(120, 114, 106), M.Cobblestone)
    P(gr, "PierCap", V(3.0, 0.5, 3.0), CF(at(s * 9.6, zz, 4.4)), stoneDark, M.Slate)
  end
end
for _, zz in { -30.5, -13.5 } do P(gr, "Abutment", V(18, 7, 3), CF(at(0, zz, -4.6)), C(104, 100, 96), M.Cobblestone) end
P(gr, "ArchShadow", V(16, 4.2, 14), CF(at(0, -22, -3.6)), C(26, 26, 30), M.Slate)
task.wait()

-- ===== a streetlight =====
local lamps = G("Lamps")
local function lamp(n, x, z)
  local m = G("Lamp_" .. n, lamps)
  local b = CF(at(x, z, 0))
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

-- ===== a detached house (hollow shell) with a gabled roof =====
local houses = G("Houses")
local W, D, H1, H2 = 14, 14, 11, 19        -- width along z, depth, first floor, eaves
local function house(n, s, zc, o)
  o = o or {}
  local m = G("House_" .. n, houses)
  local brick = o.brick or brickCols[(n * 3) % #brickCols + 1]
  local fx = s * FX
  local fcf = CF(at(fx, zc, 0)) * A(0, rad(s * 90), 0)          -- facade: local x along the street, +z into the house
  local function onF(lx, ly, out) return fcf * CF(lx, ly, -(out or 0)) end
  local holes = { { -5.2, -1.8, 0.7, 8.4 }, { 1.0, 5.6, 3.2, 8.2 }, { -5.6, -1.6, 12.6, 17 }, { 1.6, 5.6, 12.6, 17 } }
  wall(m, "Front", fcf, W, H2, 0.8, holes, brick, o.mat or M.Brick)
  wall(m, "Back", CF(at(s * (FX + D), zc, 0)) * A(0, rad(s * 90), 0), W, H2, 0.8, { { -3, 3, 3.2, 8 } }, brick, o.mat or M.Brick)
  for _, e in { -1, 1 } do   -- side walls with a stepped gable under the roof, a lit side window on the way up
    local wz2 = zc + e * (W / 2 - 0.35)
    P(m, "Side", V(D, H2, 0.7), CF(at(s * (FX + D / 2), wz2, H2 / 2)), brick, o.mat or M.Brick)
    for k = 0, 2 do P(m, "Gable", V(D * (1 - (k + 1) / 4), 1.5, 0.7), CF(at(s * (FX + D / 2), wz2, H2 + 0.75 + k * 1.5)), brick, o.mat or M.Brick) end
    if (n + e) % 3 ~= 0 then
      local sp = litPane(m, V(2.6, 3.4, 0.12), CF(at(s * (FX + D / 2), wz2 + e * 0.32, 14.6)), (n % 2 == 0) and dimPane or warmPane); sp.Name = "SidePane"
      P(m, "SideSill", V(3.4, 0.35, 0.5), CF(at(s * (FX + D / 2), wz2 + e * 0.45, 12.7)), stone, M.Slate)
    end
  end
  -- porch over the door, a lean-to on the far side
  P(m, "Porch", V(5.4, 0.3, 3.0), onF(-3.5, 9.6, 1.3) * A(rad(-16), 0, 0), slate, M.Slate)
  for _, e in { -2.4, 2.4 } do P(m, "PorchPost", V(0.35, 8.4, 0.35), onF(-3.5 + e, 4.6, 2.4), cream, M.Wood) end
  -- a low side wing on the window side, flush with the front, so the house sits wide on its plot
  local wzc = zc - s * (W / 2 + 3.4)
  local wcf = CF(at(s * (FX + 1), wzc, 0)) * A(0, rad(s * 90), 0)
  wall(m, "WingFront", wcf, 7.2, 9, 0.7, { { -1.8, 1.8, 3.2, 7.2 } }, o.wing or C(150, 140, 122), M.Plaster)
  P(m, "WingSide", V(10, 9, 0.7), CF(at(s * (FX + 6), wzc - s * 3.3, 4.5)), o.wing or C(150, 140, 122), M.Plaster)
  P(m, "WingBack", V(0.7, 9, 7.2), CF(at(s * (FX + 11), wzc, 4.5)), o.wing or C(150, 140, 122), M.Plaster)
  P(m, "WingRoof", V(11.6, 0.4, 8.6), CF(at(s * (FX + 5.6), wzc - s * 0.2, 10.3)) * A(rad(s * 16), 0, 0), slate, M.Slate)
  local wpn = litPane(m, V(3.4, 3.8, 0.1), wcf * CF(0, 5.2, 0.4), (n % 3 == 0) and warmPane or dimPane); wpn.Name = "WingPane"
  P(m, "WingSill", V(4.4, 0.35, 0.8), wcf * CF(0, 3.0, -0.3), stone, M.Slate)
  P(m, "WingBarV", V(0.2, 4, 0.2), wcf * CF(0, 5.2, -0.05), cream, M.Wood); P(m, "WingBarH", V(3.6, 0.2, 0.2), wcf * CF(0, 5.2, -0.05), cream, M.Wood)
  P(m, "Floor0", V(D, 0.6, W), CF(at(s * (FX + D / 2), zc, 0.4)), C(112, 84, 58), M.WoodPlanks)
  P(m, "Floor1", V(D, 0.5, W), CF(at(s * (FX + D / 2), zc, H1)), C(96, 72, 50), M.WoodPlanks)
  P(m, "Plinth", V(W, 1.6, 0.5), onF(0, 0.8, 0.25), stoneDark, M.Slate)
  P(m, "Course", V(W, 0.5, 0.35), onF(0, H1 + 0.4, 0.18), stone, M.Slate)
  P(m, "Eaves", V(W, 0.5, 1.2), onF(0, H2 + 0.1, 0.6), woodDark, M.Wood)
  P(m, "GutterPipe", V(W, 0.4, 0.4), onF(0, H2 - 0.4, 1.0), iron, M.Metal)
  cyl(m, "Downpipe", 0.35, H2 - 1.4, onF(6.5, (H2 - 1.4) / 2 + 0.6, 0.6), iron, M.Metal)
  -- roof: two slate slabs up to the ridge
  local run, rise = D / 2, 6
  local len, ang = math.sqrt(run * run + rise * rise) + 1.2, math.deg(math.atan2(rise, run))
  P(m, "RoofF", V(len, 0.5, W + 1.6), CF(at(s * (FX + run / 2 - 0.5), zc, H2 + rise / 2 + 0.2)) * A(0, 0, rad(s * ang)), slate, M.Slate)
  P(m, "RoofB", V(len, 0.5, W + 1.6), CF(at(s * (FX + run * 1.5 + 0.5), zc, H2 + rise / 2 + 0.2)) * A(0, 0, rad(-s * ang)), slate, M.Slate)
  P(m, "Ridge", V(0.8, 0.5, W + 1.6), CF(at(s * (FX + run), zc, H2 + rise + 0.35)), C(40, 42, 50), M.Slate)
  -- chimney on the party wall, two pots, smoke from one
  local cz = zc + (W / 2 - 0.35)
  P(m, "Chimney", V(3.2, 5, 1.8), CF(at(s * (FX + run - 1.5), cz, H2 + 9)), C(92, 60, 50), M.Brick)
  P(m, "ChimCap", V(3.6, 0.4, 2.2), CF(at(s * (FX + run - 1.5), cz, H2 + 11.6)), stoneDark, M.Slate)
  for _, dx in { -0.8, 0.8 } do cyl(m, "Pot", 0.8, 1.3, CF(at(s * (FX + run - 1.5) + dx, cz, H2 + 12.4)), C(150, 84, 56), M.Slate) end
  if o.smoke ~= false and n % 2 == 1 then local _, e = smoke(m, CF(at(s * (FX + run - 1.5) - 0.8, cz, H2 + 13.2)), 0.7, V(0.5, 0, 0.35)); softSmoke(e) end
  -- windows: stone surround, sill, white frame + glazing bars, pane (lit or dark), curtains
  local function window(x0, x1, y0, y1, lit, up)
    local cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    P(m, "Lintel", V(w + 1, 0.7, 0.5), onF(cx, y1 + 0.35, 0.15), stone, M.Slate)
    P(m, "Sill", V(w + 1, 0.4, 0.9), onF(cx, y0 - 0.2, 0.35), stone, M.Slate)
    for _, e in { -1, 1 } do P(m, "FrameV", V(0.3, h, 0.3), onF(cx + e * (w / 2 - 0.15), cy, -0.1), cream, M.Wood) end
    P(m, "FrameMid", V(0.22, h, 0.22), onF(cx, cy, -0.1), cream, M.Wood)
    for _, yy in { y0 + 0.15, cy, y1 - 0.15 } do P(m, "FrameH", V(w, 0.26, 0.26), onF(cx, yy, -0.1), cream, M.Wood) end
    if lit == 3 then
      local pn = P(m, "PaneGlass", V(w - 0.3, h - 0.3, 0.08), onF(cx, cy, -0.1), C(200, 220, 235), M.Glass); pn.Transparency = 0.82; pn.CastShadow = false
    elseif lit then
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
  if not o.open then window(1.0, 5.6, 3.2, 8.2, o.glass and 3 or (litSet[1] ~= 0 and litSet[1]), false) end
  window(-5.6, -1.6, 12.6, 17, litSet[2] ~= 0 and litSet[2], true)
  window(1.6, 5.6, 12.6, 17, litSet[3] ~= 0 and litSet[3], true)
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
  P(m, "Step", V(1.6, 0.5, 4.6), CF(at(s * (FX - 0.8), zc + s * 3.5, 0.8)), stone, M.Slate)
  -- doorstep life: milk bottles, a mat, a boot scraper or a bin
  P(m, "Mat", V(1.2, 0.08, 2.6), CF(at(s * (FX - 0.9), zc + s * 3.5, 1.1)), C(110, 86, 56), M.Fabric)
  for k = 0, rnd:NextInteger(1, 2) do
    local bz = zc + s * (5.9 + k * 0.5)
    cyl(m, "Milk", 0.38, 0.9, CF(at(s * (FX - 0.7), bz, 1.0)), C(240, 240, 232), M.Glass)
    cyl(m, "MilkTop", 0.2, 0.3, CF(at(s * (FX - 0.7), bz, 1.6)), C(196, 60, 50), M.Metal)
  end
  if n % 3 == 0 then
    cyl(m, "Bin", 1.5, 2.4, CF(at(s * (FX - 1), zc - s * 5.6, 1.75)), C(90, 96, 100), M.Metal)
    cyl(m, "BinLid", 1.7, 0.25, CF(at(s * (FX - 1), zc - s * 5.6, 3.05)), C(70, 76, 80), M.Metal)
  end
  m:SetAttribute("Z", zc); m:SetAttribute("Side", s)
  return m
end

-- ===== a front garden: low stone wall with a gate, stepping stones, beds, something lived-in =====
local gardens = G("Gardens")
local bloomCols = { C(196, 70, 80), C(230, 190, 90), C(214, 120, 160), C(236, 232, 222), C(120, 110, 190) }
local function garden(n, s, zc)
  local g = G("Garden_" .. n, gardens)
  local gz = zc + s * 3.5                       -- the gate lines up with the front door
  local function seg(z0, z1)
    if z1 - z0 < 0.5 then return end
    P(g, "Wall", V(1.3, 2.6, z1 - z0), CF(at(s * 12.6, (z0 + z1) / 2, 1.3)), wallCol, M.Cobblestone)
    P(g, "WallCap", V(1.7, 0.35, z1 - z0), CF(at(s * 12.6, (z0 + z1) / 2, 2.75)), stoneDark, M.Slate)
  end
  seg(zc - 18, gz - 3.3); seg(gz + 3.3, zc + 18)
  for _, e in { -1, 1 } do
    P(g, "GatePost", V(1.5, 3.8, 1.5), CF(at(s * 12.6, gz + e * 2.6, 1.9)), wallCol, M.Cobblestone)
    ball(g, "GateBall", 1.1, CF(at(s * 12.6, gz + e * 2.6, 4.3)), stoneDark, M.Slate)
  end
  P(g, "Gate", V(0.3, 2.6, 3.4), CF(at(s * 12.6, gz - 1.8, 1.6)) * A(0, rad(s * 55), 0) * CF(0, 0, 1.7), doorCols[n % #doorCols + 1], M.Wood)
  for k = 0, 5 do     -- stepping stones from the gate to the step
    P(g, "Stone", V(2.4, 0.3, 2.0 + (k % 2) * 0.5), CF(at(s * (14.6 + k * 2.2), gz + ((k % 2) - 0.5) * 0.5, 0.1)) * A(0, rad((k * 37) % 20 - 10), 0), C(140, 136, 128), M.Slate)
  end
  -- flower bed under the front window
  local bz2 = zc - s * 3.3
  P(g, "Bed", V(2.2, 0.5, 6.4), CF(at(s * (FX - 1.9), bz2, 0.2)), C(64, 46, 34), M.Ground)
  for k = 0, 8 do
    local px, pz = s * (FX - 1.5 - (k % 3) * 0.6), bz2 - 2.8 + k * 0.7
    cyl(g, "Stem", 0.12, 1.2 + (k % 3) * 0.4, CF(at(px, pz, 0.9 + (k % 3) * 0.2)), C(60, 120, 64), M.Fabric)
    ball(g, "Bloom", 0.6, CF(at(px, pz, 1.6 + (k % 3) * 0.4)), bloomCols[(k + n) % #bloomCols + 1], M.Fabric)
  end
  -- each garden has its own life
  local k3 = n % 4
  local cx, cz = s * 20, zc - s * 9.5
  if k3 == 0 then        -- vegetable rows and a wheelbarrow
    P(g, "VegBed", V(7, 0.5, 9), CF(at(cx, cz, 0.2)), C(60, 44, 32), M.Ground)
    for r = -1, 1 do for q = -3, 3 do ball(g, "Cabbage", 0.9, CF(at(cx + r * 2.2, cz + q * 1.2, 0.7)), C(70 + q * 6, 130, 70), M.Fabric) end end
    P(g, "BarrowTub", V(2.2, 1.2, 3.2), CF(at(cx + s * 5, cz + 3, 1.7)) * A(rad(8), 0, 0), C(84, 110, 96), M.Metal)
    cyl(g, "BarrowWheel", 1.4, 0.3, CF(at(cx + s * 5, cz + 1.2, 0.7)) * A(0, 0, rad(90)), woodDark, M.Wood)
    for _, e in { -0.9, 0.9 } do P(g, "BarrowHandle", V(0.2, 0.2, 2.6), CF(at(cx + s * 5 + e, cz + 5.2, 1.6)), woodDark, M.Wood) end
  elseif k3 == 1 then    -- a bench and a bird bath
    P(g, "Bench", V(1.6, 0.4, 5), CF(at(cx, cz, 1.7)), woodDark, M.Wood)
    P(g, "BenchBack", V(0.3, 1.8, 5), CF(at(cx + s * 0.7, cz, 2.7)), woodDark, M.Wood)
    for _, e in { -2.2, 2.2 } do P(g, "BenchLeg", V(1.4, 1.5, 0.3), CF(at(cx, cz + e, 0.75)), iron, M.Metal) end
    cyl(g, "BirdBathStem", 0.7, 2.6, CF(at(cx - s * 4, cz - 3, 1.3)), stone, M.Slate)
    cyl(g, "BirdBath", 2.6, 0.5, CF(at(cx - s * 4, cz - 3, 2.8)), stone, M.Slate)
    local wtr = cyl(g, "BirdBathWater", 2.2, 0.1, CF(at(cx - s * 4, cz - 3, 3.02)), C(70, 110, 150), M.Glass); wtr.Reflectance = 0.3
  elseif k3 == 2 then    -- a child's swing and a ball
    for _, e in { -2.4, 2.4 } do
      P(g, "SwingLeg", V(0.4, 8.4, 0.4), CF(at(cx, cz + e, 4.1)) * A(rad(e * 4), 0, 0), woodDark, M.Wood)
    end
    P(g, "SwingBar", V(0.4, 0.4, 5.6), CF(at(cx, cz, 8.2)), woodDark, M.Wood)
    for _, e in { -0.8, 0.8 } do P(g, "SwingRope", V(0.08, 5.6, 0.08), CF(at(cx, cz + e, 5.3)), C(200, 190, 160), M.Fabric) end
    local seat = P(g, "SwingSeat", V(0.9, 0.2, 2.0), CF(at(cx, cz, 2.5)), C(150, 60, 50), M.Wood); seat:SetAttribute("Sway", 1)
    ball(g, "Ball", 1.3, CF(at(cx - s * 3.5, cz + 4, 0.65)), C(214, 80, 66), M.SmoothPlastic)
  else                   -- a rain barrel, a watering can and a kennel
    cyl(g, "RainBarrel", 2.4, 3.2, CF(at(s * (FX - 1.6), zc + s * 6.2, 1.6)), C(96, 70, 48), M.WoodPlanks)
    P(g, "Kennel", V(3, 2.4, 3.4), CF(at(cx, cz, 1.2)), C(120, 84, 56), M.WoodPlanks)
    P(g, "KennelRoof", V(3.6, 0.3, 4.0), CF(at(cx, cz, 2.9)) * A(0, 0, rad(12)), C(150, 60, 50), M.Wood)
    P(g, "KennelDoor", V(0.1, 1.5, 1.4), CF(at(cx - s * 1.52, cz, 0.8)), C(26, 22, 22), M.SmoothPlastic)
    cyl(g, "WateringCan", 1.1, 1.2, CF(at(cx - s * 4, cz + 4, 0.6)), C(84, 130, 110), M.Metal)
  end
  -- washing line in the side garden (it sways)
  local wzl = zc + s * 13
  for _, e in { 0, 1 } do P(g, "LinePost", V(0.35, 8, 0.35), CF(at(s * (FX + 2 + e * 12), wzl, 4)), woodDark, M.Wood) end
  P(g, "Line", V(12, 0.08, 0.08), CF(at(s * (FX + 8), wzl, 7.6)), C(200, 196, 180), M.Fabric)
  for k = 0, 3 do
    local c = ({ C(226, 220, 204), C(150, 60, 50), C(84, 110, 150), C(214, 190, 110) })[(k + n) % 4 + 1]
    local wsh = P(g, "Washing", V(2.0, 2.4 + (k % 2) * 0.8, 0.08), CF(at(s * (FX + 3.6 + k * 2.9), wzl, 6.2 - (k % 2) * 0.4)), c, M.Fabric)
    wsh:SetAttribute("Sway", k)
  end
end

-- ===== the lots: left odd, right even, staggered so every house looks at a gap =====
local LOTS = {}
for i = 0, 4 do table.insert(LOTS, { 1 + i * 2, -1, 20 + i * 36 }); table.insert(LOTS, { 2 + i * 2, 1, 36 + i * 36 }) end
local plaster = { C(206, 190, 160), C(170, 182, 176), C(196, 170, 140), C(184, 176, 190) }
for _, lot in LOTS do
  local n, s, zc = lot[1], lot[2], lot[3]
  local o = {}
  if n % 3 == 1 then o.mat = M.Plaster; o.brick = plaster[n % #plaster + 1] end
  if n == 7 then o = { brick = C(126, 66, 50), door = C(44, 78, 62), lit = { 1, 0, 2 }, curtain = C(84, 110, 96), glass = true } end      -- the boy's house
  if n == 5 then o = { brick = C(138, 82, 58), door = C(96, 34, 34), lit = { 1, 2, 1 }, curtain = C(170, 120, 60), glass = true } end    -- next door: the family at dinner
  if n == 9 then o = { brick = C(196, 184, 160), mat = M.Plaster, door = C(38, 52, 86), lit = { 0, 1, 0 }, curtain = C(160, 180, 200) } end   -- the new baby: a night light upstairs
  house(n, s, zc, o); garden(n, s, zc)
  lamp(n, s * 10.2, zc - s * 3.6)          -- on the verge, in line with the front window
  task.wait()
end

-- ===== the bakery on the near corner (right side, across the cross road) =====
local bk = G("Bakery")
local bz = -62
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
local wz = 228
local wf = CF(at(8, wz - 9, 0)) * A(0, rad(180), 0)     -- works facade faces -Z, down the lane; local +z = into the works
wall(lw, "Front", wf, 26, 24, 0.8, { { -3.0, 3.0, 0.6, 10.5 }, { 6.5, 11, 4, 9.5 } }, C(104, 64, 52), M.Brick)
wall(lw, "Back", CF(at(8, wz + 9, 0)), 26, 24, 0.8, {}, C(96, 60, 50), M.Brick)
for _, e in { -1, 1 } do P(lw, "Side", V(0.8, 24, 18), CF(at(8 + e * 13, wz, 12)), C(96, 60, 50), M.Brick) end
P(lw, "Roof", V(28, 0.8, 20), CF(at(8, wz, 24.4)), slate, M.Slate)
P(lw, "RoofLantern", V(10, 2.5, 6), CF(at(8, wz, 26)), C(60, 62, 70), M.Metal)
P(lw, "Floor", V(26, 0.7, 18), CF(at(8, wz, 0.25)), C(84, 78, 74), M.Concrete)
P(lw, "DoorHead", V(7.4, 1, 0.6), wf * CF(0, 11, -0.3), stone, M.Slate)
local dl = P(lw, "DoorLeaf", V(3.0, 9.8, 0.4), wf * CF(-4.4, 5.5, -0.5) * A(0, rad(8), 0), C(46, 60, 56), M.WoodPlanks)   -- slid open: "his shed door was open"
P(lw, "DoorLeafR", V(3.0, 9.8, 0.4), wf * CF(1.5, 5.5, 0.1), C(46, 60, 56), M.WoodPlanks)
local pl = P(lw, "Plate", V(6.4, 1.3, 0.15), wf * CF(0, 12.4, -0.5), C(34, 34, 38), M.Metal)
label(gui(pl, Enum.NormalId.Back, 60), "LAMPLIGHTER", 0.5, 0.5, 0.92, 0.78, C(214, 178, 96), Enum.Font.Antique)
local wp = P(lw, "WorksWindow", V(4.3, 5.3, 0.08), wf * CF(8.75, 6.75, 0.1), C(200, 220, 235), M.Glass); wp.Transparency = 0.82; wp.CastShadow = false
for _, yy in { 4.1, 6.75, 9.4 } do P(lw, "WinBar", V(4.5, 0.25, 0.3), wf * CF(8.75, yy, -0.1), iron, M.Metal) end
P(lw, "WinBarV", V(0.25, 5.5, 0.3), wf * CF(8.75, 6.75, -0.1), iron, M.Metal)
for k = 0, 2 do   -- spare lamp heads and coils of wire by the door
  cyl(lw, "Drum", 1.8, 2.6, CF(at(-3 - k * 2.2, wz - 11, 1.5)), C(70 + k * 12, 64, 58), M.Metal)
end
P(lw, "Crate", V(2.6, 2.2, 2.6), CF(at(18, wz - 11.5, 1.3)), woodDark, M.WoodPlanks)
-- Mr. Pike's own cottage, left of the works, with his own lamp
local pk = G("PikeCottage")
local pf = CF(at(-25, wz - 7, 0)) * A(0, rad(180), 0)
wall(pk, "Front", pf, 16, 11, 0.8, { { -5.6, -2.4, 0.7, 7.6 }, { 0.6, 5, 3, 7.4 } }, C(160, 150, 130), M.Plaster)
wall(pk, "Back", CF(at(-25, wz + 7, 0)), 16, 11, 0.8, {}, C(150, 140, 122), M.Plaster)
for _, e in { -1, 1 } do P(pk, "Side", V(0.8, 11, 14), CF(at(-25 + e * 8, wz, 5.5)), C(150, 140, 122), M.Plaster) end
P(pk, "RoofF", V(17.5, 0.5, 9.6), CF(at(-25, wz - 3.8, 13.6)) * A(rad(-34), 0, 0), C(66, 50, 44), M.Slate)
P(pk, "RoofB", V(17.5, 0.5, 9.6), CF(at(-25, wz + 3.8, 13.6)) * A(rad(34), 0, 0), C(66, 50, 44), M.Slate)
P(pk, "Chimney", V(2.2, 7, 2.2), CF(at(-30, wz, 15)), C(92, 60, 50), M.Brick)
local _, pe = smoke(pk, CF(at(-30, wz, 18.8)), 0.6, V(0.5, 0, 0.35)); softSmoke(pe)
P(pk, "Door", V(3.0, 6.7, 0.3), pf * CF(-4, 4.05, -0.1), C(70, 50, 34), M.Wood)
local pn = litPane(pk, V(4.2, 4.2, 0.1), pf * CF(2.8, 5.2, 0.3), dimPane); pn.Name = "PikePane"
P(pk, "Sill", V(5.2, 0.4, 0.9), pf * CF(2.8, 2.8, -0.35), stone, M.Slate)
local pp = P(pk, "Number", V(1.3, 1.0, 0.12), pf * CF(-1.6, 6.2, -0.45), C(236, 228, 208), M.SmoothPlastic); pp.Name = "NoNumber"   -- a blank plaque: no name, no number
P(pk, "Bench", V(4.5, 0.4, 1.4), CF(at(-22, wz - 8.6, 1.6)), woodDark, M.Wood)
for _, e in { -1.9, 1.9 } do P(pk, "BenchLeg", V(0.4, 1.3, 1.2), CF(at(-22 + e, wz - 8.6, 0.8)), woodDark, M.Wood) end
lamp("Pike", -0.75, wz - 17)   -- right outside the works window: he watches his own light from his chair
task.wait()

-- ===== lane furniture and things to read =====
local st = G("Street")
local function post(x, z, h) return cyl(st, "Post", 0.35, h, CF(at(x, z, h / 2)), iron, M.Metal) end
post(-10.4, -4, 9)
local ss = P(st, "StreetSign", V(0.15, 1.3, 6), CF(at(-10.4, -4, 8.7)), C(28, 40, 70), M.Metal)
for _, f in { Enum.NormalId.Left, Enum.NormalId.Right } do label(gui(ss, f, 60), "LAMP LANE", 0.5, 0.5, 0.92, 0.78, C(236, 232, 220), F) end
-- the town notice board: the rule, in the world
post(10.4, -2, 6); post(10.4, 2, 6)
local nb = P(st, "NoticeBoard", V(0.3, 4.2, 5), CF(at(10.4, 0, 4.2)), woodDark, M.Wood)
local ng = gui(nb, Enum.NormalId.Left, 50)
frame(ng, 0.5, 0.5, 0.94, 0.92, C(226, 214, 186))
label(ng, "TOWN NOTICE", 0.5, 0.16, 0.8, 0.16, C(120, 30, 30), F)
label(ng, "WHEN YOUR LIGHT GOES OUT", 0.5, 0.42, 0.86, 0.16, C(30, 30, 34), F)
label(ng, "STAY HOME. SAY GOODBYE.", 0.5, 0.64, 0.86, 0.14, C(30, 30, 34), F)
label(ng, "Do not touch the lamps.", 0.5, 0.84, 0.7, 0.1, C(90, 84, 76), Enum.Font.Gotham)
-- red pillar box, a handcart of lamp oil
cyl(st, "PostBox", 1.8, 4.2, CF(at(10.4, 90, 2.1)), C(168, 36, 36), M.Metal)
cyl(st, "PostBoxCap", 2.0, 0.5, CF(at(10.4, 90, 4.45)), C(140, 30, 30), M.Metal)
P(st, "PostSlot", V(0.1, 0.3, 1.0), CF(at(9.48, 90, 3.4)), C(20, 20, 20), M.SmoothPlastic)
P(st, "CartBed", V(3, 0.4, 5), CF(at(5.6, 158, 1.7)), woodDark, M.WoodPlanks)
for _, e in { -1, 1 } do cyl(st, "CartWheel", 2.6, 0.3, CF(at(5.6 + e * 1.7, 158, 1.3)) * A(0, 0, rad(90)), woodDark, M.Wood) end
for k = 0, 2 do cyl(st, "OilCan", 1.0, 1.6, CF(at(5.6, 156.6 + k * 1.3, 2.7)), C(70, 90, 80), M.Metal) end
for _, e in { -1, 1 } do P(st, "CartShaft", V(0.2, 0.2, 3.4), CF(at(5.6 + e * 1.2, 162, 1.4)) * A(rad(-12), 0, 0), woodDark, M.Wood) end
-- the well on the green, benches round the oak (the oak itself is planted by landscape.luau at -15, 203)
local wl = G("Well", st)
for k = 0, 11 do P(wl, "Ring", V(1.5, 2.6, 1.0), CF(at(-2, 190, 1.3)) * A(0, rad(k * 30), 0) * CF(0, 0, 2.6), wallCol, M.Cobblestone) end
for _, e in { -1, 1 } do P(wl, "Post", V(0.4, 6, 0.4), CF(at(-2 + e * 2.8, 190, 3)), woodDark, M.Wood) end
P(wl, "Roof", V(7.4, 0.3, 3.4), CF(at(-2, 190.9, 6.6)) * A(rad(28), 0, 0), slate, M.Slate)
P(wl, "Roof", V(7.4, 0.3, 3.4), CF(at(-2, 189.1, 6.6)) * A(rad(-28), 0, 0), slate, M.Slate)
cyl(wl, "Windlass", 0.5, 5.6, CF(at(-2, 190, 5.0)) * A(0, 0, rad(90)), woodDark, M.Wood)
P(wl, "Rope", V(0.08, 2.6, 0.08), CF(at(-2, 190, 3.6)), C(200, 190, 160), M.Fabric)
cyl(wl, "Bucket", 1.0, 1.0, CF(at(-2, 190, 2.9)), C(96, 70, 48), M.WoodPlanks)
for k = 0, 2 do
  local a = rad(200 + k * 55)
  local bc = CF(at(-15 + math.cos(a) * 7.5, 203 + math.sin(a) * 7.5, 0)) * A(0, -a, 0)
  P(st, "GreenBench", V(1.5, 0.4, 4.6), bc * CF(0, 1.7, 0), woodDark, M.Wood)
  for _, e in { -2, 2 } do P(st, "GreenBenchLeg", V(1.3, 1.5, 0.3), bc * CF(0, 0.75, e), iron, M.Metal) end
end
-- reeds and a little jetty at the pond (30, 206)
for k = 0, 13 do
  local a = rad(k * 26)
  cyl(st, "Reed", 0.18, 3 + (k % 3), CF(at(30 + math.cos(a) * 13.2, 206 + math.sin(a) * 13.2, 0.6)) * A(rad((k % 3 - 1) * 5), 0, 0), C(70, 110, 70), M.Fabric)
end
P(st, "Jetty", V(3, 0.3, 8), CF(at(22, 198, 0.2)) * A(0, rad(-40), 0), woodDark, M.WoodPlanks)
task.wait()

local n = 0; for _ in root:GetDescendants() do n += 1 end
return "SetLampLane v2 built: " .. n .. " instances, lamps " .. #lamps:GetChildren() .. ", houses " .. #houses:GetChildren()
