-- Streetlight cast (2026-12-24). Built by RE-DRESSING masters zaiyh already approved (ServerStorage.ED_Cast, and
-- OMS_Cast for the old man: real catalog avatars on the slim R6 body, anime face accessories, 3D shoes), in clothes that
-- fit Wickham: wool, knit, aprons, flat caps. Picked by eye from assets/roblox/clothing/streetlight/*.jpg.
-- Result: ServerStorage.SL_Cast (anchored masters) and a lineup on a grey pad (Workspace.SL_Props.CastLineup).
local IS = game:GetService("InsertService")
local SS = game.ServerStorage
local C = Color3.fromRGB
local ED, OMS = SS.ED_Cast, SS.OMS_Cast
local CAP, WHITE = 128459689284925, C(232, 232, 228)
-- name = { from, scale, shirt, pants, hair = {ids}, add = {ids}, tint = hair colour, shoes = { colour }, white = true (moustache whitened),
--          fit = { [accessory name] = { scale = n, move = Vector3 in the head's space, y = height in the head's space } } }
local CAST = {
  Boy   = { from = "Eli", scale = 0.86, shirt = 120233500658688, pants = 14597504556, shoes = { C(70, 46, 32) } },              -- brown coat too big for him, cream scarf, grey trousers, boots
  Mum   = { from = "Mom", scale = 1.0, shirt = 2534076579, pants = 10404289382, shoes = { C(150, 110, 110) } },                 -- green cardigan, cream apron, long brown skirt, slippers
  Pike  = { from = "OMS:Harlan", scale = 1.02, shirt = 136239805310725, pants = 111816845733447, add = { CAP }, tint = WHITE, white = true, shoes = { C(40, 30, 24) },   -- long brown coat and tie, flat cap, white hair and moustache
            fit = { Moustache = { y = -0.245 }, ["Accessory (default)"] = { scale = 1.26, move = Vector3.new(0, 0.1, 0) } } },
  -- fit (2026-12-25): the master's moustache Handle was dropped under his nose but its attachment was not, so every rig
  -- copied into a scene showed it 0.2 studs higher, between his eyes. y is the Handle's height in the Head's space.
  -- The cap is 1.42 wide over hair 1.8 wide: the hair came through it in patches.
  Dad5  = { from = "A1", scale = 1.04, shirt = 101303158233487 },                                                                -- next door: red knit waistcoat
  Mum5  = { from = "A2", scale = 1.0, shirt = 17008666902 },                                                                     -- cream blouse with a ribbon
  Kid5a = { from = "S1", scale = 0.8, shirt = 11384460775, pants = 14597504556 }, Kid5b = { from = "S6", scale = 0.74, shirt = 6337195596, pants = 14874073167 },            -- their two children in knit vests
  Gran5 = { from = "LunchLady", scale = 0.98, shirt = 80565909114578 },                                                          -- grandmother at the head of the table
  Baker2 = { from = "Kemp", scale = 1.04, shirt = 14144030897 },                                                                 -- townsfolk for the living street
  Carter = { from = "Guard", scale = 1.04, shirt = 11873024443, add = { 17223346523 }, shirtTint = C(118, 132, 158) },   -- his cream shirt read as a bare back under the lamps in s1 (2026-12-25): tinted to a slate work shirt
  Widow = { from = "A3", scale = 1.0, shirt = 95145810339527, pants = 12048422978 },
  LaneKid1 = { from = "S5", scale = 0.8, shirt = 1044125326 }, LaneKid2 = { from = "S8", scale = 0.78, shirt = 121985165109513 },
}
local cache = {}
local function load(id)
  if not id then return nil end
  if cache[id] == nil then
    local ok, m = pcall(function() return IS:LoadAsset(id) end)
    cache[id] = ok and m or false
    if not ok then warn("LoadAsset " .. id .. ": " .. tostring(m)) end
  end
  return cache[id] and cache[id]:GetChildren()[1]
end
local function wear(r, acc)   -- seat an accessory the way AddAccessory does (Eyes Down cast.luau)
  acc = acc:Clone()
  for _, d in acc:GetDescendants() do if d:IsA("LuaSourceContainer") then d:Destroy() end end
  local h = acc:FindFirstChild("Handle"); if not h then return false end
  local ha = h:FindFirstChildOfClass("Attachment")
  local part, ba
  if ha then for _, p in r:GetChildren() do if p:IsA("BasePart") and p:FindFirstChild(ha.Name) then part, ba = p, p[ha.Name] end end end
  for _, w in h:GetChildren() do if w:IsA("JointInstance") or w:IsA("WeldConstraint") then w:Destroy() end end
  local w = Instance.new("Weld"); w.Name = "AccessoryWeld"
  if ba then w.Part0 = part; w.C0 = ba.CFrame; w.C1 = ha.CFrame
  else w.Part0 = r.Head; w.C0 = CFrame.new(0, r.Head.Size.Y / 2, 0); w.C1 = acc.AttachmentPoint end
  w.Part1 = h; w.Parent = h
  h.CFrame = w.Part0.CFrame * w.C0 * w.C1:Inverse(); h.Anchored = true; h.CanCollide = false
  acc.Parent = r
  return acc
end
local function isHair(a) return a:IsA("Accessory") and (a.AccessoryType == Enum.AccessoryType.Hair or a.Name:lower():find("hair") ~= nil) end   -- these catalog items report AccessoryType Unknown: go by name
local function isFace(a) return a:IsA("Accessory") and a.AccessoryType == Enum.AccessoryType.Face end

local out = SS:FindFirstChild("SL_Cast"); if out then out:Destroy() end
out = Instance.new("Folder"); out.Name = "SL_Cast"
local report = {}
local order = {}; for name in CAST do table.insert(order, name) end; table.sort(order)
for _, name in order do
  local s = CAST[name]
  s.shoes = s.shoes or { C(74, 50, 36) }   -- nobody in Wickham wears red trainers: plain leather for all
  local src = (s.from:sub(1, 4) == "OMS:") and OMS:FindFirstChild(s.from:sub(5)) or ED:FindFirstChild(s.from)
  if not src then report[#report + 1] = name .. ": no master " .. s.from; continue end
  local r = src:Clone(); r.Name = name; r:ScaleTo(1)
  for kind, id in { Shirt = s.shirt, Pants = s.pants } do
    local a = load(id)
    if a and a:IsA(kind) then local o = r:FindFirstChildOfClass(kind); if o then o:Destroy() end; a:Clone().Parent = r
    elseif id then report[#report + 1] = name .. " " .. kind .. " " .. id .. " failed" end
  end
  if s.shirtTint then local sh = r:FindFirstChildOfClass("Shirt"); if sh then sh.Color3 = s.shirtTint end end
  for _, a in r:GetChildren() do if a:IsA("Accessory") and a.Name:lower():find("backpack") then a:Destroy() end end   -- no modern school bags in Wickham
  if s.hair then for _, a in r:GetChildren() do if isHair(a) then a:Destroy() end end end
  if s.noface then
    for _, a in r:GetChildren() do if a:IsA("Accessory") then a:Destroy() end end   -- face accessory, glasses, hats: all off
    for _, d in r.Head:GetChildren() do if d:IsA("Decal") then d.Transparency = 1 end end
  end
  local added = {}
  for _, list in { s.hair or {}, s.add or {} } do for _, id in list do
    local a = load(id); local w = a and a:IsA("Accessory") and wear(r, a)
    if w then table.insert(added, w) else report[#report + 1] = name .. " acc " .. tostring(id) .. " failed" end
  end end
  if s.tint then for _, a in r:GetChildren() do if a:IsA("Accessory") and a:FindFirstChild("Handle") and (isHair(a) or a.Handle:FindFirstChild("HairAttachment")) then local h = a.Handle
    for _, sa in h:GetChildren() do if sa:IsA("SurfaceAppearance") then sa:Destroy() end end
    if h:IsA("MeshPart") then h.TextureID = "" else local sm = h:FindFirstChildOfClass("SpecialMesh"); if sm then sm.TextureId = "" end end
    h.Color = s.tint end end end
  -- fit: re-seat an accessory THROUGH ITS ATTACHMENT. When a rig is copied into the scene the engine rebuilds every
  -- AccessoryWeld from the Handle's attachment and the Head's attachment of the same name, so a moved Handle, or even
  -- a changed weld, snaps back (found 2026-12-25: the moustache). scale grows the Handle about its own centre.
  if s.fit then for _, a in r:GetChildren() do local f = a:IsA("Accessory") and s.fit[a.Name]; local h = f and a:FindFirstChild("Handle"); if h then
    local hd = r.Head; local ha = h:FindFirstChildOfClass("Attachment"); local ba = ha and hd:FindFirstChild(ha.Name)
    if f.scale then h.Size = h.Size * f.scale end
    if ha and ba then
      local seat = ba.CFrame * ha.CFrame:Inverse()                       -- the Handle in the Head's space, as the engine seats it
      local mv = f.move or Vector3.zero; if f.y then mv = Vector3.new(mv.X, f.y - seat.Y, mv.Z) end
      ha.CFrame = CFrame.new(-(seat.Rotation:Inverse() * mv)) * ha.CFrame   -- the same move in the Handle's own space
      seat = ba.CFrame * ha.CFrame:Inverse()
      for _, j in r:GetDescendants() do if j:IsA("JointInstance") and (j.Part0 == h or j.Part1 == h) then
        if j.Part1 == h then j.C0 = ba.CFrame; j.C1 = ha.CFrame else j.C0 = ha.CFrame; j.C1 = ba.CFrame end end end
      h.CFrame = hd.CFrame * seat
    else report[#report + 1] = name .. " fit " .. a.Name .. ": no matching attachment" end
  end end end
  if false then   -- the blazer sheet stops above the waist: a white torso reads as the shirt tucked in, not bare skin
    local bc = r:FindFirstChildOfClass("BodyColors"); if bc then bc.TorsoColor3 = C(240, 240, 240) end
    r.Torso.Color = C(240, 240, 240)
  end
  if s.skin then
    local bc = r:FindFirstChildOfClass("BodyColors")
    if bc then for _, k in { "HeadColor3", "LeftArmColor3", "RightArmColor3", "LeftLegColor3", "RightLegColor3", "TorsoColor3" } do bc[k] = s.skin end end
    for _, p in r:GetChildren() do if p:IsA("BasePart") and p.Name ~= "HumanoidRootPart" then p.Color = s.skin end end
  end
  if s.shoes then for _, m in r:GetChildren() do if m.Name == "Shoe" then for _, p in m:GetDescendants() do if p:IsA("BasePart") then
    p.Color = s.shoes[1]; p.Material = Enum.Material.Leather; if p:IsA("MeshPart") then p.TextureID = "" end end end end end end
  r:ScaleTo(s.scale)
  for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
  r.Parent = out
  task.wait()
  if s.white then for _, a in r:GetChildren() do if a:IsA("Accessory") and a.Name:lower():find("stache") and a:FindFirstChild("Handle") then local h = a.Handle
    for _, sa in h:GetChildren() do if sa:IsA("SurfaceAppearance") then sa:Destroy() end end
    if h:IsA("MeshPart") then h.TextureID = "" else local sm = h:FindFirstChildOfClass("SpecialMesh"); if sm then sm.TextureId = "" end end
    h.Color = WHITE end end end
end
out.Parent = SS
-- lineup on a grey pad well away from the town (plan x = -1000): story cast in front, townsfolk behind
local props = workspace:FindFirstChild("SL_Props") or Instance.new("Folder", workspace); props.Name = "SL_Props"
local old = props:FindFirstChild("CastLineup"); if old then old:Destroy() end
local lu = Instance.new("Model"); lu.Name = "CastLineup"; lu.Parent = props
local PX, PZ = 53000, 0
local pad = Instance.new("Part"); pad.Name = "Pad"; pad.Anchored = true; pad.Size = Vector3.new(70, 1, 30); pad.CFrame = CFrame.new(PX, -0.5, PZ); pad.Color = C(128, 128, 132); pad.Material = Enum.Material.SmoothPlastic; pad.Parent = lu
local wallp = Instance.new("Part"); wallp.Name = "Back"; wallp.Anchored = true; wallp.Size = Vector3.new(70, 24, 1); wallp.CFrame = CFrame.new(PX, 11.5, PZ + 14); wallp.Color = C(150, 150, 154); wallp.Material = Enum.Material.SmoothPlastic; wallp.Parent = lu
local function stand(name, x, z)
  local m = out:FindFirstChild(name); if not m then return end
  m = m:Clone(); m.Parent = lu
  m:PivotTo(CFrame.new(PX + x, 10, PZ + z))   -- rigs face -Z: the lineup lens stands at -Z
  local low = math.huge
  for _, p in m:GetDescendants() do if p:IsA("BasePart") and (p.Name:find("Leg") or p.Parent.Name == "Shoe") then low = math.min(low, p.Position.Y - p.Size.Y / 2) end end
  m:PivotTo(m:GetPivot() * CFrame.new(0, -low, 0))
end
local front = { "Boy", "Mum", "Pike", "Dad5", "Mum5", "Kid5a", "Kid5b" }
for i, n in front do stand(n, (i - 4) * 4.2, -3) end
local back = { "Gran5", "Baker2", "Carter", "Widow", "LaneKid1", "LaneKid2" }
for i, n in back do stand(n, (i - 3.5) * 4.4, 6) end
return (#report == 0 and "all items loaded" or table.concat(report, "; ")) .. " | " .. #out:GetChildren() .. " cast"
