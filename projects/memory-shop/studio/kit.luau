-- Memory Shop kit: names the six imported Blender props by their parts, gives them their Studio materials, sets a
-- bottom-centre pivot and keeps them in ServerStorage.MS_Kit. Run once right after File > Import (they arrive as "Scene").
local SS, M, C = game:GetService("ServerStorage"), Enum.Material, Color3.fromRGB
local kit = SS:FindFirstChild("MS_Kit"); if not kit then kit = Instance.new("Folder"); kit.Name = "MS_Kit"; kit.Parent = SS end
local MAT = { jarglass = { M.Glass, C(205, 228, 226), 0.72 }, darkwood = { M.Wood, C(105, 72, 48) }, wood = { M.Wood, C(163, 113, 74) }, brass = { M.Metal, C(196, 152, 66) },
  black = { M.SmoothPlastic, C(18, 18, 22) }, paper = { M.SmoothPlastic, C(240, 230, 205) }, darkmetal = { M.Metal, C(42, 42, 48) }, leather = { M.Leather, C(120, 76, 46) }, twine = { M.Fabric, C(186, 160, 116) },
  memamber = { M.Neon, C(255, 176, 74) }, memgold = { M.Neon, C(255, 214, 110) }, mempearl = { M.Neon, C(255, 240, 206) }, memblue = { M.Neon, C(38, 66, 168) } }
local out = {}
for _, m in workspace:GetChildren() do
  if m:IsA("Model") and m.Name:find("^Scene") then
    local has, size = {}, m:GetExtentsSize()
    for _, d in m:GetDescendants() do if d:IsA("MeshPart") then has[d.Name:lower()] = d end end
    local name = has.jarglass and "Jar" or has.darkmetal and "ShopBell" or has.twine and "Tag" or has.memblue and "MarblesFull" or has.memamber and (size.Y < 0.45 and "MarblesFew" or "MarblesSome")
    if name then
      for n, d in has do
        local t = MAT[n]; assert(t, "no material for " .. n)
        d.Material = t[1]; d.Color = t[2]; d.Transparency = t[3] or 0; d.Anchored = true; d.CanCollide = false; d.CastShadow = t[1] ~= M.Glass and t[1] ~= M.Neon
        d.TextureID = ""; for _, s in d:GetChildren() do if s:IsA("SurfaceAppearance") then s:Destroy() end end
      end
      local cf, sz = m:GetBoundingBox()
      m.PrimaryPart = nil; m.WorldPivot = CFrame.new(cf.Position - Vector3.new(0, sz.Y / 2, 0)) * cf.Rotation
      local old = kit:FindFirstChild(name); if old then old:Destroy() end
      m.Name = name; m.Parent = kit; table.insert(out, name)
    end
  end
end
return "MS_Kit: " .. table.concat(out, ", ")
