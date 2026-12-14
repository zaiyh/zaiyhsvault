-- The fallen star (Star Gap's story prop), rebuilt 2026-12-14 after zaiyh: "on some of the main story props you just gave
-- coloured blocks". Was a 0.42 neon ball + five neon sticks + a neon halo: up close it burnt to a white blob.
-- Now: a five-point star whose points are each split into a light and a dark half (the classic bevelled-star look), a gold
-- centre, deep gold Neon that glows without clipping to white, a faint halo, fewer glitter sparks.
-- Rebuilds every model named in NAMES under workspace.ShotProps, keeping its Core part (PointLight + Glitter) and pivot.
-- Tip radius R = 0.5 studs at scale 1 (old star ~0.35).
local NAMES = { "Star", "Star2" }
local R, R0, T = 0.5, 0.2, 0.16           -- tip radius, inner (valley) radius, thickness at the centre
local V, rad = Vector3.new, math.rad
local C = Color3.fromRGB
local deep, mid, pale = C(214, 150, 36), C(236, 182, 64), C(250, 222, 140)

local function wedge(parent, size, cf, color)
  local w = Instance.new("WedgePart"); w.Name = "Facet"; w.Size = size; w.CFrame = cf; w.Anchored = true
  w.CanCollide = false; w.CanQuery = false; w.CastShadow = false; w.Material = Enum.Material.Neon; w.Color = color
  w.Parent = parent; return w
end

local function build(m)
  local core = m:FindFirstChild("Core")
  local piv = m:GetPivot(); local sc = m:GetScale(); m:ScaleTo(1)
  for _, c in m:GetChildren() do if c ~= core then c:Destroy() end end
  local o = core.CFrame   -- star lies in the core's XY plane, facing -Z (Roblox front)
  core.Size = V(0.22, 0.22, 0.22); core.Shape = Enum.PartType.Ball; core.Color = pale; core.Material = Enum.Material.Neon
  core.Transparency = 0
  local pl = core:FindFirstChildOfClass("PointLight"); if pl then pl.Color = C(255, 200, 110); pl.Range = 12 end
  local gl = core:FindFirstChild("Glitter"); if gl then gl.Rate = 8; gl.LightEmission = 0.6 end
  for k = 0, 4 do
    local a = rad(k * 72)
    local dir = o:VectorToWorldSpace(V(-math.sin(a), math.cos(a), 0))
    local nrm = o:VectorToWorldSpace(V(0, 0, -1))
    local half = math.sin(rad(36)) * R0                  -- half-width of the point's base on the valley circle
    local L = R - math.cos(rad(36)) * R0                  -- base to tip
    local base = o.Position + dir * (math.cos(rad(36)) * R0)
    for side = -1, 1, 2 do
      local perp = dir:Cross(nrm).Unit * side
      for face = -1, 1, 2 do                             -- front and back halves: each a wedge rising to the ridge
        -- WedgePart: cross-section in local YZ is the right triangle (-h/2,-d/2) (-h/2,+d/2) (+h/2,+d/2); X is thickness.
        -- Here: local Y = along the ray, local Z = across it, so the ridge (z = +d/2) sits on the ray's centre line.
        local Y, Z = dir, -perp
        local X = Y:Cross(Z)
        local cf = CFrame.fromMatrix(base + dir * (L / 2) + perp * (half / 2) + nrm * face * (T / 4), X, Y, Z)
        wedge(m, V(T / 2, L, half), cf, face < 0 and ((side < 0) and mid or deep) or deep)
      end
    end
  end
  local hub = Instance.new("Part"); hub.Name = "Hub"; hub.Shape = Enum.PartType.Cylinder
  hub.Size = V(T * 1.15, R0 * 1.7, R0 * 1.7); hub.CFrame = o * CFrame.Angles(0, rad(90), 0)
  hub.Material = Enum.Material.Neon; hub.Color = mid; hub.Anchored = true; hub.CanCollide = false; hub.CanQuery = false; hub.CastShadow = false
  hub.Parent = m
  local halo = Instance.new("Part"); halo.Name = "Halo"; halo.Shape = Enum.PartType.Ball; halo.Size = V(1.1, 1.1, 1.1)
  halo.CFrame = o; halo.Material = Enum.Material.Neon; halo.Color = C(255, 190, 90); halo.Transparency = 0.94
  halo.Anchored = true; halo.CanCollide = false; halo.CanQuery = false; halo.CastShadow = false; halo.Parent = m
  m.PrimaryPart = core; m:ScaleTo(sc); m:PivotTo(piv)
  return #m:GetChildren()
end

local out = {}
for _, n in NAMES do
  local m = workspace.ShotProps:FindFirstChild(n)
  if m then out[#out + 1] = n .. " " .. build(m) .. " parts" end
end
return table.concat(out, ", ")
