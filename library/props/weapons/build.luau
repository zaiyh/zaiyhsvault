-- Hero weapons (Shield Summon 2026-12-15): Theo's round wooden shield with the green gem (clue 1: it glows faintly when
-- he is alone; Gem.GemLight brightness 0 -> 0.6), a knight's sword, a spear, a recurve bow. Sized for the R6 cast
-- (arm = 1x2x1). Each is a Model in ServerStorage.SS_Weapons whose PIVOT IS THE GRIP: pivot it to the hand
-- (limbCF(arm) * CFrame.new(0, -1.05, 0)) and +Y points out of the fist (blade up), -Z is the side facing away.
-- Shield: pivot = the arm strap at its back centre, face toward -Z (strap it to the forearm, face out).
local old = game.ServerStorage:FindFirstChild("SS_Weapons"); if old then old:Destroy() end
local root = Instance.new("Folder"); root.Name = "SS_Weapons"
local V, C, CF, rad = Vector3.new, Color3.fromRGB, CFrame.new, math.rad
local M = Enum.Material
local function P(parent, name, size, cf, col, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Color = col; p.Material = mat or M.SmoothPlastic
  p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent; return p
end
local function Wd(parent, name, size, cf, col, mat)
  local w = Instance.new("WedgePart"); w.Name = name; w.Size = size; w.CFrame = cf; w.Color = col; w.Material = mat or M.SmoothPlastic
  w.Anchored = true; w.CanCollide = false; w.CanQuery = false; w.Parent = parent; return w
end
local function model(name) local m = Instance.new("Model"); m.Name = name; m.Parent = root; return m end
local steel, steelDk, gold, leather, oak, oakDk = C(196, 200, 206), C(120, 124, 130), C(200, 160, 70), C(92, 60, 40), C(140, 98, 58), C(96, 64, 38)
local GRIP = CF(0, 0, 0)   -- every model is built around the origin = the grip

-- ===== Theo's shield: planks in a disc, iron rim of segments, a domed boss with the green gem =====
do
  local m = model("Shield")
  local R, T = 1.75, 0.22   -- radius, thickness (diameter 3.5: covers the R6 torso width)
  local face = CF(0, 0.2, -0.55)   -- the disc's centre: a little above the grip, in front of the forearm
  -- planks: vertical strips clipped to the circle (each one a slab whose height follows the circle)
  for k = -3, 3 do
    local x = k * 0.5
    local h = 2 * math.sqrt(math.max(R * R - x * x, 0)) - 0.06
    P(m, "Plank", V(0.48, h, T), face * CF(x, 0, 0), (k % 2 == 0) and oak or C(128, 88, 52), M.WoodPlanks)
  end
  -- iron rim: 24 short segments round the edge, and two iron bands across the planks
  for i = 0, 23 do
    local a = i / 24 * math.pi * 2
    P(m, "Rim", V(0.5, 0.18, T + 0.08), face * CF(math.cos(a) * (R - 0.02), math.sin(a) * (R - 0.02), 0) * CFrame.Angles(0, 0, a + math.pi / 2), steelDk, M.Metal)
  end
  for _, y in { -0.9, 0.9 } do
    local w = 2 * math.sqrt(R * R - y * y) - 0.1
    P(m, "Band", V(w, 0.16, 0.06), face * CF(0, y, -T / 2 - 0.02), steelDk, M.Metal)
    for _, x in { -w / 2 + 0.2, w / 2 - 0.2 } do P(m, "Rivet", V(0.1, 0.1, 0.1), face * CF(x, y, -T / 2 - 0.06), steel, M.Metal, Enum.PartType.Ball) end
  end
  -- boss: a steel dome (ball half sunk) with a gold ring, and the green gem in its centre
  P(m, "Boss", V(0.9, 0.9, 0.9), face * CF(0, 0, -T / 2), steel, M.Metal, Enum.PartType.Ball)
  P(m, "BossRing", V(0.08, 1.05, 1.05), face * CF(0, 0, -T / 2 - 0.02) * CFrame.Angles(0, rad(90), 0), gold, M.Metal, Enum.PartType.Cylinder)
  local gem = P(m, "Gem", V(0.42, 0.42, 0.42), face * CF(0, 0, -T / 2 - 0.42), C(40, 200, 90), M.Glass, Enum.PartType.Ball)
  gem.Transparency = 0.15; gem.Reflectance = 0.2
  local core = P(m, "GemCore", V(0.24, 0.24, 0.24), face * CF(0, 0, -T / 2 - 0.42), C(90, 255, 140), M.Neon, Enum.PartType.Ball)
  local gl = Instance.new("PointLight"); gl.Name = "GemLight"; gl.Color = C(90, 255, 140); gl.Brightness = 0; gl.Range = 6; gl.Parent = core
  -- the back: arm strap + hand grip (leather), so the side view reads as a real shield
  P(m, "Strap", V(0.9, 0.22, 0.2), face * CF(0, -0.2, T / 2 + 0.1), leather, M.Leather)
  P(m, "HandGrip", V(0.2, 0.7, 0.2), face * CF(0, -0.2, T / 2 + 0.25), leather, M.Leather)
  m.WorldPivot = GRIP
end

-- ===== sword: blade with a fuller, crossguard, leather grip, pommel =====
do
  local m = model("Sword")
  P(m, "Grip", V(0.22, 0.8, 0.22), CF(0, 0, 0), leather, M.Leather)
  P(m, "Pommel", V(0.34, 0.34, 0.34), CF(0, -0.5, 0), gold, M.Metal, Enum.PartType.Ball)
  P(m, "Guard", V(1.3, 0.18, 0.26), CF(0, 0.48, 0), gold, M.Metal)
  for _, s in { -1, 1 } do P(m, "GuardEnd", V(0.22, 0.22, 0.22), CF(s * 0.68, 0.48, 0), gold, M.Metal, Enum.PartType.Ball) end
  P(m, "Blade", V(0.36, 3.0, 0.08), CF(0, 2.07, 0), steel, M.Metal)
  P(m, "Fuller", V(0.08, 2.4, 0.1), CF(0, 1.85, 0), steelDk, M.Metal)
  P(m, "Tip", V(0.255, 0.255, 0.08), CF(0, 3.57, 0) * CFrame.Angles(0, 0, rad(45)), steel, M.Metal)   -- a turned square: its top corner is the point
  m.WorldPivot = GRIP
end

-- ===== spear: long oak shaft held a third of the way up, iron leaf head, binding, butt cap, red tassel =====
do
  local m = model("Spear")
  P(m, "Shaft", V(0.2, 7.4, 0.2), CF(0, 1.3, 0), oakDk, M.Wood)
  P(m, "Binding", V(0.26, 0.7, 0.26), CF(0, 0, 0), leather, M.Leather)
  P(m, "Socket", V(0.26, 0.5, 0.26), CF(0, 5.2, 0), steelDk, M.Metal)
  P(m, "Head", V(0.42, 1.2, 0.08), CF(0, 5.95, 0), steel, M.Metal)
  P(m, "HeadTip", V(0.3, 0.3, 0.08), CF(0, 6.55, 0) * CFrame.Angles(0, 0, rad(45)), steel, M.Metal)
  P(m, "Tassel", V(0.3, 0.6, 0.3), CF(0, 4.75, 0), C(170, 36, 40), M.Fabric)
  P(m, "ButtCap", V(0.26, 0.3, 0.26), CF(0, -2.3, 0), steelDk, M.Metal)
  m.WorldPivot = GRIP
end

-- ===== recurve bow: limbs as a chain of short segments on an arc, tips flicking forward, a taut string =====
do
  local m = model("Bow")
  P(m, "Handle", V(0.26, 0.7, 0.3), CF(0, 0, 0), leather, M.Leather)
  local pts = {}
  for i = -10, 10 do
    local u = i / 10   -- -1 bottom tip .. 1 top tip
    local y = u * 2.4
    local z = -0.55 * (1 - u * u) + ((math.abs(u) > 0.85) and (math.abs(u) - 0.85) * 1.6 or 0)   -- bow bends away (-Z), recurve tips back
    pts[#pts + 1] = V(0, y, z)
  end
  for i = 1, #pts - 1 do
    local a, b = pts[i], pts[i + 1]
    local mid, len = (a + b) / 2, (b - a).Magnitude
    local t = 0.2 - math.abs(i - #pts / 2) / #pts * 0.12
    P(m, "Limb", V(t, len + 0.04, 0.26), CFrame.lookAt(mid, mid + (b - a)) * CFrame.Angles(rad(-90), 0, 0), oakDk, M.Wood)
  end
  local top, bot = pts[#pts], pts[1]
  local smid = (top + bot) / 2
  P(m, "String", V(0.03, (top - bot).Magnitude, 0.03), CF(smid), C(230, 226, 210), M.Fabric)
  m.WorldPivot = GRIP
end

-- ===== quiver for the bow hero's back (pivot = top centre; strap it to the torso back) =====
do
  local m = model("Quiver")
  P(m, "Tube", V(2.0, 0.6, 0.6), CF(0, -1, 0) * CFrame.Angles(0, 0, rad(90)), leather, M.Leather, Enum.PartType.Cylinder)   -- cylinders lie along X
  for k = 0, 4 do
    local x = (k - 2) * 0.12
    P(m, "Arrow", V(0.06, 1.2, 0.06), CF(x, 0.4, (k % 2) * 0.1 - 0.05), oak, M.Wood)
    P(m, "Fletch", V(0.04, 0.3, 0.16), CF(x, 0.85, (k % 2) * 0.1 - 0.05), C(220, 220, 214), M.Fabric)
  end
  m.WorldPivot = CF(0, 0, 0)
end
root.Parent = game.ServerStorage
local n = 0; for _, d in root:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
return "SS_Weapons built: " .. n .. " parts"
