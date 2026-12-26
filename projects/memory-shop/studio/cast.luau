-- Memory Shop cast (2026-12-25; second run, after close views of the first).
-- Built by RE-DRESSING masters zaiyh already approved (ServerStorage.ED_Cast: real catalog avatars on the slim R6 body,
-- anime face accessories, 3D shoes) in harbour-town clothes picked by eye from assets/roblox/clothing/memory-shop/*.jpg.
-- The list is projects/memory-shop/cast.md. RED BELONGS TO THE BIKES: nobody wears red, shoes are plain leather.
-- Result: ServerStorage.MS_Cast (anchored masters) and a lineup on a grey pad (Workspace.MS_Props.CastLineup, x = 61000).
-- The return value lists every rig's accessories, so a hat that did not replace the hair shows up on the first run.
local IS = game:GetService("InsertService")
local SS = game.ServerStorage
local C = Color3.fromRGB
local ED, OMS = SS.ED_Cast, SS:FindFirstChild("OMS_Cast")
local GREY = C(190, 190, 196)
-- name = { from, scale, shirt, pants, hair = {ids} (replaces the master's hair; a hat goes here when it is the whole head),
--          add = {ids}, tint = hair colour, shoes = { colour } }
local CAST = {
  Boy      = { from = "Eli", scale = 0.86, shirt = 8866492418, pants = 7019001335, shoes = { C(70, 46, 32) } },                 -- open yellow raincoat with blue stripes, jeans, boots; his own hair
  Mum      = { from = "Mom", scale = 1.0, shirt = 12427367829, pants = 12194402258, hair = { 14354590833 }, shoes = { C(120, 96, 84) } },   -- soft blue cardigan, long brown skirt, brown low messy bun (the first, 83762544978490, has a beige wrap that reads as a bald patch from behind) (Eli's face family)
  Dunn     = { from = "A4", scale = 1.04, shirt = 4500998761, pants = 12858190817, tint = GREY, shoes = { C(60, 40, 30) } },   -- cream shirt, braces, ribbon tie; the older man's kind face, round glasses, swept grey hair; no moustache, no cap (not Mr. Pike). First run used Nate: a girl's big eyes on a man's body
  Lady     = { from = "A2", scale = 1.0, shirt = 78511672594669, pants = 7533332734, hair = { 14789515051 } },                  -- white dress, pale blue cardigan, checked skirt, ginger-brown bob
  Husband  = { from = "A1", scale = 1.04, shirt = 5025991901, pants = 6824022827, hair = { 15477920750 } },                     -- olive waistcoat, brown trousers, short dark hair
  Fisher1  = { from = "OrangeMan", scale = 1.04, shirt = 7195025635, pants = 15230666990, hair = { 103441012455931 }, drop = { "BaseballCap" }, torso = C(44, 54, 68), shoes = { C(50, 44, 40) } },   -- navy jumper, olive waders, black beanie: the one who starts to get up
  Fisher2  = { from = "Guard", scale = 1.04, shirt = 7195216389, pants = 4877304782, hair = { 103927878165647 }, drop = { "baseball cap" }, torso = C(70, 74, 104), shoes = { C(50, 44, 40) } },        -- patterned jumper, grey waders, brown beanie: touches his sleeve
  Fisher3  = { from = "S1", scale = 1.02, shirt = 7195208616, pants = 4876994571, add = { 91060958297674 }, tint = GREY, tintName = "Accessory (a)", torso = C(48, 60, 50), shoes = { C(50, 44, 40) } }, -- green striped jumper, brown waders, peaked cap over grey hair: the oldest
  QOldMan  = { from = "S3", scale = 1.02, shirt = 14185926639, pants = 6727641062, tint = GREY, tintName = "Accessory (a)" },                  -- olive parka, his own hair gone grey (Kemp, the first pick, is a woman)
  QGirl    = { from = "S2", scale = 0.78, shirt = 11841965545, pants = 86137662277651, hair = { 14841713876 } },                -- light blue cardigan, blue skirt, brown bob with bows
  QWoman   = { from = "S10", scale = 1.0, shirt = 7195238208, pants = 11489207297, torso = C(108, 100, 96) },             -- knit jumper, long black skirt, her own bun and glasses
  QMan     = { from = "S8", scale = 1.04, shirt = 140735655954969, pants = 10631625405, hair = {}, drop = { "MeshPartAccessory" }, hairFrom = "Nate" },   -- grey shirt, dark green waistcoat, full short curls (S8's own are sparse and show his scalp: zaiyh 2026-12-25 "his hair looks bad")
  Shopkeeper = { from = "S5", scale = 1.04, shirt = 6452810911, pants = 3618575142 },                  -- brown waistcoat and tie, his own short brown hair: puts out his sign
  BasketWoman = { from = "Kemp", scale = 1.0, shirt = 7195070127, pants = 12858190817, torso = C(38, 56, 48) },                 -- dark green jumper, brown trousers, her own bun
  StreetBoy = { from = "S9", scale = 0.8, shirt = 7652307234, pants = 16090876659 },                -- grey-blue jumper with overall, rolled jeans, his own hair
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

local out = SS:FindFirstChild("MS_Cast"); if out then out:Destroy() end
out = Instance.new("Folder"); out.Name = "MS_Cast"
local report, inventory = {}, {}
local order = {}; for name in CAST do table.insert(order, name) end; table.sort(order)
for _, name in order do
  local s = CAST[name]
  s.shoes = s.shoes or { C(74, 50, 36) }   -- nobody in Tern Bay wears red: plain leather for all
  local src = (s.from:sub(1, 4) == "OMS:") and OMS and OMS:FindFirstChild(s.from:sub(5)) or ED:FindFirstChild(s.from)
  if not src then report[#report + 1] = name .. ": no master " .. s.from; continue end
  local r = src:Clone(); r.Name = name; r:ScaleTo(1)
  for kind, id in { Shirt = s.shirt, Pants = s.pants } do
    local a = load(id)
    if a and a:IsA(kind) then local o = r:FindFirstChildOfClass(kind); if o then o:Destroy() end; a:Clone().Parent = r
    elseif id then report[#report + 1] = name .. " " .. kind .. " " .. id .. " failed" end
  end
  if s.shirtTint then local sh = r:FindFirstChildOfClass("Shirt"); if sh then sh.Color3 = s.shirtTint end end
  for _, a in r:GetChildren() do if a:IsA("Accessory") and a.Name:lower():find("backpack") then a:Destroy() end end   -- his school bag is a prop on the peg (s35)
  if s.hair then for _, a in r:GetChildren() do if isHair(a) then a:Destroy() end end end
  if s.noface then
    for _, a in r:GetChildren() do if a:IsA("Accessory") then a:Destroy() end end   -- face accessory, glasses, hats: all off
    for _, d in r.Head:GetChildren() do if d:IsA("Decal") then d.Transparency = 1 end end
  end
  for _, d in s.drop or {} do for _, a in r:GetChildren() do if a:IsA("Accessory") and a.Name:find(d, 1, true) then a:Destroy() end end end
  local added = {}
  for _, list in { s.hair or {}, s.add or {} } do for _, id in list do
    local a = load(id); local w = a and a:IsA("Accessory") and wear(r, a)
    if w then table.insert(added, w) else report[#report + 1] = name .. " acc " .. tostring(id) .. " failed" end
  end end
  if s.hairFrom then   -- hair worn by another approved master, already seated on the same head
    for _, a in ED[s.hairFrom]:GetChildren() do if a:IsA("Accessory") and a.Name:find("MeshPartAccessory", 1, true) then
      local w = wear(r, a); if w then table.insert(added, w) else report[#report + 1] = name .. " hairFrom failed" end end end
  end
  if s.tint then for _, a in r:GetChildren() do if a:IsA("Accessory") and a:FindFirstChild("Handle") and (a.Name == s.tintName or (not s.tintName and (isHair(a) or a.Handle:FindFirstChild("HairAttachment")))) then local h = a.Handle
    for _, sa in h:GetChildren() do if sa:IsA("SurfaceAppearance") then sa:Destroy() end end
    if h:IsA("MeshPart") then h.TextureID = "" else local sm = h:FindFirstChildOfClass("SpecialMesh"); if sm then sm.TextureId = "" end end
    h.Color = s.tint end end end
  if s.skin then
    local bc = r:FindFirstChildOfClass("BodyColors")
    if bc then for _, k in { "HeadColor3", "LeftArmColor3", "RightArmColor3", "LeftLegColor3", "RightLegColor3", "TorsoColor3" } do bc[k] = s.skin end end
    for _, p in r:GetChildren() do if p:IsA("BasePart") and p.Name ~= "HumanoidRootPart" then p.Color = s.skin end end
  end
  if s.torso then   -- the knit tops are cut out in front (made for overalls): the body under them takes the jumper's colour
    local bc = r:FindFirstChildOfClass("BodyColors"); if bc then bc.TorsoColor3 = s.torso end
    r.Torso.Color = s.torso
  end
  if s.shoes then for _, m in r:GetChildren() do if m.Name == "Shoe" then for _, p in m:GetDescendants() do if p:IsA("BasePart") then
    p.Color = s.shoes[1]; p.Material = Enum.Material.Leather; if p:IsA("MeshPart") then p.TextureID = "" end end end end end end
  r:ScaleTo(s.scale)
  for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
  r.Parent = out
  local accs = {}
  for _, a in r:GetChildren() do if a:IsA("Accessory") then table.insert(accs, a.Name) end end
  inventory[#inventory + 1] = name .. " [" .. table.concat(accs, ", ") .. "]"
  task.wait()
end
out.Parent = SS
-- lineup on a grey pad well away from the town: story cast in front, fishermen and extras behind
local props = workspace:FindFirstChild("MS_Props") or Instance.new("Folder", workspace); props.Name = "MS_Props"
local old = props:FindFirstChild("CastLineup"); if old then old:Destroy() end
local lu = Instance.new("Model"); lu.Name = "CastLineup"; lu.Parent = props
local PX, PZ = 61000, 0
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
-- three rows of five, 60 studs apart so each can be seen alone: lens at -Z of a row for faces, +Z for backs
pad.Size = Vector3.new(70, 1, 160); wallp:Destroy()
for r, row in { { "Boy", "Mum", "Dunn", "Lady", "Husband" }, { "Fisher1", "Fisher2", "Fisher3", "QOldMan", "QGirl" }, { "QWoman", "QMan", "Shopkeeper", "BasketWoman", "StreetBoy" } } do
  for i, n in row do stand(n, (3 - i) * 4.4, (r - 2) * 60) end          -- left to right as the lens sees them
end
return (#report == 0 and "all items loaded" or table.concat(report, "; ")) .. " | " .. #out:GetChildren() .. " cast | " .. table.concat(inventory, "; ")
