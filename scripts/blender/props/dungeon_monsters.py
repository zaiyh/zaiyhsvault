"""Three designs for the dungeon's giant (F Class s66-s68): zaiyh picks one BEFORE it is built for Studio. horn = bull-horned brute, stone = troll of broken rock, deep = long-jawed cave lizard.
blender -b -P scripts/blender/props/dungeon_monsters.py -- <horn|stone|deep> <out.blend> [look.jpg]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *; from sdf_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; W = A[0]; P = Prop(); rg = np.random.RandomState(11); BONE, GUM, EYE = lin(226, 212, 178), lin(74, 40, 48), lin(236, 214, 120)
L = []; put = lambda m, c: L.append((m[0], m[1], c))
def done(n, mat="paint"): L and obj(n, L, mat); L.clear()
mir = lambda p: [(-x, y, z) for x, y, z in p]
def paint(v, q, base, dark, light, seed=0, k=.5):                              # grooves dark, edges light, blotches, lighter from above
    c = crease(v, q, 5)[:, None]; n = nz(*v.T, 1.1, seed)[:, None] * .6 + nz(*v.T, .35, seed + 1)[:, None] * .4; N = S.normals(v, q)[:, 2:3]; o = base * (1 + .22 * n + .12 * N); o = np.where(c < 0, o + (dark - o) * np.clip(-c * 1.1, 0, 1), o + (light - o) * np.clip(c * k, 0, 1)); return np.clip(o, 0, 1)
def horn(pts, r, c, tip, rings=16, n=14):                                      # ridged, dark at the root, pale at the tip
    p = np.array(pts, float); T = np.linspace(0, 1, 56); B = np.stack([np.interp(T, np.linspace(0, 1, len(p)), p[:, i]) for i in range(3)], 1)
    for _ in range(90): B[1:-1] = (B[:-2] + 2 * B[1:-1] + B[2:]) / 4
    R = r * (1 - T ** 1.5 * .97) * (1 + .07 * np.abs(np.sin(T * rings * np.pi)) * (1 - T)); v, q = tube(B, R, n); t = np.r_[np.repeat(T, n), 0, 1][:, None]; put((v, q), (c * (1 - t) + tip * t) * (1 + .12 * nz(*v.T, .3, 3)[:, None]))
def tooth(at, d, l, r, c=BONE): at, d = np.array(at, float), np.array(d, float); d /= np.linalg.norm(d); b = np.array([0, .12 * l, 0]); v, q = tube([at - d * .15, at + d * l * .35 + b * .3, at + d * l * .75 + b * .25, at + d * l], [r, r * .85, r * .42, .015], 8); put((v, q), np.array(c) * np.clip(.62 + .5 * np.linalg.norm(v - at, axis=1) / l, 0, 1.05)[:, None])
def hair(roots, dirs, l, w, c):                                                # flat tapering locks
    for p, d in zip(roots, dirs):
        d = d / (np.linalg.norm(d) + 1e-9); k = l * rg.uniform(.6, 1.25); s = rg.uniform(-.16, .16, 3); pts = [p - d * .1, p + d * k * .35 + s * k * .4 + (0, 0, .05 * k), p + d * k * .72 + s * k - np.array([0, 0, .16 * k]), p + d * k + s * k - np.array([0, 0, .42 * k])]; put(tube(pts, [w, w * 1.05, w * .6, .01], 5), c * rg.uniform(.7, 1.3))
def eye(c, r, col=EYE, slit=.3):
    for s in (-1, 1):
        v, q = lathe([(.001, -r)] + [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(-1.3, 1.3, 9)] + [(.001, r)], 18); put((v + (s * c[0], c[1], c[2]), q), col)
def pupil(c, r, w=.28): [put((lambda m: (m[0] * (w, .3, .82) + (s * c[0], c[1] - r * .86, c[2]), m[1]))(lathe([(.001, -r)] + [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(-1.3, 1.3, 7)] + [(.001, r)], 12)), lin(12, 10, 14)) for s in (-1, 1)]
if W == "horn":
    def f(X, Y, Z):
        x = np.abs(X); d = ell(x, Y, Z, (0, .3, 4.5), (1.95, 2.0, 1.75)); d = U(d, cap(x, Y, Z, (0, .9, 3), (0, 1.9, -.6), 1.9, 2.6), .9); d = U(d, ell(x, Y, Z, (2.9, 1.8, -.1), (2.5, 1.8, 1.7)), .9); d = U(d, ell(x, Y, Z, (1.35, -1.0, 3.35), (.85, .95, .75)), .5); d = U(d, ell(x, Y, Z, (0, -1.85, 3.0), (1.15, 1.25, .8)), .5); d = U(d, ell(x, Y, Z, (0, -1.35, 1.35), (1.5, 1.6, .62)), .35)
        d = U(d, cap(x, Y, Z, (.1, -2.05, 4.5), (1.75, -1.3, 5.02), .4, .5), .2); d = U(d, cap(x, Y, Z, (.1, -1.6, 4.5), (.16, -2.75, 3.5), .34, .3), .25); d = U(d, ell(x, Y, Z, (.34, -2.95, 3.35), (.42, .32, .34)), .2); d = U(d, cap(x, Y, Z, (.55, -2.9, 3.0), (1.35, -1.9, 2.55), .26, .34), .2)
        d = cut(d, ell(x, Y, Z, (.86, -2.05, 4.1), (.42, .5, .25)), .1); d = cut(d, ell(x, Y, Z, (.36, -3.25, 3.3), (.17, .3, .13)), .08); d = cut(d, ell(x, Y, Z, (0, -2.5, 2.12), (1.3, 1.9, .5)), .12)
        for i in range(4): d = cut(d, cap(x, Y, Z, (.2, -2.15 + i * .02, 4.95 + i * .26), (1.1, -1.75 + i * .1, 5.15 + i * .25), .05, .05), .12)
        for i in range(3): d = cut(d, cap(x, Y, Z, (.5, -2.75 + i * .25, 3.5 + i * .12), (1.0, -2.35 + i * .3, 3.25 + i * .15), .045, .045), .1)
        return d + .07 * nz(X, Y, Z, .55, 1) + .03 * nz(X, Y, Z, .2, 2)
    v, q = sculpt(f, (-5.8, -4, -1), (5.8, 4.2, 6.8), .085); c = paint(v, q, lin(66, 64, 84), lin(14, 13, 24), lin(128, 122, 138), 4); m = (ell(np.abs(v[:, 0]), v[:, 1], v[:, 2], (0, -2.0, 2.1), (1.35, 1.75, .62)) < .1)[:, None]; put((v, q), np.where(m, GUM * .55, c))
    for s in (1, -1):
        g = lambda p: p if s > 0 else mir(p); horn(g([(1.3, .2, 5.5), (2.7, .3, 5.9), (4.1, .0, 6.5), (4.75, -.7, 7.7), (4.3, -1.5, 9.0)]), .78, lin(52, 46, 48), lin(206, 190, 158), 22); horn(g([(.7, -1.0, 5.9), (.95, -1.5, 6.6), (.8, -1.6, 7.3)]), .26, lin(52, 46, 48), lin(190, 174, 146), 8)
        put(tube(g([(1.75, .6, 4.5), (2.7, .8, 4.55), (3.4, 1.1, 4.1)]), [.2, .5, .03], 8), lin(78, 72, 88))
        for i in range(6): t = i / 5; x, y = s * (.17 + 1.05 * math.sin(t * 1.35)), -2.95 + 1.15 * t ** 1.6; tooth((x, y, 2.5), (s * .05, -.08, -1), (.34, .5, .85, .5, .42, .36)[i], .15); tooth((x * 1.06, y + .25, 1.66), (s * .05, -.1, 1), (.3, .36, .4, .5, .4, .3)[i], .14)
        tooth((s * 1.12, -2.5, 1.62), (s * .3, -.28, 1), 1.55, .27)
    R = np.array([p for p in v[rg.randint(0, len(v), 26000)] if (p[1] > .35 and p[2] > .2 and not (abs(p[0]) > 1.1 and p[2] > 5.0))]); R = R[:2300]; hair(R, np.array([(p[0] * .5, p[1] * .55 + .3, .1 + (p[2] - 3.4) * .25) for p in R]), 1.1, .055, lin(46, 40, 50)); G = [(rg.uniform(-.9, .9), -1.9 + rg.uniform(-.5, .3), 1.0 + rg.uniform(-.2, .1)) for _ in range(260)]; hair(np.array(G), np.array([(p[0] * .3, -.25, -1) for p in G]), 1.0, .04, lin(46, 40, 50))
    put(tube([(.33 * math.cos(a), -3.3 - .12 * math.sin(a), 3.0 + .36 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 20)], .075, 8), lin(132, 116, 84)); pupil((.84, -1.78, 4.1), .2); done("horn_head"); eye((.84, -1.78, 4.1), .2); done("horn_eyes", "glow"); T, Dd = (0, -.3, 4.2), 22
if W == "stone":
    def f(X, Y, Z):
        x = np.abs(X); d = ell(x, Y, Z, (0, .3, 4.1), (2.5, 2.1, 1.75)); d = U(d, cap(x, Y, Z, (0, 1.2, 2.5), (0, 2, -.8), 2.2, 3.0), .5); d = U(d, ell(x, Y, Z, (3.5, 1.6, .5), (2.3, 2.0, 2.1)), .4); d = U(d, ell(x, Y, Z, (0, -1.2, 1.85), (2.45, 1.9, 1.0)), .25); d = U(d, cap(x, Y, Z, (0, -1.75, 4.5), (2.0, -1.15, 4.35), .62, .6), .16); d = U(d, ell(x, Y, Z, (0, -2.25, 3.55), (.62, .75, .72)), .14); d = U(d, ell(x, Y, Z, (1.55, -1.25, 3.2), (.75, .8, .6)), .14)
        d = cut(d, ell(x, Y, Z, (1.08, -2.05, 3.82), (.5, .7, .26)), .06); d = cut(d, ell(x, Y, Z, (0, -2.6, 2.72), (2.1, 1.7, .34)), .07); d = d + .26 * facet(X + .35 * Y, Z + .3 * Y, .95, 5, .9) + .07 * facet(X - .2 * Y, Z, .36, 8, .8) + .03 * nz(X, Y, Z, .2, 2); return cut(d, np.abs(nz(X, Y, Z, 1.5, 9)) * 1.1 - .025 + np.clip(-d - .2, 0, 9), .05)
    v, q = sculpt(f, (-6.3, -4, -1), (6.3, 4.2, 7), .09); c = paint(v, q, lin(104, 108, 116), lin(22, 26, 32), lin(176, 180, 184), 4, .8); N = S.normals(v, q)[:, 2]; mo = np.clip((N - .45) * 2.2 + .7 * nz(*v.T, .8, 20), 0, 1)[:, None] * (v[:, 2:3] > 1.2); put((v, q), c * (1 - mo) + lin(58, 92, 66) * (1 + .3 * nz(*v.T, .15, 21)[:, None]) * mo)
    for s in (-1, 1):
        for i, h in enumerate((.62, .9, 1.35, .75)): x = s * (.34 + i * .48); y = -2.95 + .2 * i ** 1.6 * .8; b = block((0, 0, h / 2), (.23, .24, h / 2), .09); put((turn(b[0], 1, s * (4 - 9 * (i == 2)) * 1.0, (x, y + .12, 2.3)), b[1]), BONE * rg.uniform(.62, .85))
        for i in range(3): x = s * (.45 + i * .55); b = block((0, 0, -.2), (.24, .2, .26), .08); put((b[0] + (x, -2.35 + .18 * i, 3.0), b[1]), BONE * rg.uniform(.55, .75))
        for p, r, h in (((1.5, .1, 5.3), .62, 1.9), ((2.3, .6, 4.9), .5, 1.3), ((.55, .5, 5.6), .5, 1.2), ((3.9, 1.5, 2.2), .8, 2.0), ((5.0, 1.6, 1.7), .6, 1.3)): a = rg.uniform(0, 1); m = lathe([(r, -.5), (r * .92, h * .3), (r * .6, h * .72), (.03, h)], 5); w = turn(m[0], 2, 360 * a); w = turn(w, 1, s * 22, (s * p[0], p[1], p[2])); put((w, m[1]), lin(92, 96, 106) * rg.uniform(.8, 1.1))
    for i in range(13): a, b = rg.uniform(-4.6, 4.6), rg.uniform(.2, 1.9); k = v[np.argmax(v[:, 2] - 8 * np.hypot(v[:, 0] - a, v[:, 1] - b))]; h = rg.uniform(.25, .6); put(tube([k - (0, 0, .1), k + (.03, 0, h)], [.07, .05], 7), BONE * .9); m = lathe([(.01, .2), (.16, .15), (.27, 0), (.22, -.03), (.01, .02)], 12); put((m[0] * rg.uniform(.7, 1.3) + k + (.03, 0, h), m[1]), lin(70, 132, 128))
    done("stone_head"); eye((1.08, -2.0, 3.8), .2, lin(150, 226, 206)); done("stone_eyes", "glow"); T, Dd = (0, -.3, 3.3), 22
if W == "deep":
    def f(X, Y, Z):
        x = np.abs(X); d = ell(x, Y, Z, (0, .9, 4.6), (1.55, 2.0, 1.35)); d = U(d, cap(x, Y, Z, (0, 2, 3.9), (0, 2.6, -.6), 1.35, 2.0), .9); d = U(d, ell(x, Y, Z, (2.1, 2.4, -.2), (1.9, 1.5, 1.4)), .8); d = U(d, cap(x, Y, Z, (.35, -.2, 4.2), (.3, -3.7, 3.5), 1.05, .62), .4); d = U(d, cap(x, Y, Z, (.5, .6, 3.0), (.25, -3.2, 1.75), .72, .42), .3); d = U(d, cap(x, Y, Z, (.55, -.9, 5.15), (1.25, .6, 5.5), .32, .45), .2); d = U(d, ell(x, Y, Z, (.3, -4.05, 3.95), (.34, .36, .3)), .2); d = U(d, ell(x, Y, Z, (1.3, .6, 3.5), (.55, .9, .8)), .3)
        d = cut(d, cap(x, Y, Z, (0, -.6, 3.05), (0, -4.6, 2.5), .32, .5), .1); d = cut(d, ell(x, Y, Z, (1.12, -.7, 4.75), (.36, .5, .26)), .1); d = cut(d, ell(x, Y, Z, (1.05, -1.75, 4.35), (.24, .3, .2)), .08); d = cut(d, ell(x, Y, Z, (.36, -4.35, 4.0), (.12, .2, .09)), .06)
        for i in range(6): d = cut(d, cap(x, Y, Z, (.1, -3.4 + i * .5, 4.2 + i * .12), (.9, -3.1 + i * .5, 3.9 + i * .12), .04, .04), .12)
        sc = np.sin(Y * 9 + x * 4) * np.sin(Z * 9 - x * 4); return d + .022 * sc + .05 * nz(X, Y, Z, .6, 1)
    v, q = sculpt(f, (-4.4, -5, -1), (4.4, 4.6, 6.6), .08); c = paint(v, q, lin(58, 92, 96), lin(14, 26, 34), lin(138, 170, 160), 4, .6); N = S.normals(v, q)[:, 2:3]; be = np.clip(-N * 1.2, 0, 1); c = c * (1 - be) + lin(190, 184, 156) * .8 * be; m = (cap(np.abs(v[:, 0]), v[:, 1], v[:, 2], (0, -.6, 3.05), (0, -4.4, 2.55), .34, .5) < .06)[:, None]; put((v, q), np.where(m, GUM * .7, c))
    for s in (1, -1):
        g = lambda p: p if s > 0 else mir(p); horn(g([(1.0, .7, 5.6), (1.6, 1.9, 6.6), (2.6, 2.7, 6.3), (3.1, 2.3, 5.1), (2.9, 1.2, 4.4), (3.3, .3, 4.6)]), .6, lin(40, 44, 50), lin(196, 184, 150), 24)
        for i in range(9): t = i / 8; x, y = s * (.16 + .62 * math.sin(min(1, t * 2.2) * 1.5)), -4.05 + 3.0 * t; tooth((x, y, 3.05 + .1 * t), (s * .14, -.05, -1), (.5, .8, .6, .95, .55, .75, .5, .6, .4)[i], .12); tooth((x * .84, y + .3, 1.95 + .55 * t), (s * .18, -.05, 1), (.6, .45, .85, .5, .7, .45, .55, .4, .3)[i], .11)
        for i in range(5): a = 20 + i * 24; put(tube(g([(1.45, 1.0, 4.3), (1.5 + 1.0 * math.cos(math.radians(a)), 1.5 + i * .05, 4.3 + 1.0 * math.sin(math.radians(a))), (1.5 + 2.0 * math.cos(math.radians(a)), 1.9, 4.2 + 1.9 * math.sin(math.radians(a)))]), [.1, .07, .015], 6), lin(70, 104, 104))
    for i in range(13): t = i / 12; z = 5.95 - t ** 1.7 * 4.6; y = .2 + 3.4 * t; h = .75 - .3 * abs(t - .4); m = tube([(0, y, z - .15), (0, y + .2, z + h * .6), (0, y + .5, z + h)], [.17, .1, .01], 6); put(m, lin(40, 60, 68))
    pupil((1.06, -.84, 4.73), .22, .22); pupil((1.0, -1.72, 4.34), .13, .25); done("deep_head"); eye((1.06, -.8, 4.73), .22); eye((1.0, -1.7, 4.34), .13); done("deep_eyes", "glow"); T, Dd = (0, -.8, 3.7), 21
P.save(A[1])
if len(A) > 2: look(A[2], T, Dd, yaw=-24, pitch=1, lens=72, size=(620, 800), sun=1.25, back=(.006, .012, .018))
