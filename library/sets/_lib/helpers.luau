-- Shared set helpers (Shield Summon, 2026-12-15). Spliced in by scripts/roblox/run_set.py at the '-- @helpers' line.
-- Needs O (Vector3 origin) and root (the set Model) defined before it. Fire/smoke are particles, never balls.
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material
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
-- a box with a SurfaceGui sign
local function sign(parent, text, size, cf, bg, fg, face)
  local b = P(parent, "Sign", size, cf, bg, M.Wood); local g = gui(b, face or Enum.NormalId.Front, 40)
  label(g, text, 0.5, 0.5, 0.92, 0.8, fg or C(240, 232, 210)); return b
end
-- glowing window pane that is NOT a strong light near white (stage 3): neon at low colour, no PointLight
local function litPane(parent, size, cf, col) local p = P(parent, "LitPane", size, cf, col or C(150, 88, 40), M.Neon); p.CastShadow = false; return p end
local rnd = Random.new(1215)
