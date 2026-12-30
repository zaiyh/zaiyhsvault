-- THE STREET. Dusk-blue snow lane between old timbered houses, everyone chatting with gold on their wrists, one silent man in the middle. x right, z toward the lens.
local T0, TT = os.clock(), {} local function tick2(n) table.insert(TT, n .. string.format(" %.1f", os.clock() - T0)) end open("STREET") local SNOW, PACK, DARK = C(222, 230, 244), C(168, 180, 204), C(44, 48, 62) local rnd = Random.new(11)
B("Ground", -90, 90, -1, 0, -120, 60, SNOW, MT.Snow) B("Path", -5.2, 5.2, 0, .04, -60, 30, PACK, MT.Snow)
-- trodden snow: two shallow ruts down the lane
for _, x in { -1.7, 1.5 } do B("Rut", x - .45, x + .45, 0, .055, -60, 30, C(146, 158, 186), MT.Snow) end
local function mound(x, z, w, h, d, yaw) local p = B("Mound", -w / 2, w / 2, 0, h, -d / 2, d / 2, SNOW, MT.Snow) local m = Instance.new("SpecialMesh") m.MeshType = Enum.MeshType.Sphere m.Parent = p p.CFrame = CF(O + V(x, 0, z)) * A(0, rad(yaw), 0) return p end
for _, s in { -1, 1 } do for i = 0, 9 do mound(s * rnd:NextNumber(6.2, 7.4), 12 - i * 6 + rnd:NextNumber(-1.5, 1.5), rnd:NextNumber(3, 5), rnd:NextNumber(1, 2.4), rnd:NextNumber(5, 9), rnd:NextNumber(-12, 12)) end end
-- houses: the store model, big sloping faces turned to snow, only the windows left warm
local function house(id, x, z, yaw, k) local m = put(S[id], x, -.3, z, yaw, k) m.Name = "HOUSE" for _, p in m:GetDescendants() do if p:IsA("ParticleEmitter") or p:IsA("Fire") or p:IsA("JointInstance") then p:Destroy() elseif p:IsA("BasePart") then local b = math.max(p.Size.X, p.Size.Y, p.Size.Z) if b < .45 then p:Destroy() elseif math.min(p.Size.X, p.Size.Y, p.Size.Z) < .5 and b < 5 then p.CastShadow = false end end end for _, p in m:GetDescendants() do if p:IsA("BasePart") then local q = { p.Size.X, p.Size.Y, p.Size.Z } table.sort(q) local n = p.Size.X == q[1] and p.CFrame.RightVector or p.Size.Y == q[1] and p.CFrame.UpVector or p.CFrame.LookVector
	if q[2] > 2.2 * k and math.abs(n.Y) > .3 and math.abs(n.Y) < .97 then for _, t in p:GetChildren() do if t:IsA("Texture") or t:IsA("Decal") then t:Destroy() end end p.Color = SNOW p.Material = MT.Snow elseif p.Color.R > .75 and p.Color.G > .5 and p.Color.B < .45 then p.Color = C(255, 150, 58) p.Material = MT.Neon end end end return m end
house("1486589794", -13, -7, -90, .46) house("1486589794", 14, -15, 90, .46) house("8915687805", -15, -31, 49, .5) house("304883308", 15.5, -37, -131, .5) house("8915687805", 1, -56, -41, .8) house("1486589794", 15, 11, 90, .46)
for i, q in { { -5.6, -2, 90 }, { 5.8, -19, -90 }, { -5.8, -27, 90 } } do put(S["11324928349"], q[1], 0, q[2], q[3], .62) light("PointLight", "LampL", q[1] + (q[1] < 0 and 1.3 or -1.3), 6.6, q[2], 1.5, 17, C(255, 170, 84), i == 1) end
put(S["841866949"], -1.6, 0, -34, 0, .8).Name = "CLOCK" put(S["314331436"], 7.6, 0, -7.5, -62, .56).Name = "STALL" put(S["11901972106"], -7.6, .6, 3, 215, .62).Name = "SNOWMAN" put(S["17406034041"], -3.6, 0, -6.4, 200, .0105).Name = "PRAM"
for i = 0, 11 do put(S["11590212184"], -80 + i * 14.5, -1, -92 - (i % 3) * 6, i * 67, .7 + (i % 4) * .12) end
light("PointLight", "StallL", 7.6, 5, -6.6, .5, 9, C(255, 196, 140), false)
tick2("houses")
-- the sky: the same blue-to-mauve dusk as the kitchen window, painted on far walls because the built-in one turns green here
for i, q in { { 0, -128, 0 }, { -128, 0, 90 }, { 128, 0, -90 } } do local w = B("Dusk", -170, 170, 0, 200, -.5, .5, C(60, 64, 120)) w.CFrame = CF(O + V(q[1], 80, q[2])) * A(0, rad(q[3]), 0) w.CastShadow = false local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Back g.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize = Vector2.new(340, 200) g.LightInfluence = 0 g.MaxDistance = 0 g.Parent = w
	local f = Instance.new("Frame") f.Size = UDim2.fromScale(1, 1) f.BorderSizePixel = 0 f.BackgroundColor3 = C(255, 255, 255) f.Parent = g local u = Instance.new("UIGradient") u.Rotation = 90 u.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, C(20, 28, 74)), ColorSequenceKeypoint.new(.5, C(44, 54, 120)), ColorSequenceKeypoint.new(.78, C(112, 92, 150)), ColorSequenceKeypoint.new(1, C(206, 138, 150)) }) u.Parent = f end
-- the chatter: each one talks, hands moving, gold on the wrist
local function town(n, x, z, yaw, face, arms, num, k) local r = stand(n, x, z, yaw, face) for q, a in arms do R.j(r, q, a[1], a[2]) end wrist(r, k or "RA", num, { cloth = r:GetAttribute("Cloth") or C(70, 74, 92), light = .12, bare = .8, face = Enum.NormalId.Front, rot = 0 }) return r end
town("P1", -3.7, -9.4, 118, "talk", { RA = { 62, 14 }, LA = { 10, 6 }, NK = { 0, -10 } }, "61,204") town("P2", -1.4, -12.6, -40 + 180, "laugh", { RA = { 48, 20 }, LA = { 30, 10 }, NK = { 8, 0 } }, "38,511")
town("P4", 3.9, -12, 150, "grin", { RA = { 74, 26 }, LA = { 4, 8 } }, "90,127") town("P3", 2.3, -15.6, 200, "talk", { RA = { 40, 14 }, LA = { 50, 4 } }, "52,630")
town("Lady", 6.9, -8.6, 214, "delight", { RA = { 138, 26 }, LA = { 60, 30 } }, "74,382")
local e = stand("Old", 4.6, -3.4, 222, "sag") R.j(e, "RA", 58, 8) R.j(e, "LA", 6, 6) R.j(e, "NK", -10, 8) wrist(e, "RA", "0", { cloth = C(222, 200, 180), dead = true, bare = .8, face = Enum.NormalId.Front, rot = 0 })
tick2("town")
-- DAD, silent, in the middle; the arm up beside his closed mouth
local d = stand("Dad", 0, 0, 180, "sad") R.j(d, "LA", 142, 2) R.j(d, "RA", 4, 5) R.j(d, "NK", -4, 16, 4) wrist(d, "LA", "3", { cloth = C(48, 68, 46), light = .22 })
for i = 1, 130 do local s = rnd:NextNumber(.04, .08) local p = B("Flake", 0, s, 0, s, 0, s, C(236, 242, 255)) p.Shape = Enum.PartType.Ball p.CastShadow = false p.CanCollide = false p.Position = O + V(rnd:NextNumber(-9, 9), rnd:NextNumber(.5, 13), rnd:NextNumber(-30, -2)) end
grade({ clock = 17.9, lat = 20, sun = .5, amb = C(88, 94, 138), out = C(110, 118, 170), env = .3, tint = C(246, 240, 255), con = .17, sat = .08, exp = .22, bloom = { .5, 26, 1.5 }, sunc = C(30, 14, 30) })
local LG = game.Lighting local at = LG:FindFirstChildOfClass("Atmosphere") or Instance.new("Atmosphere", LG) at.Density = .3 at.Offset = .6 at.Haze = 3 at.Glare = 0 at.Color = C(132, 126, 196) at.Decay = C(74, 70, 150)
light("SpotLight", "Face", -3, 6.6, 7, .9, 15, C(255, 222, 196), true, 46, V(0, 4.6, 0)) light("SpotLight", "Rim", 4, 8, -6, 1.2, 14, C(150, 176, 255), false, 60, V(0, 4.6, 0))
tick2("all") _G.STREET_T = table.concat(TT, ", ") return "street built " .. table.concat(TT, ", ") .. " s, parts " .. #K:GetDescendants() .. " dad head " .. tostring(d.Head.Position - O) .. " hand " .. tostring(d["Left Arm"].Position - O)
