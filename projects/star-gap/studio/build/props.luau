-- Star Gap shot props -> ServerStorage.SG_Props (models, pivots at their grip / base, all anchored, no collisions).
-- Star: a caught star held in hands (Neon core, soft halo beam, sparkles, warm light). Burst: the wish flash (scale 0..1
-- by the driver, fades out). Net: a rich man's long-handled star net (silver hoop and mesh). Broom: the kid's broom.
-- Pony: the wish pony (white, pink mane), pivot at its feet; Sparkle child for the appearing beat.
local SS = game:GetService("ServerStorage")
local V, CF, C, rad = Vector3.new, CFrame.new, Color3.fromRGB, math.rad
local M = Enum.Material
local old = SS:FindFirstChild("SG_Props"); if old then old:Destroy() end
local F = Instance.new("Folder"); F.Name = "SG_Props"
local function P(parent, name, size, cf, col, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Color = col; p.Material = mat or M.SmoothPlastic
  p.Anchored = true; p.CanCollide = false; p.CastShadow = false; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent; return p
end
local function model(name, pivot) local m = Instance.new("Model"); m.Name = name; m.Parent = F; return m end
local SOFT = "rbxasset://textures/particles/sparkles_main.dds"

-- Star (zaiyh 2026-12-14: story props were "coloured blocks"; the old neon ball + sticks burnt to a white blob up close):
-- five points, each split into a light and a dark half (the bevelled-star look), in deep gold Neon that glows without
-- clipping to white, a gold hub, a faint halo. Same as library/props/star_prop/build.luau. Tip radius 0.5 at scale 1.
local function goldStar(name)
  local star = model(name)
  local R, R0, T = 0.5, 0.2, 0.16
  local deep, mid, pale = C(214, 150, 36), C(236, 182, 64), C(250, 222, 140)
  local core = P(star, "Core", V(0.22, 0.22, 0.22), CF(), pale, M.Neon, Enum.PartType.Ball)
  local nrm = V(0, 0, -1)
  for k = 0, 4 do
    local a = rad(k * 72)
    local dir = V(-math.sin(a), math.cos(a), 0)
    local half, L = math.sin(rad(36)) * R0, R - math.cos(rad(36)) * R0
    local base = dir * (math.cos(rad(36)) * R0)
    for side = -1, 1, 2 do
      local perp = dir:Cross(nrm).Unit * side
      for face = -1, 1, 2 do   -- WedgePart triangle lies in local YZ: Y along the ray, Z across it, ridge on the centre line
        local Y, Z = dir, -perp
        local w = Instance.new("WedgePart"); w.Name = "Facet"; w.Size = V(T / 2, L, half)
        w.CFrame = CFrame.fromMatrix(base + dir * (L / 2) + perp * (half / 2) + nrm * face * (T / 4), Y:Cross(Z), Y, Z)
        w.Color = (face < 0 and side < 0) and mid or deep; w.Material = M.Neon
        w.Anchored = true; w.CanCollide = false; w.CanQuery = false; w.CastShadow = false; w.Parent = star
      end
    end
  end
  P(star, "Hub", V(T * 1.15, R0 * 1.7, R0 * 1.7), CFrame.Angles(0, rad(90), 0), mid, M.Neon, Enum.PartType.Cylinder)
  local halo = P(star, "Halo", V(1.1, 1.1, 1.1), CF(), C(255, 190, 90), M.Neon, Enum.PartType.Ball); halo.Transparency = 0.94
  local pl = Instance.new("PointLight"); pl.Color = C(255, 200, 110); pl.Brightness = 2.5; pl.Range = 12; pl.Shadows = false; pl.Parent = core
  local sp = Instance.new("ParticleEmitter"); sp.Name = "Glitter"; sp.Texture = SOFT; sp.Rate = 8; sp.Lifetime = NumberRange.new(0.5, 0.9)
  sp.Speed = NumberRange.new(0.6, 1.4); sp.SpreadAngle = Vector2.new(180, 180); sp.Size = NumberSequence.new(0.18, 0); sp.LightEmission = 0.6
  sp.Color = ColorSequence.new(C(255, 236, 170)); sp.Parent = core
  star.PrimaryPart = core
  return star
end
goldStar("Star")

-- Burst: the wish flash. Was a neon ball + 8 neon sticks that crossed the lens as white bars (V2 pops A77, A87).
-- Now a camera-facing soft glow + a four-way soft starburst (BillboardGui, so no geometry can pass through the camera);
-- the driver (burst() in v1_shots.lua) sizes it with Flash.Size and fades it with ImageTransparency.
local burst = model("Burst")
local bc = P(burst, "BurstCore", V(0.5, 0.5, 0.5), CF(), C(255, 240, 200), M.Neon, Enum.PartType.Ball); bc.Transparency = 1
local bl = Instance.new("PointLight"); bl.Color = C(255, 226, 160); bl.Brightness = 6; bl.Range = 18; bl.Parent = bc
local fl = Instance.new("BillboardGui"); fl.Name = "Flash"; fl.Size = UDim2.new(4, 0, 4, 0); fl.LightInfluence = 0; fl.Brightness = 1.6
fl.AlwaysOnTop = false; fl.ClipsDescendants = false; fl.Parent = bc
local function img(name, size, rot, col)
  local i = Instance.new("ImageLabel"); i.Name = name; i.Image = SOFT; i.BackgroundTransparency = 1; i.ImageColor3 = col
  i.AnchorPoint = Vector2.new(0.5, 0.5); i.Position = UDim2.fromScale(0.5, 0.5); i.Size = size; i.Rotation = rot; i.Parent = fl
end
img("Glow", UDim2.fromScale(0.7, 0.7), 0, C(255, 214, 130))
for k = 0, 3 do img("Streak", UDim2.fromScale(0.09, 1), k * 45, C(255, 232, 170)) end
burst.PrimaryPart = bc

-- Net: pivot at the grip (lower hand); the handle runs up +Y to a silver hoop with a hanging mesh bag
local net = model("Net")
local grip = P(net, "Handle", V(0.16, 7, 0.16), CF(0, 3, 0), C(110, 80, 50), M.Wood)
P(net, "Ferrule", V(0.22, 0.4, 0.22), CF(0, 6.4, 0), C(200, 200, 210), M.Metal)
local hoopC = CF(0, 7.4, 0)
for k = 0, 15 do
  local a = rad(k * 22.5); local r = 1.1
  P(net, "Hoop", V(0.1, 0.1, 0.45), hoopC * CF(math.cos(a) * r, 0, math.sin(a) * r) * CFrame.Angles(0, -a, 0), C(220, 222, 230), M.Metal)
end
for k = 0, 7 do   -- mesh strands from the hoop to the bottom of the bag, crossed by two rings
  local a = rad(k * 45)
  local top = (hoopC * CF(math.cos(a) * 1.1, 0, math.sin(a) * 1.1)).Position; local bot = (hoopC * CF(0, -1.6, 0)).Position
  P(net, "Mesh", V(0.04, 0.04, (bot - top).Magnitude), CFrame.lookAt((top + bot) / 2, bot), C(236, 236, 244), M.Fabric).Transparency = 0.2
end
for _, s in { { -0.55, 0.75 }, { -1.1, 0.4 } } do
  for k = 0, 11 do local a = rad(k * 30); P(net, "MeshRing", V(0.04, 0.04, 0.22), hoopC * CF(math.cos(a) * s[2], s[1], math.sin(a) * s[2]) * CFrame.Angles(0, -a, 0), C(236, 236, 244), M.Fabric).Transparency = 0.2 end
end
net.WorldPivot = CF(0, 0.6, 0)

-- Broom: pivot at the upper grip
local broom = model("Broom")
P(broom, "Stick", V(0.16, 5, 0.16), CF(0, -1.6, 0), C(150, 110, 70), M.Wood)
P(broom, "Bristles", V(1.1, 1.2, 0.35), CF(0, -4.5, 0), C(186, 156, 96), M.Fabric)
P(broom, "Band", V(1.15, 0.2, 0.4), CF(0, -3.9, 0), C(110, 80, 50), M.Wood)
broom.WorldPivot = CF()

-- Pony: blocky, white with a pink mane and tail, gold hooves; pivot on the ground under its middle, facing -Z
local pony = model("Pony")
local W, PK, GD = C(244, 240, 236), C(250, 150, 196), C(222, 176, 72)
P(pony, "Body", V(1.5, 1.4, 3), CF(0, 2.5, 0), W)
for _, s in { { -0.45, -1.1 }, { 0.45, -1.1 }, { -0.45, 1.1 }, { 0.45, 1.1 } } do
  P(pony, "Leg", V(0.42, 1.8, 0.42), CF(s[1], 0.9, s[2]), W); P(pony, "Hoof", V(0.46, 0.25, 0.46), CF(s[1], 0.12, s[2]), GD, M.Metal)
end
P(pony, "Neck", V(0.8, 1.4, 0.8), CF(0, 3.5, -1.3) * CFrame.Angles(rad(25), 0, 0), W)
P(pony, "Head", V(0.8, 0.85, 1.4), CF(0, 4.2, -2.0), W)
P(pony, "Muzzle", V(0.7, 0.6, 0.5), CF(0, 4.0, -2.7), C(236, 218, 214))
for _, x in { -0.42, 0.42 } do P(pony, "Eye", V(0.06, 0.2, 0.2), CF(x, 4.35, -2.2), C(30, 24, 30)); P(pony, "Ear", V(0.2, 0.4, 0.15), CF(x * 0.7, 4.8, -1.75), W) end
for k = 0, 4 do P(pony, "Mane", V(0.3, 0.6, 0.35), CF(0, 4.6 - k * 0.32, -1.7 + k * 0.32), PK, M.Fabric) end
P(pony, "Tail", V(0.35, 1.5, 0.35), CF(0, 2.4, 1.7) * CFrame.Angles(rad(-25), 0, 0), PK, M.Fabric)
P(pony, "Bow", V(0.5, 0.3, 0.2), CF(0, 2.6, 1.55), C(240, 90, 150))
local spk = P(pony, "Sparkle", V(2, 3, 3), CF(0, 2.5, -0.5), C(0, 0, 0)); spk.Transparency = 1
local se = Instance.new("ParticleEmitter"); se.Texture = SOFT; se.Rate = 0; se.Lifetime = NumberRange.new(0.6, 1.2); se.Speed = NumberRange.new(1, 3)
se.SpreadAngle = Vector2.new(180, 180); se.Size = NumberSequence.new(0.35, 0); se.LightEmission = 1; se.Color = ColorSequence.new(C(255, 220, 240), C(255, 236, 170)); se.Parent = spk
pony.WorldPivot = CF()

F.Parent = SS
local n = 0; for _, d in F:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
return "SG_Props: " .. #F:GetChildren() .. " models, " .. n .. " parts"
