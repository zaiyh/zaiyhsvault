-- Star Town sky dressing (zaiyh 2026-12-14, "go ahead and do it"): soft things only, so the background stays calm
-- for the set gate. 1) shooting stars streaking behind the mountains (Beams: head + fading tail; each streak has
-- attributes Dir/Speed so the shot driver can move it); 2) a warm glow rising over Upper Town; 3) low cold mist in the
-- valley and under the deck. Rebuild-safe: everything lives in workspace.StarSky.
local O = Vector3.new(12000, 0, 0)
local V, C, CF = Vector3.new, Color3.fromRGB, CFrame.new
local old = workspace:FindFirstChild("StarSky"); if old then old:Destroy() end
local root = Instance.new("Folder"); root.Name = "StarSky"
local rng = Random.new(5)
local function P(name, size, cf, col, mat, shape, parent)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true; p.Color = col
  p.Material = mat or Enum.Material.SmoothPlastic; p.CanCollide = false; p.CanQuery = false; p.CastShadow = false
  p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or root; return p
end

-- 1) shooting stars: a bright head and a long tapering tail, high over the far ranges all round
local stars = Instance.new("Folder"); stars.Name = "ShootingStars"; stars.Parent = root
for i = 1, 9 do
  local a = (i / 9) * 2 * math.pi + rng:NextNumber(-0.2, 0.2)
  local d = rng:NextNumber(700, 1000)
  local head = O + V(math.cos(a) * d, rng:NextNumber(300, 480), math.sin(a) * d)
  -- falling diagonally, mostly sideways across the view from the town
  local tang = V(-math.sin(a), 0, math.cos(a)) * (rng:NextNumber() < 0.5 and 1 or -1)
  local dir = (tang + V(0, -0.45, 0)).Unit
  local len = rng:NextNumber(70, 130)
  local m = Instance.new("Model"); m.Name = "Streak" .. i; m.Parent = stars
  m:SetAttribute("Dir", dir); m:SetAttribute("Speed", rng:NextNumber(120, 200))
  local h = P("StarHead", V(5, 5, 5), CF(head), C(255, 244, 214), Enum.Material.Neon, Enum.PartType.Ball, m)
  local tail = P("StarTailAnchor", V(1, 1, 1), CF(head - dir * len), C(0, 0, 0), nil, nil, m); tail.Transparency = 1
  local a0 = Instance.new("Attachment", h); local a1 = Instance.new("Attachment", tail)
  local b = Instance.new("Beam"); b.Attachment0 = a0; b.Attachment1 = a1; b.FaceCamera = true
  b.Width0 = 4; b.Width1 = 0.2; b.LightEmission = 1; b.LightInfluence = 0; b.Brightness = 3
  b.Color = ColorSequence.new(C(255, 240, 200), C(150, 170, 255))
  b.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.4, 0.5), NumberSequenceKeypoint.new(1, 1) })
  b.Parent = h
  m.PrimaryPart = h
end

-- soft blobs: a Beam with the engine's round smoke texture has no hard edges (translucent parts showed their outline)
local SOFT = "rbxasset://textures/particles/smoke_main.dds"
local function haze(name, a, b, width, col, tr, bright)
  local p0 = P(name, V(1, 1, 1), CF(a), C(0, 0, 0)); p0.Transparency = 1
  local p1 = P(name .. "End", V(1, 1, 1), CF(b), C(0, 0, 0)); p1.Transparency = 1
  local a0 = Instance.new("Attachment", p0); local a1 = Instance.new("Attachment", p1)
  local bm = Instance.new("Beam"); bm.Attachment0 = a0; bm.Attachment1 = a1; bm.FaceCamera = true
  bm.Texture = SOFT; bm.TextureMode = Enum.TextureMode.Stretch; bm.TextureLength = 1; bm.Segments = 1
  bm.Width0 = width; bm.Width1 = width; bm.LightEmission = 1; bm.LightInfluence = 0; bm.Brightness = bright
  bm.Color = ColorSequence.new(col)
  -- fade both ends: seen from the street below, a flat-ended beam showed straight edges in the sky
  bm.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, math.min(1, tr + 0.15)), NumberSequenceKeypoint.new(0.15, tr), NumberSequenceKeypoint.new(0.6, tr), NumberSequenceKeypoint.new(1, 1) }); bm.Parent = p0
end
-- 2) the glow over Upper Town: warm haze rising off the deck
for k = -1, 1 do haze("UpperGlow", O + V(k * 60, 34, k * 20), O + V(k * 60, 150, k * 20), 260, C(255, 170, 90), 0.62, 1.6) end
-- 3) mist: cold haze lying low in the valley all round the town (none under the deck: it showed as a slab)
for i = 0, 11 do
  local a = i / 12 * 2 * math.pi
  local p = O + V(math.cos(a) * 330, 6, math.sin(a) * 330); local t = V(-math.sin(a), 0, math.cos(a)) * 170
  haze("ValleyMist", p - t, p + t, 80, C(150, 160, 210), 0.55, 0.9)
end
-- 4) a big full moon sitting low behind the far ranges to the north (-Z): over the deck in the street reveal
local mp = O + V(150, 900, -1450)
local moon = P("Moon", V(170, 170, 170), CF(mp), C(236, 238, 255), Enum.Material.Neon, Enum.PartType.Ball)
haze("MoonHalo", mp - V(0, 260, 0), mp + V(0, 260, 0), 520, C(170, 180, 255), 0.55, 1)
local st = workspace:FindFirstChild("StarTown"); local om = st and st:FindFirstChild("Moon", true); if om then om:Destroy() end   -- the small moon older Lower Town builds made
root.Parent = workspace
return "Sky: 9 shooting stars, Upper glow, valley mist, moon"
