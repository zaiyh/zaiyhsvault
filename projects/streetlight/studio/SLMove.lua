-- Streetlight living-world mover: everything in workspace.Wickham tagged by the set scripts moves as a pure function of
-- time, so the recorder gets the same motion for the same frame every take (no Heartbeat, no physics).
--   Sway  (part)  hangs from its top edge and swings a few degrees: washing, signs, yarn, nets, tails, bunting, reeds
--   Spin  (model) turns about its "Axle" part: the mill wheel
--   Drift (part or model) wanders in a small loop and bobs: ducks, fireflies
-- usage: local Move = require(game.ServerStorage.SLMove:Clone()); Move.at(t)   -- t in seconds; Move.rest() puts all back
local M = {}
local rad, sin, cos = math.rad, math.sin, math.cos
local list
local function hash(s) local h = 0; for i = 1, #s do h = (h * 31 + s:byte(i)) % 1000003 end; return h / 1000003 end
local function collect()
  list = { sway = {}, spin = {}, drift = {} }
  local W = workspace:FindFirstChild("Wickham"); if not W then return end
  for _, d in W:GetDescendants() do
    if d:GetAttribute("Sway") and d:IsA("BasePart") then
      local r = d:GetAttribute("Rest"); if not r then r = d.CFrame; d:SetAttribute("Rest", r) end
      table.insert(list.sway, { p = d, rest = r, k = d:GetAttribute("Sway"), ph = hash(d:GetFullName() .. tostring(r.Position)) * 6.283 })
    elseif d:GetAttribute("Spin") and d:IsA("Model") and d:FindFirstChild("Axle") then
      local r = d:GetAttribute("Rest"); if not r then r = d:GetPivot(); d:SetAttribute("Rest", r) end
      local ax = d.Axle
      table.insert(list.spin, { m = d, rest = r, axis = r:ToObjectSpace(ax.CFrame), k = d:GetAttribute("Spin") })
    elseif d:GetAttribute("Drift") and (d:IsA("Model") or d:IsA("BasePart")) then
      local r = d:GetAttribute("Rest"); if not r then r = d:IsA("Model") and d:GetPivot() or d.CFrame; d:SetAttribute("Rest", r) end
      table.insert(list.drift, { o = d, rest = r, small = d:IsA("BasePart"), ph = hash(tostring(r.Position)) * 6.283 })
    end
  end
end
function M.at(t)
  if not list then collect() end
  for _, s in list.sway do
    local a = rad(2.2 + (s.k % 3) * 0.8) * sin(t * (1.1 + (s.k % 4) * 0.17) + s.ph) + rad(0.8) * sin(t * 2.7 + s.ph * 1.7)
    local top = CFrame.new(0, s.p.Size.Y / 2, 0)                       -- the edge it hangs from
    s.p.CFrame = s.rest * top * CFrame.Angles(a, 0, a * 0.4) * top:Inverse()
  end
  for _, s in list.spin do
    -- the axle is a cylinder: its long axis is its local X
    s.m:PivotTo(s.rest * s.axis * CFrame.Angles(t * 0.5 * s.k, 0, 0) * s.axis:Inverse())
  end
  for _, s in list.drift do
    local cf
    if s.small then cf = s.rest + Vector3.new(sin(t * 0.5 + s.ph) * 1.6, sin(t * 0.8 + s.ph * 2) * 0.7, cos(t * 0.4 + s.ph) * 1.6)   -- a firefly
    else cf = (s.rest + Vector3.new(sin(t * 0.25 + s.ph) * 1.2, sin(t * 1.3 + s.ph) * 0.05, cos(t * 0.2 + s.ph) * 0.8)) * CFrame.Angles(0, sin(t * 0.25 + s.ph) * 0.5, 0) end   -- a duck
    if s.o:IsA("Model") then s.o:PivotTo(cf) else s.o.CFrame = cf end
  end
  return #list.sway, #list.spin, #list.drift
end
function M.rest() if not list then collect() end
  for _, s in list.sway do s.p.CFrame = s.rest end
  for _, s in list.spin do s.m:PivotTo(s.rest) end
  for _, s in list.drift do if s.o:IsA("Model") then s.o:PivotTo(s.rest) else s.o.CFrame = s.rest end end
end
return M
