-- s12, s13: the two boasts. A shark ridden like a horse, a nap on a lion.
-- water thrown up at t0 from a point on the surface, falling back
local function spray(n, seed, p0, vx, k) local q, L = Random.new(seed), {} for i = 1, n do local s = q:NextNumber(.12, .42) * (k or 1) local p = part("Drop", V(s, s, s), AWAY, i % 3 == 0 and C(196, 232, 244) or C(250, 253, 255), MT.SmoothPlastic, BALL) p.CastShadow = false L[i] = { p, V(q:NextNumber(-4, 4) + (vx or 0), q:NextNumber(8, 19), q:NextNumber(-3, 4)), q:NextNumber(0, .22) } end
	return function(t) for _, x in L do local h = t - x[3] local y = x[2].Y * h - 16 * h * h x[1].CFrame = (h <= 0 or y < -.3) and AWAY or CF(o + p0 + V(x[2].X * h, y, x[2].Z * h)) end end end
function S.s12() local sea = borrow(begin("SEA"), function(p) return p.Name:sub(1, 7) == "sea_top" end) local sh, s1, s2 = model("shark"), model("splash"), model("splash", .62) local b, w = who("Brother", "laugh"), who("Wren", "worried") local cp = Wr.cape(b, nil, 7) local sp, fine = spray(54, 5, V(-4.6, 0, 2.4), 1.5), spray(110, 9, V(-4.2, .2, 2.4), 2.4, .38)
	at(w, 5.4, -31.5, 170, 0, 0, .3) R.j(w, "LA", 146, -22) R.j(w, "RA", 146, -22) local fwd = V(.848, 0, .53)
	return function(t) local e = t - .55 local J = CF(o + V(-.6, 6.3 - 9 * e * e, 0) + fwd * 7 * e) * A(0, rad(-122), 0) * A(rad(24 - 40 * e), 0, rad(6 * sin(t * 6))) sh(J) for _, q in sea do q[1].CFrame = q[2] + V(.7 * t, 0, .5 * t) end
		R.at(b, J * CF(0, 3.2, .3) * A(rad(-10 + 14 * e), 0, 0) * A(0, rad(-42), 0)) R.j(b, "RL", 30, 58) R.j(b, "LL", 30, 58) R.j(b, "RA", 168 + 14 * sin(t * 15), 16 + 10 * cos(t * 15)) R.j(b, "LA", 40, -4) R.j(b, "NK", -4, -26, 0) cp(t, { lift = 1.35, flap = 13, wind = V(-1, .75, -.1) })
		local g = sm(-.12, .3, t) - .6 * sm(.5, 1.12, t) s1(CF(o + V(-4.6, -4.2 + 4.1 * g, 2.4))) s2(CF(o + V(-6.4, -3 + 2.8 * g, 3.6)) * A(0, 1.3, 0)) sp(t + .1) fine(t + .16) dolly("s12", t, V(-3, 3.2, 25), V(-2.6, 6.4, 0), V(3.4, 3.2, 25), V(2.4, 6.2, 0), 50, 0) end end
function S.s13() begin("ZOO") local ln, LP = model("lion") local b, w = who("Brother", "sleep"), who("Wren", "dread") Wr.mittens(w, 1) local cp = Wr.cape(b) local sz = {} lamp("SpotLight", V(3, 9, 14), V(0, 7, 0), .7, 24, C(255, 236, 206), 50) for i, q in LP do sz[i] = q[1].Size end
	at(w, -5.4, -10.7, 190, 0, 0, .1) R.j(w, "LA", 50, -14) R.j(w, "RA", 50, -14)
	return function(t) local br = .5 - .5 * cos(t * 2 * pi / 1.72) local k = 1 + .045 * br local L = CF(o + V(.4, 1.62 * k, .4)) * A(0, rad(226), 0) for i, q in LP do q[1].Size = V(sz[i].X, sz[i].Y * k, sz[i].Z) local c = q[2] q[1].CFrame = L * (CF(c.X, c.Y * k, c.Z) * c.Rotation) end
		-- on his front, hips on the lion's back, chest and cheek on the mane, face turned to the lens, near arm hanging; the cape lies over him like a blanket and down the lion's near side
		R.at(b, Wr.onLion(o, k)) R.j(b, "RA", 30, 52) R.j(b, "LA", 158, 20) local kick = bump(.7, .85, 1.0, t) R.j(b, "RL", -14, 6) R.j(b, "LL", -14 - 12 * kick, 6) R.j(b, "NK", 0, -78, 0)
		cp(t, { lay = Wr.lionCape(o, 1, k, .22 * kick) })
		R.j(w, "NK", 0, 10 * sin(t * 26) * .3, 0) dolly("s13", t, V(3.4, 7.4, 21), V(0, 4.6, -1), V(-.6, 8.6, 25.4), V(-.5, 4.8, -1), 46, 0) end end
