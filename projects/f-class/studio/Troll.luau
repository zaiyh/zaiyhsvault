-- The rock troll that moves. Stiff pieces turned at neck, jaw, lids, elbows, fingers; placed by time, so any frame can be made again alone.
-- local T = require(SS.Troll) T.new(parent, origin, size) T.set{ cf = head, chest = cf, jaw = degrees, lid = 0 open..1 shut, arms = {...} }  arms as in dungeon_ref TROLL(): side, wrist, hand points, back faces, elbow goes, curl, tip curl
-- Timing from zaiyh's three monster Shorts (watched 2027-01-01): pull back .3 s, strike .25 s, overshoot and settle .2 s, then almost still for a second with a blink (.15 s); the jaw opens slowly in pulses and shuts in .1 s.
local SS, V, CF, A, rad = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, math.rad local M, P, O, K = {}, {}, nil, 1
local EYE, HINGE = V(1.46, 4.86, -1.36), V(0, 2.5, .9)
function M.new(parent, o, k) O, K, P = o, k, {} local BK = require(SS.Baked:Clone()) local tmp = Instance.new("Folder") local lib = {} for n, l in require(SS.PaintedMesh:Clone()).build(SS.MeshData.troll_head, tmp) do lib[n] = l end
	local function add(as, key) P[as] = {} local function one(q) local p = q p.Anchored = true p.CanCollide = false p.Size *= k p.Parent = parent table.insert(P[as], { p, p:GetAttribute("Mid") * k }) end if key:sub(1, 3) == "tb_" and key ~= "tb_claw" or key == "th_skull" or key == "th_jaw" then one(BK.get(key)) else local any = false for n, l in lib do if n == key or n:match("^" .. key .. "_%d+$") then for _, q in l do one(q:Clone()) any = true end end end assert(any, key) end end
	for _, n in { "th_skull", "th_jaw", "th_teeth_up", "th_teeth_dn", "th_eyes", "tb_chest" } do add(n, n) end for i = 1, 4 do add("lid" .. i, "th_lid") end
	for a = 1, 2 do for _, n in { "upper", "fore", "palm" } do add(n .. a, "tb_" .. n) end for f = 1, 4 do add("finger" .. a .. f, "tb_finger") add("tip" .. a .. f, "tb_tip") add("claw" .. a .. f, "tb_claw") end end tmp:Destroy() local n = 0 for _, l in P do n += #l end return n end
local function at(n, cf) for _, q in P[n] do q[1].CFrame = CF(O) * cf * CF(q[2]) end end
local function seg(n, p, dir, back) local cf = CFrame.lookAt(p, p + dir, back) * A(math.pi / 2, 0, 0) at(n, cf) return cf end
function M.set(s) local k, h = K, HINGE * K local jw = s.cf * CF(h) * A(rad(-s.jaw), 0, 0) * CF(-h) for _, n in { "th_skull", "th_teeth_up", "th_eyes" } do at(n, s.cf) end at("th_jaw", jw) at("th_teeth_dn", jw) local ch = s.chest or s.cf at("tb_chest", ch)
	for i, x in { -1, 1 } do local e = s.cf * CF(V(EYE.X * x, EYE.Y, EYE.Z) * k) local o = 1 - (s.lid or 0) at("lid" .. i, e * A(0, 0, x * .22 * o) * A(rad(78 * o), 0, 0)) at("lid" .. (i + 2), e * A(rad(-90 - 62 * o), 0, 0)) end
	for i, a in s.arms do local L1, L2 = 3 * k, 3.3 * k local p = (ch * CF(V(a[1] * 3.5, 1.5, 1.5) * k)).Position local d = a[2] - p local D = math.min(d.Magnitude, (L1 + L2) * .985) d = d.Unit local w = p + d * D local x = (L1 * L1 - L2 * L2 + D * D) / (2 * D) local pole = (a[5] - d * a[5]:Dot(d)).Unit local e = p + d * x + pole * math.sqrt(math.max(0, L1 * L1 - x * x))
		seg("upper" .. i, p, e - p, pole) seg("fore" .. i, e, w - e, pole) local H = seg("palm" .. i, w, a[3], a[4])
		local function finger(f, b, c) at("finger" .. i .. f, b) local b2 = b * CF(0, -1.2 * k, 0) * A(-rad(c), 0, 0) at("tip" .. i .. f, b2) at("claw" .. i .. f, b2) end
		for f = -1, 1 do finger(f + 2, H * CF(V(f * .62, -1.28, 0) * k) * A(0, 0, f * .2) * A(-rad(a[6] + f * f * 4), 0, 0), a[7]) end finger(4, H * CF(V(a[1] * .66, -.4, .06) * k) * A(0, 0, a[1] * .9) * A(-rad(a[6] * .8), 0, 0), a[7] * .8) end end
-- keys: { time, value, ease } value is a number or a vector; ease says how it ARRIVES: "s" soft (default), "hit" late and hard, "out" fast then slow, "l" even
local E = { s = function(u) return u * u * (3 - 2 * u) end, hit = function(u) return u ^ 2.4 end, out = function(u) return 1 - (1 - u) ^ 3 end, l = function(u) return u end }
function M.key(t, L) if t <= L[1][1] then return L[1][2] end for i = 2, #L do local a, b = L[i - 1], L[i] if t <= b[1] then return a[2] + (b[2] - a[2]) * E[b[3] or "s"]((t - a[1]) / (b[1] - a[1])) end end return L[#L][2] end
function M.ring(t, t0, size, fade, speed) local h = t - t0 return h < 0 and 0 or size * math.exp(-fade * h) * math.cos(speed * h) end      -- what shakes after a blow at t0
return M
