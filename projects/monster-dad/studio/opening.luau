-- s1-s3, the garage. O.build() puts the people in; O.pose("s1", t) sets everything for one moment, so any frame can be redone alone
local SS, V, CF, A, rad, sin = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin
local R, F, S = require(SS.Rig:Clone()), require(SS.Faces:Clone()), require(SS.Suit:Clone()) local O = { length = { s1 = 1.9, s2 = 1.333, s3 = 1.6 } } local G = CF(0, 0, 400) local H = 4.0
function O.build() require(SS.Mood:Clone()).set("GARAGE") workspace.GARAGE.Key.SpotLight.Brightness = 2.6 local act, g = R.stage()
	local d = SS.Cast.Dad:Clone() d.Parent = act S.wear(d, false) local b = SS.Cast.Boy:Clone() b.Parent = act S.head(g)
	for i = 0, 1 do local z = 1.9 + i * .1 local q = i == 0 and 2.6 or 2.3 local function box(s, p, c) local x = Instance.new("Part") x.Anchored = true x.CanCollide = false x.Size = s x.CFrame = G * CF(p) * A(0, i * .16 - .06, 0) x.Color = c x.Material = Enum.Material.Wood x.Parent = g end
		box(V(q, 2.15, q), V(.35 + i * .1, 1.075 + i * 2.15, z), Color3.fromRGB(150, 104, 66)) for _, y in { .16, 1.99 } do box(V(q + .12, .26, q + .12), V(.35 + i * .1, y + i * 2.15, z), Color3.fromRGB(112, 76, 48)) end end
	for i = 1, 12 do local p = Instance.new("Part") p.Name = "Puff" .. i p.Anchored = true p.CanCollide = false p.Transparency = 1 p.Size = V(.1, .1, .1) p.Parent = g local q = Instance.new("BillboardGui") q.Size = UDim2.fromScale(10, 10) q.LightInfluence = 0 q.Parent = p
		local m = Instance.new("ImageLabel") m.BackgroundTransparency = 1 m.Size = UDim2.fromScale(1, 1) m.Image = "rbxasset://textures/particles/smoke_main.dds" m.ImageTransparency = 1 m.ImageColor3 = Color3.fromRGB(255, 240, 220) m.Rotation = i * 47 m.Parent = q end
	-- a soft light on the boy only, from the lamp's side
	local fp = Instance.new("Part") fp.Name = "BoyLight" fp.Size = V(.2, .2, .2) fp.Transparency = 1 fp.Anchored = true fp.CanCollide = false fp.CFrame = G * CF(2.6, 8.6, -2.2) fp.Parent = g local fl = Instance.new("SpotLight") fl.Face = Enum.NormalId.Front fl.Angle = 52 fl.Range = 12 fl.Brightness = 1.7 fl.Color = Color3.fromRGB(255, 222, 180) fl.Shadows = false fl.Parent = fp fp.CFrame = CFrame.lookAt(fp.Position, (G * CF(.9, 7.6, 1.8)).Position)
	O.g = g return #g:GetDescendants() end
local function steam(g, t, c, amt) for i = 1, 12 do local p = g["Puff" .. i] local a = i * 2.4 local life = .9 local u = ((t + i * .137) % life) / life local s = (.5 + 1.3 * u) p.CFrame = CF(c + V(math.cos(a) * (.45 + .7 * u), .1 + 1.7 * u, math.sin(a) * (.3 + .4 * u))) p.BillboardGui.Size = UDim2.fromScale(s * 7, s * 7) p.BillboardGui.ImageLabel.ImageTransparency = 1 - amt * .26 * (1 - u) * math.min(1, u * 6) end end
local function lamp(a) local l = workspace.GARAGE.Lamp l:PivotTo(CF(0, 11, 404.8) * A(0, 0, rad(a))) end
local function blink(t, a) return t > a and t < a + .1 end
local POP = 1.42      -- the head comes off on the word "off" (1.48 s); before that, two slow tugs
function O.pose(n, t) local g = R.g local d, b, h = g.Dad, g.Boy, g.SuitHead local T = n == "s1" and (t < POP and t / POP * .55 or .55 + (t - POP) * 1.25) or n == "s2" and 1.9 + t or 3.233 + t
	-- the lamp was knocked by the pop at 0.55 and keeps swinging, slower and slower, through all three shots
	lamp(3 * sin(T * 4) * math.min(1, T * 3) * (T < .55 and .4 or 0) + (T >= .55 and 9 * math.exp(-.42 * (T - .55)) * sin((T - .55) * 4.4) or 0))
	-- the pull: squat, haul, it sinks back; squat, haul harder; squat, and off it comes. Then its weight tips the boy back
	local on = n == "s1" and t < POP local k1, k2 = on and R.bump(.22, .4, .58, t) or 0, on and R.bump(.76, .94, 1.12, t) or 0 local k = k1 + k2 local sq = on and R.bump(-.1, .1, .26, t) + R.bump(.56, .68, .8, t) + R.bump(1.1, 1.26, 1.4, t) or 0
	local tug = .75 * k1 + .95 * k2 + (on and .3 * R.sm(1.33, POP, t) or 0) local up = T < .55 and tug or .3 + .97 * R.out(.55, .95, T) + .22 * R.hit(.8, T) local back = R.sm(.84, 1.3, T) local w = .75 * sin((T - 1) * 8) * math.exp(-1.5 * math.max(0, T - 1)) * (T > 1 and 1 or 0)
	local hc = V(-1.15 * back + w * .3, 3.98 + up - .8 * back, .02 + 1.15 * back) h:PivotTo(G * CF(hc) * A(rad(-4 * back + 7 * k * sin(t * 30)), rad(-6 * back), rad(-9 * back + w * 14 + 6 * k1 - 7 * k2)))
	-- he stands on the boxes right behind it, throws his weight back on each haul, and both hands stay on the horns
	R.at(b, G * CF(.45 - .85 * back + w * .3, 6.55 + .9 * up * (1 - back) - .13 * sq, 1.12 + 1.5 * back + .3 * k) * A(rad(-14 - 14 * sq + 18 * k + 26 * back + 4 * w), 0, rad(w * 10 + 5 * k1 - 6 * k2)))
	local hp = h:GetPivot() local gr, gl for _ = 1, 8 do local a, u = R.reach(b, "RA", hp * V(1.3, 2.3, .05)) local c, v = R.reach(b, "LA", hp * V(-1.3, 2.3, .05)) gr, gl = a, c if math.max(a, c) < .05 then break end b.HumanoidRootPart.CFrame += (u + v) * .7 end O.gap = { (R.reach(b, "RA", hp * V(1.3, 2.3, .05))), (R.reach(b, "LA", hp * V(-1.3, 2.3, .05))) } R.j(b, "RL", 8 - 24 * back + 14 * w - 34 * k, 5 + 20 * sq) R.j(b, "LL", -4 + 14 * back - 14 * w - 22 * k, 5 + 20 * sq)
	R.j(b, "NK", n == "s1" and -14 - 8 * sq + 24 * k + 6 * back or -8 - 14 * R.sm(2.12, 2.3, T), 0, 5 * k * sin(t * 34)) F.set(b, T < .55 and "strain" or T < 2.26 and "laugh" or "shock")
	-- Dad: hauled up by each tug with his arms flying out, drops when it slips back; then sees who did it, and freezes
	local lift = T < .55 and tug * .72 or .2 * R.hit(.55, T) local lean = n == "s3" and 18 * R.out(3.25, 3.62, T) - 7 * R.bump(.95, 1.08, 1.3, t) or 0 local yaw = n == "s3" and 14 or 0
	R.at(d, G * CF(n == "s3" and .1 or 0, 3 + lift - (n == "s3" and .16 or 0), n == "s3" and -.75 * R.out(3.25, 3.62, T) or 0) * A(0, rad(yaw), 0) * A(rad(-lean + 5 * k - 4 * sq), 0, rad(4 * k1 - 5 * k2)))
	local arm = T < .55 and 14 + 46 * k + 8 * k * sin(t * 30) or 40 * math.max(0, 1 - (T - .55) * 2) + 7 local caught = n == "s2" and R.sm(.78, .86, t) or 0 R.j(d, "RA", 6 + lean * .8 + 14 * k, arm + 16 * caught) R.j(d, "LA", 6 + lean * .8 + 14 * k, arm + 16 * caught) R.j(d, "RL", lean, 0) R.j(d, "LL", lean, 0)
	local look = n == "s2" and R.sm(.14, .28, t) - R.sm(.74, .82, t) or 0 local door = n == "s3" and R.sm(.42, .54, t) - R.sm(1.06, 1.18, t) or 0 local shake = T > .75 and T < 1.9 and 16 * sin(T * 21) * (1 - R.sm(1.35, 1.75, T)) or 0
	R.j(d, "NK", n == "s3" and 17 + 3 * sin(T * 13) * (t < .7 and 1 or 0) - 4 * door or 4 + 32 * look + 5 * caught + 7 * k, n == "s3" and -6 + 44 * door or shake + 32 * look - 5 * caught, n == "s3" and 5 or 7 * look)
	local fc = "daze" if n == "s2" then fc = t < .04 and "daze" or t < .78 and "worried" or "shock" elseif n == "s3" then if t < .1 then fc = "guilty" elseif t < .7 then fc = (t * 7.5) % 1 < .55 and "whisper" or "whisper2" elseif t < 1.1 then fc = "worried" else fc = "guilty" end end F.set(d, fc)
	steam(g, T, V(0, 4.1, 400) + (n == "s3" and V(0, 0, -.6) or V()), T < .5 and .5 or math.max(.25, 1.25 - (T - .55) * .45))
	local th = g.Throat if not th then th = Instance.new("Part") th.Name = "Throat" th.Size = V(1.5, .95, .06) th.Color = Color3.fromRGB(26, 10, 24) th.Material = Enum.Material.SmoothPlastic th.Anchored = true th.CanCollide = false th.CastShadow = false th.Parent = workspace.ShotProps end th.CFrame = n == "s1" and t < POP - .03 and d.Head.CFrame * CF(0, .08, -.74) or CF(0, -900, 400)      -- a dark lining in its mouth: he is in there, but nobody sees him until it lifts
	if n == "s1" then local k = R.sm(0, .2, t) local z = R.sm(.2, 1.9, t) R.cam((G * CF(3.4 - 1.9 * z, 4.5 - .6 * z, -8.3 - 1.5 * z)).Position, (G * CF(.25, 5 - .1 * z, .5)).Position, 47 - 3 * z, 15 * (1 - k) + .8 * R.hit(POP, t))
	elseif n == "s2" then workspace.GARAGE.Key.SpotLight.Brightness = 2.3 local z = t / 1.333 R.cam((G * CF(-2.5 + .2 * z, 4.0, -6.1 + 1.05 * z)).Position, (G * CF(-.35, 5.2, .4)).Position, 46, -4)
	else local z = t / 1.6 workspace.GARAGE.Key.SpotLight.Brightness = 2 R.cam((G * CF(-1.7 + .3 * z, 4.0, -6.5 + .7 * z)).Position, (G * CF(-.15, 4.6, -.6)).Position, 39, -2) end end
return O
