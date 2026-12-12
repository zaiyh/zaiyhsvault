-- Name Bell: home, Mum's cottage interior, film-set style (open to +Z, floor apron in front). Night: fire and candles.
-- Hero props: Mum's coat on its peg with the tower key and tomorrow's list, Dad's mining helmet and pick on the wall.
-- Also builds ServerStorage.NB_Props (key, list, mint) for hand props in any shot. Rebuilds workspace.NB_Home.
local O = Vector3.new(6300, 0, 0)
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material
local KIT = game.ServerStorage.SetKit
local old = workspace:FindFirstChild("NB_Home"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "NB_Home"
local function P(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or root; return p
end
local function at(x, z, y) return O + V(x, y or 0, z) end
local function kit(name, cf, scale) local m = KIT[name]:Clone(); if scale then m:ScaleTo(m:GetScale() * scale) end; m:PivotTo(cf); m.Parent = root; return m end
local function sign(part, face, text, font, color, ppu)
  local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = ppu or 80
  g.LightInfluence = 0.6; g.Parent = part
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = text; t.Font = font
  t.TextScaled = true; t.TextColor3 = color; t.TextWrapped = true; t.Parent = g; return t
end
local W, D, H = 26, 18, 11
local wood, plaster, beam = C(112, 82, 56), C(196, 178, 150), C(78, 56, 38)
-- shell: floor, back wall, side walls, ceiling beams; front open (+Z) with an apron
P(root, "Floor", V(W, 1, D + 6), CF(at(0, 3, -0.5)), wood, M.WoodPlanks)
P(root, "Back", V(W, H, 1), CF(at(0, -D / 2, H / 2)), plaster, M.Plaster)
P(root, "Left", V(1, H, D), CF(at(-W / 2, 0, H / 2)), plaster, M.Plaster)
P(root, "Right", V(1, H, D), CF(at(W / 2, 0, H / 2)), plaster, M.Plaster)
P(root, "Ceiling", V(W, 1, D), CF(at(0, 0, H + 0.5)), C(96, 70, 46), M.WoodPlanks)
for x = -10, 10, 5 do P(root, "Beam", V(1, 1, D), CF(at(x, 0, H - 0.4)), beam, M.Wood) end
for _, x in { -W / 2 + 0.6, W / 2 - 0.6 } do P(root, "Post", V(1, H, 1), CF(at(x, -D / 2 + 0.6, H / 2)), beam, M.Wood) end
P(root, "Skirting", V(W, 0.8, 0.3), CF(at(0, -D / 2 + 0.6, 0.4)), beam, M.Wood)
-- window in the back wall: night outside, the tower lit in the distance
P(root, "WinFrame", V(5, 4, 0.4), CF(at(-6, -D / 2 + 0.55, 6)), beam, M.Wood)
P(root, "WinNight", V(4.4, 3.4, 0.2), CF(at(-6, -D / 2 + 0.7, 6)), C(24, 34, 70), M.SmoothPlastic)
P(root, "WinMullion", V(0.2, 3.4, 0.3), CF(at(-6, -D / 2 + 0.75, 6)), beam, M.Wood)
P(root, "WinTower", V(0.6, 2.2, 0.1), CF(at(-5.2, -D / 2 + 0.82, 5.6)), C(40, 44, 70), M.SmoothPlastic)
P(root, "WinTowerGlow", V(0.3, 0.3, 0.1), CF(at(-5.2, -D / 2 + 0.85, 6.4)), C(255, 200, 110), M.Neon)
P(root, "Sill", V(5.4, 0.3, 0.8), CF(at(-6, -D / 2 + 0.9, 3.9)), beam, M.Wood)
-- fireplace on the right wall
P(root, "Hearth", V(2, 6, 6), CF(at(W / 2 - 1.5, -3, 3)), C(120, 110, 100), M.Brick)
P(root, "FireHole", V(0.6, 2.6, 3.4), CF(at(W / 2 - 2.3, -3, 1.6)), C(24, 18, 14), M.Slate)
local fire = P(root, "Fire", V(0.4, 1.2, 2.4), CF(at(W / 2 - 2.5, -3, 0.9)), C(255, 140, 50), M.Neon)
local fl = Instance.new("PointLight"); fl.Color = C(255, 160, 80); fl.Brightness = 2.2; fl.Range = 22; fl.Shadows = true; fl.Parent = fire
P(root, "Mantel", V(2.8, 0.5, 7), CF(at(W / 2 - 1.6, -3, 6.2)), beam, M.Wood)
P(root, "Chimney", V(1.6, 5, 4), CF(at(W / 2 - 1.3, -3, 8.6)), C(120, 110, 100), M.Brick)
-- Dad's mining helmet and pick above the mantel: "My dad was rung Miner"
P(root, "HelmetDome", V(1.2, 1.2, 1.2), CF(at(W / 2 - 1.1, 1.2, 7.2)), C(150, 120, 50), M.SmoothPlastic, Enum.PartType.Ball)
P(root, "HelmetBrim", V(0.2, 1.7, 1.7), CF(at(W / 2 - 1.1, 1.2, 6.85)) * CFrame.Angles(0, 0, rad(90)), C(130, 100, 40), M.SmoothPlastic, Enum.PartType.Cylinder)
P(root, "HelmetLamp", V(0.3, 0.4, 0.4), CF(at(W / 2 - 1.75, 1.2, 7.35)), C(230, 220, 180), M.SmoothPlastic, Enum.PartType.Cylinder)
P(root, "PickHandle", V(0.25, 3.6, 0.25), CF(at(W / 2 - 0.7, 2.8, 6)) * CFrame.Angles(rad(30), 0, 0), C(110, 80, 50), M.Wood)
P(root, "PickHead", V(0.3, 0.4, 2.6), CF(at(W / 2 - 0.7, 3.45, 7.4)) * CFrame.Angles(rad(30), 0, 0), C(80, 80, 86), M.Metal)
-- beds: Mum's along the back wall, the narrator's under the window
local function bed(x, z, rot, quilt)
  local cf = CF(at(x, z)) * CFrame.Angles(0, rad(rot), 0)
  P(root, "BedFrame", V(7, 1.4, 3.6), cf * CF(0, 0.9, 0), beam, M.Wood)
  P(root, "Mattress", V(6.6, 0.8, 3.2), cf * CF(0, 1.9, 0), C(220, 210, 190), M.Fabric)
  P(root, "Quilt", V(4.4, 0.3, 3.4), cf * CF(0.9, 2.35, 0), quilt, M.Fabric)
  P(root, "Pillow", V(1.4, 0.6, 2.4), cf * CF(-2.4, 2.55, 0), C(236, 230, 214), M.Fabric)
  P(root, "Headboard", V(0.5, 3.4, 3.6), cf * CF(-3.4, 1.7, 0), beam, M.Wood)
end
bed(-8, -6.8, 0, C(150, 66, 56))
bed(4, -6.8, 180, C(70, 110, 80))
-- table with bread (the basket she takes to the tower every night), stools, candle
kit("Table", CF(at(-3, 1)) * CFrame.Angles(0, rad(90), 0))
kit("Stool", CF(at(-6, 1.5)))
kit("Stool", CF(at(0, 0.5)))
for k = 1, 3 do P(root, "Loaf", V(1.3, 0.7, 0.8), CF(at(-3.6 + k * 0.7, 0.6 + k * 0.4, 3.5)), C(196, 140, 72), M.SmoothPlastic, Enum.PartType.Ball) end
P(root, "Basket", V(0.9, 1.6, 1.6), CF(at(-1.8, 2.2, 3.55)) * CFrame.Angles(0, 0, rad(90)), C(170, 128, 70), M.Fabric, Enum.PartType.Cylinder)
P(root, "CandleT", V(0.3, 0.8, 0.3), CF(at(-4.2, 2.4, 3.5)), C(236, 226, 200))
local cf_ = P(root, "CandleFlame", V(0.18, 0.3, 0.18), CF(at(-4.2, 2.4, 4.05)), C(255, 190, 90), M.Neon)
local cl = Instance.new("PointLight"); cl.Color = C(255, 196, 120); cl.Range = 12; cl.Brightness = 1.4; cl.Shadows = false; cl.Parent = cf_
-- shelves with jars and pots on the left wall
for k, y in { 4.5, 6.8 } do
  P(root, "Shelf", V(1.2, 0.3, 7), CF(at(-W / 2 + 1.1, -2, y)), beam, M.Wood)
  for j = 1, 5 do
    local col = ({ C(160, 90, 60), C(90, 120, 140), C(200, 180, 120), C(120, 80, 60), C(150, 150, 130) })[(j + k) % 5 + 1]
    P(root, "Jar", V(0.7, 0.9 + (j % 2) * 0.3, 0.7), CF(at(-W / 2 + 1.1, -5 + j * 1.3, y + 0.6 + (j % 2) * 0.15)), col, M.SmoothPlastic, Enum.PartType.Cylinder).CFrame *= CFrame.Angles(0, 0, rad(90))
  end
end
-- rug, barrel, crate, a broom by the door
P(root, "Rug", V(8, 0.1, 5), CF(at(-2, 2, 0.05)), C(140, 60, 50), M.Fabric)
kit("Barrel", CF(at(W / 2 - 2, -7.4)))
kit("Crate", CF(at(W / 2 - 4.4, -7.6)) * CFrame.Angles(0, rad(12), 0))
-- the door (left wall, near the front) and Mum's coat on a peg beside it, key and list in the pocket
P(root, "DoorLeaf", V(0.4, 7.4, 3.8), CF(at(-W / 2 + 0.7, 4, 3.7)), C(96, 62, 38), M.WoodPlanks)
P(root, "DoorFrame", V(0.6, 0.6, 4.6), CF(at(-W / 2 + 0.6, 4, 7.6)), beam, M.Wood)
P(root, "Peg", V(0.9, 0.25, 0.25), CF(at(-W / 2 + 0.95, -0.6, 7.2)), beam, M.Wood)
local coat = Instance.new("Model"); coat.Name = "MumCoat"; coat.Parent = root
local cx, cz = -W / 2 + 1.25, -0.6
P(coat, "Shoulders", V(0.7, 0.8, 2.4), CF(at(cx, cz, 6.6)), C(96, 66, 44), M.Fabric)
P(coat, "Body", V(0.6, 4.2, 2.2), CF(at(cx, cz, 4.3)), C(102, 70, 46), M.Fabric)
P(coat, "Hem", V(0.62, 0.3, 2.3), CF(at(cx, cz, 2.3)), C(70, 48, 32), M.Fabric)
P(coat, "Collar", V(0.75, 0.5, 1.4), CF(at(cx + 0.05, cz, 7.1)), C(44, 62, 120), M.Fabric)
P(coat, "Pocket", V(0.66, 1.0, 1.0), CF(at(cx + 0.03, cz + 0.5, 3.8)), C(84, 56, 36), M.Fabric)
for _, sz in { -1, 1 } do   -- empty sleeves hang down the sides
  P(coat, "Sleeve", V(0.55, 3.6, 0.7), CF(at(cx + 0.12, cz + sz * 1.3, 4.9)) * CFrame.Angles(sz * rad(6), 0, 0), C(92, 62, 40), M.Fabric)
  P(coat, "Cuff", V(0.6, 0.35, 0.75), CF(at(cx + 0.12, cz + sz * 1.42, 3.0)), C(70, 48, 32), M.Fabric)
end
P(coat, "KeyGlint", V(0.1, 0.5, 0.18), CF(at(cx + 0.36, cz + 0.62, 4.3)), C(110, 104, 96), M.Metal)   -- the key bow peeks out
for k = 0, 2 do P(coat, "Button", V(0.1, 0.25, 0.25), CF(at(cx + 0.32, cz - 0.2, 5.8 - k * 1.1)), C(200, 170, 90), M.SmoothPlastic, Enum.PartType.Ball) end
-- a story sign on the wall: the ringing-day notice (Old Souls carries the story in signs)
local notice = P(root, "Notice", V(3, 2.2, 0.1), CF(at(4, -D / 2 + 0.6, 6.6)), C(226, 214, 186), M.SmoothPlastic)
sign(notice, Enum.NormalId.Back, "RINGING DAY\nFRIDAY\nAt dawn", Enum.Font.Fantasy, C(60, 40, 30), 70)
root.Parent = workspace

-- hand props, kept in ServerStorage.NB_Props
local PR = game.ServerStorage:FindFirstChild("NB_Props"); if PR then PR:Destroy() end
PR = Instance.new("Folder"); PR.Name = "NB_Props"
local key = Instance.new("Model"); key.Name = "Key"; key.Parent = PR
P(key, "Bow", V(0.12, 0.7, 0.7), CF(0, 0, 0) * CFrame.Angles(0, 0, rad(90)), C(70, 66, 62), M.Metal, Enum.PartType.Cylinder)
P(key, "Shaft", V(0.14, 0.14, 1.6), CF(0, 0, -1.1), C(70, 66, 62), M.Metal)
P(key, "Bit", V(0.12, 0.45, 0.3), CF(0, -0.25, -1.7), C(70, 66, 62), M.Metal)
key.WorldPivot = CF(0, 0, -0.6)
local list = Instance.new("Model"); list.Name = "List"; list.Parent = PR
local paper = P(list, "Paper", V(1.6, 2.2, 0.03), CF(0, 0, 0), C(238, 228, 204), M.SmoothPlastic)
sign(paper, Enum.NormalId.Front, "Ringing - Friday\n\nAda Pike - Miner\nJon Hale - Miner\nBess Orr - Miner\nTomas Reed - Miner\n\nWren - Silent", Enum.Font.IndieFlower, C(40, 40, 70), 160).TextXAlignment = Enum.TextXAlignment.Left
list.WorldPivot = CF(0, -1.1, 0)
local mint = Instance.new("Model"); mint.Name = "Mint"; mint.Parent = PR
P(mint, "Wrap", V(0.18, 0.5, 0.5), CF(0, 0, 0) * CFrame.Angles(0, 0, rad(90)), C(240, 240, 240), M.SmoothPlastic, Enum.PartType.Cylinder)
P(mint, "Stripe", V(0.2, 0.52, 0.1), CF(0, 0, 0), C(200, 40, 40), M.SmoothPlastic)
PR.Parent = game.ServerStorage
return "home built: " .. #root:GetDescendants() .. " parts; props " .. #PR:GetChildren()
