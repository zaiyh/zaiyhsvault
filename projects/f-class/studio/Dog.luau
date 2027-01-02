-- Baron and the pack dogs (ServerStorage.Dogs.<kind>, sent by library/mesh/push_vc.py), placed and posed. Dog.put(kind, parent, CFrame on the ground, size, pose) -> model. They look along -Z like the people.
-- A pose is { part = { nod, turn, tilt } in degrees, lift = studs, pitch = whole body }. Children follow: body > head > jaw, ears; body > front legs > paws; body > hips > back legs, tail > tip.
local SS, CF, A, V, rad = game.ServerStorage, CFrame.new, CFrame.Angles, Vector3.new, math.rad
local D = {}
local UP = { head = "body", jaw = "head", earL = "head", earR = "head", legFL = "body", legFR = "body", pawFL = "legFL", pawFR = "legFR", hips = "body", legBL = "hips", legBR = "hips", pawBL = "legBL", pawBR = "legBR", tail = "hips", tip = "tail" }
local J = { body = V(0, .95, 0), head = V(0, 1.42, .8), jaw = V(0, 1.473, 1.223), earL = V(-.292, 1.958, .965), earR = V(.292, 1.958, .965), legFL = V(-.23, .84, .6), legFR = V(.23, .84, .6), legBL = V(-.23, .84, -.62), legBR = V(.23, .84, -.62), tail = V(0, 1.13, -.9), pawFL = V(-.23, .42, .605), pawBL = V(-.23, .33, -.8), pawFR = V(.23, .42, .605), pawBR = V(.23, .33, -.8), hips = V(0, .98, -.02), tip = V(0, 1.31, -1.3) }
-- nod > 0 = nose down / leg back, here measured on the model itself, which looks along +Z
D.POSE = {
	stand = {},
	look = { head = { -14, 0, 9 }, tail = { 20, 14, 0 }, jaw = { 6, 0, 0 } },
	sit = { pitch = -34, lift = -.30, head = { 30, 0, 8 }, legFL = { 34, 0, 0 }, legFR = { 34, 0, 0 }, hips = { -8, 0, 0 }, legBL = { -48, 0, -8 }, legBR = { -48, 0, 8 }, pawBL = { 62, 0, 0 }, pawBR = { 62, 0, 0 }, tail = { -30, 20, 0 } },
	howl = { pitch = -34, lift = -.30, head = { -34, 0, 0 }, jaw = { 16, 0, 0 }, earL = { -26, 0, 0 }, earR = { -30, 0, 0 }, legFL = { 34, 0, 0 }, legFR = { 34, 0, 0 }, hips = { -8, 0, 0 }, legBL = { -48, 0, -8 }, legBR = { -48, 0, 8 }, pawBL = { 62, 0, 0 }, pawBR = { 62, 0, 0 } },
	run = { pitch = 4, lift = .12, head = { -6, 0, 0 }, jaw = { 14, 0, 0 }, earL = { -48, 0, -20 }, earR = { 24, 0, 0 }, legFL = { -58, 0, 0 }, legFR = { -42, 0, 0 }, pawFL = { -10, 0, 0 }, pawFR = { 20, 0, 0 }, legBL = { 50, 0, 0 }, legBR = { 38, 0, 0 }, tail = { 16, 0, 0 } },
	gather = { pitch = -3, lift = .05, head = { 4, 0, 0 }, jaw = { 10, 0, 0 }, earL = { -20, 0, 0 }, legFL = { 34, 0, 0 }, legFR = { 20, 0, 0 }, pawFL = { 48, 0, 0 }, pawFR = { 58, 0, 0 }, legBL = { -40, 0, 0 }, legBR = { -28, 0, 0 }, tail = { -18, 0, 0 } },
	leap = { pitch = -22, lift = .7, head = { 6, 0, 0 }, jaw = { 18, 0, 0 }, earL = { -70, 0, -30 }, earR = { 30, 0, 0 }, legFL = { -66, 0, 0 }, legFR = { -54, 0, 0 }, legBL = { 58, 0, 0 }, legBR = { 48, 0, 0 }, tail = { 30, 0, 0 } },
}
function D.pose(m, cf, k, pose)
	local q = type(pose) == "string" and D.POSE[pose] or pose or {} local at = {} local function w(p) if not at[p] then local r = q[p] or { 0, 0, 0 } local turn = A(rad(r[1] + (p == "body" and q.pitch or 0)), rad(r[2]), rad(r[3])) at[p] = UP[p] and w(UP[p]) * CF((J[p] - J[UP[p]]) * k) * turn or cf * A(0, math.pi, 0) * CF((J.body + V(0, q.lift or 0, 0)) * k) * turn end return at[p] end
	for _, p in m:GetChildren() do if p:IsA("BasePart") then local j = p.Name:match("^(%a+)_") p.CFrame = w(j) * CF((p:GetAttribute("Home") - J[j]) * k) end end m:SetAttribute("K", k) return w
end
function D.put(kind, parent, cf, k, pose) local src = SS.Dogs[kind] local m = Instance.new("Model") m.Name = "Dog_" .. kind for _, p in src:GetChildren() do if p:IsA("BasePart") then local c = p:Clone() c:SetAttribute("Home", p.Position) c.Size = p.Size * k c.Anchored = true c.CanCollide = false c.Parent = m end end m.Parent = parent local w = D.pose(m, cf, k, pose) return m, w end
return D
