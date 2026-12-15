-- Throne hall (Shield Summon, 2026-12-15): THE hook set, a huge royal hall built the Old Souls way.
-- Nave 32 wide x 150 long x 44 tall, colonnades + upper galleries, side aisles with tall windows, red carpet, glowing
-- summoning circle, 6-step dais with the throne and the princess's chair, two tall windows + a rose window behind the
-- throne looking out on burning villages (zaiyh: show the danger in the background), chandeliers, banners, braziers,
-- four hero statues, war map (story sign), "four heroes" tapestry (story sign), a town below the castle all round.
-- Rebuilds workspace.SetThroneHall. Origin O, floor top y = 0. Entrance +Z (z 75), throne -Z (dais top y 4.5).
-- Spots: circle centre (0, -30); heroes stand on z -30 at x -4.5, -1.5, 1.5, 4.5 facing -Z. Throne seat (0, -69.3),
-- seat top y 6.5. Vera stands at (4.5, -66). Knights line the carpet at x +-6.5 from z -12 to 40.
-- Toggles: SetThroneHall.SummonCircle (Neon parts, Glow light) for the flare.
local O = Vector3.new(20000, 0, 0)
local SIGNS = { kingdom = "KINGDOM OF AELDRA", map = "MONSTER RAIDS", lost = "VILLAGES LOST: 14", tapestry = "THE FOUR HEROES" }
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material
local old = workspace:FindFirstChild("SetThroneHall"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetThroneHall"; root.Parent = workspace
local function P(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or root; return p
end
local function Wd(parent, name, size, cf, color, mat)
  local p = Instance.new("WedgePart"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.Parent = parent; return p
end
local function at(x, z, y) return O + V(x, y or 0, z) end
local function G(name, parent) local m = Instance.new("Model"); m.Name = name; m.Parent = parent or root; return m end
local function light(part, col, b, r, sh) local l = Instance.new("PointLight"); l.Color = col; l.Brightness = b; l.Range = r; l.Shadows = sh or false; l.Parent = part; return l end
local function cyl(parent, name, d, h, cf, color, mat)   -- upright cylinder (Roblox cylinders lie along X)
  return P(parent, name, V(h, d, d), cf * CFrame.Angles(0, 0, rad(90)), color, mat, Enum.PartType.Cylinder)
end
local function ball(parent, name, d, cf, color, mat) return P(parent, name, V(d, d, d), cf, color, mat, Enum.PartType.Ball) end
local function gui(part, face, ppu) local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
  g.PixelsPerStud = ppu or 40; g.LightInfluence = 1; g.Parent = part; return g end
local function frame(parent, x, y, w, h, col, round, rot)
  local f = Instance.new("Frame"); f.Position = UDim2.fromScale(x, y); f.Size = UDim2.fromScale(w, h); f.AnchorPoint = Vector2.new(0.5, 0.5)
  f.BackgroundColor3 = col; f.BorderSizePixel = 0; f.Rotation = rot or 0; f.Parent = parent
  if round then local u = Instance.new("UICorner"); u.CornerRadius = UDim.new(round, 0); u.Parent = f end; return f
end
local function label(parent, s, x, y, w, h, col, font)
  local t = Instance.new("TextLabel"); t.Position = UDim2.fromScale(x, y); t.Size = UDim2.fromScale(w, h); t.AnchorPoint = Vector2.new(0.5, 0.5)
  t.BackgroundTransparency = 1; t.Text = s; t.TextScaled = true; t.Font = font or Enum.Font.Fantasy; t.TextColor3 = col; t.Parent = parent; return t
end
local rnd = Random.new(1215)
-- fire and smoke are ParticleEmitters with Studio's own flame/smoke textures, never balls (zaiyh 2026-12-15: the ball
-- fire and smoke "looks horrible"). s scales sizes and speeds: 1 = a brazier, ~10 = a burning house seen from the hall.
local FIRE_TEX, SMOKE_TEX = "rbxasset://textures/particles/fire_main.dds", "rbxasset://textures/particles/smoke_main.dds"
local function NS(a, b, c) return NumberSequence.new({ NumberSequenceKeypoint.new(0, a), NumberSequenceKeypoint.new(0.5, b), NumberSequenceKeypoint.new(1, c) }) end
local function emitter(parent, name, cf, size)
  local a = P(parent, name, size, cf, C(0, 0, 0)); a.Transparency = 1; a.CastShadow = false; a.CanQuery = false; a.CanCollide = false
  return a
end
local function fire(parent, cf, s, w)
  local a = emitter(parent, "Fire", cf, V(w or s, 0.2, w or s))
  local e = Instance.new("ParticleEmitter"); e.Name = "Flame"; e.Texture = FIRE_TEX
  e.Rate = 24; e.Lifetime = NumberRange.new(0.6, 1.1); e.Speed = NumberRange.new(2 * s, 4 * s)
  e.SpreadAngle = Vector2.new(12, 12); e.Rotation = NumberRange.new(-180, 180); e.RotSpeed = NumberRange.new(-60, 60)
  e.Size = NS(1.1 * s, 0.9 * s, 0.2 * s); e.Transparency = NS(0.25, 0.35, 1)
  e.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, C(255, 214, 120)), ColorSequenceKeypoint.new(0.4, C(255, 128, 40)), ColorSequenceKeypoint.new(1, C(190, 50, 20)) })
  e.LightEmission = 0.7; e.LightInfluence = 0; e.Brightness = 1.3; e.Parent = a
  return a, e
end
local function smoke(parent, cf, s, wind)
  local a = emitter(parent, "Smoke", cf, V(s, 0.2, s))
  local e = Instance.new("ParticleEmitter"); e.Name = "Smoke"; e.Texture = SMOKE_TEX
  e.Rate = 10; e.Lifetime = NumberRange.new(8, 11); e.Speed = NumberRange.new(2.4 * s, 3.2 * s)
  e.SpreadAngle = Vector2.new(6, 6); e.Rotation = NumberRange.new(-180, 180); e.RotSpeed = NumberRange.new(-8, 8)
  e.Acceleration = wind or V(-0.25 * s, 0, 0); e.Drag = 0.15
  e.Size = NS(0.7 * s, 1.8 * s, 3.2 * s); e.Transparency = NS(0.15, 0.3, 1)
  e.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, C(34, 30, 30)), ColorSequenceKeypoint.new(1, C(70, 64, 62)) })
  e.LightInfluence = 0.4; e.Parent = a
  return a, e
end

-- palette: warm cream stone, honey limestone trim, royal red + gold, dark oak, black iron, cool marble
local stone, stoneLow, trim = C(190, 172, 146), C(156, 138, 114), C(176, 150, 110)
local red, redDark, gold, goldDark = C(150, 28, 34), C(104, 18, 24), C(214, 168, 64), C(160, 118, 40)
local oak, oakDark, iron = C(104, 70, 44), C(70, 46, 30), C(46, 44, 46)
local marbleA, marbleB, marbleDark = C(214, 200, 176), C(150, 108, 88), C(110, 96, 86)
local glassCol, flame = C(196, 214, 230), C(255, 128, 48)
local HN, HA, HG, L = 44, 22, 34, 75       -- nave height, aisle height (= gallery floor), gallery roof, half length
local XN, XA = 16, 32                       -- nave wall line, aisle outer wall line

-- a wall in the plane: origin cf (centre of the bottom edge, facing +Z of cf = into the hall), width w, height h,
-- holes = { {x0, x1, y0, y1} } in local coords (x from -w/2). Cells outside holes, merged along rows.
local function wall(parent, name, cf, w, h, t, holes, color, mat)
  local xs, ys = { -w / 2, w / 2 }, { 0, h }
  for _, o in holes do table.insert(xs, o[1]); table.insert(xs, o[2]); table.insert(ys, o[3]); table.insert(ys, o[4]) end
  table.sort(xs); table.sort(ys)
  local function inHole(x, y) for _, o in holes do if x > o[1] and x < o[2] and y > o[3] and y < o[4] then return true end end return false end
  for j = 1, #ys - 1 do
    local y0, y1 = ys[j], ys[j + 1]
    if y1 - y0 > 1e-3 then
      local run
      local function flush(xe) if run and xe - run > 1e-3 then
        P(parent, name, V(xe - run, y1 - y0, t), cf * CF((run + xe) / 2, (y0 + y1) / 2, 0), color, mat) end; run = nil end
      for i = 1, #xs - 1 do
        local x0, x1 = xs[i], xs[i + 1]
        if x1 - x0 > 1e-3 then
          if inHole((x0 + x1) / 2, (y0 + y1) / 2) then flush(x0) elseif not run then run = x0 end
        end
      end
      flush(w / 2)
    end
  end
end
-- a gothic window filling a hole: stone frame, centre mullion, transoms, a pointed head of two leaning bars, glass
local function window(parent, cf, w, h, thick)
  local g = G("Window", parent)
  -- no glass part: any part, even at Transparency 1, hides particles (fire, smoke) behind it (2026-12-15)
  for _, s in { -1, 1 } do P(g, "Jamb", V(0.7, h, thick + 0.4), cf * CF(s * (w / 2 - 0.35), h / 2, 0), trim) end
  P(g, "Sill", V(w + 1.2, 0.6, thick + 1), cf * CF(0, 0.3, 0), trim)
  P(g, "Head", V(w, 0.7, thick + 0.4), cf * CF(0, h - 0.35, 0), trim)
  P(g, "Mullion", V(0.35, h, 0.5), cf * CF(0, h / 2, 0), trim)
  for y = 0.3, 0.6, 0.3 do P(g, "Transom", V(w, 0.3, 0.45), cf * CF(0, h * y, 0), iron, M.Metal) end
  local a = math.atan2(h * 0.18, w / 2)
  for _, s in { -1, 1 } do
    P(g, "Arch", V(math.sqrt((w / 2) ^ 2 + (h * 0.18) ^ 2) + 0.3, 0.6, 0.6), cf * CF(s * w / 4, h * 0.91, 0) * CFrame.Angles(0, 0, -s * a), trim)
  end
  return g
end

-- ===== floor =====
local fl = G("Floor")
P(fl, "Base", V(XA * 2 + 2, 1, L * 2 + 2), CF(at(0, 0, -0.5)), C(132, 112, 96), M.Slate)
for i = 0, 7 do for j = 0, 36 do
  local x, z = -XN + 2 + i * 4, -L + 2 + j * 4 + 0.5
  if z > -52 then P(fl, "Tile", V(3.96, 0.1, 3.96), CF(at(x, z, 0.0)), (i + j) % 2 == 0 and marbleA or marbleB, M.Marble).Reflectance = 0.08 end
end end
for _, s in { -1, 1 } do P(fl, "AisleBorder", V(0.6, 0.12, L * 2), CF(at(s * (XN + 1.5), 0, 0.02)), goldDark, M.Marble) end
-- red carpet: entrance to the circle, circle to the dais; gold borders
local cp = G("Carpet", root)
local function carpet(z0, z1)
  P(cp, "Runner", V(8, 0.12, z1 - z0), CF(at(0, (z0 + z1) / 2, 0.08)), red, M.Fabric)
  for _, s in { -1, 1 } do P(cp, "Border", V(0.45, 0.14, z1 - z0), CF(at(s * 3.6, (z0 + z1) / 2, 0.09)), gold, M.Fabric) end
end
carpet(-20.5, L - 1); carpet(-52, -39.5)
task.wait()

-- ===== summoning circle (centre 0, -30) =====
local sc = G("SummonCircle")
local glow = C(170, 220, 255)
local function ring(r, n, w)
  for k = 0, n - 1 do
    local a = k / n * math.pi * 2
    local p = P(sc, "Ring", V(w, 0.06, 2 * math.pi * r / n + 0.05), CF(at(math.cos(a) * r, -30 + math.sin(a) * r, 0.06)) * CFrame.Angles(0, -a, 0), glow, M.Neon)
    p.CastShadow = false
  end
end
ring(9, 56, 0.35); ring(7.8, 48, 0.22); ring(3, 20, 0.2)
for t = 0, 1 do for k = 0, 2 do   -- hexagram: two triangles
  local a1 = (k / 3 + t / 6) * math.pi * 2; local a2 = ((k + 1) / 3 + t / 6) * math.pi * 2
  local p1 = V(math.cos(a1) * 7.8, 0, math.sin(a1) * 7.8); local p2 = V(math.cos(a2) * 7.8, 0, math.sin(a2) * 7.8)
  local mid = (p1 + p2) / 2
  local p = P(sc, "Star", V(0.2, 0.06, (p2 - p1).Magnitude), CFrame.lookAt(at(mid.X, -30 + mid.Z, 0.07), at(p2.X, -30 + p2.Z, 0.07)), glow, M.Neon); p.CastShadow = false
end end
for k = 0, 23 do   -- rune ticks between the rings
  local a = (k + 0.5) / 24 * math.pi * 2
  local p = P(sc, "Rune", V(k % 3 == 0 and 0.7 or 0.4, 0.06, 0.16), CF(at(math.cos(a) * 8.4, -30 + math.sin(a) * 8.4, 0.065)) * CFrame.Angles(0, -a + (k % 2) * 0.6, 0), glow, M.Neon); p.CastShadow = false
end
local core = P(sc, "Core", V(1, 0.2, 1), CF(at(0, -30, 0.1)), glow, M.Neon); core.Transparency = 1
light(core, glow, 1.6, 18).Name = "Glow"
task.wait()

-- ===== walls =====
local wl = G("Walls")
-- back wall (z -75): two tall windows flanking the throne, a rose window above it
local backCF = CF(at(0, -L - 0.75)) * CFrame.Angles(0, math.pi, 0)
wall(wl, "BackWall", CF(at(0, -L - 0.75)), XA * 2 + 2, HN, 1.5, { { -15, -7, 7, 33 }, { 7, 15, 7, 33 }, { -4.5, 4.5, 34, 43 } }, stone)
for _, x in { -11, 11 } do window(wl, CF(at(x, -L - 0.75, 7)), 8, 26, 1.5) end
do -- rose window: glass disc + stone ring + spokes
  local r = G("RoseWindow", wl)
  local gl = P(r, "Glass", V(9, 9, 0.15), CF(at(0, -L - 0.75, 38.5)), C(214, 160, 120), M.Glass); gl.Transparency = 0.75; gl.CastShadow = false
  for k = 0, 23 do local a = k / 24 * math.pi * 2
    P(r, "Ring", V(1.3, 0.8, 1.7), CF(at(math.cos(a) * 4.2, -L - 0.75, 38.5 + math.sin(a) * 4.2)) * CFrame.Angles(0, 0, a), trim) end
  for k = 0, 7 do P(r, "Spoke", V(8, 0.3, 0.5), CF(at(0, -L - 0.75, 38.5)) * CFrame.Angles(0, 0, k / 8 * math.pi), trim) end
  P(r, "Hub", V(1.2, 1.2, 0.8), CF(at(0, -L - 0.75, 38.5)) * CFrame.Angles(0, 0, rad(45)), gold, M.Metal)
  -- fill the square hole's corners round the disc
  for _, s in { -1, 1 } do for _, t in { -1, 1 } do
    Wd(r, "Corner", V(1.5, 2.6, 2.6), CF(at(s * 3.4, -L - 0.75, 38.5 + t * 3.4)) * CFrame.Angles(0, math.pi / 2, 0) * CFrame.Angles((t > 0) and 0 or math.pi, 0, 0) * CFrame.Angles(0, (s * t > 0) and math.pi or 0, 0), stone)
  end end
end
-- front wall (z +75): the great door, a window over it
wall(wl, "FrontWall", CF(at(0, L + 0.75)), XA * 2 + 2, HN, 1.5, { { -7, 7, 0, 22 }, { -5, 5, 27, 40 } }, stone)
window(wl, CF(at(0, L + 0.75, 27)), 10, 13, 1.5)
do -- great doors (closed), oak planks with iron bands and studs, stone arch frame
  local d = G("GreatDoor", wl)
  for _, s in { -1, 1 } do
    local leaf = G(s < 0 and "LeafL" or "LeafR", d)
    P(leaf, "Leaf", V(7, 22, 0.8), CF(at(s * 3.5, L + 0.6, 11)), oak, M.WoodPlanks)
    for y = 3, 19, 4 do P(leaf, "Band", V(6.6, 0.5, 0.2), CF(at(s * 3.5, L + 0.12, y)), iron, M.Metal)
      for x = 0.6, 6.4, 1.15 do ball(leaf, "Stud", 0.28, CF(at(s * x, L + 0.05, y)), iron, M.Metal) end end
    local ring1 = P(leaf, "Ring", V(0.2, 1.4, 1.4), CF(at(s * 1.1, L + 0.05, 9.5)) * CFrame.Angles(0, math.pi / 2, 0), iron, M.Metal, Enum.PartType.Cylinder)
  end
  for _, s in { -1, 1 } do P(d, "Frame", V(1.4, 23, 2.4), CF(at(s * 7.4, L + 0.5, 11.5)), trim) end
  P(d, "Lintel", V(16.2, 2, 2.4), CF(at(0, L + 0.5, 23)), trim)
  local sh = P(d, "Shield", V(4, 3, 0.4), CF(at(0, L - 0.2, 24.8)), gold, M.Metal)
end
task.wait()
-- side aisles (outer walls x +-32): a tall window in every bay; torch sconces at the columns
local bays = {}; for k = 0, 9 do table.insert(bays, -54 + k * 12) end
for _, s in { -1, 1 } do
  local holes = {}
  for _, z in bays do table.insert(holes, { z - 2.75, z + 2.75, 4, 18 }) end
  -- the wall's local +X runs along world -Z when s = -1 is rotated; build with yaw so local x = world z
  local cf = CF(at(s * (XA + 0.75), 0)) * CFrame.Angles(0, s * math.pi / 2, 0)
  local flip = {}; for _, h in holes do table.insert(flip, { s > 0 and -h[2] or h[1], s > 0 and -h[1] or h[2], h[3], h[4] }) end
  wall(wl, "AisleWall", cf, L * 2, HG, 1.5, flip, stone)
  for _, z in bays do window(wl, CF(at(s * (XA + 0.75), z, 4)) * CFrame.Angles(0, s * math.pi / 2, 0), 5.5, 14, 1.5) end
  P(wl, "Dado", V(0.4, 3, L * 2), CF(at(s * (XA - 0.2), 0, 1.5)), stoneLow)
  P(wl, "DadoCap", V(0.7, 0.35, L * 2), CF(at(s * (XA - 0.3), 0, 3.1)), trim)
  for k = 0, 10 do local z = -60 + k * 12
    local sco = G("Sconce", wl)
    P(sco, "Plate", V(0.3, 1.6, 0.9), CF(at(s * (XA - 0.15), z, 11)), iron, M.Metal)
    P(sco, "Arm", V(1.2, 0.25, 0.25), CF(at(s * (XA - 0.8), z, 10.6)), iron, M.Metal)
    local t = cyl(sco, "Torch", 0.45, 1.8, CF(at(s * (XA - 1.35), z, 11.2)), oakDark, M.Wood)
    -- torch head: small glowing wrap + particle flame (no ball flames, lessons 2026-12-15)
    local f = cyl(sco, "Head", 0.55, 0.35, CF(at(s * (XA - 1.35), z, 12.2)), C(255, 120, 50), M.Neon); f.CastShadow = false
    fire(sco, CF(at(s * (XA - 1.35), z, 12.3)), 0.55, 0.6)
    light(f, C(255, 196, 140), 0.4, 12)   -- low + pale: 22 orange torches turned the cream stone orange
  end
  -- aisle ceiling (= gallery floor) and gallery roof
  P(wl, "AisleCeil", V(XA - XN, 1, L * 2), CF(at(s * (XN + XA) / 2, 0, HA + 0.5)), stoneLow)
  P(wl, "GalleryRoof", V(XA - XN + 2, 1, L * 2), CF(at(s * (XN + XA) / 2, 0, HG + 0.5)), oakDark, M.Wood)
  for k = 0, 10 do P(wl, "AisleRib", V(XA - XN, 0.8, 0.8), CF(at(s * (XN + XA) / 2, -60 + k * 12, HA - 0.4)), trim) end
end
task.wait()

-- ===== colonnades, arcade, upper nave walls with gallery openings + clerestory =====
local col = G("Colonnade")
for _, s in { -1, 1 } do
  for k = 0, 10 do local z = -60 + k * 12
    local c = G("Column", col)
    P(c, "Plinth", V(4.2, 1, 4.2), CF(at(s * XN, z, 0.5)), trim)
    cyl(c, "Torus", 3.8, 0.6, CF(at(s * XN, z, 1.3)), trim)
    cyl(c, "Shaft", 3, 17.4, CF(at(s * XN, z, 10.3)), stone)
    for f = 0, 7 do local a = f / 8 * math.pi * 2
      P(c, "Flute", V(0.18, 16.6, 0.18), CF(at(s * XN + math.cos(a) * 1.48, z + math.sin(a) * 1.48, 10.3)), stoneLow) end
    cyl(c, "Neck", 3.4, 0.5, CF(at(s * XN, z, 19.2)), gold, M.Metal)
    P(c, "Capital", V(4, 1.2, 4), CF(at(s * XN, z, 20)), trim)
    -- spandrels: arch corners hanging under the arcade beam either side of the column
    for _, t in { -1, 1 } do
      Wd(c, "Spandrel", V(2, 2.6, 3), CF(at(s * XN, z + t * 3, 19.3)) * CFrame.Angles(0, t > 0 and 0 or math.pi, math.pi), trim)
    end
    -- banner on the nave face of the column
    local b = G("Banner", c)
    local bx = s * (XN - 1.6)
    P(b, "Rod", V(0.25, 0.25, 4), CF(at(bx - s * 0.1, z, 18.2)), gold, M.Metal)
    P(b, "Cloth", V(0.12, 8, 3.2), CF(at(bx, z, 14)), red, M.Fabric)
    for _, t in { -1, 1 } do
      Wd(b, "Tail", V(0.12, 1.4, 1.6), CF(at(bx, z + t * 0.8, 9.3)) * CFrame.Angles(0, t > 0 and 0 or math.pi, math.pi), red, M.Fabric)
      P(b, "Edge", V(0.14, 8, 0.2), CF(at(bx, z + t * 1.5, 14)), gold, M.Fabric)
    end
    P(b, "Crest", V(0.16, 1.4, 1.4), CF(at(bx, z, 15.2)) * CFrame.Angles(rad(45), 0, 0), gold, M.Metal)
    P(b, "CrestBar", V(0.18, 2.4, 0.3), CF(at(bx, z, 15.2)), goldDark, M.Metal)
  end
  P(col, "Arcade", V(3, 2.5, L * 2), CF(at(s * XN, 0, 21.25)), trim)
  P(col, "ArcadeBand", V(3.2, 0.4, L * 2), CF(at(s * XN, 0, 22.3)), gold, M.Metal)
  -- upper wall: gallery openings in each bay (y 23.5-30), clerestory windows (y 33-42)
  local holes = {}
  for _, z in bays do table.insert(holes, { z - 4, z + 4, 23.5, 30.5 }); table.insert(holes, { z - 2.5, z + 2.5, 33, 42 }) end
  local cf = CF(at(s * XN, 0, 22.5)) * CFrame.Angles(0, s * math.pi / 2, 0)
  local flip = {}; for _, h in holes do table.insert(flip, { s > 0 and -h[2] or h[1], s > 0 and -h[1] or h[2], h[3] - 22.5, h[4] - 22.5 }) end
  wall(col, "UpperWall", cf, L * 2, HN - 22.5, 2, flip, stone)
  for _, z in bays do
    window(col, CF(at(s * XN, z, 33)) * CFrame.Angles(0, s * math.pi / 2, 0), 5, 9, 2)
    -- gallery balustrade
    P(col, "Rail", V(2.4, 0.4, 8), CF(at(s * XN, z, 26.2)), trim)
    for bz = -3.4, 3.4, 1.13 do cyl(col, "Baluster", 0.45, 2.6, CF(at(s * XN, z + bz, 24.8)), stoneLow) end
    -- a little gallery life behind: a lantern
    local f = ball(col, "GalleryLamp", 0.5, CF(at(s * (XN + 4), z, 27)), flame, M.Neon); f.CastShadow = false
  end
  P(col, "Cornice", V(3, 1, L * 2), CF(at(s * (XN - 0.4), 0, HN - 1)), trim)
end
task.wait()

-- ===== ceiling: dark oak with cross beams and a coffered deep-blue field with gold bosses =====
local ce = G("Ceiling")
P(ce, "Field", V(XN * 2, 1, L * 2), CF(at(0, 0, HN + 0.5)), C(40, 52, 84))
for k = 0, 12 do local z = -72 + k * 12
  P(ce, "Beam", V(XN * 2, 1.6, 1.4), CF(at(0, z, HN - 0.8)), oakDark, M.Wood)
end
for _, x in { -8, 0, 8 } do P(ce, "Purlin", V(1, 1.2, L * 2), CF(at(x, 0, HN - 0.6)), oak, M.Wood) end
for k = 0, 11 do for _, x in { -4, 4, -12, 12 } do
  ball(ce, "Boss", 0.8, CF(at(x, -66 + k * 12, HN - 0.1)), gold, M.Metal)
end end
-- chandeliers: iron chain, gold ring, 12 candles with small flames, one warm light each
for _, z in { -48, -14, 14, 44 } do
  local ch = G("Chandelier", ce)
  local y = 27
  cyl(ch, "Chain", 0.25, HN - y - 1, CF(at(0, z, (HN + y) / 2)), iron, M.Metal)
  for k = 0, 23 do local a = k / 24 * math.pi * 2
    P(ch, "Ring", V(0.4, 0.4, 1.1), CF(at(math.cos(a) * 4, z + math.sin(a) * 4, y)) * CFrame.Angles(0, -a, 0), gold, M.Metal)
    if k % 2 == 0 then
      cyl(ch, "Candle", 0.3, 0.9, CF(at(math.cos(a) * 4, z + math.sin(a) * 4, y + 0.65)), C(236, 226, 200))
      local f = ball(ch, "Flame", 0.32, CF(at(math.cos(a) * 4, z + math.sin(a) * 4, y + 1.25)), flame, M.Neon); f.CastShadow = false
    end
  end
  for k = 0, 3 do local a = k / 4 * math.pi * 2
    P(ch, "Spoke", V(0.25, 0.25, 4), CF(at(math.cos(a) * 2, z + math.sin(a) * 2, y + 0.2)) * CFrame.Angles(0, -a + math.pi / 2, 0), gold, M.Metal) end
  ball(ch, "Hub", 1.2, CF(at(0, z, y + 0.2)), gold, M.Metal)
  local hub = P(ch, "LightCore", V(0.4, 0.4, 0.4), CF(at(0, z, y - 1.5)), gold, M.Metal); hub.Transparency = 1
  light(hub, C(255, 236, 214), 0.45, 26)   -- near-white: 1.1 orange lit the galleries yellow
end
task.wait()

-- ===== dais, throne, princess's chair, canopy, drape with the crest, braziers =====
local dz = G("Dais")
for i = 0, 5 do
  local z0 = -52 - i * 1.5
  P(dz, "Step", V(26 - i * 0.6, 0.75, L + z0), CF(at(0, (z0 + (-L)) / 2, 0.375 + i * 0.75)), stoneLow, M.Marble)
  P(dz, "Nosing", V(26 - i * 0.6, 0.2, 0.3), CF(at(0, z0 - 0.15, 0.65 + i * 0.75)), gold, M.Metal)
  P(dz, "StepCarpet", V(8, 0.77, 1.52), CF(at(0, z0 - 0.75, 0.385 + i * 0.75)), red, M.Fabric)
end
P(dz, "Top", V(23, 0.1, 14), CF(at(0, -68, 4.55)), red, M.Fabric)
P(dz, "TopBorder", V(23.4, 0.08, 14.4), CF(at(0, -68, 4.52)), gold, M.Fabric)
local function throne(name, x, z, s)
  local t = G(name, dz)
  local y = 4.5
  P(t, "Plinth", V(7 * s, 0.6, 6 * s), CF(at(x, z, y + 0.3)), gold, M.Metal)
  P(t, "Seat", V(5 * s, 1.4, 4 * s), CF(at(x, z, y + 0.6 + 0.7)), goldDark, M.Metal)
  P(t, "Cushion", V(4.4 * s, 0.5, 3.6 * s), CF(at(x, z + 0.1, y + 2.25)), red, M.Fabric)
  P(t, "BackVelvet", V(4.2 * s, 8.6 * s, 0.6), CF(at(x, z - 2 * s, y + 2 + 4.3 * s)), red, M.Fabric)
  for _, sx in { -1, 1 } do P(t, "BackPost", V(0.6 * s, 9 * s, 0.9), CF(at(x + sx * 2.4 * s, z - 2 * s, y + 2 + 4.5 * s)), gold, M.Metal) end
  P(t, "BackTop", V(5.4 * s, 0.7 * s, 1), CF(at(x, z - 2 * s, y + 2 + 9 * s)), gold, M.Metal)
  P(t, "BackRail", V(4.4 * s, 0.4 * s, 0.8), CF(at(x, z - 2 * s, y + 2.6)), gold, M.Metal)
  for k = 1, 5 do ball(t, "Stud", 0.3 * s, CF(at(x - 1.6 * s + (k - 1) * 0.8 * s, z - 2 * s + 0.35, y + 2 + 8.3 * s)), gold, M.Metal) end
  for _, sx in { -1, 1 } do
    P(t, "Arm", V(0.8, 0.6, 4 * s), CF(at(x + sx * 2.6 * s, z, y + 3.2)), gold, M.Metal)
    P(t, "ArmPost", V(0.7, 1.6, 0.7), CF(at(x + sx * 2.6 * s, z + 1.6 * s, y + 2.3)), gold, M.Metal)
    ball(t, "Knob", 0.95, CF(at(x + sx * 2.6 * s, z + 1.8 * s, y + 3.6)), gold, M.Metal)
    P(t, "Spire", V(0.9, 2.6 * s, 0.9), CF(at(x + sx * 2.1 * s, z - 2 * s, y + 2 + 9 * s + 1.3 * s)), gold, M.Metal)
    ball(t, "Jewel", 0.8, CF(at(x + sx * 2.1 * s, z - 2 * s, y + 2 + 9 * s + 2.9 * s)), red, M.Glass)
  end
  P(t, "CrownSpire", V(1.1, 3.6 * s, 1), CF(at(x, z - 2 * s, y + 2 + 9 * s + 1.8 * s)), gold, M.Metal)
  ball(t, "CrownJewel", 1.1, CF(at(x, z - 2 * s, y + 2 + 9 * s + 3.9 * s)), C(60, 120, 200), M.Glass)
  P(t, "Emblem", V(1.6 * s, 1.6 * s, 0.3), CF(at(x, z - 2 * s + 0.5, y + 2 + 7.5 * s)) * CFrame.Angles(0, 0, rad(45)), gold, M.Metal)
  return t
end
throne("Throne", 0, -69.5, 1)
throne("PrincessChair", 7.5, -68.5, 0.72)
-- drape + crest behind the throne, canopy over it
local dr = G("Drape", dz)
for k = 0, 11 do
  P(dr, "Fold", V(1.05, 29.5, 0.35 + (k % 2) * 0.25), CF(at(-5.5 + k, -L + 0.3 + (k % 2) * 0.1, 4.5 + 14.75)), k % 2 == 0 and red or redDark, M.Fabric)
end
-- the crest in 3D parts (SurfaceGuis stop drawing beyond ~60 studs, and the crest is seen in wides):
-- a red roundel with a gold rim, a crossed sword and spear behind a gold shield with a green gem, a crown above
local cr = G("Crest", dr)
local cz, cy = -L + 0.9, 29.6
P(cr, "Roundel", V(0.4, 8, 8), CF(at(0, cz, cy)) * CFrame.Angles(0, math.pi / 2, 0), redDark, M.Fabric, Enum.PartType.Cylinder)
P(cr, "Rim", V(0.3, 8.6, 8.6), CF(at(0, cz - 0.1, cy)) * CFrame.Angles(0, math.pi / 2, 0), gold, M.Metal, Enum.PartType.Cylinder)
P(cr, "Sword", V(0.45, 7, 0.2), CF(at(0, cz + 0.3, cy)) * CFrame.Angles(0, 0, rad(-40)), C(210, 214, 222), M.Metal)
P(cr, "SwordGuard", V(2, 0.4, 0.25), CF(at(0, cz + 0.35, cy) + V(1.86, 0, 0) * 0 ) * CFrame.Angles(0, 0, rad(-40)) * CF(0, -2.2, 0), gold, M.Metal)
P(cr, "Spear", V(0.3, 7.4, 0.2), CF(at(0, cz + 0.3, cy)) * CFrame.Angles(0, 0, rad(40)), C(150, 110, 60), M.Wood)
P(cr, "SpearHead", V(0.7, 1.2, 0.22), CF(at(0, cz + 0.32, cy)) * CFrame.Angles(0, 0, rad(40)) * CF(0, 3.9, 0) * CFrame.Angles(0, 0, rad(45)), C(210, 214, 222), M.Metal)
P(cr, "Shield", V(3.4, 3, 0.4), CF(at(0, cz + 0.5, cy + 0.4)), gold, M.Metal)
P(cr, "ShieldPoint", V(2.4, 2.4, 0.4), CF(at(0, cz + 0.5, cy - 1.1)) * CFrame.Angles(0, 0, rad(45)), gold, M.Metal)
P(cr, "ShieldRim", V(3.7, 0.3, 0.45), CF(at(0, cz + 0.52, cy + 1.95)), goldDark, M.Metal)
ball(cr, "Gem", 1, CF(at(0, cz + 0.8, cy + 0.2)), C(60, 170, 110), M.Glass)
P(cr, "CrownBand", V(2.6, 0.5, 0.35), CF(at(0, cz + 0.5, cy + 2.7)), gold, M.Metal)
for i, x in { -1, 0, 1 } do P(cr, "CrownPoint", V(0.5, i == 2 and 1.1 or 0.8, 0.35), CF(at(x, cz + 0.5, cy + 3.2 + (i == 2 and 0.15 or 0))), gold, M.Metal) end
local cl = P(cr, "Label", V(6, 0.7, 0.1), CF(at(0, cz + 0.2, cy - 4.8)), redDark, M.Fabric)
label(gui(cl, Enum.NormalId.Back, 60), SIGNS.kingdom, 0.5, 0.5, 1, 1, gold)
local can = G("Canopy", dz)
P(can, "Roof", V(13, 0.8, 7), CF(at(0, -L + 4, 24)), redDark, M.Fabric)
P(can, "Valance", V(13.2, 1.6, 0.25), CF(at(0, -L + 7.5, 23.2)), red, M.Fabric)
for _, s in { -1, 1 } do P(can, "ValanceSide", V(0.25, 1.6, 7), CF(at(s * 6.6, -L + 4, 23.2)), red, M.Fabric) end
P(can, "Fringe", V(13.4, 0.25, 0.3), CF(at(0, -L + 7.6, 22.3)), gold, M.Fabric)
for x = -6, 6, 1 do ball(can, "Tassel", 0.35, CF(at(x, -L + 7.65, 22)), gold, M.Fabric) end

-- braziers at the dais corners and in front of the circle
for _, p in { V(-11.5, 0, -51), V(11.5, 0, -51), V(-9, 0, -18), V(9, 0, -18) } do
  local br = G("Brazier", dz)
  local x, z = p.X, p.Z
  P(br, "Foot", V(2.2, 0.5, 2.2), CF(at(x, z, 0.25)), iron, M.Metal)
  cyl(br, "Stem", 0.8, 3.4, CF(at(x, z, 2.2)), iron, M.Metal)
  cyl(br, "Bowl", 2.6, 0.9, CF(at(x, z, 4.3)), iron, M.Metal)
  cyl(br, "Rim", 2.9, 0.25, CF(at(x, z, 4.8)), gold, M.Metal)
  local coals = cyl(br, "Coals", 2.2, 0.2, CF(at(x, z, 4.85)), C(255, 110, 40), M.Neon); coals.CastShadow = false
  fire(br, CF(at(x, z, 4.95)), 1.3, 1.8)   -- 1.7 read too tall next to the cast
  light(coals, C(255, 170, 100), 0.8, 14)
end
task.wait()

-- ===== story signs: war map table (left aisle front), the four heroes tapestry (right aisle end) =====
local sg = G("Signs")
do -- war table
  local x, z = -24, -50
  P(sg, "TableTop", V(9, 0.5, 6), CF(at(x, z, 3.2)), oak, M.Wood)
  for _, s in { -1, 1 } do for _, t in { -1, 1 } do P(sg, "Leg", V(0.7, 3, 0.7), CF(at(x + s * 4, z + t * 2.6, 1.5)), oakDark, M.Wood) end end
  local map = P(sg, "Map", V(8.2, 0.05, 5.4), CF(at(x, z, 3.48)), C(222, 196, 148), M.Fabric)
  local g = gui(map, Enum.NormalId.Top, 60)
  frame(g, 0.45, 0.55, 0.62, 0.7, C(150, 160, 104), 0.35); frame(g, 0.7, 0.35, 0.36, 0.42, C(150, 160, 104), 0.4)
  frame(g, 0.3, 0.4, 0.22, 0.22, C(110, 120, 84), 0.5)                      -- forest
  frame(g, 0.62, 0.62, 0.1, 0.1, C(90, 90, 96), 0.2)                         -- the castle
  label(g, SIGNS.map, 0.5, 0.08, 0.8, 0.12, C(110, 30, 26))
  label(g, SIGNS.lost, 0.5, 0.93, 0.7, 0.08, C(70, 40, 30))
  for _, p in { { 0.22, 0.6 }, { 0.3, 0.75 }, { 0.42, 0.32 }, { 0.5, 0.8 }, { 0.8, 0.3 }, { 0.84, 0.5 }, { 0.2, 0.3 }, { 0.38, 0.55 }, { 0.72, 0.18 } } do
    label(g, "X", p[1], p[2], 0.07, 0.1, C(180, 24, 24), Enum.Font.GothamBlack)
  end
  -- markers, a candle, a dagger pinning the map
  for k = 1, 5 do cyl(sg, "Marker", 0.3, 0.5, CF(at(x - 3 + k * 1.1, z + 1.4 - (k % 2) * 2, 3.75)), k % 2 == 0 and red or iron) end
  cyl(sg, "Candle", 0.35, 1, CF(at(x + 3.6, z - 2.2, 3.95)), C(236, 226, 200))
  P(sg, "Dagger", V(0.15, 0.15, 2.2), CF(at(x - 1, z - 0.5, 3.6)) * CFrame.Angles(0, rad(30), 0), C(190, 190, 196), M.Metal)
end
do -- the four heroes tapestry on the back wall of the right aisle
  local tp = P(sg, "Tapestry", V(11, 14, 0.25), CF(at(24, -L + 0.2, 10)), C(70, 52, 96), M.Fabric)
  P(sg, "TapRod", V(12, 0.35, 0.35), CF(at(24, -L + 0.4, 17.2)), gold, M.Metal)
  local g = gui(tp, Enum.NormalId.Back, 40)
  frame(g, 0.5, 0.5, 0.94, 0.95, C(96, 72, 124), 0.04)
  label(g, SIGNS.tapestry, 0.5, 0.09, 0.85, 0.09, C(230, 190, 90))
  local icons = { "sword", "spear", "bow", "shield" }
  for i, w in icons do
    local x = 0.14 + (i - 1) * 0.24
    frame(g, x, 0.42, 0.1, 0.08, C(236, 210, 170), 0.5)              -- head
    frame(g, x, 0.56, 0.12, 0.2, C(200, 170, 110), 0.1)              -- body
    frame(g, x - 0.025, 0.74, 0.04, 0.16, C(120, 96, 70)); frame(g, x + 0.025, 0.74, 0.04, 0.16, C(120, 96, 70))
    if w == "sword" then frame(g, x + 0.08, 0.45, 0.02, 0.3, C(220, 220, 230), nil, 20)
    elseif w == "spear" then frame(g, x + 0.08, 0.48, 0.015, 0.5, C(170, 130, 80))
    elseif w == "bow" then frame(g, x + 0.08, 0.52, 0.06, 0.26, C(170, 130, 80), 0.5)
    else frame(g, x + 0.06, 0.56, 0.11, 0.15, C(150, 120, 80), 0.3); frame(g, x + 0.06, 0.56, 0.035, 0.05, C(90, 200, 120), 0.5) end
  end
  frame(g, 0.5, 0.92, 0.8, 0.02, C(230, 190, 90))
end
-- left aisle end: a gold-framed portrait of the king (built in parts so it reads from far), two suits of armour
do
  local pt = G("Portrait", sg)
  local x, z = -24, -L + 0.3
  P(pt, "Frame", V(9, 11, 0.5), CF(at(x, z, 11)), gold, M.Metal)
  P(pt, "Canvas", V(8, 10, 0.2), CF(at(x, z + 0.3, 11)), C(46, 40, 56))
  P(pt, "Robe", V(5.4, 3.6, 0.15), CF(at(x, z + 0.42, 8)), red, M.Fabric)
  P(pt, "Fur", V(5.6, 0.6, 0.16), CF(at(x, z + 0.44, 9.7)), C(236, 230, 220), M.Fabric)
  P(pt, "Head", V(2.2, 2.2, 0.16), CF(at(x, z + 0.43, 11.5)), C(232, 196, 160))
  P(pt, "Beard", V(2.2, 1.2, 0.17), CF(at(x, z + 0.45, 10.6)), C(226, 226, 222))
  P(pt, "Crown", V(2.4, 0.7, 0.17), CF(at(x, z + 0.45, 12.9)), gold, M.Metal)
  for _, o in { -0.9, 0, 0.9 } do P(pt, "CrownPt", V(0.4, 0.6, 0.17), CF(at(x + o, z + 0.45, 13.5)), gold, M.Metal) end
  P(pt, "Plaque", V(3, 0.7, 0.2), CF(at(x, z + 0.4, 5.2)), goldDark, M.Metal)
  local lamp = ball(pt, "PictureLight", 0.4, CF(at(x, z + 1.2, 17)), flame, M.Neon); lamp.CastShadow = false
  P(pt, "LampArm", V(0.2, 0.2, 1.2), CF(at(x, z + 0.7, 17)), gold, M.Metal)
end
for _, p in { V(-28.5, 0, -66), V(28.5, 0, -66) } do
  local a = G("Armour", sg)
  local ironC, steel = C(90, 92, 98), C(150, 154, 162)
  local cf = CF(at(p.X, p.Z, 0)) * CFrame.Angles(0, p.X < 0 and -math.pi / 2 or math.pi / 2, 0)
  P(a, "Stand", V(2.6, 0.5, 2.6), cf * CF(0, 0.25, 0), oakDark, M.Wood)
  P(a, "Legs", V(2, 2.2, 1), cf * CF(0, 1.6, 0), steel, M.Metal)
  P(a, "Chest", V(2.1, 2.2, 1.1), cf * CF(0, 3.8, 0), steel, M.Metal)
  P(a, "Belt", V(2.15, 0.35, 1.15), cf * CF(0, 2.8, 0), C(80, 50, 36), M.Leather)
  for _, sx in { -1.55, 1.55 } do P(a, "Arm", V(1, 2.2, 1), cf * CF(sx, 3.8, 0), steel, M.Metal)
    P(a, "Pauldron", V(1.3, 0.6, 1.3), cf * CF(sx, 4.95, 0), ironC, M.Metal) end
  P(a, "Helm", V(1.3, 1.4, 1.3), cf * CF(0, 5.6, 0), steel, M.Metal)
  P(a, "Visor", V(1, 0.15, 0.1), cf * CF(0, 5.7, -0.66), C(20, 20, 24))
  P(a, "Plume", V(0.25, 0.9, 1.1), cf * CF(0, 6.6, 0.1), red, M.Fabric)
  P(a, "Halberd", V(0.2, 8, 0.2), cf * CF(1.6, 4, -0.7), oakDark, M.Wood)
  P(a, "Blade", V(0.1, 1.4, 1), cf * CF(1.6, 7.6, -0.9), steel, M.Metal)
end
-- four hero statues in the aisles (sword + spear left, bow + shield right), stone on plinths
local st = G("Statues")
local function statue(x, z, face, w)
  local s = G("Statue", st)
  local cf = CF(at(x, z, 0)) * CFrame.Angles(0, face, 0)
  local sc2 = C(170, 168, 160)
  P(s, "Plinth", V(4, 2.4, 3), cf * CF(0, 1.2, 0), trim)
  P(s, "Legs", V(2, 2.2, 1), cf * CF(0, 3.5, 0), sc2, M.Slate)
  P(s, "Torso", V(2, 2.2, 1), cf * CF(0, 5.7, 0), sc2, M.Slate)
  P(s, "Head", V(1.2, 1.2, 1.2), cf * CF(0, 7.4, 0), sc2, M.Slate)
  P(s, "ArmL", V(1, 2.2, 1), cf * CF(-1.5, 5.7, 0), sc2, M.Slate)
  P(s, "ArmR", V(1, 2.2, 1), cf * CF(1.5, 5.9, -0.4) * CFrame.Angles(rad(30), 0, 0), sc2, M.Slate)
  if w == "sword" then P(s, "Sword", V(0.3, 4, 0.15), cf * CF(1.5, 6.9, -1.6) * CFrame.Angles(rad(30), 0, 0), sc2, M.Slate)
  elseif w == "spear" then P(s, "Spear", V(0.25, 8, 0.25), cf * CF(1.5, 6.4, -0.8), sc2, M.Slate)
  elseif w == "bow" then P(s, "Bow", V(0.3, 4, 1), cf * CF(-1.6, 5.8, -0.6), sc2, M.Slate)
  else P(s, "Shield", V(2.2, 2.6, 0.4), cf * CF(-1.3, 5.6, -0.8), sc2, M.Slate) end
end
statue(-25, -36, -math.pi / 2, "sword"); statue(-25, -12, -math.pi / 2, "spear")
statue(25, -36, math.pi / 2, "bow"); statue(25, -12, math.pi / 2, "shield")
-- tall iron candle stands along the carpet, urns with ferns at the column bases
local dd = G("Dressing")
for _, z in { -6, 18, 42, 64 } do for _, s in { -1, 1 } do
  local x = s * 9.5
  P(dd, "StandFoot", V(1.4, 0.3, 1.4), CF(at(x, z, 0.15)), iron, M.Metal)
  cyl(dd, "StandPole", 0.3, 5.5, CF(at(x, z, 3)), iron, M.Metal)
  P(dd, "StandCross", V(2, 0.2, 0.2), CF(at(x, z, 5.7)), iron, M.Metal)
  for _, o in { -0.9, 0, 0.9 } do
    cyl(dd, "Candle", 0.3, 0.8, CF(at(x + o, z, 6.2)), C(236, 226, 200))
    local f = ball(dd, "Flame", 0.28, CF(at(x + o, z, 6.75)), flame, M.Neon); f.CastShadow = false
  end
end end
for k = 0, 10, 2 do for _, s in { -1, 1 } do
  local z = -60 + k * 12 + 6
  local x = s * (XN + 3.5)
  cyl(dd, "Urn", 1.8, 1.8, CF(at(x, z, 0.9)), C(150, 120, 90), M.Slate)
  cyl(dd, "UrnLip", 2.1, 0.3, CF(at(x, z, 1.9)), goldDark, M.Metal)
  for f = 0, 6 do local a = f / 7 * math.pi * 2
    P(dd, "Frond", V(0.35, 0.12, 2.2), CF(at(x + math.cos(a) * 0.7, z + math.sin(a) * 0.7, 2.6)) * CFrame.Angles(0, -a + math.pi / 2, 0) * CFrame.Angles(rad(35), 0, 0), C(70, 112, 60), M.Grass)
  end
end end
-- weapon racks and a guard's bench near the door
for _, s in { -1, 1 } do
  local x = s * 28
  P(dd, "RackBack", V(0.4, 5, 6), CF(at(x + s * 2.6, 64, 3)), oakDark, M.Wood)
  for k = 0, 3 do
    P(dd, "RackSpear", V(0.2, 6.5, 0.2), CF(at(x + s * 2.2, 61.8 + k * 1.4, 3.6)) * CFrame.Angles(0, 0, s * rad(8)), oak, M.Wood)
    P(dd, "SpearHead", V(0.25, 0.7, 0.15), CF(at(x + s * 2.65, 61.8 + k * 1.4, 7.1)) * CFrame.Angles(0, 0, s * rad(8)), C(190, 190, 196), M.Metal)
  end
  P(dd, "Bench", V(2, 0.4, 6), CF(at(x, 54, 1.8)), oak, M.Wood)
  for _, t in { -2.4, 2.4 } do P(dd, "BenchLeg", V(1.6, 1.6, 0.4), CF(at(x, 54 + t, 0.8)), oakDark, M.Wood) end
end
task.wait()

-- ===== outside: the town below the castle, hills, and burning villages behind the throne (-Z) =====
local out = G("Outside")
P(out, "Ground", V(2400, 2, 2400), CF(at(0, -300, -61)), C(96, 110, 72), M.Grass)
local hillC = { C(88, 104, 70), C(80, 96, 66), C(104, 112, 78) }
for k = 1, 26 do
  local a = rnd:NextNumber(0, math.pi * 2); local d = rnd:NextNumber(500, 1000)
  local r = rnd:NextNumber(140, 320)
  ball(out, "Hill", r, CF(at(math.cos(a) * d, math.sin(a) * d - 100, -60 - r * 0.62)), hillC[k % 3 + 1])
end
local roofC = { C(150, 70, 50), C(120, 60, 46), C(90, 80, 76), C(160, 96, 60) }
local wallC = { C(214, 200, 170), C(196, 180, 150), C(170, 150, 120) }
for k = 1, 160 do
  local a = rnd:NextNumber(0, math.pi * 2); local d = rnd:NextNumber(110, 420)
  local x, z = math.cos(a) * d, math.sin(a) * d - 100
  if math.abs(x) > 50 or math.abs(z) > 95 then
    local w, dpt, h = rnd:NextNumber(8, 14), rnd:NextNumber(8, 12), rnd:NextNumber(6, 10)
    local yaw = rnd:NextNumber(0, math.pi)
    local base = CF(at(x, z, -60)) * CFrame.Angles(0, yaw, 0)
    P(out, "House", V(w, h, dpt), base * CF(0, h / 2, 0), wallC[k % 3 + 1])
    for _, s in { -1, 1 } do
      Wd(out, "Roof", V(w + 1, h * 0.5, dpt / 2 + 0.5), base * CF(0, h + h * 0.25, s * (dpt / 4 + 0.25)) * CFrame.Angles(0, s > 0 and math.pi or 0, 0), roofC[k % 4 + 1])
    end
  end
end
-- the outer curtain wall + towers of the castle (seen through the side windows)
for _, s in { -1, 1 } do
  P(out, "Rampart", V(6, 40, 260), CF(at(s * 70, -60, -21)), stoneLow)
  for k = 0, 3 do cyl(out, "Tower", 16, 70, CF(at(s * 70, -150 + k * 80, -25)), stoneLow)
    P(out, "TowerRoof", V(14, 14, 14), CF(at(s * 70, -150 + k * 80, 18)) * CFrame.Angles(0, rad(45), 0), C(70, 64, 80), M.Slate) end
end
-- burning villages on a ridge right behind the throne windows (in the low lens's line of sight), smoke drifting left
local hz = G("Horizon", out)   -- ridge + villages, scaled toward the hall at the end (particles cull past ~250 studs)
for x = -420, 420, 80 do
  ball(hz, "Ridge", 240, CF(at(x, -345 + rnd:NextNumber(-25, 25), -78 + rnd:NextNumber(-10, 6))), hillC[math.floor((x + 420) / 80) % 3 + 1])
end
-- a dark scorched ridge line just in front of the villages, so the ruins stand on a hilltop instead of floating over
-- the pale hazed ground (2026-12-15 still: "orange boxes floating"); wedges give it a broken silhouette
P(hz, "RidgeBand", V(900, 30, 30), CF(at(0, -258, 16)), C(82, 88, 62), M.Grass)
for x = -440, 440, 40 do
  local h = rnd:NextNumber(1.5, 3.5)
  Wd(hz, "RidgeBump", V(rnd:NextNumber(30, 60), h, 14), CF(at(x, -258, 31 + h / 2)) * CFrame.Angles(0, (x // 40) % 2 == 0 and 0 or math.pi, 0), C(70, 72, 54), M.Grass)
end
for _, v in { V(-46, 0, -270), V(46, 0, -266), V(-14, 0, -282), V(-120, 0, -276), V(124, 0, -272) } do   -- first two sit in the throne windows' sightlines
  local vg = G("BurningVillage", hz)
  for k = 1, 7 do
    local x, z = v.X + rnd:NextNumber(-16, 16), v.Z + rnd:NextNumber(-8, 8)
    local rc = CF(at(x, z, 34)) * CFrame.Angles(0, rnd:NextNumber(0, 3), 0)
    P(vg, "Ruin", V(6, 4, 5), rc, C(52, 44, 40))
    Wd(vg, "Roof", V(6.4, 2.6, 2.8), rc * CF(0, 3.3, 1.3) * CFrame.Angles(rad(-8), math.pi, rad(6)), C(36, 28, 26))   -- half a charred roof, the rest fallen in
    fire(vg, CF(at(x, z, 36.2)), rnd:NextNumber(4.5, 6.5), 5)
  end
  local core = emitter(vg, "Glow", CF(at(v.X, v.Z + 6, 38)), V(1, 1, 1))   -- light only: a visible glow ball read as a blob
  light(core, C(255, 120, 50), 2.5, 50)   -- 5 lit the smoke orange; the columns must read dark
  smoke(vg, CF(at(v.X, v.Z, 40)), 16, V(-2.2, 0, 0.6))   -- one tall column drifting left in the wind
end
-- Studio stops drawing particles ~250 studs from the camera: the fire and smoke vanished from the hall (2026-12-15).
-- Shrink the whole horizon toward a throne-end camera (0, 5, -12): same picture through the windows, half the distance.
hz.WorldPivot = CF(at(0, -12, 5)); hz:ScaleTo(0.52)
-- Particles only run near the REAL editor camera (screen_capture moves it for one frame only): before a still, set
-- workspace.CurrentCamera to the shot and wait ~12 s for the smoke to fill; the recorder already moves that camera.

local n = 0; for _, d in root:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
return "SetThroneHall built: " .. n .. " parts"
