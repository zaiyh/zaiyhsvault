local IDS, CLOTH = {}, {}
-- Raffle cast (written 2026-12-26 on paper; NOT YET RUN). Same way as Memory Shop: masters zaiyh approved (ServerStorage.ED_Cast)
-- re-dressed in Raffle's own drawn clothes and faces. build_all.py puts the picture ids (CLOTH, IDS) in front -> cast_built.luau.
-- Result: ServerStorage.RF_Cast. Shots scale each rig themselves. Hair, shoes and capes are judged by eye before any scene.
local SS = game:GetService("ServerStorage"); local ED = SS.ED_Cast; local C = Color3.fromRGB
local GREYH = C(178, 176, 174)
-- name = { master, clothes, first face, skin, hair colour (nil = its own), extras }
local FAIR, WARM, DEEP = C(240, 198, 164), C(228, 180, 142), C(142, 98, 72)
local BROWN = C(92, 62, 42)
local CAST = {
  Boy = { "Eli", "boy", "Boy_scared", FAIR, BROWN }, Boy_pj = { "Eli", "boy_pj", "Boy_worried", FAIR, BROWN },
  Mum = { "Mom", "mum", "Mum_hopeful", FAIR, C(74, 48, 36) }, Mum_night = { "Mom", "mum_night", "Mum_set", FAIR, C(74, 48, 36), { "Blanket" } },
  Pike = { "Kemp", "pike", "Pike_cross", WARM, C(120, 84, 58), { "Cape", "Scarf" } }, PikeHome = { "Kemp", "pike_gown", "Pike_cheerful", WARM, C(120, 84, 58), { "Scarf" } },
  Kid1 = { "S9", "kid", "Kid1_calm", WARM, C(110, 76, 50), { "Cape" } }, Kid2 = { "S2", "kid", "Kid2_calm", WARM, C(110, 76, 50), { "Cape" } },
  Kid1_pj = { "S9", "kid_pj", "Kid1_curious", WARM, C(110, 76, 50) }, Kid2_pj = { "S2", "kid_pj", "Kid2_curious", WARM, C(110, 76, 50) },
  RaffleMan = { "A4", "raffleman", "RaffleMan_show", WARM, C(60, 50, 44), { "Hat" } }, School = { "Nate", "town", "School_sly", DEEP, nil, { "Cape" } }, Child = { "S2", "kid", "Child_worried", FAIR, C(56, 44, 40), { "Cape" } },
  Win1 = { "A1", "win1", "Win_solemn", FAIR, C(80, 60, 44) }, Win2 = { "S10", "win2", "Win_solemn", FAIR, C(150, 116, 70) }, Big = { "S3", "big", "Win_solemn", FAIR, C(110, 80, 52) }, Small = { "S2", "small", "Small_worried", FAIR, C(158, 122, 76) },
  TownA = { "S5", "town", "TownA_calm", WARM, nil, { "Cape", "Blanket" } }, TownB = { "S10", "town2", "TownB_calm", DEEP, nil, { "Cape", "Blanket" } }, TownC = { "S1", "town", "TownC_calm", FAIR, GREYH, { "Cape", "Blanket" } },
}
local GREY, PLUM = C(116, 121, 128), C(116, 56, 98)
local function isHair(a) return a:IsA("Accessory") and (a.AccessoryType == Enum.AccessoryType.Hair or a.Name:lower():find("hair") ~= nil) end
local function add(r, to, name, size, off, col, mat, shape)
  local q = Instance.new("Part"); q.Name = name; q.Anchored = true; q.CanCollide = false; q.CanQuery = false; if shape then q.Shape = shape end; q.Size = size; q.Color = col; q.Material = mat or Enum.Material.Fabric; q.CFrame = r[to].CFrame * off; q.Parent = r
  local w = Instance.new("Weld"); w.Part0 = r[to]; w.Part1 = q; w.C0 = off; w.Parent = q; return q
end
local CF, ANG, rad, V = CFrame.new, CFrame.Angles, math.rad, Vector3.new
local EXTRA = {
  Cape = function(r)                                                            -- four flared panels from the ribs to above the knee, and a yoke over the shoulders
    for _, a in ipairs({ 0, 90, 180, 270 }) do local side = a % 180 ~= 0; add(r, "Torso", "CapePanel", V(side and 1.5 or 2.5, 1.9, 0.12), ANG(0, rad(a), 0) * CF(0, -0.95, side and -1.16 or -0.68) * ANG(rad(9), 0, 0), GREY) end
    add(r, "Torso", "CapeYoke", V(2.2, 0.34, 1.2), CF(0, 0.9, 0), GREY)
  end,
  Scarf = function(r) add(r, "Torso", "Scarf", V(0.4, 1.36, 1.36), CF(0, 1.02, 0) * ANG(0, 0, rad(90)), PLUM, nil, Enum.PartType.Cylinder); add(r, "Torso", "ScarfTail", V(0.38, 1.3, 0.12), CF(0.45, 0.3, -0.78), PLUM) end,
  Blanket = function(r) local i = #r.Name % 3 + 1; local col = ({ C(150, 130, 124), C(120, 134, 150), C(166, 160, 140) })[i]; add(r, "Torso", "Blanket", V(2.4, 1.9, 0.16), CF(0, 0, 0.66) * ANG(rad(-5), 0, 0), col); for _, s in ipairs({ -1, 1 }) do add(r, "Torso", "Blanket", V(0.7, 1.7, 1.36), CF(s * 0.9, 0.24, 0) , col) end end,
  Hat = function(r) local h = SS.RF_Props.raffle_tophat; for _, p in ipairs(h:GetDescendants()) do if p:IsA("BasePart") then local q = p:Clone(); q.Anchored = true; q.Parent = r; local off = CF(0, 0.5, 0.1) * p.CFrame; q.CFrame = r.Head.CFrame * off; local w = Instance.new("Weld"); w.Part0 = r.Head; w.Part1 = q; w.C0 = off; w.Parent = q end end end,
}
local old = SS:FindFirstChild("RF_Cast"); if old then old:Destroy() end
local out = Instance.new("Folder"); out.Name = "RF_Cast"; local report = {}
local FS = ED.A4["Accessory (Meshes/nladeAccessory)"]; local frel, fs = ED.A4.Head.CFrame:ToObjectSpace(FS.Handle.CFrame), ED.A4:GetScale()      -- the face shell every drawn face is laid out for
for name, s in pairs(CAST) do
  local src = ED:FindFirstChild(s[1]); if not src then report[#report + 1] = name .. ": no master " .. s[1] else
    local r = src:Clone(); r.Name = name; r:ScaleTo(1)
    for class, key in pairs({ Shirt = s[2] .. "_shirt", Pants = s[2] .. "_pants" }) do
      local o = r:FindFirstChildOfClass(class); if o then o:Destroy() end
      if CLOTH[key] then local c = Instance.new(class); c[class .. "Template"] = CLOTH[key]; c.Parent = r else report[#report + 1] = name .. " no " .. key end
    end
    for _, a in ipairs(r:GetChildren()) do if a:IsA("Accessory") and not isHair(a) and not a.Name:find("MeshPartAccessory", 1, true) then a:Destroy() end end      -- faces, glasses, bags, hats off; hair stays
    for _, d in ipairs(r.Head:GetChildren()) do if d:IsA("Decal") then d.Transparency = 1 end end
    if s[5] then for _, a in ipairs(r:GetChildren()) do if a:IsA("Accessory") then local h = a.Handle; for _, x in ipairs(h:GetChildren()) do if x:IsA("SurfaceAppearance") then x:Destroy() end end
      if h:IsA("MeshPart") then h.TextureID = "" else local sm = h:FindFirstChildOfClass("SpecialMesh"); if sm then sm.TextureId = "" end end; h.Color = s[5] end end end
    local bc = r:FindFirstChildOfClass("BodyColors"); if bc then for _, k in ipairs({ "HeadColor3", "LeftArmColor3", "RightArmColor3", "LeftLegColor3", "RightLegColor3", "TorsoColor3" }) do bc[k] = s[4] end end
    for _, p in ipairs(r:GetChildren()) do if p:IsA("BasePart") and p.Name ~= "HumanoidRootPart" then p.Color = s[4] end end
    local a = Instance.new("Accessory"); a.Name = "TownFace"; local h = FS.Handle:Clone(); for _, d in ipairs(h:GetChildren()) do if not d:IsA("SpecialMesh") then d:Destroy() end end
    h.Name = "Handle"; h.Size = FS.Handle.Size * (1 / fs); h.TextureID = IDS[s[3]] or ""; h.Color = Color3.new(1, 1, 1); h.CFrame = r.Head.CFrame * (CF(frel.Position * (1 / fs)) * (frel - frel.Position)); h.Parent = a; a.Parent = r
    local w = Instance.new("Weld"); w.Name = "FaceWeld"; w.Part0 = r.Head; w.Part1 = h; w.C0 = r.Head.CFrame:ToObjectSpace(h.CFrame); w.Parent = h
    if not IDS[s[3]] then report[#report + 1] = name .. " no face " .. s[3] end
    for _, x in ipairs(s[6] or {}) do EXTRA[x](r) end
    for _, p in ipairs(r:GetDescendants()) do if p:IsA("BasePart") then p.Anchored = true end end
    r.Parent = out
  end
end
out.Parent = SS
return #out:GetChildren() .. " cast; " .. (#report == 0 and "all complete" or table.concat(report, "; "))
