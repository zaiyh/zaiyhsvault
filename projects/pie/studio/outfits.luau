-- Full catalog outfits tried on side by side (shirt AND pants, catalog accessories only, nothing hand-made). _G.OUTFITS = { {name, skin, scale, head, {accessories}, shirt, pants, face}, ... } -> workspace.Lineup at x 600
local SS, IS, A, V, CF, C = game.ServerStorage, game:GetService("InsertService"), CFrame.Angles, Vector3.new, CFrame.new, Color3.fromRGB local Faces, rep = require(SS.Faces:Clone()), {}
local function load(id) local ok, m = pcall(function() return IS:LoadAsset(id) end) return ok and m:GetChildren()[1] or nil end
local old = SS:FindFirstChild("Outfits") if old then old:Destroy() end local out = Instance.new("Folder") out.Name = "Outfits" out.Parent = SS
for _, s in _G.OUTFITS do local name, skin, k, hs, acc, shirt, pants, face, lift = unpack(s)
	local d = Instance.new("HumanoidDescription") for _, p in { "HeadColor", "TorsoColor", "LeftArmColor", "RightArmColor", "LeftLegColor", "RightLegColor" } do d[p] = skin end
	local r = game.Players:CreateHumanoidModelFromDescription(d, Enum.HumanoidRigType.R6) r.Name = name r.HumanoidRootPart.Anchored = true local h = r:FindFirstChildOfClass("Humanoid") h.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None h.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
	for _, x in r:GetDescendants() do if (x:IsA("Decal") and x.Parent.Name == "Head") or x:IsA("LuaSourceContainer") then x:Destroy() end end
	for ai, id in acc do local a = load(id) local H = a and a:FindFirstChild("Handle") if not H then table.insert(rep, name .. " accessory " .. id .. " failed") continue end
		for _, x in a:GetDescendants() do if x:IsA("JointInstance") or x:IsA("LuaSourceContainer") then x:Destroy() end end H.Anchored = false H.CanCollide = false H.Massless = true
		local ha, limb, ba = H:FindFirstChildOfClass("Attachment"), r.Head, nil if ha then for _, n in { "Head", "Torso" } do local q = r[n]:FindFirstChild(ha.Name) if q then limb, ba = r[n], q end end end
		local w = Instance.new("Weld") w.Part0 = limb w.Part1 = H w.C0 = ba and ba.CFrame * ha.CFrame:Inverse() or CF(0, .5, 0) * a.AttachmentPoint:Inverse() if ai == 1 and lift then w.C0 = CF(0, lift[1], lift[2]) * w.C0 end w.Parent = H a.Parent = r table.insert(rep, name .. " " .. a.Name .. (ba and "" or " [no attachment " .. tostring(ha and ha.Name) .. "]")) end
	for c, id in { Shirt = shirt, Pants = pants } do local x = load(id) if x and x:IsA(c) then x.Parent = r else table.insert(rep, name .. " " .. c .. " " .. id .. " FAILED") end end
	Faces.add(r, { up = -.06, low = 0 }) local m = r.Head:FindFirstChildOfClass("SpecialMesh") if m then m.Scale *= hs else r.Head.Size *= hs end r.Torso.Neck.C0 += V(0, .6 * (hs - 1), 0)
	for _, w in r:GetDescendants() do if w:IsA("Weld") and w.Part0 == r.Head and w.Part1 then local q = w.Part1 local sm = q:FindFirstChildOfClass("SpecialMesh") if sm then sm.Scale *= hs else q.Size *= hs end w.C0 = w.C0.Rotation + w.C0.Position * hs end end
	r:ScaleTo(k) r:SetAttribute("Face", face) r.Parent = out end
local lu = workspace:FindFirstChild("Lineup") if lu then lu:Destroy() end lu = Instance.new("Folder") lu.Name = "Lineup" lu.Parent = workspace
for i, s in { { V(80, 1, 40), V(600, -.5, 0) }, { V(80, 40, 1), V(600, 14, 9) } } do local p = Instance.new("Part") p.Anchored = true p.Size = s[1] p.Position = s[2] p.Color = C(170, 164, 150) p.Material = Enum.Material.SmoothPlastic p.Parent = lu end
for i, s in _G.OUTFITS do local m = out[s[1]]:Clone() m.Parent = lu m.HumanoidRootPart.CFrame = CF(600 + (#_G.OUTFITS / 2 + .5 - i) * 4.4, 3 * s[3], 0) * A(0, math.rad(_G.TURN or 14), 0) Faces.set(m, s[8]) end
return table.concat(rep, "; ")
