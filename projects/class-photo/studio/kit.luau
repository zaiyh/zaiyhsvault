-- Class Photo building kit, put in front of classroom.luau and hallway.luau by build_sets.py. Layout axes: x east, y north, z up.
assert(workspace:GetAttribute("ClassPhoto"), "not Class Photo's own place")
local M, C, V, CF, rad = Enum.Material, Color3.fromRGB, Vector3.new, CFrame.new, math.rad
local N = Enum.NormalId
local rnd = Random.new(4)
local OX = 0
local function at(x, y, z) return V(OX + x, z, -y) end
local function G(name, parent) local m = Instance.new("Model"); m.Name = name; m.Parent = parent; return m end
local function P(parent, name, size, cf, col, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Anchored = true; p.CanCollide = false; p.Size = size; p.CFrame = cf; p.Color = col; p.Material = mat or M.SmoothPlastic
  p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth; if shape then p.Shape = shape end
  if p.Material == M.Wood then p.MaterialVariant = "Wood Floor MV"; p.Color = C(math.min(255, col.R * 357), math.min(255, col.G * 352), math.min(255, col.B * 342)) end   -- the variant draws darker
  p.Parent = parent; return p
end
-- box: centre x, y; z0 = its underside; sizes along x, y, z
local function B(parent, name, x, y, z0, sx, sy, sz, col, mat) return P(parent, name, V(sx, sz, sy), CF(at(x, y, z0 + sz / 2)), col, mat) end
local function cyl(parent, name, d, h, cf, col, mat) return P(parent, name, V(h, d, d), cf * CFrame.Angles(0, 0, rad(90)), col, mat, Enum.PartType.Cylinder) end   -- upright in cf
local function ball(parent, name, sx, sy, sz, cf, col, mat) local p = P(parent, name, V(sx, sy, sz), cf, col, mat); local m = Instance.new("SpecialMesh"); m.MeshType = Enum.MeshType.Sphere; m.Parent = p; return p end
local function gui(p, face, ppu) local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = ppu or 60; g.LightInfluence = 1; g.Parent = p; return g end
local function label(g, s, x, y, w, h, col, font) local l = Instance.new("TextLabel"); l.BackgroundTransparency = 1; l.AnchorPoint = Vector2.new(0.5, 0.5); l.Position = UDim2.fromScale(x, y); l.Size = UDim2.fromScale(w, h); l.Text = s; l.TextScaled = true; l.TextColor3 = col; l.Font = font or Enum.Font.PatrickHand; l.Parent = g; return l end
local function frame(g, x, y, w, h, col, round) local f = Instance.new("Frame"); f.BorderSizePixel = 0; f.AnchorPoint = Vector2.new(0.5, 0.5); f.Position = UDim2.fromScale(x, y); f.Size = UDim2.fromScale(w, h); f.BackgroundColor3 = col; f.Parent = g; if round then local u = Instance.new("UICorner"); u.CornerRadius = UDim.new(round, 0); u.Parent = f end; return f end
local function light(p, col, b, r) local l = Instance.new("PointLight"); l.Color = col; l.Brightness = b; l.Range = r; l.Shadows = false; l.Parent = p; return l end
local CREAM, SAGE, RAIL, CEIL = C(240, 216, 168), C(112, 146, 112), C(118, 76, 48), C(236, 222, 190)
local WOOD, DWOOD, HONEY, IRON, DARK, BRASS = C(170, 112, 64), C(98, 60, 40), C(196, 128, 70), C(62, 66, 74), C(40, 38, 42), C(206, 160, 72)
local PAPER, CHALK = C(246, 238, 216), C(238, 240, 230)
-- panelling on a wall: s = +1/-1 the side of the wall the room is on; along x (axis "x") or y
local function panel(parent, axis, a, b, face, s, h)
  local mid, len = (a + b) / 2, b - a
  local function strip(name, z0, tall, deep, col, mat) if axis == "x" then B(parent, name, mid, face + s * deep / 2, z0, len, deep, tall, col, mat) else B(parent, name, face + s * deep / 2, mid, z0, deep, len, tall, col, mat) end end
  strip("Panel", 0, h, 0.08, SAGE); strip("Skirting", 0, 0.45, 0.2, RAIL, M.Wood); strip("Rail", h, 0.16, 0.2, RAIL, M.Wood)
  for k = 1, math.floor(len / 1.1) - 1 do local q = a + k * len / math.floor(len / 1.1); if axis == "x" then B(parent, "Groove", q, face + s * 0.05, 0.45, 0.07, 0.1, h - 0.45, SAGE:Lerp(DARK, 0.45)) else B(parent, "Groove", face + s * 0.05, q, 0.45, 0.1, 0.07, h - 0.45, SAGE:Lerp(DARK, 0.45)) end end
end
local function drawing(g, k)   -- a child's crayon drawing: never two the same, nothing red
  local sky, sun, land = ({ C(150, 206, 236), C(250, 226, 170), C(206, 190, 230) })[k % 3 + 1], C(250, 196, 60), ({ C(110, 170, 90), C(96, 150, 190), C(214, 176, 96) })[k % 3 + 1]
  frame(g, 0.5, 0.5, 0.88, 0.88, sky); frame(g, 0.5, 0.82, 0.88, 0.24, land); frame(g, 0.2 + (k % 4) * 0.2, 0.22, 0.17, 0.2, sun, 0.5)
  if k % 2 == 0 then frame(g, 0.5, 0.6, 0.3, 0.26, C(224, 150, 80)); local r = frame(g, 0.5, 0.44, 0.24, 0.2, C(110, 70, 120)); r.Rotation = 45; frame(g, 0.5, 0.66, 0.08, 0.14, C(90, 60, 40))
  else for j = 0, 1 + k % 3 do local x = 0.28 + j * 0.2; frame(g, x, 0.52, 0.09, 0.1, C(240, 200, 160), 0.5); frame(g, x, 0.66, 0.1, 0.2, ({ C(70, 120, 190), C(240, 170, 60), C(130, 90, 170) })[(j + k) % 3 + 1]); end end
end
local function tree(parent, x, y, h, col) local t = G("Tree", parent); cyl(t, "Trunk", h * 0.09, h * 0.6, CF(at(x, y, h * 0.3 - 0.4)), C(96, 66, 46), M.Wood)
  for k = 1, 16 do local a, r = k * 2.4, h * 0.19 * (k % 4) / 1.9; ball(t, "Leaves", h * 0.25, h * 0.2, h * 0.25, CF(at(x + math.cos(a) * r, y + math.sin(a) * r, h * 0.62 + (k % 4) * h * 0.08)) * CFrame.Angles(k, k * 2, 0), col:Lerp(C(250, 220, 90), (k % 4) * 0.09), M.Grass) end; return t end
local LINECOL = C(214, 188, 140)
local function boardline(parent, wx, s, y, z0, z1) B(parent, "Board line", wx + s * 0.02, y, z0, 0.05, 0.05, z1 - z0, LINECOL) end
local function swag(fl, x, y0, y1, z) for j = 0, 9 do local u = j / 9; local p = at(x, y0 + (y1 - y0) * u, z - 1.1 * 4 * u * (1 - u)); local b = P(fl, "Bulb", V(0.17, 0.21, 0.17), CF(p), C(255, 214, 140), M.Neon, Enum.PartType.Ball); b.CastShadow = false; P(fl, "Bulb cap", V(0.09, 0.1, 0.09), CF(p + V(0, 0.13, 0)), DARK)
      if j < 9 then local v = (j + 1) / 9; local q = at(x, y0 + (y1 - y0) * v, z - 1.1 * 4 * v * (1 - v)); local w = P(fl, "Wire", V(0.035, 0.035, (q - p).Magnitude), CFrame.lookAt((p + q) / 2 + V(0, 0.18, 0), q + V(0, 0.18, 0)), DARK); w.CastShadow = false end end end
