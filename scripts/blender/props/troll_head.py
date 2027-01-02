"""The rock troll's head, third version (F Class). zaiyh's monster references 2027-01-01: one clear skin pattern of cracked plates, dark above, pale lip, real gums, clean sharp teeth, big eyes under heavy slanted brows, wet shine. Nothing else on him.
Carved very fine, then baked: th_skull and th_jaw = light mesh + colour and bump pictures (bake_kit.py). Teeth, gums, eyes, claws are painted meshes. Front -Y, neck at the origin, jaw turns about y .9, z 2.5.
blender -b -P scripts/blender/props/troll_head.py -- <out.blend> <bake folder> [look.jpg]"""
import sys, time; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *; from sdf_kit import *; import bake_kit as K   # noqa
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); D = .04; T0 = time.time()
ax = lambda X: np.sqrt(X * X + .003)
def chain(x, Y, Z, pts, rs, k=.12):
    d = cap(x, Y, Z, pts[0], pts[1], rs[0], rs[1])
    for i in range(1, len(pts) - 1): d = U(d, cap(x, Y, Z, pts[i], pts[i + 1], rs[i], rs[i + 1]), k)
    return d
LIP = [(0, -3.4, 3.12), (1.35, -2.95, 3.16), (2.15, -1.6, 3.1), (2.35, .5, 3.05)]; HORN = [(1.75, -.75, 5.75), (2.75, .0, 6.7), (3.35, .0, 7.9), (3.1, -.7, 9.0), (2.5, -1.3, 9.6)]; BROW = [(.42, -2.25, 4.9), (1.3, -2.1, 5.52), (2.35, -1.0, 6.0)]
def skull(X, Y, Z):
    x = ax(X); d = ell(x, Y, Z, (0, .6, 4.5), (2.35, 2.1, 1.75)); d = U(d, ell(x, Y, Z, (0, -1.55, 3.75), (2.15, 1.95, .95)), .35); d = U(d, ell(x, Y, Z, (1.9, .1, 3.75), (.85, 1.3, .9)), .25)
    d = U(d, chain(x, Y, Z, LIP, (.27, .28, .28, .32)), .2); d = U(d, ell(x, Y, Z, (.66, -3.0, 4.0), (.5, .58, .44)), .2); d = U(d, chain(x, Y, Z, BROW, (.3, .46, .58)), .1); d = U(d, cap(x, Y, Z, (0, -1.7, 4.9), (0, .2, 6.1), .32, .5), .25)
    d = cut(d, ell(x, Y, Z, (1.5, -2.0, 4.84), (.72, .8, .42)), .1); d = cut(d, ell(x, Y, Z, (.7, -3.5, 4.1), (.2, .6, .19)), .08); d = cut(d, cap(x, Y, Z, (.35, -2.5, 4.4), (1.1, -2.2, 4.1), .05, .05), .1); d = cut(d, ell(x, Y, Z, (0, -1.1, 2.55), (1.95, 2.15, .62)), .08)
    return U(d, chain(x, Y, Z, HORN, (.66, .5, .36, .2, .04)), .18)
JL = [(0, -3.05, 1.95), (1.3, -2.6, 2.0), (2.05, -1.3, 2.05), (2.2, .7, 2.45)]
def jaw(X, Y, Z):
    x = ax(X); d = chain(x, Y, Z, JL, (.27, .28, .29, .4)); d = U(d, chain(x, Y, Z, [(0, -2.7, 1.35), (1.3, -2.1, 1.35), (1.9, .5, 1.9)], (.66, .64, .6)), .4); d = U(d, ell(x, Y, Z, (0, -.9, 1.25), (1.7, 2.0, .5)), .25); d = U(d, ell(x, Y, Z, (0, -3.05, 1.1), (.55, .42, .42)), .15); return cut(d, ell(x, Y, Z, (0, -.7, 2.35), (1.6, 1.85, .75)), .1)
def cells(p, s, seed):                                                         # cracked plates in space: distance to the nearest gap, and a number per plate
    R = np.random.RandomState(seed); J = R.uniform(-.4, .4, (16, 16, 16, 3)); H = R.uniform(0, 1, (16, 16, 16)); q = p / s + 800.3; i = np.floor(q).astype(int); a, b = np.full(len(p), 9.), np.full(len(p), 9.); h = np.zeros(len(p))
    for o in np.ndindex(3, 3, 3):
        c = i + np.array(o) - 1; m = tuple((c % 16).T); d = np.linalg.norm(q - c - .5 - J[m], axis=1); k = d < a; b = np.where(k, a, np.minimum(b, d)); h = np.where(k, H[m], h); a = np.where(k, d, a)
    return b - a, h
def dist(v, pts): x = np.abs(v[:, 0]); return np.min([cap(x, v[:, 1], v[:, 2], pts[i], pts[i + 1], 0, 0) for i in range(len(pts) - 1)], 0)
SS = lambda a, lo, hi: (lambda t: t * t * (3 - 2 * t))(np.clip((a - lo) / (hi - lo), 0, 1))
TOP, TOP2, PALE_, GAP, MOSS, HRN = lin(52, 72, 84), lin(112, 134, 138), lin(226, 208, 158), lin(8, 11, 14), lin(104, 136, 62), lin(70, 66, 66)
def fine(v, q):                                                                # every face in four, so the small cracks have room
    q = np.asarray(q); E = np.sort(np.stack([q, np.roll(q, -1, 1)], 2).reshape(-1, 2), 1); u, i = np.unique(E[:, 0].astype(np.int64) * len(v) + E[:, 1], return_inverse=True); i = i.reshape(-1, 4) + len(v); m = (v[u // len(v)] + v[u % len(v)]) / 2; c = np.arange(len(q)) + len(v) + len(u); V_ = np.vstack([v, m, v[q].mean(1)]); Q = np.vstack([np.stack([q[:, k], i[:, k], c, i[:, k - 1]], 1) for k in range(4)]); return S.smooth(Q, V_.astype("f8"), 2), Q
SCARS = [[(.55, -3.3, 4.75), (1.1, -2.75, 4.15), (1.75, -2.1, 2.95)], [(1.05, -3.2, 4.6), (1.55, -2.6, 4.05), (2.15, -1.7, 3.0)], [(.95, -2.3, 5.75), (1.5, -2.35, 5.3), (1.7, -2.2, 5.05)]]
def finish(v, q, lips, seed, horn=None, sc=1., calm=None):
    v, q = fine(v, q)
    N = S.normals(v, q); w = v + .07 * np.stack([nz(*v.T, .5, e) for e in (1, 2, 3)], 1); lip = 1 - SS(dist(v, lips) + .07 * nz(*v.T, .35, 7), .27, .4); hn = np.zeros(len(v)) if horn is None else SS(v[:, 2] - .25 * np.abs(v[:, 0]) + .06 * nz(*v.T, .3, 8), 5.6, 5.95) * (np.abs(v[:, 0]) > 1.5)
    g1, h1 = cells(w * (1, 1, 1.15), .74 * sc, seed); g2, h2 = cells(w * (.8, .8, 1), .42, seed + 1); g = np.where(lip > .5, g2 * .8, g1); h = np.where(lip > .5, h2, h1); dome = SS(g, .0, .34); gap = 1 - SS(g, .03, .13)
    t = dist(v, horn) * 0 + v[:, 2] if horn is not None else 0; rings = .05 * np.abs(np.sin(8.5 * (v[:, 2] + .25 * nz(*v.T, .5, 4)))) if horn is not None else 0; sharp = facet(v[:, 0] * 1.3 + v[:, 1] * .6, v[:, 2] + v[:, 1] * .5, .33, seed + 5, .8)
    bump = (.1 * dome + .1 * (h - .5) * dome + .05 * sharp * (1 - lip)) * (1 - .62 * lip) + .008 * nz(*v.T, .05, 9); bump = bump * (1 - hn) + hn * (rings + .012 * nz(v[:, 0] * 5, v[:, 1] * 5, v[:, 2], .2, 3)); g3, h3 = cells(w * 1.0 + 3, .2 * sc, seed + 2); cr = (1 - SS(g3, .0, .1)) * SS(np.where(lip > .5, h2, h1) + .3 * nz(*v.T, .5 * sc, 31), .45, .75) * dome * (1 - hn); pit = SS(nz(*v.T, .075 * sc, 33), .62, .8) * dome * (1 - hn); hair = np.exp(-(nz(*(v + .1 * nz(*v.T, .2, 40)[:, None]).T, .42 * sc, 35) / .035) ** 2) * dome * (1 - hn); chip = (1 - SS(np.abs(g - .2), .04, .13)) * SS(nz(*v.T, .16 * sc, 37), .05, .4) * (1 - hn)
    scar = np.zeros(len(v))
    if horn is not None:
        for s_ in SCARS: scar = np.maximum(scar, 1 - SS(np.min([cap(-v[:, 0], 0 * v[:, 1], v[:, 2], (s_[i][0], 0, s_[i][2]), (s_[i + 1][0], 0, s_[i + 1][2]), 0, 0) for i in range(2)], 0) + .03 * nz(*v.T, .12, 39), .035, .11))
        scar = scar * SS(-v[:, 1], .9, 1.3) * SS(-N[:, 1], .05, .3)   # seen from the front, so the cut lies on the skin
    hc = hn * (np.exp(-(nz(v[:, 0] * 3, v[:, 1] * 3, v[:, 2] * .8, .35, 41) / .05) ** 2)); bump = bump - (.022 * cr + .016 * pit + .014 * hair + .03 * chip) * min(1, sc * 1.2) - .12 * scar - .03 * hc; C0 = np.ones(len(v)) if calm is None else calm(v); v2 = v + N * (bump * C0)[:, None] * min(1, sc * 1.1)
    f = lambda a: a[:, None]; k = TOP + (TOP2 - TOP) * f(np.clip(h * 1.1 - .15, 0, 1) ** 1.5); k = k + (MOSS * .55 - k) * f(SS(nz(*v.T, .9, 21) + .5 * N[:, 2], .55, .9) * .75); k = k * (1 + .35 * f(np.clip(N[:, 2], -.6, 1))); k = k + (PALE_ * (.72 + .45 * f(h)) - k) * f(lip); k = k + (lin(96, 84, 52) - k) * f(lip * .5 * SS(np.abs(nz(*v.T, .28, 12)), .25, .6))
    k = k * f(.55 + .6 * dome + .1 * nz(*v.T, .09, 14)); k = k + (GAP - k) * f(gap * (1 - hn) * .92); k = k + (HRN * f(.45 + .1 * rings / .05 + .9 * SS(v[:, 2], 7.2, 9.6) + .2 * nz(v[:, 0] * 4, v[:, 1] * 4, v[:, 2], .25, 5)) - k) * f(hn)
    k = k * f(1 - .5 * cr) * f(1 - .45 * pit) * f(1 - .42 * hair); k = k + (lin(186, 200, 200) - k) * f(chip * .55 * (1 - lip) + .0) + (lin(250, 238, 200) - k) * f(chip * .35 * lip); k = k + (lin(206, 176, 166) - k) * f(scar * .85); k = k * f(1 - .55 * hc); wet = SS(nz(v[:, 0] * 3.2, v[:, 1] * 3.2, v[:, 2] * .45, .6, 43), .25, .6) * (1 - lip) * (1 - hn); k = k * f(1 - .28 * wet)
    k = k + (lin(70, 108, 44) * f(.7 + .5 * nz(*v.T, .05, 45)) - k) * f(gap * (1 - lip) * (1 - hn) * SS(N[:, 2] + .5 * nz(*v.T, .6, 47), .2, .6) * .8); k = k + (lin(150, 96, 48) - k) * f(SS(nz(*v.T, .8 * sc, 49), .35, .6) * (.28 if sc >= 1 else .14) * (1 - lip) * (1 - hn)); return v2, q, np.clip(k, 0, 1)
# --- head below, tools above (troll_body.py reads the part above this line)
v, q = sculpt(skull, (-4.3, -4.3, 2.0), (4.3, 3.1, 10), D); holes = lambda v: np.minimum(ell(np.abs(v[:, 0]), v[:, 1], v[:, 2], (.7, -3.5, 4.1), (.2, .6, .19)), ell(np.abs(v[:, 0]), v[:, 1], v[:, 2], (1.5, -2.0, 4.84), (.72, .8, .42))); roofm = lambda v: ell(np.abs(v[:, 0]), v[:, 1], v[:, 2], (0, -1.1, 2.55), (1.95, 2.15, .62))
v0 = v; v2, q, c = finish(v, q, LIP, 3, HORN, calm=lambda v: SS(np.minimum(holes(v), roofm(v)), .0, .14)); vb = v2; c = c + (lin(7, 7, 10) - c) * (1 - SS(holes(vb), .0, .13))[:, None]; rid = .6 + .4 * np.sin(vb[:, 1] * 13 + np.abs(vb[:, 0]) * 2); c = c + (lin(104, 32, 54) * rid[:, None] - c) * (1 - SS(roofm(vb), .02, .09))[:, None]; H1 = K.mesh("hi_skull", v2, q, c)
v, q = sculpt(jaw, (-3.3, -4, .2), (3.3, 1.8, 3.4), D); jin = lambda v: ell(np.abs(v[:, 0]), v[:, 1], v[:, 2], (0, -.7, 2.35), (1.6, 1.85, .75)); v2, q, c = finish(v, q, JL, 9, calm=lambda v: SS(jin(v), .0, .12)); c = c + (lin(92, 26, 46) * (1 + .35 * nz(*v2.T, .18, 4))[:, None] - c) * (1 - SS(jin(v2), .02, .08))[:, None]; H2 = K.mesh("hi_jaw", v2, q, c); print("carved", round(time.time() - T0), "s", flush=True)
L = []; put = lambda m, c: L.append((m[0], m[1], c))
def fang(p, h, r, up, lean=(0, 0), seed=0):                                    # clean ivory: wide root, sharp tip, slightly bent, warm root
    R_ = []; end = .58 if seed == 99 else 1.0; Q = np.random.RandomState(seed + 3); tw = Q.uniform(-.25, .25)
    for i in range(22): t = i / 21 * end; s = r * (1 - t ** 1.7) * (.86 + .5 * math.sin(min(t * 2.2, 1) * 1.5)) * .82 + .012; R_.append([(s * math.cos(a + tw * t) * (1 + .05 * math.sin(4 * a + seed)) + lean[0] * h * t * t, s * .8 * math.sin(a + tw * t) + lean[1] * h * t * t, up * h * (t + (.07 * math.sin(a * 2 + 1) + .05 * math.sin(a * 5) if end < 1 and i > 19 else 0))) for a in np.linspace(0, 2 * np.pi, 28, endpoint=False)])
    v, q = skin(R_); t = np.clip(np.abs(v[:, 2:3]) / h, 0, 1); th = np.arctan2(v[:, 1:2], v[:, 0:1]); k = lin(116, 76, 40) + (lin(210, 194, 154) - lin(116, 76, 40)) * np.clip(t * 2.4 + .1 + .22 * nz(th[:, 0] * 1.2, t[:, 0] * 3, 0 * t[:, 0], .5, seed)[:, None], 0, 1); line = np.exp(-(np.sin(th * 2 + seed + .6 * np.sin(t * 9)) / .05) ** 2) * (t > .12) * (t < .7); k = k * (1 - .4 * line) * (1 + .07 * nz(v[:, 0] * 5, v[:, 1] * 5, v[:, 2], .12, seed + 1)[:, None]); k = k * (1 - .35 * SS(nz(*v.T, .12, seed + 2), .5, .8)[:, None]); put((v + np.array(p), q), k)
def along(pts, u):
    p = np.array(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; return np.array([np.interp(u * s[-1], s, p[:, i]) for i in range(3)])
def gum(pts, r, dz, inset, n):
    Q = [along(pts, abs(u)) * (1 - inset, 1 - inset, 1) * (-1 if u < 0 else 1, 1, 1) + np.array([0, 0, dz + .03 * math.sin(abs(u) * 60)]) for u in np.linspace(-.94, .94, 141)]; m = tube(Q * 1 if False else [q_ for q_ in Q], r, 18); vv = np.exp(-(nz(*m[0].T, .22, 6) / .07) ** 2)[:, None]; g = nz(*m[0].T, .14, 2)[:, None]; put(m, lin(112, 34, 52) * (1 + .45 * g) * (1 - .5 * vv))
gum(LIP, .27, -.24, .07, 30); rg = np.random.RandomState(5); UP = (.05, .8, .2), (.155, 1.15, .24), (.275, .75, .2), (.38, 1.3, .25), (.49, .8, .2), (.6, .95, .2), (.7, .65, .17), (.79, .55, .15)
for s in (-1, 1):
    for i, (u, h, r) in enumerate(UP): p = along(LIP, u) * (.94, .94, 1); fang((s * p[0], p[1], p[2] - .36), h * rg.uniform(.9, 1.08), r, -1, (s * rg.uniform(-.06, .1), -.08), 99 if s > 0 and i == 1 else i + 10 * (s > 0))
for u, s, ln in ((.155, -1, .9), (.38, 1, 1.25), (.49, -1, .6)):               # drool
    p = along(LIP, u) * (.94, .94, 1); put(tube([(s * p[0] + .03 * math.sin(a * 7), p[1] - .1, p[2] - 1.0 - ln * a) for a in np.linspace(0, 1, 9)], [.035, .024, .018, .015, .013, .013, .018, .04, .012], 7), lin(168, 206, 204))
obj("th_teeth_up", L); L.clear(); gum(JL, .25, .3, .06, 30); DN = (.1, .5, .17), (.22, .6, .18), (.35, 1.75, .3), (.48, .5, .17), (.6, .6, .17), (.72, .45, .14)
for s in (-1, 1):
    for i, (u, h, r) in enumerate(DN): p = along(JL, u) * ((.94, .94, 1) if i != 2 else (1.1, 1.08, 1)); fang((s * p[0], p[1], p[2] + .36), h * rg.uniform(.92, 1.06), r, 1, (s * (.16 if i == 2 else .03), -.06), i + 30 + 10 * (s > 0))
v, q = sculpt(lambda X, Y, Z: U(ell(X, Y, Z, (0, -.7, 1.95), (.95, 1.5, .3)), ell(X, Y, Z, (0, -1.9, 2.1), (.62, .55, .2)), .3) + .05 * np.exp(-(X / .08) ** 2) + .015 * nz(X, Y, Z, .12, 5), (-1.3, -2.8, 1.4), (1.3, 1.1, 2.6), .07); put((v, q), lin(104, 40, 54) * (1 + .2 * nz(*v.T, .2, 3))[:, None]); obj("th_teeth_dn", L); L.clear()
for s in (-1, 1):                                                              # eyes: big, half under the brow, amber with streaks, a slit
    C_ = np.array([s * 1.46, -1.36, 4.86]); R_ = .53; g = lathe([(max(.002, R_ * math.cos(a)), R_ * math.sin(a)) for a in np.linspace(-np.pi / 2, np.pi / 2, 60)], 96); w = turn(turn(g[0], 0, 90), 2, s * 20); u = turn(w, 2, -s * 20); a, b = u[:, 0] / R_, u[:, 2] / R_; rr, th = np.hypot(a, b), np.arctan2(b, a)
    k = lin(232, 186, 44) * (1.0 - .55 * rr[:, None]) * (1 + .28 * np.sin(th * 23 + 3 * np.sin(th * 5)) * np.clip(rr * 1.6, 0, 1))[:, None]; k = k * (1 - .45 * np.exp(-(np.sin(th * 9 + 2 * np.sin(th * 4) + rr * 5) / .09) ** 2) * (rr > .3))[:, None]; k = k + (lin(206, 120, 30) - k) * (.6 * np.exp(-((rr - .3) / .1) ** 2))[:, None]; k = k + (lin(70, 34, 10) - k) * SS(rr, .62, .86)[:, None]; k = np.where(((np.abs(a) < .13 * np.sqrt(np.clip(1 - (b / .72) ** 2, 0, 1))) & (u[:, 1] < 0))[:, None], lin(4, 4, 6), k); put((w + C_, g[1]), k)
obj("th_eyes", L)
for hi, n, tri in ((H1, "th_skull", 15000), (H2, "th_jaw", 8000)): K.bake(hi, n, tri, A[1], 2048 if n == "th_skull" else 1024); print("baked", n, round(time.time() - T0), "s", flush=True)
P.save(A[0])
if len(A) > 2: K.show(A[2])
