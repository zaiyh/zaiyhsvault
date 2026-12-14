-- Star Town, UPPER level (star-gap, 2026-12-14): the rich town on the deck over Lower Town (under.luau). Deck top y 31,
-- x -80..80, z -100..100. Mansions each alone in a big garden (script: "nobody lives close to anybody"), flat roof
-- terraces for the star party, gold lamps, hedges, a fountain, the UPPER TOWN gate at the north edge, a railing round
-- the deck edge. The mayor's house stands over the Gap: its bedroom (x -14..14, z -12..12, floor y 31, ceiling 43)
-- has the Gap in the floor (x -5..5, z -5..5) with a gold rail. Rebuilds workspace.StarTown.Upper.
local O = Vector3.new(12000, 0, 0)
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material
local town = workspace:FindFirstChild("StarTown")
local old = town:FindFirstChild("Upper"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "Upper"
local chunk
local function newChunk(name) chunk = Instance.new("Model"); chunk.Name = name end
local function flush() chunk.Parent = root; task.wait() end
local function P(name, size, cf, color, mat, shape, parent)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or chunk; return p
end
local Y = 31
local function at(x, y, z) return CF(O + V(x, Y + y, z)) end
local function light(part, col, b, r, sh) local l = Instance.new("PointLight"); l.Color = col; l.Brightness = b; l.Range = r; l.Shadows = sh or false; l.Parent = part; return l end
local function lamp(part, col, b, r, sh) light(part, col, b, r, sh); return light(part, col, b * 0.25, math.min(22, r * 2)) end
local function text(part, face, s, color, ppu, font)
  local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = ppu or 50
  g.LightInfluence = 0.6; g.Parent = part
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = s
  t.Font = font or Enum.Font.FredokaOne; t.TextScaled = true; t.TextColor3 = color; t.Parent = g; return t
end
local function cylY(name, d, h, cf, color, mat, parent) return P(name, V(h, d, d), cf * CFrame.Angles(0, 0, rad(90)), color, mat, Enum.PartType.Cylinder, parent) end
local GOLD, GOLDL, WIN = C(196, 156, 74), C(255, 210, 130), C(255, 196, 110)
local CREAM, CREAM2, ROOF = C(206, 192, 166), C(190, 178, 160), C(130, 74, 58)
local HEDGE, LAWN = C(46, 86, 52), C(70, 116, 64)
local rng = Random.new(11)

---------------------------------------------------------------- lawn, paths, edge railing
newChunk("Ground")
local function lawn(x0, x1, z0, z1) P("Lawn", V(x1 - x0, 0.3, z1 - z0), at((x0 + x1) / 2, 0.15, (z0 + z1) / 2), LAWN, M.Grass) end
lawn(-80, 80, -100, -12); lawn(-80, 80, 12, 100); lawn(-80, -14, -12, 12); lawn(14, 80, -12, 12)
P("Avenue", V(8, 0.34, 88), at(0, 0.17, -56), C(176, 168, 150), M.Pavement)
P("CrossPath", V(150, 0.34, 5), at(0, 0.17, -40), C(176, 168, 150), M.Pavement)
P("CrossPath", V(150, 0.34, 5), at(0, 0.17, 40), C(176, 168, 150), M.Pavement)
for _, x in { -40, 40 } do P("SidePath", V(5, 0.34, 190), at(x, 0.17, 0), C(176, 168, 150), M.Pavement) end
-- railing round the deck edge (seen from below in every big wide)
local function rail(a, b)
  local len = (b - a).Magnitude; local mid = (a + b) / 2
  P("RailTop", V(0.5, 0.5, len), CFrame.lookAt(mid + V(0, 3, 0), b + V(0, 3, 0)), GOLD, M.Metal)
  P("RailBase", V(0.7, 0.6, len), CFrame.lookAt(mid + V(0, 0.3, 0), b + V(0, 0.3, 0)), C(150, 140, 126), M.Marble)
  for i = 0, math.floor(len / 2.2) do P("Baluster", V(0.3, 2.6, 0.3), CF(a:Lerp(b, i / math.floor(len / 2.2)) + V(0, 1.6, 0)), C(214, 200, 176), M.Marble) end
end
local e = O + V(0, Y, 0)
rail(e + V(-79.5, 0, -99.5), e + V(-5, 0, -99.5)); rail(e + V(5, 0, -99.5), e + V(79.5, 0, -99.5))
rail(e + V(-79.5, 0, 99.5), e + V(79.5, 0, 99.5)); rail(e + V(-79.5, 0, -99.5), e + V(-79.5, 0, 99.5)); rail(e + V(79.5, 0, -99.5), e + V(79.5, 0, 99.5))
flush()

---------------------------------------------------------------- the UPPER TOWN gate and the fountain
newChunk("Gate")
for _, x in { -6, 6 } do P("GatePillar", V(2.4, 14, 2.4), at(x, 7, -96), C(214, 200, 176), M.Marble); P("PillarCap", V(3.2, 1, 3.2), at(x, 14.5, -96), GOLD, M.Metal) end
local arch = P("GateArch", V(15, 3, 1.6), at(0, 13, -96), C(214, 200, 176), M.Marble)
local sign = P("GateSign", V(11, 2, 0.3), at(0, 13, -96.95), C(40, 46, 60), M.SmoothPlastic)
text(sign, Enum.NormalId.Front, "UPPER TOWN", GOLDL, 40, Enum.Font.Fondamento)
local sign2 = P("GateSign2", V(11, 2, 0.3), at(0, 13, -95.05), C(40, 46, 60), M.SmoothPlastic)
text(sign2, Enum.NormalId.Back, "UPPER TOWN", GOLDL, 40, Enum.Font.Fondamento)
for _, x in { -6, 6 } do local g = P("GateLamp", V(1, 1.4, 1), at(x, 16, -96), GOLDL, M.Neon); g.CanQuery = false; lamp(g, C(255, 206, 140), 1.6, 14) end
-- stairs from Lower Town up to the gate (the poor see the gate from below)
for i = 0, 15 do P("Stair", V(10, 1, 2.2), at(0, -1 - i * 1.95, -101.2 - i * 2.2), C(150, 144, 134), M.Slate) end
-- fountain in front of the mayor's house
cylY("Basin", 14, 1.4, at(0, 0.7, -26), C(196, 186, 168), M.Marble); local w = cylY("FountainWater", 12.6, 0.3, at(0, 1.3, -26), C(70, 140, 170), M.Glass); w.Transparency = 0.2
cylY("FountainColumn", 1.6, 5, at(0, 2.5, -26), C(214, 200, 176), M.Marble); cylY("Bowl", 5, 0.8, at(0, 5.2, -26), C(196, 186, 168), M.Marble)
local fl = P("FountainGlow", V(0.6, 0.6, 0.6), at(0, 1.6, -26), GOLDL, M.Neon); fl.Transparency = 0.3; fl.CanQuery = false; lamp(fl, C(150, 200, 255), 1.0, 10)
flush()

---------------------------------------------------------------- gardens: hedges, trees, gold lamps
local function tree(x, z, s)
  cylY("Trunk", 1.0 * s, 5 * s, at(x, 2.5 * s, z), C(96, 70, 50), M.Wood)
  for k = 0, 2 do P("Leaves", V(4.6, 4.2, 4.6) * s * (1 - k * 0.18), at(x + rng:NextNumber(-0.6, 0.6), (5.2 + k * 2.2) * s, z + rng:NextNumber(-0.6, 0.6)), Color3.fromHSV(0.30 + rng:NextNumber(-0.02, 0.03), 0.5, 0.36 + k * 0.05), M.LeafyGrass, Enum.PartType.Ball) end
end
local function goldLamp(x, z)
  P("GLPost", V(0.5, 7, 0.5), at(x, 3.5, z), C(40, 36, 30), M.Metal)
  local g = P("GLGlass", V(0.9, 1.2, 0.9), at(x, 7.4, z), GOLDL, M.Neon); g.CanQuery = false
  P("GLCap", V(1.3, 0.4, 1.3), at(x, 8.2, z), GOLD, M.Metal)
  lamp(g, C(255, 206, 140), 1.3, 12)
end
local function hedgeBox(cx, cz, w, d)
  newChunk("Garden")
  for _, s in { { V(w, 2.4, 1.6), at(cx, 1.2, cz - d / 2) }, { V(w, 2.4, 1.6), at(cx, 1.2, cz + d / 2) }, { V(1.6, 2.4, d), at(cx - w / 2, 1.2, cz) }, { V(1.6, 2.4, d), at(cx + w / 2, 1.2, cz) } } do
    P("Hedge", s[1], s[2], HEDGE, M.LeafyGrass)
  end
  flush()
end

---------------------------------------------------------------- mansions
local function mansion(name, cx, cz, w, d, h, col, face)
  newChunk(name)
  local m = chunk
  P("Plinth", V(w + 1, 1.2, d + 1), at(cx, 0.6, cz), C(150, 144, 134), M.Slate)
  P("Body", V(w, h, d), at(cx, h / 2 + 1, cz), col, M.Plaster)
  P("Band", V(w + 0.4, 0.6, d + 0.4), at(cx, h / 2 + 1, cz), C(170, 160, 142), M.Marble)
  P("Parapet", V(w + 0.6, 1.4, d + 0.6), at(cx, h + 1.7, cz), C(170, 160, 142), M.Marble)
  P("RoofDeck", V(w - 1, 0.3, d - 1), at(cx, h + 1.3, cz), C(150, 120, 90), M.WoodPlanks)
  -- windows on all four sides, two floors, warm and gold-framed
  for _, f in { { V(0, 0, -1), w }, { V(0, 0, 1), w }, { V(-1, 0, 0), d }, { V(1, 0, 0), d } } do
    local n, len = f[1], f[2]
    local k = math.floor(len / 5)
    for i = 1, k - 1 do
      local off = -len / 2 + i * len / k
      for _, wy in { 3.6, h / 2 + 3.4 } do
        local pos = O + V(cx, Y + wy + 1, cz) + n * ((n.X ~= 0 and w or d) / 2 + 0.05) + (n.X ~= 0 and V(0, 0, off) or V(off, 0, 0))
        local sz = n.X ~= 0 and V(0.2, 3.2, 1.8) or V(1.8, 3.2, 0.2)
        local pane = P("Window", sz, CF(pos), (rng:NextNumber() < 0.15) and C(40, 44, 56) or WIN, M.Neon); pane.CanQuery = false
        P("WinFrame", sz + (n.X ~= 0 and V(0.1, 0.5, 0.5) or V(0.5, 0.5, 0.1)), CF(pos - n * 0.05), GOLD, M.Metal)
      end
    end
  end
  -- penthouse with a pitched clay roof on the back half (the front half stays a party terrace)
  local pd = d * 0.45; local pz = cz - face * (d / 2 - pd / 2)
  P("Penthouse", V(w - 2, 7, pd), at(cx, h + 5.5, pz), col, M.Plaster)
  for i = -1, 1 do local g = P("PentWindow", V(1.8, 2.6, 0.2), at(cx + i * (w / 4), h + 5.5, pz + face * (pd / 2 + 0.05)), WIN, M.Neon); g.CanQuery = false end
  local a = rad(30); local half = (w - 2) / 2 + 0.8; local sl = half / math.cos(a)
  for _, s in { -1, 1 } do P("Roof", V(sl, 0.8, pd + 1.4), at(cx + s * half / 2, h + 9 + math.tan(a) * half / 2, pz) * CFrame.Angles(0, 0, -s * a), ROOF, M.ClayRoofTiles) end
  P("Chimney", V(1.6, 5, 1.6), at(cx - w * 0.3, h + 11, pz), C(150, 120, 100), M.Brick)
  -- party string lights over the terrace
  for k = 0, 10 do
    local u = k / 10
    local b = P("TerraceBulb", V(0.35, 0.35, 0.35), at(cx - w / 2 + 1 + u * (w - 2), h + 5.2 - 1.2 * 4 * u * (1 - u), cz + face * (d / 4)), C(255, 168, 84), M.Neon, Enum.PartType.Ball)
    b.CanQuery = false; b.CastShadow = false
  end
  -- door and porch on the face side
  local fz = cz + face * (d / 2 + 0.1)
  P("Door", V(4, 7, 0.3), at(cx, 4.5, fz), C(70, 46, 34), M.Wood)
  for _, x in { -3.2, 3.2 } do P("Column", V(1, 9, 1), at(cx + x, 5.5, fz + face * 2.4), C(214, 200, 176), M.Marble) end
  P("Porch", V(9, 0.6, 3.4), at(cx, 10.3, fz + face * 1.8), C(170, 160, 142), M.Marble)
  for _, x in { -3.2, 3.2 } do local g = P("PorchLamp", V(0.7, 1, 0.7), at(cx + x, 7.4, fz + face * 0.6), GOLDL, M.Neon); g.CanQuery = false; lamp(g, C(255, 206, 140), 1.2, 9) end
  -- roof terrace: lanterns on the parapet (the party up there is lit, warm)
  for _, s in { { -1, -1 }, { 1, -1 }, { -1, 1 }, { 1, 1 } } do local g = P("RoofLantern", V(0.7, 1, 0.7), at(cx + s[1] * (w / 2 - 0.4), h + 3, cz + s[2] * (d / 2 - 0.4)), GOLDL, M.Neon); g.CanQuery = false; lamp(g, C(255, 196, 120), 1.0, 10) end
  flush()
  hedgeBox(cx, cz, w + 18, d + 18)
  newChunk(name .. "Garden")
  for i = 1, 4 do tree(cx + (i % 2 == 0 and 1 or -1) * (w / 2 + 6), cz + (i <= 2 and -1 or 1) * (d / 2 + 5), rng:NextNumber(0.85, 1.15)) end
  goldLamp(cx - 6, cz + face * (d / 2 + 8)); goldLamp(cx + 6, cz + face * (d / 2 + 8))
  flush()
  return m
end
mansion("MansionNW", -56, -66, 22, 18, 20, CREAM, 1)
mansion("MansionNE", 56, -62, 20, 18, 22, CREAM2, 1)
mansion("MansionW", -56, 4, 18, 22, 19, C(200, 186, 170), 1)
mansion("MansionE", 56, 0, 20, 20, 21, CREAM, -1)
mansion("MansionSW", -54, 68, 22, 18, 20, CREAM2, -1)
mansion("MansionSE", 56, 66, 20, 20, 19, C(200, 186, 170), -1)

---------------------------------------------------------------- landmarks: the clock tower, trees along the edge
newChunk("Tower")
P("TowerBody", V(8, 44, 8), at(30, 22, -74), C(206, 192, 166), M.Plaster)
P("TowerBand", V(8.8, 1, 8.8), at(30, 30, -74), GOLD, M.Metal)
for _, s in { { V(0, 0, -1) }, { V(0, 0, 1) }, { V(-1, 0, 0) }, { V(1, 0, 0) } } do
  local n = s[1]
  local face = P("ClockFace", (n.X ~= 0) and V(0.2, 5, 5) or V(5, 5, 0.2), CF(O + V(30, Y + 37, -74) + n * 4.1), C(255, 236, 196), M.Neon, nil); face.CanQuery = false
  local g = Instance.new("SurfaceGui"); g.Face = (n.Z < 0 and Enum.NormalId.Front) or (n.Z > 0 and Enum.NormalId.Back) or (n.X < 0 and Enum.NormalId.Left) or Enum.NormalId.Right
  g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 40; g.LightInfluence = 0; g.Parent = face
  local hh = Instance.new("Frame"); hh.Size = UDim2.fromScale(0.06, 0.32); hh.Position = UDim2.fromScale(0.47, 0.2); hh.BackgroundColor3 = C(40, 30, 20); hh.BorderSizePixel = 0; hh.Parent = g
  local mh = Instance.new("Frame"); mh.Size = UDim2.fromScale(0.3, 0.05); mh.Position = UDim2.fromScale(0.5, 0.48); mh.BackgroundColor3 = C(40, 30, 20); mh.BorderSizePixel = 0; mh.Parent = g
end
light(P("ClockLight", V(1, 1, 1), at(30, 37, -74), C(0, 0, 0)), C(255, 220, 160), 1.2, 18).Parent.Transparency = 1
local a = rad(45); local half = 5; local sl = half / math.cos(a)
for _, s in { -1, 1 } do P("TowerRoof", V(sl, 0.8, 10), at(30 + s * half / 2, 44 + 2.5, -74) * CFrame.Angles(0, 0, -s * a), C(60, 70, 90), M.Slate) end
P("Spire", V(0.4, 6, 0.4), at(30, 52, -74), GOLD, M.Metal)
flush()
newChunk("EdgeTrees")
for z = -92, 92, 13 do for _, x in { -74, 74 } do if rng:NextNumber() < 0.8 then tree(x + rng:NextNumber(-2, 2), z, rng:NextNumber(0.9, 1.3)) end end end
for x = -66, 66, 14 do for _, z in { -92, 92 } do if math.abs(x) > 12 and rng:NextNumber() < 0.8 then tree(x, z + rng:NextNumber(-1.5, 1.5), rng:NextNumber(0.9, 1.3)) end end end
for x = -66, 66, 22 do for _, z in { -92, 92 } do if math.abs(x) > 12 then goldLamp(x + 7, z) end end end
flush()

---------------------------------------------------------------- the mayor's house over the Gap (bedroom = ground floor)
newChunk("Mayor")
local MW, MD, MH = 30, 26, 12
-- outer shell with the floor hole: floor tiles around the Gap
for _, s in { { V(MW, 0.4, (MD - 10) / 2), at(0, 0.2, -(MD + 10) / 4) }, { V(MW, 0.4, (MD - 10) / 2), at(0, 0.2, (MD + 10) / 4) }, { V((MW - 10) / 2, 0.4, 10), at(-(MW + 10) / 4, 0.2, 0) }, { V((MW - 10) / 2, 0.4, 10), at((MW + 10) / 4, 0.2, 0) } } do
  P("BedroomFloor", s[1], s[2], C(130, 40, 44), M.Carpet)
end
local function wall(name, size, x, z) return P(name, size, at(x, MH / 2 + 0.4, z), C(196, 160, 96), M.Plaster) end
wall("BWallN", V(MW, MH, 1), 0, -MD / 2); wall("BWallW", V(1, MH, MD), -MW / 2, 0); wall("BWallE", V(1, MH, MD), MW / 2, 0)
local front = wall("BWallS", V(MW, MH, 1), 0, MD / 2); front.Name = "FilmFlat"
P("BedCeiling", V(MW, 1, MD), at(0, MH + 0.9, 0), C(214, 190, 140), M.Plaster)
-- upper floor and roof terrace (the mayor's party roof)
P("UpperFloorBody", V(MW + 1, 12, MD + 1), at(0, MH + 7.4, 0), CREAM, M.Plaster)
P("MParapet", V(MW + 1.6, 1.4, MD + 1.6), at(0, MH + 14, 0), C(170, 160, 142), M.Marble)
P("MRoofDeck", V(MW - 0.5, 0.3, MD - 0.5), at(0, MH + 13.5, 0), C(150, 120, 90), M.WoodPlanks)
for _, s in { { -1, -1 }, { 1, -1 }, { -1, 1 }, { 1, 1 } } do local g = P("RoofLantern", V(0.8, 1.1, 0.8), at(s[1] * (MW / 2), MH + 15.3, s[2] * (MD / 2)), GOLDL, M.Neon); g.CanQuery = false; lamp(g, C(255, 196, 120), 1.1, 11) end
-- the outside: windows, porch facing the fountain (north, -Z)
for i = -2, 2 do
  for _, wy in { 5, MH + 5 } do
    local pane = P("Window", V(2, 3.4, 0.2), at(i * 5.5, wy, -MD / 2 - 0.6), WIN, M.Neon); pane.CanQuery = false
    P("WinFrame", V(2.6, 4, 0.2), at(i * 5.5, wy, -MD / 2 - 0.55), GOLD, M.Metal)
  end
end
P("MayorDoor", V(4.4, 8, 0.4), at(0, 4.4, -MD / 2 - 0.7), C(70, 46, 34), M.Wood)
local ms = P("MayorSign", V(6, 1.2, 0.2), at(0, 9.6, -MD / 2 - 0.8), C(40, 46, 60))
text(ms, Enum.NormalId.Front, "THE MAYOR", GOLDL, 40, Enum.Font.Fondamento)
-- inside: the Gap rail (gold), a chandelier right over it, the four-poster bed beside it, rugs, dresser
for _, s in { { V(10.6, 0.3, 0.3), at(0, 3.2, -5.3) }, { V(10.6, 0.3, 0.3), at(0, 3.2, 5.3) }, { V(0.3, 0.3, 10.6), at(-5.3, 3.2, 0) }, { V(0.3, 0.3, 10.6), at(5.3, 3.2, 0) } } do P("GapRail", s[1], s[2], GOLD, M.Metal) end
for _, x in { -5.3, 5.3 } do for _, z in { -5.3, 5.3 } do P("GapRailPost", V(0.4, 3.2, 0.4), at(x, 1.6, z), GOLD, M.Metal) end end
local ch = P("Chandelier", V(3, 0.6, 3), at(0, MH - 1.4, 0), GOLD, M.Metal)
for a = 0, 5 do local g = P("ChandelierBulb", V(0.4, 0.6, 0.4), at(math.cos(a * math.pi / 3) * 1.8, MH - 1.0, math.sin(a * math.pi / 3) * 1.8), GOLDL, M.Neon); g.CanQuery = false end
lamp(ch, C(255, 206, 140), 1.6, 16, true)
P("ChandelierChain", V(0.2, 1.6, 0.2), at(0, MH - 0.3, 0), GOLD, M.Metal)
-- four-poster bed against the west wall
local bed = Instance.new("Model"); bed.Name = "MayorBed"; bed.Parent = chunk
P("BedFrame", V(7, 1.4, 9), at(-10, 1.2, 0), C(96, 56, 36), M.Wood, nil, bed)
P("Mattress", V(6.6, 1.0, 8.4), at(-10, 2.3, 0), C(230, 220, 200), M.Fabric, nil, bed)
P("Blanket", V(6.8, 0.5, 5.6), at(-10, 2.75, 1.4), C(150, 36, 44), M.Fabric, nil, bed)
P("Pillow", V(5, 0.7, 1.6), at(-10, 3.05, -3.4), C(236, 228, 210), M.Fabric, nil, bed)
for _, x in { -13.2, -6.8 } do for _, z in { -4.2, 4.2 } do P("BedPost", V(0.6, 9, 0.6), at(x, 4.9, z), C(96, 56, 36), M.Wood, nil, bed) end end
P("Canopy", V(7, 0.5, 9), at(-10, 9.6, 0), C(150, 36, 44), M.Fabric, nil, bed)
P("Dresser", V(2, 4, 6), at(13.8, 2.4, -6), C(110, 66, 40), M.Wood)
local cand = P("DresserCandle", V(0.4, 0.8, 0.4), at(13.8, 4.8, -4.4), GOLDL, M.Neon); cand.CanQuery = false; lamp(cand, C(255, 190, 110), 0.8, 8)
P("Rug", V(8, 0.1, 6), at(6, 0.45, 8), C(60, 70, 120), M.Fabric)
P("Painting", V(0.2, 4, 6), at(14.4, 7, 4), C(196, 156, 74), M.Metal)
local pn = P("PaintingCanvas", V(0.1, 3.2, 5.2), at(14.3, 7, 4), C(70, 90, 120), M.SmoothPlastic)
text(pn, Enum.NormalId.Left, "OUR STARS", GOLDL, 40, Enum.Font.Fondamento)
flush()

root.Parent = town
local cnt, lights = 0, 0
for _, d in root:GetDescendants() do if d:IsA("BasePart") then cnt += 1 elseif d:IsA("Light") then lights += 1 end end
return "Upper built: " .. cnt .. " parts, " .. lights .. " lights"
