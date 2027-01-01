-- REDO TEST (zaiyh 2027-01-01: "redo the shots you want along with the prop change"). s11 again with the craft-teardown gaps closed. Put after rough.luau by a still script; the uploaded shot in rough.luau is untouched.
local s11_old = S.s11
function S.s11() local up = s11_old() local b = Act:FindFirstChild("Brother")
	-- 1 the wall behind his head goes into shade, so the lit windows and the skin win: the three lamps that lifted the house are turned down
	for _, x in Pr:GetDescendants() do if x:IsA("SpotLight") and x.Range == 34 then x.Brightness = .12 end end game.Lighting.ExposureCompensation -= .12
	-- the house itself is a dusty blue instead of cream: a darker, cool wall behind a warm face. Marked, so it is only painted once
	for _, p in W.folder("STREET"):GetDescendants() do if p:IsA("BasePart") and not p:GetAttribute("Was") and p.Position.X - o.X > 19 and math.abs(p.Position.Z - o.Z - 22) < 11 and p.Size.Y < 30 then local q = p.Color if q.R > .78 and q.G > .74 and q.B > .68 and q.R - q.B < .2 and q.R >= q.B and math.max(p.Size.X, p.Size.Z) > 3 then p:SetAttribute("Was", q) p.Color = C(92, 116, 138) end end end
	-- 2 a light source in the frame: the porch lantern by their door, left on
	local L = V(20.2, 7.3, 22.5) part("LanternArm", V(1.1, .14, .14), CF(o + L + V(.5, .75, 0)), C(44, 48, 52), MT.Metal) part("LanternHat", V(.95, .16, .95), CF(o + L + V(0, .6, 0)), C(44, 48, 52), MT.Metal) part("LanternFoot", V(.8, .12, .8), CF(o + L - V(0, .6, 0)), C(44, 48, 52), MT.Metal) part("LanternGlow", V(.62, 1.1, .62), CF(o + L), C(255, 206, 120), MT.Neon) for _, s in { { -1, -1 }, { -1, 1 }, { 1, -1 }, { 1, 1 } } do part("LanternBar", V(.08, 1.1, .08), CF(o + L + V(s[1] * .35, 0, s[2] * .35)), C(44, 48, 52), MT.Metal) end
	lamp("PointLight", L - V(1.1, 0, 0), nil, 1.3, 9, C(255, 190, 104)) lamp("SpotLight", V(3, 7, 22), V(9.4, 4, 25.9), .7, 14, C(255, 226, 190), 50)
	-- 3 something near the lens, cut by the edge: leaves of the street tree in the top corner, their shade on the house
	local tr = SS.Store["15799943463"]:Clone() for _, d in tr:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true d.CanCollide = false end end tr:ScaleTo(REDO_TREE or .22) tr.Parent = Pr local cf, z = tr:GetBoundingBox() tr:PivotTo(CF(o + V(5.0, 7.7, 29.1) - cf.Position) * tr:GetPivot())
	-- 4 the badge in place of the little knot: the word is readable in every waist shot
	if SS.MeshData:FindFirstChild("cape_badge") then for _, n in { "CapeKnot", "CapeTie" } do for _, q in b:GetChildren() do if q.Name == n then q.Transparency = 1 end end end local u = b:GetScale() for _, l in require(SS.PaintedMesh:Clone()).build(SS.MeshData.cape_badge, b) do for _, p in l do p.Name = "Badge" p.Anchored = false p.CanCollide = false p.Massless = true p.Size *= u local w = Instance.new("Weld") w.Part0 = b.Torso w.Part1 = p w.C0 = CF((p:GetAttribute("Mid") + V(0, .28, -.5)) * u) w.Parent = p end end end
	return up end
