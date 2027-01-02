-- Painted meshes that also carry a tiling surface (wood, stone ...) with bump. Meshes from old_town.py sent by push.py, pictures by surf_push.py into ServerStorage.SurfData.
-- require(SS.Surface:Clone()).build(SS.MeshData.town, parent) -> { h_a = {MeshPart, ...} }. Each sits where it sat in Blender (attribute "Mid"). Lives only while Studio is open.
local M, AS, V, SS, ES = {}, game:GetService("AssetService"), Vector3.new, game.ServerStorage, game:GetService("EncodingService")
local function bytes(f) local L = f:GetChildren() table.sort(L, function(a, b) return a.Name < b.Name end) local t = {} for i, c in L do t[i] = c.Value end return ES:Base64Decode(buffer.fromstring(table.concat(t))) end
local function shade(f) local w, b = f:GetAttribute("w"), bytes(f) local px = buffer.create(w * w * 4) for i = 0, w * w - 1 do local r, g, l = buffer.readu8(b, i * 3), buffer.readu8(b, i * 3 + 1), buffer.readu8(b, i * 3 + 2) local m = math.max(r, g, l, 1) local a = 255 - m local d = m - math.min(r, g, l)   -- darkness = alpha, a coloured spot keeps some colour
		if d > 14 then a = math.min(255, a + d * 2) buffer.writeu32(px, i * 4, bit32.bor(r // 2, bit32.lshift(g // 2, 8), bit32.lshift(l // 2, 16), bit32.lshift(a, 24))) else buffer.writeu32(px, i * 4, bit32.lshift(a, 24)) end end
	local im = AS:CreateEditableImage({ Size = Vector2.new(w, w) }) im:WritePixelsBuffer(Vector2.zero, Vector2.new(w, w), px) return im end
local function picture(f) local w, b = f:GetAttribute("w"), bytes(f) local px = buffer.create(w * w * 4) for i = 0, w * w - 1 do buffer.writeu32(px, i * 4, bit32.bor(buffer.readu8(b, i * 3), bit32.lshift(buffer.readu8(b, i * 3 + 1), 8), bit32.lshift(buffer.readu8(b, i * 3 + 2), 16), 0xFF000000)) end
	local im = AS:CreateEditableImage({ Size = Vector2.new(w, w) }) im:WritePixelsBuffer(Vector2.zero, Vector2.new(w, w), px) return im end
local function flat(v) local im = AS:CreateEditableImage({ Size = Vector2.new(8, 8) }) local b = buffer.create(256) for i = 0, 63 do buffer.writeu32(b, i * 4, 0xFF000000 + v * 65793) end im:WritePixelsBuffer(Vector2.zero, Vector2.new(8, 8), b) return im end
local function cache() local C = SS:FindFirstChild("SurfCache") or Instance.new("Folder") C.Name = "SurfCache" C.Parent = SS return C end
function M.look(tag)                                                            -- one SurfaceAppearance per surface, copied onto every part
	local d = SS:FindFirstChild("SurfData") and SS.SurfData:FindFirstChild(tag) if not d then return nil end local C = cache() local s = C:FindFirstChild("sa_" .. tag)
	if s and s:GetAttribute("of") ~= d:GetAttribute("stamp") then s:Destroy() s = nil end
	if not s then s = AS:CreateSurfaceAppearanceAsync({ ColorMap = Content.fromObject(shade(d.c)), NormalMap = Content.fromObject(picture(d.n)), RoughnessMap = Content.fromObject(flat(d:GetAttribute("rough") or 200)) }) s.AlphaMode = Enum.AlphaMode.Overlay s.Name = "sa_" .. tag s:SetAttribute("of", d:GetAttribute("stamp")) s.Parent = C end
	return s:Clone()
end
local function mesh(n)
	local b, vn, fn, lo, k, uk, mid = bytes(n), n:GetAttribute("vn"), n:GetAttribute("fn"), n:GetAttribute("lo"), n:GetAttribute("k"), n:GetAttribute("uk"), n:GetAttribute("mid")
	local em = AS:CreateEditableMesh() local v, ni, ci, ui, o = table.create(vn), table.create(vn), table.create(vn), table.create(vn), 0 local r, i8, u8 = buffer.readu16, buffer.readi8, buffer.readu8
	for i = 1, vn do v[i] = em:AddVertex(lo + V(r(b, o), r(b, o + 2), r(b, o + 4)) * k - mid) ni[i] = em:AddNormal(V(i8(b, o + 6), i8(b, o + 7), i8(b, o + 8)) / 127) ci[i] = em:AddColor(Color3.fromRGB(u8(b, o + 9), u8(b, o + 10), u8(b, o + 11)), 1) ui[i] = em:AddUV(Vector2.new(r(b, o + 12), r(b, o + 14)) * uk) o += 16 end
	for _ = 1, fn do local x, y, z = r(b, o) + 1, r(b, o + 2) + 1, r(b, o + 4) + 1 o += 6 local f = em:AddTriangle(v[x], v[y], v[z]) em:SetFaceNormals(f, { ni[x], ni[y], ni[z] }) em:SetFaceColors(f, { ci[x], ci[y], ci[z] }) em:SetFaceUVs(f, { ui[x], ui[y], ui[z] }) end
	local p = AS:CreateMeshPartAsync(Content.fromObject(em), { CollisionFidelity = Enum.CollisionFidelity.Box }) p.Anchored = true p.CanCollide = false p.Massless = true p.Material = Enum.Material.SmoothPlastic p.Color = Color3.new(1, 1, 1) p:SetAttribute("Mid", mid) p.CFrame = CFrame.new(mid)
	local tag = n.Name:match("^%a+") local s = M.look(tag) if s then s.Parent = p elseif tag == "iron" then p.Material = Enum.Material.Metal elseif tag == "gold" then p.Reflectance = .12 end return p
end
function M.build(data, parent)
	local C = cache() local m = C:FindFirstChild(data.Name) if m and m.Of.Value ~= data then m:Destroy() m = nil end
	if not m then m = Instance.new("Folder") m.Name = data.Name for _, o in data:GetChildren() do local f = Instance.new("Folder") f.Name = o.Name f.Parent = m for _, n in o:GetChildren() do local p = mesh(n) p.Name = o.Name .. "_" .. n.Name p.Parent = f end end local of = Instance.new("ObjectValue") of.Name = "Of" of.Value = data of.Parent = m m.Parent = C end
	local R = {} for _, f in m:GetChildren() do if f:IsA("Folder") then R[f.Name] = {} for _, q in f:GetChildren() do local p = q:Clone() p.Parent = parent table.insert(R[f.Name], p) end end end return R
end
return M
