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
return M
