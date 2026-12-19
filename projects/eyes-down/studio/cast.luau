-- Eyes Down cast (2026-12-19). Same build as Shield Summon's cast.luau: real catalog avatars on Light's approved slim R6
-- body (ServerStorage.BR_Cast.MC), hair/hats/glasses/backpack worn as Studio wears them, anime face accessory, classic
-- shirt + pants, 3D sneakers on everyone. Picked by eye from assets/roblox/clothing/eyes-down/*.jpg (cast.md).
-- Lineup fixes 2026-12-19: Eli's first hairs (15598031013, 14574281050) hid his eyes, Mom's (12982268340) was a top bun only (bald),
-- the lunch lady's apron shirt read as a tank top, hair under the caps swallowed them (caps alone now). Nate's first face
-- (12599169345) is one eye on a mesh: no full face to paint emotions on; A4's messy fringe hid his face.
-- Result: ServerStorage.ED_Cast (masters, anchored). Returns each face accessory's texture id for the emotion faces.
local IS = game:GetService("InsertService")
local SS = game.ServerStorage
local C = Color3.fromRGB
local SKIN = { light = C(232, 186, 150), mid = C(206, 160, 124), tan = C(178, 132, 100), deep = C(120, 84, 62) }
-- name = { accessory ids (hair, hat, glasses, backpack), face accessory, skin, scale, { shirt, pants } }
local KID, ADULT = 0.92, 1.04
local CAST = {
  Eli       = { { 15013035996, 16214901994 }, 18498700816, SKIN.light, KID, { 6735152185, 5367086289 } },         -- red hoodie, jeans, backpack; face 11118618773 hid its eyes under the fringe
  Nate      = { { 70988763550586, 116154558995840 }, 14226193665, SKIN.deep, KID, { 138990463, 5625876316 } },    -- short curly top + taper fade, round glasses, stripes (zaiyh 2026-12-19 "fix his hair": 15960396332 was curly 2/3, an add-on, bald crown)
  Kemp      = { { 14610674726, 85774643817076 }, 17813982336, SKIN.light, ADULT, { 8388976547, 6865353176 } },   -- the teacher: bun, cardigan
  Mom       = { { 14618896278 }, 11118612057, SKIN.light, 1.0, { 10972211009, 9715920598 } },                    -- Eli's face family
  LunchLady = { { 14354590833, 98919359991193 }, 14017352049, SKIN.mid, ADULT, { 7467445048, 4128128295 } },   -- bun + hairnet, apron
  OrangeMan = { { 12940175324 }, 75552351768422, SKIN.tan, ADULT, { 4053627486, 6540913552 } },    -- flannel, cap
  Guard     = { { 129057054940664 }, 78765321097866, SKIN.mid, ADULT, { 5605270349, 9190817817 } },-- hi-vis vest
  -- (S4/S6/S10 first wore crop tops 10317742714 / 5172580681 / 6168240672: wrong for middle-schoolers)
  -- extras: the class / cafeteria (S) and the townsfolk who walk eyes-down and look up at the end (A)
  S1  = { { 15474908416 }, 18685810653, SKIN.light, KID, { 8608576688, 7351815579 } },
  S2  = { { 15051708271 }, 18715740352, SKIN.light, KID, { 18828860446, 5837659420 } },
  S3  = { { 15969778187 }, 127093284283419, SKIN.tan, KID, { 5665578799, 4128128295 } },
  S4  = { { 15238215144 }, 14226605179, SKIN.mid, KID, { 11530743442, 6540913552 } },
  S5  = { { 15210241346 }, 113422997146787, SKIN.light, KID, { 1636004810, 563155009 } },
  S6  = { { 15787760720 }, 14267659991, SKIN.light, KID, { 10290628662, 9963232056 } },
  S7  = { { 15441181510 }, 72326383304482, SKIN.deep, KID, { 5068133073, 6349116204 } },
  S8  = { { 104277747192546 }, 135522617832655, SKIN.deep, KID, { 4934313943, 7395074804 } },
  S9  = { { 14318742619 }, 17508948757, SKIN.light, KID, { 1605728663, 12642201298 } },
  S10 = { { 14703995075 }, 75767910920216, SKIN.mid, KID, { 17749917393, 5824233770 } },
  A1  = { { 15535097701 }, 127093284283419, SKIN.mid, ADULT, { 6517125384, 5625876316 } },
  A2  = { { 15341429196 }, 14226589040, SKIN.light, ADULT, { 7216070573, 6865353176 } },
  A3  = { { 15474908416 }, 113422997146787, SKIN.tan, ADULT, { 8565457991, 7069584055 } },
  A4  = { { 14806562837, 85774643817076 }, 115289243530781, SKIN.light, ADULT, { 6608430071, 9340200644 } },   -- the teacher who goes quiet
}
-- body skin = the face texture's own skin (median of its bottom 15%, thumbnails 2026-12-19), so arms match the face
local SKINOF = {
  Eli = C(255, 203, 153), Nate = C(86, 66, 54), Kemp = C(255, 227, 213), Mom = C(255, 204, 153), LunchLady = C(234, 184, 146),
  OrangeMan = C(234, 184, 147), Guard = C(243, 182, 140), S1 = C(234, 184, 146), S2 = C(234, 184, 146), S3 = C(234, 184, 146),
  S4 = C(203, 142, 104), S5 = C(234, 184, 146), S6 = C(234, 184, 146), S7 = C(204, 142, 105), S8 = C(124, 92, 70),
  S9 = C(254, 203, 153), S10 = C(255, 198, 159), A1 = C(234, 184, 146), A2 = C(234, 184, 146), A3 = C(234, 184, 146), A4 = C(235, 187, 151),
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
local function wear(r, acc)   -- seat an accessory the way AddAccessory does (Shield Summon cast.luau)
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
local SHOE = load(8924757886)   -- Model "Shoe R": a sneaker sized to wrap the bottom of an R6 leg
local function shoes(r)
  if not SHOE then return end
  for _, leg in { r["Left Leg"], r["Right Leg"] } do
    local m = SHOE:Clone(); m.Name = "Shoe"
    m:ScaleTo(leg.Size.X * 1.08)
    local cf, sz2 = m:GetBoundingBox()
    m:PivotTo(leg.CFrame * CFrame.new(0, -leg.Size.Y / 2 + sz2.Y / 2 - 0.02, -0.04) * (cf:Inverse() * m:GetPivot()))
    for _, p in m:GetDescendants() do if p:IsA("BasePart") then
      p.CanCollide = false; p.Massless = true; p.Anchored = true
      local w = Instance.new("WeldConstraint"); w.Part0 = leg; w.Part1 = p; w.Parent = p
    end end
    m.Parent = r
  end
end

local out = SS:FindFirstChild("ED_Cast"); if out then out:Destroy() end
out = Instance.new("Folder"); out.Name = "ED_Cast"
local report, faces = {}, {}
local MC = SS.BR_Cast.MC
local template = SS.NB_Cast.Me
for name, s in CAST do
  local r = template:Clone(); r.Name = name; r:ScaleTo(1)
  for _, c in r:GetChildren() do if c:IsA("Accessory") or c:IsA("Shirt") or c:IsA("Pants") or c:IsA("ShirtGraphic") then c:Destroy() end end
  local sh, pa = load(s[5][1]), load(s[5][2])
  if sh and sh:IsA("Shirt") then sh:Clone().Parent = r else report[#report + 1] = name .. " shirt failed" end
  if pa and pa:IsA("Pants") then pa:Clone().Parent = r else report[#report + 1] = name .. " pants failed" end
  for _, id in s[1] do
    local a = load(id)
    if not (a and a:IsA("Accessory") and wear(r, a)) then report[#report + 1] = name .. " acc " .. id .. " failed" end
  end
  local d = r.Head:FindFirstChildOfClass("Decal") or Instance.new("Decal", r.Head)
  d.Name = "face"; d.Face = Enum.NormalId.Front
  local fa = load(s[2])
  if fa and fa:IsA("Accessory") and wear(r, fa) then
    d.Texture = ""; d.Transparency = 1
    local h = fa:FindFirstChild("Handle")
    local tex = h and (h:IsA("MeshPart") and h.TextureID or (h:FindFirstChildOfClass("SpecialMesh") and h:FindFirstChildOfClass("SpecialMesh").TextureId)) or "?"
    faces[#faces + 1] = name .. "=" .. tostring(tex) .. "@" .. fa.Name
  else d.Texture = "rbxassetid://" .. s[2]; report[#report + 1] = name .. " face acc " .. s[2] .. " failed" end
  local bc = r:FindFirstChildOfClass("BodyColors")
  local skin = SKINOF[name] or s[3]
  for _, k in { "HeadColor3", "LeftArmColor3", "RightArmColor3", "LeftLegColor3", "RightLegColor3", "TorsoColor3" } do bc[k] = skin end
  if fa and fa:IsA("Accessory") then local h = r:FindFirstChild(fa.Name) and r[fa.Name]:FindFirstChild("Handle"); if h and h:IsA("BasePart") then h.Color = skin end end
  do   -- Light's body: keep his slim torso/limbs, move this character's head (+ accessories) onto his neck
    local m = MC:Clone(); m.Name = name
    for _, c in m:GetChildren() do if c:IsA("Shirt") or c:IsA("Pants") or c:IsA("Accessory") or c:IsA("BodyColors") then c:Destroy() end end
    for _, c in r:GetChildren() do if c:IsA("Shirt") or c:IsA("Pants") or c:IsA("BodyColors") then c:Clone().Parent = m end end
    local h, rn, mn = r.Head, r.Torso.Neck, m.Torso.Neck
    m.Head:Destroy()
    local newcf = m.Torso.CFrame * mn.C0 * rn.C1:Inverse()
    local delta = newcf * h.CFrame:Inverse()
    for _, acc in r:GetChildren() do
      if acc:IsA("Accessory") then
        -- body accessories (backpack) ride the torso: re-seat them on the new body instead of moving with the head
        local w = acc.Handle:FindFirstChild("AccessoryWeld")
        if w and w.Part0 and w.Part0.Name ~= "Head" then acc.Parent = m; local p0 = m:FindFirstChild(w.Part0.Name)
          if p0 then
            local ha = acc.Handle:FindFirstChildOfClass("Attachment"); local ba = ha and p0:FindFirstChild(ha.Name)
            if ba then w.C0 = ba.CFrame end   -- Light's slimmer torso has its own BodyBackAttachment
            w.Part0 = p0; acc.Handle.CFrame = p0.CFrame * w.C0 * w.C1:Inverse()
          end
        else acc.Handle.CFrame = delta * acc.Handle.CFrame; acc.Parent = m end
      end
    end
    h.CFrame = newcf; h.Parent = m; mn.Part1 = h; mn.C1 = rn.C1
    for _, x in m:GetDescendants() do if x:IsA("Motor6D") then x:SetAttribute("RestC0", nil) end end
    r:Destroy(); r = m
  end
  r:ScaleTo(s[4])
  shoes(r)
  for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
  r.Parent = out
  task.wait()
end
out.Parent = SS
return (#report == 0 and "all items loaded" or table.concat(report, "; ")) .. " | " .. #out:GetChildren() .. " cast | faces: " .. table.concat(faces, "  ")
