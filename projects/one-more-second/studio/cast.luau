-- One More Second cast (2026-12-22). Built by RE-DRESSING the approved Eyes Down masters (ServerStorage.ED_Cast: real
-- catalog avatars on Light's slim R6 body, anime face accessories, 3D sneakers), so Eli, Mom and the extras keep the
-- heads zaiyh already said yes to. New here: clothes, Mia's and Mr. Harlan's hair, The Man (catalog mask, hood, cloak).
-- Picked by eye from assets/roblox/clothing/one-more-second/*.jpg. Result: ServerStorage.OMS_Cast (masters, anchored),
-- plus a lineup on the grey stage (Workspace.OMS_Props.CastLineup). Returns what failed to load and Eli's sleeve size.
local IS = game:GetService("InsertService")
local SS = game.ServerStorage
local C = Color3.fromRGB
local ED = SS.ED_Cast
local BLAZER, GREY, SKIRT = 10284374355, 108940879370917, 12106010521   -- navy blazer + red tie; plain dark grey trousers (75969967824177 had red patches); grey skirt
local STEELSKIN = C(96, 102, 114)
local MOUSTACHE, MANSHIRT, MANPANTS = 14132579072, 124890819174532, 1022323352   -- small brown moustache; green tunic with steel arms and gold clasps; steel plate legs
-- name = { from (ED master), scale, shirt, pants, hair = {ids} (replaces the hair), add = {ids} (extra accessories),
--          tint = hair colour (texture dropped), shoes = { colour } (sneaker recoloured as leather), drop = { accessory types } }
local CAST = {
  Eli     = { from = "Eli", scale = 0.92, shirt = BLAZER, pants = GREY },
  Mia     = { from = "S2", scale = 0.78, shirt = 2095348570, pants = SKIRT, hair = { 14376846168 }, shoes = { C(200, 44, 40) } },   -- yellow raincoat, red boots, brown pigtails
  Mom     = { from = "Mom", scale = 1.0, shirt = 83876059747326, pants = 18780805912, shoes = { C(196, 150, 150) } },            -- rust knit, grey trousers, slippers
  Owen    = { from = "Nate", scale = 0.92, shirt = BLAZER, pants = GREY },                                                     -- curly dark hair + round glasses already his
  -- Harlan keeps A4's own approved hair, tinted grey (14290368305 was a fringe only, 14574281050 hid his eyes); moustache dropped 0.2 below the glasses
  Harlan  = { from = "A4", scale = 1.04, shirt = 12518463409, pants = 132016429, tint = C(150, 150, 156), add = { MOUSTACHE }, drop = 0.2, shoes = { C(60, 40, 30) } },
  Driver  = { from = "OrangeMan", scale = 1.0, shirt = 10010400 },
  Janitor = { from = "Guard", scale = 1.04 },
  Clerk   = { from = "Kemp", scale = 1.04 },
  PumpkinWoman = { from = "LunchLady", scale = 1.04, shirt = 83876059747326 },
  Neighbour1 = { from = "A1", scale = 1.04 }, Neighbour2 = { from = "A2", scale = 1.04 }, Neighbour3 = { from = "A3", scale = 1.04 },
  P1 = { from = "S1", scale = 0.92, shirt = BLAZER, pants = GREY }, P3 = { from = "S3", scale = 0.92, shirt = BLAZER, pants = GREY },
  P4 = { from = "S4", scale = 0.92, shirt = BLAZER, pants = GREY }, P5 = { from = "S5", scale = 0.92, shirt = BLAZER, pants = GREY },
  P6 = { from = "S6", scale = 0.92, shirt = BLAZER, pants = GREY }, P7 = { from = "S7", scale = 0.92, shirt = BLAZER, pants = GREY },
  P8 = { from = "S8", scale = 0.92, shirt = BLAZER, pants = GREY }, P9 = { from = "S9", scale = 0.92, shirt = BLAZER, pants = GREY },
  P10 = { from = "S10", scale = 0.92, shirt = BLAZER, pants = GREY },
  -- The Man: never named on screen. Steel mask, dark green hood, green cloak with gold clasps; our own gauntlet goes on per shot.
  Man     = { from = "A1", scale = 1.12, shirt = MANSHIRT, pants = MANPANTS, hair = {}, add = { 130672902452291, 130231890511771, 112221210385636 }, noface = true, skin = STEELSKIN, shoes = { C(60, 64, 74) } },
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

local out = SS:FindFirstChild("OMS_Cast"); if out then out:Destroy() end
out = Instance.new("Folder"); out.Name = "OMS_Cast"
local report = {}
local order = {}; for name in CAST do table.insert(order, name) end; table.sort(order)
for _, name in order do
  local s = CAST[name]
  local src = ED:FindFirstChild(s.from)
  if not src then report[#report + 1] = name .. ": no ED_Cast." .. s.from; continue end
  local r = src:Clone(); r.Name = name; r:ScaleTo(1)
  for kind, id in { Shirt = s.shirt, Pants = s.pants } do
    local a = load(id)
    if a and a:IsA(kind) then local o = r:FindFirstChildOfClass(kind); if o then o:Destroy() end; a:Clone().Parent = r
    elseif id then report[#report + 1] = name .. " " .. kind .. " " .. id .. " failed" end
  end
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
  if s.drop then for _, a in added do if a.Name == "Moustache" then a.Handle.CFrame = a.Handle.CFrame * CFrame.new(0, -s.drop, 0) end end end
  if s.shirt == BLAZER then   -- the blazer sheet stops above the waist: a white torso reads as the shirt tucked in, not bare skin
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
end
if out:FindFirstChild("Eli") then local e2 = out.Eli:Clone(); e2.Name = "OtherEli"; e2.Parent = out end
out.Parent = SS

-- lineup on the grey stage: main cast in front, the rest behind
local props = workspace:FindFirstChild("OMS_Props") or Instance.new("Folder", workspace); props.Name = "OMS_Props"
local old = props:FindFirstChild("CastLineup"); if old then old:Destroy() end
local lu = Instance.new("Model"); lu.Name = "CastLineup"; lu.Parent = props
local pad = Instance.new("Part"); pad.Name = "Pad"; pad.Anchored = true; pad.Size = Vector3.new(70, 1, 24); pad.CFrame = CFrame.new(46040, -0.5, 6040); pad.Color = C(128, 128, 132); pad.Material = Enum.Material.SmoothPlastic; pad.Parent = lu
local function stand(name, x, z)
  local m = out:FindFirstChild(name); if not m then return end
  m = m:Clone(); m.Parent = lu
  m:PivotTo(CFrame.new(46040 + x, 10, 6040 + z))   -- rigs face -Z: the lineup lens stands at -Z
  local cf, sz = m:GetBoundingBox(); local low = math.huge
  for _, p in m:GetDescendants() do if p:IsA("BasePart") and (p.Name:find("Leg") or p.Parent.Name == "Shoe") then low = math.min(low, p.Position.Y - p.Size.Y / 2) end end
  m:PivotTo(m:GetPivot() * CFrame.new(0, -low, 0))
end
for i, n in { "Mia", "Eli", "Owen", "Mom", "Harlan", "Driver", "Man" } do stand(n, (i - 4) * 4.2, -3) end
local back = {}; for _, n in order do if not ({ Mia = 1, Eli = 1, Owen = 1, Mom = 1, Harlan = 1, Driver = 1, Man = 1 })[n] then table.insert(back, n) end end
for i, n in back do stand(n, (i - (#back + 1) / 2) * 4, 5) end
local arm = out:FindFirstChild("Eli") and out.Eli["Right Arm"].Size
return (#report == 0 and "all items loaded" or table.concat(report, "; ")) .. " | " .. #out:GetChildren() .. " cast | Eli arm " .. tostring(arm)
