-- The pie cast: R6 bodies, catalog hair and clothes, bold drawn faces. Boy (napkin always), Dad (green cardigan, watch), Mr. Finch (grey suit, flat cap, white side hair, drooping moustache), Miss Bell (lilac, high bun), T1-T8 the queue.
local SS, IS, C, CF, V, A, rad = game.ServerStorage, game:GetService("InsertService"), Color3.fromRGB, CFrame.new, Vector3.new, CFrame.Angles, math.rad local Faces = require(SS.Faces:Clone()) local rep = {}
local old = SS:FindFirstChild("Cast") if old then old:Destroy() end local out = Instance.new("Folder") out.Name = "Cast"
local LIGHT, WARM, PALE = C(238, 190, 152), C(226, 174, 136), C(240, 200, 170) local GREY = C(150, 150, 156)
local CAST = {
	Boy = { skin = LIGHT, k = .8, head = 1.24, hair = { 12932386873 }, shirt = 6717388437, legs = C(74, 88, 124), shoe = C(232, 232, 236), napkin = true, sole = C(206, 200, 192) },
	Dad = { skin = WARM, k = 1, head = 1.14, hair = { 18145288104 }, shirt = 7098456332, legs = C(106, 86, 66), shoe = C(84, 62, 48) },
	Finch = { skin = PALE, k = 1.08, head = 1.12, hair = { 72408495408490 }, shirt = 13808688552, legs = C(98, 98, 102), shoe = C(40, 38, 42), finch = true },
	Bell = { skin = PALE, k = .92, head = 1.16, hair = { 14376846168 }, tint = C(176, 170, 176), shirt = 6976536969, legs = C(150, 120, 178), shoe = C(92, 70, 110), bun = true },
}
CAST.BoyRob = table.clone(CAST.Boy) CAST.BoyRob.cap = { 72408495408490, CF(0, .34, .2) * A(rad(20), 0, 0) }
for i, q in _G.HAIRTEST or {} do local b = table.clone(CAST.Boy) b.hair = { q } CAST["H" .. i] = b end
for i, q in { { 98588731108499, 8411879788, 5367086289 }, { 15279529519, 135809179324023, 13891359601 }, { 14763639823, 8388976547, 12858190817 }, { 14789515051, 6464387683, 14597504556 }, { 14629879440, 138990463, 5367086289 }, { 15013035996, 111325779186528, 13188099605 }, { 15748990308, 100002125045018, 12858190817 }, { 14841713876, 11841965545, 14597504556 } } do
	CAST["T" .. i] = { skin = ({ LIGHT, WARM, C(150, 104, 76) })[i % 3 + 1], k = i % 4 == 3 and .92 or 1, head = 1.14, hair = { q[1] }, shirt = q[2], pants = q[3], shoe = C(70, 56, 50) } end
local cache = {} local function load(id) if cache[id] == nil then local ok, m = pcall(function() return IS:LoadAsset(id) end) cache[id] = ok and m:GetChildren()[1] or false end return cache[id] and cache[id]:Clone() end
local function add(r, limb, n, s, cf, col, cls, mat) local p = Instance.new(cls or "Part") p.Name = n p.Size = s p.Color = col p.Material = mat or Enum.Material.SmoothPlastic p.CanCollide = false p.Massless = true
	local w = Instance.new("Weld") w.Part0 = r[limb] w.Part1 = p w.C0 = cf w.Parent = p p.Parent = r return p end
local function round(p, sh) p.Shape = sh or Enum.PartType.Ball return p end
for name, s in CAST do
	local d = Instance.new("HumanoidDescription") for _, k in { "HeadColor", "TorsoColor", "LeftArmColor", "RightArmColor", "LeftLegColor", "RightLegColor" } do d[k] = s.legs and k:find("Leg") and s.legs or k == "TorsoColor" and s.bun and C(232, 222, 240) or s.skin end
	local r = game.Players:CreateHumanoidModelFromDescription(d, Enum.HumanoidRigType.R6) r.Name = name r.HumanoidRootPart.Anchored = true local hum = r:FindFirstChildOfClass("Humanoid") hum.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None hum.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
	for _, x in r:GetDescendants() do if x:IsA("Decal") and x.Parent.Name == "Head" then x:Destroy() elseif x:IsA("LuaSourceContainer") then x:Destroy() end end
	local wear = table.clone(s.hair) if s.cap then table.insert(wear, s.cap[1]) end
	for _, id in wear do local cap = s.cap and id == s.cap[1] local a = load(id) local h = a and a:FindFirstChild("Handle") if h then
			for _, x in a:GetDescendants() do if x:IsA("JointInstance") or x:IsA("LuaSourceContainer") then x:Destroy() end end
			local ha = h:FindFirstChildOfClass("Attachment") local ba = ha and r.Head:FindFirstChild(ha.Name) h.Anchored = false h.CanCollide = false h.Massless = true
			if s.tint then local m = h:FindFirstChildOfClass("SpecialMesh") if m then m.TextureId = "" elseif h:IsA("MeshPart") then h.TextureID = "" end local sa = h:FindFirstChildOfClass("SurfaceAppearance") if sa then sa:Destroy() end h.Color = s.tint end
			local w = Instance.new("Weld") w.Part0 = r.Head w.Part1 = h w.C0 = (cap and s.cap[2] or CF(0, s.lift or 0, s.back or 0)) * (ba and ba.CFrame * ha.CFrame:Inverse() or CF(0, .5, 0) * a.AttachmentPoint:Inverse()) if cap then local m = h:FindFirstChildOfClass("SpecialMesh") if m then m.Scale *= 1.2 else h.Size *= 1.2 end end w.Parent = h h.Name = cap and "Cap" or "Hair" h.Parent = r else table.insert(rep, name .. " hair " .. id .. " FAILED") end end
	for k, cls in { shirt = "Shirt", pants = "Pants" } do if s[k] then local x = load(s[k]) if x and x:IsA(cls) then x.Parent = r else table.insert(rep, name .. " " .. cls .. " " .. s[k] .. " FAILED") end end end
	if s.shoe then for _, l in { "Left Leg", "Right Leg" } do add(r, l, "Shoe", V(1.08, .34, 1.24), CF(0, -.84, -.08), s.shoe) add(r, l, "Sole", V(1.12, .12, 1.3), CF(0, -.96, -.08), s.sole or C(60, 50, 48)) end end
	if s.napkin then local N = C(252, 250, 244)      -- a big white napkin: band, a triangle on the chest, a knot with two tails behind
		add(r, "Torso", "Napkin", V(1.5, .2, 1.2), CF(0, .98, 0), N) for _, q in { -1, 1 } do local w = add(r, "Torso", "Napkin", V(.07, .95, .85), CF(q * .425, .44, -.55) * A(0, q * math.pi / 2, 0) * A(math.pi, 0, 0), N, "WedgePart") end
		round(add(r, "Torso", "Napkin", V(.34, .34, .34), CF(0, .95, .66), N)) for _, q in { -1, 1 } do add(r, "Torso", "Napkin", V(.6, .24, .07), CF(q * .36, .84, .68) * A(0, 0, rad(q * -28)), N) end end
	if s.finch then for _, q in { -1, 1 } do for i, b in { { .6, .02, .12, .36 }, { .62, .16, .3, .34 }, { .6, -.14, .24, .3 } } do round(add(r, "Head", "SideHair", V(b[4], b[4], b[4]), CF(q * b[1], b[2], b[3]), C(240, 240, 242))) end
			for i = 0, 3 do round(add(r, "Head", "Moustache", V(.17 - i * .012, .15 - i * .01, .12), CF(q * (.07 + i * .085), -.13 - i * i * .018, -.63 + i * .022), GREY)) end end end
	if s.bun then round(add(r, "Head", "Bun", V(.72, .66, .72), CF(0, .92, .12), s.tint)) add(r, "Head", "BunTie", V(.52, .1, .52), CF(0, .64, .1), C(196, 156, 214)) end
	Faces.add(r, { up = -.06, low = s.finch and .07 or 0 })
	local hs, hm = s.head, r.Head:FindFirstChildOfClass("SpecialMesh") if hm then hm.Scale *= hs else r.Head.Size *= hs end r.Torso.Neck.C0 += V(0, .6 * (hs - 1), 0)
	for _, w in r:GetDescendants() do if w:IsA("Weld") and w.Part0 == r.Head and w.Part1 then local q = w.Part1 local sm = q:FindFirstChildOfClass("SpecialMesh") if sm then sm.Scale *= hs else q.Size *= hs end w.C0 = w.C0.Rotation + w.C0.Position * hs end end
	r:ScaleTo(s.k) r.Parent = out end
out.Parent = SS
local lu = workspace:FindFirstChild("Lineup") if lu then lu:Destroy() end lu = Instance.new("Folder") lu.Name = "Lineup" lu.Parent = workspace
local fl = Instance.new("Part") fl.Anchored = true fl.Size = V(80, 1, 40) fl.Position = V(600, -.5, 0) fl.Color = C(170, 164, 150) fl.Material = Enum.Material.SmoothPlastic fl.Parent = lu local bk = fl:Clone() bk.Size = V(80, 40, 1) bk.Position = V(600, 14, 9) bk.Parent = lu
local SHOW = _G.HAIRTEST and {} or { { "Boy", "bite" }, { "Boy", "fullwide" }, { "Boy", "tired" }, { "Boy", "terror" }, { "Boy", "worried", 180 }, { "Dad", "hopeful" }, { "Dad", "delight" }, { "Dad", "happy", 90 }, { "Finch", "worried" }, { "Finch", "blank" }, { "Finch", "calm", 90 }, { "Bell", "prim" }, { "Bell", "calm", 90 }, { "T1", "worried" }, { "T4", "worried" } } for i in _G.HAIRTEST or {} do table.insert(SHOW, { "H" .. i, "calm" }) end
for i, q in SHOW do local m = out[q[1]]:Clone() m.Parent = lu local k, row, col = CAST[q[1]].k, (i - 1) // 5, (i - 1) % 5 local y = (2 - row) * 5.6 m.HumanoidRootPart.CFrame = CF(600 + (2 - col) * 4.2, 3 * k + y, 0) * A(0, rad(q[3] or 8), 0) Faces.set(m, q[2]) end
return #rep == 0 and "everything loaded" or table.concat(rep, "; ")
