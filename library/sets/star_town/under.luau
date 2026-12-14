-- Star Town, LOWER level (star-gap, 2026-12-14). One world: Lower Town on the ground, Upper Town on a deck on stilts
-- above it (upper.luau). Prep recipe: real materials, plain painted walls, two PointLights per lamp, many small warm
-- lights near the actors (string lights, door lanterns, lit windows), one mood: teal shadow with warm lanterns.
-- Origin O, ground top y 0, street along Z (x -10..10), square x -24..24 z -22..22 under the Gap (x -5..5, z -5..5).
-- Deck: bottom y 28, top y 31, x -80..80, z -100..100. Rebuilds workspace.StarTown.Under.
local O = Vector3.new(12000, 0, 0)
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material
local town = workspace:FindFirstChild("StarTown")
if not town then town = Instance.new("Model"); town.Name = "StarTown"; town.Parent = workspace end
local old = town:FindFirstChild("Under"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "Under"
local chunk
local function newChunk(name) chunk = Instance.new("Model"); chunk.Name = name end
local function flush() chunk.Parent = root; task.wait() end
local function P(name, size, cf, color, mat, shape, parent)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or chunk; return p
end
local function at(x, y, z) return CF(O + V(x, y, z)) end
local function light(part, col, b, r, sh) local l = Instance.new("PointLight"); l.Color = col; l.Brightness = b; l.Range = r; l.Shadows = sh or false; l.Parent = part; return l end
local function lamp(part, col, b, r, sh) light(part, col, b, r, sh); return light(part, col, b * 0.25, math.min(22, r * 2)) end
local function text(part, face, s, color, ppu, font)
  local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = ppu or 50
  g.LightInfluence = 0.6; g.Parent = part
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = s
  t.Font = font or Enum.Font.FredokaOne; t.TextScaled = true; t.TextColor3 = color; t.Parent = g; return t
end
local function cylY(name, d, h, cf, color, mat) return P(name, V(h, d, d), cf * CFrame.Angles(0, 0, rad(90)), color, mat, Enum.PartType.Cylinder) end

local WARM, BULB, WIN = C(255, 206, 150), C(230, 120, 44), C(214, 120, 52)
local stone, stoneDark, woodC, woodD = C(104, 112, 118), C(70, 76, 82), C(118, 84, 58), C(78, 56, 40)
local ROOFS = { { C(118, 70, 56), M.ClayRoofTiles }, { C(134, 84, 62), M.ClayRoofTiles }, { C(96, 62, 52), M.ClayRoofTiles }, { C(104, 84, 64), M.WoodPlanks }, { C(84, 86, 90), M.Slate }, { C(120, 100, 80), M.WoodPlanks } }
local CLOTH = { C(112, 66, 60), C(66, 76, 96), C(132, 124, 108), C(120, 104, 70), C(76, 90, 74), C(100, 86, 96) } -- faded, grey-washed: a broke town's washing
local PLASTER = { C(110, 116, 110), C(128, 118, 100), C(102, 106, 112), C(120, 104, 90), C(98, 110, 100), C(116, 110, 106) }
local CHAR, SOOT, GRIME = C(42, 38, 36), C(28, 26, 26), C(70, 66, 58)
local rng = Random.new(7)

---------------------------------------------------------------- ground
newChunk("Ground")
P("Ground", V(420, 2, 420), at(0, -0.95, 0), C(64, 62, 58), M.Ground)
P("Street", V(20, 0.4, 400), at(0, 0.2, 0), C(98, 96, 92), M.Cobblestone)
P("Square", V(48, 0.42, 44), at(0, 0.21, 0), C(112, 108, 100), M.Pavement)
cylY("GapCircle", 12, 0.44, at(0, 0.22, 0), C(88, 92, 96), M.Slate)
for _, x in { -10.4, 10.4 } do P("Kerb", V(0.8, 0.6, 400), at(x, 0.3, 0), stone, M.Concrete) end
for _, x in { -11.6, 11.6 } do P("Walk", V(2.2, 0.5, 400), at(x, 0.25, 0), C(118, 112, 104), M.Pavement) end
flush()

---------------------------------------------------------------- street dressing (zaiyh 2026-12-14: Lower Town needs the same
-- detail pass Upper Town got, poor instead of rich; Old Souls night streets: lived-in, props at every door)
local SHUT = { C(96, 132, 112), C(132, 104, 84), C(98, 120, 150), C(150, 116, 80), C(128, 140, 118) }
local function wb(name, size, cf, col, mat, shape, m) local p = P(name, size, cf, col, mat, shape, m); p.CanQuery = false; return p end
local function dress(m, xf, z, w, h, side, dz, o)
  local out = -side -- toward the street
  local fx = xf + out * 0.15
  -- half-timber beams and a drainpipe on the facade
  wb("Beam", V(0.3, 0.5, w), at(fx, h * 0.5, z), woodD, M.Wood, nil, m)
  for _, bz in { z - w / 2 + 0.3, z + w / 2 - 0.3 } do wb("Post", V(0.3, h, 0.5), at(fx, h / 2, bz), woodD, M.Wood, nil, m) end
  local pz = z + w / 2 - 1
  cylY("Drainpipe", 0.35, h - 1, at(fx + out * 0.2, (h - 1) / 2 + 0.5, pz), C(70, 74, 78), M.CorrodedMetal).Parent = m
  wb("DrainShoe", V(0.6, 0.3, 0.6), at(fx + out * 0.35, 0.65, pz), C(70, 74, 78), M.CorrodedMetal, nil, m)
  -- dirt: a grime band at the base and rain streaks down from the cornice and the sills
  wb("GrimeBand", V(0.08, 3.2, w), at(fx - side * 0.03, 2.4, z), o.burned and SOOT or GRIME, M.Slate, nil, m).Transparency = 0.15
  wb("DampMoss", V(0.1, 0.9, w * 0.7), at(fx + out * 0.01, 1.4, z + rng:NextNumber(-w * 0.15, w * 0.15)), C(56, 74, 46), M.Grass, nil, m)
  for i = 1, rng:NextInteger(4, 7) do
    local sl = rng:NextNumber(2, h * 0.6)
    local st = wb("Streak", V(0.06, sl, rng:NextNumber(0.5, 1.2)), at(fx + out * 0.02, h - sl / 2, z + rng:NextNumber(-w / 2 + 0.5, w / 2 - 0.5)), o.burned and SOOT or GRIME, M.Slate, nil, m); st.Transparency = 0.2
  end
  -- cracks: thin zigzags
  for i = 1, rng:NextInteger(1, 3) do
    local cy, cz = rng:NextNumber(2, h - 2), z + rng:NextNumber(-w / 2 + 1, w / 2 - 1)
    for k = 0, 3 do wb("Crack", V(0.06, 1.5, 0.14), at(fx + out * 0.03, cy - k * 1.1, cz + (k % 2) * 0.35) * CFrame.Angles((k % 2 == 0) and rad(18) or rad(-18), 0, 0), SOOT, M.Slate, nil, m) end
  end
  -- plaster fallen off down to the laths
  if rng:NextNumber() < 0.45 then
    local hz, hy = z + rng:NextNumber(-w / 2 + 1.5, w / 2 - 1.5), rng:NextNumber(2, h - 3)
    wb("PlasterHole", V(0.08, rng:NextNumber(1.2, 2.4), rng:NextNumber(1.4, 2.8)), at(fx + out * 0.02, hy, hz), C(96, 76, 58), M.WoodPlanks, nil, m)
    for k = 1, 3 do wb("PlasterChunk", V(rng:NextNumber(0.3, 0.6), 0.25, rng:NextNumber(0.3, 0.6)), at(xf + out * rng:NextNumber(0.6, 1.4), 0.62, hz + rng:NextNumber(-1, 1)) * CFrame.Angles(0, rng:NextNumber(0, 3), rng:NextNumber(-0.3, 0.3)), C(160, 156, 146), M.Plaster, nil, m) end
  end
  -- crumbling plaster: bare brick patches
  for i = 1, rng:NextInteger(1, 3) do
    wb("BrickPatch", V(0.1, rng:NextNumber(0.8, 2), rng:NextNumber(1, 2.4)), at(fx, rng:NextNumber(1.5, h - 2), z + rng:NextNumber(-w / 2 + 1.5, w / 2 - 1.5)), C(132, 82, 64), M.Brick, nil, m)
  end
  -- awning over the door (cloth, some torn) on about half the houses
  if not o.dark and rng:NextNumber() < 0.5 then
    local ac = CLOTH[rng:NextInteger(1, #CLOTH)]
    wb("Awning", V(1.8, 0.12, 4.2), at(fx + out * 0.9, 7.6, dz) * CFrame.Angles(0, 0, out * rad(-22)), ac, M.Fabric, nil, m)
    for k = -1, 1 do wb("AwningStripe", V(1.82, 0.13, 0.4), at(fx + out * 0.9, 7.61, dz + k * 1.4) * CFrame.Angles(0, 0, out * rad(-22)), ac:Lerp(C(240, 230, 210), 0.5), M.Fabric, nil, m) end
  end
  -- doorstep life: barrels, crates, sacks, buckets, brooms, a bench, firewood, pots, a cart now and then
  local slots = {}
  for s = z - w / 2 + 1.2, z + w / 2 - 1.2, 1.6 do if math.abs(s - dz) > 2.4 then slots[#slots + 1] = s end end
  for _, s in slots do
    local r = rng:NextNumber()
    local x0 = xf + out * rng:NextNumber(0.7, 1.4)
    if r < 0.14 then cylY("Barrel", 1.3, 1.7, at(x0, 1.35, s), C(96, 66, 44), M.Wood).Parent = m; cylY("Hoop", 1.36, 0.12, at(x0, 1.8, s), C(60, 60, 60), M.Metal).Parent = m
    elseif r < 0.26 then wb("Crate", V(1.2, 1.1, 1.2), at(x0, 1.05, s) * CFrame.Angles(0, rng:NextNumber(-0.3, 0.3), 0), C(138, 106, 70), M.WoodPlanks, nil, m)
      if rng:NextNumber() < 0.5 then wb("Crate", V(0.9, 0.8, 0.9), at(x0, 2, s) * CFrame.Angles(0, rng:NextNumber(-0.5, 0.5), 0), C(126, 96, 64), M.WoodPlanks, nil, m) end
    elseif r < 0.36 then wb("Sack", V(1, 1.1, 0.8), at(x0, 1, s) * CFrame.Angles(rad(rng:NextNumber(-10, 10)), rng:NextNumber(0, 3), 0), C(170, 150, 112), M.Fabric, Enum.PartType.Ball, m)
    elseif r < 0.44 then cylY("Bucket", 0.7, 0.7, at(x0, 0.85, s), C(110, 112, 116), M.CorrodedMetal).Parent = m
      wb("Broom", V(0.12, 3, 0.12), at(xf + out * 0.45, 2, s) * CFrame.Angles(0, 0, out * rad(12)), woodC, M.Wood, nil, m)
    elseif r < 0.52 then wb("BenchSeat", V(0.9, 0.2, 2.8), at(xf + out * 0.9, 1.4, s), woodC, M.WoodPlanks, nil, m)
      for _, k in { -1.1, 1.1 } do wb("BenchLeg", V(0.7, 0.9, 0.2), at(xf + out * 0.9, 0.95, s + k), woodD, M.Wood, nil, m) end
    elseif r < 0.60 then for k = 0, 2 do for j = 0, 2 - k do cylY("Log", 0.45, 1.6, at(xf + out * 0.7, 0.75 + k * 0.4, s - 0.5 + j * 0.48 + k * 0.24) * CFrame.Angles(0, 0, rad(90)), C(110, 80, 56), M.Wood).Parent = m end end
    elseif r < 0.70 then wb("Pot", V(0.8, 0.7, 0.8), at(x0, 0.85, s), C(150, 84, 60), M.Brick, nil, m); wb("PotPlant", V(1, 1, 1), at(x0, 1.6, s), C(70, 110, 64), M.Grass, Enum.PartType.Ball, m)
    elseif r < 0.73 then
      -- a hand cart with a broken wheel
      wb("CartBed", V(1.8, 0.3, 3.2), at(xf + out * 2.0, 1.4, s) * CFrame.Angles(0, 0, out * rad(6)), woodC, M.WoodPlanks, nil, m)
      cylY("CartWheel", 1.6, 0.2, at(xf + out * 2.0, 0.9, s) * CFrame.Angles(0, rad(90), 0), woodD, M.Wood).Parent = m
      wb("CartHandle", V(0.15, 0.15, 2.6), at(xf + out * 2.0, 1.4, s + 2.6), woodD, M.Wood, nil, m)
    end
  end
  -- rubble and a fallen plank
  for i = 1, rng:NextInteger(2, 5) do wb("Rubble", V(rng:NextNumber(0.4, 0.9), rng:NextNumber(0.3, 0.6), rng:NextNumber(0.4, 0.9)), at(xf + out * rng:NextNumber(0.6, 2.2), 0.65, z + rng:NextNumber(-w / 2, w / 2)) * CFrame.Angles(rng:NextNumber(0, 1), rng:NextNumber(0, 3), rng:NextNumber(0, 1)), ({ C(120, 112, 104), C(132, 82, 64), C(96, 92, 88) })[rng:NextInteger(1, 3)], M.Slate, nil, m) end
  if rng:NextNumber() < 0.4 then wb("FallenPlank", V(0.2, 0.4, rng:NextNumber(2.5, 4)), at(xf + out * 0.6, 1.4, z + rng:NextNumber(-w / 3, w / 3)) * CFrame.Angles(rad(rng:NextNumber(40, 65)), 0, 0), woodC:Lerp(GRIME, 0.3), M.WoodPlanks, nil, m) end
  -- litter in the gutter
  for i = 1, rng:NextInteger(1, 3) do wb("Litter", V(rng:NextNumber(0.3, 0.7), 0.06, rng:NextNumber(0.3, 0.6)), at(xf + out * rng:NextNumber(1.6, 2.4), 0.55, z + rng:NextNumber(-w / 2, w / 2)) * CFrame.Angles(0, rng:NextNumber(0, 3), 0), ({ C(200, 190, 170), C(120, 100, 80), C(90, 110, 90) })[rng:NextInteger(1, 3)], M.Fabric, nil, m) end
end

---------------------------------------------------------------- houses
-- house(x0 = street-side face x, z centre, width along z, depth, height, side = -1 west row / +1 east row)
local function house(name, xf, z, w, d, h, side, col, o)
  o = o or {}
  local m = Instance.new("Model"); m.Name = name; m.Parent = chunk
  local cx = xf + side * d / 2
  if o.burned then col = col:Lerp(CHAR, 0.75); o.roof = false end
  P("Body", V(d, h, w), at(cx, h / 2, z), col, o.burned and M.Slate or M.Plaster, nil, m)
  if o.burned then
    P("BurntTop", V(d - 1, 0.4, w - 1), at(cx, h + 0.1, z), SOOT, M.Slate, nil, m)
    for k = 1, 4 do P("CharredBeam", V(0.45, rng:NextNumber(3, 6), 0.45), at(cx + rng:NextNumber(-d / 3, d / 3), h + 1.5, z + rng:NextNumber(-w / 3, w / 3)) * CFrame.Angles(rng:NextNumber(-0.6, 0.6), 0, rng:NextNumber(-0.6, 0.6)), SOOT, M.Wood, nil, m) end
    for k = 1, 8 do P("Ash", V(rng:NextNumber(0.5, 1.2), 0.3, rng:NextNumber(0.5, 1.2)), at(xf - side * rng:NextNumber(0.6, 2), 0.6, z + rng:NextNumber(-w / 2, w / 2)) * CFrame.Angles(0, rng:NextNumber(0, 3), 0), ({ SOOT, CHAR, C(70, 60, 54) })[rng:NextInteger(1, 3)], M.Slate, nil, m) end
  end
  P("Base", V(d + 0.3, 1.2, w + 0.3), at(cx, 0.6, z), stoneDark, M.Slate, nil, m)
  P("Cornice", V(d + 0.6, 0.6, w + 0.6), at(cx, h + 0.3, z), woodD, M.Wood, nil, m)
  local fx = xf - side * 0.1
  -- door
  local dz = z + (o.doorOff or -w * 0.22)
  P("Door", V(0.3, 6.4, 3.2), at(fx - side * 0.05, 3.2, dz), woodD, M.Wood, nil, m)
  P("DoorFrame", V(0.4, 7, 4), at(fx, 3.5, dz), woodC, M.Wood, nil, m).CanQuery = true
  P("Step", V(1.4, 0.4, 4), at(xf - side * 0.6, 0.6, dz), stone, M.Slate, nil, m)
  -- door lantern (the small warm lights near the actors)
  if not o.dark and not o.burned and rng:NextNumber() < 0.75 then
    local lx = xf - side * 0.6
    P("Bracket", V(0.9, 0.15, 0.15), at(xf - side * 0.4, 7.6, dz + 2.4), woodD, M.Metal, nil, m)
    local box = P("LanternBox", V(0.6, 0.9, 0.6), at(lx, 7.1, dz + 2.4), C(40, 38, 36), M.Metal, nil, m)
    local bulb = P("LanternGlass", V(0.42, 0.6, 0.42), at(lx, 7.1, dz + 2.4), BULB, M.Neon, nil, m)
    bulb.CanQuery = false; if not o.simple then lamp(bulb, WARM, 1.1, 8) elseif rng:NextNumber() < 0.25 then light(bulb, WARM, 0.9, 8) end
  end
  -- windows: two floors
  for _, wy in { 4.2, h - 4.6 } do
    for _, wz in { z + w * 0.18, z + w * 0.38 } do
      if math.abs(wz - dz) > 2.6 and wy < h - 2 then
        local ws = rng:NextNumber()
        local boarded = o.dark or (not o.burned and ws < 0.18)
        local smashed = o.burned or (not boarded and ws < 0.33)
        local lit = not boarded and not smashed and ws > 0.6
        local pane = P("Window", V(0.2, 2.6, 2.0), at(fx - side * 0.12, wy, wz), lit and WIN or (o.burned and SOOT or C(30, 34, 38)), lit and M.Neon or M.SmoothPlastic, nil, m)
        pane.CanQuery = false
        if smashed then -- glass shards left in the corners
          for _, c in { { 1, 1 }, { -1, 1 }, { 1, -1 } } do
            local sh = P("Shard", V(0.08, rng:NextNumber(0.5, 1), rng:NextNumber(0.4, 0.8)), at(fx - side * 0.2, wy + c[2] * 0.9, wz + c[1] * 0.7) * CFrame.Angles(rad(rng:NextNumber(-40, 40)), 0, 0), C(150, 170, 176), M.Glass, nil, m)
            sh.Transparency = 0.4; sh.CanQuery = false
          end
          if o.burned then P("SootPlume", V(0.08, 3, 2.6), at(fx - side * 0.16, wy + 2.6, wz), SOOT, M.Slate, nil, m).CanQuery = false end
        end
        if boarded and not o.dark then
          for _, a in { 35, -35, 0 } do P("Board", V(0.2, 0.45, 3), at(fx - side * 0.25, wy + (a == 0 and 0.6 or 0), wz) * CFrame.Angles(rad(a), 0, 0), C(rng:NextInteger(100, 130), 88, 64), M.WoodPlanks, nil, m).CanQuery = false end
        end
        P("WinFrame", V(0.3, 3.0, 2.4), at(fx + side * 0.1, wy, wz), woodD, M.Wood, nil, m)
        if not o.dark and not o.burned and not boarded then
          local sc = SHUT[rng:NextInteger(1, #SHUT)]
          for _, k in { -1, 1 } do
            -- the two windows sit 0.2w apart: on narrow houses a shutter between them would cover the other window
            local first = wz < z + w * 0.28
            if w * 0.2 < 4.6 and ((first and k == 1) or (not first and k == -1)) then continue end
            if rng:NextNumber() < 0.2 then continue end -- shutter gone
            local broken = rng:NextNumber() < 0.35
            local sh = P("Shutter", V(0.12, 2.8, 1.05), at(fx - side * 0.3, wy - (broken and 0.35 or 0), wz + k * 1.75) * CFrame.Angles(broken and rad(12) or 0, k * side * rad(6), 0), sc, M.WoodPlanks, nil, m); sh.CanQuery = false
            P("ShutterSlat", V(0.13, 0.12, 0.9), sh.CFrame * CF(0, 0.5, 0), sc:Lerp(C(0, 0, 0), 0.25), M.Wood, nil, m).CanQuery = false
            P("ShutterSlat", V(0.13, 0.12, 0.9), sh.CFrame * CF(0, -0.5, 0), sc:Lerp(C(0, 0, 0), 0.25), M.Wood, nil, m).CanQuery = false
          end
        end
        P("Sill", V(0.7, 0.25, 2.6), at(fx - side * 0.3, wy - 1.55, wz), woodC, M.Wood, nil, m)
        if o.dark then
          P("Board", V(0.2, 0.5, 3.2), at(fx - side * 0.25, wy, wz) * CFrame.Angles(rad(35), 0, 0), C(120, 96, 70), M.WoodPlanks, nil, m)
          P("Board", V(0.2, 0.5, 3.2), at(fx - side * 0.25, wy, wz) * CFrame.Angles(rad(-35), 0, 0), C(112, 90, 66), M.WoodPlanks, nil, m)
        elseif not o.burned and rng:NextNumber() < 0.18 then
          P("FlowerBox", V(0.8, 0.6, 2.2), at(fx - side * 0.45, wy - 1.95, wz), C(96, 70, 50), M.Wood, nil, m)
          for k = -1, 1 do P("Flower", V(0.4, 0.4, 0.4), at(fx - side * 0.45, wy - 1.45, wz + k * 0.7), ({ C(176, 92, 84), C(196, 170, 96), C(120, 150, 110) })[k + 2]:Lerp(C(110, 90, 60), 0.6), M.Fabric, Enum.PartType.Ball, m) end
        end
      end
    end
  end
  dress(m, xf, z, w, h, side, dz, o) -- every street, side streets too (bare side streets read as the rejected first draft)
  if o.roof then
    local a = rad(32); local half = d / 2 + 0.6
    local sl = half / math.cos(a)
    for _, s in { -1, 1 } do
      local rc = ROOFS[rng:NextInteger(1, #ROOFS)]
      local sag = (rng:NextNumber() < 0.25) and rad(rng:NextNumber(3, 7)) or 0
      local rf = P("Roof", V(sl, 0.7, w + 1.2), at(cx + s * half / 2, h + 0.6 + math.tan(a) * half / 2, z) * CFrame.Angles(0, 0, -s * (a - sag)) * CFrame.Angles(rng:NextNumber(-0.03, 0.03), 0, 0), rc[1], rc[2], nil, m)
      if rng:NextNumber() < 0.35 then -- a hole: dark gap and snapped rafters sticking up
        local hz = rng:NextNumber(-w / 4, w / 4)
        P("RoofHole", V(rng:NextNumber(1.4, 2.4), 0.75, rng:NextNumber(1.6, 3)), rf.CFrame * CF(0, 0.05, hz), SOOT, M.Slate, nil, m)
        for k = -1, 1, 2 do P("Rafter", V(0.25, 0.25, 2.2), rf.CFrame * CF(k * 0.5, 0.5, hz) * CFrame.Angles(rad(rng:NextNumber(15, 40)), 0, 0), woodD, M.Wood, nil, m) end
      end
      -- patched and mended: the poor fix their roofs with whatever they have
      if rng:NextNumber() < 0.45 then P("Patch", V(rng:NextNumber(1.5, 3), 0.2, rng:NextNumber(1.5, 3.5)), rf.CFrame * CFrame.new(rng:NextNumber(-1.5, 1.5), 0.4, rng:NextNumber(-w / 3, w / 3)), ({ C(110, 92, 70), C(90, 90, 92), C(126, 104, 74) })[rng:NextInteger(1, 3)], ({ M.WoodPlanks, M.CorrodedMetal, M.Wood })[rng:NextInteger(1, 3)], nil, m) end
    end
    P("Chimney", V(1.6, 4, 1.6), at(cx + d * 0.2, h + 3.4, z + w * 0.25) * CFrame.Angles(rng:NextNumber(-0.06, 0.06), 0, rng:NextNumber(-0.06, 0.06)), C(110, 100, 94), M.Brick, nil, m)
    if rng:NextNumber() < 0.7 then P("ChimneyPot", V(0.7, 0.8, 0.7), at(cx + d * 0.2, h + 5.8, z + w * 0.25), C(96, 70, 56), M.Brick, nil, m) end
  elseif not o.dark and not o.burned then
    -- flat roofs are where the poor live too: water barrels, crates, washing, pots, a tarp lean-to
    local ry = h + 0.6
    if rng:NextNumber() < 0.7 then cylY("RoofBarrel", 1.8, 2.4, at(cx + rng:NextNumber(-d / 3, d / 3), ry + 1.2, z + rng:NextNumber(-w / 3, w / 3)), C(92, 64, 44), M.Wood, m) end
    if rng:NextNumber() < 0.6 then P("RoofCrate", V(1.6, 1.4, 1.6), at(cx + rng:NextNumber(-d / 3, d / 3), ry + 0.7, z + rng:NextNumber(-w / 3, w / 3)) * CFrame.Angles(0, rng:NextNumber(0, 1.5), 0), C(140, 108, 72), M.WoodPlanks, nil, m) end
    if rng:NextNumber() < 0.55 then
      local lz0, lz1 = z - w * 0.4, z + w * 0.4
      P("WashLine", V(0.08, 0.08, lz1 - lz0), at(cx, ry + 2.6, z), C(40, 36, 30), M.SmoothPlastic, nil, m).CanQuery = false
      for k = 1, rng:NextInteger(3, 6) do P("Washing", V(0.1, rng:NextNumber(1, 1.8), rng:NextNumber(0.8, 1.6)), at(cx, ry + 1.9, lz0 + (lz1 - lz0) * k / 7), CLOTH[rng:NextInteger(1, #CLOTH)], M.Fabric, nil, m).CanQuery = false end
      for _, lz in { lz0, lz1 } do P("WashPole", V(0.2, 3, 0.2), at(cx, ry + 1.5, lz), woodD, M.Wood, nil, m) end
    end
    if rng:NextNumber() < 0.35 then
      local tx = cx + side * (d / 2 - 2.2)
      P("TarpPost", V(0.2, 2.6, 0.2), at(tx, ry + 1.3, z - 1.4), woodD, M.Wood, nil, m); P("TarpPost", V(0.2, 2.6, 0.2), at(tx, ry + 1.3, z + 1.4), woodD, M.Wood, nil, m)
      P("Tarp", V(3.4, 0.1, 3.4), at(tx - side * 1.4, ry + 2.2, z) * CFrame.Angles(0, 0, side * rad(18)), CLOTH[rng:NextInteger(1, #CLOTH)], M.Fabric, nil, m)
    end
    if rng:NextNumber() < 0.5 then for k = 1, 3 do P("Pot", V(0.7, 0.6, 0.7), at(cx + side * (d / 2 - 0.8), ry + 0.3, z - w * 0.3 + k * 1.1), C(150, 84, 60), M.Brick, nil, m); P("Plant", V(0.8, 0.8, 0.8), at(cx + side * (d / 2 - 0.8), ry + 0.9, z - w * 0.3 + k * 1.1), C(70, 110, 64), M.LeafyGrass, Enum.PartType.Ball, m) end end
  end
  if o.sign then
    local s = P("Sign", V(0.3, 1.8, w * 0.6), at(fx - side * 0.25, h - 1.6, z + w * 0.1), o.signCol or C(64, 50, 38), M.Wood, nil, m)
    text(s, side < 0 and Enum.NormalId.Right or Enum.NormalId.Left, o.sign, C(240, 220, 180), 40)
  end
  return m
end

-- cross streets (along X) clear of the shop signs (z -70, -46, 40) and the river (z 70)
local CROSS = { -165, -112, 112, 165 }
local function onCross(zc, w) for _, cz in CROSS do if math.abs(zc - cz) < w / 2 + 5.8 then return true end end return false end
newChunk("Roads")
for _, cz in CROSS do
  P("CrossStreet", V(420, 0.38, 11), at(0, 0.19, cz), C(92, 90, 86), M.Cobblestone)
  for x = -190, 190, 24 do local g = P("CrossLamp", V(0.5, 0.7, 0.5), at(x, 7, cz + 5.2), BULB, M.Neon); g.CanQuery = false
    P("CrossLampPost", V(0.3, 7, 0.3), at(x, 3.5, cz + 5.6), C(40, 36, 30), M.CorrodedMetal); if rng:NextNumber() < 0.6 then light(g, WARM, 1.0, 13) end end
end
for _, s in { -1, 1 } do
  P("BackLane", V(6, 0.36, 420), at(s * 50, 0.18, 0), C(86, 84, 80), M.Cobblestone)
  P("OuterRoad", V(16, 0.36, 420), at(s * 74.5, 0.18, 0), C(92, 90, 86), M.Cobblestone)
end
flush()
newChunk("Houses")
local plots = {}
for side = -1, 1, 2 do
  local z = -196
  while z < 196 do
    local w = rng:NextInteger(12, 16)
    local zc = z + w / 2
    if (math.abs(zc) > 26 + w / 2) and not onCross(zc, w) then
      plots[#plots + 1] = { side = side, z = zc, w = w }
    end
    z += w + 0.6
  end
end
local n = 0
for i, p in plots do
  local h = rng:NextInteger(13, 19)
  local o = {}
  if p.side < 0 and math.abs(p.z - 40) < 7 then o.sign = "BAKERY"; o.bakery = true end
  if not o.bakery and math.abs(p.z) > 34 and rng:NextNumber() < 0.13 then o.burned = true end
  if p.side > 0 and math.abs(p.z + 46) < 7 then o.sign = "LAMP OIL" end
  if p.side < 0 and math.abs(p.z + 70) < 7 then o.sign = "MENDING" end
  local hm = house(o.bakery and "Bakery" or ("House" .. i), p.side * 12.8, p.z, p.w, 16, h, p.side, PLASTER[rng:NextInteger(1, #PLASTER)], o)
  n += 1; if n % 12 == 0 then flush(); newChunk("Houses") end
end
-- back rows: houses facing outward (seen lit from outside the town in the big wides) and a row facing the alleys
for side = -1, 1, 2 do
  local z = -150
  while z < 150 do
    local w = rng:NextInteger(12, 17)
    if not onCross(z + w / 2, w) then house("Back", side * 47, z + w / 2, w, 14, rng:NextInteger(12, 20), -side, PLASTER[rng:NextInteger(1, #PLASTER)]) end
    if math.abs(z) > 30 and not onCross(z + w / 2, w) then house("Alley", side * 66, z + w / 2, w, 13, rng:NextInteger(11, 17), -side, PLASTER[rng:NextInteger(1, #PLASTER)]) end
    z += w + 1.2
    n += 1; if n % 10 == 0 then flush(); newChunk("Houses") end
  end
end
-- the sprawl outside the deck: more Lower Town streets east and west, pitched roofs (only out from under the deck)
for _, s in { -1, 1 } do
  for k = 0, 2 do
    local sx = s * (104 + k * 42)
    P("SideStreet", V(18, 0.36, 400), at(sx, 0.18, 0), C(92, 90, 86), M.Cobblestone)
    local z = -180
    while z < 180 do
      local w = rng:NextInteger(11, 16)
      if not onCross(z + w / 2, w) and rng:NextNumber() > 0.04 then for _, f in { -1, 1 } do -- now and then an empty plot: a gap to see through
        house("Sprawl", sx + f * 9.5, z + w / 2, w, 12, rng:NextInteger(9, 14), f, PLASTER[rng:NextInteger(1, #PLASTER)], { roof = true, simple = true, burned = rng:NextNumber() < 0.07 })
      end end
      if rng:NextNumber() < 0.45 then
        local ly = rng:NextNumber(7.5, 9)
        P("StreetLine", V(19, 0.08, 0.08), at(sx, ly, z + w / 2), C(40, 36, 30), M.SmoothPlastic).CanQuery = false
        for k = 1, rng:NextInteger(4, 8) do P("Washing", V(rng:NextNumber(0.8, 1.6), rng:NextNumber(1, 1.8), 0.1), at(sx - 8 + k * 1.9, ly - 0.7, z + w / 2), CLOTH[rng:NextInteger(1, #CLOTH)], M.Fabric).CanQuery = false end
      end
      if rng:NextNumber() < 0.6 then
        local lx = sx + (rng:NextNumber() < 0.5 and 8 or -8)
        P("SprawlBracket", V(0.9, 0.15, 0.15), at(lx + (lx > sx and 0.45 or -0.45), 7.6, z), C(40, 36, 30), M.Metal)
        local g = P("SprawlLamp", V(0.5, 0.7, 0.5), at(lx, 7, z), BULB, M.Neon); g.CanQuery = false; light(g, WARM, 1.0, 13)
      end
      z += w + 1
      n += 1; if n % 8 == 0 then flush(); newChunk("Houses") end
    end
  end
end
-- outside the town: grass, crop fields with fences, scattered trees (the aerial must not end on a flat plane)
-- terrain voxels are 4 studs: a block filled to y 0 shows its surface at y 2 (through the streets). Fill to y -2: surface at 0.
workspace.Terrain:FillBlock(CFrame.new(O + V(0, 2, 0)), V(1100, 12, 1100), Enum.Material.Air)
workspace.Terrain:FillBlock(CFrame.new(O + V(0, -6, 0)), V(1100, 8, 1100), Enum.Material.Grass)
workspace.Terrain:FillBlock(CFrame.new(O + V(0, -6, 0)), V(424, 8, 424), Enum.Material.Ground) -- no grass blades through the streets
flush(); newChunk("Fields")
for i = 1, 14 do
  local fx, fz = rng:NextInteger(-300, 300), rng:NextInteger(-300, 300)
  if math.abs(fx) > 225 or math.abs(fz) > 225 then
    local fw, fd = rng:NextInteger(30, 60), rng:NextInteger(30, 60)
    for r = 0, math.floor(fd / 3) - 1 do P("CropRow", V(fw, 0.6, 1.6), at(fx, 0.1, fz - fd / 2 + r * 3), ({ C(96, 118, 60), C(140, 124, 70), C(84, 104, 56) })[i % 3 + 1], M.LeafyGrass) end
    for _, s in { -1, 1 } do P("Fence", V(fw, 1.4, 0.2), at(fx, 0.7, fz + s * fd / 2), C(110, 86, 60), M.Wood); P("Fence", V(0.2, 1.4, fd), at(fx + s * fw / 2, 0.7, fz), C(110, 86, 60), M.Wood) end
  end
end
flush(); newChunk("Outskirts")
for i = 1, 70 do
  local a, r = rng:NextNumber(0, 2 * math.pi), rng:NextNumber(205, 270)
  local x, z = math.cos(a) * r, math.sin(a) * r
  if math.abs(x) > 196 or math.abs(z) > 200 then
    local w, h = rng:NextInteger(8, 12), rng:NextInteger(7, 10)
    local side = (x > 0) and -1 or 1
    house("Cottage", x, z, w, 9, h, side, PLASTER[rng:NextInteger(1, #PLASTER)], { roof = true, simple = true })
    for _, s in { -1, 1 } do P("YardFence", V(0.2, 1.2, 14), at(x - side * 6, 0.6, z + s * 0), C(110, 86, 60), M.Wood) end
    P("Yard", V(10, 0.15, 14), at(x - side * 5, 0.08, z), C(70, 64, 50), M.Ground)
    if rng:NextNumber() < 0.5 then P("Shed", V(3, 3, 3), at(x - side * 8, 1.5, z + 4), C(104, 84, 64), M.WoodPlanks) end
    n += 1; if n % 8 == 0 then flush(); newChunk("Outskirts") end
  end
end
flush(); newChunk("Trees")
for i = 1, 120 do
  local a, r = rng:NextNumber(0, 2 * math.pi), rng:NextNumber(220, 380)
  local tx, tz = math.cos(a) * r, math.sin(a) * r
  local s = rng:NextNumber(1.2, 2.2)
  cylY("Trunk", 1.2 * s, 5 * s, at(tx, 2.5 * s, tz), C(80, 60, 44), M.Wood)
  P("Leaves", V(6, 6, 6) * s, at(tx, 6.5 * s, tz), Color3.fromHSV(0.3 + rng:NextNumber(-0.03, 0.03), 0.45, 0.28), M.LeafyGrass, Enum.PartType.Ball)
end
flush(); newChunk("Sky")
newChunk("Damp")
for i = 1, 260 do
  local x, z = rng:NextNumber(-78, 78), rng:NextNumber(-98, 98)
  if not (math.abs(x) < 7 and math.abs(z) < 7) then
    local len = rng:NextNumber(0.8, 3)
    wb("Moss", V(0.25, len, 0.25), at(x, 28 - len / 2, z), C(52, 78, 50), M.Grass)
  end
end
for z = -190, 190, 7 do
  if rng:NextNumber() < 0.5 and math.abs(z) > 26 then
    local pw = rng:NextNumber(1.5, 4)
    local pd = P("Puddle", V(pw, 0.05, pw * rng:NextNumber(0.5, 1)), at(rng:NextNumber(-8, 8), 0.43, z) * CFrame.Angles(0, rng:NextNumber(0, 3), 0), C(84, 92, 96), M.SmoothPlastic); pd.Reflectance = 0.35; pd.Transparency = 0.35; pd.CanQuery = false
  end
end
for i = 1, 90 do
  local x, z = rng:NextNumber(-9, 9), rng:NextNumber(-195, 195)
  if math.abs(z) > 24 then
    local r = rng:NextNumber()
    if r < 0.35 then local ph = P("Pothole", V(rng:NextNumber(1, 2.4), 0.06, rng:NextNumber(0.8, 2)), at(x, 0.42, z) * CFrame.Angles(0, rng:NextNumber(0, 3), 0), C(46, 44, 42), M.Ground); ph.CanQuery = false
    elseif r < 0.7 then for k = 1, 3 do wb("Weed", V(0.3, rng:NextNumber(0.3, 0.7), 0.3), at(x + rng:NextNumber(-0.4, 0.4), 0.55, z + rng:NextNumber(-0.4, 0.4)), C(70, 96, 50), M.Grass, Enum.PartType.Ball) end
    else for k = 1, 3 do wb("LooseCobble", V(0.6, 0.3, 0.5), at(x + rng:NextNumber(-0.6, 0.6), 0.5, z + rng:NextNumber(-0.6, 0.6)) * CFrame.Angles(rng:NextNumber(0, 0.5), rng:NextNumber(0, 3), 0), C(96, 94, 90), M.Cobblestone) end end
  end
end
for z = -186, 186, 9 do
  if rng:NextNumber() < 0.55 and math.abs(z) > 28 then
    local ly = rng:NextNumber(9, 11)
    wb("StreetLine", V(25.6, 0.08, 0.08), at(0, ly, z), C(40, 36, 30), M.SmoothPlastic)
    for k = 1, rng:NextInteger(4, 9) do
      local cx, c = -11 + k * 2.4, CLOTH[rng:NextInteger(1, #CLOTH)]
      local kind = rng:NextNumber()
      if kind < 0.45 then -- shirt
        wb("Shirt", V(0.9, 1.1, 0.08), at(cx, ly - 0.6, z), c, M.Fabric); for _, s in { -1, 1 } do wb("Sleeve", V(0.45, 0.35, 0.08), at(cx + s * 0.6, ly - 0.25, z) * CFrame.Angles(0, 0, s * rad(-25)), c, M.Fabric) end
      elseif kind < 0.75 then -- trousers
        for _, s in { -1, 1 } do wb("TrouserLeg", V(0.35, 1.3, 0.08), at(cx + s * 0.22, ly - 0.7, z), c:Lerp(C(40, 40, 50), 0.3), M.Fabric) end
        wb("Waist", V(0.85, 0.2, 0.08), at(cx, ly - 0.1, z), c:Lerp(C(40, 40, 50), 0.3), M.Fabric)
      else wb("Sheet", V(1.4, 1.6, 0.06), at(cx, ly - 0.8, z), C(220, 214, 196), M.Fabric) end
      wb("Peg", V(0.1, 0.2, 0.1), at(cx, ly, z), woodC, M.Wood)
    end
  end
end
flush(); newChunk("Sky")
-- far hills and the moon
for i = 0, 11 do
  local a = i / 12 * 2 * math.pi
  workspace.Terrain:FillBall(O + V(math.cos(a) * 440, -60, math.sin(a) * 440), rng:NextInteger(110, 150), Enum.Material.Grass)
end
local moon = P("Moon", V(46, 46, 46), at(-260, 260, -520), C(220, 230, 255), M.Neon, Enum.PartType.Ball); moon.CanQuery = false; moon.CastShadow = false
-- around the square: boarded shops, set back (nobody lives on the old square)
for side = -1, 1, 2 do
  for _, z in { -14, 0, 14 } do house("Boarded", side * 24, z, 13.4, 14, 16, side, PLASTER[rng:NextInteger(1, #PLASTER)], { dark = true, doorOff = 0 }) end
end
flush()

---------------------------------------------------------------- deck above: underside, beams, pipes, the Gap
newChunk("Deck")
local DB, DT = 28, 31
local function slab(x0, x1, z0, z1) P("DeckSlab", V(x1 - x0, DT - DB, z1 - z0), at((x0 + x1) / 2, (DB + DT) / 2, (z0 + z1) / 2), C(58, 62, 66), M.Concrete) end
slab(-80, 80, -100, -5); slab(-80, 80, 5, 100); slab(-80, -5, -5, 5); slab(5, 80, -5, 5)
for z = -96, 96, 9 do if math.abs(z) > 7 then P("BeamX", V(160, 1.6, 1.2), at(0, DB - 0.8, z), woodD, M.Wood) end end
for x = -72, 72, 18 do P("BeamZ", V(1.4, 2.0, 200), at(x, DB - 1.4, 0), C(70, 52, 38), M.Wood) end
for _, x in { -14, 15.5, 31 } do cylY("Pipe", 1.1, 200, at(x, DB - 2.6, 0) * CFrame.Angles(rad(90), 0, 0), C(80, 86, 84), M.Metal) end
-- Gap frame and the drop of light
for _, s in { { V(12, 1.2, 1), at(0, DB - 0.6, -5.5) }, { V(12, 1.2, 1), at(0, DB - 0.6, 5.5) }, { V(1, 1.2, 10), at(-5.5, DB - 0.6, 0) }, { V(1, 1.2, 10), at(5.5, DB - 0.6, 0) } } do
  P("GapFrame", s[1], s[2], C(150, 116, 60), M.Metal)
end
local shaft = cylY("LightShaft", 9, DB, at(0, DB / 2, 0), C(255, 214, 150), M.Neon)
shaft.Transparency = 0.94; shaft.CanQuery = false; shaft.CastShadow = false
local spot = P("GapSpot", V(1, 1, 1), at(0, DB + 1, 0), C(0, 0, 0)); spot.Transparency = 1; spot.CanQuery = false
local sl = Instance.new("SpotLight"); sl.Face = Enum.NormalId.Bottom; sl.Angle = 50; sl.Brightness = 4; sl.Range = 45; sl.Color = C(255, 210, 140); sl.Shadows = true; sl.Parent = spot
flush()

-- lanterns hung from the underside beams: the dark deck reads as a ceiling full of small warm lights
for x = -63, 63, 18 do
  for z = -90, 90, 18 do
    if not (math.abs(x) < 8 and math.abs(z) < 8) then
      P("HangCord", V(0.08, 3, 0.08), at(x, DB - 2.5, z), C(30, 30, 30)).CanQuery = false
      local g = P("HangLantern", V(0.6, 0.8, 0.6), at(x, DB - 4.3, z), BULB, M.Neon); g.CanQuery = false; g.CastShadow = false
      if (x + z) % 36 == 0 then light(g, WARM, 0.6, 14) end
    end
  end
end
flush(); newChunk("Stilts")
---------------------------------------------------------------- stilts (giant stone columns) with braces
newChunk("Stilts")
local function stilt(x, z, s)
  s = s or 4
  P("Stilt", V(s, DB, s), at(x, DB / 2, z), stone, M.Slate)
  P("StiltFoot", V(s + 1.4, 2, s + 1.4), at(x, 1, z), stoneDark, M.Slate)
  P("StiltCap", V(s + 1.2, 1.4, s + 1.2), at(x, DB - 0.7, z), stoneDark, M.Slate)
  for _, a in { 0, 90, 180, 270 } do
    local dir = CFrame.Angles(0, rad(a), 0)
    P("Brace", V(0.9, 0.9, 7), at(x, DB - 3.2, z) * dir * CF(0, 0, -s / 2 - 2.2) * CFrame.Angles(rad(-40), 0, 0), woodD, M.Wood)
  end
end
for z = -90, 90, 30 do if math.abs(z) > 20 then stilt(-17, z); stilt(17, z) end end
for _, x in { -24, 24 } do for _, z in { -22, 22 } do stilt(x, z, 5) end end
for z = -84, 84, 42 do stilt(-44, z, 5); stilt(44, z, 5); stilt(-72, z, 5); stilt(72, z, 5) end
flush()

---------------------------------------------------------------- street lamps and string lights (the small lights)
newChunk("Lights")
local function streetLamp(x, z)
  local bent = rng:NextNumber() < 0.2 and CFrame.Angles(rad(rng:NextNumber(-9, 9)), 0, rad(rng:NextNumber(-9, 9))) or CFrame.identity
  local base = at(x, 0, z) * bent
  P("LampPost", V(0.45, 9, 0.45), base * CF(0, 4.5, 0), C(36, 38, 40), M.CorrodedMetal)
  P("LampArm", V(0.3, 0.3, 1.6), base * CF(0, 9, 0), C(36, 38, 40), M.CorrodedMetal)
  P("LampHood", V(1.2, 0.4, 1.2), base * CF(0, 9.2, 0), C(36, 38, 40), M.CorrodedMetal)
  local dead = rng:NextNumber() < 0.3
  local g = P("LampGlass", V(0.8, 1.0, 0.8), base * CF(0, 8.5, 0), dead and C(40, 40, 38) or BULB, dead and M.Glass or M.Neon); g.CanQuery = false
  if not dead then lamp(g, WARM, 1.3, 11) end
end
for z = -186, 186, 24 do if math.abs(z) > 24 then streetLamp(-10.0, z); streetLamp(10.0, z + 12) end end
for _, s in { { -16, -16 }, { 16, 16 }, { -16, 16 }, { 16, -16 } } do streetLamp(s[1], s[2]) end
-- string lights across the street and over the square: a sagging run of neon bulbs, one soft light per run
local function stringRun(a, b, sag, step)
  local len = (b - a).Magnitude; local k = math.max(2, math.floor(len / (step or 1.1)))
  local prev
  for i = 0, k do
    local u = i / k
    local p = a:Lerp(b, u) - V(0, sag * 4 * u * (1 - u), 0)
    if prev then
      local mid = (p + prev) / 2
      local wire = P("Wire", V(0.06, 0.06, (p - prev).Magnitude), CFrame.lookAt(mid, p), C(30, 30, 30)); wire.CanQuery = false; wire.CastShadow = false
    end
    if i > 0 and i < k then
      local col = (i % 5 == 0) and C(255, 170, 120) or BULB
      local dead = rng:NextNumber() < 0.25 and i ~= math.floor(k / 2)
      local bl = P("Bulb", V(0.35, 0.35, 0.35), CF(p - V(0, 0.22, 0)), dead and C(54, 48, 40) or col, dead and M.Glass or M.Neon, Enum.PartType.Ball); bl.CanQuery = false; bl.CastShadow = false
      if i == math.floor(k / 2) then light(bl, WARM, 0.5, 9) end
    end
    prev = p
  end
end
for z = -180, 180, 26 do
  if math.abs(z) > 26 then stringRun(O + V(-12.8, 12.5, z), O + V(12.8, 12.5, z + 6), 1.8, 1.5) end
end
stringRun(O + V(-24, 14, -22), O + V(24, 14, 22), 2.2); stringRun(O + V(-24, 14, 22), O + V(24, 14, -22), 2.2)
stringRun(O + V(-24, 14, -22), O + V(24, 14, -22), 1.6); stringRun(O + V(-24, 14, 22), O + V(24, 14, 22), 1.6)
flush()

---------------------------------------------------------------- square props, the Gap sign, the river and bridge
newChunk("Props")
local function barrel(x, z, s) s = s or 1; cylY("Barrel", 1.8 * s, 2.4 * s, at(x, 1.2 * s + 0.4, z), C(112, 80, 54), M.Wood); cylY("Hoop", 1.86 * s, 0.2, at(x, 1.9 * s + 0.4, z), C(60, 60, 62), M.Metal) end
local function crate(x, z, s, a) s = s or 1; P("Crate", V(2 * s, 2 * s, 2 * s), at(x, s + 0.4, z) * CFrame.Angles(0, rad(a or 0), 0), C(150, 112, 72), M.WoodPlanks) end
barrel(-19, -9); barrel(-19.6, -7, 0.85); crate(-18.5, 9, 1, 12); crate(-18.8, 11, 0.8, -8); crate(19, -12, 1.1, 20); barrel(19, 10)
-- trash fallen through the Gap: peels, bottles, broken things, a heap near the circle's edge
-- (a real heap, not confetti: the rich throw their broken things down the Gap)
local HX, HZ = -2, 3
P("HeapMound", V(7, 1.6, 5.5), at(HX, 0.3, HZ), C(78, 72, 64), M.Ground, Enum.PartType.Ball)
for i = 1, 60 do
  local a, r = rng:NextNumber(0, 2 * math.pi), rng:NextNumber(0, 3.6) ^ 1.1
  local x, z = HX + math.cos(a) * r * 1.2, HZ + math.sin(a) * r
  local y = 0.6 + math.max(0, 1.1 - r * 0.3)
  local k = rng:NextNumber()
  local spin = CFrame.Angles(rng:NextNumber(-0.8, 0.8), rng:NextNumber(0, 6.28), rng:NextNumber(-0.8, 0.8))
  if k < 0.2 then P("BrokenCrate", V(rng:NextNumber(0.6, 1.2), 0.15, rng:NextNumber(0.8, 1.4)), at(x, y, z) * spin, C(124, 96, 66), M.WoodPlanks)
  elseif k < 0.35 then local b = cylY("Bottle", 0.3, 0.8, at(x, y, z) * spin, ({ C(60, 110, 70), C(110, 70, 40), C(170, 190, 196) })[rng:NextInteger(1, 3)], M.Glass); b.Transparency = 0.3
  elseif k < 0.5 then P("Rag", V(rng:NextNumber(0.8, 1.6), 0.08, rng:NextNumber(0.6, 1.2)), at(x, y, z) * spin, ({ C(120, 60, 56), C(70, 80, 100), C(150, 140, 120) })[rng:NextInteger(1, 3)]:Lerp(GRIME, 0.4), M.Fabric)
  elseif k < 0.62 then P("Peel", V(0.4, 0.1, 0.25), at(x, y, z) * spin, C(170, 150, 70):Lerp(C(90, 70, 40), rng:NextNumber(0, 0.6)), M.SmoothPlastic)
  elseif k < 0.72 then P("PlateShard", V(0.5, 0.06, 0.4), at(x, y, z) * spin, C(220, 214, 204), M.Marble) -- rich china, broken
  elseif k < 0.8 then P("ChairLeg", V(0.18, 1.6, 0.18), at(x, y, z) * spin, C(150, 110, 60), M.Wood)
  elseif k < 0.88 then P("GiltScrap", V(0.5, 0.1, 0.3), at(x, y, z) * spin, C(190, 150, 70), M.Foil) -- even the rubbish up there had gold on it
  else P("Sack", V(1.1, 0.9, 0.8), at(x, y, z) * spin, C(130, 116, 90), M.Fabric, Enum.PartType.Ball) end
end
local bin = cylY("Bin", 2, 2.6, at(7.5, 1.7, 6.5), C(70, 84, 86), M.Metal)
local post = P("GapSignPost", V(0.3, 6, 0.3), at(7.6, 3.4, -7.6), C(50, 46, 42), M.Wood)
local gs = P("GapSign", V(4.4, 1.9, 0.2), at(7.6, 6.2, -7.6) * CFrame.Angles(0, rad(30), 0), C(196, 160, 60), M.Wood)
text(gs, Enum.NormalId.Front, "THE GAP\nKEEP CLEAR", C(40, 30, 20), 40)
-- river across the street (canal), stone banks, a little bridge
P("Water", V(420, 0.2, 7), at(0, 0.5, 70), C(54, 96, 104), M.Glass).Transparency = 0.15
for _, z in { 66.2, 73.8 } do P("Bank", V(420, 1.6, 0.8), at(0, -0.2, z), stone, M.Slate) end
P("Bridge", V(14, 0.6, 9), at(0, 0.4, 70), C(120, 92, 66), M.WoodPlanks)
for _, x in { -7, 7 } do P("Rail", V(0.4, 1.4, 9), at(x, 1.4, 70), woodD, M.Wood) end
flush()

root.Parent = town
local cnt, lights = 0, 0
for _, d in root:GetDescendants() do if d:IsA("BasePart") then cnt += 1 elseif d:IsA("Light") then lights += 1 end end
return "Under built: " .. cnt .. " parts, " .. lights .. " lights, " .. #plots .. " houses"
