-- One acted beat, three ways of animating it (2026-12-30). Same set, light, cape, camera, faces and beat times; only the brother's body differs.
-- Beats: throws the cape over her shoulders .3-.8 | hands at the knot 1.0 | tug 1 at 1.35 | tug 2, harder, at 1.85 | lets go 2.3 | looks up at her by 2.8
local MOON = C(206, 220, 255)
local function moonfill(p, l, b) return lamp("SpotLight", p, l, b, 26, MOON, 74) end
local function plant(r, y) local lo = 1e9 for _, n in { "Left Leg", "Right Leg" } do local l = r[n] local h = l.Size / 2 for _, a in { -1, 1 } do for _, b in { -1, 1 } do lo = math.min(lo, (l.CFrame * V(a * h.X, -h.Y, b * h.Z)).Y) end end end r.HumanoidRootPart.CFrame += V(0, o.Y + y - lo, 0) end
local function ice(r, x, z, yaw) at(r, x, z, yaw, 11, -3) R.j(r, "RA", -20, 14) R.j(r, "LA", -26, 12) R.j(r, "RL", 30, 2) R.j(r, "LL", -8, 2) R.j(r, "NK", 5, 0) plant(r, 0) end
local X, Z, YAW = .92, 1.17, 72   -- where he stands: the knot is .05 left, 1.31 up, 1.15 in front of his middle, so his hands can touch it
local function tugs(t) return bump(1.15, 1.35, 1.6, t) + 1.4 * bump(1.65, 1.85, 2.15, t) end
local function stage() begin("NIGHT") W.folder("NIGHT"):FindFirstChild("TRAIN"):PivotTo(CF(o + V(0, 0, -400)))
	local w, b = who("Wren", "stuck"), who("Brother", "worried") Wr.mittens(w, 1.3) ice(w, -.35, 0, 194) Wr.frost(w, 1) local cp = Wr.cape(w)
	moonfill(V(-2, 6, 13), V(.2, 3, 0), 1.1) lamp("SpotLight", V(5, 8, -9), V(0, 3, 0), 1.6, 26, C(150, 186, 255), 70)
	at(b, X, Z, YAW, 0, 0) for _, k in { "RA", "LA", "RL", "LL", "NK" } do R.j(b, k, 0, 0) end
	local function rest(t) local th, k = sm(.3, .8, t), tugs(t) F.set(b, t > 2.3 and "hopeful" or "worried") cp(t, { lift = 1.25 - .4 * th + .1 * k, flap = 26 - 12 * th + 6 * k, wind = V(-1, .2, .05) }) glide("a", t, V(-6.4, 4.7, 11.6), V(.25, 3.0, 0), 44, .07, -8, .2, 3) end
	return w, b, rest end
-- a: our own way, posed by code
function S.a() local w, b, rest = stage() local u = w:GetScale()
	return function(t) local up, th, kn, go = sm(0, .3, t), sm(.3, .8, t), sm(.8, 1.0, t), sm(2.3, 2.75, t) local k = tugs(t) local step = sin(t * 2.1) * .6
		at(b, X + .06 * k + .12 * go, Z, YAW, -3 * up * (1 - th) + 9 * th * (1 - go) - 8 * k, 1.5 * step) R.j(b, "RL", 3 + 9 * k, 3) R.j(b, "LL", -6 - 5 * k, 3) plant(b, 0)
		local knot, hr = w.Torso.CFrame * V(0, .9 * u, -.74 * u), b.HumanoidRootPart.CFrame
		for _, a in { "RA", "LA" } do local s = a == "RA" and 1 or -1 local p = knot + hr.RightVector * s * (.62 * (1 - th) + .12 + .26 * k) + V(0, .85 * sin(pi * math.clamp(up * .45 + th * .55, 0, 1)) * (1 - kn), 0) - hr.LookVector * (.16 * k)
			p = p:Lerp(hr * V(s * 1.1, -.95, -.3), go) + V(0, .2 * sin(pi * go), 0) local _, short = R.reach(b, a, p)
			for _, m in b.Torso:GetChildren() do if m:IsA("Motor6D") and m.Part1 == b[a == "RA" and "Right Arm" or "Left Arm"] then local d = b.Torso.CFrame:VectorToObjectSpace(short) m.C0 = CF(d.Magnitude > .34 and d.Unit * .34 or d) * m.C0 end end end
		R.j(b, "NK", 6 + 8 * (1 - th) - 16 * th * (1 - go) - 6 * k + 16 * go, -6 + 10 * go, 3 * step) rest(t) end end
-- b, c: a clip made in another tool, baked to one transform per joint per frame (ServerStorage.CapeClips.<name>)
local JOINTS = { "RootJoint", "Neck", "Right Shoulder", "Left Shoulder", "Right Hip", "Left Hip" }
local function played(name) local w, b, rest = stage() local D = game.HttpService:JSONDecode(SS.CapeClips[name].Value) local M = {} for _, m in b:GetDescendants() do if m:IsA("Motor6D") and table.find(JOINTS, m.Name) then M[m.Name] = { m, m.C0 } end end
	return function(t) local f = math.clamp(math.floor(t * 30 + .5) + 1, 1, #D) for n, v in D[f] do local x = M[n] x[1].C0 = x[2] * CF(table.unpack(v)) end rest(t) end end
function S.b() return played("moon") end
function S.c() return played("mcp") end
-- stage only, he stands at rest: the place where the other two tools work
function S.z() local _, _, rest = stage() return function(t) rest(t) end end
-- d: the Moon body again, with the camera keyed in Moon too (ServerStorage.CapeClips.cam), judged on its own
function S.d() local f = played("moon") local K = game.HttpService:JSONDecode(SS.CapeClips.cam.Value) return function(t) f(t) local k = K[math.clamp(math.floor(t * 30 + .5) + 1, 1, #K)] local cf = CF(table.unpack(k, 2)) local c = workspace.CurrentCamera c.CFrame = cf c.FieldOfView = k[1] c.Focus = cf * CF(0, 0, -8) end end
