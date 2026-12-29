-- Monster Dad's cast: standard R6 bodies (the costume is cut to fit them), catalog hair that already loads for us, bold faces, own chin, mask and cape for Uncle Ray.
local SS, IS, C, CF, V = game.ServerStorage, game:GetService("InsertService"), Color3.fromRGB, CFrame.new, Vector3.new local Faces = require(SS.Faces:Clone()) local rep = {}
local old = SS:FindFirstChild("Cast") if old then old:Destroy() end local out = Instance.new("Folder") out.Name = "Cast"
local LIGHT, WARM = C(238, 190, 152), C(226, 174, 136) local YEL, WHITE = C(255, 200, 24), C(250, 248, 240)
local CAST = {
	Boy = { skin = LIGHT, k = .75, head = 1.28, hair = { 14318742619 }, shirt = 4053627486, pants = 13188099605, shoe = C(232, 232, 236) },
	Dad = { skin = WARM, k = 1, head = 1.14, hair = { 15477920750 }, shirt = 9987208809, pants = 12858190817, shoe = C(84, 62, 48), stubble = true },
	Ray = { skin = WARM, k = 1, head = 1.14, hair = { 14318713535 }, lift = .13, back = .03, bolt = true },
}
CAST.RayPlain = { skin = WARM, k = 1, head = 1.14, hair = { 14318713535 }, shirt = 5453420005, pants = 13891359601, shoe = C(70, 56, 50) }      -- Ray without the suit (s38)
for _, q in _G.HAIRTEST or {} do local b = table.clone(CAST[q[2]]) b.hair = { q[3] } b.lift = q[4] b.back = q[5] CAST[q[1]] = b end
-- townspeople: catalog shirts and trousers (zaiyh, 2026-12-28: never plain blocks), no purple and no full yellow (those belong to the monster and to Bolt)
for i, q in { { 15535097701, 8411879788, 5367086289 }, { 15279529519, 135809179324023, 13891359601 }, { 14376846168, 8388976547, 12858190817 }, { 15474908416, 6464387683, 14597504556 }, { 14354590833, 7216070573, 13188099605 }, { 14629879440, 138990463, 5367086289 }, { 15013035996, 111325779186528, 13188099605 }, { 15748990308, 100002125045018, 12858190817 },
	{ 14841713876, 11841965545, 14597504556 }, { 14789515051, 140735655954969, 10631625405 }, { 103927878165647, 83876059747326, 7533332734 }, { 14763639823, 12518463409, 6824022827 }, { 103441012455931, 14144030897, 11489207297 }, { 15474908416, 7195216389, 12048422978 }, { 14318742619, 17008666902, 14874073167 }, { 14376846168, 8866492418, 4876994571 } } do
	CAST["T" .. i] = { skin = ({ LIGHT, WARM, C(150, 104, 76) })[(i + (i > 8 and 2 or 0)) % 3 + 1], k = i % 4 == 3 and .78 or 1, head = 1.14, hair = { q[1] }, shirt = q[2], pants = q[3], shoe = C(70, 56, 50) } end
local function load(id) local ok, m = pcall(function() return IS:LoadAsset(id) end) return ok and m:GetChildren()[1] or nil end
local function add(r, limb, n, s, cf, col, cls, mat) local p = Instance.new(cls or "Part") p.Name = n p.Size = s p.Color = col p.Material = mat or Enum.Material.SmoothPlastic p.CanCollide = false p.Massless = true
	local w = Instance.new("Weld") w.Part0 = r[limb] w.Part1 = p w.C0 = cf w.Parent = p p.Parent = r return p end
for name, s in CAST do
	local d = Instance.new("HumanoidDescription") for _, k in { "HeadColor", "TorsoColor", "LeftArmColor", "RightArmColor", "LeftLegColor", "RightLegColor" } do d[k] = s.skin end
	local r = game.Players:CreateHumanoidModelFromDescription(d, Enum.HumanoidRigType.R6) r.Name = name r.HumanoidRootPart.Anchored = true local hum = r:FindFirstChildOfClass("Humanoid") hum.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None hum.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
	for _, x in r:GetDescendants() do if x:IsA("Decal") and x.Parent.Name == "Head" then x:Destroy() elseif x:IsA("LuaSourceContainer") then x:Destroy() end end
	for _, id in s.hair do local a = load(id) local h = a and a:FindFirstChild("Handle") if h then
			for _, x in a:GetDescendants() do if x:IsA("JointInstance") or x:IsA("LuaSourceContainer") then x:Destroy() end end
			local ha = h:FindFirstChildOfClass("Attachment") local ba = ha and r.Head:FindFirstChild(ha.Name) h.Anchored = false h.CanCollide = false h.Massless = true
			local w = Instance.new("Weld") w.Part0 = r.Head w.Part1 = h w.C0 = CF(0, s.lift or 0, s.back or 0) * (ba and ba.CFrame * ha.CFrame:Inverse() or CF(0, .5, 0) * a.AttachmentPoint:Inverse()) w.Parent = h h.Name = "Hair" h.Parent = r else table.insert(rep, name .. " hair " .. id .. " FAILED") end end
	for k, cls in { shirt = "Shirt", pants = "Pants" } do if s[k] then local x = load(s[k]) if x and x:IsA(cls) then x.Parent = r else table.insert(rep, name .. " " .. cls .. " " .. s[k] .. " FAILED") end end end
	if s.tee then add(r, "Torso", "Tee", V(2.06, 2.04, 1.06), CF(), s.tee) for _, l in { "Left Arm", "Right Arm" } do add(r, l, "Sleeve", V(1.08, .95, 1.08), CF(0, .56, 0), s.tee) end add(r, "Torso", "Collar", V(.9, .1, 1.1), CF(0, .99, 0), s.tee:Lerp(C(0, 0, 0), .2)) end
	if s.shoe then for _, l in { "Left Leg", "Right Leg" } do add(r, l, "Shoe", V(1.08, .34, 1.24), CF(0, -.84, -.08), s.shoe) add(r, l, "Sole", V(1.12, .12, 1.3), CF(0, -.96, -.08), C(60, 50, 48)) end end
	if s.stubble then Faces.stubble(r) end
	if s.bolt then local PM = require(SS.PaintedMesh:Clone()) local box = Instance.new("Folder") box.Name = "BoltSuit" box.Parent = r       -- sculpted in studio/bolt.py
		local MAP = { torso = "Torso", cape = "Torso", armL = "Left Arm", armR = "Right Arm", legL = "Left Leg", legR = "Right Leg", mask = "Head", chin = "Head" }
		for o, L in PM.build(SS.MeshData.bolt, box) do local limb = r[MAP[o]] for _, p in L do local side = o:sub(-1) == "R" and -1 or 1
			local rest = limb.Name == "Head" and CF(0, -4.5, 0) or limb.Name == "Torso" and CF(0, -3, 0) or o:sub(1, 3) == "arm" and CF(side * 1.5, -3, 0) or CF(side * .5, -1, 0)
			p.Material = (p.Name:find("cloth") and Enum.Material.Plaster or Enum.Material.SmoothPlastic) p.Anchored = false p.CanCollide = false p.Massless = true
			local w = Instance.new("Weld") w.Part0 = limb w.Part1 = p w.C0 = rest * CF(p:GetAttribute("Mid")) w.Parent = p if o == "mask" then p.Name = "Mask" p.Parent = r elseif o == "chin" then p:Destroy() elseif o ~= "cape" then limb.Transparency = 1 end end end end
	Faces.add(r, { up = s.bolt and -.015 or -.06, low = s.bolt and .15 or 0, lift = s.chin and .035 or nil })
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
