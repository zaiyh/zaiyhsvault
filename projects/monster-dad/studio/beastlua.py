import json; r=json.load(open('projects/monster-dad/studio/monster_rig.json'))
rows=",\n".join('\t{"%s", %s, Vector3.new(%.3f, %.3f, %.3f)}'%(k,'"%s"'%p if p else "nil",-v[0],v[2]+14.2,v[1]) for k,(p,v) in r.items())
open('projects/monster-dad/studio/Beast.luau','w',encoding='utf8').write('''-- The real monster in Studio. local B = require(...).build(parent, scale)  B:pose{ head = CFrame.Angles(..), jaw = .. }  B:face("scary" | "soft")  B:place(cframe of the ground between its feet)
-- Meshes come from ServerStorage.MeshData.monster (library/mesh/push.py). Joint list written by studio/beastlua.py from monster_rig.json: name, parent, pivot in monster units above the ground.
local RIG = {\n'''+rows+'''\n}
local M = {} M.__index = M
M.SCARY = { head = CFrame.new(), jaw = CFrame.new(), browL = CFrame.new(), browR = CFrame.new() }
M.SOFT = { jaw = CFrame.Angles(.3, 0, 0), browL = CFrame.new(-.04, .13, 0) * CFrame.Angles(0, 0, .55), browR = CFrame.new(.04, .13, 0) * CFrame.Angles(0, 0, -.55), head = CFrame.Angles(-.26, 0, .17) }      -- the head tilt is half of it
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
''')
