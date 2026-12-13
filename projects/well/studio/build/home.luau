-- The Well Is Never Wrong: Gran's cottage interior, film-set style (open to +Z, floor apron in front).
-- Kitchen (left): the sink whose drain pipe runs down into the floor (the clue), honey jars, two loaves cooling, the basket.
-- Hearth (right): Gran's rocking chair and the narrator's stool, the reading book. Back right: Gran's bed with the lantern
-- that is never blown out. Back wall: a window onto the well (night: dark blue, the well's roof in silhouette).
-- Rebuilds workspace.WL_Home and ServerStorage.WL_Props (book, basket, lantern for hand props).
local O = Vector3.new(9600, 0, 0)
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material
local KIT = game.ServerStorage.SetKit
local old = workspace:FindFirstChild("WL_Home"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "WL_Home"
local function P(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or root; return p
end
local function at(x, z, y) return O + V(x, y or 0, z) end
-- a Ball part is always a sphere; an ellipsoid (loaf, glaze) is a block with a Sphere SpecialMesh
local function egg(p) p.Shape = Enum.PartType.Block; local m = Instance.new("SpecialMesh"); m.MeshType = Enum.MeshType.Sphere; m.Parent = p; return p end
local function kit(name, cf, scale) local m = KIT[name]:Clone(); if scale then m:ScaleTo(m:GetScale() * scale) end; m:PivotTo(cf); m.Parent = root; return m end
local function light(part, col, b, r, sh) local l = Instance.new("PointLight"); l.Color = col; l.Brightness = b; l.Range = r; l.Shadows = sh or false; l.Parent = part; return l end
local function sign(part, face, text, font, color, ppu)
  local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = ppu or 80
  g.LightInfluence = 0.6; g.Parent = part
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = text; t.Font = font
  t.TextScaled = true; t.TextColor3 = color; t.TextWrapped = true; t.Parent = g; return t
end
local W, D, H = 30, 20, 11
local wood, plaster, beam = C(112, 82, 56), C(204, 190, 162), C(78, 56, 38)
local honey = C(222, 152, 40)
-- shell
P(root, "Floor", V(W, 1, D + 6), CF(at(0, 3, -0.5)), wood, M.WoodPlanks)
P(root, "Back", V(W, H, 1), CF(at(0, -D / 2, H / 2)), plaster, M.Plaster)
local fw = P(root, "FrontWall", V(W, H, 1), CF(at(0, D / 2, H / 2)), wood, M.WoodPlanks); fw.CanQuery = false; fw.CastShadow = false   -- film-set flat: Shots hides it when the lens is outside
P(root, "Left", V(1, H, D), CF(at(-W / 2, 0, H / 2)), plaster, M.Plaster)
P(root, "Right", V(1, H, D), CF(at(W / 2, 0, H / 2)), plaster, M.Plaster)
P(root, "Ceiling", V(W, 1, D), CF(at(0, 0, H + 0.5)), C(96, 70, 46), M.WoodPlanks)
for x = -12, 12, 6 do P(root, "Beam", V(1, 1, D), CF(at(x, 0, H - 0.4)), beam, M.Wood) end
for _, x in { -W / 2 + 0.6, W / 2 - 0.6, -2 } do P(root, "Post", V(1, H, 1), CF(at(x, -D / 2 + 0.6, H / 2)), beam, M.Wood) end
P(root, "Skirting", V(W, 0.8, 0.3), CF(at(0, -D / 2 + 0.6, 0.4)), beam, M.Wood)
-- herbs and garlic hanging from the beams
for k = 1, 9 do
  local x = -13 + k * 2.4
  P(root, "Herb", V(0.5, 1.4, 0.5), CF(at(x, -4 + (k % 3) * 2, H - 1.6)), ({ C(110, 130, 70), C(150, 120, 70), C(220, 210, 180) })[k % 3 + 1], M.Grass)
end
-- back window onto the well (night outside). Panes dark blue, the well roof and a lamp glow beyond.
P(root, "WinFrame", V(6, 4.6, 0.4), CF(at(-7, -D / 2 + 0.55, 6.2)), beam, M.Wood)
P(root, "WinNight", V(5.4, 4, 0.2), CF(at(-7, -D / 2 + 0.7, 6.2)), C(16, 24, 52), M.Neon)   -- self-lit: room light washed plain panes pale
P(root, "WinMullionV", V(0.2, 4, 0.3), CF(at(-7, -D / 2 + 0.75, 6.2)), beam, M.Wood)
P(root, "WinMullionH", V(5.4, 0.2, 0.3), CF(at(-7, -D / 2 + 0.75, 6.2)), beam, M.Wood)
P(root, "WinWellRoof", V(1.8, 0.7, 0.1), CF(at(-6.4, -D / 2 + 0.82, 5.4)) * CFrame.Angles(0, 0, rad(0)), C(0, 0, 0), M.Neon)
P(root, "WinWellRing", V(1.3, 0.6, 0.1), CF(at(-6.4, -D / 2 + 0.82, 4.6)), C(0, 0, 0), M.Neon)
P(root, "WinLamp", V(0.25, 0.25, 0.1), CF(at(-8.6, -D / 2 + 0.85, 5.2)), C(255, 200, 110), M.Neon)
-- Gran beside the well with her lantern (E2: "from my window I saw Gran"); flat silhouette like the roof
P(root, "WinGran", V(0.42, 0.9, 0.1), CF(at(-4.95, -D / 2 + 0.82, 4.9)), C(0, 0, 0), M.Neon).CastShadow = false
P(root, "WinGranHead", V(0.3, 0.28, 0.1), CF(at(-4.95, -D / 2 + 0.82, 5.52)), C(0, 0, 0), M.Neon).CastShadow = false
P(root, "WinGranLamp", V(0.14, 0.16, 0.12), CF(at(-4.65, -D / 2 + 0.8, 4.7)), C(255, 200, 110), M.Neon).CastShadow = false
P(root, "Sill", V(6.4, 0.3, 0.9), CF(at(-7, -D / 2 + 0.95, 3.8)), beam, M.Wood)
for k = 1, 2 do P(root, "SillPot", V(0.6, 0.6, 0.6), CF(at(-8.6 + k * 1.2, -D / 2 + 1.0, 4.25)), C(170, 90, 60), M.SmoothPlastic, Enum.PartType.Cylinder).CFrame *= CFrame.Angles(0, 0, rad(90)) end
---------------------------------------------------------------- kitchen (left)
P(root, "Counter", V(3, 3.2, 12), CF(at(-W / 2 + 2, -2, 1.6)), C(120, 90, 62), M.WoodPlanks)
P(root, "CounterTop", V(3.3, 0.3, 12.2), CF(at(-W / 2 + 2, -2, 3.35)), C(150, 140, 126), M.Slate)
-- the sink: stone basin, a hand pump, and the drain pipe going DOWN into the floor (Gran: "never talk at the sink")
local sink = Instance.new("Model"); sink.Name = "Sink"; sink.Parent = root
P(sink, "Basin", V(2.4, 1.0, 3), CF(at(-W / 2 + 2, -4.5, 3.6)), C(160, 154, 144), M.Slate)
P(sink, "Bowl", V(2.0, 0.2, 2.6), CF(at(-W / 2 + 2, -4.5, 4.0)), C(70, 76, 80), M.SmoothPlastic)
P(sink, "PumpBody", V(0.6, 2.2, 0.6), CF(at(-W / 2 + 0.9, -4.5, 5.0)), C(60, 70, 66), M.Metal)
P(sink, "PumpSpout", V(1.1, 0.3, 0.3), CF(at(-W / 2 + 1.4, -4.5, 5.8)), C(60, 70, 66), M.Metal)
P(sink, "PumpHandle", V(0.2, 0.2, 1.8), CF(at(-W / 2 + 0.9, -3.8, 6.4)) * CFrame.Angles(rad(-25), 0, 0), C(60, 70, 66), M.Metal)
P(sink, "Drain", V(0.4, 3.2, 0.4), CF(at(-W / 2 + 2, -4.5, 1.5)), C(140, 102, 80), M.SmoothPlastic, Enum.PartType.Cylinder).CFrame = CF(at(-W / 2 + 2.9, -4.5, 1.6)) * CFrame.Angles(0, 0, rad(90))
P(sink, "DrainCollar", V(0.7, 0.15, 0.7), CF(at(-W / 2 + 2.9, -4.5, 0.05)), C(90, 84, 76), M.Metal)
-- a cloth over the edge, a cup, the pail
P(root, "Cloth", V(0.06, 1.2, 1.4), CF(at(-W / 2 + 3.55, -6.6, 2.9)), C(230, 220, 200), M.Fabric)
P(root, "Cup", V(0.4, 0.5, 0.4), CF(at(-W / 2 + 2, -6.8, 3.75)), C(200, 196, 186), M.SmoothPlastic, Enum.PartType.Cylinder).CFrame *= CFrame.Angles(0, 0, rad(90))
-- two loaves cooling on the counter (one for us, one for the birds), the basket beside them
for k = 0, 1 do
  egg(P(root, "Loaf" .. k, V(0.9, 0.75, 1.6), CF(at(-W / 2 + 2, 0.8 + k * 1.6, 3.85)), C(206, 150, 70), M.SmoothPlastic))
  egg(P(root, "Glaze" .. k, V(0.7, 0.3, 1.3), CF(at(-W / 2 + 2, 0.8 + k * 1.6, 4.12)), honey, M.Glass))
  for s = -1, 1 do P(root, "Score", V(0.75, 0.06, 0.12), CF(at(-W / 2 + 2, 0.8 + k * 1.6 + s * 0.4, 4.2)), C(236, 200, 140), M.SmoothPlastic) end
end
local basket = Instance.new("Model"); basket.Name = "Basket"; basket.Parent = root
P(basket, "Weave", V(1.0, 1.8, 1.8), CF(at(-W / 2 + 2, 4.0, 4.0)) * CFrame.Angles(0, 0, rad(90)), C(170, 128, 70), M.Fabric, Enum.PartType.Cylinder)
P(basket, "Handle", V(0.2, 1.4, 1.6), CF(at(-W / 2 + 2, 4.0, 5.0)), C(150, 110, 60), M.Wood)
P(basket, "RopeCoil", V(0.4, 1.2, 1.2), CF(at(-W / 2 + 2, 6.2, 3.7)) * CFrame.Angles(0, 0, rad(90)), C(184, 156, 110), M.Fabric, Enum.PartType.Cylinder)
-- honey shelves on the left wall: jars with labels, a honey dipper, the beekeeper's veil on a hook
for k, y in { 5.6, 7.6 } do
  P(root, "Shelf", V(1.2, 0.3, 9), CF(at(-W / 2 + 1.1, -1, y)), beam, M.Wood)
  for j = 1, 6 do
    local jar = P(root, "Jar", V(0.8, 0.8 + (j % 2) * 0.25, 0.8), CF(at(-W / 2 + 1.1, -4.9 + j * 1.25, y + 0.6 + (j % 2) * 0.12)), honey, M.Glass, Enum.PartType.Cylinder)
    jar.CFrame *= CFrame.Angles(0, 0, rad(90)); jar.Transparency = 0.1
    P(root, "JarLid", V(0.85, 0.15, 0.85), CF(at(-W / 2 + 1.1, -4.9 + j * 1.25, y + 1.05 + (j % 2) * 0.25)), C(200, 190, 160), M.Fabric)
  end
end
P(root, "Veil", V(0.3, 2.2, 1.6), CF(at(-W / 2 + 0.75, 6.3, 6.5)), C(236, 230, 210), M.Fabric)
-- an iron stove for the bread, by the counter end
P(root, "Oven", V(3, 4, 3.2), CF(at(-W / 2 + 2, -8, 2)), C(70, 66, 64), M.Metal)
local ov = P(root, "OvenGlow", V(0.2, 0.9, 1.6), CF(at(-W / 2 + 3.55, -8, 1.4)), C(255, 130, 50), M.Neon)
light(ov, C(255, 160, 90), 0.8, 8)
P(root, "Flue", V(0.8, 6, 0.8), CF(at(-W / 2 + 1.6, -8.4, 7)), C(60, 58, 56), M.Metal)
---------------------------------------------------------------- hearth (right): the fire, Gran's rocking chair, the narrator's stool, the book
P(root, "Hearth", V(2, 6, 7), CF(at(W / 2 - 1.5, -2, 3)), C(126, 116, 106), M.Brick)
P(root, "FireHole", V(0.6, 2.8, 3.8), CF(at(W / 2 - 2.3, -2, 1.7)), C(24, 18, 14), M.Slate)
local fire = P(root, "Fire", V(0.4, 1.3, 2.6), CF(at(W / 2 - 2.5, -2, 0.95)), C(255, 140, 50), M.Neon)
light(fire, C(255, 176, 100), 2.0, 24, true)
for k = -1, 1 do P(root, "Log", V(0.5, 0.5, 2.6), CF(at(W / 2 - 2.6, -2 + k * 0.5, 0.35)) * CFrame.Angles(0, rad(k * 12), 0), C(80, 56, 36), M.Wood, Enum.PartType.Cylinder).CFrame *= CFrame.Angles(0, rad(90), 0) end
P(root, "Mantel", V(2.8, 0.5, 8), CF(at(W / 2 - 1.6, -2, 6.4)), beam, M.Wood)
P(root, "Chimney", V(1.6, 4.5, 4.4), CF(at(W / 2 - 1.3, -2, 8.9)), C(126, 116, 106), M.Brick)
-- on the mantel: a clock, a framed drawing of Gran and a baby (the lie), candles
P(root, "Clock", V(0.8, 1.4, 1.1), CF(at(W / 2 - 1.5, -3.6, 7.35)), C(110, 70, 40), M.Wood)
local frame = P(root, "Portrait", V(0.15, 1.6, 1.3), CF(at(W / 2 - 2.18, -2.0, 7.5)), C(150, 110, 60), M.Wood)   -- on the chimney face (it was buried inside it)
local paper = P(root, "PortraitPaper", V(0.05, 1.3, 1.0), CF(at(W / 2 - 2.28, -2.0, 7.5)), C(238, 226, 196), M.SmoothPlastic)   -- cream insert: dark ink on bare wood did not read
sign(paper, Enum.NormalId.Left, "Gran\n& little bee", Enum.Font.IndieFlower, C(60, 40, 30), 90)
for k = 0, 1 do
  P(root, "MantelCandle", V(0.3, 0.7, 0.3), CF(at(W / 2 - 1.5, 0.8 + k * 0.7, 7.0)), C(236, 226, 200))
  local f = P(root, "MantelFlame", V(0.15, 0.25, 0.15), CF(at(W / 2 - 1.5, 0.8 + k * 0.7, 7.5)), C(255, 190, 90), M.Neon)
  light(f, C(255, 206, 140), 0.8, 9)
end
-- Gran's rocking chair: seat, back slats, rockers, a knitted blanket
local rock = Instance.new("Model"); rock.Name = "RockingChair"; rock.Parent = root
local rc = CF(at(W / 2 - 6, -0.5)) * CFrame.Angles(0, rad(-70), 0)
P(rock, "Seat", V(2.4, 0.3, 2.2), rc * CF(0, 1.9, 0), wood, M.Wood)
for _, sx in { -1.05, 1.05 } do
  P(rock, "Rocker", V(0.25, 0.3, 3.2), rc * CF(sx, 0.4, 0), beam, M.Wood)
  P(rock, "LegF", V(0.25, 1.6, 0.25), rc * CF(sx, 1.1, -0.9), beam, M.Wood)
  P(rock, "LegB", V(0.25, 1.6, 0.25), rc * CF(sx, 1.1, 0.9), beam, M.Wood)
  P(rock, "Arm", V(0.25, 0.25, 2.2), rc * CF(sx, 3.0, 0), beam, M.Wood)
end
for k = -2, 2 do P(rock, "Slat", V(0.3, 3, 0.2), rc * CF(k * 0.45, 3.4, 1.05), wood, M.Wood) end
P(rock, "Blanket", V(2.0, 2.4, 0.15), rc * CF(0, 3.0, 1.2), C(150, 70, 60), M.Fabric)
rock.WorldPivot = rc
-- the narrator's stool facing the fire, the reading book on it is a hand prop (WL_Props.Book)
kit("Stool", CF(at(W / 2 - 7, 4.5)) * CFrame.Angles(0, rad(-110), 0))
P(root, "Rug", V(8, 0.1, 6), CF(at(W / 2 - 7, 2, 0.05)), C(140, 60, 50), M.Fabric)
P(root, "BookPile", V(1.2, 0.9, 1.6), CF(at(W / 2 - 4, 5.5, 0.45)), C(120, 50, 40), M.SmoothPlastic)
-- a small table between them with tea and a candle
kit("Table", CF(at(W / 2 - 9.5, 0.5)) * CFrame.Angles(0, rad(90), 0), 0.7)
---------------------------------------------------------------- Gran's bed (back right) with the lantern that is never blown out
local function bed(x, z, rot, quilt, len)
  local cf = CF(at(x, z)) * CFrame.Angles(0, rad(rot), 0)
  P(root, "BedFrame", V(len, 1.4, 3.8), cf * CF(0, 0.9, 0), beam, M.Wood)
  P(root, "Mattress", V(len - 0.4, 0.8, 3.4), cf * CF(0, 1.9, 0), C(220, 210, 190), M.Fabric)
  P(root, "Quilt", V(len * 0.62, 0.3, 3.6), cf * CF(len * 0.14, 2.35, 0), quilt, M.Fabric)
  P(root, "Pillow", V(1.4, 0.6, 2.6), cf * CF(-len / 2 + 1, 2.55, 0), C(236, 230, 214), M.Fabric)
  P(root, "Headboard", V(0.5, 3.6, 3.8), cf * CF(-len / 2, 1.8, 0), beam, M.Wood)
end
bed(9, -7.4, 0, C(110, 70, 120), 7.2)          -- Gran's
bed(-1.5, -7.4, 180, C(70, 110, 80), 5.6)      -- the narrator's, under the window side
P(root, "Nightstand", V(1.8, 2.4, 1.8), CF(at(4.4, -8.4, 1.2)), wood, M.WoodPlanks)
local lantern = Instance.new("Model"); lantern.Name = "BedLantern"; lantern.Parent = root
P(lantern, "Base", V(0.9, 0.2, 0.9), CF(at(4.4, -8.4, 2.5)), C(44, 42, 40), M.Metal)
local glass = P(lantern, "Glass", V(0.7, 1.0, 0.7), CF(at(4.4, -8.4, 3.1)), C(255, 210, 130), M.Neon)
P(lantern, "Cap", V(0.9, 0.3, 0.9), CF(at(4.4, -8.4, 3.75)), C(44, 42, 40), M.Metal)
P(lantern, "Ring", V(0.1, 0.5, 0.5), CF(at(4.4, -8.4, 4.1)) * CFrame.Angles(0, rad(90), 0), C(44, 42, 40), M.Metal, Enum.PartType.Cylinder)
light(glass, C(255, 214, 150), 1.4, 14, true)
-- a wardrobe and a chest
P(root, "Wardrobe", V(4, 8, 2.2), CF(at(W / 2 - 3, -8.6, 4)), C(96, 66, 44), M.WoodPlanks)
P(root, "Chest", V(3.4, 1.8, 2), CF(at(13, -4.4, 0.9)), C(110, 74, 48), M.WoodPlanks)
---------------------------------------------------------------- the front door (left wall, front) and a notice of Asking Day
P(root, "DoorLeaf", V(0.4, 7.6, 3.8), CF(at(-W / 2 + 0.7, 7, 3.8)), C(96, 62, 38), M.WoodPlanks)
local notice = P(root, "Notice", V(3, 2.2, 0.1), CF(at(1.5, -D / 2 + 0.6, 6.8)), C(226, 214, 186), M.SmoothPlastic)
sign(notice, Enum.NormalId.Back, "ASKING DAY\nSUNDAY\nAll 13-year-olds\nat the well", Enum.Font.Fantasy, C(60, 40, 30), 70)
-- hanging lanterns over the kitchen and the hearth (the room reads warm but never murky)
for _, l in { { -9, -1 }, { 6, 2 } } do
  P(root, "Chain", V(0.1, 2.4, 0.1), CF(at(l[1], l[2], H - 1.2)), C(44, 42, 40), M.Metal)
  P(root, "LampCap", V(0.9, 0.3, 0.9), CF(at(l[1], l[2], H - 2.5)), C(44, 42, 40), M.Metal)
  local g = P(root, "LampGlass", V(0.7, 1.0, 0.7), CF(at(l[1], l[2], H - 3.15)), C(255, 214, 150), M.Neon)
  light(g, C(255, 222, 176), 1.6, 20, true)
end
root.Parent = workspace

-- hand props, kept in ServerStorage.WL_Props
local PR = game.ServerStorage:FindFirstChild("WL_Props"); if PR then PR:Destroy() end
PR = Instance.new("Folder"); PR.Name = "WL_Props"
local book = Instance.new("Model"); book.Name = "Book"; book.Parent = PR
P(book, "Cover", V(1.5, 0.12, 1.1), CF(0, 0, 0), C(90, 40, 34), M.Fabric)
P(book, "Pages", V(1.4, 0.1, 1.0), CF(0, 0.1, 0), C(232, 220, 190), M.SmoothPlastic)
book.WorldPivot = CF(0, 0, 0)
local hb = Instance.new("Model"); hb.Name = "Basket"; hb.Parent = PR
P(hb, "Weave", V(1.0, 1.8, 1.8), CF(0, 0, 0) * CFrame.Angles(0, 0, rad(90)), C(170, 128, 70), M.Fabric, Enum.PartType.Cylinder)
P(hb, "Handle", V(0.2, 1.4, 1.6), CF(0, 1.0, 0), C(150, 110, 60), M.Wood)
egg(P(hb, "Loaf", V(0.7, 0.6, 1.2), CF(0, 0.55, 0), C(206, 150, 70), M.SmoothPlastic))
hb.WorldPivot = CF(0, 1.6, 0)
local hl = Instance.new("Model"); hl.Name = "Lantern"; hl.Parent = PR
P(hl, "Base", V(0.8, 0.2, 0.8), CF(0, -0.55, 0), C(44, 42, 40), M.Metal)
local hg = P(hl, "Glass", V(0.6, 0.9, 0.6), CF(0, 0, 0), C(215, 160, 90), M.Neon)   -- dimmer neon: less bloom on the hand
P(hl, "Cap", V(0.8, 0.25, 0.8), CF(0, 0.55, 0), C(44, 42, 40), M.Metal)
P(hl, "Bail", V(0.08, 0.6, 0.6), CF(0, 0.9, 0), C(44, 42, 40), M.Metal)
light(hg, C(255, 214, 150), 0.35, 12, true)   -- 1.6 a stud from the body blew Gran's whites out (QA vs Old Souls)
hl.WorldPivot = CF(0, 1.1, 0)
local stone = Instance.new("Model"); stone.Name = "AskStone"; stone.Parent = PR
P(stone, "Stone", V(0.5, 0.4, 0.5), CF(0, 0, 0), C(160, 152, 140), M.Slate, Enum.PartType.Ball)
stone.WorldPivot = CF(0, 0, 0)
PR.Parent = game.ServerStorage
return "home built: " .. #root:GetDescendants() .. " parts; props " .. #PR:GetChildren()
