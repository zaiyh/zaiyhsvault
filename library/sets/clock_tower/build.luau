-- Clock tower, built the Old Souls way (zaiyh 2026-12-14 on Star Gap V2: "the clock in the upper town needs more detail").
-- Stone plinth, quoined plaster shaft, gold string courses, arched lit windows, four round clock faces (rim, 12 ticks,
-- XII/III/VI/IX, hands, hub, backlight), an open belfry with a bell, a balustrade, a stepped slate roof, a gold star finial.
-- Set the three values below; rebuilds <PARENT>.<NAME>. Base centre on the ground = O. Footprint 10 x 10, height ~56.
local O = Vector3.new(12030, 31, -74)
local PARENT, NAME = workspace.StarTown.Upper, "Tower"
local TIME = { h = 11, m = 58 }            -- what the clock says

local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C, M = Color3.fromRGB, Enum.Material
local old = PARENT:FindFirstChild(NAME); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = NAME
local function P(name, size, cf, color, mat, shape, parent)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true; p.CastShadow = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or root; return p
end
local function at(x, y, z) return CF(O + V(x, y, z)) end
local function side(a, y, d) return CF(O) * CFrame.Angles(0, rad(a), 0) * CF(0, y, -d) end   -- on the face that looks along -Z after yaw a
local function disc(name, dia, th, cf, color, mat) return P(name, V(th, dia, dia), cf * CFrame.Angles(0, rad(90), 0), color, mat, Enum.PartType.Cylinder) end
local function light(part, col, b, r, kind) local l = Instance.new(kind or "PointLight"); l.Color = col; l.Brightness = b; l.Range = r; l.Parent = part; return l end

local stone, stoneDk, plaster, gold = C(150, 146, 138), C(96, 92, 88), C(206, 192, 166), C(222, 176, 72)
local slate, glass, dark, cream, warm = C(58, 66, 86), C(40, 46, 60), C(30, 26, 24), C(250, 238, 212), C(255, 214, 150)

-- plinth and steps
P("Plinth", V(10, 3, 10), at(0, 1.5, 0), stone, M.Cobblestone)
P("Step", V(11, 0.6, 11), at(0, 0.3, 0), stoneDk, M.Slate)
P("PlinthCap", V(10.4, 0.5, 10.4), at(0, 3.25, 0), stoneDk)
-- shaft y 3.5..30 with corner quoins (alternating long/short stones, the classic tower corner)
P("Shaft", V(8, 26.5, 8), at(0, 16.75, 0), plaster, M.Plaster)
for i = 0, 12 do
  local y, long = 4.5 + i * 2, i % 2 == 0
  for _, s in { { 1, 1 }, { 1, -1 }, { -1, 1 }, { -1, -1 } } do
    local w = long and 1.8 or 1.1
    P("Quoin", V(w, 0.9, long and 1.1 or 1.8), at(s[1] * (4.1 - w / 2 + 0.15), y, s[2] * (4.1 - (long and 1.1 or 1.8) / 2 + 0.15)), stone, M.Slate)
  end
end
for _, y in { 3.6, 15, 29.8 } do P("Course", V(8.8, 0.6, 8.8), at(0, y, 0), gold, M.Foil) end
-- door on the front (-Z) and arched windows on every face, the lower ones lit
local door = P("Door", V(2.6, 4.2, 0.3), side(0, 5.6, 4.05), C(92, 58, 34), M.WoodPlanks)
P("DoorArch", V(3.4, 0.5, 0.4), side(0, 7.9, 4.1), stone)
for a = 0, 270, 90 do
  for _, wy in { 10, 21.5 } do
    if not (a == 0 and wy == 10) then
      local lit = wy == 10
      local g = P("Window", V(1.6, 3, 0.2), side(a, wy, 4.02), lit and warm or glass, lit and M.Neon or M.Glass)
      if lit then g.Transparency = 0.15 else g.Reflectance = 0.2 end
      disc("WinTop", 1.6, 0.2, side(a, wy + 1.5, 4.02), lit and warm or glass, lit and M.Neon or M.Glass)
      P("Mullion", V(0.15, 3.6, 0.25), side(a, wy + 0.2, 4.08), dark)
      P("Frame", V(2.2, 0.3, 0.4), side(a, wy - 1.65, 4.1), stone)   -- sill
      P("FrameL", V(0.3, 3.4, 0.35), side(a, wy, 4.08) * CF(-0.95, 0, 0), stone)
      P("FrameR", V(0.3, 3.4, 0.35), side(a, wy, 4.08) * CF(0.95, 0, 0), stone)
      P("Keystone", V(0.5, 0.6, 0.35), side(a, wy + 2.5, 4.08), stone)
    end
  end
end
-- clock stage y 30..40.5: a wider block with a cornice, a round face on each side
P("ClockStage", V(8.8, 10.5, 8.8), at(0, 35.25, 0), plaster, M.Plaster)
P("Cornice", V(9.8, 0.8, 9.8), at(0, 40.9, 0), stone)
P("CorniceGold", V(9.4, 0.3, 9.4), at(0, 40.35, 0), gold, M.Foil)
local hh = (TIME.h % 12 + TIME.m / 60) * 30
for a = 0, 270, 90 do
  local c = side(a, 35.2, 4.4)
  disc("ClockRim", 6.6, 0.35, c, gold, M.Foil)
  disc("ClockRimDark", 6.1, 0.4, c * CF(0, 0, -0.03), dark)
  local face = disc("ClockFace", 5.7, 0.45, c * CF(0, 0, -0.06), cream, M.SmoothPlastic)
  light(face, warm, 1.4, 9, "SurfaceLight").Face = Enum.NormalId.Right   -- the cylinder's +X end points out after the turn
  for k = 0, 11 do
    local ang = rad(k * 30)
    local big = k % 3 == 0
    P("Tick", V(big and 0.3 or 0.15, big and 0.7 or 0.45, 0.1), c * CF(math.sin(ang) * 2.35, math.cos(ang) * 2.35, -0.3) * CFrame.Angles(0, 0, -ang), dark)
  end
  for k, s in { [0] = "XII", [3] = "III", [6] = "VI", [9] = "IX" } do
    local ang = rad(k * 30)
    local tp = P("Numeral", V(0.9, 0.6, 0.05), c * CF(math.sin(ang) * 1.65, math.cos(ang) * 1.65, -0.3), cream)
    tp.Transparency = 1
    local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Front; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 80; g.Parent = tp
    local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = s
    t.Font = Enum.Font.Garamond; t.TextScaled = true; t.TextColor3 = dark; t.Parent = g
  end
  local mm = TIME.m * 6
  P("HourHand", V(0.28, 1.5, 0.08), c * CF(0, 0, -0.34) * CFrame.Angles(0, 0, -rad(hh)) * CF(0, 0.65, 0), dark)
  P("MinuteHand", V(0.18, 2.2, 0.08), c * CF(0, 0, -0.38) * CFrame.Angles(0, 0, -rad(mm)) * CF(0, 1.0, 0), dark)
  disc("Hub", 0.45, 0.15, c * CF(0, 0, -0.42), gold, M.Foil)
end
-- belfry y 41.3..48.5: four corner piers, open arches, a bell and its lantern
for _, s in { { 1, 1 }, { 1, -1 }, { -1, 1 }, { -1, -1 } } do P("Pier", V(1.6, 7.2, 1.6), at(s[1] * 3.6, 44.9, s[2] * 3.6), plaster, M.Plaster) end
for a = 0, 270, 90 do
  P("ArchHead", V(5.6, 1.4, 0.8), side(a, 47.8, 3.6), plaster, M.Plaster)
  P("Rail", V(5.6, 0.25, 0.3), side(a, 42.8, 3.7), dark)
  for i = -2, 2 do P("Baluster", V(0.2, 1.4, 0.2), side(a, 42.1, 3.7) * CF(i * 1.1, 0, 0), dark) end
end
P("BelfryFloor", V(8.2, 0.4, 8.2), at(0, 41.5, 0), stoneDk)
local bell = P("Bell", V(2.4, 2.6, 2.4), at(0, 44.6, 0), gold, M.Foil, Enum.PartType.Ball)
P("BellLip", V(2.8, 0.4, 2.8), at(0, 43.6, 0), gold, M.Foil, Enum.PartType.Ball)
P("Yoke", V(5.2, 0.4, 0.4), at(0, 46.4, 0), dark)
light(P("Lantern", V(0.6, 0.8, 0.6), at(0, 47.4, 0), warm, M.Neon), warm, 2, 14)
-- top: cornice, corner urns, stepped slate roof with gold bands, spire and star finial
P("TopCornice", V(9.4, 0.8, 9.4), at(0, 48.9, 0), stone)
for _, s in { { 1, 1 }, { 1, -1 }, { -1, 1 }, { -1, -1 } } do
  P("Urn", V(0.9, 1.1, 0.9), at(s[1] * 4.1, 49.85, s[2] * 4.1), gold, M.Foil, Enum.PartType.Ball)
end
local y = 49.3
for i, w in { 8.2, 6.8, 5.4, 4.0, 2.6 } do
  P("Roof", V(w, 1.5, w), at(0, y + 0.75, 0), slate, M.Slate); y += 1.5
  if i < 5 then P("RoofBand", V(w + 0.2, 0.2, w + 0.2), at(0, y - 0.05, 0), gold, M.Foil) end
end
P("Spire", V(0.4, 5, 0.4), at(0, y + 2.5, 0), gold, M.Foil)
disc("SpireBall", 0.9, 0.9, at(0, y + 1, 0), gold, M.Foil).Shape = Enum.PartType.Ball
for k = 0, 4 do   -- five-point star finial
  P("StarPoint", V(0.35, 1.3, 0.25), at(0, y + 5.8, 0) * CFrame.Angles(0, 0, rad(k * 72)) * CF(0, 0.55, 0), gold, M.Neon)
end
root.Parent = PARENT
return #root:GetDescendants() .. " parts, top y " .. (O.Y + y + 6.5)
