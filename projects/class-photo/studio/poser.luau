-- Class Photo poser: puts a copy of a cast master at a place in a pose (same channels as library R6Actions.apply).
-- P: RA/LA = { up, out } deg, RL/LL = hip deg forward, BF lean forward, BT turn left, HU/HT head up / left.
local CAST = game.ServerStorage.CP_Cast
local function pose(r, cf, P)   -- cf = torso centre; the rig faces cf's look direction
  P = P or {}; local rad = math.rad
  local ride = {}   -- hair, face, shoes keep their place on the part they ride
  for _, d in r:GetDescendants() do if d:IsA("BasePart") and d.Parent ~= r then local a = d; while a.Parent ~= r do a = a.Parent end; local c = a:GetAttribute("Leg") and r[a:GetAttribute("Leg")] or r.Head; ride[d] = { c, c.CFrame:ToObjectSpace(d.CFrame) } end end
  r.HumanoidRootPart.CFrame = cf
  local t = cf * CFrame.Angles(-rad(P.BF or 0), rad(P.BT or 0), 0); r.Torso.CFrame = t
  local function j(n, rot) local m = r.Torso[n]; m.Part1.CFrame = t * m.C0 * rot * m.C1:Inverse() end
  local ra, la = P.RA or { 0, 0 }, P.LA or { 0, 0 }
  j("Right Shoulder", CFrame.Angles(0, 0, rad(ra[1])) * CFrame.Angles(-rad(ra[2]), 0, 0)); j("Left Shoulder", CFrame.Angles(0, 0, -rad(la[1])) * CFrame.Angles(-rad(la[2]), 0, 0))
  j("Right Hip", CFrame.Angles(0, 0, rad((P.RL or 0) + (P.BF or 0)))); j("Left Hip", CFrame.Angles(0, 0, -rad((P.LL or 0) + (P.BF or 0))))
  j("Neck", CFrame.Angles(-rad(P.HU or 0), 0, rad(P.HT or 0)))
  for d, q in ride do d.CFrame = q[1].CFrame * q[2] end
end
-- stand: feet on height z; sit: on a seat top at height z. Layout axes; face = compass degrees (0 north, 90 east).
local function put(parent, who, name, ox, x, y, z, face, P, sit)
  local r = CAST[who]:Clone(); r.Name = name; local k = r:GetScale()
  if sit then P = table.clone(P or {}); P.RL, P.LL = (P.RL or 0) + 90, (P.LL or 0) + 90 end
  pose(r, CFrame.new(ox + x, z + (sit and 1.42 or 3.02) * k, -y) * CFrame.Angles(0, -math.rad(face), 0), P); r.Parent = parent; return r
end
