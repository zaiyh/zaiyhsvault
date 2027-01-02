-- Light meshes with baked colour and bump pictures (scripts/blender/props/bake_kit.py), sent by library/mesh/baked.py into ServerStorage.BakedData.
-- require(SS.Baked:Clone()).get("th_skull") -> a fresh MeshPart with its SurfaceAppearance; where it sat in Blender = attribute "Mid". Built once per Studio session (ServerStorage.BakedCache), lives only while Studio is open.
local M, AS, V, SS = {}, game:GetService("AssetService"), Vector3.new, game.ServerStorage
local function bytes(f) local L = f:GetChildren() table.sort(L, function(a, b) return a.Name < b.Name end) local t = {} for i, c in L do t[i] = c.Value end return game:GetService("EncodingService"):Base64Decode(buffer.fromstring(table.concat(t))) end
local function picture(f) local w, b = f:GetAttribute("w"), bytes(f) local px = buffer.create(w * w * 4) for i = 0, w * w - 1 do buffer.writeu32(px, i * 4, bit32.bor(buffer.readu8(b, i * 3), bit32.lshift(buffer.readu8(b, i * 3 + 1), 8), bit32.lshift(buffer.readu8(b, i * 3 + 2), 16), 0xFF000000)) end
	local im = AS:CreateEditableImage({ Size = Vector2.new(w, w) }) im:WritePixelsBuffer(Vector2.zero, Vector2.new(w, w), px) return im end
local function flat(v) local im = AS:CreateEditableImage({ Size = Vector2.new(8, 8) }) local b = buffer.create(256) for i = 0, 63 do buffer.writeu32(b, i * 4, 0xFF000000 + v * 65793) end im:WritePixelsBuffer(Vector2.zero, Vector2.new(8, 8), b) return im end
local function make(d)
	local b, vn, fn, mid = bytes(d.mesh), d:GetAttribute("vn"), d:GetAttribute("fn"), d:GetAttribute("mid") local em, v, n, u, o = AS:CreateEditableMesh(), {}, {}, {}, 0 local r = buffer.readf32
	for i = 1, vn do v[i] = em:AddVertex(V(r(b, o), r(b, o + 4), r(b, o + 8)) - mid) n[i] = em:AddNormal(V(r(b, o + 12), r(b, o + 16), r(b, o + 20))) u[i] = em:AddUV(Vector2.new(r(b, o + 24), r(b, o + 28))) o += 32 end
	for _ = 1, fn do local x, y, z = buffer.readu16(b, o) + 1, buffer.readu16(b, o + 2) + 1, buffer.readu16(b, o + 4) + 1 o += 6 local f = em:AddTriangle(v[x], v[y], v[z]) em:SetFaceNormals(f, { n[x], n[y], n[z] }) em:SetFaceUVs(f, { u[x], u[y], u[z] }) end
	local p = AS:CreateMeshPartAsync(Content.fromObject(em), { CollisionFidelity = Enum.CollisionFidelity.Box }) p.Anchored = true p.CanCollide = false p.Material = Enum.Material.SmoothPlastic p.Color = Color3.new(1, 1, 1) p:SetAttribute("Mid", mid)
	local sa = AS:CreateSurfaceAppearanceAsync({ ColorMap = Content.fromObject(picture(d.c)), NormalMap = Content.fromObject(picture(d.n)), RoughnessMap = Content.fromObject(flat(d:GetAttribute("rough") or 110)) }) sa.Parent = p return p
end
function M.get(name) local d = SS.BakedData[name] local C = SS:FindFirstChild("BakedCache") or Instance.new("Folder", SS) C.Name = "BakedCache" local p = C:FindFirstChild(name) if p and p:GetAttribute("of") ~= d:GetAttribute("stamp") then p:Destroy() p = nil end if not p then p = make(d) p.Name = name p:SetAttribute("of", d:GetAttribute("stamp")) p.Parent = C end return p:Clone() end
return M
