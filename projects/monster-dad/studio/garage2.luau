-- s9 Uncle Ray caught mid-bite, s10 Dad in the suit dealing the money. Same shape as opening.luau: O.build(), O.pose(shot, t)
local SS, V, CF, A, rad, sin, pi = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.pi local C = Color3.fromRGB
local R, F, S = require(SS.Rig:Clone()), require(SS.Faces:Clone()), require(SS.Suit:Clone()) local O = { length = { s9 = 1.08, s10 = 1.82 } } local G, AWAY = CF(0, 0, 400), CF(0, -900, 400)
local function part(n, s, col, par, mat, sh) local p = Instance.new("Part") p.Name = n p.Size = s p.Color = col p.Material = mat or Enum.Material.SmoothPlastic p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 if sh then p.Shape = sh end p.CFrame = AWAY p.Parent = par return p end
function O.build() require(SS.Mood:Clone()).set("GARAGE") workspace.GARAGE.Key.SpotLight.Brightness = 1.35 local act, g = R.stage() local X = Instance.new("Folder") X.Name = "X" X.Parent = g
	local d = SS.Cast.Dad:Clone() d.Parent = act S.wear(d, false) local r = SS.Cast.Ray:Clone() r.Parent = act local b = SS.Cast.Boy:Clone() b.Parent = act S.head(g)
	for _, p in r:GetChildren() do if p.Name == "Mask" then p:Destroy() end end      -- off duty, no mask: this is when we learn who he is
	local sw = Instance.new("Model") sw.Name = "Sandwich" sw.Parent = X for _, L in require(game.ServerStorage.PaintedMesh:Clone()).build(game.ServerStorage.MeshData.sandwich, sw) do for _, p in L do p.Material = Enum.Material.SmoothPlastic end end sw.WorldPivot = CF()
	for i = 1, 10 do part("Crumb" .. i, V(.055, .05, .055), C(226, 180, 116), X) end for i = 1, 34 do part("Note" .. i, V(1.05, .05, .56), i % 2 == 0 and C(120, 178, 112) or C(140, 194, 126), X) end for _, p in X:GetChildren() do if p.Name:find("^Note") then R.print(p) end end
	local W, W2 = C(150, 104, 66), C(112, 76, 48) part("Table", V(6.6, .22, 1.9), W, X, Enum.Material.Wood) part("TableF", V(6.3, 2.2, 1.6), W, X, Enum.Material.Wood) for i = 1, 3 do part("Slat" .. i, V(6.45, .2, 1.72), W2, X, Enum.Material.Wood) end part("Crate", V(2.3, 1.5, 2), W, X, Enum.Material.Wood) return #g:GetDescendants() end
local function lamp(x, a) workspace.GARAGE.Lamp:PivotTo(CF(x, 11, 404.8) * A(0, 0, rad(a))) end
function O.pose(n, t) local g = R.g local X, d, r, b, h = g.X, g.Dad, g.Ray, g.Boy, g.SuitHead for _, p in X:GetChildren() do if p:IsA("BasePart") then p.CFrame = AWAY end end X.Sandwich:PivotTo(AWAY) for _, p in { d, r, b } do R.at(p, AWAY) end h:PivotTo(AWAY)
	if n == "s9" then      -- a big bite, tears it away, chews; hears his name, and stops dead at 0.55
		local bite = R.sm(.0, .13, t) * (1 - R.sm(.2, .32, t)) local see = R.sm(.53, .61, t) local jolt = R.hit(.55, t) local tear = R.bump(.18, .27, .4, t) local ch = t > .3 and t < .55 and sin(t * 40) or 0 lamp(1.9, 4 * sin(t * 4.2))
		R.at(r, G * CF(0, 3 + .1 * jolt * see, 0) * A(0, rad(-50 + 12 * see), 0) * A(rad(-9 * bite + 7 * tear + 3 * see), 0, 0)) R.j(r, "NK", -20 * bite + 15 * tear + 4 * ch + 4 * see, 12 * (1 - see) + 36 * see, 9 * tear - 5 * see)
		local L = bite - .3 * tear -- the sandwich lies on top of one glove; that arm lifts it to his mouth and lowers it, the other arm hangs
		local want = r.Torso.CFrame * V(.42 - .1 * bite, -.12 + .5 * L - .12 * see, -1.5 + .12 * bite) R.reach(r, "RA", want) R.j(r, "LA", 10 + 16 * see, 12 + 10 * see) R.j(r, "RL", 0, 3) R.j(r, "LL", 0, 3)
		local arm = r["Right Arm"] local tip = arm.CFrame * CF(0, -1, 0) X.Sandwich:PivotTo(CF(tip.Position) * r.Torso.CFrame.Rotation * CF(-.36, .92, .05) * A(rad(2 * ch - 5 * tear), rad(90), 0))
		F.set(r, t < .3 and "calm" or t < .55 and ((t * 9) % 1 < .5 and "chew" or "smug") or "shock")
		for i = 1, 10 do local q = t - .2 - i * .03 if q > 0 then local p = r.Head.CFrame * CF(-.3 + (i * .37) % .6, -.32, -.85) X["Crumb" .. i].CFrame = CF(p.Position + V((i % 3 - 1) * .7 * q, -.4 - .3 * q - 14 * q * q, -.5 * q)) * A(q * 9, i, q * 7) end end
		R.cam((G * CF(.45 - .1 * R.sm(.5, 1.05, t), 5.1, -8.9 + .6 * R.sm(.5, 1.05, t))).Position, (G * CF(.45, 4.2, -.4)).Position, 43, 0)
	else local up = R.sm(1.12, 1.26, t) local jolt = R.hit(1.2, t) lamp(3.1, 3 * sin(t * 4.2 + 1))
		X.Table.CFrame = G * CF(-.55, 2.42, 1.4) X.TableF.CFrame = G * CF(-.55, 1.2, 1.4) for i = 1, 3 do X["Slat" .. i].CFrame = G * CF(-.55, .35 + (i - 1) * .8, 1.4) end X.Crate.CFrame = G * CF(3.05, .75, 2.4) h:PivotTo(G * CF(-.55, 5.7, 6.3) * A(rad(-6), rad(8), rad(6))) X.Crate.CFrame = G * CF(-.5, 4.75, 6.5)
		-- two deals, each one arm: the bundle is stuck to the glove, swings down from shoulder height, lands on the pile and stays; the empty glove lifts away
		local B = { [1] = .36, [-1] = .86 } local TOP, PX, PZ = 2.56, { [1] = 1.5, [-1] = -.05 }, 1.7 local function down(s) return R.sm(B[s] - .2, B[s], t) ^ 1.6 end local function off(s) return R.sm(B[s] + .1, B[s] + .3, t) end
		local h1, h2 = R.hit(B[1], t), R.hit(B[-1], t) local dip = down(1) * (1 - off(1)) + down(-1) * (1 - off(-1)) local sway = down(1) * (1 - off(1)) - down(-1) * (1 - off(-1))
		R.at(d, G * CF(.88 + .12 * sway, 3.72 - .3 * dip + .08 * jolt * up, 3.0 - .22 * dip) * A(rad(-5 - 11 * dip + 5 * up), rad(-9 * sway), 0)) R.at(r, G * CF(-2.35, 3.7 + .1 * jolt * up, 3.2) * A(rad(-5 + 5 * up), rad(-10 + 6 * up), 0))
		local grip = {} for _, s in { 1, -1 } do local k = s == 1 and "RA" or "LA" local lay = (s == 1 and 5 or 5) * .055 local dn, of = down(s), off(s) local hi = V(PX[s] + .28 * s, TOP + lay + .95, 1.7) local lo = V(PX[s], TOP + lay + .5, PZ) local at = hi:Lerp(lo, dn):Lerp(V(PX[s] + .42 * s, 3.55, 1.75), of * (1 - .25 * up)) R.reach(d, k, (G * CF(at)).Position) local a = d[s == 1 and "Right Arm" or "Left Arm"] grip[s] = G:ToObjectSpace(a.CFrame * CF(0, -1.12, 0)) end
		R.j(r, "RA", 6, 3) R.j(r, "LA", 92 + 44 * math.max(0, h1) + 44 * math.max(0, h2) - 50 * up, 6)
		R.j(d, "NK", -3 - 6 * dip * (1 - up) + 12 * up, -12 * sway * (1 - up)) R.j(r, "NK", -3 + 6 * (h1 + h2) * (1 - up) + 12 * up, -12 * (1 - up) + 4 * up)
		F.set(d, up > .5 and "shock" or "happy") F.set(r, up > .5 and "shock" or t > .36 and "grin" or "smug")
		for i = 1, 24 do local p = X["Note" .. i] local wob = ((i * 37) % 13 - 6) * .03 local s = i <= 5 and 1 or i <= 10 and -1 or i <= 17 and 1 or -1 if i <= 10 then p.CFrame = G * CF(PX[s] + wob * .5, TOP + (i - 1) % 5 * .055, PZ + wob * .4) * A(0, wob, 0) else local m = (i - 11) % 7 local land = CF(PX[s], TOP + (5 + m) * .055 + .04 * math.max(0, s == 1 and h1 or h2) * m * .3, PZ) * A(0, .12 * s, 0) local q = grip[s] local inhand = CF(q.Position + V(0, -.42 + m * .055, -.12)) * A(0, .12 * s, 0) p.CFrame = G * (t < B[s] and inhand:Lerp(land, R.sm(B[s] - .06, B[s], t)) or land) end end
		R.cam((G * CF(-.25, 6.6, -7.9 + .8 * R.sm(0, 1.82, t))).Position, (G * CF(-.25, 5.3, 3)).Position, 47, 0) end end
return O
