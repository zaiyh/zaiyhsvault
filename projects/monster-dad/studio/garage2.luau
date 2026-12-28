-- s9 Uncle Ray caught mid-bite, s10 Dad in the suit dealing the money. Same shape as opening.luau: O.build(), O.pose(shot, t)
local SS, V, CF, A, rad, sin, pi = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.pi local C = Color3.fromRGB
local R, F, S = require(SS.Rig:Clone()), require(SS.Faces:Clone()), require(SS.Suit:Clone()) local O = { length = { s9 = 1.08, s10 = 1.82 } } local G, AWAY = CF(0, 0, 400), CF(0, -900, 400)
local function part(n, s, col, par, mat, sh) local p = Instance.new("Part") p.Name = n p.Size = s p.Color = col p.Material = mat or Enum.Material.SmoothPlastic p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 if sh then p.Shape = sh end p.CFrame = AWAY p.Parent = par return p end
function O.build() require(SS.Mood:Clone()).set("GARAGE") workspace.GARAGE.Key.SpotLight.Brightness = 1.35 local act, g = R.stage() local X = Instance.new("Folder") X.Name = "X" X.Parent = g
	local d = SS.Cast.Dad:Clone() d.Parent = act S.wear(d, false) local r = SS.Cast.Ray:Clone() r.Parent = act local b = SS.Cast.Boy:Clone() b.Parent = act S.head(g)
	local m = r:FindFirstChild("Mask") for _, w in r:GetDescendants() do if w:IsA("Weld") and (w.Part1 == m or w.Part0 == m) then w.C0 = CF(0, .5, -.12) * A(rad(-16), 0, 0) * w.C0 end end      -- shoved up on his forehead
	local sw = Instance.new("Model") sw.Name = "Sandwich" sw.Parent = X for _, L in require(game.ServerStorage.PaintedMesh:Clone()).build(game.ServerStorage.MeshData.sandwich, sw) do for _, p in L do p.Material = Enum.Material.SmoothPlastic end end sw.WorldPivot = CF()
	for i = 1, 10 do part("Crumb" .. i, V(.09, .08, .09), C(226, 180, 116), X) end for i = 1, 34 do part("Note" .. i, V(1.05, .05, .56), i % 2 == 0 and C(120, 178, 112) or C(140, 194, 126), X) end
	local W, W2 = C(150, 104, 66), C(112, 76, 48) part("Table", V(4.9, .22, 1.9), W, X, Enum.Material.Wood) part("TableF", V(4.6, 2.2, 1.6), W, X, Enum.Material.Wood) for i = 1, 3 do part("Slat" .. i, V(4.75, .2, 1.72), W2, X, Enum.Material.Wood) end part("Crate", V(2.3, 1.5, 2), W, X, Enum.Material.Wood) return #g:GetDescendants() end
local function lamp(x, a) workspace.GARAGE.Lamp:PivotTo(CF(x, 11, 404.8) * A(0, 0, rad(a))) end
function O.pose(n, t) local g = R.g local X, d, r, b, h = g.X, g.Dad, g.Ray, g.Boy, g.SuitHead for _, p in X:GetChildren() do if p:IsA("BasePart") then p.CFrame = AWAY end end X.Sandwich:PivotTo(AWAY) for _, p in { d, r, b } do R.at(p, AWAY) end h:PivotTo(AWAY)
	if n == "s9" then      -- chews twice, notices us at 0.5, stops; sandwich sinks, crumbs drop
		local see = R.sm(.46, .56, t) local jolt = R.hit(.5, t) lamp(1.9, 4 * sin(t * 4.2)) R.at(r, G * CF(0, 3 + .07 * jolt, 0) * A(0, rad(10 - 6 * see), 0)) local dn = R.sm(.02, .2, t) R.j(r, "NK", 10 * (1 - dn) + 3 * sin(t * 22) * (1 - see) + 5 * see, 12 * (1 - see) - 4 * see, -5 * see)
		R.j(r, "RA", 100 - 24 * dn - 5 * see, -30) R.j(r, "LA", 100 - 24 * dn - 5 * see, -30) R.j(r, "RL", 0, 3) R.j(r, "LL", 0, 3) X.Sandwich:PivotTo(r.Torso.CFrame * CF(0, 1.02 - .6 * dn - .08 * see, -1.72 - .12 * dn) * A(rad(24), 0, rad(3 * sin(t * 9) * (1 - see))))
		F.set(r, t < .06 and "calm" or t < .5 and ((t * 6.5) % 1 < .5 and "chew" or "smug") or "shock")
		for i = 1, 10 do local q = t - .08 - i * .045 if q > 0 then local p = r.Head.CFrame * CF(-.3 + (i * .37) % .6, -.32, -.85) X["Crumb" .. i].CFrame = CF(p.Position + V((i % 3 - 1) * .5 * q, .5 * q - 9 * q * q, -.5 * q)) * A(q * 9, i, q * 7) end end
		R.cam((G * CF(-.35, 4.35, -7.4 + .55 * R.sm(.4, 1, t))).Position, (G * CF(0, 4.3, 0)).Position, 42, 0)
	else local up = R.sm(1.12, 1.26, t) local jolt = R.hit(1.2, t) lamp(3.1, 3 * sin(t * 4.2 + 1))
		X.Table.CFrame = G * CF(-.55, 2.42, 1.4) X.TableF.CFrame = G * CF(-.55, 1.2, 1.4) for i = 1, 3 do X["Slat" .. i].CFrame = G * CF(-.55, .35 + (i - 1) * .8, 1.4) end X.Crate.CFrame = G * CF(3.05, .75, 2.4) h:PivotTo(G * CF(3.05, 1.6, 2.4) * A(0, rad(14), 0))
		-- Dad deals: one note every 0.18 s, left pile, right pile
		local k = math.min(t, 1.12) / .18 local i0 = math.floor(k) local u = k - i0 if t >= 1.12 then u = 1 end local side = i0 % 2 == 0 and 1 or -1
		R.at(d, G * CF(.75, 3 + .1 * jolt, 3.25) * A(rad(-6 + 5 * up), rad(side * -3 * (1 - up)), 0)) R.at(r, G * CF(-1.75, 3 + .1 * jolt, 3.3) * A(rad(-3 + 3 * up), rad(-12 + 8 * up), 0))
		local dip = sin(math.clamp(u, 0, 1) * pi) R.j(d, "RA", 48 + (side == -1 and 16 * dip or 0), -8) R.j(d, "LA", 48 + (side == 1 and 16 * dip or 0), -8) R.j(d, "NK", -24 + 34 * up, side * 7 * (1 - up) + 6 * up) R.j(r, "RA", 40 + 6 * sin(t * 8) * (1 - up), 4) R.j(r, "LA", 40, 4) R.j(r, "NK", -20 + 30 * up, -22 * (1 - up) + 6 * up)
		F.set(d, up > .5 and "shock" or "happy") F.set(r, up > .5 and "shock" or "smug") local base = { 5, 5 }
		for i = 1, 34 do local p = X["Note" .. i] local s = i % 2 == 0 and 1 or -1 local lay = (i - 1) // 2 local px, wob = -.55 + s * 1.05, ((i * 37) % 13 - 6) * .03
			local idx = i - 21 if idx <= i0 - 1 or idx < 0 then p.CFrame = G * CF(px + wob * .5, 2.56 + lay * .055, 1.1 + wob * .4) * A(0, wob, 0) elseif idx == i0 and t < 1.12 then local e = R.sm(0, 1, u) p.CFrame = G * CF(.6 + (px - .6) * e, 3.5 + (2.56 + lay * .055 - 3.5) * e + .35 * sin(e * pi), 1.7 - .6 * e) * A(.5 * (1 - e), wob + (1 - e), .3 * (1 - e)) end end
		-- the boy in the doorway, his back to us: tips his head, taps a foot
		local tap = math.max(0, sin(t * 2 * pi / .36)) R.at(b, G * CF(2.1, 2.25, -1.2) * A(0, rad(172), 0)) R.j(b, "RA", 34, -14) R.j(b, "LA", 34, -14) R.j(b, "RL", 20 * tap, 3) R.j(b, "LL", 0, 3) R.j(b, "NK", 6, 8, -13 * R.sm(.25, .5, t)) F.set(b, "calm")
		R.cam((G * CF(-.2, 6, -10.4 + .6 * R.sm(0, 1.82, t))).Position, (G * CF(-.2, 4.1, 3)).Position, 66, 0) end end
return O
