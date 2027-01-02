"""F Class town, second build (the first, city_kit.py, was rejected: "Fix the whole entire city"). Every part carries its surface (wood, stone, slate, plaster ...: surf_paint.py) and its own texture place, grain along the beam.
blender -b -P scripts/blender/props/old_town.py -- <out.json> [names]   Front -Y, floor z 0, people 5 high, doors 6. Glass is its own piece <name>_pane."""
import sys, json, base64; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *   # noqa
A = sys.argv[sys.argv.index("--") + 1:]; L, G, OUT = [], [], {}; R = np.random.RandomState(4); SC = dict(wood=(5., 2.6), plaster=(9, 9), slate=(3.2, 3.2), stone=(5, 5), ashlar=(22, 22), marble=(9, 9), iron=(4, 4), leaf=(4, 4), cloth=(4, 4), glass=(4, 4), glass0=(4, 4), clay=(4, 4), cobble=(7, 7), flag=(7, 7), tiles=(7, 7), rubble=(8, 8), gold=(4, 4))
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
    su, sv = SC[tag]
    if tag in ("ashlar", "tiles", "rubble") and len(v) > 30:                     # round things: wrapped, a whole number of times
        c = v[:, :2].mean(0); d = v[:, :2] - c; rr = np.hypot(*d.T); m = max(1, round(2 * math.pi * rr.max() / su)); a = np.arctan2(d[:, 1], d[:, 0]) / (2 * math.pi); z = np.cumsum(np.zeros(1)); res = []; top = v[:, 2].max()
        for f in q: f = list(f); u = a[f]; u = np.where(u < u.max() - .5, u + 1, u); u = np.where(rr[f] < 1e-3, u[rr[f] > 1e-3].mean() if (rr[f] > 1e-3).any() else 0, u); res.append(np.c_[u * m, -v[f, 2] / sv])
        return res
    o = np.zeros(2) if tag in ("cobble", "flag") else R.uniform(0, 1, 2); w = v - v.mean(0); ax = np.linalg.svd(w, full_matrices=False)[2] if tag == "wood" and len(v) > 3 else None; res = []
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
        smooth = tag in ("marble", "cobble", "flag", "stone", "leaf", "clay", "cloth", "iron", "cloudy", "down", "cream", "water"); me.calc_loop_triangles(); nv = np.array([x.normal for x in me.vertices])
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
BROKEN = [False]
def leaf(x, y, c, h, w, tag=None):                                              # the door itself; broken = two stumps on the hinges
    for i in range(5): put(bx((x - w + (i + .5) * w / 2.5, y - .02, h), (w / 5 - .025, .09, h)), c, "wood", .14)
    for e in (.45, 1.55): put(bx((x - .1, y - .14, h * e), (w * .86, .03, .09)), IRON, "iron")
    put(lathe([(.01, -.05), (.17, -.05), (.17, .05), (.1, .05), (.1, 0)], 12), IRON, "iron"); v, q, k, t = L.pop(); L.append((turn(v, 0, 90) + np.array([x + w * .66, y - .16, h]), q, k, t))
def door(x, y, c, h=3.05, w=1.35):
    if not BROKEN[0]: leaf(x, y, c, h, w)
    else:
        put(bx((x, y - .15, h), (w + .1, .03, h + .05)), (.012, .01, .014), "glass0", 0); y -= .14
        for i, a, b in ((0, 0, 4.6), (0, 5.1, 6.0), (1, 0, 2.2), (1, 5.4, 6.0), (4, 5.5, 6.05), (3, 5.7, 6.05)): put(bx((x - w + (i + .5) * w / 2.5, y - .02, (a + b) / 2), (w / 5 - .03, .08, (b - a) / 2), (0, R.uniform(-3, 3), 0), .5), c, "wood", .14)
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
def panes(n): a, b = G[::3] + G[1::3], G[2::3]; G.clear(); done(n + "_pane", a); b and done(n + "_paneb", b)   # two sets, so a lit house can keep a few dark windows
def house(n, w, d, h1, h2, rise, wall, shut, rf, dr=-.5, posts=4, jet=.8, bay=None, kind=0, dorm=(.25,), sg=None, iv=None, junk=1, ground="stone"):
    o = jet; D = w * dr; holes = [(D - 1.75, D + 1.75, 0, 6.6)]; wx = [x for x in (-w * .62, w * .05, w * .58) if abs(x - D) > 3.1]; holes += [(x - 1.1, x + 1.1, h1 * .5 - 1.45, h1 * .5 + 1.55) for x in wx]
    stones(-w, w, 0, h1, -d, holes); [stones(-a, a, 0, h1, -b, (), 1.15, STN, e) for a, b, e in ((d, w, 90), (w, d, 180), (d, w, 270))]; put(bx((D, -d + .5, 3.2), (1.6, .1, 3.4)), (.02, .02, .03), "plaster", 0); door(D, -d + .16, shut * .9)
    for i, x in enumerate(wx): put(bx((x, -d + .5, h1 * .5), (1.2, .1, 1.6)), (.03, .03, .04), "plaster", 0); window(x, h1 * .5, .92, 1.25, -d + .02, shut if w / len(wx) > 2.9 else None, True)
    W, E = w + o, d + o; z0, z1 = h1, h1 + h2
    for a, b, e in ((W, E, 0), (E, W, 90), (W, E, 180), (E, W, 270)): plate(-a, a, z0, z1, -b, wall, e); timbers(a, z0, z1, -b, posts if e in (0, 180) else 3, e, brace=(0, -1) if e == 0 else (1,))
    for i in range(int(W * 2 / 1.35) + 1): X = -W + .25 + i * 1.35; X < W and beam((X, -d + .3, z0 - .2), (X, -E - .28, z0 - .2), .17, .2, TIM * .9, 3, .01, up=(0, 0, 1))
    put(bx((0, 0, z0 - .02), (W, E, .05)), TIM * .6, "wood", 0); xs = np.linspace(-W, W, posts + 1)
    for i in range(posts):
        if i in (0, posts - 1) and posts > 3: continue
        window((xs[i] + xs[i + 1]) / 2, (z0 + z1) / 2 + .15, min(.95, W / posts * .5), h2 * .27, -E - .02, shut if W * 2 / posts > 4.4 else None, i % 2 == 1)
    for e, a, b in ((90, W, E), (270, W, E), (180, E, W)):                       # sides and back have windows too: from the palace the town is seen from there
        for X in (-b * .667, b * .667): window(X, (z0 + z1) / 2 + .1, .8, h2 * .25, -a - .02, None, False, 2, 2, e)
        e != 180 and window(0, z1 + rise * .24, .6, rise * .1, -a - .3, None, False, 2, 2, e); window(b * .1, h1 * .55, .8, 1.15, -a + o - .3, None, False, 2, 2, e)
    roof(W, E, z1, rise, rf, gab=wall * .92); chimney(W * .55, E * .3, z1 + rise * .42, rise * .78); [dormer(W * q, E, z1, rise, rf, wall) for q in dorm]; lantern(D + 2.15, -d - .1, 5.1)
    if sg is not None: sign(W * .86 if D < 0 else -W * .86, -E - .1, h1 + 1.2, sg, kind)
    if iv: ivy(iv * w * .97, -d - .2, 0, h1 + h2 * .8, 2.2, 6)
    if junk: q = -1 if D > 0 else 1; barrel(q * (w - .9), -d - 1.15); barrel(q * (w - 2.35), -d - 1.0, .78); crate(q * (w - .8), -d - 2.6, 0, .6, 12)
    done(n); G and panes(n)
CRM, BLU, OCH, SAG, WHT = lin(224, 212, 190), lin(178, 192, 204), lin(216, 168, 112), lin(178, 184, 148), lin(222, 218, 208); SLT, SLB, SLR = lin(92, 104, 124), lin(74, 88, 112), lin(124, 104, 96)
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
def arch(x, y, z, w, h, d=.5, c=None, lit=True, ang=0, at=(0, 0, 0), bars=True):   # tall pointed window: deep stone frame, leaded glass
    c = lin(226, 222, 212) if c is None else c; P = [(-w, 0), (w, 0), (w, h)] + [(w * math.cos(t) if 0 else w * (1 - s ** 1.6), h + w * 1.5 * s ** .9) for s in np.linspace(.25, 1, 4) for t in (0,)] + [(-w * (1 - s ** 1.6), h + w * 1.5 * s ** .9) for s in np.linspace(.75, .25, 3)] + [(-w, h)]; n = len(P); i0, g0 = len(L), len(G); cx, cz = 0, (h + w) / 2
    ring = lambda k, yy: [(x + cx + (p - cx) * k, yy, z + cz + (q - cz) * (1 + (k - 1) * w / max(cz, .1))) for p, q in P]; v, q = skin([ring(1, y + d * .4), ring(1, y - d * .5), ring(1.34, y - d * .5), ring(1.42, y + d * .4)], True, False); put((v, q), c, "marble", .03)
    v = np.array(ring(1.02, y + d * .1) + [(x, y + d * .1, z + cz)]); G.append((v, [(j, (j + 1) % n, n, n) for j in range(n)], np.array([1., 1, 1]), "glass"))
    if bars: put(bx((x, y - .02, z + (h + w) / 2), (.05, .06, (h + w) / 2)), c * .9, "marble", 0); [put(bx((x, y - .02, z + h * f), (w, .05, .045)), c * .9, "marble", 0) for f in (.33, .66, 1)]
    for S, k in ((L, i0), (G, g0)): S[k:] = [(turn(v, 2, ang) + np.array(at), q, c_, t) for v, q, c_, t in S[k:]]
WHI, GLD, PSL = lin(232, 228, 218), lin(232, 184, 84), lin(66, 84, 118)
def tower(x, y, z0, h, r, cone=2.6, win=3, n=20, gold=True, belt=(.55,)):         # round palace tower: battered foot, belts, corbelled gallery, steep slate hat
    put(lathe([(r * 1.16, z0), (r * 1.14, z0 + 1.2), (r * 1.02, z0 + 3.4), (r, z0 + h * .5), (r * .98, z0 + h)], n, (x, y, 0)), WHI, "ashlar", .03)
    for f in belt: put(lathe([(r * .99, z0 + h * f - .3), (r * 1.08, z0 + h * f - .2), (r * 1.1, z0 + h * f + .15), (r * .99, z0 + h * f + .4)], n, (x, y, 0)), WHI * 1.04, "marble", .02)
    t = z0 + h; R2 = r * 1.24; m = max(8, int(r * 5)); [put(bx((x + math.sin(a) * r * 1.1, y - math.cos(a) * r * 1.1, t - .55), (.16, r * .2, .5), (0, 0, math.degrees(a)), 1), WHI * .9, "marble") for a in np.arange(m) * 2 * math.pi / m]
    put(lathe([(r * .9, t - .1), (R2, t), (R2 * 1.03, t + .25), (R2, t + .5), (R2, t + 1.6), (R2 * .9, t + 1.6), (R2 * .9, t + .4)], n, (x, y, 0)), WHI, "ashlar", .02)
    for a in np.arange(m // 2) * 4 * math.pi / m: put(block((0, 0, 0), (r * .2, .2, .42), .05), WHI, "marble", .04); v, q, c, k = L.pop(); L.append((turn(v, 2, math.degrees(a)) + np.array([x + math.sin(a) * R2 * .95, y - math.cos(a) * R2 * .95, t + 1.95]), q, c, k))
    H = r * 2 * cone * .62; rr = R2 * .93; put(lathe([(rr * 1.1, t + 1.5), (rr * .98, t + 2.1), (rr * .74, t + 1.5 + H * .24), (rr * .42, t + 1.5 + H * .6), (rr * .14, t + 1.5 + H * .9), (.06, t + 1.5 + H)], n, (x, y, 0)), PSL, "tiles", .06)
    if gold: put(lathe([(.02, 0), (.2, .1), (.1, .4), (.32, .8), (.3, 1.05), (.06, 1.3), (.05, 2.4), (.01, 3)], 10, (x, y, t + 1.3 + H)), GLD, "gold", 0)
    for i in range(win): a = (i - (win - 1) / 2) * 52; zz = z0 + h * (.3 + .2 * (i % 2)); arch(0, -r * 1.0, zz, r * .17, r * .62, .5, None, True, a, (x, y, 0), False); arch(0, -r * .98, z0 + h * .74, r * .17, r * .6, .5, None, True, a + 20, (x, y, 0), False)
def pblock(x0, x1, y0, y1, z0, z1, c=None): put(bx(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), ((x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2)), WHI if c is None else c, "ashlar", .02)
def crest(x0, x1, y, z, ang=0):                                                # corbels, a walk, teeth
    i0 = len(L); n = int((x1 - x0) / 1.3); put(bx(((x0 + x1) / 2, y - .3, z + .25), ((x1 - x0) / 2, .7, .28)), WHI * 1.03, "marble", 0)
    for i in range(n): X = x0 + (i + .5) * (x1 - x0) / n; put(bx((X, y - .5, z - .4), (.17, .42, .4), (0, 0, 0)), WHI * .88, "marble"); i % 2 == 0 and put(block((X, y - .7, z + 1.35), (.56, .24, .8), .06), WHI, "marble", .05)
    put(bx(((x0 + x1) / 2, y - .7, z + .7), ((x1 - x0) / 2, .2, .3)), WHI, "ashlar", 0)
def proof(x0, x1, y0, y1, z, rise, hip=.25):                                     # steep palace roof with a gold ridge
    ym = (y0 + y1) / 2; k = (x1 - x0) * hip; n = 7; m = []
    for t in np.linspace(0, 1, n): e = t ** .85; m.append([(x0 - .7 + k * t, y0 - .9 + (ym - y0 + .9) * e, z + rise * t), (x1 + .7 - k * t, y0 - .9 + (ym - y0 + .9) * e, z + rise * t), (x1 + .7 - k * t, y1 + .9 - (y1 + .9 - ym) * e, z + rise * t), (x0 - .7 + k * t, y1 + .9 - (y1 + .9 - ym) * e, z + rise * t)])
    for a, b in zip(m, m[1:]): put(skin([a, b], True, False), PSL, "tiles", .02)
    w = (x1 - x0) / 2 - k + .6; xm = (x0 + x1) / 2; put(bx((xm, ym, z + rise), (w, .14, .2)), GLD, "gold", 0); [put(bx((xm - w + i * 1.1, ym, z + rise + .5), (.1, .08, .42), (0, 0, 0), .2), GLD, "gold", 0) for i in range(int(2 * w / 1.1) + 1)]
def banner(x, y, z, w, h):                                                     # long cloth on a gold pole: folds, gold edge, swallow tail
    u, t = np.linspace(-1, 1, 11), np.linspace(0, 1, 14); v = np.array([(x + a * w * (1 - .06 * b), y - .12 - .16 * math.sin(a * 6 + b * 2) * b, z - h * b + (abs(a) * -.7 + .0) * (b ** 8)) for b in t for a in u]); c = np.array([GLD if abs(a) > .78 or b < .05 or .2 < b < .24 else lin(46, 72, 124) * (1 + .18 * math.sin(a * 6 + b * 2)) for b in t for a in u]); q = [(j * 11 + i, j * 11 + i + 1, (j + 1) * 11 + i + 1, (j + 1) * 11 + i) for j in range(13) for i in range(10)]
    L.append((v, [f[::-1] for f in q], c, "cloth")); put(bx((x, y - .1, z + .1), (w + .4, .1, .1)), GLD, "gold", 0)
def palace(n):                                                                  # one building that climbs: gate, court wall, nave with tall windows, great tower off the middle
    for s in (-1, 1):
        pblock(min(s * 5, s * 27), max(s * 5, s * 27), 0, 3, -6, 11); crest(min(s * 5, s * 27), max(s * 5, s * 27), 0, 11)
        for X in (9, 14.5, 20): put(bx((s * X, -.9, 1), (.8, 1.1, 8), (0, 0, 0), .72), WHI * .97, "ashlar", .02); X < 20 and (banner(s * (X + 2.7), -.5, 9.4, 1.15, 8) if X == 9 else arch(s * (X + 2.7), 0, 3, 1.0, 3.6))
        tower(s * 6.3, -.6, -6, 24, 2.5, 3.1, 3); tower(s * 27.5, 1.5, -8, 23, 3.7, 2.4, 3)
    pblock(-4.6, 4.6, -.4, 4, 9.5, 17); pblock(-4.6, -3.1, -.4, 4, -6, 9.5); pblock(3.1, 4.6, -.4, 4, -6, 9.5); crest(-4.4, 4.4, -.4, 17); proof(-4.6, 4.6, 0, 4, 18, 5, .1); arch(0, -.5, 12, .7, 1.8)
    V = [(3.1 * math.cos(a), 5.8 + 3.6 * math.sin(a)) for a in np.linspace(0, math.pi, 13)]; put(skin([[(a, -.9, b) for a, b in V], [(a * 1.28, -.9, 5.8 + (b - 5.8) * 1.22) for a, b in V], [(a * 1.28, -.3, 5.8 + (b - 5.8) * 1.22) for a, b in V]], False, False), GLD, "gold", 0); put(skin([[(a, -.9, b) for a, b in V], [(a, 4, b) for a, b in V]], False, False), WHI * .7, "marble", 0)
    for i in range(7): put(bx((-2.7 + i * .9, 1.4, 4.6), (.42, .14, 4.7)), TIM * 1.1, "wood"); 
    for z in (1.5, 4.5, 7.2): put(bx((0, 1.2, z), (3, .06, .2)), GLD * .8, "gold", 0)
    pblock(-15, 15, 12, 36, -6, 21); crest(-15, 15, 12, 21); proof(-14, 14, 13, 35, 22, 13, .18)
    for i in range(6):
        X = -12.5 + i * 5; put(bx((X, 11.2, 6), (.75, 1.5, 13), (0, 0, 0), .6), WHI * .98, "ashlar", .02); put(lathe([(.5, 19), (.5, 21.4), (.02, 24.6)], 8, (X, 10.6, 0)), WHI, "marble"); i < 5 and arch(X + 2.5, 12, 11.4, 1.5, 5.4)
    for s in (-1, 1): pblock(min(s * 15, s * 25), max(s * 15, s * 25), 16, 32, -6, 14); crest(min(s * 15, s * 25), max(s * 15, s * 25), 16, 14); proof(min(s * 15, s * 25), max(s * 15, s * 25), 17, 31, 15, 8, .2); [arch(s * X, 16, 6, .8, 3.6) for X in (18, 22)]
    pblock(-6, 6, 22, 34, 18, 46); crest(-6, 6, 22, 46); [put(bx((s * 6, y, 30), (1.0, 1.0, 17), (0, 0, 0), .7), WHI * .97, "ashlar", .02) for s in (-1, 1) for y in (22, 34)]; [arch(s * 3.6, 22, 29, 1.05, 9) for s in (-1, 1)]; banner(0, 21.2, 42.5, 1.5, 13); put(block((0, 28, 47.2), (4.6, 2.6, .9), .2), WHI, "marble"); put(block((0, 28, 48.6), (3.4, 1.9, .6), .15), WHI, "marble"); put(tube([(11.5 * math.cos(a), 28, 60.6 + 11.5 * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi * 1.5, 61)], .42, 10), GLD, "gold", 0); [put(bx((11.5 * math.sin(a), 28, 60.6 + 11.5 * math.cos(a)), (.24, .24, 1.5 if i % 2 else 2.3), (0, math.degrees(a), 0), .05), GLD, "gold", 0) for i in range(16) for a in (i * math.pi / 8,) if i != 8]
    for s, y in ((-1, 22), (1, 22), (-1, 34), (1, 34)): tower(s * 6.4, y, 40, 9, 1.35, 3.0, 1, 14)
    tower(-17, 24, 0, 37, 3.3, 3.0, 3, belt=(.35, .7)); tower(18.5, 29, 0, 46, 3.0, 3.3, 3, belt=(.35, .7)); tower(-26, 30, -6, 29, 3.0, 2.6, 3); tower(28, 28, -6, 25, 2.8, 2.6, 2); tower(11.5, 37, 10, 42, 2.1, 3.4, 2)
    done(n); panes(n)
def cliff(n):                                                                   # the rock under it: split faces, ledges, grass
    m = []; N = 96; K = 15
    for j in range(K):
        t = j / (K - 1); z = -36 + 36 * t; row = []
        for i in range(N): a = i * 2 * math.pi / N; f = math.floor((a * 9 + .8 * math.sin(a * 5)) / .9); rr = 1 + .1 * math.sin(f * 2.3) + .05 * math.sin(f * 5.1 + math.floor(t * 6) * 1.7) + .03 * R.uniform(-1, 1); led = .07 * math.floor(t * 5 + .5 * math.sin(f)) ; q = (1.34 - led) * rr if j < K - 1 else 1; row.append((36 * q * math.cos(a), 20 + 25 * q * math.sin(a), z + (.9 * R.uniform(-1, 1) if 0 < j < K - 1 else 0)))
        m.append(row)
    v, q = skin(m, True, True); k = .72 + .22 * S.noise(v, .25, 3) + .1 * S.noise(v, 1.1, 4); L.append((v, q, np.clip(lin(150, 148, 152) * k[:, None] * 1.25, 0, 1), "stone")); P = [v[R.randint(len(v) - 2)] + np.array([0, 0, R.uniform(.1, .6)]) for _ in range(260)]; leaves([p + R.normal(0, .8, 3) * (1, 1, .4) for p in P if p[2] > -30 for _ in range(9)], lin(84, 110, 62), .5); SC["stone"] = (11, 11); done(n, out=False); SC["stone"] = (5, 5)
def far(n, w, d, h1, h2, rise, wall, rf, ch=1):                                   # same town from a distance: few faces, same colours
    put(bx((0, 0, h1 / 2), (w, d, h1 / 2)), STN, "rubble", 0); o = .6; z1 = h1 + h2; W, E = w + o, d + o
    for a, b, e in ((W, E, 0), (E, W, 90), (W, E, 180), (E, W, 270)):
        i0, g0 = len(L), len(G); L.append((np.array([(-a, -b, h1), (a, -b, h1), (a, -b, z1), (-a, -b, z1)]), [(0, 1, 2, 3)], wall, "plaster"))
        for z in (h1 + .2, z1 - .2): put(bx((0, -b - .05, z), (a + .1, .18, .24)), TIM, "wood")
        xs = np.linspace(-a, a, 5 if a > 5 else 4); [put(bx((X, -b - .03, h1 + h2 / 2), (.18, .16, h2 / 2)), TIM, "wood") for X in xs]
        for X in (xs[1:] + xs[:-1]) / 2: put(bx((X, -b - .04, h1 + h2 * .52), (.62, .05, h2 * .27)), (1, 1, 1), "glass", 0, G); put(bx((X, -b - .02, h1 + h2 * .52), (.78, .08, h2 * .27 + .16)), TIM * 1.1, "wood"); v = G[-1][0]; v[:, 1] -= .1
        if e in (0, 180): put(bx((-w * .4, -d - .05, 2.9), (1.2, .12, 2.9)), TIM * 1.2, "wood"); [(put(bx((X, -d - .05, h1 * .52), (.95, .1, 1.3)), TIM, "wood"), put(bx((X, -d - .17, h1 * .52), (.78, .04, 1.1)), (1, 1, 1), "glass", 0, G)) for X in (w * .2, w * .68)]
        for S_, k in ((L, i0), (G, g0)): S_[k:] = [(turn(v, 2, e), q, c, t) for v, q, c, t in S_[k:]]
    for s in (-1, 1):
        m = [[(x, s * (E + 1) * (1 - t), z1 + rise * t - .3 - .45 * (1 - (x / W) ** 2) * t) for x in np.linspace(-W - .7, W + .7, 7)] for t in np.linspace(0, 1, 5)]; v, q = skin(m, False, False); put((v, q if s < 0 else [f[::-1] for f in q]), rf, "tiles", .04); put((v - (0, 0, .2), [f[::-1] for f in q] if s < 0 else q), TIM * .6, "wood", 0)
    for e in (-1, 1): L.append((np.array([(e * W, -E, z1), (e * W, E, z1), (e * W, 0, z1 + rise * .96)]), [(0, 1, 2)] if e > 0 else [(1, 0, 2)], wall * .92, "plaster")); [beam((e * (W + .72), s * (E + 1), z1 - .4), (e * (W + .72), 0, z1 + rise - .35), .16, .24, TIM, 2, 0, up=(e, 0, 0)) for s in (-1, 1)]
    put(bx((W * .5, E * .3, z1 + rise * .9), (.7, .6, rise * .45)), STN * .9, "rubble"); done(n); panes(n)
def plaza(n):                                                                    # the class ring: worn flags, a raised rim, a gold line, a star stone in the middle
    def disc(r0, r1, z, c, tag, k=72): a = np.linspace(0, 2 * math.pi, k, endpoint=False); rs = np.linspace(r0, r1, max(2, int((r1 - r0) / 1.4) + 1)); v = np.array([(r * math.cos(t), r * math.sin(t), z + .02 * math.sin(r * 2 + t * 5)) for r in rs for t in a]); q = [(j * k + i, (j + 1) * k + i, (j + 1) * k + (i + 1) % k, j * k + (i + 1) % k) for j in range(len(rs) - 1) for i in range(k)]; sh_ = 1 - .2 * (.5 + .5 * np.sin(v[:, 0] * .5 + 2 * np.sin(v[:, 1] * .22))); L.append((v, q, c * sh_[:, None], tag))
    disc(15.6, 27, .1, lin(190, 184, 178), "cobble"); disc(.01, 14.2, .3, lin(222, 214, 200), "flag")
    for r, w, h, m, c in ((14.9, .7, .34, 44, STN * 1.15), (26.6, .6, .3, 76, STN), (5.2, .32, .12, 20, STN * .75)):
        for i in range(m): a = i * 360 / m; b = math.pi * r / m * .96; v, q = block((0, 0, 0), (b, w, .22), .07); put((turn(v + (0, -r, h), 2, a), q), c, "stone", .12)
    for r in (13.4, 4.2): T_ = np.linspace(0, 2 * np.pi, 72, endpoint=False); put(skin([[(q * math.cos(t), q * math.sin(t), z) for t in T_] for q, z in ((r - .16, .3), (r - .16, .37), (r + .16, .37), (r + .16, .3))], True, False), GLD, "gold", 0)
    for i in range(16): a = i * 22.5; put((turn(bx((0, -9, .33), (.1 if i % 2 else .18, 3.6, .03))[0], 2, a), BQ), GLD if i % 2 == 0 else STN * .7, "gold" if i % 2 == 0 else "stone", 0)
    done(n, out=False)
def stair(n):                                                                    # 26 steps of 2 x 1.31, in single stones, walls that step beside them, lamps of stone
    for i in range(26):
        x = -7; z = 1.31 * (i + 1); y = i * 2 + 1
        while x < 7: w = min(R.uniform(3.4, 5.6), 7 - x); w = 7 - x if 7 - x - w < 1 else w; put(block((x + w / 2, y + .05, z - .68 + R.uniform(-.02, .02)), (w / 2 - .02, 1.08, .68), .09), WHI * .97, "marble", .07); x += w
        if i % 2 == 0:
            for s in (-1, 1): put(bx((s * 7.95, y + 1, (z + 3.4) / 2 - 1), (.85, 2.02, (z + 3.4) / 2 + 1)), WHI, "ashlar", .03); put(block((s * 7.95, y + 1, z + 3.6), (1.12, 2.06, .24), .08), WHI, "marble", .05); i % 4 == 0 and put(lathe([(.3, 0), (.55, .1), (.28, .4), (.34, 1.1), (.7, 1.5), (.66, 1.75), (.01, 1.75)], 14, (s * 7.95, y + 1, z + 3.8)), WHI, "marble", .03)
    done(n, out=False)
def flame(n):                                                                    # three tongues that lean and twist, pale core
    for x, h, r, c, b in ((0, 1.5, .34, lin(255, 150, 54), .1), (.17, 1.0, .22, lin(255, 120, 40), .22), (-.18, .85, .2, lin(255, 120, 40), -.2), (0, .75, .2, lin(255, 226, 150), .04)):
        m = lathe([(.02, 0), (r * .8, h * .1), (r, h * .26), (r * .72, h * .5), (r * .3, h * .78), (.01, h)], 9); v = m[0]; t = v[:, 2] / h; v[:, 0] += x + b * t * t + .07 * np.sin(t * 5); v[:, 1] += .06 * np.sin(t * 6 + x * 9) - (.16 if r == .2 and h == .75 else 0); put((v, m[1]), c, "glass", 0)
    done(n)
def lamp(n):
    put(block((0, 0, .35), (.5, .5, .35), .1), STN, "stone"); beam((0, 0, .6), (0, 0, 8.2), .17, .17, TIM * .8, 5, .02); beam((0, 0, 7.6), (0, -1.5, 7.6), .1, .1, TIM * .8, 3, 0, up=(0, 0, 1)); beam((0, 0, 6.5), (0, -1.0, 7.5), .08, .08, TIM * .8, 3, 0, up=(0, 0, 1)); lantern(0, -.5, 6.75, .9); done(n); panes(n)
def crooked(n):                                                                  # Poppy's grandma: small, leaning, patched, its back to the end of the street
    house(n, 5.4, 5, 7.4, 5.4, 9.6, lin(226, 196, 150), lin(120, 74, 60), lin(108, 92, 86), .35, 3, 1.1, dorm=(-.3,), iv=-1, junk=1)
def smashed(n): BROKEN[0] = True; crooked(n); BROKEN[0] = False
def doorleaf(n):                                                                # the door after the guards: lies on its back, cracked across, splinters
    c = lin(120, 74, 60) * .9
    for i in range(1, 5):
        k = R.uniform(-.5, .5); a = R.uniform(-4, 4)
        for z0, z1, b in ((-3 + (i == 1) * 1.1, k - .05, 0), (k + .1, 3 - (i == 4) * .9, a)): put(bx((-1.35 + (i + .5) * .54, (z0 + z1) / 2, .2 + .05 * (b != 0)), (.25, (z1 - z0) / 2, .08), (R.uniform(-2, 2), 0, b), 1), c, "wood", .14)
    for e in (-1.5, 1.5): put(bx((.1, e, .33), (1.15, .09, .03), (0, 0, R.uniform(-5, 5))), IRON, "iron")
    for i in range(16): put(bx((R.uniform(-3, 3), R.uniform(-4, 4), .1), (.05, R.uniform(.25, .7), .04), (R.uniform(-8, 8), 0, R.uniform(0, 180)), .3), c * 1.3, "wood", .2)
    done(n)
def wallseg(n):                                                                 # the city wall from its foot: battered base, buttress, string course, slits, stains, walk on top
    pblock(-12, 12, 0, 4, -2, 46); put(bx((0, .2, 1.5), (12, 1.7, 3.5), (0, 0, 0), .55), WHI * .92, "ashlar", .02); put(bx((0, -.25, 22), (12, .3, .45)), WHI * 1.04, "marble", 0); put(bx((0, -.2, 39), (12, .25, .35)), WHI * 1.04, "marble", 0)
    put(bx((-8, -1.1, 14), (1.5, 2.1, 16), (0, 0, 0), .55), WHI * .96, "ashlar", .02); put(block((-8, -1.0, 30.3), (1.1, 1.3, .4), .1), WHI * 1.05, "marble")
    for x in (-3, 5): put(bx((x, -.02, 30), (.2, .05, 1.7)), WHI * .22, "marble", 0); [put(bx((x + e * .38, -.1, 30), (.14, .16, 1.95)), WHI * 1.02, "marble", 0) for e in (-1, 1)]; put(bx((x, -.06, 27.8), (.75, .16, .16)), WHI, "marble", 0); put(bx((x, -.06, 32.1), (.75, .16, .16)), WHI, "marble", 0)
    for x in (1, 9): put(block((x, -.6, 19), (.5, .8, .5), .12), WHI * .9, "marble"); put(bx((x, -.02, 13), (.42, .03, 5.6), (0, 0, 0), 1.8), WHI * .6, "plaster", 0)
    crest(-12, 12, 0, 46); ivy(4, -1.1, 0, 21, 5, 9); ivy(-3.5, -1.0, 0, 12, 3.2, 6); done(n)
def wtower(n): tower(0, 0, -2, 54, 6, 1.9, 3, 26, True, (.42, .8)); done(n); panes(n)
def gatehouse(n):                                                               # top of the long stair: two towers, a pointed gate half shut, gold over the arch
    for s in (-1, 1): tower(s * 9.5, 1, -8, 27, 3.4, 2.4, 3); pblock(min(s * 4.2, s * 9), max(s * 4.2, s * 9), 0, 4, -6, 16)
    pblock(-4.2, 4.2, 0, 4, 11, 16); crest(-7, 7, 0, 16); V_ = [(4.2 * math.cos(a), 7 + 4 * math.sin(a)) for a in np.linspace(0, math.pi, 15)]; put(skin([[(a, -.3, b) for a, b in V_], [(a * 1.2, -.3, 7 + (b - 7) * 1.18) for a, b in V_], [(a * 1.2, .2, 7 + (b - 7) * 1.18) for a, b in V_]], False, False), GLD, "gold", 0); put(skin([[(a, -.1, b) for a, b in V_], [(a, 4, b) for a, b in V_]], False, False), WHI * .7, "marble", 0)
    for i in range(7): put(bx((-3.6 + i * 1.2, 2, 9.2), (.13, .13, 2.6)), IRON, "iron"); put(lathe([(.16, 0), (.01, -.6)], 6, (-3.6 + i * 1.2, 2, 6.6)), IRON, "iron")
    for z in (8, 9.6, 11): put(bx((0, 2, z), (4.1, .1, .1)), IRON, "iron")
    for s in (-1, 1): banner(s * 6.3, -.4, 13.6, 1.1, 8)
    done(n); panes(n)
def porch(n):                                                                   # she lives above the flood line: worn slabs, three steps to the door (door at x 1.9)
    for y in np.arange(-8.2, -4.2, 1.35):
        x = -6.6
        while x < 6.6: w = min(R.uniform(1.6, 2.6), 6.6 - x); put(block((x + w / 2, y + .67, .76 + R.uniform(-.02, .02)), (w / 2 - .03, .64, .74), .1), STN * R.uniform(.86, 1.1), "stone", .05); x += w
    put(bx((0, 1, .7), (6.5, 5.4, .7)), STN * .8, "stone", 0)
    for i in range(3):
        y = -8.9 - i * 1.15; z = 1.1 - i * .38; x = -.7
        while x < 4.5: w = min(R.uniform(1.5, 2.3), 4.5 - x); w = 4.5 - x if 4.5 - x - w < .6 else w; put(block((x + w / 2, y, z / 2), (w / 2 - .025, .62, z / 2), .1), STN * R.uniform(.92, 1.12), "stone", .05); x += w
    leaves([(R.uniform(-6.5, 6.5), -8.35 - abs(R.normal(0, .12)), R.uniform(.05, .5)) for _ in range(160)], lin(84, 112, 56), .14, True); done(n)
def cloth(n, w, h, c, shape=None, patch=None):                                  # one piece on the line: hangs from y 0 z 0 down, folds grow to the hem
    a, b = 15, 17; U, V_ = np.linspace(-1, 1, a), np.linspace(0, 1, b); P = []; K = []
    for t in V_:
        k = shape(t) if shape else 1
        for u in U: P.append((u * w * k, .1 * math.sin(u * 7 + t * 2.5) * (.3 + t), -h * t - .12 * (1 - u * u) * (1 - t) * .8)); d = patch and abs(u - patch[0]) < .3 and abs(t - patch[1]) < .16; K.append(np.array(patch[2] if d else c) * (.84 + .2 * math.sin(u * 7 + t * 2.5 + 1)))
    q = [(j * a + i, j * a + i + 1, (j + 1) * a + i + 1, (j + 1) * a + i) for j in range(b - 1) for i in range(a - 1)]; P = np.array(P); L.append((P, q, np.array(K), "cloth")); L.append((P + (0, .035, 0), [f[::-1] for f in q], np.array(K) * .9, "cloth"))
    for s in (-.8, .8): put(block((s * w * (shape(0) if shape else 1), 0, .05), (.05, .1, .2), .02), TIM * 2, "wood")
    done(n, out=False)
def shirt(n): cloth(n, 1.45, 2.3, lin(150, 166, 184), lambda t: 1 if t < .34 else .62, (.2, .62, lin(178, 128, 84)))
def sheetw(n): cloth(n, 2.3, 3.5, lin(226, 218, 200), None, (-.45, .7, lin(126, 150, 176)))
def sock(n): cloth(n, .3, 1.2, lin(204, 164, 84), lambda t: 1 if t < .7 else 1.35)
def apron(n): cloth(n, 1.0, 2.1, lin(112, 132, 96), lambda t: .6 + .4 * min(1, t * 2), (.3, .6, lin(214, 200, 168)))
def heap(n):                                                                    # washing torn off and walked over
    for i, (x, y, c, s) in enumerate(((0, 0, lin(226, 218, 200), 1.5), (1.5, .6, lin(150, 166, 184), .9), (-1.3, .9, lin(112, 132, 96), .8))):
        a, b = np.linspace(0, 2 * math.pi, 25)[:-1], np.linspace(.02, 1, 8); v = np.array([(x + s * r * (1 + .22 * math.sin(q * 3 + i)) * math.cos(q), y + s * .7 * r * (1 + .2 * math.sin(q * 4 + i)) * math.sin(q), .05 + .32 * s * (1 - r ** 1.5) * (1 + .5 * math.sin(q * 5 + r * 6))) for r in b for q in a]); f = [(j * 24 + k, j * 24 + (k + 1) % 24, (j + 1) * 24 + (k + 1) % 24, (j + 1) * 24 + k) for j in range(7) for k in range(24)]; put((v, f), c, "cloth", 0)
    done(n, out=False)
def post(n): beam((0, 0, -.3), (0, 0, 7), .15, .15, TIM * 1.1, 5, .03); beam((0, -.7, 6.6), (0, .7, 6.6), .09, .09, TIM * 1.1, 3, .01, up=(0, 0, 1)); done(n)
def bed(n):                                                                     # cabbages behind a string fence
    put(block((0, 0, .14), (2.5, 1.3, .2), .12), lin(86, 62, 44), "rubble")
    for i in range(8):
        x, y = -1.9 + (i % 4) * 1.25 + R.uniform(-.1, .1), -.6 + (i // 4) * 1.2
        for k in range(9): a = k * 137.5; r = .16 + k * .045; v = np.array([(u * .3 * (1 - t * .35), -t * .44, .1 + .5 * t - .34 * t * t * (k / 8)) for t in (0, .5, 1) for u in (-1, 0, 1)]); q = [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 7, 6), (4, 5, 8, 7)]; v = turn(v, 2, a) + np.array([x - r * .4 * math.sin(math.radians(-a)), y - r * .4 * math.cos(math.radians(a)), .28]); cc = lin(120, 158, 96) * (1.2 - k * .05); put((v, q + [f[::-1] for f in q]), cc, "leaf", .06)
    for x in (-2.7, 0, 2.7): put(bx((x, -1.5, .6), (.07, .07, .7)), TIM * 1.4, "wood")
    for z in (.7, 1.1): put(bx((0, -1.5, z), (2.7, .02, .02)), lin(190, 170, 130), "wood", 0)
    done(n)
GWH, GST = lin(222, 222, 226), lin(150, 156, 170)
def g_torch(n):                                                                 # a long guard torch, spiked into the ground; flame sits at z 6.5
    beam((0, 0, -.2), (0, 0, 5.7), .1, .1, TIM * .9, 6, .015); put(lathe([(.1, 5.3), (.17, 5.5), (.3, 6.1), (.34, 6.5), (.28, 6.5), (.2, 6.1)], 12), IRON * 1.3, "iron"); [put(bx((.3 * math.cos(a), .3 * math.sin(a), 6.55), (.03, .03, .34)), IRON * 1.3, "iron") for a in np.arange(5) * 1.2566]; put(lathe([(.01, 6.2), (.24, 6.2), (.2, 6.6), (.01, 6.7)], 10), lin(60, 44, 36), "wood"); done(n)
def g_helm(n):                                                                  # kingdom helmet on its side: white steel, gold rim and crest, dark eye slit
    put(lathe([(.66, 0), (.7, .06), (.67, .45), (.66, .8), (.5, 1.16), (.22, 1.36), (.01, 1.4)], 24), GWH, "iron"); put(lathe([(.68, -.03), (.75, .05), (.68, .14)], 24), GLD, "gold"); put(lathe([(.01, .02), (.64, .02), (.64, .04), (.01, .05)], 20), (.03, .03, .04), "plaster", 0)
    put(bx((0, -.63, .62), (.42, .08, .05)), (.02, .02, .03), "plaster", 0); put(bx((0, -.67, .38), (.05, .05, .3)), GLD, "gold")
    for i in range(9): a = -40 + i * 18; put(bx((0, .66 * math.sin(math.radians(a - 20)), .72 + .72 * math.cos(math.radians(a - 20))), (.05, .12, .17), (a - 20, 0, 0), .7), lin(64, 92, 150), "cloth", .12)
    for k in (L,): k[:] = [(turn(v, 0, 84) + np.array([0, 0, .68]), q, c, t) for v, q, c, t in k]
    done(n)
def g_spear(n):                                                                 # lies along y
    beam((0, -3.6, .12), (0, 3.4, .12), .07, .07, TIM * 1.5, 7, .01, up=(0, 0, 1)); put(bx((0, 4.1, .12), (.2, .7, .035), (0, 0, 0)), GST, "iron"); v, q, c, t = L.pop(); v = v.copy(); m = v[:, 1] > 4.1; v[m, 0] *= .04; L.append((v, q, c, t)); put(bx((0, 3.4, .12), (.13, .16, .13)), GLD, "gold"); put(bx((0, 2.9, .1), (.3, .34, .03), (0, 0, 8)), lin(64, 92, 150), "cloth"); done(n)
def g_boot(n):
    put(lathe([(.34, .28), (.33, .9), (.4, 1.5), (.43, 1.6), (.37, 1.6), (.3, .9)], 16), lin(92, 74, 62), "wood", .03); put(block((0, -.24, .26), (.33, .66, .25), .14), lin(92, 74, 62), "wood"); put(block((0, -.24, .05), (.37, .72, .07), .03), lin(48, 40, 38), "wood"); put(lathe([(.42, 1.42), (.47, 1.5), (.42, 1.6)], 16), GLD, "gold"); done(n)
OUTS = dict(smashed=smashed, doorleaf=doorleaf, wallseg=wallseg, wtower=wtower, gatehouse=gatehouse, porch=porch, shirt=shirt, sheetw=sheetw, sock=sock, apron=apron, heap=heap, post=post, bed=bed, g_torch=g_torch, g_helm=g_helm, g_spear=g_spear, g_boot=g_boot)
HOUSES = dict(h_b=lambda n: house(n, 6.2, 5.6, 7.6, 7.4, 9.6, BLU, lin(112, 74, 62), SLB, .5, 3, .9, dorm=(0,), sg=lin(112, 52, 60) * 0 + lin(64, 92, 70), kind=1), h_c=lambda n: house(n, 7.6, 5.6, 8.4, 5.8, 7.6, OCH, lin(74, 92, 66), SLR, -.45, 4, .7, dorm=(-.4, .4), iv=1), h_d=lambda n: house(n, 5.6, 5.4, 8, 8.6, 9, SAG, lin(70, 78, 104), SLT, -.35, 3, 1.0, dorm=(.0,), sg=lin(150, 104, 52)), h_e=lambda n: house(n, 7, 5.6, 7.8, 6.8, 9.2, WHT, lin(96, 112, 104), SLB, .5, 4, .8, dorm=(.45,), iv=-1),
 f_a=lambda n: far(n, 7, 5.6, 7.6, 6.6, 8.4, CRM, SLT), f_b=lambda n: far(n, 6, 5.4, 7.6, 8, 9, BLU, SLB), f_c=lambda n: far(n, 7.4, 5.6, 7.6, 6, 7.6, OCH, SLR), f_d=lambda n: far(n, 6.4, 5.6, 8, 7, 9.4, WHT, SLB), palace=palace, cliff=cliff, plaza=plaza, stair=stair, lamp=lamp, flame=flame, crooked=crooked, street=lambda n: street(n), h_a=lambda n: house(n, 7, 5.6, 8, 6.6, 8.6, CRM, lin(64, 96, 112), SLT, -.5, 4, .8, sg=lin(54, 78, 112), iv=1))
HOUSES.update(OUTS)
for n in (A[1].split(",") if len(A) > 1 else HOUSES): HOUSES[n](n)
json.dump(OUT, open(A[0], "w"))
