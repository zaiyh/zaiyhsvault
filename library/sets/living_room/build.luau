-- Living room at night, built the Old Souls way (lab/old-souls-deep-look.md, 2026-12-13):
--   smooth painted parts (texture only on the big floor), one warm gold palette, practical lights IN the frame
--   (floor lamp, table lamp, pendant, candle, string lights, TV glow, a night street of lit windows outside),
--   story signs you can change at the top (calendar, clock, photo captions, wall sign).
-- Film-set style: open to +Z. Rebuilds workspace.SetLiving. Origin O, floor top at y = 0.
-- Seat: the sofa seat top is y = 2.0, centre (O.X - 2, O.Z - 8.2); sit someone with R6Actions sitDown { seat = 2.0, back = 1.8 }.
local O = Vector3.new(10400, 0, 0)
local SIGNS = {
  calendar = "DECEMBER", day = "14", clock = { h = 9, m = 41 },
  wall = "HOME", photos = { "MIA 7", "LAKE 2019", "MOM + DAD" },
}
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material
local old = workspace:FindFirstChild("SetLiving"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetLiving"
local function P(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or root; return p
end
local function at(x, z, y) return O + V(x, y or 0, z) end
local function light(part, col, b, r, sh) local l = Instance.new("PointLight"); l.Color = col; l.Brightness = b; l.Range = r; l.Shadows = sh or false; l.Parent = part; return l end
-- a lamp the eye should catch: a bright short light plus a dim long one, so the room fills without dead-black corners
-- and without flattening the pool (lab/roblox-studio-know-how.md, "Lighting and atmosphere", 2026-12-13)
local function lamp(part, col, b, r, sh) light(part, col, b, r, sh); return light(part, col, b * 0.3, math.min(60, r * 3)) end
local function text(part, face, s, color, font, ppu)
  local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = ppu or 60
  g.LightInfluence = 0.8; g.Parent = part
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = s
  t.Font = font or Enum.Font.FredokaOne; t.TextScaled = true; t.TextColor3 = color; t.Parent = g; return t
end
local function cyl(parent, name, d, h, cf, color, mat)   -- an upright cylinder (Roblox cylinders lie along X)
  return P(parent, name, V(h, d, d), cf * CFrame.Angles(0, 0, rad(90)), color, mat, Enum.PartType.Cylinder)
end

-- palette: one warm gold mood (Old Souls: one colour per set), small teal and red accents
local wall, wainscot, trim, ceil = C(204, 192, 172), C(128, 96, 72), C(84, 60, 42), C(196, 186, 168)
local wood, woodDark, mustard, mustardHi = C(150, 98, 58), C(104, 66, 38), C(206, 136, 50), C(224, 158, 70)
local cream, red, teal, warmLight = C(244, 228, 200), C(158, 58, 44), C(58, 128, 136), C(255, 238, 222)
local W, D, H = 34, 22, 12

-- shell
P(root, "Floor", V(W, 1, D + 8), CF(at(0, 4, -0.5)), wood, M.WoodPlanks)   -- the one big textured surface
P(root, "Ceiling", V(W, 1, D), CF(at(0, 0, H + 0.5)), ceil)
P(root, "Left", V(1, H, D), CF(at(-W / 2, 0, H / 2)), wall)
P(root, "Right", V(1, H, D), CF(at(W / 2, 0, H / 2)), wall)
-- back wall with a window opening x 4..12, y 3.5..9 and a doorway x -15..-11, y 0..8
local back = Instance.new("Model"); back.Name = "BackWall"; back.Parent = root
P(back, "B1", V(2, H, 1), CF(at(-16, -D / 2, H / 2)), wall)
P(back, "B2", V(15, H, 1), CF(at(-3.5, -D / 2, H / 2)), wall)
P(back, "B3", V(5, H, 1), CF(at(14.5, -D / 2, H / 2)), wall)
P(back, "OverDoor", V(4, H - 8, 1), CF(at(-13, -D / 2, 8 + (H - 8) / 2)), wall)
P(back, "UnderWin", V(8, 3.5, 1), CF(at(8, -D / 2, 1.75)), wall)
P(back, "OverWin", V(8, H - 9, 1), CF(at(8, -D / 2, 9 + (H - 9) / 2)), wall)
-- wainscot band, chair rail, baseboard, crown: the trim lines that make a Roblox room read as a room
for _, s in { { V(W - 1, 3.6, 0.2), CF(at(0, -D / 2 + 0.6, 1.8)) }, { V(0.2, 3.6, D - 1), CF(at(-W / 2 + 0.6, 0, 1.8)) }, { V(0.2, 3.6, D - 1), CF(at(W / 2 - 0.6, 0, 1.8)) } } do
  P(root, "Wainscot", s[1], s[2], wainscot)
end
for _, y in { 3.7, 0.35 } do
  P(root, "Trim", V(W - 1, y > 1 and 0.25 or 0.7, 0.35), CF(at(0, -D / 2 + 0.7, y)), trim)
  P(root, "Trim", V(0.35, y > 1 and 0.25 or 0.7, D - 1), CF(at(-W / 2 + 0.7, 0, y)), trim)
  P(root, "Trim", V(0.35, y > 1 and 0.25 or 0.7, D - 1), CF(at(W / 2 - 0.7, 0, y)), trim)
end
P(root, "Crown", V(W - 1, 0.5, 0.5), CF(at(0, -D / 2 + 0.75, H - 0.25)), trim)
-- striped wallpaper above the rail (wall detail: the first build measured 70% flat area vs his 52%)
local stripe = C(186, 172, 150)
-- wallpaper stripes taken out 2026-12-13: their fine lines made the frame busier than his (edges 6.5% vs his 3.5-6)
for x = -16, -17, 1.4 do
  if not (x > 3.6 and x < 12.4) and not (x > -15.4 and x < -10.6) then P(root, "Stripe", V(0.5, H - 4.6, 0.06), CF(at(x, -D / 2 + 0.53, 3.85 + (H - 4.6) / 2)), stripe).CanQuery = false end
end
for z = -10, -11, 1.4 do
  for _, x in { -W / 2 + 0.53, W / 2 - 0.53 } do P(root, "Stripe", V(0.06, H - 4.6, 0.5), CF(at(x, z, 3.85 + (H - 4.6) / 2)), stripe).CanQuery = false end
end
-- the wainscot and rail stop at the doorway and window: cut them there with wall-coloured fills
P(root, "DoorGap", V(4, 4.2, 0.6), CF(at(-13, -D / 2 + 0.6, 2.1)), C(30, 24, 20))

-- doorway into a dark hall with a little warm spill
P(root, "DoorFrameL", V(0.4, 8.2, 0.7), CF(at(-15.2, -D / 2 + 0.2, 4.1)), trim)
P(root, "DoorFrameR", V(0.4, 8.2, 0.7), CF(at(-10.8, -D / 2 + 0.2, 4.1)), trim)
P(root, "DoorFrameT", V(4.8, 0.4, 0.7), CF(at(-13, -D / 2 + 0.2, 8.1)), trim)
P(root, "Hall", V(5, 8, 0.5), CF(at(-13, -D / 2 - 3, 4)), C(44, 32, 26))
P(root, "HallFloor", V(5, 0.5, 3), CF(at(-13, -D / 2 - 1.5, -0.25)), woodDark)
light(P(root, "HallGlow", V(0.5, 0.5, 0.5), CF(at(-13, -D / 2 - 2, 7)), C(60, 40, 30)), warmLight, 0.5, 8)

-- window: frame, cross, sill, glass, curtains, radiator; outside a night street with lit windows
local win = Instance.new("Model"); win.Name = "Window"; win.Parent = root
for _, s in { { V(8.6, 0.45, 0.6), at(8, -D / 2 + 0.1, 3.5) }, { V(8.6, 0.45, 0.6), at(8, -D / 2 + 0.1, 9) }, { V(0.45, 5.9, 0.6), at(3.9, -D / 2 + 0.1, 6.25) },
  { V(0.45, 5.9, 0.6), at(12.1, -D / 2 + 0.1, 6.25) }, { V(0.25, 5.5, 0.4), at(8, -D / 2 + 0.1, 6.25) }, { V(8, 0.25, 0.4), at(8, -D / 2 + 0.1, 6.6) } } do
  P(win, "Frame", s[1], CF(s[2]), cream)
end
P(win, "Sill", V(9.4, 0.3, 1.2), CF(at(8, -D / 2 + 0.6, 3.3)), cream)
local glass = P(win, "Glass", V(7.8, 5.2, 0.1), CF(at(8, -D / 2, 6.25)), C(70, 80, 120), M.Glass); glass.Transparency = 0.75
for _, x in { 2.6, 13.4 } do
  for k = -1, 1 do P(win, "Curtain", V(0.9, 8.6, 0.35), CF(at(x + k * 0.75, -D / 2 + 0.75 + (k % 2) * 0.2, 5.1)), red) end
end
P(win, "Rod", V(12.6, 0.18, 0.18), CF(at(8, -D / 2 + 0.85, 9.6)), C(190, 150, 70), M.Metal)
local rad0 = P(win, "Radiator", V(6, 2, 0.5), CF(at(8, -D / 2 + 0.85, 1.6)), cream)
for x = -2.6, 2.6, 0.65 do P(win, "Fin", V(0.2, 1.9, 0.6), CF(rad0.Position + V(x, 0, 0.1)), C(232, 216, 190)) end
-- a lantern on the sill: the window corner gets its own practical (a dark corner went to silhouette in the test)
cyl(win, "SillLantern", 0.7, 0.9, CF(at(10.6, -D / 2 + 0.7, 3.9)), C(60, 44, 32))
lamp(P(win, "SillFlame", V(0.35, 0.45, 0.35), CF(at(10.6, -D / 2 + 0.7, 4.55)), C(255, 196, 110), M.Neon, Enum.PartType.Ball), warmLight, 1.2, 11)
-- the street outside: a building across the road whose lit windows are the "little lights" Old Souls is full of
local out = Instance.new("Model"); out.Name = "Outside"; out.Parent = root
P(out, "Road", V(60, 0.5, 30), CF(at(8, -D / 2 - 16, -1.2)), C(28, 28, 36))
local bldg = P(out, "Building", V(44, 34, 2), CF(at(8, -D / 2 - 24, 15)), C(56, 46, 72))
local rng = Random.new(41)
for cx = -9, 9 do
  for cy = 0, 6 do
    local p = bldg.Position + V(cx * 2.3, -14 + cy * 4.4, 1.1)
    local lit = rng:NextNumber() < 0.55
    local col = lit and (rng:NextNumber() < 0.8 and C(255, 190, 110) or C(170, 200, 255)) or C(40, 36, 56)
    P(out, "Win", V(1.3, 2.2, 0.2), CF(p), col, lit and M.Neon or M.SmoothPlastic)
  end
end
local moon = P(out, "Moon", V(5, 5, 5), CF(at(22, -D / 2 - 40, 36)), C(255, 244, 214), M.Neon, Enum.PartType.Ball)
local post = P(out, "StreetLampPost", V(0.4, 9, 0.4), CF(at(1, -D / 2 - 8, 4.5)), C(30, 30, 34))
lamp(P(out, "StreetLamp", V(1.1, 0.7, 1.1), CF(at(1, -D / 2 - 8, 9)), warmLight, M.Neon), warmLight, 1.2, 14)

-- string lights over the window and along the bookshelf: small warm bulbs, every fourth one lights the wall
local function stringLights(a, b, n, sag)
  n = math.min(n, math.floor((b - a).Magnitude / 0.9))   -- bulbs at least 0.9 studs apart: packed bulbs merged into a white tube on camera
  for i = 0, n do
    local u = i / n; local p = a:Lerp(b, u) - V(0, sag * 4 * u * (1 - u), 0)
    local bulb = P(root, "Bulb", V(0.35, 0.35, 0.35), CF(p), C(255, 246, 220), M.Neon, Enum.PartType.Ball)
    bulb.CanQuery = false; bulb.CastShadow = false
    if i % 4 == 0 then light(bulb, warmLight, 0.35, 5) end
  end
end
stringLights(at(2.2, -D / 2 + 1, 10.2), at(13.8, -D / 2 + 1, 10.2), 18, 0.7)
stringLights(at(-16, -6.8, 9.6), at(-16, -1.2, 9.6), 10, 0.4)
-- head-height runs behind where people stand and sit: lights in frame behind faces, like his rooms
stringLights(at(-11, -D / 2 + 0.9, 6.9), at(2.5, -D / 2 + 0.9, 6.9), 44, 0.5)
stringLights(at(-11, -D / 2 + 0.9, 5.3), at(2.5, -D / 2 + 0.9, 5.3), 44, 0.4)
stringLights(at(-16, -9, 6.6), at(-16, 6, 6.6), 44, 0.5)
stringLights(at(16, -9, 7.2), at(16, 6, 7.2), 44, 0.5)
stringLights(at(4, -D / 2 + 0.9, 2.9), at(12, -D / 2 + 0.9, 2.9), 26, 0.2)
-- fairy lights along the ceiling edges: the "little lights" Old Souls rooms are full of
stringLights(at(-16, -10, 11.3), at(-16, 9, 11.3), 22, 0.5)
stringLights(at(16, -10, 11.3), at(16, 9, 11.3), 22, 0.5)
stringLights(at(-16, -10.2, 11.3), at(2, -10.2, 11.3), 20, 0.6)

-- sofa (mustard), facing +Z against the back wall
local sofa = Instance.new("Model"); sofa.Name = "Sofa"; sofa.Parent = root
local S0 = CF(at(-2, -8.4, 0))
P(sofa, "Base", V(10, 1.2, 3.4), S0 * CF(0, 0.85, 0), mustard)
for k = -1, 1 do
  P(sofa, "Seat", V(3.12, 0.6, 3.0), S0 * CF(k * 3.2, 1.7, 0.15), mustardHi)
  P(sofa, "BackCushion", V(3.0, 1.9, 0.7), S0 * CF(k * 3.2, 2.85, -1.2) * CFrame.Angles(rad(-8), 0, 0), mustardHi)
end
P(sofa, "Back", V(10, 2.6, 0.9), S0 * CF(0, 2.5, -1.6), mustard)
for _, x in { -5.45, 5.45 } do P(sofa, "Arm", V(0.9, 2.1, 3.4), S0 * CF(x, 1.45, 0), mustard) end
for _, x in { -4.7, 4.7 } do for _, z in { -1.4, 1.4 } do P(sofa, "Leg", V(0.35, 0.3, 0.35), S0 * CF(x, 0.15, z), woodDark) end end
P(sofa, "Pillow", V(1.5, 1.3, 0.45), S0 * CF(-4.2, 2.6, -0.65) * CFrame.Angles(rad(-12), rad(18), rad(8)), cream)
P(sofa, "Pillow", V(1.4, 1.2, 0.45), S0 * CF(4.2, 2.6, -0.65) * CFrame.Angles(rad(-12), rad(-18), rad(-8)), teal)
P(sofa, "Throw", V(1.1, 0.2, 3.5), S0 * CF(5.45, 2.55, 0.1), red)
P(sofa, "ThrowDrop", V(0.2, 1.6, 3.2), S0 * CF(5.95, 1.8, 0.1), red)

-- armchair (red) at the right, angled toward the sofa
local ch = Instance.new("Model"); ch.Name = "Armchair"; ch.Parent = root
local A0 = CF(at(9.5, -4.5, 0)) * CFrame.Angles(0, rad(-55), 0)
P(ch, "Base", V(3.6, 1.2, 3.4), A0 * CF(0, 0.85, 0), red)
P(ch, "Seat", V(2.8, 0.6, 3.0), A0 * CF(0, 1.7, 0.15), C(176, 70, 52))
P(ch, "Back", V(3.6, 2.8, 0.9), A0 * CF(0, 2.6, -1.6), red)
for _, x in { -1.85, 1.85 } do P(ch, "Arm", V(0.8, 2.0, 3.4), A0 * CF(x, 1.4, 0), red) end

-- rug and coffee table with mugs, books and a candle
P(root, "Rug", V(15, 0.08, 9.5), CF(at(-1, -2.8, 0.04)), C(168, 72, 46))
P(root, "RugInner", V(13.4, 0.1, 7.9), CF(at(-1, -2.8, 0.06)), C(204, 124, 70))
P(root, "RugCentre", V(7, 0.12, 3.4), CF(at(-1, -2.8, 0.08)), C(172, 82, 52))
local T0 = CF(at(-2, -3.4, 0))
P(root, "TableTop", V(6, 0.35, 3), T0 * CF(0, 1.55, 0), wood)
P(root, "TableShelf", V(5.4, 0.2, 2.4), T0 * CF(0, 0.5, 0), woodDark)
for _, x in { -2.7, 2.7 } do for _, z in { -1.2, 1.2 } do P(root, "TableLeg", V(0.35, 1.4, 0.35), T0 * CF(x, 0.7, z), woodDark) end end
cyl(root, "Mug", 0.5, 0.6, T0 * CF(-1.6, 2.0, 0.4), cream); cyl(root, "Mug", 0.5, 0.6, T0 * CF(-0.9, 2.0, -0.5), red)
P(root, "Book", V(1.6, 0.25, 1.1), T0 * CF(1.3, 1.85, 0.3) * CFrame.Angles(0, rad(12), 0), teal)
P(root, "Book", V(1.5, 0.25, 1.0), T0 * CF(1.3, 2.1, 0.3) * CFrame.Angles(0, rad(-6), 0), cream)
cyl(root, "Candle", 0.45, 0.9, T0 * CF(0.2, 2.17, -0.6), cream)
light(P(root, "Flame", V(0.18, 0.3, 0.18), T0 * CF(0.2, 2.75, -0.6), C(255, 190, 90), M.Neon, Enum.PartType.Ball), C(255, 170, 90), 0.8, 7)

-- floor lamp (left of the sofa): the key light of the room
local fl = Instance.new("Model"); fl.Name = "FloorLamp"; fl.Parent = root
cyl(fl, "Base", 1.4, 0.3, CF(at(-9.6, -9, 0.15)), C(60, 44, 32))
P(fl, "Pole", V(0.22, 6.6, 0.22), CF(at(-9.6, -9, 3.4)), C(190, 150, 70), M.Metal)
local shade = cyl(fl, "Shade", 2.0, 1.5, CF(at(-9.6, -9, 7.2)), cream); shade.Transparency = 0.1
lamp(P(fl, "Bulb", V(0.6, 0.6, 0.6), CF(at(-9.6, -9, 6.9)), C(255, 214, 150), M.Neon, Enum.PartType.Ball), warmLight, 1.6, 18, true)

-- side table + table lamp (right of the sofa)
local st = Instance.new("Model"); st.Name = "SideTable"; st.Parent = root
P(st, "Top", V(2.4, 0.3, 2.4), CF(at(5.2, -8.8, 2.3)), wood)
P(st, "Body", V(2.0, 2.2, 2.0), CF(at(5.2, -8.8, 1.1)), woodDark)
P(st, "LampBase", V(0.9, 1.2, 0.9), CF(at(5.2, -8.8, 3.05)), C(190, 120, 60), nil, Enum.PartType.Ball)
local tshade = cyl(st, "LampShade", 1.5, 1.0, CF(at(5.2, -8.8, 4.15)), cream); tshade.Transparency = 0.1
lamp(P(st, "LampBulb", V(0.4, 0.4, 0.4), CF(at(5.2, -8.8, 3.95)), C(255, 214, 150), M.Neon, Enum.PartType.Ball), warmLight, 1.0, 12)

-- ceiling pendant over the coffee table
P(root, "Cord", V(0.08, 3, 0.08), CF(at(-2, -3.4, H - 1.5)), C(30, 30, 30))
local dome = cyl(root, "Pendant", 1.8, 0.8, CF(at(-2, -3.4, H - 3.3)), C(200, 150, 70), M.Metal)
lamp(P(root, "PendantBulb", V(0.5, 0.5, 0.5), CF(at(-2, -3.4, H - 3.8)), C(255, 214, 150), M.Neon, Enum.PartType.Ball), warmLight, 0.9, 14)

-- bookshelf on the left wall (books in the palette), photos, a plant on top
local bs = Instance.new("Model"); bs.Name = "Bookshelf"; bs.Parent = root
local B0 = CF(at(-15.9, -4, 0))
P(bs, "Back", V(0.3, 8, 6), B0 * CF(-0.5, 4, 0), woodDark)
for _, z in { -3, 3 } do P(bs, "Side", V(1.4, 8, 0.3), B0 * CF(0.15, 4, z), wood) end
local bookCols = { C(176, 70, 52), C(214, 150, 70), cream, C(120, 74, 42), teal, C(196, 110, 56), C(150, 58, 44), C(232, 196, 120) }
for i, y in ipairs({ 0.3, 2.2, 4.1, 6.0, 7.85 }) do
  P(bs, "Shelf", V(1.4, 0.22, 6), B0 * CF(0.15, y, 0), wood)
  if y < 7 then
    local z = -2.7
    while z < 2.4 do
      local w = 0.3 + rng:NextNumber() * 0.25; local h = 1.1 + rng:NextNumber() * 0.5
      if rng:NextNumber() < 0.12 then z += 0.5 else
        P(bs, "BookS", V(1.0, h, w), B0 * CF(0.2, y + 0.11 + h / 2, z + w / 2) * CFrame.Angles(rad(rng:NextNumber() < 0.15 and 12 or 0), 0, 0), bookCols[rng:NextInteger(1, #bookCols)])
        z += w + 0.04
      end
    end
  end
end
cyl(bs, "Pot", 0.9, 0.8, B0 * CF(0.15, 8.4, -1.8), C(184, 96, 60))
for k = 0, 3 do P(bs, "Leaf", V(0.9, 0.9, 0.9), B0 * CF(0.15 + (k % 2) * 0.2, 9.1 + k * 0.15, -1.8 + (k - 1.5) * 0.3), C(84, 128, 66), nil, Enum.PartType.Ball) end

-- TV on the right wall: a cool glow, the one cold accent in the room
local tv = Instance.new("Model"); tv.Name = "TV"; tv.Parent = root
P(tv, "Stand", V(2, 2, 6.4), CF(at(15.9, 1.5, 1)), woodDark)
P(tv, "Body", V(0.35, 3.3, 5.6), CF(at(16.2, 1.5, 4.4)), C(20, 20, 24))
local scr = P(tv, "Screen", V(0.1, 2.9, 5.2), CF(at(15.98, 1.5, 4.4)), C(64, 92, 138), M.Neon)
local sl = Instance.new("SurfaceLight"); sl.Face = Enum.NormalId.Left; sl.Color = C(150, 180, 255); sl.Brightness = 0.6; sl.Range = 10; sl.Parent = scr

-- story signs: wall sign, clock, calendar, framed photos (change SIGNS at the top)
local sg = P(root, "WallSign", V(4.4, 1.3, 0.2), CF(at(-6.5, -D / 2 + 0.65, 8.6)), woodDark)
text(sg, Enum.NormalId.Front, SIGNS.wall, cream)
local clock = cyl(root, "ClockFace", 2.2, 0.2, CF(at(1.4, -D / 2 + 0.6, 8.4)) * CFrame.Angles(rad(90), 0, 0), cream)
cyl(root, "ClockRim", 2.5, 0.15, CF(at(1.4, -D / 2 + 0.55, 8.4)) * CFrame.Angles(rad(90), 0, 0), woodDark)
local hA = rad((SIGNS.clock.h % 12 + SIGNS.clock.m / 60) * 30); local mA = rad(SIGNS.clock.m * 6)
P(root, "HourHand", V(0.12, 0.6, 0.06), CF(at(1.4, -D / 2 + 0.75, 8.4)) * CFrame.Angles(0, 0, -hA) * CF(0, 0.28, 0), C(30, 24, 20))
P(root, "MinuteHand", V(0.08, 0.9, 0.06), CF(at(1.4, -D / 2 + 0.78, 8.4)) * CFrame.Angles(0, 0, -mA) * CF(0, 0.42, 0), C(30, 24, 20))
local cal = P(root, "Calendar", V(0.1, 2.0, 1.6), CF(at(16.4, 6.4, 6.4)), cream)
local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Left; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 80; g.LightInfluence = 0.8; g.Parent = cal
local t1 = Instance.new("TextLabel"); t1.Size = UDim2.fromScale(1, 0.3); t1.BackgroundColor3 = red; t1.Text = SIGNS.calendar; t1.Font = Enum.Font.FredokaOne; t1.TextScaled = true; t1.TextColor3 = cream; t1.Parent = g
local t2 = Instance.new("TextLabel"); t2.Position = UDim2.fromScale(0, 0.3); t2.Size = UDim2.fromScale(1, 0.7); t2.BackgroundTransparency = 1; t2.Text = SIGNS.day; t2.Font = Enum.Font.FredokaOne; t2.TextScaled = true; t2.TextColor3 = C(40, 30, 24); t2.Parent = g
for i, cap in ipairs(SIGNS.photos) do
  local x = -6.5 + (i - 2) * 2.6
  local fr = P(root, "PhotoFrame", V(2.1, 1.7, 0.15), CF(at(x, -D / 2 + 0.6, 6.4 + (i % 2) * 0.35)), woodDark)
  local ph = P(root, "Photo", V(1.7, 1.3, 0.05), CF(at(x, -D / 2 + 0.7, 6.4 + (i % 2) * 0.35)), ({ C(120, 170, 200), C(230, 190, 120), C(200, 140, 120) })[i])
  text(ph, Enum.NormalId.Front, cap, C(40, 30, 24), Enum.Font.FredokaOne, 50)
end

-- more on the surfaces: Old Souls rooms are dense near the lens (detail measured 0.6x on the first build)
-- a gallery wall on the left: six frames with coloured pictures
for i = 0, 5 do
  local cf = CF(at(-16.3, 3.5 + math.floor(i / 3) * 1.6 + 0.5, 2.2 + (i % 3) * 1.9 + (i % 2) * 0.2))
  P(root, "GalleryFrame", V(0.12, 1.2 + (i % 2) * 0.3, 1.5), cf, woodDark)
  P(root, "GalleryPic", V(0.08, 0.9 + (i % 2) * 0.3, 1.2), cf + V(0.06, 0, 0), ({ teal, C(230, 190, 120), red, C(120, 170, 200), cream, C(196, 110, 56) })[i + 1])
end
for i, col in ipairs({ C(196, 110, 56), cream, teal, red, C(232, 196, 120) }) do
  P(root, "Knick", V(0.5, 0.6 + (i % 2) * 0.4, 0.5), CF(at(4.4 + i * 0.15, -8.6 + (i % 2) * 0.5, 2.75 + (i % 2) * 0.2)), col)
end
for i = 0, 3 do P(root, "Magazine", V(1.2, 0.08, 0.9), CF(at(-2, -3.4, 0.62 + i * 0.09)) * CFrame.Angles(0, rad(i * 17), 0), ({ red, teal, cream, C(214, 150, 70) })[i + 1]) end
P(root, "Shoes", V(0.9, 0.4, 1.4), CF(at(-11.5, -8.2, 0.2)) * CFrame.Angles(0, rad(25), 0), C(60, 50, 70))
P(root, "Shoes", V(0.9, 0.4, 1.4), CF(at(-10.4, -8.4, 0.2)) * CFrame.Angles(0, rad(-10), 0), C(60, 50, 70))
P(root, "CoatHook", V(3, 0.3, 0.3), CF(at(-13, -D / 2 + 0.7, 9.2)), trim)
P(root, "Coat", V(1.4, 3, 0.6), CF(at(-14.1, -D / 2 + 1.0, 7.6)), red)
P(root, "Bag", V(1.1, 1.4, 0.6), CF(at(-12.0, -D / 2 + 1.0, 8.0)), C(190, 140, 80))
P(root, "TVRemote", V(0.3, 0.1, 0.9), CF(at(-0.4, -3.6, 1.78)), C(30, 30, 34))
for i = 0, 2 do cyl(root, "Jar", 0.6, 0.8, CF(at(9.5 + i * 0.8, -D / 2 + 0.6, 3.85)), ({ teal, cream, C(214, 150, 70) })[i + 1]) end
-- plant in the front-right corner, a basket of blankets front-left (foreground pieces)
cyl(root, "PlantPot", 1.6, 1.6, CF(at(14.2, 7, 0.8)), C(184, 96, 60))
for k = 0, 6 do P(root, "Leaf", V(1.3, 1.3, 1.3), CF(at(14.2 + math.cos(k) * 0.6, 7 + math.sin(k) * 0.6, 2.2 + (k % 3) * 0.7)), C(84, 128, 66), nil, Enum.PartType.Ball) end
cyl(root, "Basket", 2.0, 1.4, CF(at(-13.5, 6.5, 0.7)), C(196, 150, 96))
P(root, "Blanket", V(1.6, 0.6, 1.6), CF(at(-13.5, 6.5, 1.6)) * CFrame.Angles(0, rad(20), rad(6)), teal)

-- real Roblox materials, the way his 1080p sets are built (slate, brick, fabric, wood): the smooth-plastic look came
-- from measuring a blurry 360p copy of Old Souls (scripts/roblox/ref_compare.py, 2026-12-13)
local function mat(name) local ok, m = pcall(function() return Enum.Material[name] end); return ok and m or M.SmoothPlastic end
local BY = {
  -- walls stay smooth paint: plaster on every wall made the frame busier than his (flat area 34% vs his 40-58%)
  Plaster = { "Hall" },
  Fabric = { "Seat", "BackCushion", "Pillow", "Throw", "ThrowDrop", "Curtain", "Blanket", "Coat", "Bag" },
  Carpet = { "Rug", "RugInner", "RugCentre" },
  Wood = { "TableTop", "TableShelf", "TableLeg", "Shelf", "Side", "Trim", "Crown", "DoorFrameL", "DoorFrameR", "DoorFrameT", "Wainscot", "Top", "Body", "Stand", "GalleryFrame", "PhotoFrame", "WallSign", "ClockRim", "HallFloor", "Leg" },
  Brick = { "Building" }, Asphalt = { "Road" }, Metal = { "Radiator", "Fin", "StreetLampPost" },
}
local want = {}; for m, names in BY do for _, n in names do want[n] = mat(m) end end
for _, d in root:GetDescendants() do
  if d:IsA("BasePart") and d.Material ~= M.Neon and d.Material ~= M.Glass and want[d.Name] then
    local pm = d.Parent and d.Parent.Name or ""
    if not (d.Name == "Body" and pm == "TV") then d.Material = want[d.Name] end
  end
end
for _, n in { "Sofa", "Armchair" } do for _, d in root[n]:GetDescendants() do if d:IsA("BasePart") and d.Name ~= "Leg" then d.Material = mat("Fabric") end end end
root.Parent = workspace
local n, lights = 0, 0
for _, d in root:GetDescendants() do if d:IsA("BasePart") then n += 1 elseif d:IsA("Light") then lights += 1 end end
return string.format("SetLiving built: %d parts, %d lights", n, lights)
