-- Candles cast (2026-12-27): real catalog hair, faces and clothes on the approved slim R6 body (store model 121668746979782, inserted as ServerStorage.CA_BodySource).
-- Same recipe as Class Photo's cast.luau. Things we build ourselves (apron, shawl, skirts, cuffs, pyjama trim) hang on a body part through the attribute "On". Result: ServerStorage.CA_Cast.
local IS, SS, C = game:GetService("InsertService"), game.ServerStorage, Color3.fromRGB
local UNI, UNI2, TROUSERS, KID = 6916484999, 6543259303, 17830804174, 0.75
local L, M, T, D = C(234, 184, 146), C(203, 142, 104), C(254, 203, 153), C(86, 66, 54)   -- each face texture's own skin
local FAM, TOWN, FOLK = C(255, 218, 188), C(234, 184, 146), C(235, 187, 151)
local GREY, WHITE, YEL = C(186, 184, 180), C(244, 240, 230), C(246, 196, 52)
local SHELL = 115289243530781                                                      -- the plain face shell the drawn town faces sit on
local function id(n) return "rbxassetid://" .. n end
-- name = { hair and add-ons, face, skin, scale, shirt, trousers, hair tint, first face picture, body colour under the shirt, leg colour }
local CAST = {
  Boy = { { 15477920750 }, 14226589040, L, KID, 6163923294, TROUSERS },
  BoyPJ = { { 15477920750 }, 14226589040, L, KID, nil, nil, nil, nil, C(216, 196, 166), C(216, 196, 166) },
  BoyGown = { { 15477920750 }, 14226589040, L, KID, nil, nil, nil, nil, C(216, 196, 166), C(216, 196, 166) },
  Mum = { { 14354590833 }, 11118612057, FAM, 1, 6074375118, nil, nil, id(86639850596308), WHITE, C(150, 84, 70) },
  Baker = { { 14806562837, 86095903432829 }, SHELL, FOLK, 1.02, 8770969009, 12858190817, GREY, id(103199512978475), WHITE },
  Gran = { { 14354590833 }, 17813982336, C(250, 208, 172), 0.93, 6192745541, nil, C(214, 212, 210), nil, WHITE, C(98, 84, 110) },
  F1 = { { 15210241346 }, 14226589040, L, KID, 15133391682, TROUSERS }, F2 = { { 14376846168 }, 14226589040, L, KID, 715110669, TROUSERS },
  N1 = { { 15341429196 }, 17813982336, C(250, 208, 172), 1, 7671851907, 12858190817, nil, nil, WHITE }, N2 = { { 15535097701 }, SHELL, FOLK, 1.02, 6588911840, 12858190817, nil, id(98616603794804), WHITE },
  Dad = { { 14318742619 }, SHELL, FOLK, 1.02, 7533318872, 12858190817, nil, id(98616603794804), WHITE }, Mother = { { 14618896278 }, 11118612057, FAM, 0.98, 5392411376, nil, nil, id(90538906879487), WHITE, C(104, 128, 98) },
  Old = { { 15535097701 }, SHELL, FOLK, 0.98, 6204422783, 12858190817, GREY, id(81792705787616), WHITE }, Woman = { { 15051708271 }, 14226605179, M, 1, 7195070127, 12858190817, nil, nil, C(38, 56, 48) },
}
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
-- pieces we build: one Model per body part ("On"), sizes at scale 1, off = from the part's middle (front is -Z)
local V, CF, ANG, rad = Vector3.new, CFrame.new, CFrame.Angles, math.rad
local function on(r, part, name, size, off, col, mat, shape)
  local g = r:FindFirstChild("Wear " .. part); if not g then g = Instance.new("Model"); g.Name = "Wear " .. part; g:SetAttribute("On", part); g.Parent = r end
  local p = Instance.new(shape == "wedge" and "WedgePart" or "Part"); if shape and shape ~= "wedge" then p.Shape = shape end; p.Name = name; p.Size = size; p.CFrame = r[part].CFrame * off; p.Color = col; p.Material = mat or Enum.Material.SmoothPlastic
  p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth; p.Anchored = true; p.CanCollide = false; p.Parent = g; return p
end
local function prop(r, part, name, off, k, only)                                   -- one of the Blender props worn on a body part
  local m = SS.CA_Props[name]:Clone(); if only then for _, d in m:GetDescendants() do if d:IsA("BasePart") and not d.Name:find("^" .. only .. "__") then d:Destroy() end end end
  m.WorldPivot = CF(); if only then m.WorldPivot = CF(only == "hat" and -1.7 or 0, 0, 0) end; m:ScaleTo(k); m:PivotTo(r[part].CFrame * off); m:SetAttribute("On", part); m.Name = "Wear " .. name; m.Parent = r; return m
end
local function skirt(r, col, trim, long)                                            -- four flared panels: the legs swing inside
  local t = r.Torso.Size; local h = long and 1.86 or 1.5
  for _, a in { 0, 90, 180, 270 } do local side = a % 180 ~= 0; local w, d = side and t.Z or t.X, side and t.X or t.Z
    on(r, "Torso", "Skirt", V(w + 0.42, h, 0.1), CF(0, -t.Y / 2 + 0.06, 0) * ANG(0, rad(a), 0) * CF(0, -h / 2, -d / 2 - (side and 0.02 or 0.16)) * ANG(rad(side and -7 or -25), 0, 0) * CF(0, 0, -0.02), col); on(r, "Torso", "Hem", V(w + 0.44, 0.12, 0.12), CF(0, -t.Y / 2 + 0.06, 0) * ANG(0, rad(a), 0) * CF(0, -h / 2, -d / 2 - (side and 0.02 or 0.16)) * ANG(rad(side and -7 or -25), 0, 0) * CF(0, -h / 2 + 0.1, -0.02), trim) end
  on(r, "Torso", "Band", V(t.X + 0.08, 0.2, t.Z + 0.08), CF(0, -t.Y / 2 + 0.06, 0), trim)
end
local DRESS = {
  Mum = function(r) local KNIT, FAB, t = C(232, 188, 96), Enum.Material.Fabric, r.Torso.Size   -- a plain knit cardigan: the catalog one stretched into wood grain
    for _, s in { -1, 1 } do on(r, "Torso", "Cardigan", V(t.X * 0.3, t.Y + 0.02, t.Z + 0.12), CF(s * (t.X * 0.35 + 0.03), 0, 0), KNIT, FAB) end; on(r, "Torso", "Cardigan back", V(t.X, t.Y, 0.08), CF(0, 0, t.Z / 2 + 0.03), KNIT, FAB)
    for _, n in { "Left Arm", "Right Arm" } do local a = r[n].Size; on(r, n, "Sleeve", V(a.X + 0.07, a.Y - 0.5, a.Z + 0.07), CF(0, 0.27, 0), KNIT, FAB) end; for _, n in { "Left Arm", "Right Arm" } do local a = r[n].Size; on(r, n, "Cuff", V(a.X + 0.12, 0.42, a.Z + 0.12), CF(0, -a.Y / 2 + 0.42, 0), WHITE); on(r, n, "Hand", V(a.X + 0.02, 0.22, a.Z + 0.02), CF(0, -a.Y / 2 + 0.1, 0), FAM) end end,
  Gran = function(r) skirt(r, C(98, 84, 110), C(76, 64, 88), true); local t, LIL = r.Torso.Size, C(178, 154, 204)
    on(r, "Torso", "Shawl", V(t.X + 0.16, 0.5, t.Z + 0.2), CF(0, t.Y / 2 - 0.2, 0), LIL); for _, s in { -1, 1 } do on(r, "Torso", "Shawl end", V(0.5, 1.15, 0.1), CF(s * 0.36, 0.1, -t.Z / 2 - 0.11) * ANG(0, 0, rad(s * 24)), LIL:Lerp(C(120, 96, 150), 0.12)); local n = s < 0 and "Left Arm" or "Right Arm"; local a = r[n].Size; on(r, n, "Shawl arm", V(a.X + 0.12, 0.8, a.Z + 0.14), CF(0, a.Y / 2 - 0.36, 0), LIL) end
    on(r, "Torso", "Brooch", V(0.2, 0.2, 0.08), CF(0, 0.42, -t.Z / 2 - 0.18), C(206, 160, 72)) end,
  Baker = function(r) local t = r.Torso.Size; local AP = C(240, 238, 230); on(r, "Torso", "Belly", V(t.X * 0.92, t.Y * 0.8, 0.62), CF(0, -0.3, -t.Z / 2 - 0.04), AP).Shape = Enum.PartType.Block
    on(r, "Torso", "Bib", V(t.X * 0.7, 0.7, 0.1), CF(0, 0.42, -t.Z / 2 - 0.06), AP); on(r, "Torso", "Apron", V(t.X + 0.06, 1.5, 0.1), CF(0, -t.Y / 2 - 0.7, -t.Z / 2 - 0.26) * ANG(rad(-3), 0, 0), AP); on(r, "Torso", "Pocket", V(0.8, 0.5, 0.06), CF(0, -t.Y / 2 - 0.35, -t.Z / 2 - 0.34) * ANG(rad(-3), 0, 0), AP:Lerp(C(150, 140, 120), 0.2)); on(r, "Torso", "Bib seam", V(t.X * 0.7, 0.05, 0.03), CF(0, 0.62, -t.Z / 2 - 0.12), AP:Lerp(C(150, 140, 120), 0.45)); for i, q in { { -0.42, 0.22, 0.3 }, { 0.3, -0.3, 0.22 }, { 0.5, 0.28, 0.16 } } do on(r, "Torso", "Jam " .. i, V(0.02, q[3], q[3]), CF(q[1], q[2], -t.Z / 2 - 0.365) * ANG(0, rad(90), 0), C(228, 166, 164), nil, Enum.PartType.Cylinder) end; on(r, "Torso", "Tie", V(t.X + 0.1, 0.16, t.Z + 0.1), CF(0, -t.Y / 2 + 0.16, 0), AP:Lerp(C(150, 140, 120), 0.15))
    for _, s in { -1, 1 } do on(r, "Torso", "Strap", V(0.16, 0.5, 0.08), CF(s * 0.5, t.Y / 2 - 0.24, -t.Z / 2 - 0.03), AP) end end,
  Boy = function(r) local PAPER = C(246, 240, 224)                                  -- a paper crown over the hair: eight flat panels, each with a folded point
    for i = 0, 7 do local a = CF(0, 0.9, 0) * ANG(0, rad(i * 45), 0) * CF(0, 0, -0.72); on(r, "Head", "Crown", V(0.61, 0.32, 0.04), a, PAPER)
      for _, s in { 0, 180 } do on(r, "Head", "Point", V(0.04, 0.3, 0.27), a * CF(s == 0 and -0.135 or 0.135, 0.31, 0) * ANG(0, rad(s == 0 and 90 or -90), 0), PAPER, nil, "wedge") end end end,
  Old = function(r) prop(r, "Torso", "ca_party", CF(-0.42, 0.28, -r.Torso.Size.Z / 2 - 0.06) * CF(-1.8, -0.75, 0), 1, "rosette"); local d = on(r, "Torso", "Ninety three", V(0.56, 0.42, 0.03), CF(-0.42, 0.28, -r.Torso.Size.Z / 2 - 0.2), C(250, 246, 236)); local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Front; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 160; g.LightInfluence = 1; g.Parent = d; local l = Instance.new("TextLabel"); l.Size = UDim2.fromScale(1, 1); l.BackgroundTransparency = 1; l.Text = "93"; l.TextScaled = true; l.Font = Enum.Font.LuckiestGuy; l.TextColor3 = C(150, 36, 40); l.Parent = g end,
  BoyPJ = function(r) local t, RED = r.Torso.Size, C(176, 40, 40); local PJ = C(232, 222, 202)
    for _, s in { -1, 1 } do on(r, "Torso", "Collar", V(0.61, 0.21, 0.07), CF(s * t.X * 0.17, t.Y * 0.4, -t.Z / 2 - 0.02) * ANG(0, 0, rad(s * 38)), RED); local n = s < 0 and "Left Arm" or "Right Arm"; local a = r[n].Size; on(r, n, "Cuff", V(a.X + 0.07, 0.19, a.Z + 0.07), CF(0, -a.Y * 0.36, 0), RED); on(r, n, "Hand", V(a.X + 0.03, a.Y * 0.1, a.Z + 0.03), CF(0, -a.Y * 0.455, 0), L) end
    on(r, "Torso", "Placket", V(0.1, t.Y * 0.8, 0.05), CF(0, -0.1, -t.Z / 2 - 0.01), RED); for k = 0, 2 do on(r, "Torso", "Button", V(0.07, 0.17, 0.17), CF(0, 0.4 - k * 0.56, -t.Z / 2 - 0.06) * ANG(0, rad(90), 0), C(240, 236, 224), nil, Enum.PartType.Cylinder) end
    on(r, "Torso", "Pocket", V(0.48, 0.48, 0.07), CF(-t.X * 0.27, 0.16, -t.Z / 2 - 0.02), PJ:Lerp(RED, 0.12)); on(r, "Torso", "Pocket edge", V(0.5, 0.08, 0.08), CF(-t.X * 0.27, 0.4, -t.Z / 2 - 0.03), RED) end,
  BoyGown = function(r) local t, G, EDGE, FAB = r.Torso.Size, C(178, 44, 46), C(124, 28, 34), Enum.Material.Fabric                 -- a dark red dressing gown over the pyjamas: he is always the red one
    for _, s in { -1, 1 } do on(r, "Torso", "Gown", V(t.X * 0.4, t.Y + 0.02, t.Z + 0.12), CF(s * (t.X * 0.3 + 0.03), 0, 0), G, FAB); on(r, "Torso", "Lapel", V(0.26, 1.3, 0.08), CF(s * t.X * 0.17, 0.36, -t.Z / 2 - 0.09) * ANG(0, 0, rad(s * 15)), EDGE, FAB)
      local n = s < 0 and "Left Arm" or "Right Arm"; local a = r[n].Size; on(r, n, "Sleeve", V(a.X + 0.08, a.Y - 0.42, a.Z + 0.08), CF(0, 0.22, 0), G, FAB); on(r, n, "Cuff", V(a.X + 0.14, 0.3, a.Z + 0.14), CF(0, -a.Y / 2 + 0.36, 0), EDGE, FAB); on(r, n, "Hand", V(a.X + 0.03, 0.2, a.Z + 0.03), CF(0, -a.Y / 2 + 0.1, 0), L)
      local l = s < 0 and "Left Leg" or "Right Leg"; local z = r[l].Size; on(r, l, "Gown skirt", V(z.X + 0.08, 0.95, z.Z + 0.12), CF(0, z.Y / 2 - 0.47, 0), G, FAB) end
    on(r, "Torso", "Gown back", V(t.X + 0.02, t.Y, 0.1), CF(0, 0, t.Z / 2 + 0.03), G, FAB); on(r, "Torso", "Belt", V(t.X + 0.18, 0.26, t.Z + 0.2), CF(0, -t.Y / 2 + 0.36, 0), EDGE, FAB); on(r, "Torso", "Belt end", V(0.2, 0.8, 0.08), CF(0.2, -t.Y / 2 + 0.05, -t.Z / 2 - 0.16) * ANG(0, 0, rad(8)), EDGE, FAB) end,
}
local function dress(r, name, s) local f = DRESS[name]; if f then f(r) end
  if name == "Baker" then prop(r, "Head", "ca_cap", CF(0, 0.6, 0.04), 1.12) end
  if name == "F1" or name == "F2" or name == "Gran" then prop(r, "Head", "ca_party", CF(name == "F1" and 0.12 or -0.1, 0.56, 0) * ANG(0, 0, rad(name == "F1" and -9 or 9)), name == "Gran" and 0.8 or 1, "hat") end end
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
  if s[9] then bc.TorsoColor3, bc.LeftArmColor3, bc.RightArmColor3 = s[9], s[9], s[9] end; if s[10] then bc.LeftLegColor3, bc.RightLegColor3 = s[10], s[10] end
  for _, p in r:GetChildren() do if p:IsA("BasePart") then p.Color = ({ Torso = s[9], ["Left Arm"] = s[9], ["Right Arm"] = s[9], ["Left Leg"] = s[10], ["Right Leg"] = s[10] })[p.Name] or s[3]; p.Anchored = true; p.CanCollide = false end end; r.HumanoidRootPart.Transparency = 1
  for k, cls in { [5] = "Shirt", [6] = "Pants" } do if s[k] then local x = load(s[k]); if x and x:IsA(cls) then x:Clone().Parent = r else table.insert(report, name .. " " .. cls .. " " .. s[k] .. " failed") end end end
  for i, id in s[1] do local x = load(id); local w = x and x:IsA("Accessory") and wear(r, x)
    if w then w.Name = i == 1 and "Hair" or "Extra" .. i else table.insert(report, name .. " accessory " .. id .. " failed") end
    if w and id == 86095903432829 then w.Handle.CFrame *= CFrame.new(0, -0.27, -0.02); w.Handle.AccessoryWeld.C0 = r.Head.CFrame:ToObjectSpace(w.Handle.CFrame) end   -- moustache under the nose of this face
    if w and name == "Old" and i == 1 then w.Handle.CFrame *= CFrame.new(0, 0.2, 0.04); w.Handle.AccessoryWeld.C0 = r.Head.CFrame:ToObjectSpace(w.Handle.CFrame) end   -- his fringe off his eyes
    if w and s[7] then for _, sa in w.Handle:GetChildren() do if sa:IsA("SurfaceAppearance") then sa:Destroy() end end
      if w.Handle:IsA("MeshPart") then w.Handle.TextureID = "" else w.Handle:FindFirstChildOfClass("SpecialMesh").TextureId = "" end; w.Handle.Color = s[7] end end
  local f = load(s[2]); local w = f and f:IsA("Accessory") and wear(r, f); if w then w.Name = "Face"; w.Handle.Color = s[2] == SHELL and C(255, 255, 255) or s[3]; if s[8] then if w.Handle:IsA("MeshPart") then w.Handle.TextureID = s[8] else w.Handle:FindFirstChildOfClass("SpecialMesh").TextureId = s[8] end end else table.insert(report, name .. " face " .. s[2] .. " failed") end
  dress(r, name, s)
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
for i, n in names do local m = out[n]:Clone(); m.Parent = lu; local row = math.floor((i - 1) / 7); m:PivotTo(CFrame.new(1000 + ((i - 1) % 7 - 3) * 4, 3 * CAST[n][4] + row * 6, row * 0.5)) end
return (#report == 0 and "all items loaded" or table.concat(report, "; ")) .. " | " .. #out:GetChildren() .. " cast"
