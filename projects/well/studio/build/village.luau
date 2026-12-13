-- The Well Is Never Wrong: the village green with the well, the shaft, and the voice room under the green.
-- Rebuildable: deletes and rebuilds workspace.WL_Village. Origin O; the well at O. Gran's cottage north (-Z), facing the well.
-- The river runs north-south east of the green (+X); the orphanage sits south-west. Asking Day dressing in folder "Festival"
-- (hide it for the night shots). Kit pieces from ServerStorage.SetKit: pivot at the bottom, front faces +Z of the CFrame.
local KIT = game.ServerStorage.SetKit
local O = Vector3.new(9000, 0, 0)
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material

local root = workspace:FindFirstChild("WL_Village"); if root then root:Destroy() end
root = Instance.new("Model"); root.Name = "WL_Village"
local function folder(n, parent) local f = Instance.new("Folder"); f.Name = n; f.Parent = parent or root; return f end
local function P(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent; return p
end
local function kit(name, parent, cf, scale)
  local m = KIT[name]:Clone(); if scale then m:ScaleTo(m:GetScale() * scale) end
  m:PivotTo(cf); m.Parent = parent; return m
end
local function light(part, col, b, r, sh)
  local l = Instance.new("PointLight"); l.Color = col; l.Brightness = b; l.Range = r; l.Shadows = sh or false; l.Parent = part; return l
end
local function sign(part, face, text, font, color, ppu)
  local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = ppu or 60
  g.LightInfluence = 0.4; g.Parent = part
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = text; t.Font = font
  t.TextScaled = true; t.TextWrapped = true; t.TextColor3 = color; t.Parent = g; return t
end
local rng = Random.new(13)
local function at(x, z, y) return O + V(x, y or 0, z) end
local function face(x, z, tx, tz, y) return CFrame.lookAt(at(x, z, y), at(tx, tz, y)) * CFrame.Angles(0, math.pi, 0) end
local stone, stone2, mortar = C(150, 142, 130), C(126, 118, 108), C(104, 98, 90)
local oak, oakDark = C(112, 82, 56), C(78, 56, 38)

---------------------------------------------------------------- ground (a hole at the well)
local G = folder("Ground")
local R0 = 2.4                     -- shaft inner radius
-- the green: grass with a hole 6 x 6 at the well (four slabs round it)
P(G, "GreenN", V(120, 1, 57), CF(at(0, -31.5, -0.5)), C(92, 122, 64), M.Grass)
P(G, "GreenS", V(120, 1, 57), CF(at(0, 31.5, -0.5)), C(92, 122, 64), M.Grass)
P(G, "GreenW", V(57, 1, 6), CF(at(-31.5, 0, -0.5)), C(92, 122, 64), M.Grass)
P(G, "GreenE", V(57, 1, 6), CF(at(31.5, 0, -0.5)), C(92, 122, 64), M.Grass)
-- flagstone apron round the well, worn paths to the houses and to the river bridge
for k = 0, 15 do
  local a = k / 16 * math.pi * 2
  P(G, "Apron", V(4.4, 1, 3.2), CF(at(math.cos(a) * 5.6, math.sin(a) * 5.6, -0.42)) * CFrame.Angles(0, -a, 0), k % 2 == 0 and C(150, 140, 126) or C(138, 128, 116), M.Cobblestone)
end
for _, s in { { 0, -18, 6, 24, 0 }, { 26, 0, 40, 6, 0 }, { -26, 4, 40, 5, 8 }, { -12, 22, 5, 30, 35 }, { 14, 24, 5, 30, -30 } } do
  P(G, "Path", V(s[3], 1, s[4]), CF(at(s[1], s[2], -0.44)) * CFrame.Angles(0, rad(s[5]), 0), C(146, 128, 100), M.Ground)
end
-- meadow beyond the green, in slabs that leave the well hole and the river bed open
for _, m in { { -255, 0, 390, 900 }, { 68.5, 0, 17, 900 }, { 276.5, 0, 347, 900 }, { 0, -255, 120, 390 }, { 0, 255, 120, 390 } } do
  P(G, "Meadow", V(m[3], 1, m[4]), CF(at(m[1], m[2], -0.62)), C(86, 116, 58), M.Grass)
end
task.wait()

---------------------------------------------------------------- the well (ring, roof, crank, bucket, lid, ladder)
local WELL = folder("Well")
local ringH = 3
-- three courses of rough stones, staggered half a stone per course, each stone its own shade (reads as masonry, not a barrel)
local mid = R0 + 0.55
-- a thin mortar liner behind the stones closes the gaps between them (the shaft stays open)
for k = 0, 23 do
  local a = k / 24 * math.pi * 2
  P(WELL, "Liner", V(0.95, ringH, 0.3), CF(at(math.cos(a) * (R0 + 0.45), math.sin(a) * (R0 + 0.45), ringH / 2)) * CFrame.Angles(0, -a + math.pi / 2, 0), mortar, M.Slate)
end
for course = 0, 2 do
  for k = 0, 13 do
    local a = (k + (course % 2) * 0.5) / 14 * math.pi * 2
    local shade = rng:NextNumber(0.85, 1.12)
    P(WELL, "Stone", V(1.32 + rng:NextNumber(-0.1, 0.1), 0.92, 0.5), CF(at(math.cos(a) * (R0 + 0.82), math.sin(a) * (R0 + 0.82), 0.5 + course * 1.0))
      * CFrame.Angles(0, -a + math.pi / 2, 0) * CFrame.Angles(rng:NextNumber(-0.04, 0.04), 0, rng:NextNumber(-0.05, 0.05)),
      C(math.floor(140 * shade), math.floor(132 * shade), math.floor(120 * shade)), M.Slate)
  end
end
for k = 0, 13 do
  local a = k / 14 * math.pi * 2
  P(WELL, "Cap", V(1.4, 0.35, 1.0), CF(at(math.cos(a) * mid, math.sin(a) * mid, ringH + 0.17)) * CFrame.Angles(0, -a + math.pi / 2, 0), C(120, 114, 104), M.Slate)
end
-- moss at the foot of the ring
for k = 1, 10 do
  local a = rng:NextNumber(0, math.pi * 2)
  P(WELL, "Moss", V(1.2, 0.3, 0.6), CF(at(math.cos(a) * 3.65, math.sin(a) * 3.65, 0.15)) * CFrame.Angles(0, -a, 0), C(70, 100, 50), M.Grass)
end
-- two oak posts, crossbeam, crank with handle, rope down to the bucket, a small shingle roof
for _, sx in { -1, 1 } do
  P(WELL, "Post", V(0.7, 6.4, 0.7), CF(at(sx * 3.3, 0, 3.2)), oak, M.Wood)
  P(WELL, "Brace", V(0.4, 2.2, 0.4), CF(at(sx * 2.6, 0, 6.1)) * CFrame.Angles(0, 0, rad(sx * 40)), oakDark, M.Wood)
end
P(WELL, "Crossbeam", V(7.6, 0.6, 0.6), CF(at(0, 0, 6.6)), oakDark, M.Wood)
local crank = Instance.new("Model"); crank.Name = "Crank"; crank.Parent = WELL
P(crank, "Drum", V(4.4, 1.0, 1.0), CF(at(0, 0, 5.6)), oak, M.Wood, Enum.PartType.Cylinder)
P(crank, "Arm", V(0.3, 1.4, 0.3), CF(at(3.9, 0, 5.0)), C(60, 58, 56), M.Metal)
P(crank, "Handle", V(0.9, 0.25, 0.25), CF(at(4.3, 0, 4.4)), oakDark, M.Wood)
for k = 0, 5 do P(crank, "Coil", V(0.18, 1.1, 1.1), CF(at(-1.2 + k * 0.4, 0, 5.6)) * CFrame.Angles(0, 0, rad(90)), C(196, 170, 120), M.Fabric, Enum.PartType.Cylinder) end
crank.WorldPivot = CF(at(0, 0, 5.6))
local bucketRope = P(WELL, "BucketRope", V(0.12, 1.6, 0.12), CF(at(0.4, 0, 4.4)), C(196, 170, 120), M.Fabric)
local bucket = Instance.new("Model"); bucket.Name = "Bucket"; bucket.Parent = WELL
P(bucket, "Pail", V(1.2, 1.2, 1.2), CF(at(4.6, 1.3, 3.8)), C(110, 80, 52), M.WoodPlanks, Enum.PartType.Cylinder).CFrame *= CFrame.Angles(0, 0, rad(90))
for _, y in { 3.45, 4.15 } do P(bucket, "Hoop", V(1.25, 0.12, 1.25), CF(at(4.6, 1.3, y)), C(60, 58, 56), M.Metal, Enum.PartType.Cylinder).CFrame *= CFrame.Angles(0, 0, rad(90)) end
P(bucket, "Bail", V(0.1, 1.0, 1.3), CF(at(4.6, 1.3, 4.7)), C(60, 58, 56), M.Metal)
bucket.WorldPivot = CF(at(4.6, 1.3, 3.2))      -- the bucket rests on the rim beside the crank
-- roof: two slopes of shingles over the crossbeam
for _, sx in { -1, 1 } do
  local slope = CF(at(0, sx * 1.3, 7.6)) * CFrame.Angles(rad(sx * 28), 0, 0)
  P(WELL, "Roof", V(8.4, 0.3, 3.1), slope, C(96, 70, 52), M.WoodPlanks)
  for r = -1, 1 do P(WELL, "Shingle", V(8.6, 0.12, 0.5), slope * CF(0, 0.2, r * 0.9), C(84, 60, 44), M.Wood) end
end
P(WELL, "Ridge", V(8.8, 0.4, 0.4), CF(at(0, 0, 8.25)), oakDark, M.Wood)
-- the lid: an oak disc on the rim, hinged on the -Z edge (rotate the pivot about X to open it)
local lid = Instance.new("Model"); lid.Name = "Lid"; lid.Parent = WELL
P(lid, "Disc", V(0.45, 6.2, 6.2), CF(at(0, 0, ringH + 0.57)) * CFrame.Angles(0, 0, rad(90)), C(120, 88, 58), M.WoodPlanks, Enum.PartType.Cylinder)
for _, x in { -1.6, 0, 1.6 } do P(lid, "Batten", V(0.5, 0.25, 5.4), CF(at(x, 0, ringH + 0.9)), oakDark, M.Wood) end
P(lid, "Ring", V(0.15, 0.8, 0.8), CF(at(0, 1.8, ringH + 1.1)) * CFrame.Angles(0, rad(90), 0), C(60, 56, 52), M.Metal, Enum.PartType.Cylinder)
lid.WorldPivot = CF(at(0, -3.1, ringH + 0.57))
-- the sign by the well: the village rule, carried in the set
local post = P(WELL, "SignPost", V(0.4, 4, 0.4), CF(at(-5.2, 3.8, 2)), oakDark, M.Wood)
local board = P(WELL, "SignBoard", V(3.8, 2, 0.2), CF(at(-5.2, 3.65, 3.6)), C(214, 196, 160), M.Wood)
sign(board, Enum.NormalId.Back, "ASK THE WELL\none stone, one question", Enum.Font.Fantasy, C(70, 46, 30), 70)
-- a pile of asking stones by the post, and an offering bowl with coins and a loaf
for k = 1, 9 do P(WELL, "Stone", V(0.5, 0.4, 0.5), CF(at(-6 + rng:NextNumber(-0.7, 0.7), 4.6 + rng:NextNumber(-0.6, 0.6), 0.2 + (k % 3) * 0.12)), C(160, 152, 140), M.Slate, Enum.PartType.Ball) end
P(WELL, "Bowl", V(0.5, 1.6, 1.6), CF(at(-3.9, 4.7, 0.25)) * CFrame.Angles(0, 0, rad(90)), C(130, 96, 62), M.Wood, Enum.PartType.Cylinder)
for k = 1, 4 do P(WELL, "Coin", V(0.08, 0.35, 0.35), CF(at(-3.9 + k * 0.2 - 0.5, 4.6 + (k % 2) * 0.3, 0.52)) * CFrame.Angles(0, 0, rad(90)), C(212, 176, 80), M.SmoothPlastic, Enum.PartType.Cylinder) end
task.wait()

---------------------------------------------------------------- the shaft: stone wall down 36 studs, a rope ladder, a door at the bottom
local SH = folder("Shaft")
local DEPTH = 24
for y = 0, DEPTH - 4, 4 do
  for k = 0, 23 do
    local a = k / 24 * math.pi * 2
    -- leave a door gap (east, +X) in the two bottom courses
    local door = (y >= DEPTH - 8) and (k == 0 or k == 1 or k == 23)
    if not door then
      P(SH, "Wall", V(0.9, 4, 0.9), CF(at(math.cos(a) * (R0 + 0.45), math.sin(a) * (R0 + 0.45), -y - 2)) * CFrame.Angles(0, -a + math.pi / 2, 0),
        ((k + y / 4) % 3 == 0) and stone2 or C(118 + (k % 3) * 6, 110 + (k % 3) * 5, 100), M.Brick)
    end
  end
  -- damp moss and drips on the wall
  if y % 8 == 0 then P(SH, "Damp", V(0.2, 2.4, 1.2), CF(at(-R0 + 0.05, (y % 16 == 0) and 0.8 or -0.9, -y - 2)), C(64, 84, 52), M.Slate) end
end
-- moonlight down the shaft (cool, from the mouth) and a warm spill from the room door at the bottom
local moon = P(SH, "MoonGlow", V(0.2, 0.2, 0.2), CF(at(0, 0, 1)), C(0, 0, 0), M.SmoothPlastic); moon.Transparency = 1
light(moon, C(170, 186, 230), 0.6, 30)   -- 1.4 lit the upper shaft stone white (QA vs Old Souls)
local spill = P(SH, "DoorSpill", V(0.2, 0.2, 0.2), CF(at(R0 + 2, 0, -DEPTH + 3)), C(0, 0, 0), M.SmoothPlastic); spill.Transparency = 1
light(spill, C(255, 214, 160), 0.4, 12)
P(SH, "Floor", V(7, 1, 7), CF(at(0, 0, -DEPTH - 0.5)), C(96, 92, 86), M.Slate)
P(SH, "Puddle", V(2.6, 0.06, 1.8), CF(at(-0.6, 0.4, -DEPTH + 0.03)), C(60, 66, 70), M.Glass).Reflectance = 0.25
-- the rope ladder hangs from hooks under the lid on the north side (-Z), down to the floor. Model "Ladder": lift it by its pivot.
local ladder = Instance.new("Model"); ladder.Name = "Ladder"; ladder.Parent = SH
local LZ = -R0 + 0.35
for _, sx in { -0.75, 0.75 } do P(ladder, "Side", V(0.12, DEPTH + 2.6, 0.12), CF(at(sx, LZ, -DEPTH / 2 + 1.3)), C(184, 156, 110), M.Fabric) end
for y = 2.2, -DEPTH + 0.6, -1.1 do P(ladder, "Rung", V(1.7, 0.18, 0.28), CF(at(0, LZ, y)), C(120, 88, 58), M.Wood) end
for _, sx in { -0.75, 0.75 } do P(SH, "Hook", V(0.2, 0.5, 0.4), CF(at(sx, -R0 + 0.2, 2.5)), C(60, 58, 56), M.Metal) end
ladder.WorldPivot = CF(at(0, LZ, 2.6))
-- the bucket's rope down the middle (long; the bucket itself sits on the rim)
P(SH, "WellRope", V(0.1, 18, 0.1), CF(at(0.4, 0, -6)), C(184, 156, 110), M.Fabric)
-- Gran's basket rope: a second line on the south side, the empty hook at the bottom
P(SH, "BasketRope", V(0.1, DEPTH, 0.1), CF(at(0, R0 - 0.4, -DEPTH / 2 + 2)), C(170, 140, 96), M.Fabric)
P(SH, "BasketHook", V(0.15, 0.6, 0.15), CF(at(0, R0 - 0.4, -DEPTH + 1.6)), C(60, 58, 56), M.Metal)
-- the door at the bottom (east): oak with a latch, standing open into the tunnel
P(SH, "DoorLintel", V(1.4, 1, 3.6), CF(at(R0 + 0.45, 0, -DEPTH + 7.5)), mortar, M.Slate)
local sdoor = Instance.new("Model"); sdoor.Name = "Door"; sdoor.Parent = SH
P(sdoor, "Leaf", V(0.35, 6.6, 3.2), CF(at(R0 + 0.5, 0, -DEPTH + 3.3)), C(88, 60, 38), M.WoodPlanks)
for _, y in { 1.2, 5.2 } do P(sdoor, "Strap", V(0.4, 0.3, 3.25), CF(at(R0 + 0.5, 0, -DEPTH + y)), C(52, 50, 50), M.Metal) end
sdoor.WorldPivot = CF(at(R0 + 0.5, -1.6, -DEPTH)); sdoor:PivotTo(sdoor.WorldPivot * CFrame.Angles(0, rad(70), 0))   -- swings into the tunnel: open into the shaft it blocked every face shot
task.wait()

---------------------------------------------------------------- the voice room under the green (east of the shaft)
-- 16 x 14 x 9, floor at -DEPTH. Pipes from every kitchen sink run across the walls and ceiling; candle, cot, basket,
-- tally marks, the ledger of secrets. Film set: the wall toward +Z can be hidden for wide shots (folder "RoomFront").
local RM = folder("Room")
local RX0, RX1, RZ0, RZ1, RH = R0 + 4, R0 + 20, -7, 7, 9
local rcx, rcz = (RX0 + RX1) / 2, (RZ0 + RZ1) / 2
local fy = -DEPTH
-- tunnel from the shaft door to the room
P(RM, "TunnelFloor", V(4, 1, 4), CF(at(R0 + 2.4, 0, fy - 0.5)), C(96, 92, 86), M.Slate)
for _, sz in { -2.2, 2.2 } do P(RM, "TunnelWall", V(4, 8, 0.8), CF(at(R0 + 2.4, sz, fy + 4)), stone2, M.Brick) end
P(RM, "TunnelRoof", V(4, 0.8, 5.2), CF(at(R0 + 2.4, 0, fy + 7.4)), mortar, M.Slate)
P(RM, "Floor", V(RX1 - RX0, 1, RZ1 - RZ0), CF(at(rcx, rcz, fy - 0.5)), C(110, 104, 96), M.Cobblestone)
P(RM, "Ceiling", V(RX1 - RX0 + 1, 1, RZ1 - RZ0 + 1), CF(at(rcx, rcz, fy + RH + 0.5)), C(92, 86, 78), M.Slate)
P(RM, "Back", V(1, RH, RZ1 - RZ0), CF(at(RX1 + 0.5, rcz, fy + RH / 2)), stone, M.Brick)
P(RM, "North", V(RX1 - RX0, RH, 1), CF(at(rcx, RZ0 - 0.5, fy + RH / 2)), stone, M.Brick)
-- west wall with the tunnel opening (4 wide x 7 high) in its middle
P(RM, "WestA", V(1, RH, (RZ1 - RZ0) / 2 - 2), CF(at(RX0 - 0.5, RZ0 + ((RZ1 - RZ0) / 2 - 2) / 2, fy + RH / 2)), stone, M.Brick)
P(RM, "WestB", V(1, RH, (RZ1 - RZ0) / 2 - 2), CF(at(RX0 - 0.5, RZ1 - ((RZ1 - RZ0) / 2 - 2) / 2, fy + RH / 2)), stone, M.Brick)
P(RM, "WestTop", V(1, RH - 7, 4), CF(at(RX0 - 0.5, 0, fy + 7 + (RH - 7) / 2)), stone, M.Brick)
local front = folder("RoomFront", RM)
P(front, "South", V(RX1 - RX0, RH, 1), CF(at(rcx, RZ1 + 0.5, fy + RH / 2)), stone, M.Brick)
-- ceiling beams (props holding up the green)
for x = RX0 + 2, RX1 - 2, 4 do
  P(RM, "Beam", V(0.9, 0.9, RZ1 - RZ0), CF(at(x, rcz, fy + RH - 0.45)), oakDark, M.Wood)
  P(RM, "Prop", V(0.8, RH - 0.9, 0.8), CF(at(x, RZ0 + 0.5, fy + (RH - 0.9) / 2)), oakDark, M.Wood)
end
-- the pipes: a dozen lines in from the walls, along the ceiling, bending down to listening horns over the desk
local copper, iron = C(150, 96, 62), C(84, 82, 80)
local PI = folder("Pipes", RM)
for k = 1, 12 do
  local z = RZ0 + 1 + (k - 1) * ((RZ1 - RZ0 - 2) / 11)
  local y = fy + RH - 1.4 - (k % 3) * 0.55
  local col = k % 2 == 0 and copper or iron
  P(PI, "Run", V(RX1 - RX0 - 1, 0.32, 0.32), CF(at(rcx, z, y)), col, M.SmoothPlastic, Enum.PartType.Cylinder)
  for x = RX0 + 1.5, RX1 - 1, 3.2 do P(PI, "Bracket", V(0.18, 0.5, 0.5), CF(at(x, z, y)), C(60, 58, 56), M.Metal) end
  -- a few of them drop down the back wall
  if k % 3 == 1 then
    P(PI, "Drop", V(0.32, y - fy - 1, 0.32), CF(at(RX1 - 0.4, z, fy + (y - fy) / 2 + 0.5)), col, M.SmoothPlastic)
  end
end
-- the listening wall: horns at ear height over a plank desk, each tagged with a house name
local names = { "BAKER", "MILLER", "HALE", "ORR", "SMITH", "GRAN" }
for k, n in ipairs(names) do
  local z = RZ0 + 1.6 + (k - 1) * 2.2
  P(PI, "Riser", V(0.3, 3.2, 0.3), CF(at(RX1 - 0.5, z, fy + 5.6)), copper, M.SmoothPlastic)
  P(PI, "Horn", V(0.9, 0.9, 0.9), CF(at(RX1 - 1.0, z, fy + 4.1)), C(186, 140, 70), M.SmoothPlastic, Enum.PartType.Cylinder)
  local tag = P(PI, "Tag", V(0.06, 0.45, 1.4), CF(at(RX1 - 0.05, z, fy + 3.25)), C(226, 214, 186), M.SmoothPlastic)
  sign(tag, Enum.NormalId.Left, n, Enum.Font.Fantasy, C(60, 40, 30), 90)
end
P(RM, "Desk", V(2.2, 0.3, 13), CF(at(RX1 - 1.6, rcz, fy + 2.8)), oak, M.WoodPlanks)
for _, z in { RZ0 + 1, RZ1 - 1 } do P(RM, "DeskLeg", V(0.3, 2.7, 0.3), CF(at(RX1 - 1.6, z, fy + 1.35)), oakDark, M.Wood) end
-- the ledger of secrets, open on the desk, and a quill pot
local ledger = Instance.new("Model"); ledger.Name = "Ledger"; ledger.Parent = RM
local pg = P(ledger, "Pages", V(1.4, 0.12, 2.2), CF(at(RX1 - 1.6, -1.2, fy + 3.02)), C(232, 220, 190), M.SmoothPlastic)
local g = sign(pg, Enum.NormalId.Top, "Baker - shop failing, owes Miller\nHale - son coming home in spring\nOrr - selling the cow Tuesday", Enum.Font.IndieFlower, C(40, 40, 70), 120)
g.TextXAlignment = Enum.TextXAlignment.Left
P(ledger, "Cover", V(1.5, 0.08, 2.3), CF(at(RX1 - 1.6, -1.2, fy + 2.95)), C(90, 40, 34), M.Fabric)
P(RM, "InkPot", V(0.35, 0.35, 0.35), CF(at(RX1 - 1.6, 0.4, fy + 3.12)), C(30, 30, 40), M.SmoothPlastic, Enum.PartType.Cylinder)
-- the cot along the north wall, blanket, honey bread on a cloth, the empty basket, a water jug
P(RM, "CotFrame", V(6.4, 1.4, 2.8), CF(at(RX0 + 4.5, RZ0 + 2, fy + 0.7)), oakDark, M.Wood)
P(RM, "CotMat", V(6, 0.6, 2.4), CF(at(RX0 + 4.5, RZ0 + 2, fy + 1.7)), C(170, 156, 128), M.Fabric)
P(RM, "Blanket", V(3.6, 0.25, 2.6), CF(at(RX0 + 5.6, RZ0 + 2, fy + 2.1)), C(110, 70, 60), M.Fabric)
P(RM, "Pillow", V(1.2, 0.5, 2), CF(at(RX0 + 1.9, RZ0 + 2, fy + 2.2)), C(220, 212, 194), M.Fabric)
local bread = Instance.new("Model"); bread.Name = "Bread"; bread.Parent = RM
P(bread, "Cloth", V(1.8, 0.05, 1.8), CF(at(RX0 + 4.4, RZ0 + 2.1, fy + 2.03)), C(200, 190, 160), M.Fabric)
P(bread, "Loaf", V(1.3, 0.75, 0.85), CF(at(RX0 + 4.4, RZ0 + 2.1, fy + 2.4)), C(206, 150, 70), M.SmoothPlastic, Enum.PartType.Ball)
P(bread, "Honey", V(0.6, 0.7, 0.6), CF(at(RX0 + 5.4, RZ0 + 2.4, fy + 2.4)), C(230, 160, 40), M.Glass, Enum.PartType.Cylinder).CFrame = CF(at(RX0 + 5.4, RZ0 + 2.4, fy + 2.4)) * CFrame.Angles(0, 0, rad(90))
local basket = Instance.new("Model"); basket.Name = "Basket"; basket.Parent = RM
P(basket, "Weave", V(1.0, 1.8, 1.8), CF(at(RX0 + 1.2, 1.5, fy + 0.5)) * CFrame.Angles(0, 0, rad(90)), C(170, 128, 70), M.Fabric, Enum.PartType.Cylinder)
P(basket, "Handle", V(0.2, 1.4, 1.6), CF(at(RX0 + 1.2, 1.5, fy + 1.4)), C(150, 110, 60), M.Wood)
P(RM, "Jug", V(0.8, 1.3, 0.8), CF(at(RX0 + 8.5, RZ0 + 1.5, fy + 0.65)), C(150, 110, 80), M.SmoothPlastic, Enum.PartType.Cylinder).CFrame *= CFrame.Angles(0, 0, rad(90))
-- the candle on a crate by the cot: the room's only light
local crate = kit("Crate", RM, CF(at(RX0 + 8.6, RZ0 + 3.2, fy)), 0.6)
local _, csz = crate:GetBoundingBox()
P(RM, "Candle", V(0.35, 0.9, 0.35), CF(at(RX0 + 8.6, RZ0 + 3.2, fy + csz.Y + 0.45)), C(236, 226, 200), M.SmoothPlastic)
local flame = P(RM, "Flame", V(0.2, 0.35, 0.2), CF(at(RX0 + 8.6, RZ0 + 3.2, fy + csz.Y + 1.05)), C(255, 190, 90), M.Neon)
light(flame, C(255, 222, 176), 1.0, 18, true)   -- 1.8 blew Gran's whites at the desk
P(RM, "Wax", V(0.6, 0.12, 0.6), CF(at(RX0 + 8.6, RZ0 + 3.2, fy + csz.Y + 0.05)), C(230, 220, 196), M.SmoothPlastic, Enum.PartType.Cylinder).CFrame *= CFrame.Angles(0, 0, rad(90))
-- tally marks scratched on the north wall: a year of days
local tally = P(RM, "TallyPanel", V(5, 2.6, 0.06), CF(at(RX0 + 4.5, RZ0 + 0.03, fy + 5.2)), C(150, 142, 130), M.SmoothPlastic)
tally.Transparency = 1
local tg = sign(tally, Enum.NormalId.Back, string.rep("IIII ", 30), Enum.Font.Code, C(70, 66, 60), 60)
tg.TextTransparency = 0.25
-- a second, older cot frame in the corner, broken: someone was here long before Tom (Gran)
P(RM, "OldCot", V(5.6, 0.6, 2.4), CF(at(RX1 - 4, RZ1 - 1.6, fy + 0.3)) * CFrame.Angles(0, rad(8), 0), C(66, 52, 40), M.Wood)
P(RM, "OldDoll", V(0.5, 0.9, 0.4), CF(at(RX1 - 4.6, RZ1 - 1.4, fy + 1.05)), C(170, 120, 110), M.Fabric)
task.wait()

---------------------------------------------------------------- Gran's cottage (north, facing the well) and the houses round the green
local H = folder("Houses")
local gran = kit("Cottage", H, face(0, -30, 0, 0), 1.15); gran.Name = "GranCottage"
-- beehives and a honey stand in Gran's garden
for k, x in { -10, -7, 7, 10 } do
  local hv = Instance.new("Model"); hv.Name = "Hive"; hv.Parent = H
  for j = 0, 2 do P(hv, "Box", V(2, 0.9, 2), CF(at(x, -25 + (k % 2) * 1.5, 0.95 + j * 0.92)), j == 1 and C(232, 214, 160) or C(220, 196, 140), M.WoodPlanks) end
  P(hv, "Roof", V(2.4, 0.3, 2.4), CF(at(x, -25 + (k % 2) * 1.5, 3.8)), C(120, 90, 60), M.Wood)
  P(hv, "Stand", V(2.2, 0.5, 2.2), CF(at(x, -25 + (k % 2) * 1.5, 0.25)), oakDark, M.Wood)
end
-- garden fence
for x = -14, 14, 2 do if math.abs(x) > 3 then P(H, "Picket", V(0.3, 2.2, 0.3), CF(at(x, -21, 1.1)), C(220, 212, 194), M.Wood) end end
for _, sx in { -1, 1 } do P(H, "Rail", V(11, 0.25, 0.2), CF(at(sx * 8.5, -21, 1.6)), C(220, 212, 194), M.Wood) end
local kinds = { "TownhouseB", "Cottage", "TownhouseC", "Cottage" }
local spots = {
  { -34, -22 }, { -42, 0 }, { -36, 20 }, { 34, -22 }, { 40, -6 }, { 30, 40 }, { -6, 44 }, { 12, 46 }, { -30, -44 }, { 30, -46 }, { 0, -60 },
}
for k, s in ipairs(spots) do
  local m = kit(kinds[k % #kinds + 1], H, face(s[1], s[2], 0, 0), rng:NextNumber(0.95, 1.1)); m.Name = "House"
end
task.wait()

---------------------------------------------------------------- village life: market stalls, washing lines, chickens, cart, lamps, trees
local L = folder("Life")
for _, s in { { -20, 14 }, { 20, 14 }, { -22, -8 } } do
  kit("MarketStall", L, face(s[1], s[2], 0, 0))
  for k = 1, 2 do kit(rng:NextNumber() < 0.5 and "Barrel" or "Crate", L, face(s[1] + rng:NextNumber(-3, 3), s[2] + (k == 1 and 4 or -4), 0, 0)) end
end
local function washing(x, z, rot)
  local cf = CF(at(x, z)) * CFrame.Angles(0, rad(rot), 0)
  for _, sx in { -5, 5 } do P(L, "LinePost", V(0.35, 6, 0.35), cf * CF(sx, 3, 0), oakDark, M.Wood) end
  P(L, "Line", V(10, 0.08, 0.08), cf * CF(0, 5.6, 0), C(220, 210, 190), M.Fabric)
  local cols = { C(230, 230, 220), C(170, 70, 60), C(80, 110, 160), C(220, 200, 120), C(110, 140, 90) }
  for k = -2, 2 do P(L, "Cloth", V(1.5, 1.8 + (k % 2) * 0.6, 0.06), cf * CF(k * 1.9, 4.7 - (k % 2) * 0.3, 0), cols[k + 3], M.Fabric).CastShadow = true end
end
washing(-30, -12, 20); washing(26, 30, -35); washing(-14, 36, 70)
local function chicken(x, z, yaw)
  local cf = CF(at(x, z)) * CFrame.Angles(0, yaw, 0)
  local m = Instance.new("Model"); m.Name = "Chicken"; m.Parent = L
  P(m, "Body", V(0.9, 0.8, 1.1), cf * CF(0, 0.8, 0), C(236, 230, 214), M.SmoothPlastic)
  P(m, "Head", V(0.45, 0.5, 0.45), cf * CF(0, 1.35, -0.55), C(236, 230, 214), M.SmoothPlastic)
  P(m, "Comb", V(0.12, 0.25, 0.3), cf * CF(0, 1.7, -0.55), C(200, 40, 40), M.SmoothPlastic)
  P(m, "Beak", V(0.18, 0.12, 0.25), cf * CF(0, 1.32, -0.88), C(230, 170, 50), M.SmoothPlastic)
  P(m, "Tail", V(0.6, 0.5, 0.3), cf * CF(0, 1.1, 0.6), C(220, 214, 196), M.SmoothPlastic)
  for _, sx in { -0.2, 0.2 } do P(m, "Leg", V(0.1, 0.4, 0.1), cf * CF(sx, 0.2, 0), C(230, 170, 50), M.SmoothPlastic) end
end
for k = 1, 7 do chicken(rng:NextNumber(-18, 18), rng:NextNumber(-20, -14) + (k > 4 and 40 or 0), rng:NextNumber(0, 6.28)) end
-- a hay cart by the market
local cart = Instance.new("Model"); cart.Name = "HayCart"; cart.Parent = L
P(cart, "Bed", V(4, 0.5, 7), CF(at(-28, 26, 1.6)) * CFrame.Angles(0, rad(30), 0), oak, M.WoodPlanks)
P(cart, "Hay", V(3.6, 1.8, 6), CF(at(-28, 26, 2.8)) * CFrame.Angles(0, rad(30), 0), C(214, 184, 100), M.Grass)
for _, w in { { -1, -1 }, { 1, -1 }, { -1, 1 }, { 1, 1 } } do
  P(cart, "Wheel", V(0.4, 2.2, 2.2), CF(at(-28, 26, 1.1)) * CFrame.Angles(0, rad(30), 0) * CF(w[1] * 2.2, 0, w[2] * 2.4), oakDark, M.Wood, Enum.PartType.Cylinder)
end
for _, l in { { -12, -12 }, { 12, -12 }, { -14, 18 }, { 14, 18 }, { 32, 4 } } do
  local m = kit("LampPost", L, face(l[1], l[2], 0, 0))
  local top = m:FindFirstChildWhichIsA("BasePart", true)
  local pl = light(top, C(255, 212, 125), 1.3, 16); pl.Name = "LampLight"
end
for _, b in { { -9, 9 }, { 9, 9 } } do kit("Bench", L, face(b[1], b[2], 0, 0)) end
for _, f in { { -6, -21 }, { 6, -21 } } do kit("FlowerBed", L, face(f[1], f[2], 0, -40)) end
for k = 1, 30 do
  local a = rng:NextNumber(0, math.pi * 2); local d = rng:NextNumber(58, 130)
  local x, z = math.cos(a) * d, math.sin(a) * d
  if x < 70 or x > 110 then
    kit(({ "BigOak", "Tree", "BigPine", "Tree" })[rng:NextInteger(1, 4)], L, CF(at(x, z)) * CFrame.Angles(0, rng:NextNumber(0, 6.28), 0), rng:NextNumber(0.85, 1.2))
  end
end
for k = 1, 14 do kit(rng:NextNumber() < 0.5 and "Bush" or "Wildflowers", L, CF(at(rng:NextNumber(-50, 50), rng:NextNumber(-50, 50) > 0 and rng:NextNumber(30, 52) or rng:NextNumber(-52, -36))) * CFrame.Angles(0, rng:NextNumber(0, 6.28), 0)) end
task.wait()

---------------------------------------------------------------- the river (east), a footbridge, reeds; Tom's "drowning"
local RV = folder("River")
P(RV, "Water", V(22, 1, 400), CF(at(90, 0, -1.4)), C(70, 104, 120), M.Glass).Transparency = 0.15
P(RV, "Bed", V(24, 1, 400), CF(at(90, 0, -2.6)), C(90, 84, 66), M.Mud)
for _, sx in { -1, 1 } do
  P(RV, "Bank", V(4, 1.6, 400), CF(at(90 + sx * 12.5, 0, -0.6)), C(110, 98, 72), M.Mud)
  for k = 1, 24 do P(RV, "Reed", V(0.2, rng:NextNumber(1.6, 3), 0.2), CF(at(90 + sx * rng:NextNumber(10, 11.5), rng:NextNumber(-60, 60), 1)), C(110, 130, 60), M.Grass) end
  for k = 1, 8 do P(RV, "Rock", V(1.6, 1.1, 1.3), CF(at(90 + sx * 11, rng:NextNumber(-50, 50), 0.2)) * CFrame.Angles(0, rng:NextNumber(0, 6), 0), C(120, 116, 108), M.Slate, Enum.PartType.Ball) end
end
local bridge = Instance.new("Model"); bridge.Name = "Footbridge"; bridge.Parent = RV
for k = -5, 5 do P(bridge, "Plank", V(28, 0.4, 0.9), CF(at(90, k * 0.95, 1.4)), k % 2 == 0 and oak or C(100, 74, 50), M.WoodPlanks) end
for _, sz in { -5, 5 } do
  P(bridge, "Rail", V(28, 0.3, 0.3), CF(at(90, sz, 3.6)), oakDark, M.Wood)
  for x = -12, 12, 4 do P(bridge, "Post", V(0.35, 2.4, 0.35), CF(at(90 + x, sz, 2.6)), oakDark, M.Wood) end
end
-- Tom's cap caught on a reed downstream (the village's proof he drowned)
P(RV, "TomCap", V(1.1, 0.5, 1.2), CF(at(80, 30, 0.6)) * CFrame.Angles(0, rad(30), rad(12)), C(70, 90, 130), M.Fabric)
task.wait()

---------------------------------------------------------------- the orphanage (south-west), with its sign
local OR = folder("Orphanage")
local oh = kit("TownhouseB", OR, face(-58, 52, -20, 20), 1.25); oh.Name = "OrphanageHouse"
local ob = P(OR, "Board", V(9, 1.8, 0.3), CF(at(-50, 44, 7)) * CFrame.Angles(0, rad(-45), 0), C(70, 50, 34), M.Wood)
sign(ob, Enum.NormalId.Back, "ST. BRIDE'S HOME FOR CHILDREN", Enum.Font.Fantasy, C(236, 214, 160), 50)
for x = -64, -44, 2 do P(OR, "Railing", V(0.25, 3, 0.25), CF(at(x, 40 + (x + 64) * 0.2, 1.5)), C(40, 40, 44), M.Metal) end
P(OR, "Swing", V(0.2, 5, 0.2), CF(at(-66, 40, 2.5)), oakDark, M.Wood)
task.wait()

---------------------------------------------------------------- Asking Day dressing (hide this folder at night)
local F = folder("Festival")
local flagCols = { C(200, 60, 60), C(240, 200, 80), C(60, 120, 190), C(240, 240, 230), C(80, 150, 90) }
local function bunting(a, b, sag)
  local n = math.floor((b - a).Magnitude / 1.5)
  for k = 0, n do
    local u = k / n
    local p = a:Lerp(b, u) - V(0, sag * 4 * u * (1 - u), 0)
    local d = (b - a).Unit
    local fl = P(F, "Flag", V(0.9, 0.9, 0.05), CFrame.lookAt(p, p + d:Cross(V(0, 1, 0))) * CF(0, -0.45, 0) * CFrame.Angles(0, 0, rad(45)), flagCols[k % #flagCols + 1], M.Fabric)
    fl.CastShadow = false
  end
end
for _, e in { { -24, -18 }, { 24, -18 }, { -26, 16 }, { 24, 18 } } do bunting(at(0, 0, 8.4), at(e[1], e[2], 9), 2.5) end
local ban = P(F, "Banner", V(12, 2.2, 0.15), CF(at(0, -14, 9)), C(150, 40, 44), M.Fabric)
sign(ban, Enum.NormalId.Back, "ASKING DAY", Enum.Font.Fantasy, C(240, 220, 160), 60)
for _, sx in { -1, 1 } do P(F, "BannerPole", V(0.35, 10, 0.35), CF(at(sx * 6.2, -14, 5)), oakDark, M.Wood) end
-- a little stage of planks south of the well where the 13-year-olds wait, and a fiddler's stool
P(F, "Stage", V(10, 0.8, 4), CF(at(0, 10, 0.4)), oak, M.WoodPlanks)
kit("Stool", F, face(-7, 8, 0, 0))
for k = 1, 6 do kit("Bench", F, face(-12 + k * 4, 18, 0, 0)) end
---------------------------------------------------------------- the far village and hills: no empty horizon (Old Souls places are lived in)
local FAR = folder("Far")
for k = 0, 27 do
  local a = k / 28 * math.pi * 2 + rng:NextNumber(-0.05, 0.05)
  local d = rng:NextNumber(74, 96)
  local x, z = math.cos(a) * d, math.sin(a) * d
  if x < 66 then
    local m = kit(({ "Cottage", "TownhouseB", "TownhouseC" })[k % 3 + 1], FAR, face(x, z, 0, 0), rng:NextNumber(0.9, 1.15)); m.Name = "FarHouse"
  end
end
-- fields with fences and hay stacks beyond the houses (west and south)
for k = 0, 5 do
  local cx, cz = -150 + (k % 3) * 46, (k < 3) and 140 or -150
  local col = ({ C(170, 150, 80), C(110, 140, 70), C(150, 120, 70) })[k % 3 + 1]
  P(FAR, "Field", V(40, 1, 36), CF(at(cx, cz, -0.5)), col, M.Grass)
  for x = -20, 20, 4 do P(FAR, "FencePost", V(0.4, 2.4, 0.4), CF(at(cx + x, cz - 18, 1.2)), oakDark, M.Wood) end
  P(FAR, "FenceRail", V(40, 0.3, 0.25), CF(at(cx, cz - 18, 1.8)), oakDark, M.Wood)
  P(FAR, "HayStack", V(3, 3, 3), CF(at(cx + 8, cz + 6, 1.2)), C(214, 184, 100), M.Grass, Enum.PartType.Ball)
end
-- a windmill on the west rise and a church spire south: landmarks seen from the green
local mill = Instance.new("Model"); mill.Name = "Windmill"; mill.Parent = FAR
P(mill, "Tower", V(8, 18, 8), CF(at(-130, -40, 9)), C(220, 210, 190), M.Plaster)
P(mill, "Cap", V(9, 4, 9), CF(at(-130, -40, 20)), C(120, 70, 50), M.WoodPlanks)
for k = 0, 3 do P(mill, "Sail", V(1.4, 14, 0.3), CF(at(-130, -35.4, 20)) * CFrame.Angles(0, 0, rad(k * 90 + 20)) * CF(0, 7, 0), C(230, 224, 210), M.Fabric) end
local ch = Instance.new("Model"); ch.Name = "Church"; ch.Parent = FAR
P(ch, "Nave", V(14, 10, 22), CF(at(-20, 150, 5)), C(160, 152, 140), M.Brick)
P(ch, "Spire", V(6, 24, 6), CF(at(-20, 136, 12)), C(150, 142, 130), M.Brick)
P(ch, "Point", V(4, 8, 4), CF(at(-20, 136, 28)), C(90, 70, 60), M.Slate)
root.Parent = workspace
-- rolling hills all round at 230-420 studs (terrain), so the sky never meets flat grass
local TR = workspace.Terrain
for k = 0, 17 do
  local a = k / 18 * math.pi * 2 + rng:NextNumber(-0.1, 0.1)
  local d = rng:NextNumber(260, 380)
  local r = rng:NextNumber(70, 120)
  TR:FillBall(at(math.cos(a) * d, math.sin(a) * d, -r * 0.6), r, M.Grass)
end
return "village built: " .. #root:GetDescendants() .. " parts"
