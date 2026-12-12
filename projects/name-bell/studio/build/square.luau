-- Name Bell: the bell square with its tower (exterior, stair shaft inside, open belfry = the bell chamber).
-- Rebuildable: deletes and rebuilds workspace.NB_Square. Origin O; north (-Z) is the tower, the mountain beyond it.
-- Kit pieces from ServerStorage.SetKit: pivot at the bottom, front faces +Z of the CFrame given to PivotTo.
local SS = game.ServerStorage
local KIT = SS.SetKit
local O = Vector3.new(6000, 0, 0)
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material

local root = workspace:FindFirstChild("NB_Square"); if root then root:Destroy() end
root = Instance.new("Model"); root.Name = "NB_Square"
local function folder(n) local f = Instance.new("Folder"); f.Name = n; f.Parent = root; return f end
local function P(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent; return p
end
local function kit(name, parent, cf, scale)
  local m = KIT[name]:Clone(); if scale then m:ScaleTo(m:GetScale() * scale) end
  m:PivotTo(cf); m.Parent = parent; return m
end
local rng = Random.new(7)
local function at(x, z, y) return O + V(x, y or 0, z) end
-- yaw so the kit's front (+Z of its frame) looks toward (tx, tz)
local function face(x, z, tx, tz, y) return CFrame.lookAt(at(x, z, y), at(tx, tz, y)) * CFrame.Angles(0, math.pi, 0) end

---------------------------------------------------------------- ground
local G = folder("Ground")
P(G, "Square", V(96, 1, 96), CF(at(0, 4, -0.5)), C(132, 124, 114), M.Cobblestone)
-- worn paving rings and a lighter path to the tower door
for i = 1, 3 do P(G, "Ring" .. i, V(1.2, 1, 30 + i * 18), CF(at(0, 6, -0.45)) * CFrame.Angles(0, rad(i * 31), 0), C(150, 141, 128), M.Cobblestone) end
P(G, "Path", V(8, 1, 40), CF(at(0, -22, -0.42)), C(158, 148, 134), M.Slate)
-- streets leaving the square between the houses, then grass
for _, s in { { 0, 70, 10, 50 }, { 70, 4, 50, 10 }, { -70, 4, 50, 10 } } do
  P(G, "Street", V(s[3], 1, s[4]), CF(at(s[1], s[2], -0.48)), C(120, 112, 102), M.Cobblestone)
end
P(G, "Grass", V(700, 1, 700), CF(at(0, -60, -0.6)), C(88, 118, 62), M.Grass)
task.wait()

---------------------------------------------------------------- tower
-- 18 x 18 stone tower, walls 1.6 thick, hollow (stair shaft), door on the square side (+Z), belfry 48..62 open arches
local T = folder("Tower")
local TX, TZ, TW, TH, WT = 0, -36, 18, 48, 1.6
local stone, stone2 = C(150, 142, 130), C(124, 116, 106)
local function wallPiece(name, size, x, y, z) return P(T, name, size, CF(at(TX + x, TZ + z, y)), rng:NextNumber() < 0.5 and stone or stone2, M.Brick) end
-- four walls in courses, with a door gap on the south face and slit windows
for y = 0, TH - 4, 4 do
  local h = 4
  wallPiece("N", V(TW, h, WT), 0, y + h / 2, -TW / 2 + WT / 2)
  wallPiece("E", V(WT, h, TW), TW / 2 - WT / 2, y + h / 2, 0)
  wallPiece("W", V(WT, h, TW), -TW / 2 + WT / 2, y + h / 2, 0)
  if y < 8 then   -- door gap 5 wide x 8 high
    wallPiece("S", V((TW - 5) / 2, h, WT), -(TW / 2 - (TW - 5) / 4), y + h / 2, TW / 2 - WT / 2)
    wallPiece("S", V((TW - 5) / 2, h, WT), (TW / 2 - (TW - 5) / 4), y + h / 2, TW / 2 - WT / 2)
  elseif y % 12 == 4 then -- slit window course
    wallPiece("S", V(TW / 2 - 0.6, h, WT), -(TW / 4 + 0.3), y + h / 2, TW / 2 - WT / 2)
    wallPiece("S", V(TW / 2 - 0.6, h, WT), (TW / 4 + 0.3), y + h / 2, TW / 2 - WT / 2)
    P(T, "SlitGlow", V(1.2, 3, 0.4), CF(at(TX, TZ + TW / 2 - 0.4, y + 2)), C(255, 196, 120), M.Neon)
  else
    wallPiece("S", V(TW, h, WT), 0, y + h / 2, TW / 2 - WT / 2)
  end
end
-- corner buttresses and string courses (read as a real tower, not a box)
for _, s in { { 1, 1 }, { 1, -1 }, { -1, 1 }, { -1, -1 } } do
  P(T, "Buttress", V(2.6, TH + 2, 2.6), CF(at(TX + s[1] * (TW / 2), TZ + s[2] * (TW / 2), (TH + 2) / 2)), C(112, 104, 96), M.Slate)
end
-- string courses: bands round the outside only (solid slabs here blocked the stair shaft); the one at TH is the belfry floor
for _, y in { 8.5, 24.5, 40.5 } do
  for _, sd in { { 0, 1 }, { 0, -1 }, { 1, 0 }, { -1, 0 } } do
    local sz = sd[1] == 0 and V(TW + 1.4, 1, 0.7) or V(0.7, 1, TW + 1.4)
    P(T, "Course", sz, CF(at(TX + sd[1] * (TW / 2 + 0.35), TZ + sd[2] * (TW / 2 + 0.35), y)), C(104, 96, 88), M.Slate)
  end
end
P(T, "Course", V(TW + 1.4, 1, TW + 1.4), CF(at(TX, TZ, TH)), C(104, 96, 88), M.Slate)
-- the string course at TH is the belfry floor (solid): kids sit on it
-- door: oak planks with iron straps, an arch stone above, a step, two lanterns
P(T, "DoorStep", V(7, 1.5, 3), CF(at(TX, TZ + TW / 2 + 1.2, 0.75)), C(120, 112, 100), M.Slate)   -- flush with the stage (top 1.5): no ledge out of the door
local door = Instance.new("Model"); door.Name = "Door"; door.Parent = T
local dz = TZ + TW / 2 - 0.5
P(door, "Leaf", V(5, 8, 0.5), CF(at(TX, dz, 4)), C(96, 62, 38), M.WoodPlanks)
for _, y in { 1.5, 4, 6.5 } do P(door, "Strap", V(5.1, 0.35, 0.6), CF(at(TX, dz, y)), C(52, 50, 50), M.Metal) end
P(door, "Ring", V(0.15, 0.7, 0.7), CF(at(TX + 1.6, dz + 0.4, 4)) * CFrame.Angles(0, rad(90), 0), C(60, 56, 52), M.Metal, Enum.PartType.Cylinder)
P(door, "Lock", V(0.5, 0.7, 0.3), CF(at(TX + 1.6, dz + 0.35, 3.2)), C(70, 64, 56), M.Metal)
door.PrimaryPart = door.Leaf; door.WorldPivot = CF(at(TX - 2.5, dz, 0))  -- hinge side: rotate the pivot to open it
P(T, "Arch", V(7, 1.4, WT + 0.4), CF(at(TX, TZ + TW / 2 - WT / 2, 8.7)), C(112, 104, 96), M.Slate)
for _, sx in { -1, 1 } do
  local lp = at(TX + sx * 3.6, TZ + TW / 2 + 0.5, 6.5)
  P(T, "LanternArm", V(0.2, 0.2, 1), CF(lp + V(0, 0.9, -0.3)), C(40, 38, 36), M.Metal)
  P(T, "LanternCap", V(0.9, 0.3, 0.9), CF(lp + V(0, 0.55, 0)), C(40, 38, 36), M.Metal)
  local b = P(T, "LanternGlass", V(0.7, 0.9, 0.7), CF(lp), C(255, 206, 120), M.Neon)
  P(T, "LanternBase", V(0.9, 0.2, 0.9), CF(lp - V(0, 0.5, 0)), C(40, 38, 36), M.Metal)
  local pl = Instance.new("PointLight"); pl.Color = C(255, 212, 125); pl.Brightness = 1.6; pl.Range = 14; pl.Shadows = false; pl.Parent = b
end
-- a sign on the door (Old Souls carries the story in signs)
local sign = P(T, "Sign", V(6.4, 1.7, 0.2), CF(at(TX, TZ + TW / 2 + 0.05, 10.3)), C(70, 50, 34), M.Wood)
do
  local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Back; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 60; g.LightInfluence = 0; g.Parent = sign
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = "KEEPER ONLY"; t.Font = Enum.Font.Fantasy
  t.TextScaled = true; t.TextColor3 = C(236, 214, 160); t.Parent = g
end
task.wait()

-- belfry (the bell chamber, 18 tall so the bell's lip clears every head and camera): four corner piers, open arches, a rail, the bell frame, the big bell, twelve ropes
local B = folder("Belfry")
local BY = TH + 0.5                    -- belfry floor top
for _, s in { { 1, 1 }, { 1, -1 }, { -1, 1 }, { -1, -1 } } do
  P(B, "Pier", V(3.4, 18, 3.4), CF(at(TX + s[1] * (TW / 2 - 1.2), TZ + s[2] * (TW / 2 - 1.2), BY + 9)), stone, M.Brick)
end
for _, side in { { 0, 1 }, { 0, -1 }, { 1, 0 }, { -1, 0 } } do
  local along = side[1] == 0 and V(TW - 6, 1.6, WT) or V(WT, 1.6, TW - 6)
  P(B, "ArchTop", along, CF(at(TX + side[1] * (TW / 2 - WT / 2), TZ + side[2] * (TW / 2 - WT / 2), BY + 17)), stone2, M.Brick)
  local rail = side[1] == 0 and V(TW - 6, 0.5, 0.5) or V(0.5, 0.5, TW - 6)
  P(B, "Rail", rail, CF(at(TX + side[1] * (TW / 2 - 0.6), TZ + side[2] * (TW / 2 - 0.6), BY + 2.6)), C(86, 60, 40), M.Wood)
  for k = -2, 2 do
    local p = side[1] == 0 and V(k * 2.4, 0, 0) or V(0, 0, k * 2.4)
    P(B, "Baluster", V(0.35, 2.6, 0.35), CF(at(TX + side[1] * (TW / 2 - 0.6), TZ + side[2] * (TW / 2 - 0.6), BY + 1.3) + p), C(86, 60, 40), M.Wood)
  end
end
P(B, "Ceiling", V(TW + 1, 1, TW + 1), CF(at(TX, TZ, BY + 18.3)), C(90, 70, 52), M.WoodPlanks)
P(B, "Floor", V(TW - 2, 0.2, TW - 2), CF(at(TX, TZ, BY + 0.1)), C(110, 84, 60), M.WoodPlanks)
-- bell frame: two oak beams across, a headstock
for _, sx in { -1, 1 } do P(B, "Frame", V(1, 1, TW - 3), CF(at(TX + sx * 2.2, TZ, BY + 15.6)), C(80, 56, 36), M.Wood) end
P(B, "Headstock", V(5.4, 1.2, 1.4), CF(at(TX, TZ, BY + 15)), C(74, 52, 34), M.Wood)
-- the big bell: stacked cylinders (crown, waist, sound bow, lip), bronze SmoothPlastic (Metal records too dark)
local bell = Instance.new("Model"); bell.Name = "BigBell"; bell.Parent = B
local bronze = C(150, 108, 52)
-- a real bell profile: crown, shoulder, waist narrowing then flaring to the sound bow and lip (24 thin slices)
local function radius(u)            -- u 0 at the crown .. 1 at the lip
  if u < 0.12 then return 1.3 + u / 0.12 * 0.9 end
  if u < 0.6 then return 2.2 + (u - 0.12) / 0.48 * 0.35 end
  local w = (u - 0.6) / 0.4; return 2.55 + w * w * 0.75 + w * 0.15
end
local BL = 6.4
P(bell, "Crown", V(0.9, 1.6, 1.6), CF(at(TX, TZ, BY + 14.0)) * CFrame.Angles(0, 0, rad(90)), C(120, 86, 40), M.SmoothPlastic, Enum.PartType.Cylinder)
for k = 0, 23 do
  local u = (k + 0.5) / 24
  local d = radius(u) * 2
  P(bell, "S" .. k, V(BL / 24 + 0.02, d, d), CF(at(TX, TZ, BY + 13.6 - u * BL)) * CFrame.Angles(0, 0, rad(90)), bronze, M.SmoothPlastic, Enum.PartType.Cylinder)
end
P(bell, "Band", V(0.18, radius(0.86) * 2 + 0.1, radius(0.86) * 2 + 0.1), CF(at(TX, TZ, BY + 13.6 - 0.86 * BL)) * CFrame.Angles(0, 0, rad(90)), C(196, 150, 72), M.SmoothPlastic, Enum.PartType.Cylinder)
P(bell, "Clapper", V(0.6, 3.2, 0.6), CF(at(TX, TZ, BY + 9.6)), C(60, 56, 52), M.SmoothPlastic)
P(bell, "Ball", V(1.2, 1.2, 1.2), CF(at(TX, TZ, BY + 7.9)), C(60, 56, 52), M.SmoothPlastic, Enum.PartType.Ball)
bell.WorldPivot = CF(at(TX, TZ, BY + 14.4))    -- swings about the headstock
-- twelve ropes in a ring, each with a striped sally (the grip): "she taught me every rope"
local ROPES = Instance.new("Folder"); ROPES.Name = "Ropes"; ROPES.Parent = B
local sallies = { C(196, 52, 48), C(48, 96, 168), C(230, 196, 70), C(70, 140, 70), C(150, 70, 150), C(220, 130, 50) }
for k = 1, 12 do
  local a = (k - 0.5) / 12 * math.pi * 2
  local x, z = math.cos(a) * 5.4, math.sin(a) * 5.4
  local r = Instance.new("Model"); r.Name = "Rope" .. k; r.Parent = ROPES
  P(r, "Line", V(0.14, 14, 0.14), CF(at(TX + x, TZ + z, BY + 10.6)), C(196, 170, 120), M.SmoothPlastic)
  -- rope 12 is the big bell's own rope (the mayor grabs it): thicker, a gold sally
  P(r, "Sally", k == 12 and V(0.5, 2.0, 0.5) or V(0.32, 1.5, 0.32), CF(at(TX + x, TZ + z, BY + 3.2)), k == 12 and C(214, 172, 74) or sallies[(k - 1) % 6 + 1], M.Fabric)
  P(r, "Tail", V(0.14, 2.2, 0.14), CF(at(TX + x, TZ + z, BY + 1.3)), C(196, 170, 120), M.SmoothPlastic)
  P(r, "Pulley", V(0.4, 0.8, 0.8), CF(at(TX + x, TZ + z, BY + 17.6)) * CFrame.Angles(0, 0, rad(90)), C(80, 56, 36), M.Wood, Enum.PartType.Cylinder)
  r.WorldPivot = CF(at(TX + x, TZ + z, BY + 17.6))
end
-- the hiding place: bedrolls, blankets, the bread basket, a water pail, candles (kids have lived here 11 years)
for k = 1, 8 do
  local a = k / 8 * math.pi * 2 + 0.3
  local x, z = math.cos(a) * 6.6, math.sin(a) * 6.6
  P(B, "Bedroll", V(2.6, 0.5, 1.2), CF(at(TX + x, TZ + z, BY + 0.45)) * CFrame.Angles(0, -a, 0), ({ C(150, 60, 50), C(70, 90, 130), C(120, 110, 80), C(90, 110, 70) })[k % 4 + 1], M.Fabric)
end
local basket = Instance.new("Model"); basket.Name = "BreadBasket"; basket.Parent = B
P(basket, "Weave", V(1.0, 1.8, 1.8), CF(at(TX - 5.6, TZ + 2.6, BY + 0.7)) * CFrame.Angles(0, 0, rad(90)), C(170, 128, 70), M.Fabric, Enum.PartType.Cylinder)
P(basket, "Handle", V(0.2, 1.4, 1.6), CF(at(TX - 5.6, TZ + 2.6, BY + 1.7)), C(150, 110, 60), M.Wood)
for k = 1, 3 do P(basket, "Loaf", V(0.9, 0.5, 0.5), CF(at(TX - 5.8 + k * 0.2, TZ + 2.4 + k * 0.15, BY + 1.4)), C(196, 140, 72), M.SmoothPlastic, Enum.PartType.Ball) end
basket.WorldPivot = CF(at(TX - 5.6, TZ + 2.6, BY))
basket:PivotTo(basket:GetPivot() + Vector3.new(11.6, 0, -8.6))   -- into the free corner (6, -6): the ringers stand at r 6-7.3
for k = 1, 5 do
  local x, z = rng:NextNumber(-6, 6), rng:NextNumber(-6, 6)
  if math.abs(x) + math.abs(z) > 5 then
    if math.sqrt(x * x + z * z) < 8.6 then x, z = math.sign(x) * 6.6, math.sign(z) * 6.6 end   -- corners only: the ringers stand at 6-7.3
    P(B, "Candle", V(0.3, 0.6, 0.3), CF(at(TX + x, TZ + z, BY + 0.5)), C(236, 226, 200), M.SmoothPlastic)
    local f = P(B, "Flame", V(0.18, 0.3, 0.18), CF(at(TX + x, TZ + z, BY + 0.95)), C(255, 190, 90), M.Neon)
    local l = Instance.new("PointLight"); l.Color = C(255, 200, 120); l.Range = 9; l.Brightness = 1.2; l.Shadows = false; l.Parent = f
  end
end
-- the roof on top
kit("TowerRoof", T, CF(at(TX, TZ, BY + 18.8)), (TW + 3) / 21)
task.wait()

-- stair shaft: a spiral of 64 stone steps round a centre column (the story says 200; the camera sees a turn or two)
local ST = folder("Stairs")
P(ST, "Column", V(3, TH, 3), CF(at(TX, TZ, TH / 2)), C(118, 110, 100), M.Brick)
local inner = TW - 2 * WT
for k = 0, 63 do
  local a = k / 16 * math.pi * 2
  local y = 0.75 * (k + 1)
  local mid = 1.5 + (inner / 2 - 1.5) / 2
  P(ST, "Step" .. k, V(inner / 2 - 1.6, 0.5, 2.2), CF(at(TX, TZ, y - 0.25)) * CFrame.Angles(0, -a, 0) * CF(mid, 0, 0),
    k % 2 == 0 and C(136, 128, 118) or C(126, 118, 108), M.Slate)
end
for k = 1, 6 do   -- wall torches up the shaft
  local a = k / 6 * math.pi * 2 + 0.4
  local y = k * 7.5
  local tp = P(ST, "Torch", V(0.3, 1.2, 0.3), CF(at(TX + math.cos(a) * (inner / 2 - 0.3), TZ + math.sin(a) * (inner / 2 - 0.3), y)), C(70, 50, 34), M.Wood)
  local fl = P(ST, "TorchFlame", V(0.45, 0.6, 0.45), tp.CFrame * CF(0, 0.85, 0), C(255, 170, 70), M.Neon)
  local l = Instance.new("PointLight"); l.Color = C(255, 196, 110); l.Range = 14; l.Brightness = 1.6; l.Shadows = false; l.Parent = fl
end
task.wait()

---------------------------------------------------------------- houses round the square, facing in
local H = folder("Houses")
local kinds = { "TownhouseB", "TownhouseC", "Cottage" }
local function row(x0, z0, x1, z1, tx, tz, skipFrom, skipTo)
  local n = math.floor(((V(x1, 0, z1) - V(x0, 0, z0)).Magnitude) / 14)
  for k = 0, n do
    local u = n == 0 and 0 or k / n
    local x, z = x0 + (x1 - x0) * u, z0 + (z1 - z0) * u
    local along = math.abs(x1 - x0) > math.abs(z1 - z0) and x or z
    if not (skipFrom and along > skipFrom and along < skipTo) then
      local m = kit(kinds[(k + math.floor(x0)) % 3 + 1], H, face(x, z, x + tx, z + tz))
      m.Name = "House"
    end
  end
end
row(-42, 52, 42, 52, 0, -1, -9, 9)       -- south side, street gap in the middle
row(54, 40, 54, -30, -1, 0, -6, 12)      -- east side
row(-54, 40, -54, -30, 1, 0, -6, 12)     -- west side
-- second ring behind, so the town has depth over the rooftops
row(-50, 74, 50, 74, 0, -1)
row(78, 50, 78, -40, -1, 0)
row(-78, 50, -78, -40, 1, 0)
task.wait()

---------------------------------------------------------------- the ringing stage, festival dressing
local F = folder("Festival")
-- wooden stage in front of the tower where the mayor stands and each ten-year-old is rung
P(F, "Stage", V(22, 1.4, 9), CF(at(0, -20.5, 0.7)), C(120, 86, 54), M.WoodPlanks)
for k = 0, 2 do P(F, "StageStep", V(5, 0.45, 1.2), CF(at(0, -15.4 + k * -1.1, 0.25 + k * 0.45)), C(110, 80, 50), M.WoodPlanks) end
P(F, "Lectern", V(2, 3.4, 1.4), CF(at(7.5, -19, 3.1)), C(90, 62, 40), M.Wood)
P(F, "Carpet", V(4, 0.1, 9), CF(at(0, -20.5, 1.45)), C(150, 40, 44), M.Fabric)
-- bunting from the tower to the houses: little triangle flags on a cord
local flagCols = { C(200, 60, 60), C(240, 200, 80), C(60, 120, 190), C(240, 240, 230), C(80, 150, 90) }
local function bunting(a, b, sag)
  local n = math.floor((b - a).Magnitude / 1.6)
  for k = 0, n do
    local u = k / n
    local p = a:Lerp(b, u) - V(0, sag * 4 * u * (1 - u), 0)
    local d = (b - a).Unit
    local flag = P(F, "Flag", V(0.9, 0.9, 0.05), CFrame.lookAt(p, p + d:Cross(V(0, 1, 0))) * CF(0, -0.45, 0) * CFrame.Angles(0, 0, rad(45)),
      flagCols[k % #flagCols + 1], M.Fabric)
    flag.CastShadow = false
  end
end
for _, b in { { at(-9, -27, 30), at(-42, 48, 14) }, { at(9, -27, 30), at(42, 48, 14) }, { at(-9, -27, 22), at(-52, 20, 14) },
             { at(9, -27, 22), at(52, 20, 14) }, { at(-40, 50, 14), at(40, 50, 14) } } do bunting(b[1], b[2], 5) end
-- market stalls, barrels, crates, benches, flowers, lamp posts, the fountain
kit("Fountain", F, face(0, 14, 0, 30))
for _, s in { { -34, 24, 1, 0 }, { -34, 8, 1, 0 }, { -34, -8, 1, 0 }, { 34, 24, -1, 0 }, { 34, 8, -1, 0 }, { 34, -8, -1, 0 }, { -18, 40, 0, -1 }, { 18, 40, 0, -1 } } do
  kit("MarketStall", F, face(s[1], s[2], s[1] + s[3], s[2] + s[4]))
  for k = 1, 2 do
    kit(rng:NextNumber() < 0.5 and "Barrel" or "Crate", F, face(s[1] - s[3] * 1 + rng:NextNumber(-2, 2), s[2] + 4.5 * (k == 1 and 1 or -1), 0, 0))
  end
end
for _, l in { { -14, 0 }, { 14, 0 }, { -14, 30 }, { 14, 30 }, { -30, 42 }, { 30, 42 }, { -44, 0 }, { 44, 0 } } do
  local m = kit("LampPost", F, face(l[1], l[2], 0, 0))
  local top = m:FindFirstChildWhichIsA("BasePart", true)
  local pl = Instance.new("PointLight"); pl.Color = C(255, 212, 125); pl.Brightness = 1.4; pl.Range = 18; pl.Shadows = false
  pl.Parent = top
end
for _, b in { { -10, 32, 0, 14 }, { 10, 32, 0, 14 }, { -24, 0, 0, 0 }, { 24, 0, 0, 0 } } do kit("Bench", F, face(b[1], b[2], b[3], b[4])) end
for _, f in { { -12, -14 }, { 12, -14 }, { -44, 30 }, { 44, 30 } } do kit("FlowerBed", F, face(f[1], f[2], 0, 0)) end
for _, f in { { -16, -22 }, { 16, -22 } } do kit("Banner", F, face(f[1], f[2], 0, 20)) end
task.wait()

---------------------------------------------------------------- trees, wall and the mountain with the mine
local N = folder("Nature")
for k = 1, 26 do
  local a = rng:NextNumber(0, math.pi * 2); local d = rng:NextNumber(92, 150)
  local x, z = math.cos(a) * d, math.sin(a) * d
  local kind = ({ "BigOak", "BigPine", "Tree", "Tree" })[rng:NextInteger(1, 4)]
  kit(kind, N, CF(at(x, z)) * CFrame.Angles(0, rng:NextNumber(0, 6.28), 0), rng:NextNumber(0.8, 1.2))
end
for k = -4, 4 do kit("CastleWall", N, face(k * 20, 160, 0, 0)) end
kit("Gatehouse", N, face(0, 165, 0, 0))
root.Parent = workspace
-- the mountain north of the tower: terrain (Rock with Snow caps), a mine mouth with timber frames
local TR = workspace.Terrain
for k = 1, 7 do
  local x = -260 + k * 70 + rng:NextNumber(-20, 20)
  local h = rng:NextNumber(150, 240)
  TR:FillBall(at(x, -420 + rng:NextNumber(-40, 40), h * 0.15), h * 0.85, M.Rock)
end
for k = 1, 5 do TR:FillBall(at(-180 + k * 70, -430, 190), 60, M.Snow) end
task.wait()
TR:FillBlock(CF(at(0, -260, -6)), V(240, 12, 200), M.Grass)   -- foothills apron so the slope meets the town
return "square built: " .. #root:GetDescendants() .. " parts"
