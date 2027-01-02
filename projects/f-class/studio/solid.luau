-- SOLID: hollow pieces of a set (arches, chairs, the lectern) get a collision shape that follows the model. PaintedMesh gives every piece a plain box, so the check for people and lens took the room under an arch for stone (2027-01-02).
-- Run once after a set is built: solid.py. Nothing visible changes. @SET@ = the set, @NAMES@ = name patterns
local AS = game:GetService("AssetService") local w = workspace:FindFirstChild("@SET@") or game.ServerStorage.Worlds:FindFirstChild("@SET@") local done, n, bad = {}, 0, {}
for _, p in w:GetDescendants() do if p:IsA("MeshPart") and not p:GetAttribute("Solid") then for _, k in { @NAMES@ } do if p.Name:match(k) then
	local ok, e = pcall(function() local src = AS:CreateEditableMeshAsync(p.MeshContent) local q = AS:CreateMeshPartAsync(Content.fromObject(src), { CollisionFidelity = Enum.CollisionFidelity.PreciseConvexDecomposition }) local s, cf = p.Size, p.CFrame p:ApplyMesh(q) p.Size = s p.CFrame = cf p:SetAttribute("Solid", true) q:Destroy() end)
	if ok then n += 1 else bad[p.Name] = tostring(e):sub(1, 120) end break end end end end
local r = "" for k, e in bad do r ..= " " .. k .. ": " .. e end return n .. " pieces made solid" .. r
