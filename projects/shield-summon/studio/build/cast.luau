-- Shield Summon cast (2026-12-15). Real Roblox avatars on Light's approved slim R6 body (ServerStorage.BR_Cast.MC, as
-- Back Row): catalog hair, hats, anime face accessories, classic shirt + pants, worn exactly as Studio wears them.
-- Picked by eye from assets/roblox/clothing/shield-summon/*.jpg (projects/shield-summon/cast.md). 3D shoes on every
-- character (lessons 2026-12-15): the R6-fitted sneaker model 8924757886 welded to each leg; boots = the same shoe in
-- dark leather with an ankle cuff. Result: ServerStorage.SS_Cast (masters, anchored).
local IS = game:GetService("InsertService")
local SS = game.ServerStorage
local C = Color3.fromRGB
-- skin per face (the face accessories carry their own skin: sampled off the lineup thumbnails, lifted to Studio light)
local SKIN = { theo = C(226, 178, 142), vera = C(236, 176, 146), king = C(234, 184, 146), m1 = C(196, 150, 118), m2 = C(170, 132, 108) }
-- name = { hair/hat ids, face acc, skin, scale, girl?, { shirt, pants }, shoes }
-- shoes: "sneaker" (as-is), or { color } for a leather boot
local BOOT, ROYAL, DRESS = { C(70, 46, 32) }, { C(40, 30, 28) }, { C(120, 22, 30) }
local CAST = {
  Theo  = { { 15474881355 }, 107917190129606, SKIN.theo, 1.0, false, { 11787932121, 4601658242 }, "sneaker" },
  Vera  = { { 112676134239992, 16893508059 },   -- full red half-up wavy hair; 77905273046950 never loaded (bald under the tuft, zaiyh 2026-12-15 "fix the princess hairstyle")
          18715740352, SKIN.vera, 0.96, true, { 119112521732920, 7579006532 }, DRESS },
  King  = { { 118404329146629, 118122602262348 }, 92040093431600, SKIN.king, 1.06, false, { 1586347940, 12478731149 }, ROYAL },
  Sword = { { 14318713535 }, 18685810653, SKIN.theo, 1.03, false, { 14380567615, 27053808 }, BOOT },
  Spear = { { 15303555087, 94770815607562 }, 91827125393299, SKIN.king, 1.04, false, { 99443638495865, 74104612557062 }, BOOT },
  Bow   = { { 13919119206 },   -- full long straight hair; 18899397922 was bangs only (bald behind, zaiyh 2026-12-15 "fix the hair")
          113422997146787, SKIN.theo, 1.0, false, { 5988252960, 6582569709 }, BOOT },
  Knight = { { 18541092359 }, 71075651116549, SKIN.theo, 1.04, false, { 10628480430, 113642065401359 }, ROYAL },
  Maid1 = { { 18586008192, 119928033584886 }, 138997558720028, SKIN.m1, 0.95, true, { 84514717583538, 11526689053 }, ROYAL },
  Maid2 = { { 75206300105314, 96848207201077 }, 86459160241064, SKIN.m2, 0.95, true, { 84514717583538, 11526689053 }, ROYAL },
}
local cache = {}
local function load(id)
  if cache[id] == nil then
    local ok, m = pcall(function() return IS:LoadAsset(id) end)
    cache[id] = ok and m or false
    if not ok then warn("LoadAsset " .. id .. ": " .. tostring(m)) end
  end
  return cache[id] and cache[id]:GetChildren()[1]
end
local function wear(r, acc)   -- seat an accessory the way AddAccessory does (Star Gap cast.luau)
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
  return true
end

local SHOE = load(8924757886)   -- Model "Shoe R": a sneaker sized to wrap the bottom of an R6 leg (1 x 0.7 x 1)
local function shoes(r, kind)
  if not SHOE then return end
  for _, leg in { r["Left Leg"], r["Right Leg"] } do
    local m = SHOE:Clone(); m.Name = "Shoe"
    local _, sz = m:GetBoundingBox()
    local k = leg.Size.X / 1.0 * 1.08
    m:ScaleTo(k)
    local cf, sz2 = m:GetBoundingBox()
    m:PivotTo(leg.CFrame * CFrame.new(0, -leg.Size.Y / 2 + sz2.Y / 2 - 0.02, -0.04) * (cf:Inverse() * m:GetPivot()))
    if type(kind) == "table" then   -- boot: the sneaker in leather (a box cuff read as a crate)
      for _, p in m:GetDescendants() do if p:IsA("BasePart") then
        p.Color = kind[1]; p.Material = Enum.Material.Leather
        if p:IsA("MeshPart") then p.TextureID = "" end
      end end
    end
    for _, p in m:GetDescendants() do if p:IsA("BasePart") then
      p.CanCollide = false; p.Massless = true; p.Anchored = true
      local w = Instance.new("WeldConstraint"); w.Part0 = leg; w.Part1 = p; w.Parent = p
    end end
    m.Parent = r
  end
end

local out = SS:FindFirstChild("SS_Cast"); if out then out:Destroy() end
out = Instance.new("Folder"); out.Name = "SS_Cast"
local report = {}
local MC = SS.BR_Cast.MC   -- Light's body (approved on Back Row)
local template = SS.NB_Cast.Me   -- R6 with the standard attachments (as Star Gap)
for name, s in CAST do
  local r = template:Clone(); r.Name = name; r:ScaleTo(1)
  for _, c in r:GetChildren() do
    if c:IsA("Accessory") or c:IsA("Shirt") or c:IsA("Pants") or c:IsA("ShirtGraphic") then c:Destroy() end
  end
  do
    local sh, pa = load(s[6][1]), load(s[6][2])
    if sh and sh:IsA("Shirt") then sh:Clone().Parent = r else report[#report + 1] = name .. " shirt failed" end
    if pa and pa:IsA("Pants") then pa:Clone().Parent = r else report[#report + 1] = name .. " pants failed" end
  end
  for _, id in s[1] do
    local a = load(id)
    if not (a and a:IsA("Accessory") and wear(r, a)) then report[#report + 1] = name .. " hair " .. id .. " failed" end
  end
  local d = r.Head:FindFirstChildOfClass("Decal") or Instance.new("Decal", r.Head)
  d.Name = "face"; d.Face = Enum.NormalId.Front; d:SetAttribute("Face0", nil)
  local fa = load(s[2])
  if fa and fa:IsA("Accessory") and wear(r, fa) then d.Texture = ""; d.Transparency = 1   -- the face accessory is the face
  else d.Texture = "rbxassetid://" .. s[2]; report[#report + 1] = name .. " face acc " .. s[2] .. " failed" end
  local bc = r:FindFirstChildOfClass("BodyColors")
  for _, k in { "HeadColor3", "LeftArmColor3", "RightArmColor3", "LeftLegColor3", "RightLegColor3", "TorsoColor3" } do bc[k] = s[3] end
  -- Light's body for everyone (zaiyh 2026-12-14: "the other characters still look wrong ... rebuild the bodies ...
  -- light is fine"): clone the MC, keep his slim torso/limbs, move this character's head (+ hair, face) onto his neck,
  -- their clothes and skin on.
  do
    local m = MC:Clone(); m.Name = name
    for _, c in m:GetChildren() do if c:IsA("Shirt") or c:IsA("Pants") or c:IsA("Accessory") or c:IsA("BodyColors") then c:Destroy() end end
    for _, c in r:GetChildren() do if c:IsA("Shirt") or c:IsA("Pants") or c:IsA("BodyColors") then c:Clone().Parent = m end end
    local h, rn, mn = r.Head, r.Torso.Neck, m.Torso.Neck
    m.Head:Destroy()
    local newcf = m.Torso.CFrame * mn.C0 * rn.C1:Inverse()
    local delta = newcf * h.CFrame:Inverse()
    for _, acc in r:GetChildren() do
      if acc:IsA("Accessory") then acc.Handle.CFrame = delta * acc.Handle.CFrame; acc.Parent = m end
    end
    h.CFrame = newcf; h.Parent = m; mn.Part1 = h; mn.C1 = rn.C1
    for _, d in m:GetDescendants() do if d:IsA("Motor6D") then d:SetAttribute("RestC0", nil) end end
    r:Destroy(); r = m
  end
  r:ScaleTo(s[4])
  shoes(r, s[7])
  for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
  r.Parent = out
  task.wait()
end
out.Parent = SS
return (#report == 0 and "all items loaded" or table.concat(report, "\n")) .. " | " .. #out:GetChildren() .. " cast"
