-- The Well cast (from the Name Bell cast script): real R6 avatars dressed in catalog items, worn exactly as Studio wears them (no re-tinting).
-- Run once in Studio (execute_luau with this file's text). Template = Sky Drill's Kid1 rig (has the standard
-- attachments); result: ServerStorage.NB_Cast (masters) and workspace.NB_Lineup (side-by-side check at PhotoStage).
-- Hairs: only ones that leave the eyes visible (fringes tested in a grid 2026-12-12: 14610802451, 15057924290,
-- 14610674726, 14763641985, 14318742619, 15474908416, 14806562837 hide the eyes). Items picked by eye from assets/roblox/clothing/well/*.jpg (scripts/roblox/catalog_sheet.py).
local IS = game:GetService("InsertService")
local SS = game.ServerStorage
local C = Color3.fromRGB
local SKIN = { a = C(234, 184, 146), b = C(204, 142, 105), c = C(160, 104, 72), d = C(110, 72, 52), e = C(245, 205, 172) }
-- name = { shirt, pants, { accessories }, face texture id, skin, scale }
local CAST = {
  -- the narrator (12, "little bee"): green peasant tunic, brown messy hair that leaves the eyes clear
  Me     = { 11141846995, 11141442758, { 14574281050 }, "106784400879270", SKIN.a, 0.78 },
  -- Gran: brown shawl over white blouse, long brown skirt, white middle-part bob (the bun items float as two balls)
  Gran   = { 6867116931, 13950056216, { 14414370671 }, "629933140", SKIN.e, 0.96 },
  -- Tom (15, a year under the well): pale grubby shirt, dark trousers, shaggy hair
  Tom    = { 5700087366, 16449143448, { 14569352444 }, "4635943840", SKIN.b, 0.86 },
  -- Ned (12, Tom's little brother): brown jumper, brown trousers
  Ned    = { 78140228962146, 6922991645, { 15210241346 }, "4635943840", SKIN.c, 0.76 },
  -- the baker who asks about the winter
  Baker  = { 126897019260458, 12535554936, { 14331146669 }, "14030506", SKIN.a, 1.04 },
  -- villagers on the green (Name Bell's checked townsfolk items, new combinations)
  V1 = { 111926664256363, 13950056216, { 14354592353 }, "629933140", SKIN.b, 1.0 },
  V2 = { 12497636471, 6922991645, { 18358376553 }, "14030506", SKIN.c, 1.02 },
  V3 = { 139025107101381, 12639275448, { 16220013424 }, "4635943840", SKIN.a, 0.98 },
  V4 = { 7467445048, 16449143448, { 14500811039 }, "150070305", SKIN.d, 1.04 },
  V5 = { 4894173037, 71500800996655, { 15528179224 }, "106784400879270", SKIN.e, 0.97 },
  V6 = { 16741401969, 87997703785715, { 14629879440 }, "209715003", SKIN.b, 1.05 },
  V7 = { 12639274053, 11141442758, { 122399223678023 }, "629933140", SKIN.c, 0.96 },
  V8 = { 4662328290, 80809343055136, { 16974698059 }, "4635943840", SKIN.a, 1.0 },
  -- the other 13-year-olds on Asking Day
  K1 = { 107141539385174, 16449143448, { 14354590833 }, "4635943840", SKIN.a, 0.76 },
  K2 = { 7180893355, 87997703785715, { 14513398862 }, "629933140", SKIN.c, 0.75 },
  K3 = { 6780777119, 11164870412, { 14618896278 }, "150070305", SKIN.e, 0.77 },
  K4 = { 595225271, 80809343055136, { 14513395948 }, "209715003", SKIN.d, 0.78 },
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

local template = SS.NB_Cast.Me   -- a Name Bell rig: R6 with the standard attachments (Sky Drill Kid1 is gone)
local out = SS:FindFirstChild("WL_Cast"); if out then out:Destroy() end
out = Instance.new("Folder"); out.Name = "WL_Cast"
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
