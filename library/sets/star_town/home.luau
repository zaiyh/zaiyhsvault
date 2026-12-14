-- HOME (Star Gap): the kid's Lower Town room. The plank ceiling is Upper Town's floor (gold light leaks through the
-- cracks, dust falls when people walk above), a chalk tally wall "STARS", a window looking up at the deck's underside,
-- Dad's lamplighter pole, a candle and a string of tin lanterns. Poor but loved: patched, bare, warm.
-- Film-set style like library/sets/living_room: open to +Z, origin O, floor top y = 0. Rebuilds workspace.SetHome.
-- Driver hooks: Tally marks carry attribute N (1..31: hide N > count to show fewer); "Dust" emitters are off (Emit them);
-- "MorningSun" SpotLight is off (the morning variant turns it on with mood "homeday").
local O = Vector3.new(13000, 0, 0)
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C, M = Color3.fromRGB, Enum.Material
local old = workspace:FindFirstChild("SetHome"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetHome"
local rng = Random.new(31)
local function P(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.Plastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or root; return p
end
local function at(x, z, y) return O + V(x, y or 0, z) end
local function light(part, col, b, r, sh) local l = Instance.new("PointLight"); l.Color = col; l.Brightness = b; l.Range = r; l.Shadows = sh or false; l.Parent = part; return l end
local function lamp(part, col, b, r, sh) light(part, col, b, r, sh); return light(part, col, b * 0.3, math.min(60, r * 3)) end
local function cyl(parent, name, d, h, cf, color, mat) return P(parent, name, V(h, d, d), cf * CFrame.Angles(0, 0, rad(90)), color, mat, Enum.PartType.Cylinder) end
local function text(part, face, s, color, font)
  local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 60
  g.LightInfluence = 0.7; g.Parent = part
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = s
  t.Font = font or Enum.Font.PermanentMarker; t.TextScaled = true; t.TextColor3 = color; t.Parent = g; return t
end

-- palette: faded warm browns (Lower Town), chalk white, one cool window
local wall, wallPatch, plank, plankD = C(112, 98, 84), C(96, 82, 70), C(112, 80, 54), C(82, 58, 40)   -- grey-brown, darker patches: cream walls read as a tidy flat
local floorC, cloth, blanket, tin = C(104, 76, 52), C(120, 96, 80), C(118, 72, 62), C(150, 146, 136)
local chalk, slate, flame, warm = C(236, 232, 220), C(54, 58, 60), C(255, 196, 110), C(255, 190, 120)
local W, D, H = 28, 18, 10

-- shell
P(root, "Floor", V(W, 1, D + 6), CF(at(0, 3, -0.5)), floorC, M.WoodPlanks)
P(root, "Left", V(1, H, D), CF(at(-W / 2, 0, H / 2)), wall)
P(root, "Right", V(1, H, D), CF(at(W / 2, 0, H / 2)), wall)
-- back wall: doorway x -11..-7 (y 0..7.5), window x 2..10 (y 3.5..8.5)
local back = Instance.new("Model"); back.Name = "BackWall"; back.Parent = root
P(back, "B1", V(3, H, 1), CF(at(-12.5, -D / 2, H / 2)), wall)
P(back, "B2", V(9, H, 1), CF(at(-2.5, -D / 2, H / 2)), wall)
P(back, "B3", V(4, H, 1), CF(at(12, -D / 2, H / 2)), wall)
P(back, "OverDoor", V(4, H - 7.5, 1), CF(at(-9, -D / 2, 7.5 + (H - 7.5) / 2)), wall)
P(back, "UnderWin", V(8, 3.5, 1), CF(at(6, -D / 2, 1.75)), wall)
P(back, "OverWin", V(8, H - 8.5, 1), CF(at(6, -D / 2, 8.5 + (H - 8.5) / 2)), wall)
-- patches and nailed boards: a poor house mended many times
-- (patches and stains both read as cut-out shapes on a plain wall: the boards carry the poverty instead)
for _, s in { { 4, 2.5 }, { -4, 7.8 } } do
  P(root, "Board", V(0.14, 0.7, 3.6), CF(at(W / 2 - 0.57, s[1], s[2])) * CFrame.Angles(rad(8), 0, 0), plank, M.Wood)
end
-- skirting and a dado plank all round (the lines that make a room read as a room)
P(root, "Skirt", V(W - 1, 0.5, 0.2), CF(at(0, -D / 2 + 0.6, 0.25)), plankD, M.Wood)
for _, s in { -1, 1 } do
  P(root, "Skirt", V(0.2, 0.5, D - 1), CF(at(s * (W / 2 - 0.6), 0, 0.25)), plankD, M.Wood)
  P(root, "Dado", V(0.25, 0.3, D - 1), CF(at(s * (W / 2 - 0.6), 0, 3.4)), plankD, M.Wood)
end

-- rough boards on the lower walls (vertical planks, uneven tones), up to the dado
local function boards(x0, x1, zc, xc, alongZ)
  local t = x0
  while t < x1 - 0.1 do
    local w = math.min(rng:NextNumber(0.9, 1.4), x1 - t); local c = plank:Lerp(plankD, rng:NextNumber(0.1, 0.8))
    if alongZ then P(root, "WallBoard", V(0.15, 3.3, w - 0.06), CF(at(xc, t + w / 2, 1.75)), c, M.Wood)
    else P(root, "WallBoard", V(w - 0.06, 3.3, 0.15), CF(at(t + w / 2, zc, 1.75)), c, M.Wood) end
    t += w
  end
end
boards(-13.5, -11, -D / 2 + 0.58); boards(-7, 13.5, -D / 2 + 0.58)
boards(-D / 2 + 0.6, D / 2, nil, -W / 2 + 0.58, true); boards(-D / 2 + 0.6, D / 2, nil, W / 2 - 0.58, true)

-- the ceiling: Upper Town's floor. Planks along X on joists along Z; gold light leaks through the cracks
local ceil = Instance.new("Model"); ceil.Name = "Ceiling"; ceil.Parent = root
local z = -D / 2
while z < D / 2 - 0.1 do
  local w = rng:NextNumber(1.3, 1.9); w = math.min(w, D / 2 - z)
  local c = plank:Lerp(plankD, rng:NextNumber(0, 0.6))
  P(ceil, "CeilPlank", V(W, 0.5, w - 0.12), CF(at(0, z + w / 2, H + 0.25)), c, M.Wood)
  if rng:NextNumber() < 0.45 and z > -D / 2 + 1 then   -- a crack lit from above
    local g = P(ceil, "CeilCrack", V(rng:NextNumber(6, 18), 0.1, 0.1), CF(at(rng:NextNumber(-6, 6), z, H + 0.45)), C(255, 200, 120), M.Neon)
    g.CastShadow = false
  end
  z += w
end
for x = -12, 12, 4 do P(ceil, "Joist", V(0.8, 1.1, D), CF(at(x, 0, H - 0.3)), plankD, M.Wood) end
P(ceil, "UpperFloor", V(W + 2, 0.4, D + 2), CF(at(0, 0, H + 0.75)), C(180, 140, 70))   -- the gold floor above the cracks
for i, p in { V(-6, H - 0.9, -2), V(3, H - 0.9, 3), V(8, H - 0.9, -5) } do   -- dust that falls when they walk above
  local a = P(ceil, "Dust", V(3, 0.2, 3), CF(O + p), C(0, 0, 0)); a.Transparency = 1; a.CanQuery = false; a.CanCollide = false
  local e = Instance.new("ParticleEmitter"); e.Enabled = false; e.Rate = 0; e.Lifetime = NumberRange.new(1.5, 2.5)
  e.Speed = NumberRange.new(0.5, 1.5); e.EmissionDirection = Enum.NormalId.Bottom; e.Acceleration = V(0, -4, 0)
  e.Size = NumberSequence.new(0.12, 0.05); e.Color = ColorSequence.new(C(210, 196, 170)); e.LightInfluence = 1
  e.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.2), NumberSequenceKeypoint.new(1, 1) }); e.Parent = a
end

-- doorway: frame, a dark hall beyond with a little warm spill
for _, s in { { V(0.5, 7.5, 1.2), at(-11, -D / 2, 3.75) }, { V(0.5, 7.5, 1.2), at(-7, -D / 2, 3.75) }, { V(4.5, 0.5, 1.2), at(-9, -D / 2, 7.75) } } do
  P(root, "DoorFrame", s[1], CF(s[2]), plankD, M.Wood)
end
P(root, "Hall", V(5, H, 6), CF(at(-9, -D / 2 - 3.5, H / 2)), C(60, 48, 40))
P(root, "HallFloor", V(4, 0.2, 6), CF(at(-9, -D / 2 - 3.5, 0.1)), C(70, 54, 40), M.Wood)
local hl = P(root, "HallGlow", V(0.4, 0.4, 0.4), CF(at(-9, -D / 2 - 5, 6)), flame, M.Neon); lamp(hl, warm, 0.8, 8)

-- window: rough frame, cross bars, a rag curtain; outside the deck's underside high above and the house opposite
for _, s in { { V(8.6, 0.5, 1.2), at(6, -D / 2, 3.25) }, { V(8.6, 0.5, 1.2), at(6, -D / 2, 8.75) }, { V(0.5, 5.6, 1.2), at(1.85, -D / 2, 6) }, { V(0.5, 5.6, 1.2), at(10.15, -D / 2, 6) }, { V(0.25, 5, 0.3), at(6, -D / 2, 6) }, { V(8, 0.25, 0.3), at(6, -D / 2, 6) } } do
  P(root, "WinFrame", s[1], CF(s[2]), plankD, M.Wood)
end
P(root, "Sill", V(9, 0.3, 1.6), CF(at(6, -D / 2 + 0.6, 3.4)), plank, M.Wood)
P(root, "Curtain", V(2.6, 5.4, 0.15), CF(at(2.6, -D / 2 + 0.75, 6)), cloth, M.Fabric)
P(root, "CurtainRod", V(10, 0.15, 0.15), CF(at(6, -D / 2 + 0.8, 8.9)), tin, M.Metal)
local out = Instance.new("Model"); out.Name = "Outside"; out.Parent = root
P(out, "DeckUnder", V(160, 3, 120), CF(at(0, -D / 2 - 70, 20)), C(58, 62, 66), M.Concrete)
for zz = -D / 2 - 14, -D / 2 - 120, -9 do P(out, "DeckBeam", V(160, 1.6, 1.2), CF(at(0, zz, 17.7)), C(70, 52, 38), M.Wood) end
for _, x in { -30, 18, 60 } do cyl(out, "Stilt", 6, 20, CF(at(x, -D / 2 - 40 - (x % 7), 9)), C(96, 96, 100), M.Slate) end
for i, x in { -24, -8, 8, 24, 40 } do
  for _, zz in { -D / 2 - 22, -D / 2 - 48 } do
    P(out, "HangCord", V(0.08, 3, 0.08), CF(at(x, zz, 16)), C(30, 30, 30))
    local g = P(out, "HangLantern", V(0.7, 0.9, 0.7), CF(at(x, zz, 14)), C(255, 200, 120), M.Neon); g.CastShadow = false
    if i % 2 == 0 then light(g, warm, 1.4, 22) end   -- lights the deck's underside so the window shows it
  end
end
P(out, "HouseOpp", V(40, 7, 1), CF(at(6, -D / 2 - 30, 3.5)), C(92, 80, 70), M.Brick)
for i, x in { -6, 6, 18 } do
  local w = P(out, "OppWindow", V(2.4, 3, 0.2), CF(at(x, -D / 2 - 29.4, 3.5)), C(196, 128, 62), M.Neon); w.CastShadow = false
end
P(out, "Street", V(60, 0.3, 14), CF(at(6, -D / 2 - 8, 0)), C(100, 96, 90), M.Plastic)
local sun = P(root, "MorningSunSrc", V(1, 1, 1), CF(at(6, -D / 2 - 6, 9)) * CFrame.Angles(rad(-30), 0, 0), C(0, 0, 0)); sun.Transparency = 1; sun.CanQuery = false
local ms = Instance.new("SpotLight"); ms.Name = "MorningSun"; ms.Face = Enum.NormalId.Front; ms.Angle = 50; ms.Range = 40; ms.Brightness = 3
ms.Color = C(200, 214, 240); ms.Shadows = true; ms.Enabled = false; ms.Parent = sun
sun.CFrame = CF(sun.Position, sun.Position + V(0, -0.4, 1))

-- the chalk wall (left): a dark scrubbed patch, "STARS", and the tally: 31 marks in fives
local board = P(root, "ChalkWall", V(0.12, 5.6, 10), CF(at(-W / 2 + 0.56, -2.5, 6)), slate)
local head = P(root, "ChalkHead", V(0.05, 1.3, 4.5), CF(at(-W / 2 + 0.64, -2.5, 8.1)), slate); head.Transparency = 1
text(head, Enum.NormalId.Right, "STARS", chalk)
local n = 0
for g = 0, 6 do
  local row, col = g // 4, g % 4
  local gz, gy = 1.4 - col * 2.4, 6.6 - row * 2.2
  for k = 0, 4 do
    n += 1; if n > 31 then break end
    local mk
    if k < 4 then
      mk = P(root, "Tally", V(0.05, 1.3, 0.12), CF(at(-W / 2 + 0.64, gz - k * 0.38, gy)) * CFrame.Angles(rad(rng:NextNumber(-5, 5)), 0, 0), chalk)
    else
      mk = P(root, "Tally", V(0.05, 0.12, 1.8), CF(at(-W / 2 + 0.64, gz - 0.57, gy)) * CFrame.Angles(rad(35), 0, 0), chalk)
    end
    mk:SetAttribute("N", n); mk.CastShadow = false
  end
end
P(root, "ChalkStub", V(0.3, 0.3, 0.8), CF(at(-W / 2 + 0.8, 1, 3.3)), chalk)
P(root, "ChalkLedge", V(0.5, 0.15, 6), CF(at(-W / 2 + 0.75, -2.5, 3.1)), plank, M.Wood)

-- table and chairs (left of centre): the candle is the room's key light
local tbl = Instance.new("Model"); tbl.Name = "Table"; tbl.Parent = root
P(tbl, "TableTop", V(6, 0.35, 3.6), CF(at(-3, -1, 3.1)), plank, M.Wood)
for _, s in { { -2.6, -1.5 }, { 2.6, -1.5 }, { -2.6, 1.5 }, { 2.6, 1.5 } } do P(tbl, "TableLeg", V(0.35, 2.9, 0.35), CF(at(-3 + s[1], -1 + s[2], 1.45)), plankD, M.Wood) end
local function chair(x, zc, yaw)
  local ch = Instance.new("Model"); ch.Name = "Chair"; ch.Parent = root
  local base = CF(at(x, zc, 0)) * CFrame.Angles(0, rad(yaw), 0)
  P(ch, "Seat", V(2, 0.25, 2), base * CF(0, 1.9, 0), plank, M.Wood)
  for _, s in { { -0.8, -0.8 }, { 0.8, -0.8 }, { -0.8, 0.8 }, { 0.8, 0.8 } } do P(ch, "Leg", V(0.22, 1.9, 0.22), base * CF(s[1], 0.95, s[2]), plankD, M.Wood) end
  P(ch, "ChairBack", V(2, 2.2, 0.22), base * CF(0, 3.1, -0.9), plank, M.Wood)
end
chair(-6.5, -1, 90); chair(0.5, 1.2, -100)
local cb = P(root, "CandleDish", V(0.9, 0.1, 0.9), CF(at(-3.4, -1.3, 3.33)), tin, M.Metal, Enum.PartType.Cylinder)
cb.CFrame = CF(at(-3.4, -1.3, 3.33)) * CFrame.Angles(0, 0, rad(90))
cyl(root, "Candle", 0.35, 0.9, CF(at(-3.4, -1.3, 3.83)), C(236, 222, 190))
local fl = P(root, "CandleFlame", V(0.18, 0.32, 0.18), CF(at(-3.4, -1.3, 4.45)), flame, M.Neon); fl.CastShadow = false
lamp(fl, warm, 2.2, 14, true)
for i, s in { { -1.6, -0.2 }, { -4.6, -1.8 } } do cyl(root, "TinCup", 0.45, 0.55, CF(at(s[1], s[2], 3.55)), tin, M.Metal) end
P(root, "Bread", V(1, 0.45, 0.6), CF(at(-2.2, -2, 3.5)), C(176, 124, 70))

-- the kid's cot against the right wall, a patched blanket, a pillow, a crate for a nightstand
local bed = Instance.new("Model"); bed.Name = "Cot"; bed.Parent = root
P(bed, "CotFrame", V(3.4, 1.2, 7), CF(at(11.8, -4.5, 0.9)), plankD, M.Wood)
P(bed, "Mattress", V(3.1, 0.5, 6.7), CF(at(11.8, -4.5, 1.75)), C(170, 156, 130), M.Fabric)
P(bed, "Blanket", V(3.3, 0.25, 4.6), CF(at(11.7, -3.4, 2.1)), blanket, M.Fabric)
P(bed, "BlanketPatch", V(1.2, 0.05, 1.1), CF(at(11.2, -2.6, 2.25)), C(84, 96, 110), M.Fabric)
P(bed, "Pillow", V(2.4, 0.6, 1.4), CF(at(11.8, -7.2, 2.2)), C(196, 186, 164), M.Fabric)
P(root, "Crate", V(2, 2, 2), CF(at(11.8, 0.6, 1)), plank, M.Wood)
P(root, "TinBox", V(1, 0.6, 0.7), CF(at(11.6, 0.4, 2.3)), C(120, 110, 90), M.Metal)

-- Dad's lamplighter pole leaning by the door: long, a brass hook and a little wick cage at the top
local pole = Instance.new("Model"); pole.Name = "LamplighterPole"; pole.Parent = root
local pc = CF(at(-5.6, -D / 2 + 1, 4.6)) * CFrame.Angles(rad(-8), 0, rad(6))
P(pole, "Pole", V(0.25, 9, 0.25), pc, plank, M.Wood)
P(pole, "PoleHook", V(0.15, 0.9, 0.15), pc * CF(0.25, 4.6, 0) * CFrame.Angles(0, 0, rad(-40)), C(184, 140, 64), M.Metal)
P(pole, "PoleCage", V(0.45, 0.6, 0.45), pc * CF(0, 4.3, 0), C(184, 140, 64), M.Metal)
P(root, "Coat", V(1.6, 3.2, 0.5), CF(at(-12.6, -D / 2 + 0.9, 5)), C(70, 74, 86), M.Fabric)
P(root, "CoatPeg", V(0.15, 0.15, 0.5), CF(at(-12.6, -D / 2 + 0.7, 6.7)), plankD, M.Wood)

-- string of tin lanterns across the room under the joists
local s0, s1 = at(-13, -6, 9), at(13, 4, 9)
for i = 0, 7 do
  local t = i / 7; local p = s0:Lerp(s1, t) - V(0, math.sin(t * math.pi) * 1.4, 0)
  P(root, "TinLanternCap", V(0.6, 0.16, 0.6), CF(p + V(0, 0.33, 0)), tin, M.Metal); P(root, "TinLanternBase", V(0.6, 0.1, 0.6), CF(p - V(0, 0.32, 0)), tin, M.Metal)
  local g = P(root, "TinLanternGlow", V(0.42, 0.52, 0.42), CF(p), flame, M.Neon); g.CastShadow = false
  if i % 2 == 1 then light(g, warm, 0.9, 10) end
end
for i = 0, 13 do
  local t0, t1 = i / 14, (i + 1) / 14
  local a = s0:Lerp(s1, t0) - V(0, math.sin(t0 * math.pi) * 1.4, 0) + V(0, 0.35, 0)
  local b = s0:Lerp(s1, t1) - V(0, math.sin(t1 * math.pi) * 1.4, 0) + V(0, 0.35, 0)
  P(root, "LanternString", V(0.05, 0.05, (b - a).Magnitude), CF((a + b) / 2, b), C(40, 36, 30)).CastShadow = false
end

-- shelves of crates on the back wall, jars and a pot; a bucket, a broom, a rag rug; foreground pieces
for i, s in { { -4.5, 2.2 }, { -1.5, 2.2 }, { -3, 4.4 } } do P(root, "ShelfCrate", V(2.8, 2.1, 1.4), CF(at(s[1], -D / 2 + 1.2, s[2] - 1.05)), plank:Lerp(plankD, i * 0.2), M.Wood) end
for i, x in { -5.3, -4.4, -1.9, -0.9 } do cyl(root, "Jar", 0.5, 0.8, CF(at(x, -D / 2 + 1.2, 2.6)), C(150, 170, 160), M.Glass).Transparency = 0.3 end
cyl(root, "Pot", 1.2, 0.9, CF(at(-3, -D / 2 + 1.2, 4.9)), C(60, 58, 56), M.Metal)
cyl(root, "Bucket", 1.3, 1.3, CF(at(-12.4, 6, 0.65)), tin, M.Metal)
P(root, "Broom", V(0.18, 5, 0.18), CF(at(13, 6.5, 2.5)) * CFrame.Angles(rad(10), 0, rad(-8)), plank, M.Wood)
P(root, "BroomHead", V(1, 1, 0.4), CF(at(12.7, 6.9, 0.5)), C(176, 150, 96), M.Fabric)
P(root, "RagRug", V(7, 0.06, 4.5), CF(at(-3, 2.5, 0.03)), C(126, 84, 66), M.Fabric)
P(root, "RagRugInner", V(5.4, 0.07, 3), CF(at(-3, 2.5, 0.04)), C(96, 104, 112), M.Fabric)
P(root, "FrontCrate", V(2.2, 1.8, 2.2), CF(at(-11.5, 7.4, 0.9)) * CFrame.Angles(0, rad(12), 0), plank, M.Wood)

root.Parent = workspace
local parts, lights = 0, 0
for _, d in root:GetDescendants() do if d:IsA("BasePart") then parts += 1 elseif d:IsA("Light") then lights += 1 end end
return string.format("SetHome built: %d parts, %d lights, %d tally marks", parts, lights, math.min(n, 31))
