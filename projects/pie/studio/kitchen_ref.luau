-- ONE kitchen picture built backwards from Old Souls' table scene: his kind of lens and lamp light, our own room. Store models (ServerStorage.Store, see audition.py), Roblox materials, catalog outfits (ServerStorage.Outfits). x right, z toward the lens, floor y 0.
local SS, V, CF, A, rad, C, MT = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, math.rad, Color3.fromRGB, Enum.Material
local R, F = require(SS.Rig:Clone()), require(SS.Faces:Clone()) local O = V(0, 0, 3000)
local old = workspace:FindFirstChild("KREF") if old then old:Destroy() end local K = Instance.new("Folder") K.Name = "KREF" K.Parent = workspace
local function B(n, x0, x1, y0, y1, z0, z1, col, mat, var) local p = Instance.new("Part") p.Name = n p.Anchored = true p.Size = V(x1 - x0, y1 - y0, z1 - z0) p.CFrame = CF(O + V((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) p.Color = col p.Material = mat or MT.SmoothPlastic p.TopSurface = 0 p.BottomSurface = 0 p.Parent = K return p end
-- a store model squared to its own box, turned, scaled, its bottom centre put on (x,y,z)
local function put(m, x, y, z, yaw, k, mid) m = m:Clone() if k then m:ScaleTo(k) end m.Parent = K local function box() local a, b = V(1e9, 1e9, 1e9), V(-1e9, -1e9, -1e9) for _, d in m:GetDescendants() do if d:IsA("BasePart") then local h, c = d.Size / 2, d.CFrame for _, i in { -1, 1 } do for _, j in { -1, 1 } do for _, l in { -1, 1 } do local q = c * V(i * h.X, j * h.Y, l * h.Z) a = a:Min(q) b = b:Max(q) end end end end end return a, b end
	local a, b = box() m.WorldPivot = CF((a + b) / 2) m:PivotTo(CF(O + V(x, y, z)) * A(0, rad(yaw or 0), 0)) if not mid then local a2 = box() m:PivotTo(m:GetPivot() + V(0, O.Y + y - a2.Y, 0)) end for _, d in m:GetDescendants() do if d:IsA("Light") then d:Destroy() elseif d:IsA("BasePart") then d.Anchored = true d.CanCollide = false end end return m, b - a end   -- keeps the way up the store model was made
local S = SS.Store
local CREAM, TEAL, WOOD, FLOOR = C(236, 206, 158), C(46, 92, 84), C(112, 62, 40), C(176, 104, 66)
-- room: back wall z -8, right wall x 8, floor boards, ceiling
B("Floor", -24, 8, -.5, 0, -8, 14, FLOOR, MT.WoodPlanks) B("Ceiling", -24, 8, 11.6, 12, -8, 14, C(240, 218, 176))
B("BackWall", -24, 8, 0, 11.6, -8.6, -8, CREAM) B("RightWall", 8, 8.6, 0, 11.6, -8.6, 14, CREAM) B("LeftWall", -24.6, -24, 0, 11.6, -8.6, 14, CREAM) B("LensWall", -24, 8, 0, 11.6, 14, 14.6, CREAM)
B("PanelB", -3, 7.9, .6, 4.4, -8, -7.9, TEAL, MT.WoodPlanks) B("RailB", -3, 7.7, 4.4, 4.75, -8, -7.7, WOOD, MT.Wood) B("SkirtB", -3, 7.75, 0, .6, -8, -7.75, WOOD, MT.Wood)
B("Panel", 7.9, 8, .6, 4.4, -8, 14, TEAL, MT.WoodPlanks) B("Rail", 7.7, 8, 4.4, 4.75, -8, 14, WOOD, MT.Wood) B("Skirt", 7.75, 8, 0, .6, -8, 14, WOOD, MT.Wood) B("Crown", 7.6, 8, 11.1, 11.6, -8, 14, C(250, 232, 198)) B("CrownB", -24, 7.6, 11.1, 11.6, -8, -7.6, C(250, 232, 198))
-- fitted kitchen on the back wall, fronts to the room
local kit = S["1489942994"]:Clone() kit.Parent = K local cf, sz = kit:GetBoundingBox() local oven = kit:FindFirstChild("Oven Door", true) local od = oven:IsA("Model") and oven:GetBoundingBox().Position or oven:GetChildren()[1].Position
local fr = cf:VectorToObjectSpace(od - cf.Position) kit.WorldPivot = cf * A(0, fr.Z > 0 and 0 or math.pi, 0) kit:PivotTo(CF()) kit:ScaleTo(.92) local hi = -1e9 for _, d in kit:GetDescendants() do if d:IsA("Light") then d:Destroy() elseif d:IsA("BasePart") then d.Anchored = true end end
for _, d in kit:GetDescendants() do if d:IsA("BasePart") then local q = d.Position.X if q > (_G.CUT or 5.2) then d:Destroy() else hi = math.max(hi, q + (d.Size.Y < 11 and .2 or 0)) end end end kit.WorldPivot = CF(hi, -sz.Y / 2 * .92, -sz.Z / 2 * .92) kit:PivotTo(CF(O + V(_G.KX or -2.6, 0, -8)))   -- the tall plain cupboards are cut away: they made one brown wall
-- table and chairs out of the store set
local set = S["1458975532"]:Clone() set.Parent = K local T, CH = Instance.new("Model"), {} T.Name = "Table" T.Parent = K
for _, d in set:GetDescendants() do if d.Name == "Chair" and d:FindFirstChild("Seat") then table.insert(CH, d) elseif d:IsA("BasePart") and d.Parent.Name == "Table" then d.Parent = T end end
local function chair(i, x, z, face) local c = CH[i] c.Parent = K local seat, b, n = c.Seat.Position, V(0, 0, 0), 0 for _, d in c:GetChildren() do if math.abs(d.Size.X - 2.8) < .06 then b += d.Position n += 1 end end b /= n local f = (seat - b) * V(1, 0, 1) c.WorldPivot = CFrame.lookAt(seat, seat + f) local y = select(2, c:GetBoundingBox()).Y c:PivotTo(CFrame.lookAt(O + V(x, 2.1, z), O + V(x, 2.1, z) + face)) for _, d in c:GetChildren() do d.Anchored = true end end
local tc, ts = T:GetBoundingBox() local top = -1e9 for _, d in T:GetChildren() do d.Anchored = true top = math.max(top, d.Position.Y) end T.WorldPivot = CF(tc.Position.X, top, tc.Position.Z) local TY = 3.45 T:PivotTo(CF(O + V(0, TY - .1, 0)))
chair(1, -.6, -3.35, V(.12, 0, 1)) chair(2, 2.9, 2.5, V(-1, 0, -.75)) set:Destroy()
-- things on the table
put(S["12209263235"], -1.15, TY, .75, 20, .82).Name = "PIE" put(S["4994011903"], .75, TY, 1.1, 175, .9) put(S["2580849802"], 1.75, TY, -.55, 0, .46)
-- on the walls: clock, pictures, a shelf with jars and plates
do local m = S["13044963069"]:Clone() local bc, bs = m:GetBoundingBox() local ax = bs.X < bs.Z and bc.RightVector or bc.LookVector local yaw = math.atan2(ax.X, ax.Z) local c = put(m, 3.1, 8.75, -7.8, (_G.CF or 0) - math.deg(yaw), .72, true) m:Destroy() end   -- squared to the wall
do local sh, z = put(S["130330677724044"], .1, 6.3, -7.1, 19.1, .95) local b = 1e9 for _, d in sh:GetDescendants() do if d:IsA("BasePart") then b = math.min(b, d.Position.Z - d.Size.Z / 2) end end sh:PivotTo(sh:GetPivot() + V(0, 0, O.Z - 7.98 - b)) end   -- squared to the wall, back edge on it
put(S["741650487"], 7.45, 6.4, -4.4, 90, 1.0) put(S["8704290264"], 6.7, 0, -6.6, 0, 1.2)
-- hanging lamp: the only strong light
local LX, LY, LZ = unpack(_G.LAMP or { -1.1, 8.75, -.2 }) local lamp, ls = put(S["10298928014"], LX, LY, LZ, 0, .72) 
do for _, d in lamp:GetDescendants() do if d:IsA("BasePart") and d.Material == MT.Neon then d.Color = C(255, 214, 140) d.CastShadow = false end end end
B("Cord", LX - .05, LX + .05, LY + 1.4, 11.6, LZ - .05, LZ + .05, C(24, 20, 20))
local function light(cls, n, x, y, z, br, rg, col, sh, ang, dir) local p = Instance.new("Part") p.Name = n p.Transparency = 1 p.Anchored = true p.CanCollide = false p.CastShadow = false p.Size = V(.1, .1, .1) p.CFrame = dir and CFrame.lookAt(O + V(x, y, z), O + dir) or CF(O + V(x, y, z)) p.Parent = K local l = Instance.new(cls) l.Name = "KL" l.Brightness = br l.Range = rg l.Color = col l.Shadows = sh if ang then l.Angle = ang l.Face = Enum.NormalId.Front end l.Parent = p return l end
local G = _G.LIT or { bulb = .95, spot = 1.5, wall = .75, fill = .6, amb = C(62, 50, 42), tint = C(255, 234, 188), con = .14, sat = .04, exp = .1, bloom = { .4, 22, 1.7 } }
light("PointLight", "Bulb", LX, LY - .1, LZ, G.bulb, 24, C(255, 206, 140), true) light("SpotLight", "Pool", LX, LY + .1, LZ, G.spot, 18, C(255, 214, 146), true, 110, V(LX, 0, LZ))
light("SpotLight", "WallWash", -2, 9.5, 4, G.wall, 26, C(255, 190, 110), false, 80, V(8, 7, -4)) light("SpotLight", "Fill", 2, 6, 9, G.fill, 22, C(255, 206, 160), false, 90, V(0, 4, -2))
light("PointLight", "Bounce", -1, 10.6, 3, G.bounce or .1, 30, C(255, 214, 160), false) light("PointLight", "Bounce2", -9, 7, 3, .16, 18, C(255, 206, 150), false)
-- people
local function who(n, x, y, z, yaw, face) local r = SS.Outfits[n]:Clone() r.Parent = K r.HumanoidRootPart.CFrame = CF(O + V(x, y, z)) * A(0, rad(yaw), 0) F.set(r, face) return r end
local b = who("Boy", -.6, 2.24 + 1.5 * .84, -3.2, 176, "happy") for _, q in { "RL", "LL" } do R.j(b, q, 88, 4) end R.j(b, "RA", 24, 0) R.j(b, "LA", 14, 0) R.j(b, "NK", -4, 10, -5)
local f = who("Finch", 2.55, 3 * 1.06, -4.75, 160 + 36, "worried") f.HumanoidRootPart.CFrame *= A(rad(-8), 0, 0) R.j(f, "LA", 14, -4) R.j(f, "RA", 0, 0) R.j(f, "NK", -8, -10, 4)
-- light and grade
local L = game.Lighting for _, x in L:GetChildren() do if x:IsA("PostEffect") or x:IsA("Atmosphere") then if x:IsA("PostEffect") then x.Enabled = false else x.Density = 0 x.Haze = 0 end end end
L.GlobalShadows = true L.ClockTime = 0 L.Brightness = 0 L.Ambient = G.amb L.OutdoorAmbient = G.amb L.EnvironmentDiffuseScale = 0 L.EnvironmentSpecularScale = .1 L.ExposureCompensation = G.exp L.ShadowSoftness = .2
local function fx(c) local q = L:FindFirstChildOfClass(c) or Instance.new(c, L) q.Enabled = true return q end local bl, cc = fx("BloomEffect"), fx("ColorCorrectionEffect") bl.Intensity, bl.Size, bl.Threshold = unpack(G.bloom) cc.TintColor = G.tint cc.Contrast = G.con cc.Saturation = G.sat cc.Brightness = 0
return "built, head at " .. tostring(b.Head.Position - O) .. " finch " .. tostring(f.Head.Position - O)
