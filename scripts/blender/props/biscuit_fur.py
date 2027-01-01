"""Biscuit, second build (zaiyh 2026-12-29: "Make a new model for Biscuit, a highly detailed dog model"). A golden retriever puppy with modelled fur, proportions read off two Wikimedia photos
(File:Golden_Retriever_puppy_standing.jpg, File:Callie_the_golden_retriever_puppy.jpg). Front -Y, ground z = 0, back 1.35 studs high. Colour is painted per corner; fur normals lean on the skin's, so he shades soft.
Parts with a joint each (JOINT): body head jaw earL earR legFL legFR legBL legBR tail. Mesh "<part>_<n>", at most 20000 triangles each.
  blender -b -P scripts/blender/props/biscuit_fur.py -- library/props   -> library/props/biscuit_fur/biscuit_fur_vc.npz + preview_*.png; to Studio: projects/pie/studio/push_vc.py biscuit_fur"""
import bpy, bmesh, math, random, sys, json
from pathlib import Path
import numpy as np
from mathutils import Vector, Matrix, noise
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
V = Vector; rnd = random.Random(7); C = lambda *c: np.array(c) / 255
N3 = lambda p, s, k=0: noise.noise(V(p) * s + V((k * 7.1, k * 3.3, k * 5.7)))
def mix(a, b, u): return a + (b - a) * min(1, max(0, u))
JOINT = {"body": (0, 0, .95), "head": (0, -.80, 1.42), "jaw": (0, -1.20, 1.535), "earL": (-.25, -.98, 1.95), "earR": (.25, -.98, 1.95), "legFL": (-.23, -.60, .84), "legFR": (.23, -.60, .84), "legBL": (-.23, .62, .84), "legBR": (.23, .62, .84), "tail": (0, .90, 1.13)}
CREAM, GOLD, RUST, PALE = C(238, 202, 144), C(228, 176, 104), C(200, 126, 58), C(250, 230, 194)
# another dog from the same bones: set these from your own script before build() (see shaggy_dog.py); the defaults are Biscuit
NAME, COLLAR, NOSE_SKIN, SHAG, EXTRA = "biscuit_fur", C(206, 20, 32), None, (lambda part, p, n: 1.0), {}
JOINT["tag"] = (0, -1.05, 1.0); OUT = {k: [] for k in JOINT}            # part -> list of (verts, normals, colours, tris)

def add(part, v, n, c, f): OUT[part].append((np.array(v, "f4"), np.array(n, "f4"), np.clip(np.array(c, "f4"), 0, 1), np.array(f, "i4")))
def grab(part, bm, col, M=None):
    if M is not None: bm.transform(M)
    bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update(); bm.verts.index_update()
    add(part, [v.co[:] for v in bm.verts], [v.normal[:] for v in bm.verts], [col(v.co, v.normal) if callable(col) else col for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces]); bm.free()
def ball(part, p, r, col, s=(1, 1, 1), sub=3, R=None):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r); M = Matrix.Translation(p) @ (R or Matrix()) @ Matrix.Diagonal((*s, 1)); grab(part, bm, col, M)
def tube(part, P, r, col, closed=False, seg=8, flat=None):
    """round tube along points; flat = (half width along the up side, half thickness) for a strap"""
    bm = bmesh.new(); n = len(P); rows = []
    for i, p in enumerate(P):
        a, b = (P[(i - 1) % n], P[(i + 1) % n]) if closed else (P[max(i - 1, 0)], P[min(i + 1, n - 1)]); d = (V(b) - V(a)).normalized(); up = V((0, .45, 1)) if flat else V((0, 0, 1)) if abs(d.z) < .9 else V((1, 0, 0)); s = d.cross(up).normalized(); u = s.cross(d); q = r(i / (n - 1)) if callable(r) else r
        rows.append([bm.verts.new(V(p) + (s * math.cos(t) * flat[1] * (1 if abs(math.cos(t)) < .8 else 1) + u * max(-.8, min(.8, 1.3 * math.sin(t))) / .8 * flat[0] if flat else (s * math.cos(t) + u * math.sin(t)) * q)) for t in [j / seg * math.tau for j in range(seg)]])
    for a, b in zip(rows, rows[1:] + (rows[:1] if closed else [])):
        for j in range(seg): bm.faces.new((a[j], a[(j + 1) % seg], b[(j + 1) % seg], b[j]))
    if not closed: bm.faces.new(rows[0]); bm.faces.new(rows[-1])
    grab(part, bm, col)

def path(p, q, a, b, n=6): return [(*V(p).lerp(V(q), i / (n - 1)), a + (b - a) * i / (n - 1)) for i in range(n)]
def flesh(balls, vox=.03, it=10, tris=3600):
    """balls (x, y, z, r[, sx, sy, sz]) melted into one body"""
    bm = bmesh.new()
    for b in balls:
        s = b[4:] or (1, 1, 1); r = bmesh.ops.create_icosphere(bm, subdivisions=3, radius=b[3])
        for v in r["verts"]: v.co = V((v.co.x * s[0] + b[0], v.co.y * s[1] + b[1], v.co.z * s[2] + b[2]))
    me = bpy.data.meshes.new("f"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("f", me); bpy.context.scene.collection.objects.link(o)
    m = o.modifiers.new("r", "REMESH"); m.mode = "VOXEL"; m.voxel_size = vox; m = o.modifiers.new("s", "SMOOTH"); m.factor = .5; m.iterations = it
    dg = bpy.context.evaluated_depsgraph_get(); n = len(o.evaluated_get(dg).data.polygons) * 2; m = o.modifiers.new("d", "DECIMATE"); m.ratio = min(1, tris / n); bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); bm.from_mesh(o.evaluated_get(dg).data); bpy.data.objects.remove(o); bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); return bm

def fur(part, bm, flow, look, gap, bald=lambda p: False):
    """look(p, n) -> (length, half width, lift, colour); flow(p, n) -> direction the hair lies; gap(p) -> distance between roots"""
    bm.verts.ensure_lookup_table(); T = [(f.verts[0].co.copy(), f.verts[1].co.copy(), f.verts[2].co.copy(), [v.normal.copy() for v in f.verts], f.calc_area()) for f in bm.faces]; W = np.cumsum([t[4] for t in T]); area = W[-1]
    want = int(area / (.22 * min(gap(t[0]) for t in T) ** 2)); want = min(want, 90000); pts = []; grid = {}
    for x in sorted(rnd.random() * area for _ in range(want)):
        t = T[min(int(np.searchsorted(W, x)), len(T) - 1)]; a, b = rnd.random(), rnd.random(); a, b = (1 - a, 1 - b) if a + b > 1 else (a, b); pts.append((t[0] + (t[1] - t[0]) * a + (t[2] - t[0]) * b, (t[3][0] * (1 - a - b) + t[3][1] * a + t[3][2] * b).normalized()))
    rnd.shuffle(pts); v, nn, c, f = [], [], [], []; cell = max(gap(t[0]) for t in T) * 1.01; K = 0
    for p, n in pts:
        if bald(p): continue
        g = gap(p); k = tuple(int(math.floor(q / cell)) for q in p); near = False
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for l in (-1, 0, 1):
                    if any((p - q).length_squared < g * g for q in grid.get((k[0] + i, k[1] + j, k[2] + l), ())): near = True
        if near: continue
        grid.setdefault(k, []).append(p); L, w, lift, col = look(p, n); L *= rnd.uniform(.78, 1.22) * SHAG(part, p, n); d = V(flow(p, n)); d = d - n * d.dot(n)
        if d.length < 1e-4: continue
        d.normalize(); s = n.cross(d); d = (d + s * (rnd.gauss(0, .16) + .55 * N3(p, 3.2, 1))).normalized(); s = n.cross(d); o = len(v); col = np.asarray(col) * (1 + rnd.gauss(0, .045) + .10 * N3(p, 4.5, 3))
        root = p - n * .012; m1 = p + d * L * .38 + n * L * lift; m2 = p + d * L * .72 + n * L * lift * .95; tip = p + d * L + n * L * lift * .45 + s * L * rnd.uniform(-.12, .12); th = w * .55
        fine = L < .10; rows = ((root, w * .8, .84), (m1 * .5 + m2 * .5, w * .95, 1.0)) if fine else ((root, w * .8, .82), (m1, w, .95), (m2, w * .75, 1.03))
        for q, ww, sh in rows:
            for a, h in ((-1, 0), (0, 1), (1, 0)): v.append(q + s * ww * a + n * th * h * (ww / w)); nn.append((n + s * a * .20 + d * .08).normalized()); c.append(col * sh * (1 if h else .95))
        v.append(tip); nn.append((n + d * .18).normalized()); c.append(col * 1.08); e = o + 3 * (len(rows) - 1)
        for r in range(0, 3 * (len(rows) - 1), 3): f += [[o + r + a, o + r + b, o + r + 3 + b] for a, b in ((0, 1), (1, 2))] + [[o + r + a, o + r + 3 + b, o + r + 3 + a] for a, b in ((0, 1), (1, 2))]
        f += [[e, e + 1, e + 3], [e + 1, e + 2, e + 3]]; K += 1
        if K % 1900 == 0: add(part, v, nn, c, fix(v, nn, f)); v, nn, c, f = [], [], [], []
    if v: add(part, v, nn, c, fix(v, nn, f))
    print("fur", part, K, flush=True)
def fix(v, n, f):
    v = np.array(v); n = np.array(n); f = np.array(f); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); w = (g * n[f].mean(1)).sum(1) < 0; f[w] = f[w][:, ::-1]; return f
def skin(part, bm, col): grab(part, bm.copy(), col)

def build():
    # ---- body
    B = [(0, -.70, .84, .30, .98, .9, 1.0), (0, .76, .98, .29)] + path((0, -.56, .95), (0, .62, .96), .395, .385, 12) + path((0, -.56, 1.10), (0, -.88, 1.50), .37, .285)
    b = flesh(B, tris=5000); tree = BVHTree.FromBMesh(b); cN, cA = V((0, -.775, 1.30)), V((0, -.60, .80)).normalized()     # the collar's plane
    u1 = V((1, 0, 0)); u2 = cA.cross(u1); ringp = []
    for i in range(64):
        a = i / 64 * math.tau; d = u1 * math.cos(a) + u2 * math.sin(a); h = tree.ray_cast(cN + d * 1.2, -d); r = (h[0] - cN).length if h[0] else .32; ringp.append((d, r))
    R = np.array([r for _, r in ringp]); R = np.array([R[np.arange(i - 5, i + 6) % 64].mean() for i in range(64)]) + .050; ring = [cN + d * r for (d, _), r in zip(ringp, R)]
    def cb(p, n=None):
        under = min(1, max(0, (.86 - p.z) / .3)); chest = min(1, max(0, (-.55 - p.y) / .25)) * min(1, max(0, (1.28 - p.z) / .3)); back = min(1, max(0, (p.z - 1.08) / .22)); return mix(mix(CREAM, PALE, max(under, .75 * chest)), GOLD, back * .85)
    skin("body", b, lambda p, n: cb(p) * .80)
    def fb(p, n): neck = min(1, max(0, (-.42 - p.y) / .25)); return V((0, 1, -.42)).lerp(V((p.x * .4, .25, -1)), neck)
    def lb(p, n):
        chest = min(1, max(0, (-.5 - p.y) / .2)); belly = min(1, max(0, (.78 - p.z) / .15)); rump = min(1, max(0, (p.y - .55) / .3)); up = (p - cN).dot(cA); k = min(1, .22 + max(0, up - .05) / .22) if up > 0 else 1; return (.13 + .06 * chest + .05 * belly + .05 * rump) * k, .0092 + .002 * chest, .17 + .09 * chest + .06 * rump, cb(p)
    fur("body", b, fb, lb, lambda p: .0178, (lambda p: -.040 < (p - cN).dot(cA) < .052) if COLLAR is not None else (lambda p: False))
    if "body" in EXTRA: EXTRA["body"](b)
    # ---- collar: strap, stitches, buckle, ring, tag with his name
    if COLLAR is not None: collar(ring, ringp, R, cN, cA)
    legs_on()
def collar(ring, ringp, R, cN, cA):
    RED = COLLAR; tube("body", ring, 0, lambda p, n: RED * (.8 + .25 * max(0, n.z)), True, 10, (.052, .017))
    for i in range(0, 64, 2):
        for s in (-1, 1): d = ringp[i][0]; ball("body", ring[i] + d * .016 + cA * .038 * s, .0055, C(240, 150, 140), sub=1)
    d, r = ringp[6][0], R[6]; c0 = cN + d * (r + .022); t = cA.cross(d); tube("body", [c0 + t * a * .055 + cA * b_ * .066 for a, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .0105, C(206, 212, 220), True); tube("body", [c0 - cA * .05, c0 + cA * .05], .008, C(206, 212, 220))
    f = min(range(64), key=lambda i: ring[i].y); low = ring[f] + V((0, -.03, -.035)); JOINT["tag"] = tuple(low); tube("tag", [low + V((0, math.cos(a) * .02, -.028 + math.sin(a) * .036)) for a in [i / 14 * math.tau for i in range(14)]], .0085, C(214, 220, 228), True)
    q = low + V((0, -.028, -.175)); M = Matrix.Translation(q) @ Matrix.Rotation(math.radians(-10), 4, "X"); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=.115, radius2=.115, depth=.022); grab("tag", bm, C(200, 206, 216), M @ Matrix.Rotation(math.radians(90), 4, "X"))
    tube("tag", [M @ V((math.cos(a) * .112, -.010, math.sin(a) * .112)) for a in [i / 40 * math.tau for i in range(40)]], .010, C(232, 236, 242), True)
    cu = bpy.data.curves.new("t", "FONT"); cu.body = "BISCUIT"; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.size = .052; cu.extrude = .004; cu.space_character = 1.08; to = bpy.data.objects.new("t", cu); bpy.context.scene.collection.objects.link(to); bpy.context.view_layer.update()
    bm = bmesh.new(); bm.from_mesh(to.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()); bpy.data.objects.remove(to); grab("tag", bm, C(34, 34, 42), M @ Matrix.Translation((0, -.0135, 0)) @ Matrix.Rotation(math.radians(90), 4, "X"))
def legs_on():
    # ---- legs
    for sx, S in ((-1, "L"), (1, "R")):
        x = sx * .23; cl = lambda p, n=None: mix(CREAM, PALE, (.32 - p.z) / .3)
        for part, L, py in (("legF" + S, path((x, -.58, .88), (x, -.60, .56), .205, .15) + path((x, -.60, .52), (x, -.61, .15), .135, .10), -.66),
                            ("legB" + S, path((x * .96, .62, .92), (x * 1.04, .52, .56), .27, .175) + path((x * 1.04, .55, .50), (x, .80, .33), .145, .095) + path((x, .80, .30), (x, .76, .12), .092, .088), .69)):
            b = flesh(L + [(x, py + .02, .085, .115, 1.02, 1.15, .72)] + [(x + k * .058, py - .085 + .018 * abs(k), .058, .054, .95, 1.25, .95) for k in (-1.5, -.5, .5, 1.5)], .024, 6, 2400); skin(part, b, lambda p, n: cl(p) * .82); hind = "B" in part
            fur(part, b, lambda p, n: (0, .55 if hind and p.z > .4 else .22, -1), lambda p, n: (.055 + .10 * min(1, max(0, (p.z - .10) / .5)) + (.06 if n.y > .35 and p.z > .28 else 0), .0062 + .0030 * min(1, p.z / .5), .16 + (.12 if n.y > .35 and p.z > .28 else 0), cl(p)), lambda p: .0115 if p.z < .16 else .0170, lambda p: p.z < .028)
            for k in (-1.5, -.5, .5, 1.5): yy = py - .150 + .018 * abs(k); tube(part, [(x + k * .058, yy, .062), (x + k * .059, yy - .030, .050), (x + k * .060, yy - .050, .026)], lambda u: .0135 * (1 - .78 * u), C(52, 42, 38), seg=7)
    # ---- tail, a feathered plume
    TP = [(0, .86, 1.10), (0, 1.02, 1.24), (0, 1.20, 1.32), (0, 1.38, 1.30), (0, 1.52, 1.20), (0, 1.60, 1.06)]; b = flesh([(*V(TP[i]).lerp(V(TP[i + 1]), k / 4), .10 - .011 * (i + k / 4)) for i in range(5) for k in range(5)], .024, 5, 1500)
    def ft(p, n): i = min(range(5), key=lambda i: (V(TP[i]).lerp(V(TP[i + 1]), .5) - p).length); return (V(TP[i + 1]) - V(TP[i])) + V((0, .02, -.10))
    ct = lambda p, n=None: mix(mix(GOLD, CREAM, (p.y - .9) / .3), PALE, (p.y - 1.35) / .25); skin("tail", b, lambda p, n: ct(p) * .8); fur("tail", b, ft, lambda p, n: (.17 + (.11 if n.z < 0 else 0), .0092, .20 + (.16 if n.z < -.1 else 0), ct(p)), lambda p: .0165)
    # ---- head
    H = [(0, -.98, 1.745, .285, 1.04, 1, 1), (0, -.93, 1.60, .235), (-.13, -1.13, 1.615, .155), (.13, -1.13, 1.615, .155), (0, -1.14, 1.80, .19, 1.15, .8, .85)] + path((0, -1.22, 1.655), (0, -1.42, 1.62), .150, .118) + [(-.052, -1.435, 1.575, .078), (.052, -1.435, 1.575, .078), (0, -1.45, 1.645, .07)]
    b = flesh(H, .022, 7, 5000); tree = BVHTree.FromBMesh(b)
    EYE = {s: tree.ray_cast(V((s * .128, -2, 1.757)), V((0, 1, 0)))[0] for s in (-1, 1)}
    def ch(p, n=None):
        muz = min(1, max(0, (-1.20 - p.y) / .14)); c = mix(GOLD, CREAM, .35 + .5 * N3(p, 3, 8)); blaze = max(0, 1 - abs(p.x) / .055) * min(1, max(0, (-1.02 - p.y) / .1)); c = mix(c, PALE, .55 * muz + .5 * blaze); c = mix(c, RUST, .45 * min(1, max(0, (abs(p.x) - .17) / .12)))
        for s in (-1, 1): e = (p - EYE[s]).length; c = mix(c, RUST * .8, .7 * max(0, 1 - e / .095)); c = mix(c, PALE, .6 * max(0, 1 - (p - EYE[s] - V((-s * .02, .01, .098))).length / .045))
        return c
    skin("head", b, lambda p, n: ch(p) * .86)
    def fh(p, n):
        d = V((p.x * 1.6, .9, .35 + .9 * (p.z - 1.68)));  return d.lerp(V((p.x, .5, -1)), min(1, max(0, (1.62 - p.z) / .12)))
    def lh(p, n): m = min(1, max(0, (p.y + 1.24) / .30)); ck = min(1, max(0, (1.62 - p.z) / .15)) * m; return .030 + .058 * m + .075 * ck, .0042 + .0040 * m, .10 + .10 * m + .08 * ck, ch(p)
    NOSE = V((0, -1.525, 1.672))
    fur("head", b, fh, lh, lambda p: .0080 + .0065 * min(1, max(0, (p.y + 1.26) / .25)), lambda p: min((p - EYE[s]).length for s in (-1, 1)) < .050 or (p - NOSE).length < .070 or (p.z < 1.515 and p.y < -1.24))
    if "head" in EXTRA: EXTRA["head"](b, EYE, ch, NOSE)
    for s in (-1, 1):       # eyes: wet dark brown ball, dark lids, two lights
        e = EYE[s] + V((0, .024, 0)); out = V((s * .32, -1, .04)).normalized()
        def ce(p, n, e=e, out=out): a = n.dot(out); return C(8, 6, 8) if a > .90 else mix(C(40, 20, 10), C(112, 62, 26), (.90 - a) / .16) if a > .72 else C(26, 16, 14)
        ball("head", e, .050, ce, sub=4); side = out.cross(V((0, 0, 1))).normalized(); up = side.cross(out)
        tube("head", [e + out * (.026 - .012 * abs(math.cos(a))) + side * math.cos(a) * .056 + up * math.sin(a) * .044 for a in [i / 24 * math.tau for i in range(24)]], .0072, C(38, 24, 22), True, 7)
        ball("head", e + out * .044 + up * .018 - V((1, 0, 0)) * .012, .0115, C(255, 255, 255), sub=2); ball("head", e + out * .046 - up * .016 + V((1, 0, 0)) * .012, .0055, C(236, 240, 250), sub=2)
    def cn(p, n): return C(6, 5, 7) if min((p - NOSE - V((s * .034, -.040, -.004))).length for s in (-1, 1)) < .0195 else C(34, 29, 32) * (1 + .5 * max(0, n.z))
    ball("head", NOSE, .066, cn, (1.12, .80, .84), 5); ball("head", NOSE + V((0, -.004, -.034)), .034, C(30, 25, 28), (.9, .8, 1.1), 3); ball("head", NOSE + V((-.018, -.046, .030)), .009, C(170, 172, 182), (1.6, .5, .7), 2)
    def onto(p): h = tree.find_nearest(V(p)); return h[0] + h[1] * .004
    LIP = C(48, 26, 26); tube("head", [onto((0, -1.56, z)) for z in (1.63, 1.605, 1.58, 1.555)], .0065, LIP, seg=6)
    for s in (-1, 1):
        tube("head", [onto(q) for q in ((0, -1.56, 1.555), (s * .035, -1.55, 1.528), (s * .075, -1.51, 1.520), (s * .110, -1.44, 1.524), (s * .135, -1.36, 1.535))], .0085, LIP, seg=6)
        for k in range(9): p = onto((s * (.065 + .022 * (k % 3)), -1.47 + .035 * (k // 3), 1.585)); ball("head", p, .0050, C(120, 84, 58), sub=1)
    # ---- jaw with the tongue out
    b = flesh([(0, -1.24, 1.505, .095, 1.15, 1.2, .5), (0, -1.34, 1.488, .085, 1.1, 1.2, .45), (0, -1.43, 1.480, .070, 1, 1, .5)], .018, 4, 1200); skin("jaw", b, lambda p, n: mix(C(110, 44, 48), PALE * .8, (1.50 - p.z) / .02 if n.z < .4 else 0))
    fur("jaw", b, lambda p, n: (p.x, .8, -.5), lambda p, n: (.050, .0052, .14, mix(PALE, CREAM, .3)), lambda p: .0100, lambda p: p.z > 1.502)
    ball("jaw", V((0, -1.41, 1.520)), .060, lambda p, n: mix(C(236, 128, 138), C(206, 88, 104), max(0, 1 - abs(p.x) / .010)), (.92, 1.75, .28), 4, Matrix.Rotation(math.radians(14), 4, "X"))
    for s in (-1, 1): tube("jaw", [(s * .055, -1.465, 1.505), (s * .056, -1.470, 1.535)], lambda u: .010 * (1 - .8 * u), C(252, 248, 236), seg=6)
    # ---- ears: folded flaps, rust, long wavy hair
    for s, part in ((-1, "earL"), (1, "earR")):
        E = [(s * .225, -.985, 1.925, .080, .7, 1.1, .7), (s * .292, -.995, 1.880, .100, .45, 1.2, .9), (s * .350, -1.005, 1.79, .125, .32, 1.12, 1), (s * .358, -1.010, 1.67, .135, .27, 1.05, 1), (s * .350, -1.015, 1.555, .112, .27, .95, 1), (s * .340, -1.02, 1.475, .070, .3, .9, 1)]
        b = flesh(E, .020, 6, 1600); ce_ = lambda p, n=None: mix(mix(RUST, GOLD, .35 + .7 * N3(p, 4, 5)), RUST * .85, (1.62 - p.z) / .2); skin(part, b, lambda p, n: ce_(p) * .8)
        fur(part, b, lambda p, n: (0, .22 * math.sin(p.z * 14), -1), lambda p, n: (.105 + .08 * min(1, max(0, (1.75 - p.z) / .25)), .0082, .13, ce_(p)), lambda p: .0140)

def puppy():
    """a puppy's head: shorter muzzle, bigger skull, sitting lower on the neck"""
    c = np.array((0, -.86, 1.46), "f4"); shift = np.array((0, .035, -.075), "f4"); k = 1.17
    def f(v): v = v.copy(); m = v[:, 1] < -1.20; v[m, 1] = -1.20 + (v[m, 1] + 1.20) * .70; return (v - c) * k + c + shift
    for q in ("head", "jaw", "earL", "earR"): OUT[q] = [(f(v), n, col, t) for v, n, col, t in OUT[q]]
    for q in ("jaw", "earL", "earR"): JOINT[q] = tuple(float(x) for x in f(np.array([JOINT[q]], "f4"))[0])

def cut(part, new, at, below, over):
    """gives part a second joint: everything below(p) < 0 moves to the new part. A lock of fur goes whole, by its root; skin is shared over a band so no gap opens when it bends"""
    JOINT[new] = at; keep, move = [], []
    for v, n, c, f in OUT[part]:
        lab = np.arange(len(v))
        for _ in range(60):
            m = lab[f].min(1); old = lab.copy(); np.minimum.at(lab, f.ravel(), np.repeat(m, 3)); lab = lab[lab]
            if (old == lab).all(): break
        size = np.bincount(lab, minlength=len(v)); h = below(v); big = size[lab] > 400; root = h[lab]; tri = f[:, 0]
        lo = np.where(big[tri], h[f].min(1) < over, root[tri] < 0); hi = np.where(big[tri], h[f].max(1) > -over, root[tri] >= 0)
        for sel, L in ((hi, keep), (lo, move)):
            if sel.any(): u, inv = np.unique(f[sel], return_inverse=True); L.append((v[u], n[u], c[u], inv.reshape(-1, 3).astype("i4")))
    OUT[part], OUT[new] = keep, move
def joints():
    for S, x in (("L", -.23), ("R", .23)): cut("legF" + S, "pawF" + S, (x, -.605, .42), lambda v: v[:, 2] - .42, .05); cut("legB" + S, "pawB" + S, (x, .80, .33), lambda v: v[:, 2] - .33, .05)
    cut("body", "hips", (0, .02, .98), lambda v: .02 - v[:, 1], .10); cut("tail", "tip", (0, 1.30, 1.31), lambda v: 1.30 - v[:, 1], .05)

def save(out):
    out.mkdir(parents=True, exist_ok=True); D = {}; sc = bpy.context.scene; tot = 0; y = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1)
    mt = bpy.data.materials.new("v"); mt.use_nodes = True; bs = mt.node_tree.nodes["Principled BSDF"]; at = mt.node_tree.nodes.new("ShaderNodeAttribute"); at.attribute_name = "Col"; mt.node_tree.links.new(at.outputs[0], bs.inputs["Base Color"]); bs.inputs["Roughness"].default_value = .55
    for part, L in OUT.items():
        groups, cur, k = [], [], 0
        for g in L:
            if k + len(g[3]) > 19500: groups.append(cur); cur, k = [], 0
            cur.append(g); k += len(g[3])
        groups.append(cur)
        for i, G in enumerate(groups):
            o = np.cumsum([0] + [len(g[0]) for g in G]); v, n, c = (np.concatenate([g[j] for g in G]) for j in range(3)); f = np.concatenate([g[3] + o[j] for j, g in enumerate(G)]); assert len(f) <= 20000 and len(v) < 60000, (part, len(f), len(v)); tot += len(f); m = f"{part}_{i}"
            D[m + "_v"], D[m + "_n"], D[m + "_c"], D[m + "_f"] = y(v), y(n), (c * 255).round().astype("u1"), f.astype("u2")
            me = bpy.data.meshes.new(m); me.from_pydata(v.tolist(), [], f.tolist()); a = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.concatenate([c ** 2.2, np.ones((len(c), 1))], 1).astype("f4").ravel()); me.shade_smooth(); me.normals_split_custom_set_from_vertices(n.tolist()); me.materials.append(mt); sc.collection.objects.link(bpy.data.objects.new(m, me))
    np.savez_compressed(out / f"{NAME}_vc.npz", **D); json.dump({k: [p[0], p[2], -p[1]] for k, p in JOINT.items()}, open(out / "joints.json", "w")); print("[biscuit]", tot, "tris", len(D) // 4, "meshes", flush=True)
    bm = bmesh.new(); bmesh.ops.create_grid(bm, size=8); me = bpy.data.meshes.new("g"); bm.to_mesh(me); g = bpy.data.objects.new("g", me); gm = bpy.data.materials.new("g"); gm.use_nodes = True; gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.12, .16, .08, 1); me.materials.append(gm); sc.collection.objects.link(g)
    for e, r in ((3.0, (48, 0, 35)), (1.0, (60, 0, -70))): l = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); l.data.energy = e; l.rotation_euler = [math.radians(q) for q in r]; sc.collection.objects.link(l)
    sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (.35, .36, .38, 1); sc.view_settings.view_transform = "Standard"; sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = sc.render.resolution_y = 760
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
    for i, (p, l, mm) in enumerate((((4.6, -2.6, 1.7), (0, 0, .95), 58), ((.9, -4.2, 1.9), (0, -1.05, 1.62), 105), ((-5.2, .1, 1.2), (0, 0, .98), 62))): cam.location = p; cam.rotation_euler = (V(l) - V(p)).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = mm; sc.render.filepath = str(out / f"preview_{i}.png"); bpy.ops.render.render(write_still=True)

if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); build(); puppy(); joints(); save(Path(sys.argv[sys.argv.index("--") + 1]).resolve() / NAME)
