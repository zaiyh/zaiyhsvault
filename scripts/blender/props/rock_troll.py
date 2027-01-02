"""The dungeon's giant, a rock troll (F Class s66-s68). zaiyh picked design B, "just make them a lot more detailed" (2027-01-01). Parts for acting: troll_skull (with upper teeth, crystals, moss), troll_eyes, troll_lids, troll_jaw (turns about y .9, z 2.5), troll_chest. Front -Y, neck at the origin, head about 7 high.
blender -b -P scripts/blender/props/rock_troll.py -- <out.blend> [look.jpg] [fine 0.055]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *; from sdf_kit import *   # noqa
A = sys.argv[sys.argv.index("--") + 1:]; D_ = float(A[2]) if len(A) > 2 else .055; P = Prop(); rg = np.random.RandomState(21); L = []; put = lambda m, c: L.append((m[0], m[1], c))
STUDIO = D_ > .08; FEW = .34 if STUDIO else 1.0
STONE, DARK_, EDGE_, WARM, LICH, OCHRE, MOSS, BONE = lin(98, 106, 116), lin(10, 12, 18), lin(196, 204, 206), lin(132, 114, 96), lin(150, 172, 158), lin(168, 140, 84), lin(104, 156, 70), lin(236, 216, 166)
def done(n, mat="paint"):                                                      # Studio takes about 20,000 triangles a piece: cut into slabs by place, same name with _1, _2 ...
    if not STUDIO: L and obj(n, L, mat); L.clear(); return
    o = 0; V, F, C = [], [], []
    for v, q, c in L: q = np.array([tuple(f) if len(f) == 4 else (*f, f[2]) for f in q]); V.append(v); F.append(q + o); C.append(np.broadcast_to(c, (len(v), 3))); o += len(v)
    V, F, C = np.vstack(V), np.vstack(F), np.vstack(C); L.clear(); parts = [F]
    while max(len(f) for f in parts) > 8600: i = int(np.argmax([len(f) for f in parts])); f = parts.pop(i); m = V[f].mean(1); a = int(np.argmax(m.max(0) - m.min(0))); k = m[:, a] < np.median(m[:, a]); parts += [f[k], f[~k]]
    for i, f in enumerate(parts): u, g = np.unique(f, return_inverse=True); obj(n + (f"_{i + 1}" if len(parts) > 1 else ""), [(V[u], g.reshape(f.shape), C[u])], mat)
PL = 1.3                                                                       # size of a chiselled slab. Old Souls test 2027-01-01: big clean planes with clear edges read, grit turns to mush
def rough(d, X, Y, Z, s=0, k=1.0):                                             # cut slabs, a few deep cracks, nearly no grit
    u, w = X + .45 * Y, Z + .25 * Y; d = d + k * (.25 * facet(u, w, PL, 5 + s, 1.05) + .05 * facet(X - .5 * Y, Z, .6, 8 + s, .8)); a = np.abs(nz(X, Y, Z, 1.7, 9 + s)); return d + k * (.2 * np.exp(-(a / .03) ** 2) + .006 * nz(X, Y, Z, .2, 2))
def skincol(v, q, s=0):                                                        # every slab its own tone, dark seams, light edges, moss in clear patches
    c, c2 = crease(v, q, 3)[:, None], crease(v, q, 12)[:, None]; N = S.normals(v, q)[:, 2]; n = lambda z, e: nz(*v.T, z, e)[:, None]; tone = facet(v[:, 0] + .45 * v[:, 1], v[:, 2] + .25 * v[:, 1], PL, 5 + s, 0)[:, None]; w = np.clip(facet(v[:, 0] + .45 * v[:, 1], v[:, 2] + .25 * v[:, 1], PL, 5 + s, 0) * 3 - .9, 0, 1)[:, None]
    k = STONE * (1 + .5 * tone + .07 * n(.5, 41)); k = k * (1 - w * .55) + WARM * w * .55; k = k + (DARK_ - k) * np.clip(-c2 * 1.0, 0, .85); k = k + (DARK_ - k) * np.clip(-c, 0, .7); k = k + (EDGE_ - k) * np.clip(c * 1.1, 0, .9)
    m = np.clip(((N - .5)[:, None] * 1.6 + n(1.1, 60 + s) * .9 - .1) * 6, 0, 1); return np.clip(k * (1 - m) + MOSS * (.9 + .25 * n(.25, 62)) * m, 0, 1), m[:, 0]
def near(v, N, p): i = np.argmin(((v - np.array(p)) ** 2).sum(1)); return v[i], N[i]
def stones(v, N, keep, cnt, lo, hi):                                           # loose stones stuck in the skin
    I = np.flatnonzero(keep(v, N)); I = rg.choice(I, cnt)
    for i in I: r = rg.uniform(lo, hi) * rg.uniform(.6, 1.2); m = lathe([(.02, -r), (r * .8, -r * .6), (r, .1 * r), (r * .7, r * .7), (.02, r * .85)], 6); w = m[0] * rg.uniform(.75, 1.35, 3) + rg.uniform(-.1, .1, (len(m[0]), 3)) * r; w = turn(turn(w, 0, rg.uniform(0, 360)), 2, rg.uniform(0, 360)); put((w + v[i] - N[i] * r * .25, m[1]), (STONE if rg.rand() < .7 else WARM) * rg.uniform(.6, 1.35))
def strands(v, N, I, l, w, hang=0., c=MOSS):
    I = I[:int(len(I) * FEW)]
    for i in I: k = l * rg.uniform(.5, 1.4); d = N[i] * (1 - hang) + rg.uniform(-.45, .45, 3); d = d / np.linalg.norm(d); p = v[i] - N[i] * .03; g = np.array([0, 0, -1.0]); T = np.linspace(0, 1, 3 if STUDIO else 6); sw = rg.uniform(-.12, .12, 3) * k * hang; m = tube([p + d * k * ((.8 - .35 * hang) * a * (1 - .45 * a * hang)) + g * k * (.16 * a * a + .85 * hang * a ** 1.5) + sw * math.sin(a * 5) for a in T], w * (1.5 if STUDIO else 1) * (1 - T * .92), 3); put(m, c * rg.uniform(.5, 1.5))
GEM = []
def gems(n): L.extend(GEM); GEM.clear(); done(n)                                # crystals apart: smooth and bright, not stone
def crystal(p, d, h, r, c):
    d = np.array(d, float); d /= np.linalg.norm(d); u = np.cross(d, (.3, .2, .9)); u /= np.linalg.norm(u); w = np.cross(d, u); T = [i * np.pi / 3 + rg.uniform(-.12, .12) for i in range(6)]; R = [[np.array(p) + d * z + k * r * (math.cos(t) * u + math.sin(t) * w) for t in T for _ in (0,)] for z, k in ((-.4, .8), (.0, .95), (h * .7, 1.08), (h * .74, 1.0))]; tip = np.array(p) + d * h + u * r * .25; R.append([tip + .02 * (math.cos(t) * u + math.sin(t) * w) for t in T]); v, q = skin(R); t = np.clip(((v - np.array(p)) @ d) / h, 0, 1)[:, None]; v2 = np.array([v[j] for f in q for j in f]); q2 = np.arange(len(v2)).reshape(-1, 4); t = np.clip(((v2 - np.array(p)) @ d) / h, 0, 1)[:, None]; fl = np.repeat(rg.uniform(.6, 1.35, len(q)), 4)[:, None]; GEM.append((v2, q2, (c * (.25 + .85 * t) + lin(196, 236, 226) * .3 * t ** 3) * fl))
def tooth(p, h, w, d, lean=0, up=1, tip=.78, seed=0):                         # worn slab: stained root, chipped end, a crack
    T = np.linspace(0, 2 * np.pi, 20, endpoint=False); R = []; Q = np.random.RandomState(seed); ch = Q.uniform(0, 6.28)
    for i in range(14):
        t = i / 13; s = (.82 + .3 * math.sin(t * 2.4)) * (1 - (1 - tip) * t ** 3) * (1 if i < 12 else (.86 if i == 12 else .5)); R.append([(w * s * np.sign(math.cos(a)) * abs(math.cos(a)) ** .6 + lean * t * h, d * s * np.sign(math.sin(a)) * abs(math.sin(a)) ** .6, up * h * (t - .16 * (i > 9) * (t - .69) * 3 * max(0, math.cos(a - ch)))) for a in T])
    v, q = skin(R); v = v + .022 * w / .25 * np.stack([nz(*v.T, .16, seed + e) for e in (1, 2, 3)], 1); t = np.clip(np.abs(v[:, 2]) / h, 0, 1)[:, None]; g = nz(v[:, 0] * 4, v[:, 1] * 4, v[:, 2] * .7, .5, seed)[:, None]; k = BONE * (.5 + .55 * t ** .6) * (1 + .16 * g); k = k + (lin(70, 52, 34) - k) * np.clip(.95 - t * 2.6, 0, .8); cr = np.exp(-((v[:, 0] - .25 * w * np.sin(v[:, 2] * 5 + seed)) / (.07 * w)) ** 2)[:, None] * (v[:, 1:2] < 0) * (seed % 2); put((v + np.array(p), q), k * (1 - .75 * cr))
ax = lambda X: np.sqrt(X * X + .004)
def skull(X, Y, Z):
    x = ax(X); d = ell(x, Y, Z, (0, .45, 4.35), (2.35, 2.05, 1.75)); d = U(d, ell(x, Y, Z, (1.75, -.75, 3.35), (.95, .95, .72)), .22); d = U(d, ell(x, Y, Z, (0, -1.35, 3.0), (1.95, 1.35, .62)), .25); d = U(d, cap(x, Y, Z, (1.5, 1.0, 3.3), (1.6, 1.2, 2.3), .9, .7), .3)
    d = U(d, cap(x, Y, Z, (.2, -2.42, 4.5), (2.2, -1.5, 5.1), .4, .56), .08); d = U(d, cap(x, Y, Z, (.3, -1.7, 5.15), (1.7, -1.0, 5.5), .4, .36), .1); d = U(d, cap(x, Y, Z, (0, -1.9, 4.5), (0, -2.6, 3.65), .36, .5), .14); d = U(d, ell(x, Y, Z, (.42, -2.45, 3.5), (.42, .45, .36)), .1); d = U(d, cap(x, Y, Z, (.7, -2.25, 3.5), (1.55, -1.75, 2.95), .2, .24), .1)
    d = cut(d, ell(x, Y, Z, (1.08, -1.95, 4.14), (.6, .8, .36)), .07); d = cut(d, ell(x, Y, Z, (.4, -2.85, 3.38), (.19, .34, .17)), .05); d = cut(d, cap(x, Y, Z, (.75, -2.0, 3.78), (1.6, -1.6, 3.62), .06, .05), .08); d = cut(d, ell(x, Y, Z, (0, -1.1, 2.45), (1.7, 1.7, .42)), .08)
    return rough(d, X, Y, Z, 0)
v, q = sculpt(skull, (-3.6, -3.9, 1.3), (3.6, 3.1, 6.9), D_); N = S.normals(v, q); c, m = skincol(v, q); put((v, q), c); up = lambda v, N: (v[:, 2] > 4.9) & (N[:, 2] > .15)
stones(v, N, lambda v, N: (v[:, 2] > 2.6) & ~((np.abs(np.abs(v[:, 0]) - 1.08) < .6) & (v[:, 1] < -1) & (np.abs(v[:, 2] - 4.1) < .45)), 26, .1, .2); stones(v, N, up, 16, .16, .34)
I = np.flatnonzero((m > .45) & (v[:, 2] > 3)); strands(v, N, rg.choice(I, 2600), .17, .016); I = np.flatnonzero((N[:, 2] < -.2) & (v[:, 2] > 4.35) & (v[:, 2] < 5) & (v[:, 1] < -1.2) & (np.abs(np.abs(v[:, 0]) - 1.1) > .55)); strands(v, N, rg.choice(I, 130), .42, .018, 1.); I = np.flatnonzero((np.abs(v[:, 0]) > 1.7) & (v[:, 2] > 3.2) & (v[:, 2] < 5.2) & (v[:, 1] > -.3)); strands(v, N, rg.choice(I, 420), .75, .02, .9)
for s in (-1, 1):
    for i, (h, w) in enumerate(((.5, .27), (.42, .25), (.6, .24), (.4, .22), (.34, .2))): x = s * (.3 + i * .47); tooth((x, -2.32 + .14 * i ** 1.5, 2.92), h, w * .86, .2, s * .05, -1, .7, i + 3 + (s > 0) * 7)
    for p, d, h, r in (((1.35, .3, 5.7), (.35, .05, 1), 2.1, .42), ((.6, .9, 5.9), (.1, .3, 1), 1.55, .34), ((2.0, .7, 5.1), (.8, .1, 1), 1.5, .34), ((1.75, 1.2, 5.3), (.5, .5, 1), 1.1, .28), ((1.0, .0, 5.75), (.05, -.3, 1), .8, .2), ((2.2, .2, 4.9), (1, -.2, .7), .75, .18)): p0, _ = near(v, N, (s * p[0], p[1], p[2])); crystal(p0, (s * d[0] * rg.uniform(.7, 1.3), d[1], d[2]), h * rg.uniform(.85, 1.15), r, lin(54, 150, 166) if r > .3 else lin(120, 236, 216))
    E = [[(s * (2.05 + e * 1.5), .55 + e * .5 + .1 * math.sin(a), 4.0 + e * .55 + (.62 * (1 - e) ** .7 + .03) * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 12, endpoint=False)] for e in np.linspace(0, 1, 7)]; E = [[(x, y * 1.0 + (.16 if (k % 12) < 6 else -.1), z + .06 * math.sin(k * 2.1 + i * 1.7)) for k, (x, y, z) in enumerate(r)] for i, r in enumerate(E)]; e = skin(E); put(e, STONE * (.8 + .3 * nz(*e[0].T, .3, 5))[:, None])
for _ in range(16): p0, n0 = near(v, N, (rg.uniform(-2.2, 2.2), rg.uniform(-.4, 1.9), 7)); h = rg.uniform(.18, .5); r = rg.uniform(.1, .26); b = p0 + n0 * h * .5 + np.array([0, 0, h * .6]); put(tube([p0 - n0 * .05, p0 + n0 * h * .4 + (0, 0, h * .2), b], [.05, .04, .035], 7), BONE * .95); g = lathe([(.005, r * .62), (r * .55, r * .5), (r * .92, r * .15), (r, -.02), (r * .8, -.05), (.03, .03)], 14, b); put(g, lin(62, 128, 126) * (.7 + .5 * np.clip((g[0][:, 2:3] - b[2]) / r, 0, 1)))
done("troll_skull"); gems("troll_gems_head")
for s in (-1, 1):                                                              # eyes: small, deep, a slit and a dark ring; stone lids over the upper half, angry slant
    C = np.array([s * 1.06, -1.72, 4.13]); R_ = .25; U0 = np.linspace(-np.pi / 2, np.pi / 2, 22); g = lathe([(max(.002, R_ * math.cos(a)), R_ * math.sin(a)) for a in U0], 30); w = turn(g[0], 0, 90); a, b = w[:, 0] / R_, w[:, 2] / R_; rr = np.hypot(a, b)[:, None]; k = np.where(rr < .8, lin(168, 232, 196) * (1.05 - .5 * rr), lin(40, 92, 84)); k = k * (1 + .25 * np.sin(np.arctan2(b, a) * 17))[:, None]; k = np.where(((np.abs(a) < .17 * np.sqrt(np.clip(1 - (b / .78) ** 2, 0, 1))) & (w[:, 1] < 0))[:, None], lin(6, 10, 10), k); put((w + C, g[1]), k)
done("troll_eyes", "glow")
for s in (-1, 1):
    C = np.array([s * 1.06, -1.72, 4.13])
    for (z0, z1, tl) in ((.22, 1.5, .3), (-1.5, -.62, -.12)): U1 = np.linspace(math.asin(max(-1, z0 / 1.0)) if abs(z0) < 1 else -np.pi / 2, math.asin(min(1, z1)) if abs(z1) < 1 else np.pi / 2, 9); g = [[(.33 * math.cos(a) * math.cos(t), -.33 * math.cos(a) * math.sin(t), .33 * math.sin(a)) for t in np.linspace(-.35, np.pi + .35, 22)] for a in U1]; inn = [[(x * .8, y * .8, z * .9) for x, y, z in r] for r in g[::-1]]; e = skin(g + inn, False, False); w = turn(e[0], 1, s * math.degrees(tl) * 1.0); put((w * (1.15, 1, 1) + C, e[1]), STONE * (.62 + .2 * nz(*e[0].T, .1, 4))[:, None])
done("troll_lids")
def jaw(X, Y, Z):
    x = ax(X); d = U(cap(x, Y, Z, (0, -1.95, 1.72), (1.75, -.9, 1.95), .78, .74), cap(x, Y, Z, (1.75, -.9, 1.95), (1.85, .9, 2.45), .7, .6), .25); d = U(d, ell(x, Y, Z, (0, -2.35, 1.4), (.85, .6, .62)), .18); d = U(d, ell(x, Y, Z, (0, -.7, 1.5), (1.6, 1.5, .4)), .2); d = cut(d, ell(x, Y, Z, (0, -.9, 2.45), (1.35, 1.35, .62)), .1); d = cut(d, cap(x, Y, Z, (.2, -2.9, 1.95), (1.6, -1.9, 2.1), .05, .05), .07); return rough(d, X, Y, Z, 3)
v, q = sculpt(jaw, (-3.3, -3.9, .2), (3.3, 2.1, 3.5), D_); N = S.normals(v, q); c, m = skincol(v, q, 3); inside = (ell(np.abs(v[:, 0]), v[:, 1], v[:, 2], (0, -.9, 2.45), (1.4, 1.4, .66)) < .12)[:, None]; put((v, q), np.where(inside, lin(38, 26, 30) * (1 + .3 * nz(*v.T, .2, 4))[:, None], c)); stones(v, N, lambda v, N: (N[:, 1] < .2) & (v[:, 2] < 2.2), 14, .09, .18); I = np.flatnonzero((N[:, 2] < -.05) & (v[:, 1] < -.6) & (v[:, 2] < 1.5)); strands(v, N, rg.choice(I, 620), 1.0, .024, .95); strands(v, N, rg.choice(I, 60), 1.7, .034, 1., lin(96, 78, 58)); I = np.flatnonzero((m > .5) & ~inside[:, 0]); strands(v, N, rg.choice(I, 500), .15, .015)
for s in (-1, 1):
    for i, (h, w) in enumerate(((.6, .25), (.72, .24), (.5, .22), (1.5, .29), (.6, .23), (.45, .2))): x = s * (.28 + i * .43); tooth((x, -2.48 + .13 * i ** 1.65, 2.18), h, w * .84, .22 if i != 3 else .27, s * (.04 if i != 3 else .3), 1, .74 if i != 3 else .36, i + 20 + (s > 0) * 9)
g = ell; v, q = sculpt(lambda X, Y, Z: U(ell(X, Y, Z, (0, -.9, 2.05), (.85, 1.25, .26)), cap(X, Y, Z, (0, -1.9, 2.1), (.1, -2.2, 2.2), .4, .3), .3) + .03 * nz(X, Y, Z, .12, 5) + .08 * np.exp(-(X / .07) ** 2) * (Z > 2), (-1.3, -3, 1.5), (1.3, .7, 2.8), .07); put((v, q), lin(84, 62, 70) * (1 + .3 * nz(*v.T, .15, 3))[:, None]); done("troll_jaw")
def chest(X, Y, Z):
    x = ax(X); d = cap(x, Y, Z, (0, 1.3, 2.9), (0, 1.9, .4), 1.55, 2.3); d = U(d, ell(x, Y, Z, (3.3, 1.9, .9), (2.0, 1.75, 1.6)), .3); d = U(d, ell(x, Y, Z, (1.5, .6, -.6), (1.9, 1.3, 1.5)), .25); d = U(d, cap(x, Y, Z, (2.4, 1.2, 2.2), (4.3, 1.9, 2.1), .55, .7), .12); return rough(np.maximum(d, -Z - 1.3), X, Y, Z, 7, 1.25)
v, q = sculpt(chest, (-6, -1.9, -1.6), (6, 4.6, 5), D_ * 1.45); N = S.normals(v, q); c, m = skincol(v, q, 7); put((v, q), c); stones(v, N, lambda v, N: N[:, 1] < .5, 30, .14, .34); I = np.flatnonzero(m > .45); strands(v, N, rg.choice(I, 2400), .2, .02); I = np.flatnonzero((N[:, 2] < .1) & (v[:, 2] > 0) & (np.abs(v[:, 0]) > 1.5)); strands(v, N, rg.choice(I, 300), .8, .024, .95)
for s in (-1, 1):
    for p, d, h, r in (((3.6, 1.8, 3), (.5, .1, 1), 2.0, .46), ((4.4, 1.6, 2.6), (.9, 0, .9), 1.5, .36), ((3.0, 2.4, 3), (.1, .5, 1), 1.3, .3), ((4.0, 1.0, 2.5), (.6, -.5, .9), .8, .2), ((4.7, 2.2, 2.3), (1, .3, .5), .9, .22)): p0, _ = near(v, N, (s * p[0], p[1], p[2])); crystal(p0, (s * d[0], d[1], d[2]), h * rg.uniform(.85, 1.15), r, lin(54, 150, 166) if r > .29 else lin(120, 236, 216))
t = np.linspace(-1, 1, 30); rope = [(3.0 * a, -1.0 + 1.5 * a * a + .1, 1.35 - 1.5 * (1 - a * a)) for a in t]                # his necklace: rope with a lost shield boss, a tooth, a little bell
for o in (0, np.pi): put(tube([(x + .06 * math.cos(i * 1.3 + o), y - .25 + .06 * math.sin(i * 1.3 + o), z + .06 * math.cos(i * 1.3 + o)) for i, (x, y, z) in enumerate(rope)], .075, 6), lin(150, 126, 84) * .8)
done("troll_chest"); gems("troll_gems_chest")
# arms as loose slabs, each hangs from its joint at the origin down to -Z, back of the arm or hand = front -Y. One set does both sides and every pose: limb_upper 3.0, limb_fore 3.3, limb_palm 1.35, limb_finger .9, limb_tip .75 long
def limb(n, fn, lo, hi, s, k, d, moss, peb):
    v, q = sculpt(lambda X, Y, Z: rough(fn(X, Y, Z), X, Y, Z, s, k), lo, hi, d); N = S.normals(v, q); c, m = skincol(v, q, s); put((v, q), c)
    if peb: stones(v, N, lambda v, N: N[:, 1] < .6, peb, .08, .2)
    I = np.flatnonzero((N[:, 1] < -.2) | (N[:, 2] > .3)); strands(v, N, rg.choice(I, moss), .2, .02); I = np.flatnonzero((N[:, 1] > .2) & (v[:, 2] < -.4)); moss > 300 and strands(v, N, rg.choice(I, moss // 4), .7, .024, .95)
limb("u", lambda X, Y, Z: U(cap(X, Y, Z, (0, 0, -.2), (0, .05, -2.9), 1.12, .8), ell(X, Y, Z, (0, -.25, -.5), (1.35, 1.2, .95)), .2), (-1.9, -1.9, -4.1), (1.9, 1.9, 1.5), 11, .9, D_ * 1.2, 700, 12); done("limb_upper")
limb("f", lambda X, Y, Z: U(U(cap(X, Y, Z, (0, 0, 0), (0, 0, -3.0), .74, 1.05), ell(X, Y, Z, (0, -.3, -2.3), (1.25, 1.05, 1.0)), .2), ell(X, Y, Z, (0, -.35, .05), (.8, .8, .7)), .15), (-1.8, -1.8, -4.4), (1.8, 1.8, 1.2), 12, .9, D_ * 1.2, 800, 12)
for p, d, h, r in (((.5, -1, -1.0), (.3, -1, .35), .95, .22), ((-.3, -1, -1.5), (-.2, -1, .2), .7, .18), ((.1, -1, -.5), (0, -1, .5), .55, .15)): crystal(np.array(p) * (1, .75, 1), d, h, r, lin(54, 150, 166) if r > .2 else lin(120, 236, 216))
done("limb_fore"); gems("limb_gems_fore")
limb("p", lambda X, Y, Z: U(ell(X, Y, Z, (0, 0, -.7), (1.0, .5, .95)), cap(ax(X), Y, Z, (0, -.05, -1.25), (.72, -.05, -1.15), .4, .38), .15), (-1.5, -1.1, -2.1), (1.5, 1.1, .7), 13, .5, D_, 260, 6); done("limb_palm")
limb("g", lambda X, Y, Z: U(cap(X, Y, Z, (0, 0, 0), (0, 0, -.85), .34, .31), ell(X, Y, Z, (0, -.08, -.02), (.4, .4, .32)), .08), (-.8, -.8, -1.5), (.8, .8, .7), 14, .3, D_ * .75, 60, 0); done("limb_finger")
limb("t", lambda X, Y, Z: U(cap(X, Y, Z, (0, 0, 0), (0, 0, -.55), .32, .26), ell(X, Y, Z, (0, -.07, 0), (.37, .37, .3)), .08), (-.8, -.8, -1.2), (.8, .8, .7), 15, .3, D_ * .75, 40, 0); tooth((0, -.14, -.48), .62, .2, .11, 0, -1, .5, 41); done("limb_tip")
P.save(A[0])
if len(A) > 1 and A[1] != "-": look(A[1], (0, -.2, 3.3), 21, yaw=-22, pitch=-2, lens=70, size=(900, 1100), sun=1.15, back=(.006, .012, .018))
