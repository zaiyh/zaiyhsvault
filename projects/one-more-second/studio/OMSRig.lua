-- One More Second: small rig drivers shared by the shots (pushed to ServerStorage.OMSRig with push_module.py).
-- gauntlet(g, rootCF, t): place the whole gauntlet at rootCF (the wrist; -Y is down the hand, +Z is the palm side)
--   and curl it: t 0 = fanned open, 1 = wrapped on a sleeve. Fingers close one after another, the thumb last.
-- lockers(school, "blue" | "green"): the one-property repaint of s16/s17.
-- door(model, deg): swing a hinged Model (pivot = hinge) to deg from its stored "Closed" pivot.
local R = {}
local rad = math.rad

local function chain(model, F, ang)
  local L = model:GetAttribute("L")
  for k = 1, 3 do
    local a = ({ ang.X, ang.Y, ang.Z })[k]; local len = ({ L.X, L.Y, L.Z })[k]
    F = F * CFrame.Angles(-rad(a), 0, 0)
    local seg = model:FindFirstChild("Seg" .. k)
    if seg then seg.CFrame = F * CFrame.new(0, -len / 2, 0) end
    local kn = model:FindFirstChild("Knuckle" .. k); if kn then kn.CFrame = F * CFrame.Angles(0, 0, rad(90)) end
    F = F * CFrame.new(0, -len, 0)
  end
end

function R.gauntlet(g, rootCF, t)
  for _, p in g:GetChildren() do
    local rel = p:IsA("BasePart") and p:GetAttribute("Rel")
    if rel then p.CFrame = rootCF * rel end
  end
  for _, f in g:GetChildren() do
    if f:IsA("Model") and f:GetAttribute("Order") then
      local n = f:GetAttribute("Order")                    -- 1..4 fingers (index first), 5 thumb
      local u = math.clamp(t * 1.8 - (n - 1) * 0.2, 0, 1)  -- one after another; all shut at t = 1
      u = u * u * (3 - 2 * u)
      local k0, k1 = f:GetAttribute("KnuckleOpen"), f:GetAttribute("Knuckle")
      local a0, a1 = f:GetAttribute("A0"), f:GetAttribute("A1")
      chain(f, rootCF * k0:Lerp(k1, u), a0:Lerp(a1, u))
    end
  end
end

local PAINT = { blue = Color3.fromRGB(46, 96, 170), green = Color3.fromRGB(58, 128, 84) }
local SHADE = { Slab = 0, Body = 0.25, Side = 0.25, BackPanel = 0.4, Seam = 0.6 }
function R.lockers(school, name)
  local col = PAINT[name]
  for _, d in school:GetDescendants() do
    if d:IsA("Model") and d:GetAttribute("Paint") then
      d:SetAttribute("Paint", name)
      for _, p in d:GetDescendants() do
        local sh = p:IsA("BasePart") and SHADE[p.Name]   -- painted sheet metal only: vents, plate, rivets, handle, scratches stay
        if sh then p.Color = col:Lerp(Color3.new(0, 0, 0), sh) end
      end
    end
  end
end

function R.door(m, deg)
  local c = m:GetAttribute("Closed"); if not c then c = m:GetPivot(); m:SetAttribute("Closed", c) end
  m:PivotTo(c * CFrame.Angles(0, rad(deg), 0))
end

return R
