"""F Class town, second build (the first, city_kit.py, was rejected: "Fix the whole entire city"). Every part carries its surface (wood, stone, slate, plaster ...: surf_paint.py) and its own texture place, grain along the beam.
blender -b -P scripts/blender/props/old_town.py -- <out.json> [names]   Front -Y, floor z 0, people 5 high, doors 6. Glass is its own piece <name>_pane."""
import sys, json, base64; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *   # noqa
A = sys.argv[sys.argv.index("--") + 1:]; L, G, OUT = [], [], {}; R = np.random.RandomState(4); SC = dict(wood=(5., 2.6), plaster=(9, 9), slate=(3.2, 3.2), stone=(5, 5), ashlar=(13, 13), iron=(4, 4), leaf=(4, 4), cloth=(4, 4), glass=(4, 4), clay=(4, 4), cobble=(7, 7), flag=(7, 7))
BQ = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
def put(m, c, tag, k=.08, to=None): (L if to is None else to).append((np.array(m[0], float), m[1], np.clip(np.array(c, float) * (1 + R.uniform(-k, k)), 0, 1), tag))
def rot(v, r):
    for i, a in enumerate(r): v = turn(v, i, a) if a else v
    return v
def bx(c, h, r=(0, 0, 0), taper=1.):
    x, y, z = h; v = np.array([(a * x * t, b * y * t, s * z) for s, t in ((-1, 1), (1, taper)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], float); return rot(v, r) + np.array(c, float), BQ
def beam(a, b, w, d, c, n=5, wob=.05, y0=0, to=None, up=(0, -1, 0)):           # hewn beam from a to b: uneven, corners cut off, slightly bent
    a, b = np.array(a, float), np.array(b, float); t = (b - a) / np.linalg.norm(b - a); u = np.array(up, float); s = np.cross(t, u); s /= np.linalg.norm(s); u = np.cross(s, t); k = .28; off = np.r_[0, np.cumsum(R.uniform(-wob, wob, n - 1))]; off -= np.linspace(0, off[-1], n); rings = []
    for i, f in enumerate(np.linspace(0, 1, n)): ww, dd = w * R.uniform(.9, 1.08), d * R.uniform(.94, 1.06); p = a + (b - a) * f + s * off[i]; rings.append([p + s * ww * q[0] + u * dd * q[1] for q in ((-1, -1 + k), (-1, 1 - k), (-1 + k, 1), (1 - k, 1), (1, 1 - k), (1, -1 + k), (1 - k, -1), (-1 + k, -1))])
    put(skin(rings), c, "wood", .14, to)
def uvs(v, q, tag):                                                             # one texture place per face corner
    su, sv = SC[tag]; o = np.zeros(2) if tag in ("cobble", "flag") else R.uniform(0, 1, 2); w = v - v.mean(0); ax = np.linalg.svd(w, full_matrices=False)[2] if tag == "wood" and len(v) > 3 else None; res = []
    for f in q:
        p = v[list(f)]; n = np.cross(p[1] - p[0], p[2] - p[0]) if len(f) > 2 else np.array([0, 0, 1.]); n = n / (np.linalg.norm(n) + 1e-9)
        if ax is not None: a = ax[0]; b = np.cross(n, a); b = b / np.linalg.norm(b) if np.linalg.norm(b) > .3 else ax[1]; e = p @ a; h = p @ b
        elif tag == "slate" and len(v) == 8: e1 = p[1] - p[0]; e2 = p[-1] - p[0]; e1 = e1 if np.linalg.norm(e1) > 1e-6 else e2; a = e1 / np.linalg.norm(e1); b = np.cross(n, a); e = p @ a; h = p @ b
        else: i = int(np.argmax(np.abs(n))); e, h = [(p[:, 1], p[:, 2]), (p[:, 0], p[:, 2]), (p[:, 0], p[:, 1])][i]
        res.append(np.c_[e / su + o[0], -h / sv + o[1]])
    return res
def done(name, parts=None, out=True):
    P = L if parts is None else parts; by = {}; [by.setdefault(p[3], []).append(p) for p in P]; OUT[name] = []; T = 0
    for tag, ps in by.items():
        ps = [(v, [tuple(f) if len(f) == 4 else tuple(f) + (f[-1],) for f in q], c, k) for v, q, c, k in ps]
        o = obj(name + "." + tag, [(v, q, c) for v, q, c, _ in ps], keep=True, out=out and tag not in ("leaf", "glass", "cloth")); me = o.data; [p.flip() for p in me.polygons if tag in ("cobble", "flag") and p.normal.z < 0]; me.update(); co = np.array([x.co for x in me.vertices]); col = np.concatenate([np.broadcast_to(c, (len(v), 3)) for v, _, c, _ in ps]); rec = []
        uv = {}; base = 0; fl = []
        for v, q, c, _ in ps:
            for f, u in zip(q, uvs(v, q, tag)): fl.append({int(i) + base: w for i, w in zip(f, u)})
            base += len(v)
        smooth = tag in ("cobble", "flag", "stone", "leaf", "clay", "cloth", "iron"); me.calc_loop_triangles(); nv = np.array([x.normal for x in me.vertices])
        for p, U in zip(me.polygons, fl):
            n0 = np.array(p.normal); vs = list(p.vertices)
            for i in range(1, len(vs) - 1):
                for j in (vs[0], vs[i], vs[i + 1]): n = nv[j] if smooth and nv[j] @ n0 > .55 else n0; rec.append((*co[j], *n, *col[j], *U[j]))
        a = np.array(rec); a[:, :3] = np.c_[-a[:, 0], a[:, 2], a[:, 1]]; a[:, 3:6] = np.c_[-a[:, 3], a[:, 5], a[:, 4]]; cs = np.where(a[:, 6:9] <= .0031308, a[:, 6:9] * 12.92, 1.055 * np.clip(a[:, 6:9], 1e-6, 1) ** (1 / 2.4) - .055); nt = len(a) // 3
        order = np.argsort(a[:, 1].reshape(-1, 3).mean(1)) if nt > 19000 else np.arange(nt)
        for s in range(0, nt, 19000):
            idx = (order[s:s + 19000, None] * 3 + np.arange(3)).ravel(); b = a[idx]; lo, hi = b[:, :3].min(0), b[:, :3].max(0); k = float((hi - lo).max()) / 65535; u0 = np.floor(b[:, 9:].min(0)); uk = float((b[:, 9:] - u0).max()) / 65535
            r = np.zeros(len(b), [("p", "<u2", 3), ("n", "i1", 3), ("c", "u1", 3), ("t", "<u2", 2)]); r["p"] = np.round((b[:, :3] - lo) / k); r["n"] = np.round(b[:, 3:6] * 127); r["c"] = np.round(np.clip(cs[idx], 0, 1) * 255); r["t"] = np.round((b[:, 9:] - u0) / uk); r, inv = np.unique(r, return_inverse=True); assert len(r) < 60000
            OUT[name].append(dict(mat=tag + (str(s // 19000) if s else ""), vn=len(r), fn=len(b) // 3, lo=lo.tolist(), k=k, uk=uk, mid=((lo + hi) / 2).tolist(), b64=base64.b64encode(r.tobytes() + inv.reshape(-1).astype("<u2").tobytes()).decode())); T += len(b) // 3
    P.clear(); print("[town]", name, T, "tris", list(by), flush=True)
STN, TIM, IRON, CLAY = lin(168, 162, 152), lin(104, 74, 52), lin(44, 46, 54), lin(168, 98, 70)
def stones(x0, x1, z0, z1, y, holes=(), big=1., c=STN, ang=0, at=(0, 0, 0)):    # a wall of single worn stones, mortar behind
    T = []; z = z0; r = 0; T.append((*bx(((x0 + x1) / 2, y + .16, (z0 + z1) / 2), ((x1 - x0) / 2, .1, (z1 - z0) / 2)), c * .42))
    while z < z1 - .1:
        h = min(R.uniform(.55, .95) * big, z1 - z); x = x0 - (r % 2) * .4
        while x < x1 - .05:
            l = R.uniform(.8, 1.75) * big; a, b = max(x, x0), min(x + l, x1); x += l
            for h0, h1, k0, k1 in holes:
                if z + h > k0 + .1 and z < k1 - .1 and b > h0 and a < h1: (a, b) = (a, h0) if a < h0 else (h1, b)
            if b - a < .16: continue
            m = block(((a + b) / 2, y, z + h / 2), ((b - a) / 2 - .035, R.uniform(.16, .27), h / 2 - .035), .09); v = m[0] + .025 * np.sin(m[0] * 7.3 + R.uniform(0, 6, 3)); T.append((v, m[1], c * R.uniform(.66, 1.12) * (1 + R.uniform(-.05, .05, 3))))
        z += h; r += 1
    for v, q, k in T: put((turn(v, 2, ang) + np.array(at), q), k, "stone", 0)
def plate(x0, x1, z0, z1, y, c, ang=0, at=(0, 0, 0)):
    n = 10; u, w = np.linspace(x0, x1, n), np.linspace(z0, z1, n); v = np.array([(a, y + .03 * math.sin(a * 1.7 + b), b) for b in w for a in u]); q = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]; t = (v[:, 2] - z0) / (z1 - z0); k = .74 + .26 * np.clip(t * 2.2, 0, 1) - .2 * np.clip((t - .84) / .16, 0, 1); L.append((turn(v, 2, ang) + np.array(at), q, c * k[:, None], "plaster"))
def window(x, z, w, h, y, shut=None, box=True, cols=2, rows=3, ang=0, at=(0, 0, 0), cur=None):
    i0, g0 = len(L), len(G); c = TIM * .9
    for s in (-1, 1): beam((x + s * (w + .12), y - .12, z - h - .1), (x + s * (w + .12), y - .12, z + h + .1), .14, .2, c, 3, .01)
    beam((x - w - .34, y - .16, z + h + .16), (x + w + .34, y - .16, z + h + .16), .19, .26, c, 4, .02); put(block((x, y - .3, z - h - .2), (w + .42, .36, .12), .05), STN, "stone")
    put(bx((x, y - .02, z), (w, .04, h)), (1, 1, 1), "glass", 0, G)
    for i in range(1, cols): put(bx((x - w + 2 * w * i / cols, y - .12, z), (.045, .05, h)), c * 1.3, "wood")
    for i in range(1, rows): put(bx((x, y - .12, z - h + 2 * h * i / rows), (w, .05, .045)), c * 1.3, "wood")
    if shut is not None:
        for s in (-1, 1):
            X = x + s * (w * 1.5 + .34); o = R.uniform(-3, 3)
            for i in range(3): put(bx((X + (i - 1) * w * .66 / 1., y - .22, z), (w * .33 - .02, .06, h * R.uniform(.97, 1.02)), (0, 0, 0)), shut, "wood", .12)
            for e in (-.6, .6): put(bx((X, y - .31, z + h * e), (w * .96, .05, .1)), shut * .8, "wood"); put(bx((X - s * w * .5, y - .37, z + h * e), (w * .5, .02, .045)), IRON, "iron")
    if box: planter(x, y - .62, z - h - .28, w + .2)
    for S, n in ((L, i0), (G, g0)): S[n:] = [(turn(v, 2, ang) + np.array(at), q, c_, t) for v, q, c_, t in S[n:]]
def leaves(P, c, s=.16, flat=False):
    V, Q, C = [], [], []
    for i, p in enumerate(P): a, b = R.uniform(0, 360), R.uniform(15, 75); z = s * R.uniform(.7, 1.3); v = rot(np.array([(-z * .7, 0, 0), (0, -z * .25, -z), (z * .7, 0, 0), (0, 0, z * 1.1)]), (b if not flat else R.uniform(-25, 25), 0, a if not flat else R.uniform(-35, 35))); V += list(v + np.array(p)); Q += [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3), (4 * i + 3, 4 * i + 2, 4 * i + 1, 4 * i)]; C += [c * R.uniform(.55, 1.35)] * 4
    L.append((np.array(V), Q, np.clip(np.array(C), 0, 1), "leaf"))
def planter(x, y, z, w):
    put(bx((x, y, z), (w, .3, .24)), TIM * 1.5, "wood"); n = int(w * 46); leaves([(x + R.uniform(-w, w), y + R.uniform(-.34, .3), z + .3 + abs(R.normal(0, .17))) for _ in range(n)] + [(x + R.uniform(-w, w), y - .36, z + R.uniform(-.3, .2)) for _ in range(n // 3)], lin(86, 122, 58)); f = (lin(238, 236, 246), lin(236, 196, 84), lin(128, 140, 222))[R.randint(3)]; leaves([(x + R.uniform(-w, w), y + R.uniform(-.4, .2), z + .48 + R.uniform(0, .22)) for _ in range(int(w * 20))], f, .11)
def roof(w, d, z, rise, c, over=1.15, gab=None, sag=.5, tag="slate"):            # thick slates in rows, the ridge sags, the eaves kick out
    D = d + over; n = int(math.hypot(D, rise) / .72); S = lambda x: -sag * (1 - (x / (w + .9)) ** 2)
    def at(x, t, s): k = .55 * max(0, .25 - t) * 1.6; return np.array([x, s * D * (1 - t) * (1 + k * .12), z + rise * (t ** 1.06) + S(x) * t + k * .3])
    for s in (-1, 1):
        for r in range(n):
            x = -w - .85 - R.uniform(0, .5); t = (r + .5) / n
            while x < w + .85:
                l = R.uniform(.7, 1.15); a, b = max(x, -w - .85), min(x + l, w + .85); x += l
                if b - a < .15: continue
                p0, p1 = at((a + b) / 2, max(0, t - .5 / n), s), at((a + b) / 2, min(1, t + 1.15 / n), s); e = p1 - p0; ln = np.linalg.norm(e); g = math.degrees(math.atan2(e[2], -s * e[1])); k = R.uniform(.6, 1.2); col = c * k if R.rand() > .09 else c * .7 + lin(96, 110, 70) * .35
                put(bx((p0 + p1) / 2 + np.array([0, 0, .13 + R.uniform(0, .05)]), ((b - a) / 2 - .02, ln / 2, .065), (-s * (g - 5) , R.uniform(-1.8, 1.8), 0) if s < 0 else (-(g - 5), R.uniform(-1.8, 1.8), 0)) if s > 0 else bx((p0 + p1) / 2 + np.array([0, 0, .13 + R.uniform(0, .05)]), ((b - a) / 2 - .02, ln / 2, .065), (g - 5, R.uniform(-1.8, 1.8), 0)), col, tag, .05)
        m = [[at(x, t, s) for x in np.linspace(-w - .8, w + .8, 9)] for t in np.linspace(0, 1, 8)]; v, q = skin(m, False, False); put((v, q if s < 0 else [f[::-1] for f in q]), c * .35, tag, 0)
        put((v - np.array([0, 0, .16]), [f[::-1] for f in q] if s < 0 else q), TIM * .7, "wood", 0)
        for e in (-1, 1): beam(at(e * (w + .75), 0, s) - (0, 0, .15), at(e * (w + .75), 1, s) - (0, 0, .15), .2, .26, TIM * .85, 5, .04, up=(e, 0, 0))
        for i in range(int(w * 2 / 1.5) + 1): X = -w + .3 + i * 1.5; X < w and put(bx(at(X, .03, s) + (0, -s * .5, -.3), (.11, .75, .13), (s * -18, 0, 0)), TIM, "wood")
    for i in range(int((w + .8) * 2 / 1.05)): X = -w - .3 + i * 1.05; put(bx((X, 0, z + rise + S(X) + .22), (.56, .34, .17), (0, R.uniform(-4, 4), R.uniform(-3, 3)), .55), c * .8, tag, .2)
    for e in (-1, 1): v = np.array([(e * w, -d, z), (e * w, d, z), (e * w, 0, z + rise * .97)]); gab is None or L.append((v, [(0, 1, 2)] if e > 0 else [(1, 0, 2)], gab, "plaster")); beam((e * (w + .1), 0, z), (e * (w + .1), 0, z + rise * .93), .2, .2, TIM, 4, .05, up=(e, 0, 0)); beam((e * (w + .1), -d * .6, z + rise * .38), (e * (w + .1), d * .6, z + rise * .38), .2, .2, TIM, 4, .05, up=(e, 0, 0))
def chimney(x, y, z, h):
    k = 0
    while k < h: q = R.uniform(.38, .5); [put(block((x + s * .42 * (r % 2 == 0), y + s * .36 * (r % 2), z + k + q / 2), ((.4, .7) if r % 2 == 0 else (.82, .34)) + (q / 2 - .02,), .05), STN * R.uniform(.62, 1.05), "stone", 0) for r in (int(k * 2.3),) for s in (-1, 1)]; k += q
    put(block((x, y, z + h), (1.0, .88, .14), .05), STN * .8, "stone"); [put(lathe([(.28, 0), (.22, .75), (.31, .82), (.31, .95), (.2, .95), (.18, .4)], 10, (x + s * .42, y, z + h + .1)), CLAY, "clay") for s in (-1, 1)]
def timbers(w, z0, z1, y, posts, ang=0, at=(0, 0, 0), brace=(0, -1)):
    i0 = len(L); c = TIM; beam((-w - .15, y - .1, z0 + .2), (w + .15, y - .1, z0 + .2), .3, .26, c, 7, .03); beam((-w - .15, y - .1, z1 - .16), (w + .15, y - .1, z1 - .16), .24, .24, c, 7, .03); xs = np.linspace(-w, w, posts + 1)
    for i, X in enumerate(xs): beam((X, y - .08, z0 + .3), (X + R.uniform(-.08, .08), y - .08, z1 - .2), .25 if i in (0, posts) else .2, .22, c, 5, .05)
    for b in brace: i = b % posts; a, e = (xs[i], xs[i + 1]) if b >= 0 else (xs[i + 1], xs[i]); beam((a, y - .05, z1 - .5), (e, y - .05, z0 + .5), .17, .17, c, 5, .1)
    L[i0:] = [(turn(v, 2, ang) + np.array(at), q, k, t) for v, q, k, t in L[i0:]]
def door(x, y, c, h=3.05, w=1.35):
    for i in range(5): put(bx((x - w + (i + .5) * w / 2.5, y - .02, h), (w / 5 - .025, .09, h)), c, "wood", .14)
    for e in (.45, 1.55): put(bx((x - .1, y - .14, h * e), (w * .86, .03, .09)), IRON, "iron")
    put(lathe([(.01, -.05), (.17, -.05), (.17, .05), (.1, .05), (.1, 0)], 12), IRON, "iron"); v, q, k, t = L.pop(); L.append((turn(v, 0, 90) + np.array([x + w * .66, y - .16, h]), q, k, t))
    for s in (-1, 1): beam((x + s * (w + .22), y - .06, 0), (x + s * (w + .22), y - .06, h * 2 + .2), .24, .3, TIM * .85, 5, .03)
    beam((x - w - .6, y - .1, h * 2 + .22), (x + w + .6, y - .1, h * 2 + .22), .28, .34, TIM * .85, 5, .03); put(block((x, y - .75, .16), (w + .6, .75, .17), .07), STN * 1.05, "stone"); put(block((x, y - 1.35, .06), (w + .95, .8, .1), .05), STN, "stone")
def lantern(x, y, z, arm=.9):
    beam((x, y, z + .75), (x, y - arm, z + .75), .06, .06, IRON * 1.2, 3, 0, up=(0, 0, 1)); L[-1] = (*L[-1][:3], "iron"); put(bx((x, y - arm, z + .58), (.02, .02, .18)), IRON, "iron"); put(bx((x, y - arm, z + .42), (.3, .3, .12), (0, 0, 0), .3), IRON, "iron"); put(bx((x, y - arm, z - .38), (.24, .24, .05)), IRON, "iron"); [put(bx((x + a * .22, y - arm + b * .22, z), (.03, .03, .36)), IRON, "iron") for a in (-1, 1) for b in (-1, 1)]; put(bx((x, y - arm, z - .02), (.17, .17, .3)), (1, 1, 1), "glass", 0, G)
def barrel(x, y, s=1.):
    for i in range(12): a = i * math.pi / 6; rg_ = [[(rr * math.cos(a + e) + x, rr * math.sin(a + e) + y, z_ * s) for e in (-.25, .25)] for rr, z_ in ((.62 * s, 0), (.74 * s, .55), (.78 * s, 1.0), (.74 * s, 1.45), (.62 * s, 2.0))]; v, q = skin(rg_, False, False); put((v, q), TIM * 1.45, "wood", .2)
    put(lathe([(.01, 1.9), (.63, 1.9), (.63, 1.96), (.01, 1.96)], 16, (x, y, 0)), TIM * 1.2, "wood"); [put(lathe([(r, z - .06), (r + .03, z), (r, z + .06)], 20, (x, y, 0)), IRON, "iron") for r, z in ((.755, .55), (.755, 1.45), (.67, .12), (.67, 1.86))]
def crate(x, y, z, s, a):
    for k in (-1, 1):
        for i in range(3): [put((turn(bx((0, k * s, s + (i - 1) * s * .66), (s, .05, s * .3))[0], 2, a + e) + np.array([x, y, z]), BQ), TIM * 1.6, "wood", .16) for e in (0, 90)]
        for j in (-1, 1): put((turn(bx((k * s, j * s, s), (.1, .1, s * 1.03))[0], 2, a) + np.array([x, y, z]), BQ), TIM * 1.3, "wood")
def ivy(x, y, z0, z1, w, n):
    P = []
    for s in range(7):
        X = x + R.uniform(-w, w) * .4; z = z0
        while z < z1 * R.uniform(.75, 1): z += .12; X += R.normal(0, .07) + (x - X) * .02; P += [(X + R.normal(0, .2 + .1 * (1 - z / z1)), y - R.uniform(.03, .22), z + R.uniform(-.1, .1)) for _ in range(n)]
    leaves(P, lin(66, 98, 48), .15, True)
def sign(x, y, z, c, kind=0):
    beam((x, y, z + 1.25), (x, y - 2.3, z + 1.25), .07, .07, IRON * 1.2, 3, 0, up=(0, 0, 1)); L[-1] = (*L[-1][:3], "iron"); [put(bx((x, y - 1.35 + e, z + 1.0), (.02, .02, .24)), IRON, "iron") for e in (-.6, .6)]; put(block((x, y - 1.35, z), (.1, .92, .74), .05), TIM * 1.3, "wood"); put(block((x, y - 1.35, z), (.13, .76, .58), .04), c, "plaster")
    for s in (-1, 1):
        if kind == 0: m = lathe([(.01, -.03), (.36, -.03), (.36, .03), (.01, .03)], 16); put((turn(m[0], 1, 90) * (1, 1.25, .8) + np.array([x + s * .15, y - 1.35, z - .02]), m[1]), lin(226, 170, 92), "clay")
        else: put(block((x + s * .15, y - 1.35, z - .1), (.03, .22, .3), .02), lin(232, 200, 96), "clay"); put(block((x + s * .15, y - 1.35, z + .3), (.03, .1, .12), .02), lin(232, 200, 96), "clay")
def dormer(x, d, z, rise, c, wall, over=1.15, t=.3):                             # a small gabled window in the front slope
    y = -(d + over) * (1 - t); zz = z + rise * t; w = 1.25; h = 1.9; r = 1.5; L.append((np.array([(x - w, y, zz), (x + w, y, zz), (x + w, y, zz + h), (x, y, zz + h + r), (x - w, y, zz + h)]), [(0, 1, 2, 4), (4, 2, 3)], wall, "plaster"))
    for s in (-1, 1): q = [(x + s * w, y, zz), (x + s * w, y + 3.4, zz), (x + s * w, y + 3.4, zz + h), (x + s * w, y, zz + h)]; L.append((np.array(q), [(0, 1, 2, 3)] if s > 0 else [(3, 2, 1, 0)], wall * .85, "plaster")); beam((x + s * w, y - .05, zz), (x + s * w, y - .05, zz + h), .15, .15, TIM, 3, .02); beam((x + s * (w + .45), y - .3, zz + h - .5), (x, y - .3, zz + h + r), .14, .2, TIM, 3, .02)
    window(x, zz + 1.1, .62, .72, y - .02, None, False, 2, 2)
    for s in (-1, 1):
        sl = math.degrees(math.atan2(r, w)); ln = math.hypot(w + .55, r * (w + .55) / w)
        for i in range(4):
            for j in range(5): f = (i + .5) / 4; put(bx((x + s * (w + .55) * (1 - f), y + .1 + j * .8 + R.uniform(-.05, .05), zz + h + r * (1 - (w + .55) * (1 - f) / w) + .12), (ln / 8 * 1.3, .38, .06), (0, s * (sl - 5), 0)), c * R.uniform(.65, 1.15), "slate", .05)
def house(n, w, d, h1, h2, rise, wall, shut, rf, dr=-.5, posts=4, jet=.8, bay=None, kind=0, dorm=(.25,), sg=None, iv=None, junk=1, ground="stone"):
    o = jet; D = w * dr; holes = [(D - 1.75, D + 1.75, 0, 6.6)]; wx = [x for x in (-w * .62, w * .05, w * .58) if abs(x - D) > 3.1]; holes += [(x - 1.1, x + 1.1, h1 * .5 - 1.45, h1 * .5 + 1.55) for x in wx]
    stones(-w, w, 0, h1, -d, holes); [stones(-a, a, 0, h1, -b, (), 1.15, STN, e) for a, b, e in ((d, w, 90), (w, d, 180), (d, w, 270))]; put(bx((D, -d + .5, 3.2), (1.6, .1, 3.4)), (.02, .02, .03), "plaster", 0); door(D, -d + .16, shut * .9)
    for i, x in enumerate(wx): put(bx((x, -d + .5, h1 * .5), (1.2, .1, 1.6)), (.03, .03, .04), "plaster", 0); window(x, h1 * .5, .92, 1.25, -d + .02, shut if w / len(wx) > 2.9 else None, True)
    W, E = w + o, d + o; z0, z1 = h1, h1 + h2
    for a, b, e in ((W, E, 0), (E, W, 90), (W, E, 180), (E, W, 270)): plate(-a, a, z0, z1, -b, wall, e); timbers(a, z0, z1, -b, posts if e in (0, 180) else 3, e, brace=(0, -1) if e == 0 else (0, -1))
    for i in range(int(W * 2 / 1.35) + 1): X = -W + .25 + i * 1.35; X < W and beam((X, -d + .3, z0 - .2), (X, -E - .28, z0 - .2), .17, .2, TIM * .9, 3, .01, up=(0, 0, 1))
    put(bx((0, 0, z0 - .02), (W, E, .05)), TIM * .6, "wood", 0); xs = np.linspace(-W, W, posts + 1)
    for i in range(posts):
        if i in (0, posts - 1) and posts > 3: continue
        window((xs[i] + xs[i + 1]) / 2, (z0 + z1) / 2 + .15, min(.95, W / posts * .5), h2 * .27, -E - .02, shut if W * 2 / posts > 4.4 else None, i % 2 == 1)
    for e, a in ((90, w), (270, w), (180, d)): window(0, (z0 + z1) / 2, .8, h2 * .25, -a - o - .02, None, False, 2, 2, e)
    roof(W, E, z1, rise, rf, gab=wall * .92); chimney(W * .55, E * .3, z1 + rise * .42, rise * .78); [dormer(W * q, E, z1, rise, rf, wall) for q in dorm]; lantern(D + 2.15, -d - .1, 5.1)
    if sg is not None: sign(W * .86 if D < 0 else -W * .86, -E - .1, h1 + 1.2, sg, kind)
    if iv: ivy(iv * w * .97, -d - .2, 0, h1 + h2 * .8, 2.2, 6)
    if junk: q = -1 if D > 0 else 1; barrel(q * (w - .9), -d - 1.15); barrel(q * (w - 2.35), -d - 1.0, .78); crate(q * (w - .8), -d - 2.6, 0, .6, 12)
    done(n); G and done(n + "_pane", G)
CRM, BLU, OCH, SAG, WHT = lin(226, 206, 170), lin(178, 192, 204), lin(216, 168, 112), lin(178, 184, 148), lin(222, 218, 208); SLT, SLB, SLR = lin(92, 104, 124), lin(74, 88, 112), lin(124, 104, 96)
def sheet(x0, x1, y0, y1, f, c, tag, st=1.2, dirt=.25):                             # ground with a shape: z = f(x, y), darker where feet and water leave dirt
    u, w = np.linspace(x0, x1, max(2, int((x1 - x0) / st) + 1)), np.linspace(y0, y1, max(2, int((y1 - y0) / st) + 1)); X, Y = np.meshgrid(u, w); v = np.c_[X.ravel(), Y.ravel(), f(X, Y).ravel()]; n = len(u)
    k = 1 - dirt * (.5 + .5 * np.sin(v[:, 0] * .9 + 1.7 * np.sin(v[:, 1] * math.pi / 14)) * np.cos(v[:, 1] * math.pi / 7 + v[:, 0] * .17)); L.append((v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(len(w) - 1) for i in range(n - 1)], c * k[:, None], tag))
def street(n, w=6.4, side=3.6, l=14):                                            # a length of street: round-backed cobbles, gutters, kerb stones, flagged walk, weeds
    sheet(-w, w, -l, l, lambda x, y: .16 * (1 - (x / w) ** 2) - .1 * np.exp(-((np.abs(x) - w + .7) / .5) ** 2) + .02 * np.sin(y * math.pi * 5 / 14 + x), lin(196, 190, 184), "cobble", .8)
    for s in (-1, 1):
        sheet(min(s * (w + .5), s * (w + side)), max(s * (w + .5), s * (w + side)), -l, l, lambda x, y: .3 + .015 * np.sin(y * math.pi * 4 / 14 + x * 2), lin(206, 198, 186), "flag"); y = -l
        while y < l: q = min(R.uniform(1.5, 2.5), l - y); put(block((s * (w + .25), y + q / 2, .13 + R.uniform(-.02, .03)), (.3, q / 2 - .03, .23), .07), STN * R.uniform(.8, 1.1), "stone", .05); y += q
        leaves([(s * (w - .05) + R.normal(0, .05), c + R.normal(0, .18), .06 + R.uniform(0, .16)) for c in R.uniform(-l, l, 26) for _ in range(9)], lin(92, 116, 52), .1)
    done(n, out=False)
HOUSES = dict(street=lambda n: street(n), h_a=lambda n: house(n, 7, 5.6, 8, 6.6, 8.6, CRM, lin(64, 96, 112), SLT, -.5, 4, .8, sg=lin(54, 78, 112), iv=1))
for n in (A[1].split(",") if len(A) > 1 else HOUSES): HOUSES[n](n)
json.dump(OUT, open(A[0], "w"))
