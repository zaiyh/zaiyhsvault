-- Builds painted MeshParts from data pushed by library/mesh/push.py (made with scripts/blender/props/to_studio.py).
-- local PM = require(game.ServerStorage.PaintedMesh); PM.build(game.ServerStorage.MeshData.suit, parent) -> { head = {MeshPart, ...}, ... }
-- Each part sits where it sat in Blender (Position = attribute "Mid"). Meshes live only while Studio is open: call build again after reopening.
local M, AS, V = {}, game:GetService("AssetService"), Vector3.new
local D = {} for i = 1, 64 do D[string.byte("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", i)] = i - 1 end
local function bytes(n)
	local t = n:GetChildren() table.sort(t, function(a, b) return a.Name < b.Name end) for i, c in t do t[i] = c.Value end
	local s = table.concat(t):gsub("=", "A") local q = #s // 4 local b = buffer.create(q * 3 + 4)
	for i = 0, q - 1 do local a, x, c, d = string.byte(s, i * 4 + 1, i * 4 + 4) local v = D[a] * 262144 + D[x] * 4096 + D[c] * 64 + D[d]
		buffer.writeu8(b, i * 3, v // 65536) buffer.writeu8(b, i * 3 + 1, (v // 256) % 256) buffer.writeu8(b, i * 3 + 2, v % 256) end
	return b
end
function M.mesh(n)
	local b, vn, fn, lo, k, mid = bytes(n), n:GetAttribute("vn"), n:GetAttribute("fn"), n:GetAttribute("lo"), n:GetAttribute("k"), n:GetAttribute("mid")
	local em = AS:CreateEditableMesh() local vi, ni, ci, o = table.create(vn), table.create(vn), table.create(vn), 0 local r16, i8, u8 = buffer.readu16, buffer.readi8, buffer.readu8
	for i = 1, vn do
		vi[i] = em:AddVertex(lo + V(r16(b, o), r16(b, o + 2), r16(b, o + 4)) * k - mid) ni[i] = em:AddNormal(V(i8(b, o + 6), i8(b, o + 7), i8(b, o + 8)) / 127)
		ci[i] = em:AddColor(Color3.fromRGB(u8(b, o + 9), u8(b, o + 10), u8(b, o + 11)), 1) o += 12
	end
	for _ = 1, fn do local x, y, z = r16(b, o) + 1, r16(b, o + 2) + 1, r16(b, o + 4) + 1 o += 6
		local f = em:AddTriangle(vi[x], vi[y], vi[z]) em:SetFaceNormals(f, { ni[x], ni[y], ni[z] }) em:SetFaceColors(f, { ci[x], ci[y], ci[z] }) end
	local p = AS:CreateMeshPartAsync(Content.fromObject(em), { CollisionFidelity = Enum.CollisionFidelity.Box })
	p.Name = n.Name p.Color = Color3.new(1, 1, 1) p.Material = Enum.Material.SmoothPlastic p.CanCollide = false p.Massless = true p:SetAttribute("Mid", mid) p.CFrame = CFrame.new(mid) return p
end
-- Built once per Studio session, then copied: an EditableMesh is never freed, and building the 62-mesh monster for every scene took Studio to 17 GB (2026-12-29).
-- The originals wait in ServerStorage.MeshCache. New data pushed under the same name is a new instance, so its copy is rebuilt.
local function master(data)
	local SS = game.ServerStorage local C = SS:FindFirstChild("MeshCache") or Instance.new("Folder") C.Name = "MeshCache" C.Parent = SS
	local m = C:FindFirstChild(data.Name) if m and m:FindFirstChild("Of") and m.Of.Value == data then return m end if m then m:Destroy() end
	m = Instance.new("Folder") m.Name = data.Name
	for _, o in data:GetChildren() do local f = Instance.new("Folder") f.Name = o.Name f.Parent = m for i, n in o:GetChildren() do local p = M.mesh(n) p.Name = o.Name .. "_" .. n.Name p.Anchored = true p:SetAttribute("I", i) p.Parent = f end end
	local of = Instance.new("ObjectValue") of.Name = "Of" of.Value = data of.Parent = m m.Parent = C return m
end
function M.build(data, parent)
	local R = {} for _, f in master(data):GetChildren() do if f:IsA("Folder") then local l = f:GetChildren() table.sort(l, function(a, b) return a:GetAttribute("I") < b:GetAttribute("I") end)
		R[f.Name] = {} for _, q in l do local p = q:Clone() p:SetAttribute("I", nil) p.Parent = parent table.insert(R[f.Name], p) end end end return R
end
return M
