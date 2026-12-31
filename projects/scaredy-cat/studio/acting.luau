-- Shared acting helpers, put in front of every scene file by scenes.py. O.pose("s1", t) sets everything for one moment, so any frame can be redone alone. x right, y up, z toward the lens; a person at yaw 180 faces +z.
local SS, V, CF, A, C, rad, sin, cos, pi = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB, math.rad, math.sin, math.cos, math.pi local MT = Enum.Material
local R, F, W, Wr = require(SS.Rig:Clone()), require(SS.Faces:Clone()), require(SS.World:Clone()), require(SS.Wear:Clone()) local sm, bump, out = R.sm, R.bump, R.out
local O, cur, up, Act, Pr, o = {}, nil, nil O.frames = { --FRAMES-- } function O.build() cur, up = nil, nil return 1 end
local AWAY = CF(0, -900, 0)
local function begin(n) o = W.use(n) Act, Pr = R.stage() return W.folder(n) end
local function who(n, face, k, id) local r = SS.Outfits[n]:Clone() if k then r:ScaleTo(k) end r.Name = id or n r.Parent = Act F.set(r, face) return r end
-- at: feet on y at x, z, turned yaw, leaning forward, rolled
local function at(r, x, z, yaw, lean, roll, y) R.at(r, CF(o + V(x, (y or 0) + 3 * r:GetScale(), z)) * A(0, rad(yaw), 0) * A(-rad(lean or 0), 0, rad(roll or 0))) end
local function part(n, s, cf, col, mat, shape) local p = Instance.new("Part") p.Name = n p.Size = s p.CFrame = cf p.Color = col p.Material = mat or MT.SmoothPlastic p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 if shape then p.Shape = shape end p.Parent = Pr return p end
local BALL, CYL = Enum.PartType.Ball, Enum.PartType.Cylinder
local function lamp(cls, p, l, b, r, col, ang, sh) local q = part("Lamp", V(.1, .1, .1), l and CFrame.lookAt(o + p, o + l) or CF(o + p), col) q.Transparency = 1 q.CastShadow = false local x = Instance.new(cls) x.Brightness = b x.Range = r x.Color = col x.Shadows = sh or false if ang then x.Angle = ang x.Face = Enum.NormalId.Front end x.Parent = q return x, q end
-- the slow camera (zaiyh 2026-12-29): creeps in by share k AND swings yaw degrees AND climbs, at one even speed; the chosen framing is the middle of the move
local function glide(s, t, p, l, fov, k, yaw, rise, roll) local e = t * 30 / O.frames[s] local q = l + A(0, rad((yaw or 0) * (e - .5)), 0):VectorToWorldSpace(p - l) * (1 - (k or .1) * (e - .5)) + V(0, (rise or 0) * (e - .5), 0) R.cam(o + q, o + l, fov, roll) end
-- several props moved as one: rig{ {part, offset}, ... } -> move(cf)
local function rigid(L) return function(cf) for _, q in L do q[1].CFrame = cf * q[2] end end end
-- a sculpted model (library/props, one skin): model("bird", .8) -> move(cf), parts
local function model(set, k) k = k or 1 local L = {} for _, l in require(SS.PaintedMesh:Clone()).build(SS.MeshData[set], Pr) do for _, p in l do p.Anchored = true p.CanCollide = false p.Size *= k table.insert(L, { p, CF(p:GetAttribute("Mid") * k) }) end end return rigid(L), L end
-- a store model h studs tall, pivot at the middle of its underside, turned so it faces its own -z by adding yaw
local function store(id, h, yaw) local m = SS.Store[id]:Clone() local function box() local a, b = V(1e9, 1e9, 1e9), V(-1e9, -1e9, -1e9) for _, d in m:GetDescendants() do if d:IsA("BasePart") then local s, c = d.Size / 2, d.CFrame for i = -1, 1, 2 do for j = -1, 1, 2 do for l = -1, 1, 2 do local q = c * V(i * s.X, j * s.Y, l * s.Z) a = a:Min(q) b = b:Max(q) end end end end end return a, b end
	for _, d in m:GetDescendants() do if d:IsA("Light") or d:IsA("LuaSourceContainer") then d:Destroy() elseif d:IsA("BasePart") then d.Anchored = true d.CanCollide = false end end local a, b = box() m:ScaleTo(m:GetScale() * h / (b.Y - a.Y)) a, b = box() m.WorldPivot = CF((a.X + b.X) / 2, a.Y, (a.Z + b.Z) / 2) * A(0, rad(yaw or 0), 0) m.Parent = Pr return m, b - a end
-- ice bursting off a person at t0: chips thrown from the body, falling and tumbling
local ICE = C(214, 238, 255) local function burst(r, t0, n, seed) local q, L = Random.new(seed or 3), {} for i = 1, n or 34 do local s = q:NextNumber(.1, .34) local p = Instance.new(i % 3 == 0 and "Part" or "WedgePart") p.Name = "Chip" p.Anchored = true p.CanCollide = false p.CastShadow = false p.Size = V(s, s * q:NextNumber(.6, 1.5), s * .5) p.Color = i % 4 == 0 and C(255, 255, 255) or ICE p.Material = MT.SmoothPlastic p.CFrame = AWAY p.Parent = Pr local a = q:NextNumber(0, 2 * pi) L[i] = { p, V(cos(a) * .9, q:NextNumber(-2.6, 2), sin(a) * .7), V(cos(a) * q:NextNumber(3, 9), q:NextNumber(2, 9), sin(a) * q:NextNumber(3, 9)), q:NextNumber(-14, 14), q:NextNumber(-12, 12) } end
	return function(t) local h = t - t0 local c = r.Torso.CFrame for _, x in L do if h <= 0 then x[1].CFrame = AWAY else local p = c.Position + (x[2] + x[3] * h) * r:GetScale() + V(0, -15 * h * h, 0) if p.Y < o.Y + .06 then p = V(p.X, o.Y + .06, p.Z) end x[1].CFrame = CF(p) * A(x[4] * h, x[5] * h, 0) end end end end
-- sheets of paper thrown at t0 from a point
local function papers(n, seed, col) local q, L = Random.new(seed), {} for i = 1, n do local p = part("Letter", V(.62, .02, .42), AWAY, i % 3 == 0 and C(236, 214, 170) or col or C(250, 248, 240)) L[i] = { p, V(q:NextNumber(-2.4, 2.4), q:NextNumber(4, 8.5), q:NextNumber(-1.2, 2.6)), q:NextNumber(-7, 7), q:NextNumber(-6, 6), q:NextNumber(0, 6) } end
	return function(t, p0) for _, x in L do if t <= 0 then x[1].CFrame = AWAY else local v = 1 - math.exp(-2.2 * t) local p = p0 + V(x[2].X * v, x[2].Y * v / 2.2 - 2.4 * t * t / (1 + t), x[2].Z * v) + V(.3 * sin(t * 5 + x[5]), 0, 0) if p.Y < o.Y + .12 then p = V(p.X, o.Y + .12, p.Z) end x[1].CFrame = CF(p) * A(x[3] * t, x[5], x[4] * t) end end end end
local TALK = { "talk", "calm", "talk", "grin", "talk", "laugh" } local function chat(r, t, i) F.set(r, TALK[(math.floor(t * 5.5) + (i or 0)) % #TALK + 1]) end
-- a walk: legs from the distance covered, so planted feet stay planted
local function walk(r, x, z, yaw, t, v, ph) local k = r:GetScale() local w = t * v / (1.5 * k) * pi + (ph or 0) local s = sin(w) R.at(r, CF(o + V(x, 0, z)) * A(0, rad(yaw), 0) * CF(0, (3 - .09 + .09 * math.abs(cos(w))) * k, -v * t) * A(rad(-3), 0, 0)) R.j(r, "RL", 31 * s + 3, 0) R.j(r, "LL", -31 * s + 3, 0) R.j(r, "RA", -27 * s, 5) R.j(r, "LA", 27 * s, 5) R.j(r, "NK", 2, 0) return s end
local S = {}
