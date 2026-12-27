-- Candles cast, hair test (2026-12-27; copied from Class Photo cast.luau): real catalog hair, faces and clothes on the approved slim R6 body (store model 121668746979782,
-- inserted as ServerStorage.CA_BodySource; its clean version, without the notebook). Same recipe as Eyes Down's cast.luau.
-- The boy with four catalog hairs, bare of clothes: pick one, then the clothes. Result: ServerStorage.CA_Cast.
local IS, SS, C = game:GetService("InsertService"), game.ServerStorage, Color3.fromRGB
local UNI, UNI2, TROUSERS, KID = 6916484999, 6543259303, 17830804174, 0.75
local L, M, T, D = C(234, 184, 146), C(203, 142, 104), C(254, 203, 153), C(86, 66, 54)   -- each face texture's own skin
-- name = { hair and glasses, face, skin, scale, shirt, trousers, tint }
local CAST = {}
for i, h in { 15210231639, 14569349472, 15013143437, 15477920750, 14318742619, 15441181510 } do CAST["Boy" .. i] = { { h }, 14226589040, L, KID } end

local cache, report = {}, {}
local function load(id)
  if cache[id] == nil then local ok, m = pcall(function() return IS:LoadAsset(id) end); cache[id] = ok and m or false end
  return cache[id] and cache[id]:GetChildren()[1]
end
local function wear(r, acc)   -- seat an accessory the way AddAccessory does
  acc = acc:Clone(); for _, d in acc:GetDescendants() do if d:IsA("LuaSourceContainer") or d:IsA("JointInstance") or d:IsA("WeldConstraint") then d:Destroy() end end
  local h = acc:FindFirstChild("Handle"); if not h then return end
  local ha = h:FindFirstChildOfClass("Attachment"); local ba = ha and r.Head:FindFirstChild(ha.Name)
  h.CFrame = ba and r.Head.CFrame * ba.CFrame * ha.CFrame:Inverse() or r.Head.CFrame * CFrame.new(0, r.Head.Size.Y / 2, 0) * acc.AttachmentPoint:Inverse()
  local w = Instance.new("Weld"); w.Name = "AccessoryWeld"; w.Part0 = r.Head; w.Part1 = h; w.C0 = r.Head.CFrame:ToObjectSpace(h.CFrame); w.Parent = h
  h.CanCollide = false; h.Anchored = true; acc.Parent = r; return acc
end
local src; for _, m in SS.CA_BodySource:GetDescendants() do if m:IsA("Model") and m:FindFirstChildOfClass("Humanoid") and not m:FindFirstChild("Apple", true) and not m:FindFirstChild("Death Note", true) then src = m end end
assert(src, "no clean body")
local std = game:GetService("Players"):CreateHumanoidModelFromDescription(Instance.new("HumanoidDescription"), Enum.HumanoidRigType.R6)
local shoe = assert(SS:FindFirstChild("CA_ShoeSource") and SS.CA_ShoeSource:FindFirstChild("Shoe R [ By: Me ]"), "insert store model 8924757886 as ServerStorage.CA_ShoeSource first")   -- "Shoe R", wraps the bottom of an R6 leg
for _, root in { shoe, SS.CA_BodySource } do for _, d in root:GetDescendants() do if d:IsA("LuaSourceContainer") then d:Destroy() end end end
local out = SS:FindFirstChild("CA_Cast"); if out then out:Destroy() end
out = Instance.new("Folder"); out.Name = "CA_Cast"
for name, s in CAST do
  local r = Instance.new("Model"); r.Name = name
  local at = src.Torso.CFrame:Inverse()
  for _, n in { "HumanoidRootPart", "Torso", "Left Arm", "Right Arm", "Left Leg", "Right Leg" } do
    local p = src[n]:Clone(); for _, d in p:GetChildren() do if not d:IsA("DataModelMesh") then d:Destroy() end end
    p.Parent = r
  end
  -- stand it straight: standard R6 places, whatever pose the store model was saved in
  local tor = r.Torso; tor.CFrame = CFrame.new(0, 3, 0); r.HumanoidRootPart.CFrame = tor.CFrame
  local function motor(n, p1, c0, c1) local m = Instance.new("Motor6D"); m.Name = n; m.Part0 = n == "RootJoint" and r.HumanoidRootPart or tor; m.Part1 = p1; m.C0 = c0; m.C1 = c1; m.Parent = m.Part0; p1.CFrame = m.Part0.CFrame * c0 * c1:Inverse() end
  local a, hipR, hipL = CFrame.Angles(0, math.rad(90), 0), CFrame.Angles(0, math.rad(90), 0), CFrame.Angles(0, math.rad(-90), 0)
  local tw, aw, lw = tor.Size.X / 2, r["Right Arm"].Size.X / 2, r["Right Leg"].Size.X / 2
  motor("RootJoint", tor, CFrame.Angles(math.rad(-90), 0, math.rad(180)), CFrame.Angles(math.rad(-90), 0, math.rad(180)))
  motor("Right Shoulder", r["Right Arm"], CFrame.new(tw, 0.5, 0) * hipR, CFrame.new(-aw, 0.5, 0) * hipR); motor("Left Shoulder", r["Left Arm"], CFrame.new(-tw, 0.5, 0) * hipL, CFrame.new(aw, 0.5, 0) * hipL)
  motor("Right Hip", r["Right Leg"], CFrame.new(lw, -1, 0) * hipR, CFrame.new(0, 1, 0) * hipR); motor("Left Hip", r["Left Leg"], CFrame.new(-lw, -1, 0) * hipL, CFrame.new(0, 1, 0) * hipL)
  local h = std.Head:Clone(); for _, d in h:GetChildren() do if d:IsA("Decal") or d:IsA("JointInstance") then d:Destroy() end end
  h.Parent = r; motor("Neck", h, CFrame.new(0, 1, 0) * CFrame.Angles(math.rad(-90), 0, math.rad(180)), CFrame.new(0, -0.5, 0) * CFrame.Angles(math.rad(-90), 0, math.rad(180)))
  Instance.new("Humanoid", r).DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None; r.PrimaryPart = r.HumanoidRootPart
  local bc = Instance.new("BodyColors"); for _, k in { "HeadColor3", "LeftArmColor3", "RightArmColor3", "LeftLegColor3", "RightLegColor3", "TorsoColor3" } do bc[k] = s[3] end; bc.Parent = r
  for _, p in r:GetChildren() do if p:IsA("BasePart") then p.Color = s[3]; p.Anchored = true; p.CanCollide = false end end; r.HumanoidRootPart.Transparency = 1
  if s[5] then for k, cls in { [5] = "Shirt", [6] = "Pants" } do local x = load(s[k]); if x and x:IsA(cls) then x:Clone().Parent = r else table.insert(report, name .. " " .. cls .. " " .. s[k] .. " failed") end end end
  for i, id in s[1] do local x = load(id); local w = x and x:IsA("Accessory") and wear(r, x)
    if w then w.Name = i == 1 and "Hair" or "Extra" .. i else table.insert(report, name .. " accessory " .. id .. " failed") end
    if w and i == 1 and s[7] then for _, sa in w.Handle:GetChildren() do if sa:IsA("SurfaceAppearance") then sa:Destroy() end end
      if w.Handle:IsA("MeshPart") then w.Handle.TextureID = "" else w.Handle:FindFirstChildOfClass("SpecialMesh").TextureId = "" end; w.Handle.Color = s[7] end end
  local f = load(s[2]); local w = f and f:IsA("Accessory") and wear(r, f); if w then w.Name = "Face"; w.Handle.Color = s[3] else table.insert(report, name .. " face " .. s[2] .. " failed") end
  r:ScaleTo(s[4])
  for _, leg in { r["Left Leg"], r["Right Leg"] } do local m = shoe:Clone(); m.Name = "Shoe"; m:ScaleTo(m:GetScale() * leg.Size.X * 1.1 / math.min(m:GetExtentsSize().X, m:GetExtentsSize().Z)); local cf, z = m:GetBoundingBox()
    m:PivotTo(leg.CFrame * CFrame.new(0, -leg.Size.Y / 2 + z.Y / 2 - 0.02, -0.04) * (cf:Inverse() * m:GetPivot()))
    for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false; p.Color = C(58, 44, 38); p.Material = Enum.Material.Leather; if p:IsA("MeshPart") then p.TextureID = "" end elseif p:IsA("LuaSourceContainer") then p:Destroy() end end
    m:SetAttribute("Leg", leg.Name); m.Parent = r end
  r.Parent = out; task.wait()
end
out.Parent = SS; std:Destroy()
-- lineup, well away from the sets
local lu = workspace:FindFirstChild("CA_Lineup"); if lu then lu:Destroy() end
lu = Instance.new("Model"); lu.Name = "CA_Lineup"; lu.Parent = workspace
local function slab(sz, p) local b = Instance.new("Part"); b.Anchored = true; b.Size = sz; b.Position = p; b.Color = C(140, 140, 144); b.Material = Enum.Material.SmoothPlastic; b.Parent = lu end
slab(Vector3.new(60, 1, 40), Vector3.new(1000, -0.5, 0)); slab(Vector3.new(60, 24, 1), Vector3.new(1000, 11.5, 16))
local names = {}; for n in CAST do table.insert(names, n) end; table.sort(names)
for i, n in names do local m = out[n]:Clone(); m.Parent = lu; local row = math.floor((i - 1) / 8); m:PivotTo(CFrame.new(1000 + ((i - 1) % 8 - 3.5) * 4, 3 * CAST[n][4] + row * 5.2, row * 0.5)) end
return (#report == 0 and "all items loaded" or table.concat(report, "; ")) .. " | " .. #out:GetChildren() .. " cast"
