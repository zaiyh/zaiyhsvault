-- Name Bell cast: real R6 avatars dressed in catalog items, worn exactly as Studio wears them (no re-tinting).
-- Run once in Studio (execute_luau with this file's text). Template = Sky Drill's Kid1 rig (has the standard
-- attachments); result: ServerStorage.NB_Cast (masters) and workspace.NB_Lineup (side-by-side check at PhotoStage).
-- Hairs: only ones that leave the eyes visible (fringes tested in a grid 2026-12-12: 14610802451, 15057924290,
-- 14610674726, 14763641985, 14318742619, 15474908416, 14806562837 hide the eyes). Items picked by eye from assets/roblox/clothing/name-bell/*.jpg (scripts/roblox/catalog_sheet.py).
local IS = game:GetService("InsertService")
local SS = game.ServerStorage
local C = Color3.fromRGB
local SKIN = { a = C(234, 184, 146), b = C(204, 142, 105), c = C(160, 104, 72), d = C(110, 72, 52), e = C(245, 205, 172) }
-- name = { shirt, pants, { accessories }, face texture id, skin, scale }
local CAST = {
  Me     = { 92491115349196, 11199196921, { 14513397567 }, "106784400879270", SKIN.a, 0.78 },
  Mum    = { 1586270282, 71500800996655, { 14703995075 }, "629933140", SKIN.a, 1.0 },
  Mayor  = { 17621602445, 13891359601, { 5029259191, 140354436749422 }, "150070305", SKIN.e, 1.06 },
  Guard1 = { 14380567615, 18512730915, { 18541092359 }, "209715003", SKIN.c, 1.1 },
  Guard2 = { 14380567615, 18512730915, { 17674829690 }, "209715003", SKIN.b, 1.1 },
  Pell   = { 336332099, 87997703785715, { 124681243984347, 103970674901498 }, "14030506", SKIN.b, 0.98 },
  Tam    = { 4994984801, 80809343055136, { 14569349472 }, "4635943840", SKIN.b, 1.08 },
  -- the twelve hidden kids are Tam + K1..K11 (ragged peasant clothes, they live in the tower)
  K1  = { 107141539385174, 16449143448, { 14569352444 }, "4635943840", SKIN.a, 0.74 },
  K2  = { 7180893355, 87997703785715, { 14513398862 }, "629933140", SKIN.c, 0.72 },
  K3  = { 6780777119, 11164870412, { 14618896278 }, "150070305", SKIN.e, 0.76 },
  K4  = { 219257307, 123516625687997, { 14331146669 }, "106784400879270", SKIN.b, 0.7 },
  K5  = { 595225271, 80809343055136, { 14513395948 }, "209715003", SKIN.d, 0.8 },
  K6  = { 17396754292, 11199196921, { 14342841287 }, "629933140", SKIN.e, 0.72 },
  K7  = { 527443748, 16449143448, { 14629879440 }, "14030506", SKIN.a, 0.78 },
  K8  = { 123879478042004, 6354615869, { 15748990308 }, "4635943840", SKIN.c, 0.74 },
  K9  = { 3205140378, 87997703785715, { 14354592353 }, "150070305", SKIN.b, 0.8 },
  K10 = { 77317482485147, 11164870412, { 14354590833 }, "106784400879270", SKIN.e, 0.7 },
  K11 = { 527443201, 123516625687997, { 14513395948 }, "209715003", SKIN.d, 0.76 },
  -- townsfolk at the ringing
  T1  = { 111926664256363, 135641858733564, { 14331146669 }, "629933140", SKIN.a, 1.0 },
  T2  = { 12497636471, 11199196921, { 18358376553 }, "14030506", SKIN.b, 1.02 },
  T3  = { 139025107101381, 12639275448, { 16220013424 }, "4635943840", SKIN.c, 0.98 },
  T4  = { 7467445048, 16449143448, { 14500811039 }, "150070305", SKIN.e, 1.04 },
  T5  = { 4894173037, 71500800996655, { 14354592353 }, "106784400879270", SKIN.d, 0.97 },
  T6  = { 16741401969, 87997703785715, { 15528179224 }, "209715003", SKIN.a, 1.05 },
  T7  = { 12639274053, 12639275448, { 14629879440 }, "629933140", SKIN.b, 0.96 },
  T8  = { 4662328290, 80809343055136, { 122399223678023 }, "4635943840", SKIN.c, 1.0 },
  T9  = { 8633048915, 6354615869, { 16974698059 }, "14030506", SKIN.e, 0.98 },
  T10 = { 80474411802153, 11164870412, { 15209029728 }, "150070305", SKIN.b, 1.03 },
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

-- seat an accessory the way AddAccessory does (know-how: R6 rigs in Edit need it done by hand)
local function wear(r, acc)
  acc = acc:Clone()
  for _, d in acc:GetDescendants() do if d:IsA("LuaSourceContainer") then d:Destroy() end end
  local h = acc:FindFirstChild("Handle"); if not h then return false end
  local ha = h:FindFirstChildOfClass("Attachment")
  local part, ba
  if ha then
    for _, p in r:GetChildren() do if p:IsA("BasePart") and p:FindFirstChild(ha.Name) then part, ba = p, p[ha.Name] end end
  end
  for _, w in h:GetChildren() do if w:IsA("JointInstance") or w:IsA("WeldConstraint") then w:Destroy() end end
  local w = Instance.new("Weld"); w.Name = "AccessoryWeld"
  if ba then
    w.Part0 = part; w.C0 = ba.CFrame; w.C1 = ha.CFrame
  else                                    -- legacy hat: AttachmentPoint on the head top
    w.Part0 = r.Head; w.C0 = CFrame.new(0, r.Head.Size.Y / 2, 0); w.C1 = acc.AttachmentPoint
  end
  w.Part1 = h; w.Parent = h
  h.CFrame = w.Part0.CFrame * w.C0 * w.C1:Inverse(); h.Anchored = true; h.CanCollide = false
  acc.Parent = r
  return true
end

local template = workspace.Actors.Kid1
local out = SS:FindFirstChild("NB_Cast"); if out then out:Destroy() end
out = Instance.new("Folder"); out.Name = "NB_Cast"
local report = {}
for name, s in CAST do
  local r = template:Clone(); r.Name = name; r:ScaleTo(1)
  for _, c in r:GetChildren() do
    if c:IsA("Accessory") or c:IsA("Shirt") or c:IsA("Pants") or c:IsA("ShirtGraphic") then c:Destroy() end
  end
  r:SetAttribute("AllAnchored", nil)
  local sh, pa = load(s[1]), load(s[2])
  if sh and sh:IsA("Shirt") then sh:Clone().Parent = r else report[#report + 1] = name .. " shirt " .. s[1] .. " failed" end
  if pa and pa:IsA("Pants") then pa:Clone().Parent = r else report[#report + 1] = name .. " pants " .. s[2] .. " failed" end
  for _, id in s[3] do
    local a = load(id)
    if not (a and a:IsA("Accessory") and wear(r, a)) then report[#report + 1] = name .. " accessory " .. id .. " failed" end
  end
  local d = r.Head:FindFirstChildOfClass("Decal") or Instance.new("Decal", r.Head)
  d.Name = "face"; d.Face = Enum.NormalId.Front; d.Texture = "rbxassetid://" .. s[4]; d:SetAttribute("Face0", nil)
  local bc = r:FindFirstChildOfClass("BodyColors")
  for _, k in { "HeadColor3", "LeftArmColor3", "RightArmColor3", "LeftLegColor3", "RightLegColor3", "TorsoColor3" } do bc[k] = s[5] end
  r:ScaleTo(s[6])
  for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
  r.Parent = out
  task.wait()
end
out.Parent = SS
return #report == 0 and "all items loaded" or table.concat(report, "\n")
