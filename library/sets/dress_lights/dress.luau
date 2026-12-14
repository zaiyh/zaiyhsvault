-- Dress lit windows and lamp cubes so they stop reading as "coloured blocks" (zaiyh 2026-12-14, Star Gap V2).
-- Windows (Neon parts named Window / TurretWindow): a cross of mullions, two curtains (colour varies by window), a sill;
--   arched tops (WindowArch) get a centre bar.
-- Lamps (Neon cubes named in LANTERNS): a lantern cage round the glow (cap, roof point, base, four corner posts).
-- Bulbs (Neon cubes named in BULBS): made round.
-- Idempotent (each dressed part gets the attribute Dressed). Run on any set: change ROOT.
local ROOT = workspace.StarTown
local LANTERNS = { BannerLamp = true, LampGlass = true, PathLamp = true, RoofLantern = true, PorchLamp = true, GateLamp = true, GLGlass = true }
local BULBS = { Festoon = true, Bulb = true, TerraceBulb = true }
local V, CF = Vector3.new, CFrame.new
local C = Color3.fromRGB
local frameCol, iron = C(58, 40, 30), C(34, 32, 30)
local CURTAINS = { C(128, 44, 40), C(64, 92, 70), C(150, 112, 60), C(70, 70, 112), C(140, 120, 104) }

local function part(parent, name, size, cf, col, mat)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Color = col; p.Material = mat or Enum.Material.SmoothPlastic
  p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.CastShadow = false
  p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth; p.Parent = parent; return p
end

local function window(p, k)
  local s = p.Size
  local thinX = s.X < s.Z
  local w, h = thinX and s.Z or s.X, s.Y
  local function at(u, v) return p.CFrame * CF(thinX and 0 or u, v, thinX and u or 0) end
  local function sz(width, height, depth) return thinX and V(depth, height, width) or V(width, height, depth) end
  local f = Instance.new("Folder"); f.Name = "Dress"; f.Parent = p.Parent
  local bar = math.max(0.1, w * 0.07)
  part(f, "MullionV", sz(bar, h, 0.36), at(0, 0), frameCol)
  part(f, "MullionH", sz(w, bar, 0.36), at(0, h * 0.14), frameCol)
  local cw = w * 0.22
  local cc = CURTAINS[k % #CURTAINS + 1]
  for _, sgn in { -1, 1 } do part(f, "Curtain", sz(cw, h * 0.9, 0.3), at(sgn * (w / 2 - cw / 2), h * 0.04), cc, Enum.Material.Fabric) end
  part(f, "Sill", sz(w + 0.4, 0.22, 0.6), at(0, -h / 2 - 0.11), C(214, 206, 192))
end

local function archBar(p)
  local s = p.Size   -- a cylinder lying along X: dia = s.Y; its face is the YZ disc, so the bar is vertical in that plane
  local f = p.Parent:FindFirstChild("Dress") or Instance.new("Folder"); f.Name = "Dress"; f.Parent = p.Parent
  part(f, "ArchBar", V(0.36, s.Y * 0.5, math.max(0.1, s.Y * 0.07)), p.CFrame * CF(0, s.Y * 0.25 - 0.02, 0), frameCol)
end

local function lantern(p)
  local s, cf = p.Size, p.CFrame
  local f = Instance.new("Folder"); f.Name = "Dress"; f.Parent = p.Parent
  part(f, "Cap", V(s.X + 0.24, 0.14, s.Z + 0.24), cf * CF(0, s.Y / 2 + 0.07, 0), iron, Enum.Material.Metal)
  local roof = Instance.new("WedgePart")   -- small pitched roof: two wedges back to back
  for _, r in { 0, 180 } do
    local w = roof:Clone(); w.Name = "Roof"; w.Size = V(s.X + 0.2, 0.3, (s.Z + 0.2) / 2); w.Color = iron; w.Material = Enum.Material.Metal
    w.Anchored = true; w.CanCollide = false; w.CanQuery = false; w.CastShadow = false
    w.CFrame = cf * CFrame.Angles(0, math.rad(r), 0) * CF(0, s.Y / 2 + 0.29, (s.Z + 0.2) / 4); w.Parent = f
  end
  part(f, "Base", V(s.X + 0.16, 0.12, s.Z + 0.16), cf * CF(0, -s.Y / 2 - 0.06, 0), iron, Enum.Material.Metal)
  for _, c in { { 1, 1 }, { 1, -1 }, { -1, 1 }, { -1, -1 } } do
    part(f, "Post", V(0.07, s.Y, 0.07), cf * CF(c[1] * (s.X / 2 + 0.02), 0, c[2] * (s.Z / 2 + 0.02)), iron, Enum.Material.Metal)
  end
end

local nW, nL, nB, k, k2 = 0, 0, 0, 0, 0
for _, p in ROOT:GetDescendants() do
  if p:IsA("BasePart") and p.Material == Enum.Material.Neon and not p:GetAttribute("Dressed") then
    if p.Name == "Window" or p.Name == "TurretWindow" then
      k += 1; window(p, k); nW += 1; p:SetAttribute("Dressed", true)
    elseif p.Name == "WindowArch" then
      archBar(p); p:SetAttribute("Dressed", true)
    elseif LANTERNS[p.Name] then
      lantern(p); nL += 1; p:SetAttribute("Dressed", true)
    elseif BULBS[p.Name] and p:IsA("Part") then
      p.Shape = Enum.PartType.Ball; nB += 1; p:SetAttribute("Dressed", true)
    end
    k2 += 1; if k2 % 80 == 0 then task.wait() end   -- keep Studio responsive
  end
end
return string.format("windows %d, lanterns %d, bulbs %d", nW, nL, nB)
