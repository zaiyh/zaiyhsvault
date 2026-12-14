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
local GOLD, GOLDL, WIN = C(222, 176, 72), C(255, 210, 130), C(196, 128, 62) -- WIN: darker amber, full colour Neon blew out to flat yellow under bloom
local CREAM, CREAM2, ROOF = C(206, 192, 166), C(190, 178, 160), C(130, 74, 58)
local HEDGE, LAWN = C(46, 86, 52), C(70, 116, 64)
local MARBLE, BLUE = C(238, 234, 226), C(46, 64, 104)
local rng = Random.new(11)

---------------------------------------------------------------- lawn, paths, edge railing
newChunk("Ground")
local function lawn(x0, x1, z0, z1) P("Lawn", V(x1 - x0, 0.3, z1 - z0), at((x0 + x1) / 2, 0.15, (z0 + z1) / 2), LAWN, M.Grass) end
lawn(-80, 80, -100, -12); lawn(-80, 80, 12, 100); lawn(-80, -14, -12, 12); lawn(14, 80, -12, 12)
P("Avenue", V(8, 0.34, 88), at(0, 0.17, -56), C(226, 220, 206), M.SmoothPlastic)
P("CrossPath", V(150, 0.34, 5), at(0, 0.17, -40), C(226, 220, 206), M.SmoothPlastic)
P("CrossPath", V(150, 0.34, 5), at(0, 0.17, 40), C(226, 220, 206), M.SmoothPlastic)
for _, x in { -40, 40 } do P("SidePath", V(5, 0.34, 190), at(x, 0.17, 0), C(226, 220, 206), M.SmoothPlastic) end
-- railing round the deck edge (seen from below in every big wide)
local function rail(a, b)
  local len = (b - a).Magnitude; local mid = (a + b) / 2
  P("RailTop", V(0.5, 0.5, len), CFrame.lookAt(mid + V(0, 3, 0), b + V(0, 3, 0)), GOLD, M.Foil)
  P("RailBase", V(0.7, 0.6, len), CFrame.lookAt(mid + V(0, 0.3, 0), b + V(0, 0.3, 0)), C(150, 140, 126), M.SmoothPlastic)
  for i = 0, math.floor(len / 2.2) do P("Baluster", V(0.3, 2.6, 0.3), CF(a:Lerp(b, i / math.floor(len / 2.2)) + V(0, 1.6, 0)), GOLD, M.Foil) end
  local out = (mid - (O + V(0, Y, 0))) * V(1, 0, 1); out = (math.abs(out.X) > math.abs(out.Z)) and V(math.sign(out.X), 0, 0) or V(0, 0, math.sign(out.Z))
  P("Fascia", V(0.3, 2.6, len), CFrame.lookAt(mid + out * 0.7 - V(0, 1.4, 0), b + out * 0.7 - V(0, 1.4, 0)), GOLD, M.Foil)
  P("FasciaMarble", V(0.35, 0.6, len), CFrame.lookAt(mid + out * 0.75 - V(0, 3.0, 0), b + out * 0.75 - V(0, 3.0, 0)), C(236, 232, 224), M.SmoothPlastic)
end
local e = O + V(0, Y, 0)
rail(e + V(-79.5, 0, -99.5), e + V(-5, 0, -99.5)); rail(e + V(5, 0, -99.5), e + V(79.5, 0, -99.5))
rail(e + V(-79.5, 0, 99.5), e + V(79.5, 0, 99.5)); rail(e + V(-79.5, 0, -99.5), e + V(-79.5, 0, 99.5)); rail(e + V(79.5, 0, -99.5), e + V(79.5, 0, 99.5))
flush()
-- zaiyh 2026-12-14: "add a sign or a banner to distinguish the above ground town". Royal blue banners with a gold star
-- hang down every edge (the poor see them from every street), and a big gilt UPPER TOWN sign hangs over the main street.
newChunk("Banners")
local ROYAL = C(58, 78, 170)
local function banner(x, z, n)   -- n: outward normal of the edge
  local p = O + V(x, Y, z) + n * 0.95
  local face = (n.Z ~= 0) and CFrame.identity or CFrame.Angles(0, rad(90), 0)
  local b = P("Banner", V(4, 9, 0.15), CF(p - V(0, 7.6, 0)) * face, ROYAL, M.Fabric)
  -- gold star badge on the outside face, lit by a little lamp on the rod (the underside is dark: unlit banners vanished)
  local sp2 = p - V(0, 7.4, 0) + n * 0.12
  local st = P("BannerStar", V(3, 3, 0.05), CF(sp2) * face, ROYAL, M.Fabric)   -- 5-point star as a glyph (crossed bars read as an asterisk)
  text(st, (n.Z > 0 or n.X < 0) and Enum.NormalId.Back or Enum.NormalId.Front, "★", GOLDL, 30, Enum.Font.GothamBlack).Parent.LightInfluence = 0.3
  local g = P("BannerLamp", V(0.6, 0.5, 0.6), CF(p - V(0, 2.6, 0) + n * 0.5), GOLDL, M.Neon); g.CanQuery = false
  local s = Instance.new("SpotLight"); s.Face = Enum.NormalId.Bottom; s.Angle = 60; s.Range = 12; s.Brightness = 1.6; s.Color = C(255, 206, 140); s.Parent = g
  P("BannerRod", V(5, 0.3, 0.3), CF(p - V(0, 3.0, 0)) * face, GOLD, M.Foil)
  P("BannerHem", V(4, 0.4, 0.2), CF(p - V(0, 12.0, 0)) * face, GOLD, M.Foil)
  for _, s in { -1, 1 } do P("BannerTassel", V(0.35, 1.2, 0.35), CF(p - V(0, 12.8, 0)) * face * CF(s * 1.6, 0, 0), GOLD, M.Foil) end
end
for x = -72, 72, 16 do if math.abs(x) > 10 then banner(x, 99.5, V(0, 0, 1)) end; banner(x, -99.5, V(0, 0, -1)) end
for z = -88, 88, 16 do banner(79.5, z, V(1, 0, 0)); banner(-79.5, z, V(-1, 0, 0)) end
-- the big sign over the main street (z +100 edge, centre): navy board, gold frame, gilt letters, two lamps on it
local sp = O + V(0, Y - 6.5, 101.2)
local board = P("UpperSign", V(26, 5, 0.4), CF(sp), C(28, 34, 60), M.SmoothPlastic)
text(board, Enum.NormalId.Back, "UPPER TOWN", GOLDL, 40, Enum.Font.Fondamento).Parent.LightInfluence = 0
for _, y in { -2.7, 2.7 } do P("SignFrame", V(26.8, 0.45, 0.6), CF(sp + V(0, y, 0)), GOLD, M.Foil) end
for _, x in { -13.2, 13.2 } do P("SignFrame", V(0.45, 5.8, 0.6), CF(sp + V(x, 0, 0)), GOLD, M.Foil); P("SignChain", V(0.25, 3.4, 0.25), CF(sp + V(x * 0.8, 4.2, -0.2)), GOLD, M.Foil) end
P("SignCrown", V(3, 1.6, 0.5), CF(sp + V(0, 3.6, 0)), GOLD, M.Foil, Enum.PartType.Ball)
for _, x in { -9, 9 } do
  local g = P("SignLamp", V(0.8, 0.6, 0.8), CF(sp + V(x, 3.4, 1.6)), GOLDL, M.Neon); g.CanQuery = false
  local s = Instance.new("SpotLight"); s.Face = Enum.NormalId.Bottom; s.Angle = 80; s.Range = 12; s.Brightness = 2.2; s.Color = C(255, 206, 140); s.Parent = g
end
flush()

---------------------------------------------------------------- party festoons (set gate: 12 small lights vs his 40-70; the party is in the script)
newChunk("Festoons")
local function festoon(a, b, sag)
  local n = math.floor((b - a).Magnitude / 1.3)
  for i = 0, n do
    local u = i / n; local p = a:Lerp(b, u) - V(0, sag * 4 * u * (1 - u), 0)
    local bl = P("Festoon", V(0.38, 0.38, 0.38), CF(p), ({ C(255, 176, 84), C(255, 206, 130), C(255, 150, 70) })[i % 3 + 1], M.Neon, Enum.PartType.Ball); bl.CanQuery = false; bl.CastShadow = false
    if i % 6 == 3 then light(bl, C(255, 200, 140), 0.6, 10) end
  end
  P("FestoonWire", V(0.06, 0.06, (b - a).Magnitude), CFrame.lookAt((a + b) / 2, b), C(40, 34, 28), M.SmoothPlastic).CanQuery = false
end
local function fpost(x, z) P("FestoonPost", V(0.4, 9, 0.4), at(x, 4.5, z), GOLD, M.Foil); P("FestoonCap", V(0.7, 0.7, 0.7), at(x, 9.1, z), GOLD, M.Foil, Enum.PartType.Ball) end
for z = -92, 92, 14 do if false then fpost(-6.5, z); fpost(6.5, z)   -- avenue festoons off (set gate light count)
  festoon(O + V(-6.5, Y + 8.6, z), O + V(6.5, Y + 8.6, z), 1.4)
  if z + 14 <= 92 and math.abs(z + 14) > 14 then for _, x in { -6.5, 6.5 } do festoon(O + V(x, Y + 8.6, z), O + V(x, Y + 8.6, z + 14), 1.0) end end end end
for x = -72, 72, 16 do if math.abs(x) > 10 then for _, z in { -40, 40 } do fpost(x, z + 3) end end end
for x = -72, 56, 16 do if math.abs(x) > 10 and math.abs(x + 16) > 10 then for _, z in { -40, 40 } do festoon(O + V(x, Y + 8.6, z + 3), O + V(x + 16, Y + 8.6, z + 3), 1.2) end end end
flush()

---------------------------------------------------------------- the UPPER TOWN gate and the fountain
newChunk("Gate")
for _, x in { -6, 6 } do P("GatePillar", V(2.4, 14, 2.4), at(x, 7, -96), C(214, 200, 176), M.SmoothPlastic); P("PillarCap", V(3.2, 1, 3.2), at(x, 14.5, -96), GOLD, M.Foil) end
local arch = P("GateArch", V(15, 3, 1.6), at(0, 13, -96), C(214, 200, 176), M.SmoothPlastic)
P("GateArchGold", V(15.4, 0.5, 1.8), at(0, 14.6, -96), GOLD, M.Foil); P("GateArchGold", V(15.4, 0.4, 1.8), at(0, 11.4, -96), GOLD, M.Foil)
for _, x in { -6, 6 } do P("GateUrn", V(1.6, 1.6, 1.6), at(x, 15.8, -96), GOLD, M.Foil, Enum.PartType.Ball) end
for _, x in { -4.6, 4.6 } do for k = 0, 4 do P("GateBar", V(0.2, 10, 0.2), at(x, 5, -95 + k * 1.1), GOLD, M.Foil) end; P("GateLeafTop", V(0.3, 0.4, 4.8), at(x, 10, -92.8), GOLD, M.Foil) end -- the gate stands open (people pass)
local sign = P("GateSign", V(11, 2, 0.3), at(0, 13, -96.95), C(40, 46, 60), M.SmoothPlastic)
text(sign, Enum.NormalId.Front, "UPPER TOWN", GOLDL, 40, Enum.Font.Fondamento)
local sign2 = P("GateSign2", V(11, 2, 0.3), at(0, 13, -95.05), C(40, 46, 60), M.SmoothPlastic)
text(sign2, Enum.NormalId.Back, "UPPER TOWN", GOLDL, 40, Enum.Font.Fondamento)
for _, x in { -6, 6 } do local g = P("GateLamp", V(1, 1.4, 1), at(x, 16, -96), GOLDL, M.Neon); g.CanQuery = false; lamp(g, C(255, 206, 140), 1.6, 14) end
-- stairs from Lower Town up to the gate (the poor see the gate from below)
for i = 0, 15 do P("Stair", V(10, 1, 2.2), at(0, -1 - i * 1.95, -101.2 - i * 2.2), C(150, 144, 134), M.Slate) end
-- fountain in front of the mayor's house
cylY("Basin", 14, 1.4, at(0, 0.7, -26), C(196, 186, 168), M.SmoothPlastic); local w = cylY("FountainWater", 12.6, 0.3, at(0, 1.3, -26), C(70, 140, 170), M.Glass); w.Transparency = 0.2
cylY("FountainColumn", 1.6, 5, at(0, 2.5, -26), GOLD, M.Foil); cylY("Bowl", 5, 0.8, at(0, 5.2, -26), GOLD, M.Foil)
cylY("BasinRim", 14.4, 0.3, at(0, 1.45, -26), GOLD, M.Foil)
P("FountainTop", V(1, 1, 1), at(0, 6.2, -26), GOLD, M.Foil, Enum.PartType.Ball)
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
  P("GLCap", V(1.3, 0.4, 1.3), at(x, 8.2, z), GOLD, M.Foil)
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
local function mansion(name, cx, cz, w, d, h, col, face, o)
  o = o or {}
  newChunk(name)
  local m = chunk
  -- rich look (zaiyh 2026-12-14: "they look too much like the ones under"): white marble, gold trim, blue slate
  -- mansard roofs and turrets, a columned portico with a pediment, balconies, gold uplights washing the facade
  col = MARBLE
  -- a hollow house gets its plinth and gold bands as rings: solid slabs filled the mayor's bedroom floor
  local function ring(name, ww, dd, t, hh, y, c, mat)
    if not o.hollow then return P(name, V(ww, hh, dd), at(cx, y, cz), c, mat) end
    for _, s in { { V(ww, hh, t), 0, -dd / 2 + t / 2 }, { V(ww, hh, t), 0, dd / 2 - t / 2 }, { V(t, hh, dd - 2 * t), -ww / 2 + t / 2, 0 }, { V(t, hh, dd - 2 * t), ww / 2 - t / 2, 0 } } do P(name, s[1], at(cx + s[2], y, cz + s[3]), c, mat) end
  end
  ring("Plinth", w + 1.6, d + 1.6, 1.6, 1.4, 0.7, C(120, 116, 112), M.Granite)
  for k = 0, 2 do P("Steps", V(10 - k, 0.45, 1.2), at(cx, 0.22 + k * 0.45, cz + face * (d / 2 + 4.6 - k * 1.1)), C(220, 214, 204), M.SmoothPlastic) end
  if o.hollow then -- a marble skin round a room that is already built (the mayor's bedroom); the back wall lifts out for filming
    for _, s in { { V(w, h, 0.6), V(0, 0, -d / 2 + 0.3), "Skin" }, { V(w, h, 0.6), V(0, 0, d / 2 - 0.3), "FilmFlatSkin" }, { V(0.6, h, d), V(-w / 2 + 0.3, 0, 0), "Skin" }, { V(0.6, h, d), V(w / 2 - 0.3, 0, 0), "Skin" } } do
      P(s[3], s[1], at(cx, h / 2 + 1, cz) + s[2], col, M.SmoothPlastic)
    end
  else P("Body", V(w, h, d), at(cx, h / 2 + 1, cz), col, M.SmoothPlastic) end
  for _, by in { 1.6, h / 2 + 1 } do ring("Band", w + 0.5, d + 0.5, 0.85, 0.6, by, GOLD, M.Foil) end
  P("Cornice", V(w + 1.2, 0.8, d + 1.2), at(cx, h + 1.2, cz), C(226, 220, 208), M.SmoothPlastic)
  P("CorniceGold", V(w + 1.3, 0.25, d + 1.3), at(cx, h + 0.7, cz), GOLD, M.Foil)
  P("RoofDeck", V(w - 1, 0.3, d - 1), at(cx, h + 1.3, cz), C(120, 84, 60), M.WoodPlanks)
  -- terrace balustrade (the roof party stands behind it)
  for _, s in { { V(w, 0, 0), V(0, 0, -d / 2) }, { V(w, 0, 0), V(0, 0, d / 2) }, { V(0, 0, d), V(-w / 2, 0, 0) }, { V(0, 0, d), V(w / 2, 0, 0) } } do
    local len, c0 = s[1].Magnitude, O + V(cx, Y + h + 1.6, cz) + s[2]
    P("BalRail", (s[1].X ~= 0) and V(len, 0.4, 0.6) or V(0.6, 0.4, len), CF(c0 + V(0, 2.2, 0)), GOLD, M.Foil)
    for i = 0, math.floor(len / 1.4) do P("Baluster", V(0.35, 2, 0.35), CF(c0 - s[1] / 2 + s[1] * (i / math.floor(len / 1.4)) + V(0, 1, 0)), C(236, 232, 224), M.SmoothPlastic) end
  end
  -- corner turrets on the front face: round towers with stepped cone roofs and gold finials
  for _, sx in { -1, 1 } do
    local tx, tz = cx + sx * (w / 2), cz + face * (d / 2)
    local tw = 4.4
    cylY("Turret", tw, h + 6, at(tx, (h + 6) / 2 + 1, tz), C(238, 234, 226), M.SmoothPlastic)
    cylY("TurretGold", tw + 0.3, 0.4, at(tx, h + 6.8, tz), GOLD, M.Foil)
    for k = 0, 5 do cylY("TurretRoof", (tw + 0.8) * (1 - k / 6), 1.1, at(tx, h + 7.6 + k * 1.05, tz), (k >= 3) and GOLD or BLUE, (k >= 3) and M.Foil or M.Slate) end
    for k = 0, 4 do cylY("TurretRoofGold", (tw + 0.85) * (1 - k / 6) - 0.4, 0.15, at(tx, h + 8.15 + k * 1.05, tz), GOLD, M.Foil) end
    P("Finial", V(0.6, 0.6, 0.6), at(tx, h + 14.4, tz), GOLD, M.Foil, Enum.PartType.Ball)
    P("FinialSpike", V(0.2, 1.6, 0.2), at(tx, h + 15.4, tz), GOLD, M.Foil)
    for _, wy in { 5, h / 2 + 4.5, h + 3.5 } do
      local wp = P("TurretWindow", V(1.2, 2.6, 0.2), at(tx, wy, tz + face * (tw / 2 - 0.05)), WIN, M.Neon); wp.CanQuery = false
      P("TurretWinFrame", V(1.6, 3.0, 0.15), at(tx, wy, tz + face * (tw / 2 - 0.12)), GOLD, M.Foil)
    end
  end
  for _, s in { { -1, -1 }, { 1, -1 }, { -1, 1 }, { 1, 1 } } do
    local ux, uz = cx + s[1] * (w / 2), cz + s[2] * (d / 2)
    if not (s[2] == face) then P("Urn", V(1.2, 1.2, 1.2), at(ux, h + 4.4, uz), GOLD, M.Foil, Enum.PartType.Ball); cylY("UrnFoot", 0.8, 0.8, at(ux, h + 3.6, uz), GOLD, M.Foil) end
  end
  -- balcony over the portico
  P("Balcony", V(w * 0.5, 0.5, 2.4), at(cx, h / 2 + 1.2, cz + face * (d / 2 + 1.2)), C(230, 224, 214), M.SmoothPlastic)
  P("BalconyRail", V(w * 0.5, 0.3, 0.3), at(cx, h / 2 + 3.4, cz + face * (d / 2 + 2.3)), GOLD, M.Foil)
  for i = 0, 10 do P("BalconyBar", V(0.18, 2, 0.18), at(cx - w * 0.25 + i * w * 0.05, h / 2 + 2.4, cz + face * (d / 2 + 2.3)), GOLD, M.Foil) end
  -- gold uplights at the plinth washing the front face (from far away the rich houses glow; the poor ones never do)
  for _, sx in { -0.3, 0.3 } do
    local up = P("Uplight", V(0.6, 0.3, 0.6), at(cx + sx * w, 1.6, cz + face * (d / 2 + 1.4)), C(30, 28, 26), M.Metal)
    local sp = Instance.new("SpotLight"); sp.Face = Enum.NormalId.Top; sp.Angle = 70; sp.Brightness = 3; sp.Range = h + 6; sp.Color = C(255, 196, 120); sp.Parent = up
    up.CFrame = up.CFrame * CFrame.Angles(face * rad(-12), 0, 0)
  end
  -- windows on all four sides, two floors, warm and gold-framed
  for _, f in { { V(0, 0, -1), w }, { V(0, 0, 1), w }, { V(-1, 0, 0), d }, { V(1, 0, 0), d } } do
    local n, len = f[1], f[2]
    local k = math.floor(len / 5)
    for i = 1, k - 1 do
      local off = -len / 2 + i * len / k
      for _, wy in { 3.6, h / 2 + 3.4 } do
        local pos = O + V(cx, Y + wy + 1, cz) + n * ((n.X ~= 0 and w or d) / 2 + 0.05) + (n.X ~= 0 and V(0, 0, off) or V(off, 0, 0))
        -- tall arched windows (the poor have small square ones): pane + round top + gold frame + keystone
        local sz = n.X ~= 0 and V(0.2, 4.6, 2) or V(2, 4.6, 0.2)
        local lit = rng:NextNumber() > 0.5   -- set gate: every window lit = 200+ small lights; half reads richer and calmer
        local pane = P("Window", sz, CF(pos), lit and WIN or C(40, 44, 56), lit and M.Neon or M.Glass); pane.CanQuery = false
        local arc = P("WindowArch", V(0.2, 2, 2), CF(pos + V(0, 2.3, 0)) * (n.X ~= 0 and CFrame.identity or CFrame.Angles(0, rad(90), 0)), lit and WIN or C(40, 44, 56), lit and M.Neon or M.Glass, Enum.PartType.Cylinder); arc.CanQuery = false
        P("WinFrame", sz + (n.X ~= 0 and V(0, 0.6, 0.6) or V(0.6, 0.6, 0)), CF(pos - n * 0.12), GOLD, M.Foil)
        P("Keystone", n.X ~= 0 and V(0.4, 0.8, 0.6) or V(0.6, 0.8, 0.4), CF(pos + V(0, 3.4, 0) + n * 0.1), C(236, 230, 218), M.SmoothPlastic)
        P("Pilaster", n.X ~= 0 and V(0.3, 5.6, 0.5) or V(0.5, 5.6, 0.3), CF(pos + (n.X ~= 0 and V(0, 0.2, 1.7) or V(1.7, 0.2, 0)) + n * 0.1), C(230, 224, 212), M.SmoothPlastic)
      end
    end
  end
  -- penthouse with a pitched clay roof on the back half (the front half stays a party terrace)
  local pd = d * 0.45; local pz = cz - face * (d / 2 - pd / 2)
  -- blue slate mansard on the back half: stepped, steep, gold cresting, dormers
  if not o.noMansard then
  for k = 0, 4 do
    P("Mansard", V(w - 2 - k * 1.3, 1.6, pd - k * 1.3), at(cx, h + 2.1 + k * 1.6, pz), BLUE, M.Slate)
    P("MansardGold", V(w - 1.8 - k * 1.3, 0.18, pd + 0.2 - k * 1.3), at(cx, h + 2.95 + k * 1.6, pz), GOLD, M.Foil)
  end
  P("Cresting", V(w - 7.2, 0.3, pd - 5.2), at(cx, h + 10.1, pz), GOLD, M.Foil)
  for i = -1, 1 do
    local dx = cx + i * (w / 4)
    local dzp = pz + face * (pd / 2 - 0.6)
    P("Dormer", V(2.4, 3, 1.6), at(dx, h + 4.4, dzp), C(236, 232, 224), M.SmoothPlastic)
    local g = P("DormerWindow", V(1.4, 2, 0.2), at(dx, h + 4.3, dzp + face * 0.82), WIN, M.Neon); g.CanQuery = false
    P("DormerCap", V(2.8, 0.4, 2), at(dx, h + 6.1, dzp), BLUE, M.Slate)
  end
  end
  for _, sx in { -0.36, 0.36 } do P("Chimney", V(1.4, 4, 1.4), at(cx + sx * w, h + 9, pz), C(220, 214, 204), M.SmoothPlastic); P("ChimneyCap", V(1.8, 0.4, 1.8), at(cx + sx * w, h + 11.1, pz), GOLD, M.Foil) end
  -- portico: four full-height columns and a pediment
  local pz2 = cz + face * (d / 2 + 2.6)
  for _, x in { -4.5, -1.5, 1.5, 4.5 } do
    cylY("PorticoColumn", 1.1, h - 1, at(cx + x, (h - 1) / 2 + 1, pz2), C(240, 236, 228), M.SmoothPlastic)
    P("ColumnCap", V(1.6, 0.9, 1.6), at(cx + x, h - 0.4, pz2), GOLD, M.Foil)
    P("ColumnBase", V(1.6, 0.9, 1.6), at(cx + x, 1.45, pz2), GOLD, M.Foil)
    for _, by in { h * 0.33, h * 0.66 } do cylY("ColumnRing", 1.25, 0.3, at(cx + x, by, pz2), GOLD, M.Foil) end
  end
  P("Entablature", V(11, 1.2, 3.8), at(cx, h + 0.5, pz2 - face * 0.7), C(236, 232, 224), M.SmoothPlastic)
  for _, s in { -1, 1 } do
    local wdg = Instance.new("WedgePart"); wdg.Name = "Pediment"; wdg.Anchored = true; wdg.Size = V(3.4, 3, 5.5); wdg.Color = GOLD; wdg.Material = M.Foil
    wdg.CFrame = at(cx + s * 2.75, h + 2.6, pz2 - face * 0.7) * CFrame.Angles(0, rad(s > 0 and -90 or 90), 0); wdg.Parent = chunk
  end
  P("PedimentGold", V(11.2, 0.25, 3.9), at(cx, h + 1.15, pz2 - face * 0.7), GOLD, M.Foil)
  local crest = P("Crest", V(1.4, 1.4, 0.2), at(cx, h + 2.4, pz2 + face * 1.15), GOLDL, M.Neon, Enum.PartType.Ball); crest.CanQuery = false
  -- party string lights over the terrace
  for k = 0, 10 do
    local u = k / 10
    local b = P("TerraceBulb", V(0.35, 0.35, 0.35), at(cx - w / 2 + 1 + u * (w - 2), h + 5.2 - 1.2 * 4 * u * (1 - u), cz + face * (d / 4)), C(255, 140, 56), M.Neon, Enum.PartType.Ball)
    b.CanQuery = false; b.CastShadow = false
  end
  -- door and porch on the face side
  local fz = cz + face * (d / 2 + 0.1)
  P("Door", V(4, 7, 0.3), at(cx, 4.5, fz), C(70, 46, 34), M.Wood)
  P("DoorGold", V(4.6, 0.4, 0.4), at(cx, 8.2, fz), GOLD, M.Foil)
  for _, x in { -3.2, 3.2 } do local g = P("PorchLamp", V(0.7, 1, 0.7), at(cx + x, 7.4, fz + face * 0.6), GOLDL, M.Neon); g.CanQuery = false; lamp(g, C(255, 206, 140), 1.2, 9) end
  -- roof terrace: lanterns on the parapet (the party up there is lit, warm)
  for _, s in { { -1, -1 }, { 1, -1 }, { -1, 1 }, { 1, 1 } } do local g = P("RoofLantern", V(0.7, 1, 0.7), at(cx + s[1] * (w / 2 - 0.4), h + 3, cz + s[2] * (d / 2 - 0.4)), GOLDL, M.Neon); g.CanQuery = false; lamp(g, C(255, 196, 120), 1.0, 10) end
  flush()
  if o.noGarden then return m end
  hedgeBox(cx, cz, w + 18, d + 18)
  newChunk(name .. "Garden")
  for i = 1, 4 do tree(cx + (i % 2 == 0 and 1 or -1) * (w / 2 + 6), cz + (i <= 2 and -1 or 1) * (d / 2 + 5), rng:NextNumber(0.85, 1.15)) end
  goldLamp(cx - 6, cz + face * (d / 2 + 8)); goldLamp(cx + 6, cz + face * (d / 2 + 8))
  -- a gilded statue on a marble plinth in the front garden (a rich man holding up a star)
  local sx2, sz2 = cx + w / 2 + 4, cz + face * (d / 2 + 6)
  P("StatuePlinth", V(2.4, 2.4, 2.4), at(sx2, 1.2, sz2), C(236, 232, 224), M.SmoothPlastic)
  P("StatueLegs", V(1.2, 1.6, 0.6), at(sx2, 3.2, sz2), GOLD, M.Foil); P("StatueBody", V(1.6, 1.6, 0.8), at(sx2, 4.8, sz2), GOLD, M.Foil)
  P("StatueHead", V(0.9, 0.9, 0.9), at(sx2, 6.1, sz2), GOLD, M.Foil); P("StatueArm", V(0.4, 1.8, 0.4), at(sx2 + 0.7, 6.4, sz2), GOLD, M.Foil)
  P("StatueStar", V(0.8, 0.8, 0.8), at(sx2 + 0.7, 7.6, sz2), GOLD, M.Foil, Enum.PartType.Ball)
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
P("TowerBand", V(8.8, 1, 8.8), at(30, 30, -74), GOLD, M.Foil)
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
P("Spire", V(0.4, 6, 0.4), at(30, 52, -74), GOLD, M.Foil)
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
-- the ceiling, with the patch over the bed left out: that patch is the CeilingCave model below (it falls in A94)
for _, s in { { V(1.5, 1, MD), -14.25, 0 }, { V(21.5, 1, MD), 4.25, 0 }, { V(7, 1, 8.5), -10, -8.75 }, { V(7, 1, 8.5), -10, 8.75 } } do
  P("BedCeiling", s[1], at(s[2], MH + 0.9, s[3]), C(214, 190, 140), M.Plaster)
end
-- the outside: the grandest mansion in town, hollow round the bedroom, front (-Z) to the fountain; dome instead of a mansard
local MHT = 25
flush()
mansion("MayorHouse", 0, 0, MW + 1.4, MD + 1.4, MHT, MARBLE, -1, { hollow = true, noMansard = true, noGarden = true })
newChunk("Mayor")
local DY = MHT + 1.4
cylY("DomeDrum", 12, 4, at(0, DY + 2, 6), MARBLE, M.SmoothPlastic)
P("Dome", V(12, 12, 12), at(0, DY + 4, 6), BLUE, M.Slate, Enum.PartType.Ball)
cylY("DomeRing", 12.4, 0.5, at(0, DY + 4.1, 6), GOLD, M.Foil)
for a = 0, 7 do P("DomeRib", V(0.3, 6.4, 0.3), at(math.cos(a * math.pi / 4) * 4.3, DY + 8.3, 6 + math.sin(a * math.pi / 4) * 4.3) * CFrame.Angles(math.sin(a * math.pi / 4) * rad(-40), 0, math.cos(a * math.pi / 4) * rad(40)), GOLD, M.Foil) end
P("DomeCap", V(3.6, 3.6, 3.6), at(0, DY + 9.6, 6), GOLD, M.Foil, Enum.PartType.Ball)
cylY("DomeLantern", 2, 2.4, at(0, DY + 11.1, 6), GOLDL, M.Neon).CanQuery = false
P("DomeSpire", V(0.3, 4, 0.3), at(0, DY + 14.1, 6), GOLD, M.Foil)
for a = 0, 7 do local g = P("DrumWindow", V(1, 2.4, 1), at(math.cos(a * math.pi / 4) * 5.9, DY + 2, 6 + math.sin(a * math.pi / 4) * 5.9), WIN, M.Neon); g.CanQuery = false end
local ms = P("MayorSign", V(6, 1.2, 0.2), at(0, 10.4, -MD / 2 - 1.0), C(40, 46, 60))
text(ms, Enum.NormalId.Front, "THE MAYOR", GOLDL, 40, Enum.Font.Fondamento)-- inside: the Gap rail (gold), a chandelier right over it, the four-poster bed beside it, rugs, dresser
for _, s in { { V(10.6, 0.3, 0.3), at(0, 3.2, -5.3) }, { V(10.6, 0.3, 0.3), at(0, 3.2, 5.3) }, { V(0.3, 0.3, 10.6), at(-5.3, 3.2, 0) }, { V(0.3, 0.3, 10.6), at(5.3, 3.2, 0) } } do P("GapRail", s[1], s[2], GOLD, M.Foil) end
for _, x in { -5.3, 5.3 } do for _, z in { -5.3, 5.3 } do P("GapRailPost", V(0.4, 3.2, 0.4), at(x, 1.6, z), GOLD, M.Foil) end end
local ch = P("Chandelier", V(3, 0.6, 3), at(0, MH - 1.4, 0), GOLD, M.Foil)
for a = 0, 5 do local g = P("ChandelierBulb", V(0.4, 0.6, 0.4), at(math.cos(a * math.pi / 3) * 1.8, MH - 1.0, math.sin(a * math.pi / 3) * 1.8), GOLDL, M.Neon); g.CanQuery = false end
lamp(ch, C(255, 206, 140), 1.6, 16, true)
P("ChandelierChain", V(0.2, 1.6, 0.2), at(0, MH - 0.3, 0), GOLD, M.Foil)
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
-- dressing, Old Souls rich interior: wainscot, gold rails, red damask panels, crown, coffers, a night window with
-- velvet curtains, fireplace, wardrobe, headboard and nightstands, and a glass cabinet of caught stars
local PAN, WAIN, VEL = C(140, 36, 46), C(110, 66, 40), C(120, 28, 40)
local function trimRun(name, y, h, col, mat)
  P(name, V(MW - 1.2, h, 0.25), at(0, y, -MD / 2 + 0.62), col, mat)
  for _, s in { -1, 1 } do P(name, V(0.25, h, MD - 1.2), at(s * (MW / 2 - 0.62), y, 0), col, mat) end
end
trimRun("BWainscot", 2.2, 3.6, WAIN, M.Wood); trimRun("BChairRail", 4.1, 0.3, GOLD, M.Foil); trimRun("BCrown", MH + 0.15, 0.5, GOLD, M.Foil)
for _, x in { -11, -6 } do
  P("DamaskPanel", V(3.6, 5.4, 0.1), at(x, 7.6, -MD / 2 + 0.56), PAN, M.Fabric)
  for _, s in { { V(3.9, 0.18, 0.14), 0, 2.8 }, { V(3.9, 0.18, 0.14), 0, -2.8 }, { V(0.18, 5.6, 0.14), 1.9, 0 }, { V(0.18, 5.6, 0.14), -1.9, 0 } } do P("PanelFrame", s[1], at(x + s[2], 7.6 + s[3], -MD / 2 + 0.6), GOLD, M.Foil) end
end
for x = -10, 10, 5 do P("Coffer", V(0.5, 0.5, MD - 1), at(x, MH - 0.05, 0), GOLD, M.Foil).CanQuery = false end
for z = -10, 10, 5 do if math.abs(z) > 5 then P("Coffer", V(MW - 1, 0.5, 0.5), at(0, MH - 0.05, z), GOLD, M.Foil).CanQuery = false end end
-- the night window (north wall) with velvet curtains and a gold tie
P("BedWindow", V(5, 6, 0.1), at(7, 7.4, -MD / 2 + 0.55), C(34, 44, 96), M.Glass)
for _, s in { { V(5.6, 0.4, 0.3), 0, 3.1 }, { V(5.6, 0.4, 0.3), 0, -3.1 }, { V(0.4, 6.4, 0.3), 2.7, 0 }, { V(0.4, 6.4, 0.3), -2.7, 0 }, { V(0.2, 6, 0.2), 0, 0 } } do P("BedWinFrame", s[1], at(7 + s[2], 7.4 + s[3], -MD / 2 + 0.65), GOLD, M.Foil) end
for _, s in { -1, 1 } do P("VelvetCurtain", V(1.6, 7.6, 0.4), at(7 + s * 3.6, 7, -MD / 2 + 0.9), VEL, M.Fabric); P("CurtainTie", V(1.7, 0.25, 0.5), at(7 + s * 3.6, 5.4, -MD / 2 + 0.95), GOLD, M.Foil) end
P("CurtainPelmet", V(9.4, 0.8, 0.6), at(7, 11.2, -MD / 2 + 0.9), GOLD, M.Foil)
-- fireplace on the east wall: marble surround, a real fire, a gold mirror over it
P("Fireplace", V(1.4, 4.4, 5), at(14.2, 2.6, 9.5), MARBLE, M.Marble)
P("FireMantel", V(2, 0.4, 5.8), at(13.9, 4.9, 9.5), MARBLE, M.Marble)
P("FireBox", V(0.3, 2.4, 3), at(13.5, 1.6, 9.5), C(24, 18, 16))
local fire = P("Fire", V(0.6, 1.2, 2), at(13.4, 1.2, 9.5), C(255, 150, 60), M.Neon); fire.CanQuery = false
lamp(fire, C(255, 150, 70), 1.8, 14, true)
P("FireMirror", V(0.2, 3.2, 4), at(14.4, 7.6, 9.5), C(180, 190, 200), M.Glass); P("FireMirrorFrame", V(0.15, 3.6, 4.4), at(14.5, 7.6, 9.5), GOLD, M.Foil)
-- wardrobe on the north wall
P("Wardrobe", V(5, 8.4, 2), at(-0.5, 4.6, -MD / 2 + 1.6), WAIN, M.Wood)
for _, s in { -1.2, 1.2 } do P("WardrobeDoor", V(2.2, 7.4, 0.1), at(-0.5 + s, 4.6, -MD / 2 + 2.65), C(124, 76, 46), M.Wood); P("WardrobeKnob", V(0.25, 0.25, 0.25), at(-0.5 + s * 0.2, 4.6, -MD / 2 + 2.75), GOLD, M.Foil, Enum.PartType.Ball) end
P("WardrobeCrest", V(5.4, 0.6, 2.2), at(-0.5, 9.1, -MD / 2 + 1.6), GOLD, M.Foil)
-- headboard and nightstands with lamps, at the head of the bed (-Z end)
P("Headboard", V(7, 5, 0.5), at(-10, 4.4, -4.6), C(96, 56, 36), M.Wood, nil, bed)
P("HeadboardPad", V(5.6, 3.2, 0.2), at(-10, 4.8, -4.3), VEL, M.Fabric, nil, bed)
for _, x in { -14.1, -5.6 } do
  P("Nightstand", V(1.6, 2.4, 1.6), at(x, 1.6, -4.2), WAIN, M.Wood)
  cylY("LampBase", 0.5, 1, at(x, 3.3, -4.2), GOLD, M.Foil)
  local sh = cylY("LampShade", 1.2, 0.9, at(x, 4.2, -4.2), C(255, 226, 170), M.Neon); sh.CanQuery = false
  lamp(sh, C(255, 206, 140), 0.9, 10)
end
-- the glass cabinet of caught stars (north wall, by the bed): the rich keep them in jars
-- (on the east wall by the dresser, facing the room: behind the bed the headboard hid it)
local CX, CZ = MW / 2 - 1.3, -10.8
P("StarCabinet", V(0.3, 7, 3.2), at(CX + 0.65, 4, CZ), WAIN, M.Wood)   -- back; open box so the stars show through the glass
for _, s in { { V(1.6, 0.3, 3.2), 0, 3.35, 0 }, { V(1.6, 0.4, 3.2), 0, -3.3, 0 }, { V(1.6, 7, 0.3), 0, 0, 1.45 }, { V(1.6, 7, 0.3), 0, 0, -1.45 } } do P("StarCabinet", s[1], at(CX + s[2], 4 + s[3], CZ + s[4]), WAIN, M.Wood) end
P("StarCabinetCrest", V(1.8, 0.4, 3.4), at(CX, 7.7, CZ), GOLD, M.Foil)
P("StarCabinetGlass", V(0.1, 6.2, 2.6), at(CX - 0.85, 4.1, CZ), C(200, 220, 240), M.Glass).Transparency = 0.6
for r = 0, 2 do
  P("StarShelf", V(1.2, 0.15, 2.6), at(CX - 0.1, 1.9 + r * 2, CZ), GOLD, M.Foil)
  for c = -1, 1 do local st = P("CaughtStar", V(0.5, 0.5, 0.5), at(CX - 0.1, 2.35 + r * 2, CZ + c * 0.8), C(255, 226, 150), M.Neon, Enum.PartType.Ball); st.CanQuery = false end
end
light(P("StarCabinetGlow", V(0.2, 0.2, 0.2), at(CX - 0.7, 4, CZ), C(255, 220, 150), M.Neon), C(255, 214, 140), 1.2, 9)
P("Chaise", V(5, 1.6, 2.4), at(6, 1.2, 11.2), VEL, M.Fabric); P("ChaiseBack", V(5, 1.8, 0.5), at(6, 2.6, 12.2), VEL, M.Fabric)

-- the ceiling that comes down on his bed (A94): pieces fill the hole over the bed, each with EndCF (where it lands)
-- and Delay; above the hole, the dark floor void and broken joists show once they fall. CaveDust emitters are off.
local cave = Instance.new("Model"); cave.Name = "CeilingCave"; cave.Parent = chunk
local crng = Random.new(94)
for i = 0, 2 do for k = 0, 2 do
  local x, z = -10 + (i - 1) * 7 / 3, (k - 1) * 3
  local p = P("CavePlaster", V(7 / 3 - 0.04, 1, 2.96), at(x, MH + 0.9, z), C(214, 190, 140), M.Plaster, nil, cave)
  p:SetAttribute("EndCF", at(-10 + crng:NextNumber(-2.4, 2.4), 3.6 + crng:NextNumber(0, 1.4), crng:NextNumber(-3.4, 3.4)) * CFrame.Angles(rad(crng:NextNumber(-40, 40)), rad(crng:NextNumber(0, 360)), rad(crng:NextNumber(-40, 40))))
  p:SetAttribute("Delay", crng:NextNumber(0, 0.35))
end end
for _, x in { -12, -8 } do
  local j = P("CaveJoist", V(0.8, 0.9, 9), at(x, MH + 1.9, 0), C(110, 76, 50), M.Wood, nil, cave)
  j:SetAttribute("EndCF", at(x + 1, 4.2, 0.5) * CFrame.Angles(rad(18), rad(x * 2), rad(25))); j:SetAttribute("Delay", 0.15)
end
P("CaveVoid", V(7.4, 0.3, 9.4), at(-10, MH + 3.2, 0), C(18, 14, 12))
for _, z in { -4.2, 4.2 } do P("BrokenJoistStub", V(0.8, 0.9, 1.6), at(-10, MH + 1.9, z) * CFrame.Angles(rad(z > 0 and 14 or -14), 0, 0), C(110, 76, 50), M.Wood) end
local cnp = bed:FindFirstChild("Canopy"); if cnp then cnp.Parent = cave; cnp:SetAttribute("EndCF", at(-10, 3.8, 0.6) * CFrame.Angles(rad(10), 0, rad(-14))); cnp:SetAttribute("Delay", 0.25) end
for _, p in { V(-11, MH + 0.2, -2), V(-9, MH + 0.2, 2) } do
  local a = P("CaveDust", V(3, 0.2, 3), CF(O + V(p.X, Y + p.Y, p.Z)), C(0, 0, 0)); a.Transparency = 1; a.CanQuery = false
  local e = Instance.new("ParticleEmitter"); e.Enabled = false; e.Rate = 0; e.Lifetime = NumberRange.new(1.5, 3); e.Speed = NumberRange.new(1, 4)
  e.SpreadAngle = Vector2.new(60, 60); e.EmissionDirection = Enum.NormalId.Bottom; e.Acceleration = V(0, -3, 0); e.Drag = 1.5
  e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.6), NumberSequenceKeypoint.new(1, 2.4) }); e.Color = ColorSequence.new(C(220, 206, 180))
  e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.35), NumberSequenceKeypoint.new(1, 1) }); e.Parent = a
end
flush()

---------------------------------------------------------------- premium landscaping (zaiyh 2026-12-14: "better landscaping", "needs to be premium")
-- mowed lawn stripes, low box-hedge parterres filled with flowers, gravel paths with gold-edged borders, cypress
-- avenues, cone and spiral topiary, lily ponds, marble gazebos with gold domes, flower urns, lit path lamps
local FLOWERS = { C(196, 64, 82), C(224, 186, 84), C(232, 226, 232), C(140, 90, 170), C(226, 128, 156), C(110, 130, 200) }
local GRAVEL = C(214, 206, 188)
local STEM, LEAF = C(56, 104, 52), C(70, 124, 60)
local function fp(name, size, cf, col, shape) local p = P(name, size, cf, col, M.SmoothPlastic, shape); p.CastShadow = false; p.CanQuery = false; return p end
-- a flower: stem, two leaves, and a head made of petals (tulip / rose / daisy / lavender)
local function flower(x, y, z, kind, col)
  local hgt = rng:NextNumber(0.55, 0.85)
  local yaw = CFrame.Angles(0, rng:NextNumber(0, 6.28), 0)
  local base = at(x, y, z) * yaw
  if kind ~= "lavender" then
    fp("Stem", V(0.06, hgt, 0.06), base * CF(0, hgt / 2, 0), STEM)
    for _, s in { -1, 1 } do fp("Leaf", V(0.26, 0.04, 0.12), base * CF(s * 0.12, hgt * 0.3, 0) * CFrame.Angles(0, 0, s * rad(30)), LEAF) end
  end
  local top = base * CF(0, hgt, 0)
  if kind == "tulip" then
    fp("TulipCup", V(0.24, 0.32, 0.24), top * CF(0, 0.1, 0), col, Enum.PartType.Ball)
    for a = 0, 2 do fp("TulipPetal", V(0.1, 0.26, 0.05), top * CFrame.Angles(0, a * 2.09, 0) * CF(0, 0.2, 0.1) * CFrame.Angles(rad(-12), 0, 0), col) end
  elseif kind == "rose" then
    fp("RoseHead", V(0.3, 0.24, 0.3), top * CF(0, 0.08, 0), col, Enum.PartType.Ball)
    fp("RoseHeart", V(0.16, 0.14, 0.16), top * CF(0, 0.2, 0), col:Lerp(C(60, 10, 20), 0.35), Enum.PartType.Ball)
    for a = 0, 4 do fp("RosePetal", V(0.16, 0.04, 0.12), top * CFrame.Angles(0, a * 1.257, 0) * CF(0, 0.1, 0.15) * CFrame.Angles(rad(25), 0, 0), col:Lerp(C(255, 255, 255), 0.12)) end
  elseif kind == "daisy" then
    for a = 0, 5 do fp("DaisyPetal", V(0.07, 0.03, 0.22), top * CFrame.Angles(0, a * 1.047, 0) * CF(0, 0.02, 0.13) * CFrame.Angles(rad(-10), 0, 0), col) end
    fp("DaisyEye", V(0.12, 0.08, 0.12), top * CF(0, 0.04, 0), C(240, 196, 60), Enum.PartType.Ball)
  else -- lavender: a tuft of thin spikes
    for k = 0, 2 do
      local sp = base * CFrame.Angles(rad(rng:NextNumber(-12, 12)), k * 2.09, 0) * CF(0.06, 0, 0)
      fp("LavStem", V(0.04, hgt, 0.04), sp * CF(0, hgt / 2, 0), STEM)
      for b = 0, 3 do fp("LavBud", V(0.09, 0.11, 0.09), sp * CF(0, hgt + 0.02 + b * 0.1, 0), C(150, 110, 200):Lerp(col, 0.25), Enum.PartType.Ball) end
    end
  end
end
local FKINDS = { "tulip", "rose", "daisy", "lavender" }
local function bed(x, z, w, d, col)
  P("BedEdge", V(w + 0.8, 0.9, d + 0.8), at(x, 0.45, z), C(40, 78, 46), M.Grass)
  for _, s in { -1, 1 } do -- a thin gold kerb round the bed, not a lid
    P("BedEdgeGold", V(w + 0.9, 0.14, 0.14), at(x, 0.92, z + s * (d / 2 + 0.4)), GOLD, M.Foil)
    P("BedEdgeGold", V(0.14, 0.14, d + 0.9), at(x + s * (w / 2 + 0.4), 0.92, z), GOLD, M.Foil)
  end
  P("BedLeaves", V(w, 0.6, d), at(x, 0.55, z), C(58, 104, 54), M.Grass)
  for i = 1, math.floor(w * d / 1.2) do fp("LeafMound", V(0.5, 0.3, 0.5), at(x + rng:NextNumber(-w / 2 + 0.3, w / 2 - 0.3), 0.9, z + rng:NextNumber(-d / 2 + 0.3, d / 2 - 0.3)), C(62, 116, 58), Enum.PartType.Ball) end
  -- one kind per bed, planted in rows like a real formal garden (zaiyh: "more detail on the flowers")
  local kind = FKINDS[rng:NextInteger(1, #FKINDS)]
  local sp = 0.75
  for i = 0, math.floor(w / sp) - 1 do for j = 0, math.floor(d / sp) - 1 do
    if rng:NextNumber() < 0.85 then flower(x - w / 2 + sp / 2 + i * sp + rng:NextNumber(-0.08, 0.08), 0.85, z - d / 2 + sp / 2 + j * sp + rng:NextNumber(-0.08, 0.08), kind, col or FLOWERS[rng:NextInteger(1, #FLOWERS)]) end
  end end
end
local function cypress(x, z, s)
  cylY("CypTrunk", 0.5 * s, 1.4 * s, at(x, 0.7 * s, z), C(80, 60, 44), M.Wood)
  for k = 0, 3 do P("Cypress", V(2.2 - k * 0.45, 3.2, 2.2 - k * 0.45) * s, at(x, (2.6 + k * 1.9) * s, z), C(30, 62, 40), M.Grass, Enum.PartType.Ball) end
end
local function spiral(x, z)
  P("TopiaryPot", V(1.6, 1.2, 1.6), at(x, 0.6, z), C(236, 232, 224), M.SmoothPlastic); P("TopiaryPotRim", V(1.8, 0.2, 1.8), at(x, 1.25, z), GOLD, M.Foil)
  for k = 0, 3 do P("Topiary", V(1.6 - k * 0.3, 1.6 - k * 0.3, 1.6 - k * 0.3), at(x, 2.2 + k * 1.3, z), C(44, 88, 50), M.Grass, Enum.PartType.Ball) end
end
local function pond(x, z, r)
  cylY("PondRim", r * 2 + 1, 0.7, at(x, 0.35, z), C(230, 224, 212), M.SmoothPlastic)
  cylY("PondRimGold", r * 2 + 1.1, 0.2, at(x, 0.6, z), GOLD, M.Foil)
  local wtr = cylY("PondWater", r * 2, 0.2, at(x, 0.66, z), C(34, 80, 100), M.Glass); wtr.Transparency = 0.05
  for i = 1, 6 do local a = rng:NextNumber(0, 6.28); local rr = rng:NextNumber(0.4, r - 0.8); cylY("LilyPad", rng:NextNumber(0.7, 1.1), 0.08, at(x + math.cos(a) * rr, 0.76, z + math.sin(a) * rr), C(70, 130, 70), M.LeafyGrass) end
  for i = 1, 3 do local a = rng:NextNumber(0, 6.28); P("Lily", V(0.35, 0.35, 0.35), at(x + math.cos(a) * (r - 1), 0.9, z + math.sin(a) * (r - 1)), C(246, 190, 210), M.Neon, Enum.PartType.Ball).CanQuery = false end
  local g = P("PondGlow", V(0.4, 0.2, 0.4), at(x, 0.5, z), C(120, 200, 255), M.Neon); g.CanQuery = false; light(g, C(120, 200, 255), 0.8, r * 2 + 2)
end
local function gazebo(x, z)
  cylY("GazeboFloor", 7, 0.6, at(x, 0.5, z), C(230, 224, 212), M.SmoothPlastic)
  for a = 0, 5 do cylY("GazeboColumn", 0.5, 5, at(x + math.cos(a * math.pi / 3) * 3, 3.3, z + math.sin(a * math.pi / 3) * 3), C(240, 236, 228), M.SmoothPlastic) end
  cylY("GazeboRing", 7.2, 0.6, at(x, 6.1, z), GOLD, M.Foil)
  for k = 0, 3 do cylY("GazeboRoof", 7 - k * 1.6, 0.8, at(x, 6.7 + k * 0.7, z), GOLD, M.Foil) end
  P("GazeboTop", V(0.7, 0.7, 0.7), at(x, 9.6, z), GOLD, M.Foil, Enum.PartType.Ball)
  local l = P("GazeboLantern", V(0.6, 0.8, 0.6), at(x, 5.2, z), GOLDL, M.Neon); l.CanQuery = false; lamp(l, C(255, 206, 140), 1.2, 10)
end
local function urn(x, z)
  P("UrnPlinth", V(1.4, 1.4, 1.4), at(x, 0.7, z), C(236, 232, 224), M.SmoothPlastic)
  P("FlowerUrn", V(1.4, 1.2, 1.4), at(x, 2, z), GOLD, M.Foil, Enum.PartType.Ball)
  local uc = FLOWERS[rng:NextInteger(1, #FLOWERS)]
  for i = 1, 7 do flower(x + rng:NextNumber(-0.45, 0.45), 2.4, z + rng:NextNumber(-0.45, 0.45), "rose", uc) end
  for i = 1, 4 do fp("UrnTrail", V(0.25, 0.9, 0.18), at(x, 2.2, z) * CFrame.Angles(0, i * 1.57, 0) * CF(0, -0.2, 0.7) * CFrame.Angles(rad(20), 0, 0), LEAF) end
end
local function pathLamp(x, z)
  P("PathLampPost", V(0.25, 2, 0.25), at(x, 1, z), C(40, 36, 30), M.Metal)
  local g = P("PathLamp", V(0.5, 0.5, 0.5), at(x, 2.2, z), GOLDL, M.Neon, Enum.PartType.Ball); g.CanQuery = false
  if rng:NextNumber() < 0.5 then light(g, C(255, 206, 140), 0.7, 7) end
end

newChunk("LawnStripes") -- mowed stripes: alternate a lighter green across every lawn
for x = -78, 78, 6 do
  for _, zr in { { -98, -14 }, { 14, 98 } } do P("Stripe", V(3, 0.32, zr[2] - zr[1]), at(x, 0.16, (zr[1] + zr[2]) / 2), C(88, 140, 74), M.Grass) end
end
flush()
local MANS = { { -56, -66, 22, 18, 1 }, { 56, -62, 20, 18, 1 }, { -56, 4, 18, 22, 1 }, { 56, 0, 20, 20, -1 }, { -54, 68, 22, 18, -1 }, { 56, 66, 20, 20, -1 } }
for i, mm in MANS do
  newChunk("Garden" .. i)
  local cx, cz, w, d, face = mm[1], mm[2], mm[3], mm[4], mm[5]
  local fz0 = cz + face * (d / 2 + 5.2) -- in front of the steps
  -- gravel drive from the steps to the hedge, gold-edged
  P("Drive", V(4, 0.34, 4.4), at(cx, 0.17, fz0 + face * 2.2), GRAVEL, M.Pebble)
  for _, sx in { -2.1, 2.1 } do P("DriveEdge", V(0.2, 0.3, 4.4), at(cx + sx, 0.3, fz0 + face * 2.2), GOLD, M.Foil) end
  -- parterres either side of the drive: box-hedge frame, a flower fill per side, a spiral topiary at the centre
  for _, sx in { -1, 1 } do
    local bx = cx + sx * (w / 4 + 3.5)
    bed(bx, fz0 + face * 2, w / 2 - 1, 3.2, FLOWERS[(i + (sx > 0 and 1 or 3)) % #FLOWERS + 1])
    spiral(cx + sx * 3.2, fz0 + face * 0.6)
  end
  -- side gardens: one has a lily pond, one a gazebo; flower borders inside the hedges
  local side = (i % 2 == 0) and 1 or -1
  pond(cx - side * (w / 2 + 5), cz, 3)
  gazebo(cx + side * (w / 2 + 5), cz - face * (d / 4))
  for _, sx in { -1, 1 } do bed(cx + sx * (w / 2 + 8), cz + face * (d / 4), 1.4, d * 0.6) end
  -- cypresses at the back corners, path lamps along the drive
  for _, sx in { -1, 1 } do cypress(cx + sx * (w / 2 + 7), cz - face * (d / 2 + 6), rng:NextNumber(1.1, 1.4)) end
  for _, sx in { -2.6, 2.6 } do pathLamp(cx + sx, fz0 + face * 3.8) end
  flush()
end
-- the grand avenue from the gate to the fountain: cypress rows, flower urns, flower beds, path lamps
newChunk("Avenue")
for z = -90, -34, 7 do
  for _, sx in { -1, 1 } do
    if (z // 7) % 2 == 0 then cypress(sx * 9.5, z, 1.0) end
    if (z // 7) % 2 == 0 then urn(sx * 5.2, z + 3.5) else pathLamp(sx * 4.6, z + 3.5) end
  end
end
for _, sx in { -1, 1 } do bed(sx * 13, -62, 2.4, 50) end
-- the open lawns between the gardens: beds and ball topiary along every walk, a lily pond at each crossing
for _, zc in { -40, 40 } do
  for x = -70, 70, 14 do if math.abs(x) > 10 and math.abs(x - 40) > 4 and math.abs(x + 40) > 4 then
    for _, sz in { -1, 1 } do bed(x, zc + sz * 4.6, 8, 1.8); P("BallTopiary", V(2, 2, 2), at(x + 5.5, 1.2, zc + sz * 4.6), C(44, 88, 50), M.Grass, Enum.PartType.Ball) end
  end end
end
for _, xc in { -40, 40 } do
  for z = -84, 84, 14 do if math.abs(z) > 16 and math.abs(z - 40) > 4 and math.abs(z + 40) > 4 then
    for _, sx in { -1, 1 } do bed(xc + sx * 4.6, z, 1.8, 8) end
    cypress(xc + 4.6, z + 6, 0.9); cypress(xc - 4.6, z + 6, 0.9)
  end end
  for _, zc in { -40, 40 } do pond(xc, zc, 2.2) end
end
-- a ring of flower beds round the fountain
for a = 0, 7 do bed(math.cos(a * math.pi / 4) * 10, -26 + math.sin(a * math.pi / 4) * 10, 2.4, 2.4, FLOWERS[a % #FLOWERS + 1]) end
flush()

root.Parent = town
local cnt, lights = 0, 0
for _, d in root:GetDescendants() do if d:IsA("BasePart") then cnt += 1 elseif d:IsA("Light") then lights += 1 end end
return "Upper built: " .. cnt .. " parts, " .. lights .. " lights"
