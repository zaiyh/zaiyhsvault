-- Monster Dad's cast: standard R6 bodies (the costume is cut to fit them), catalog hair that already loads for us, bold faces, own chin, mask and cape for Uncle Ray.
local SS, IS, C, CF, V = game.ServerStorage, game:GetService("InsertService"), Color3.fromRGB, CFrame.new, Vector3.new local Faces = require(SS.Faces:Clone()) local rep = {}
local old = SS:FindFirstChild("Cast") if old then old:Destroy() end local out = Instance.new("Folder") out.Name = "Cast"
local LIGHT, WARM = C(238, 190, 152), C(226, 174, 136) local YEL, WHITE = C(255, 200, 24), C(250, 248, 240)
local CAST = {
	Boy = { skin = LIGHT, k = .75, head = 1.28, hair = { 15598031013 }, lift = .36, back = .14, shirt = 6735152185, pants = 5367086289, shoe = C(232, 232, 236) },
	Dad = { skin = WARM, k = 1, head = 1.14, hair = { 14806562837 }, lift = .3, back = .14, tee = C(150, 152, 158), pants = 12858190817, shoe = C(84, 62, 48), tash = C(74, 46, 32) },
	Ray = { skin = WARM, k = 1, head = 1.14, hair = { 16103497571 }, lift = .32, back = .12, suit = YEL, chin = true },
}
for _, q in _G.HAIRTEST or {} do local b = table.clone(CAST[q[2]]) b.hair = { q[3] } b.lift = q[4] b.back = q[5] CAST[q[1]] = b end
local function load(id) local ok, m = pcall(function() return IS:LoadAsset(id) end) return ok and m:GetChildren()[1] or nil end
local function add(r, limb, n, s, cf, col, cls, mat) local p = Instance.new(cls or "Part") p.Name = n p.Size = s p.Color = col p.Material = mat or Enum.Material.SmoothPlastic p.CanCollide = false p.Massless = true
	local w = Instance.new("Weld") w.Part0 = r[limb] w.Part1 = p w.C0 = cf w.Parent = p p.Parent = r return p end
for name, s in CAST do
	local d = Instance.new("HumanoidDescription") for _, k in { "HeadColor", "TorsoColor", "LeftArmColor", "RightArmColor", "LeftLegColor", "RightLegColor" } do d[k] = s.skin end
	local r = game.Players:CreateHumanoidModelFromDescription(d, Enum.HumanoidRigType.R6) r.Name = name r.HumanoidRootPart.Anchored = true
	for _, x in r:GetDescendants() do if x:IsA("Decal") and x.Parent.Name == "Head" then x:Destroy() elseif x:IsA("LuaSourceContainer") then x:Destroy() end end
	for _, id in s.hair do local a = load(id) local h = a and a:FindFirstChild("Handle") if h then
			for _, x in a:GetDescendants() do if x:IsA("JointInstance") or x:IsA("LuaSourceContainer") then x:Destroy() end end
			local ha = h:FindFirstChildOfClass("Attachment") local ba = ha and r.Head:FindFirstChild(ha.Name) h.Anchored = false h.CanCollide = false h.Massless = true
			local w = Instance.new("Weld") w.Part0 = r.Head w.Part1 = h w.C0 = CF(0, s.lift or 0, s.back or 0) * (ba and ba.CFrame * ha.CFrame:Inverse() or CF(0, .5, 0) * a.AttachmentPoint:Inverse()) w.Parent = h h.Name = "Hair" h.Parent = r else table.insert(rep, name .. " hair " .. id .. " FAILED") end end
	for k, cls in { shirt = "Shirt", pants = "Pants" } do if s[k] then local x = load(s[k]) if x and x:IsA(cls) then x.Parent = r else table.insert(rep, name .. " " .. cls .. " " .. s[k] .. " FAILED") end end end
	if s.tee then add(r, "Torso", "Tee", V(2.06, 2.04, 1.06), CF(), s.tee) for _, l in { "Left Arm", "Right Arm" } do add(r, l, "Sleeve", V(1.08, .95, 1.08), CF(0, .56, 0), s.tee) end add(r, "Torso", "Collar", V(.9, .1, 1.1), CF(0, .99, 0), s.tee:Lerp(C(0, 0, 0), .2)) end
	if s.shoe then for _, l in { "Left Leg", "Right Leg" } do add(r, l, "Shoe", V(1.08, .34, 1.24), CF(0, -.84, -.08), s.shoe) add(r, l, "Sole", V(1.12, .12, 1.3), CF(0, -.96, -.08), C(60, 50, 48)) end end
	if s.tash then for _, q in { -1, 1 } do add(r, "Head", "Tash", V(.27, .1, .08), CF(q * .125, -.075, -.615) * CFrame.Angles(0, q * -.24, q * -.2), s.tash) end end
	if s.suit then
		add(r, "Torso", "Suit", V(2.05, 2.03, 1.05), CF(), s.suit) for _, l in { "Left Arm", "Right Arm" } do add(r, l, "Suit", V(1.05, 1.5, 1.05), CF(0, .27, 0), s.suit) add(r, l, "Glove", V(1.12, .56, 1.12), CF(0, -.74, 0), WHITE) end
		for _, l in { "Left Leg", "Right Leg" } do add(r, l, "Suit", V(1.04, 1.4, 1.04), CF(0, .3, 0), s.suit) add(r, l, "Boot", V(1.12, .74, 1.2), CF(0, -.64, -.05), WHITE) end
		add(r, "Torso", "Belt", V(2.1, .24, 1.1), CF(0, -.9, 0), WHITE)
		-- the white bolt: two wedges, one up, one down
		add(r, "Torso", "Bolt", V(.07, .85, .5), CF(-.1, .4, -.55) * CFrame.Angles(0, math.pi / 2, 0), WHITE, "WedgePart") add(r, "Torso", "Bolt", V(.07, .85, .5), CF(.1, -.33, -.55) * CFrame.Angles(0, 0, math.pi) * CFrame.Angles(0, math.pi / 2, 0), WHITE, "WedgePart")
		-- a cape too long for him: hangs from the shoulders, trails on the floor
		add(r, "Torso", "Clasp", V(2.2, .26, 1.2), CF(0, .98, 0), WHITE) for i = 0, 4 do add(r, "Torso", "Cape" .. i, V(2.1 + i * .16, 1.02, .1), CF(0, .5 - i * .92, .66 + i * .12) * CFrame.Angles(-.13, 0, 0), i % 2 == 0 and C(240, 178, 10) or C(232, 170, 6)) end add(r, "Torso", "Cape5", V(2.9, .1, 1.7), CF(0, -2.94, 2.1), C(232, 170, 6)) end
	if s.chin then add(r, "Head", "Chin", V(.74, .42, .4), CF(0, -.46, -.5), s.skin) add(r, "Head", "Cleft", V(.05, .2, .03), CF(0, -.5, -.705), s.skin:Lerp(C(90, 40, 30), .45))
		add(r, "Head", "Mask", V(.36, 1.225, 1.225), CF(0, .13, 0) * CFrame.Angles(0, 0, math.pi / 2), WHITE).Shape = Enum.PartType.Cylinder end
	Faces.add(r, { up = .04, low = s.tash and .1 or 0, lift = s.chin and .02 or nil })
	-- a bigger head, so faces read on a phone: the head and everything on it grow together
	local hs, hm = s.head, r.Head:FindFirstChildOfClass("SpecialMesh") if hm then hm.Scale *= hs else r.Head.Size *= hs end r.Torso.Neck.C0 += V(0, .6 * (hs - 1), 0)
	for _, w in r:GetDescendants() do if w:IsA("Weld") and w.Part0 == r.Head and w.Part1 then local q = w.Part1 local sm = q:FindFirstChildOfClass("SpecialMesh") if sm then sm.Scale *= hs else q.Size *= hs end w.C0 = w.C0.Rotation + w.C0.Position * hs end end
	r:ScaleTo(s.k) r.Parent = out task.wait() end
out.Parent = SS
-- lineup on plain grey, away from everything
local lu = workspace:FindFirstChild("Lineup") if lu then lu:Destroy() end lu = Instance.new("Folder") lu.Name = "Lineup" lu.Parent = workspace
local fl = Instance.new("Part") fl.Anchored = true fl.Size = V(60, 1, 40) fl.Position = V(600, -.5, 0) fl.Color = C(150, 150, 156) fl.Material = Enum.Material.SmoothPlastic fl.Parent = lu local bk = fl:Clone() bk.Size = V(60, 30, 1) bk.Position = V(600, 14, 9) bk.Parent = lu
local SHOW = { { "Boy", "happy" }, { "Boy", "shock" }, { "Boy", "laugh" }, { "Boy", "sad" }, { "Dad", "guilty" }, { "Dad", "guiltyside" }, { "Dad", "whisper" }, { "Dad", "shock" }, { "Ray", "smug" }, { "Ray", "grin" }, { "Ray", "chew" }, { "Ray", "tiny" } }
for i, q in SHOW do local m = out[q[1]]:Clone() m.Parent = lu local k, row, col = CAST[q[1]].k, (i - 1) // 4, (i - 1) % 4 m.HumanoidRootPart.CFrame = CF(600 + (1.5 - col) * 3.4, 3 * k + 2 + (2 - row) * 3 + (k < 1 and 1.2 or 0), row * -1.6) Faces.set(m, q[2]) if q[2] == "smug" or q[2] == "chew" then m.Mask:Destroy() end end
return (#rep == 0 and "everything loaded" or table.concat(rep, "; "))
