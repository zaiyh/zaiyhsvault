-- Back Row cast (zaiyh 2026-12-14): MC = Light model #2 (L3ap's Lab 121668746979782, its third, clean R6 version: no
-- apple, no notebook), his own outfit. EVERY student wears his uniform (the model's own Shirt + Pants); girls swap the
-- pants for a dark pleated skirt. Delinquents: same uniform, bleached catalog hair. Teacher: grey suit, older man.
-- Catalog items worn exactly as Studio wears them (no re-tinting). Picked by eye from assets/roblox/clothing/back-row/*.jpg.
-- Needs ServerStorage.BR_MC_Light (insert_asset 121668746979782). Result: ServerStorage.BR_Cast (masters, anchored).
local IS = game:GetService("InsertService")
local SS = game.ServerStorage
local C = Color3.fromRGB
local SKIN = { a = C(240, 200, 166), b = C(226, 182, 146), c = C(204, 150, 112), e = C(248, 214, 184) }
local FACE = { "106784400879270", "4635943840", "629933140", "150070305", "209715003" }
local SKIRT = { 7152900178, 6929138450 }
-- name = { hair ids, face, skin, scale, girl?, shirt/pants override }
-- faces: catalog anime face accessories (zaiyh 2026-12-14: "the faces are boring especially on Hana"; he likes the MC's
-- Light face, which is painted on his mesh head). Picked from assets/roblox/clothing/back-row/faces.jpg; skin set to
-- match each face's own skin tone.
local CAST = {
  Hana = { { 14629878137 }, 127172845434228, SKIN.e, 0.98, true },
  Ryo  = { { 14610424896 }, 15986197604, SKIN.b, 1.04 },
  RyoA = { { 15519715774 }, 125006124328177, SKIN.b, 1.0 },
  RyoB = { { 16103497571 }, 72034962962368, SKIN.b, 1.02 },
  Teacher = { { 14500811039 }, 103384475871823, SKIN.b, 1.04, false, { 101279724212408, 10075382242 } },
  S1 = { { 12868076121 }, 17090575533, SKIN.b, 1.0 }, S2 = { { 14569349472 }, 16430891736, SKIN.c, 1.0 },
  S3 = { { 14513397567 }, 104892814120322, SKIN.b, 0.98 }, S4 = { { 15013143437 }, 128335015218133, SKIN.b, 1.02 },
  S5 = { { 15210231639 }, 100885757399628, SKIN.b, 1.0 }, S6 = { { 14574281050 }, 17090575533, SKIN.b, 1.0 },
  G1 = { { 15742900777 }, 16201565856, SKIN.b, 0.97, true }, G2 = { { 16004976961 }, 121310485804040, SKIN.b, 0.97, true },
  G3 = { { 14596901216 }, 15977249665, SKIN.b, 0.96, true }, G4 = { { 15579107392 }, 72585260411631, SKIN.a, 0.97, true },
  G5 = { { 14608011867 }, 16201565856, SKIN.b, 0.97, true },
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

local out = SS:FindFirstChild("BR_Cast"); if out then out:Destroy() end
out = Instance.new("Folder"); out.Name = "BR_Cast"
local report = {}

-- MC: the clean version of the Light model; rebuild the missing Neck + Left Shoulder so R6Actions can pose him
do
  local src
  for _, m in SS.BR_MC_Light:GetChildren() do
    if m:IsA("Model") and m:FindFirstChildOfClass("Humanoid") and not m:FindFirstChild("Apple", true) and not m:FindFirstChild("Death Note", true) then src = m end
  end
  assert(src, "no clean Light version")
  local r = src:Clone(); r.Name = "MC"
  for _, d in r:GetDescendants() do if d:IsA("ManualWeld") and d.Name:find("Terrain") then d:Destroy() end end
  local T = r.Torso
  local function motor(name, p1, c0)
    if T:FindFirstChild(name) then return end
    local m = Instance.new("Motor6D"); m.Name = name; m.Part0 = T; m.Part1 = p1; m.C0 = c0
    m.C1 = p1.CFrame:Inverse() * T.CFrame * c0   -- keep the part where the model has it
    m.Parent = T
  end
  motor("Neck", r.Head, CFrame.new(0, 1, 0, -1, 0, 0, 0, 0, 1, 0, 1, 0))
  motor("Left Shoulder", r["Left Arm"], CFrame.new(-1, 0.5, 0, 0, 0, -1, 0, 1, 0, 1, 0, 0))
  motor("Right Shoulder", r["Right Arm"], CFrame.new(1, 0.5, 0, 0, 0, 1, 0, 1, 0, -1, 0, 0))
  r.PrimaryPart = r.HumanoidRootPart
  for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
  r.Parent = out
end
local uShirt, uPants = out.MC:FindFirstChildOfClass("Shirt"), out.MC:FindFirstChildOfClass("Pants")

local template = SS.NB_Cast.Me   -- R6 with the standard attachments (as Star Gap)
for name, s in CAST do
  local r = template:Clone(); r.Name = name; r:ScaleTo(1)
  for _, c in r:GetChildren() do
    if c:IsA("Accessory") or c:IsA("Shirt") or c:IsA("Pants") or c:IsA("ShirtGraphic") then c:Destroy() end
  end
  if s[6] then
    local sh, pa = load(s[6][1]), load(s[6][2])
    if sh and sh:IsA("Shirt") then sh:Clone().Parent = r else report[#report + 1] = name .. " shirt failed" end
    if pa and pa:IsA("Pants") then pa:Clone().Parent = r else report[#report + 1] = name .. " pants failed" end
  else
    uShirt:Clone().Parent = r
    uPants:Clone().Parent = r   -- girls too: the boys' uniform trousers (zaiyh 2026-12-14, skirts/shorts rejected)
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
    local m = out.MC:Clone(); m.Name = name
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
  if name == "Hana" then   -- clue 1: the pink hair tie on her right wrist, every shot
    local arm = r["Right Arm"]
    local t = Instance.new("Part"); t.Name = "HairTie"; t.Shape = Enum.PartType.Cylinder; t.Color = C(246, 120, 170)
    t.Size = Vector3.new(0.18, arm.Size.X * 1.08, arm.Size.Z * 1.08) * 1; t.CFrame = arm.CFrame * CFrame.new(0, -arm.Size.Y * 0.32, 0) * CFrame.Angles(0, 0, math.rad(90))
    t.Anchored = true; t.CanCollide = false; t.Parent = r
    local w = Instance.new("WeldConstraint"); w.Part0 = arm; w.Part1 = t; w.Parent = t
  end
  for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
  r.Parent = out
  task.wait()
end
out.Parent = SS
return (#report == 0 and "all items loaded" or table.concat(report, "\n")) .. " | " .. #out:GetChildren() .. " cast"
