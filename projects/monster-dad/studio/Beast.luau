-- The real monster in Studio. local B = require(...).build(parent, scale)  B:pose{ head = CFrame.Angles(..), jaw = .. }  B:face("scary" | "soft")  B:place(cframe of the ground between its feet)
-- Meshes come from ServerStorage.MeshData.monster (library/mesh/push.py). Joint list written by studio/beastlua.py from monster_rig.json: name, parent, pivot in monster units above the ground.
local RIG = {
	{"torso", nil, Vector3.new(0.000, 6.000, 1.100)},
	{"head", "torso", Vector3.new(0.000, 13.300, 1.000)},
	{"jaw", "head", Vector3.new(0.000, 13.700, 0.150)},
	{"browL", "head", Vector3.new(-0.550, 15.000, -0.900)},
	{"browR", "head", Vector3.new(0.550, 15.000, -0.900)},
	{"uarmL", "torso", Vector3.new(-3.000, 11.700, 1.100)},
	{"uarmR", "torso", Vector3.new(3.000, 11.700, 1.100)},
	{"farmL", "uarmL", Vector3.new(-3.750, 8.300, 1.450)},
	{"farmR", "uarmR", Vector3.new(3.750, 8.300, 1.450)},
	{"handL", "farmL", Vector3.new(-4.100, 5.300, 0.150)},
	{"handR", "farmR", Vector3.new(4.100, 5.300, 0.150)},
	{"thighL", "torso", Vector3.new(-1.300, 5.900, 1.100)},
	{"thighR", "torso", Vector3.new(1.300, 5.900, 1.100)},
	{"shinL", "thighL", Vector3.new(-1.700, 3.300, 0.350)},
	{"shinR", "thighR", Vector3.new(1.700, 3.300, 0.350)},
	{"footL", "shinL", Vector3.new(-1.750, 1.000, 1.150)},
	{"footR", "shinR", Vector3.new(1.750, 1.000, 1.150)},
	{"f1aL", "handL", Vector3.new(-4.200, 3.850, -0.720)},
	{"f1aR", "handR", Vector3.new(4.200, 3.850, -0.720)},
	{"f1bL", "f1aL", Vector3.new(-4.320, 2.750, -0.980)},
	{"f1bR", "f1aR", Vector3.new(4.320, 2.750, -0.980)},
	{"f2aL", "handL", Vector3.new(-4.250, 3.750, 0.000)},
	{"f2aR", "handR", Vector3.new(4.250, 3.750, 0.000)},
	{"f2bL", "f2aL", Vector3.new(-4.420, 2.550, 0.000)},
	{"f2bR", "f2aR", Vector3.new(4.420, 2.550, 0.000)},
	{"f3aL", "handL", Vector3.new(-4.200, 3.850, 0.700)},
	{"f3aR", "handR", Vector3.new(4.200, 3.850, 0.700)},
	{"f3bL", "f3aL", Vector3.new(-4.320, 2.800, 0.950)},
	{"f3bR", "f3aR", Vector3.new(4.320, 2.800, 0.950)},
	{"thaL", "handL", Vector3.new(-4.000, 4.700, -0.850)},
	{"thaR", "handR", Vector3.new(4.000, 4.700, -0.850)},
	{"thbL", "thaL", Vector3.new(-3.720, 4.000, -1.600)},
	{"thbR", "thaR", Vector3.new(3.720, 4.000, -1.600)},
	{"eyeL", "head", Vector3.new(-0.540, 14.490, -1.190)},
	{"eyeR", "head", Vector3.new(0.540, 14.490, -1.190)},
	{"softL", "head", Vector3.new(-0.540, 14.490, -1.190)},
	{"softR", "head", Vector3.new(0.540, 14.490, -1.190)}
}
local M = {} M.__index = M
M.SCARY = { head = CFrame.new(), jaw = CFrame.new(), browL = CFrame.new(), browR = CFrame.new() }
M.SOFT = { jaw = CFrame.Angles(.3, 0, 0), browL = CFrame.new(-.04, .13, 0) * CFrame.Angles(0, 0, .55), browR = CFrame.new(.04, .13, 0) * CFrame.Angles(0, 0, -.55), head = CFrame.Angles(-.26, 0, .17) }      -- the head tilt is half of it
-- sitting like a big child: legs out, hands by the knees. Hips drop 5 units, so place it 5 * scale lower: B:pose(M.SIT) B:place(ground * CFrame.new(0, -5 * S, 0), CFrame.Angles(math.rad(-8), 0, 0))
local function q(s, f, o) return CFrame.Angles(math.rad(f), 0, 0) * CFrame.Angles(0, 0, math.rad(s * o)) end
M.SIT = { thighL = q(-1, 88, 16), thighR = q(1, 88, 16), shinL = q(-1, -70, 0), shinR = q(1, -70, 0), footL = q(-1, -8, 0), footR = q(1, -8, 0), uarmL = q(-1, 34, 8), uarmR = q(1, 34, 8), farmL = q(-1, 34, -10), farmR = q(1, 34, -10) }
function M.build(parent, S)
	local PM = require(game.ServerStorage.PaintedMesh:Clone()) local self = setmetatable({ S = S, J = {}, rest = {}, A = {}, meshes = {} }, M)
	local m = Instance.new("Model") m.Name = "Monster" m.Parent = parent self.model = m local parts = PM.build(game.ServerStorage.MeshData.monster, m) local piv = {}
	for _, r in RIG do piv[r[1]] = r[3] local a = Instance.new("Part") a.Name = "J_" .. r[1] a.Size = Vector3.one * .2 a.Transparency = 1 a.CanCollide = false a.CastShadow = false a.CFrame = CFrame.new(r[3] * S) a.Anchored = r[1] == "torso" a.Parent = m self.A[r[1]] = a end
	for _, r in RIG do
		if r[2] then local j = Instance.new("Motor6D") j.Part0 = self.A[r[2]] j.Part1 = self.A[r[1]] j.C0 = CFrame.new((r[3] - piv[r[2]]) * S) j.Parent = self.A[r[1]] self.J[r[1]] = j self.rest[r[1]] = j.C0 end
		for _, p in parts[r[1]] do p.Size *= S * (r[1]:find("^soft") and 1.28 or 1) p.CFrame = CFrame.new((p:GetAttribute("Mid") + Vector3.new(0, 14.2, 0)) * S) local k = p.Name:match("_(%a+)") p.Material = p.Name:find("^eye") and Enum.Material.Neon or k == "hide" and Enum.Material.Slate or k == "bone" and Enum.Material.Plaster or Enum.Material.SmoothPlastic if k == "hide" then p.Color = Color3.fromRGB(240, 226, 212) end
			local w = Instance.new("WeldConstraint") w.Part0 = self.A[r[1]] w.Part1 = p w.Parent = p p.Anchored = false self.meshes[r[1]] = parts[r[1]] end
	end
	self.base = self.A.torso.CFrame m.PrimaryPart = self.A.torso self:face("scary") return self
end
function M:pose(t) for k, c in t do local p = c.Position self.J[k].C0 = self.rest[k] * CFrame.new(p * self.S) * c.Rotation end end
function M:face(kind) self:pose(kind == "soft" and M.SOFT or M.SCARY) for _, s in { "L", "R" } do for _, p in self.meshes["eye" .. s] do p.Transparency = kind == "soft" and 1 or 0 end for _, p in self.meshes["soft" .. s] do p.Transparency = kind == "soft" and 0 or 1 end end end
function M:place(cf, lean) self.A.torso.CFrame = cf * self.base * (lean or CFrame.new()) end
-- ARMS THAT REACH. palm(side, point, fingers, normal, hint): the middle of the palm lands on a world point, fingers and palm facing the two directions; the elbow bends toward hint. at = "tip" puts the middle fingertip there instead. Returns how far short it is (studs)
local function basis(x, y) return CFrame.fromMatrix(Vector3.zero, x, y, x:Cross(y)) end
function M:palm(s, p, fingers, normal, hint, at) local k, S = s == "R" and 1 or -1, self.S local f = fingers.Unit local n = (normal - f * normal:Dot(f)).Unit local H = basis(n * -k, -f)
	local off = at == "tip" and Vector3.new(.3 * k, -4.5, -.15) or Vector3.new(-.5 * k, -1.35, -.1) local w = p - H * (off * S) local T = self.A.torso.CFrame
	local ru, rf, rh = self.rest["uarm" .. s], self.rest["farm" .. s], self.rest["hand" .. s] local a = T * ru.Position local L1, L2 = rf.Position.Magnitude, rh.Position.Magnitude local d = w - a local D = math.clamp(d.Magnitude, math.abs(L1 - L2) + .05, L1 + L2 - .02) local u = d.Unit
	local q = (L1 * L1 - L2 * L2 + D * D) / (2 * D) local h = math.sqrt(math.max(0, L1 * L1 - q * q)) local e = hint or (T.RightVector * k - Vector3.yAxis * .6 - T.LookVector * .3) e = (e - u * e:Dot(u)).Unit local el = a + u * q + e * h local wr = a + u * D
	local function aim(rest, from, to, side) local y0 = rest.Unit local x0 = (Vector3.zAxis - y0 * Vector3.zAxis:Dot(y0)).Unit local y1 = (to - from).Unit local x1 = side - y1 * side:Dot(y1) x1 = (x1.Magnitude < .05 and T.LookVector * -1 or x1).Unit return basis(x1, y1) * basis(x0, y0):Inverse() end
	local side = (el - a):Cross(wr - el) side = side.Magnitude < .05 and T.LookVector * -1 or side.Unit if side:Dot(T.LookVector) > 0 then side = -side end
	local U, Fo = aim(rf.Position, a, el, -T.LookVector), aim(rh.Position, el, wr, -H.LookVector) local TR = T.Rotation
	self.J["uarm" .. s].C0 = CFrame.new(ru.Position) * TR:Inverse() * U self.J["farm" .. s].C0 = CFrame.new(rf.Position) * U:Inverse() * Fo self.J["hand" .. s].C0 = CFrame.new(rh.Position) * Fo:Inverse() * H return (w - a).Magnitude - D end
-- curl(side, degrees at the knuckles, at the middle joints, thumb): 0 = flat hand
function M:curl(s, a, b, th) local k = s == "R" and -1 or 1 for i = 1, 3 do self:pose({ ["f" .. i .. "a" .. s] = CFrame.Angles(0, 0, math.rad(k * a)), ["f" .. i .. "b" .. s] = CFrame.Angles(0, 0, math.rad(k * (b or a))) }) end self:pose({ ["tha" .. s] = CFrame.Angles(0, 0, math.rad(k * (th or a) * .7)) }) end
-- the whole body follows the head: head pivot (base of the skull) at cf, body turned as given. Call after face()
function M:headAt(cf, body) body = body.Rotation local r = self.rest.head.Position self.A.torso.CFrame = CFrame.new(cf.Position - body * r) * body self.J.head.C0 = CFrame.new(r) * body:Inverse() * cf.Rotation end
return M
