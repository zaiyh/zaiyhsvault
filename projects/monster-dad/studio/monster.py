"""The real monster, whole body, cut for Roblox. Same forms and skin as beast.py (the approved look), in moving pieces.
  sculpt some pieces:  blender -b -P monster.py -- sculpt <piece> [piece ...]     (several at once in separate Blenders)
  put together:        blender -b -P monster.py -- join                          -> out/monster-dad/look/monster.blend + pictures
Front -Y, z up, feet at z -14.2. Pivots and parents: monster_rig.json (Studio reads the same file)."""
import bpy, sys, math, time, random, json
import numpy as np
from pathlib import Path
from mathutils import Vector, Matrix
V = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(V / "scripts/blender/props")); import sculpt as S
A = sys.argv[sys.argv.index("--") + 1:]; OUT = V / "out/monster-dad/look"; TMP = V / "out/monster-dad/mesh"; T0 = time.time()
C = lambda *c: (np.array(c, float) / 255) ** 2.2
mix = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[:, None]
FINGERS = [("f1", (4.2, -.72, -10.35), (4.32, -.98, -11.45), (4.12, -1.0, -12.4)), ("f2", (4.25, .0, -10.45), (4.42, .0, -11.65), (4.2, .0, -12.65)), ("f3", (4.2, .7, -10.35), (4.32, .95, -11.4), (4.12, 1.0, -12.3)), ("th", (4.0, -.85, -9.5), (3.72, -1.6, -10.2), (3.42, -1.75, -11.0))]
RIG = {"torso": [None, (0, 1.1, -8.2)], "head": ["torso", (0, 1.0, -.9)], "jaw": ["head", (0, .15, -.5)], "brow": ["head", (.55, -.9, .8)], "uarm": ["torso", (3.0, 1.1, -2.5)], "farm": ["uarm", (3.75, 1.45, -5.9)], "hand": ["farm", (4.1, .15, -8.9)], "thigh": ["torso", (1.3, 1.1, -8.3)], "shin": ["thigh", (1.7, .35, -10.9)], "foot": ["shin", (1.75, 1.15, -13.2)]}
for n, a, b, c in FINGERS: RIG[n + "a"] = ["hand", a]; RIG[n + "b"] = [n + "a", b]
SIDED = [k for k in RIG if k not in ("torso", "head", "jaw")]
F = lambda lo, hi, r: S.Field(lo, hi, r)
def p_torso():
    f = F((-4.2, -1.6, -13.4), (4.2, 6.6, .6), .04)
    f.ell((0, 1.9, -3.2), (2.5, 1.5, 2.2), .4); f.ell((0, .9, -4.6), (2.2, 1.4, 1.6), .5); f.ell((1.75, 1.5, -1.95), (1.6, 1.15, 1.0), .45); f.ell((1.1, .05, -3.7), (1.25, .8, 1.05), .22); f.cap((0, .9, -.4), (0, 1.5, -2.4), 1.05, 1.5, .4)
    f.ell((0, 1.1, -6.6), (1.75, 1.25, 1.7), .5); f.ell((0, 1.15, -8.3), (1.75, 1.2, 1.15), .4); f.ell((1.95, 1.7, -4.4), (.8, 1.1, 1.9), .35)
    for a, b in (((.75, .1, -.8), (.3, -.35, -2.9)), ((1.05, .6, -.7), (1.5, .2, -2.7)), ((.35, -.2, -1.5), (.15, -.4, -2.9))): f.cap(a, b, .2, .26, .14)
    for a, b, r0, r1 in (((.25, -.35, -2.75), (2.3, .5, -2.05), .14, .17), ((.15, -.62, -3.3), (2.5, .3, -3.0), .34, .3), ((.2, -.72, -3.9), (2.45, .3, -3.45), .36, .26), ((.35, -.6, -4.4), (2.1, .3, -3.85), .3, .2)): f.cap(a, b, r0, r1, .07)
    for i in range(4): f.ell((.42, -.12 - .1 * math.sin(i), -5.25 - i * .72), (.52, .26, .4), .17)                      # belly muscles
    for i in range(4): f.path([(1.15, .0, -5.0 - i * .5), (1.65, .5, -4.75 - i * .52), (1.95, 1.3, -4.6 - i * .52)], [.12, .15, .1], .07)   # ribs
    f.ell((0, 2.0, -8.5), (1.35, .85, 1.1), .4); f.path([(0, 1.9, -8.3), (0, 2.9, -9.7), (0, 3.9, -11.3), (0, 4.9, -12.4), (0, 5.9, -12.8)], [1.0, .8, .58, .36, .1], .25)      # tail
    f.path([(.3, -.1, -8.3), (1.0, .2, -7.6), (1.75, .9, -7.2)], [.18, .2, .16], .1); f.cap((0, -.75, -2.95), (0, -.95, -5.0), .12, .1, .16, cut=True); f.cap((0, 3.35, -1.5), (0, 2.5, -8), .16, .14, .3, cut=True)
    return f
def p_uarm():
    f = F((1.5, -.8, -7.2), (5.7, 3.3, -1.0), .036); f.ell((3.1, 1.1, -2.75), (1.05, 1.1, 1.15), .3); f.cap((3.15, 1.05, -2.9), (3.72, 1.4, -5.8), 1.02, .8, .3)
    for a, b, r0, r1 in (((2.7, .2, -2.3), (3.45, .55, -4.2), .5, .3), ((3.6, .45, -1.95), (4.05, .7, -4.2), .52, .3), ((3.3, 1.8, -2.0), (3.95, 2.0, -4.2), .52, .32), ((3.25, .2, -3.7), (3.5, .55, -5.3), .55, .34), ((3.35, 2.1, -4.0), (3.75, 2.1, -5.6), .56, .36)): f.cap(a, b, r0, r1, .07)
    f.ell((3.8, 1.75, -5.95), (.5, .45, .5), .15); return f
def p_farm():
    f = F((2.4, -1.2, -9.8), (5.9, 3.0, -4.7), .036); f.ell((3.76, 1.42, -5.95), (.78, .78, .72), .2); f.cap((3.8, 1.3, -6.3), (4.1, .2, -8.9), .86, .52, .25); f.ell((3.5, .65, -6.85), (.62, .62, 1.1), .12); f.ell((4.45, 1.2, -6.95), (.58, .68, 1.15), .12)
    for a, b in (((3.55, .45, -6.6), (3.95, -.2, -8.8)), ((3.95, .6, -6.7), (4.15, -.25, -8.7)), ((4.35, .95, -6.9), (4.45, .25, -8.8))): f.cap(a, b, .2, .12, .07)
    f.ell((4.1, .15, -8.95), (.5, .56, .42), .15); return f
def p_hand():
    f = F((2.9, -1.8, -11.2), (5.3, 1.7, -8.3), .03); f.ell((4.15, .1, -9.0), (.44, .56, .5), .2); f.ell((4.18, .0, -9.75), (.42, .95, .75), .2)
    for n, a, b, c in FINGERS: f.cap((4.15, a[1] * .45, -9.1), a, .22, .3, .12); f.ell(a, (.33, .34, .34), .08)
    f.ell((3.8, .1, -9.9), (.28, .6, .5), .15, cut=True, mirror=False); return f
def p_finger(n, k):
    _, a, b, c = next(x for x in FINGERS if x[0] == n); p, q = (a, b) if k == "a" else (b, c); p, q = np.array(p), np.array(q); r = .3 if k == "a" else .27
    lo, hi = np.minimum(p, q) - .7, np.maximum(p, q) + .7; f = F(lo, hi, .024); m = p + (q - p) * .5; f.cap(p, q, r, r * .8, .1, mirror=False); f.ell(p, (r * 1.12,) * 3, .08, mirror=False); f.ell(m + (-.1, 0, 0), (r * .8, r * .85, r * 1.2), .1, mirror=False)
    return f
def p_thigh():
    f = F((-.4, -1.3, -12.0), (3.5, 3.2, -7.0), .036); f.ell((1.3, 1.15, -8.5), (1.05, 1.15, 1.1), .3); f.cap((1.35, 1.1, -8.6), (1.7, .4, -10.8), .98, .66, .3); f.ell((1.45, .2, -9.5), (.75, .65, 1.15), .12); f.ell((2.1, .7, -9.4), (.5, .7, 1.2), .12); f.ell((1.55, 1.6, -9.6), (.65, .65, 1.1), .15); f.ell((1.7, -.05, -10.85), (.46, .4, .45), .12); return f
def p_shin():
    f = F((.3, -1.0, -14.0), (3.1, 2.8, -10.0), .034); f.ell((1.7, .38, -10.95), (.68, .66, .6), .2); f.cap((1.7, .5, -11.1), (1.75, 1.1, -13.2), .64, .44, .25); f.ell((1.7, 1.15, -11.7), (.6, .55, .85), .12); f.cap((1.7, -.1, -11.1), (1.75, .7, -13.1), .24, .16, .08); f.ell((1.75, 1.1, -13.25), (.5, .52, .4), .12); return f
def p_foot():
    f = F((.1, -2.4, -14.6), (3.4, 2.4, -12.4), .032); f.ell((1.75, 1.15, -13.25), (.5, .55, .5), .2); f.ell((1.75, 1.35, -13.75), (.55, .6, .45), .15); f.ell((1.75, .2, -13.7), (.78, 1.15, .48), .25)
    for i in (-1, 0, 1): f.path([(1.75 + i * .4, .1, -13.55), (1.75 + i * .55, -.75, -13.6), (1.75 + i * .62, -1.35, -13.9)], [.28, .34, .27], .09)
    f.ell((1.75, .0, -14.9), (2.5, 3.5, .7), .06, cut=True, mirror=False); return f
def p_head():
    f = F((-2.6, -2.7, -1.9), (2.6, 2.6, 2.1), .026); f.ell((0, .45, .62), (1.12, 1.35, .98), .25); f.ell((0, -.35, .75), (.85, .75, .6), .25); f.cap((0, .6, .1), (0, 1.0, -1.0), .95, .98, .3); f.path([(0, -1.02, .56), (.42, -1.02, .5), (.85, -.75, .72)], [.2, .2, .2], .1)
    f.cap((0, -.9, .55), (0, -1.85, .12), .3, .27, .15); f.ell((0, -1.2, -.05), (.78, .85, .42), .2); f.ell((0, -2.0, .1), (.36, .25, .22), .1); f.ell((.27, -1.95, .06), (.2, .2, .17), .08)
    f.path([(.55, -1.35, .02), (1.0, -.85, .1), (1.28, -.1, .22), (1.15, .45, .3)], [.17, .24, .23, .15], .13); f.path([(0, -2.0, -.24), (.38, -1.88, -.2), (.72, -1.5, -.24), (.98, -.95, -.3), (1.08, -.4, -.42)], [.15, .19, .18, .16, .16], .1); f.ell((1.1, .1, -.35), (.36, .55, .7), .2)
    f.ell((0, -1.15, -.83), (.8, 1.2, .43), .12, cut=True); f.ell((0, -1.95, -.86), (.48, .5, .36), .1, cut=True); f.ell((.55, -1.3, .3), (.3, .32, .19), .1, cut=True); f.ell((.2, -2.2, .03), (.1, .16, .085), .05, cut=True); f.cap((.62, -1.75, .18), (.95, -1.15, -.08), .05, .04, .08, cut=True); f.ell((1.02, .0, .72), (.18, .4, .26), .2, cut=True)
    f.path([(.55, -.05, 1.3), (.72, .45, 1.22), (.95, .3, 1.15), (.9, -.1, 1.2)], [.2, .2, .2, .2], .15); f.path([(.28, -1.42, .2), (.52, -1.43, .1), (.82, -1.2, .24)], [.055, .06, .05], .05)
    f.path([(1.1, .45, .55), (1.65, .7, .8), (2.25, 1.0, .72)], [.26, .2, .05], .12); f.cap((1.25, .32, .6), (1.9, .68, .74), .12, .05, .08, cut=True); return f
def p_brow():
    f = F((-.1, -1.9, .0), (1.7, .4, 1.8), .024); f.path([(.06, -1.16, .6), (.42, -1.2, .62), (.85, -.92, .86), (1.2, -.38, 1.02)], [.22, .27, .27, .15], .1, mirror=False); f.path([(.27, -1.38, .27), (.5, -1.45, .41), (.8, -1.22, .46)], [.07, .085, .07], .12, mirror=False); f.path([(.27, -1.3, .4), (.5, -1.34, .5), (.8, -1.1, .58)], [.12, .14, .12], .1, mirror=False); return f
def p_jaw():
    f = F((-1.9, -2.5, -2.3), (1.9, .9, .3), .026); f.path([(0, -1.72, -1.52), (.45, -1.6, -1.48), (.85, -1.05, -1.3), (1.08, -.35, -.95), (1.12, .15, -.55)], [.27, .28, .25, .24, .3], .12); f.ell((0, -.75, -1.55), (.85, 1.0, .3), .2); f.ell((0, -1.75, -1.72), (.42, .3, .3), .15); f.ell((.3, -1.86, -1.8), (.17, .17, .22), .1)
    f.path([(1.15, -.3, -1.05), (1.5, .1, -1.2)], [.16, .04], .08); f.path([(.85, -.95, -1.45), (1.1, -.85, -1.85)], [.15, .04], .08); f.ell((0, .1, -1.35), (.8, .7, .5), .25); f.ell((0, -1.05, -1.0), (.72, 1.0, .32), .1, cut=True); return f
MAKE = {"torso": (p_torso, 52000), "head": (p_head, 46000), "jaw": (p_jaw, 17000), "brow": (p_brow, 6000), "uarm": (p_uarm, 14000), "farm": (p_farm, 11000), "hand": (p_hand, 9000), "thigh": (p_thigh, 14000), "shin": (p_shin, 10000), "foot": (p_foot, 10000)}
for n, *_ in FINGERS:
    for k in "ab": MAKE[n + k] = ((lambda n=n, k=k: p_finger(n, k)), 2600)
def skin(v, q):                                                               # the approved hide: wrinkles, pebbles, veins, bruised colour. n points out; the approved sculpt pushed the other way, so -d
    v = S.smooth(q, v, 2).astype(np.float32); n = S.normals(v, q); X = np.abs(v[:, 0]); y, z = v[:, 1], v[:, 2]; g = lambda c, r: np.exp(-(((np.stack([X, y, z], 1) - c) / r) ** 2).sum(1))
    muz = g((.4, -1.7, .1), (.75, .75, .5)); browm = g((.5, -1.1, .85), (.9, .5, .35)); neck = np.clip((-.9 - z) / .8, 0, 1) * (1 - np.clip(-y / .5, 0, 1) * (z > -2.4)); wp = v + .12 * np.stack([S.noise(v, 1.7, s) for s in (11, 12, 13)], 1); d = .045 * S.fbm(v, 1.3, 4, 1)
    sn = np.sin((z + X * .75 - y * .28) * 26 + 3 * S.noise(v, 2.2, 5)); d += muz * .035 * sn * np.abs(sn) ** .3; d += browm * .028 * np.sin((z - X * .35) * 30 + 2.5 * S.noise(v, 2.5, 6))
    d += np.exp(-((z + 1.75) / .75) ** 2) * np.clip((.9 - y) / .8, 0, 1) * np.exp(-(X / 1.1) ** 2) * .03 * np.sin((z + .35 * X + .25 * S.noise(v, .9, 7)) * 15)
    F1, F2 = S.cells(wp, 5.2, 3); crease = np.clip((F2 - F1) / .3, 0, 1); d += .05 * np.clip(.35 + .65 * np.clip(z * .4 + y * .6, 0, 1) - .1 * neck, .12, 1) * (crease - .6); f1, f2 = S.cells(wp, 15, 8); d += .015 * (np.clip((f2 - f1) / .35, 0, 1) - .6) + .012 * S.fbm(v, 9, 3, 61)
    vein = np.clip((S.ridged(wp, 2.1, 3, 21) - 1.28) / .3, 0, 1); d += .02 * vein * np.clip(1.3 * neck + g((1.1, .1, 0), (.5, .8, .9)), 0, 1.3); d += .008 * np.sin((z * 1.3 + X * .5) * 34 + 4 * S.noise(v, 1.6, 71)) * np.clip((-2.6 - z) / .6, 0, 1)
    cav = np.clip((d - S.smooth(q, d, 12)) / .02, -1, 1); m1 = S.fbm(v, .8, 4, 31) * .5 + .5; m2 = S.fbm(v, 3.1, 3, 41) * .5 + .5; col = mix(C(58, 30, 84), C(92, 46, 116), m1); col = mix(col, C(34, 22, 52), (m2 - .5) * 1.6)
    pale = np.clip(muz * .75 + g((0, -.6, -2.9), (.8, 1.0, 1.5)) * .55 + g((0, -.4, -6.2), (.9, .9, 1.9)) * .5 + g((3.75, 0, -9.9), (.3, 1.0, .9)) * .7, 0, .8); col = mix(col, C(150, 98, 128), pale * (.6 + .6 * m2)); col = mix(col, C(132, 52, 82), g((.5, -1.5, -.25), (.75, .6, .16)) * .7)
    col = mix(col, C(74, 26, 54), g((.55, -1.35, .3), (.36, .3, .26)) * .85); col = mix(col, C(92, 18, 34), g((0, -1.0, -.85), (.75, 1.1, .4)) * 1.6); col = mix(col, col * .22, np.clip(-cav, 0, 1)); col = mix(col, col * 1.55 + .012, np.clip(cav, 0, 1) * .8); col = mix(col, C(188, 120, 146), vein * .16)
    return (v - n * d[:, None]).astype(np.float32), col
def material(name, rough, emit=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = rough; a = nt.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Col"; nt.links.new(a.outputs[0], b.inputs["Base Color"])
    if emit: nt.links.new(a.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return m
def mesh(name, v, q, col, mat=None):
    me = bpy.data.meshes.new(name); q = np.asarray(q); m = q.shape[1]; me.vertices.add(len(v)); me.vertices.foreach_set("co", np.asarray(v, np.float32).ravel()); me.loops.add(q.size); me.loops.foreach_set("vertex_index", q.ravel().astype(np.int32)); me.polygons.add(len(q)); me.polygons.foreach_set("loop_start", np.arange(0, q.size, m, dtype=np.int32))
    me.update(calc_edges=True); me.polygons.foreach_set("use_smooth", np.ones(len(q), bool)); me.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[col, np.ones(len(v))].astype(np.float32).ravel()); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if mat: me.materials.append(mat)
    return o
if A[0] == "sculpt":
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for name in A[1:]:
        fn, budget = MAKE[name]; v, q = fn().mesh(); v, col = skin(v, q); o = mesh(name, v, q, col); m = o.modifiers.new("d", "DECIMATE"); m.ratio = min(1, budget / (2 * len(q))); m.use_collapse_triangulate = True
        me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles(); n = len(me.vertices); co = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", co); c = np.empty(n * 4, np.float32); me.color_attributes["Col"].data.foreach_get("color", c); t = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("vertices", t)
        np.savez(TMP / f"m_{name}.npz", v=co.reshape(-1, 3), t=t.reshape(-1, 3), c=c.reshape(-1, 4)[:, :3]); print("[monster]", name, len(v), "->", len(t) // 3, "tris", f"{time.time() - T0:.0f}s", flush=True)
    sys.exit()
# ---------------------------------------------------------------- join
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; random.seed(5); hide, bone, tooth, tong, eyeM = material("hide", .62), material("bone", .6), material("tooth", .3), material("tongue", .25), material("eye", .1, 1.4); PARTS = {}
def add(part, v, q, col, mat): PARTS.setdefault(part, []).append(mesh(part, v, q, col, mat))
for name in MAKE:
    z = np.load(TMP / f"m_{name}.npz")
    if name in SIDED: add(name + "L", z["v"], z["t"], z["c"], hide); add(name + "R", z["v"] * (-1, 1, 1), z["t"][:, ::-1], z["c"], hide)
    else: add(name, z["v"], z["t"], z["c"], hide)
def tube(part, pts, rs, mat, base, tip, seg=12, steps=12, ring=0, flat=1.0):
    P, R = np.array(pts, float), np.array(rs, float); k = np.linspace(0, len(P) - 1, steps)
    def cr(t, a): i = min(int(t), len(a) - 2); u = t - i; p = [a[max(i - 1, 0)], a[i], a[i + 1], a[min(i + 2, len(a) - 1)]]; return .5 * (2 * p[1] + (p[2] - p[0]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u * u + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * u ** 3)
    c = np.array([cr(t, P) for t in k]); r = np.array([cr(t, R) for t in k]).clip(.004); tan = np.gradient(c, axis=0); tan /= np.linalg.norm(tan, axis=1, keepdims=True); vs, cs = [], []; N = steps / 4 if ring else 0
    for i in range(steps):
        a = np.cross(tan[i], (.31, .87, .2)); a /= np.linalg.norm(a); b = np.cross(tan[i], a); s = i / (steps - 1); wv = math.sin(2 * math.pi * i / 4); w = 1 + ring * wv * (1 - s) ** .7
        for j in range(seg): th = 2 * math.pi * j / seg; vs.append(c[i] + (a * math.cos(th) + b * math.sin(th) * flat) * r[i] * w); t = s ** 1.3; cs.append((np.array(base) * (1 - t) + np.array(tip) * t) * (.88 + random.random() * .12) * (1 - .5 * (ring > 0) * (wv < -.5) * (1 - .6 * s)))
    vs = np.array(vs); Q = np.array([(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(steps - 1) for j in range(seg)]); e = vs[Q]; ctr = c[Q[:, 0] // seg]; nn = np.cross(e[:, 2] - e[:, 0], e[:, 3] - e[:, 1])
    add(part, vs, Q if ((e.mean(1) - ctr) * nn).sum() > 0 else Q[:, ::-1], np.array(cs), mat)
TB, TT, HB, HT = C(120, 84, 42), C(226, 208, 168), C(44, 32, 34), C(150, 126, 98)
def lerp(p, t): t *= len(p) - 1; i = min(int(t), len(p) - 2); return np.array(p[i]) * (1 - t + i) + np.array(p[i + 1]) * (t - i)
UP = [(.1, -1.98, -.36), (.38, -1.88, -.34), (.68, -1.5, -.37), (.9, -1.0, -.42), (.98, -.5, -.5)]; LO = [(.1, -1.78, -1.33), (.4, -1.64, -1.3), (.74, -1.1, -1.14), (.92, -.62, -.96)]; U = random.uniform
for s in (-1, 1):
    L_ = "L" if s > 0 else "R"
    for i in range(11): t = (i + U(-.18, .18) + .3) / 11; p = lerp(UP, min(t, 1)); L = (.62 if i == 3 else .4 if i in (1, 5) else U(.16, .3)) * (1.1 - .3 * t); w = .105 if i == 3 else .062 + L * .06; tube("head", [(s * p[0], p[1] + .03, p[2] + .14), (s * (p[0] + .02), p[1] - .05, p[2] - L * .5), (s * (p[0] - .03 + U(-.03, .03)), p[1] + .04, p[2] - L)], [w, w * .78, .008], tooth, TB, TT, 9, 8)
    for i in range(9): t = (i + U(-.18, .18) + .3) / 9; p = lerp(LO, min(t, 1)); L = (.66 if i == 2 else .36 if i in (0, 5) else U(.15, .28)) * (1.1 - .3 * t); w = .115 if i == 2 else .06 + L * .06; tube("jaw", [(s * p[0], p[1] + .02, p[2] - .16), (s * (p[0] + .05), p[1] - .07, p[2] + L * .5), (s * (p[0] + U(-.04, .04)), p[1], p[2] + L)], [w, w * .78, .008], tooth, TB, TT, 9, 8)
    tube("head", [(s * .3, .1, .75), (s * .8, .1, 1.42), (s * 1.4, .28, 1.72), (s * 2.0, .45, 1.55), (s * 2.35, -.1, 1.05), (s * 2.2, -.85, 1.0), (s * 1.95, -1.35, 1.35)], [.4, .42, .37, .3, .22, .12, .01], bone, HB, HT, 18, 176, .09); tube("head", [(s * .5, -.75, 1.02), (s * .62, -.95, 1.32), (s * .66, -.92, 1.62)], [.15, .1, .006], bone, HB, HT, 10, 16, .07)
    for x, y, z, L in ((1.3, 1.9, -1.15, .8), (2.1, 1.7, -1.2, .95)): tube("torso", [(s * x, y, z - .3), (s * (x + .1), y + .12, z + L * .5), (s * (x + .22), y + .45, z + L)], [.22, .14, .006], bone, HB, HT, 10, 20, .07)
    for x, y, z, L in ((2.95, 1.4, -1.75, .85), (3.7, 1.2, -2.2, .7), (4.05, 1.6, -3.1, .55)): tube("uarm" + L_, [(s * x, y, z - .2), (s * (x + .16), y + .12, z + L * .5), (s * (x + .34), y + .4, z + L)], [.22, .14, .006], bone, HB, HT, 10, 20, .07)
    tube("uarm" + L_, [(s * 3.8, 1.9, -5.9), (s * 3.95, 2.5, -5.75), (s * 4.1, 2.95, -5.3)], [.2, .13, .006], bone, HB, HT, 10, 18, .07)
    for i in range(3): tube("farm" + L_, [(s * (4.3 + .04 * i), 1.5 - i * .35, -6.9 - i * .65), (s * (4.75 + .02 * i), 1.75 - i * .35, -6.85 - i * .65), (s * (5.1 - .08 * i), 1.95 - i * .35, -6.6 - i * .65)], [.16, .1, .006], bone, HB, HT, 9, 14, .07)
    for n, a, b, c in FINGERS: c = np.array(c); d = (c - b) / np.linalg.norm(c - np.array(b)); e = lambda k, x: (s * (c[0] + d[0] * k + x), c[1] + d[1] * k, c[2] + d[2] * k); tube(n + "b" + L_, [e(-.12, .02), e(.35, .06), e(.85, -.16)], [.2, .15, .008], bone, HB, HT, 10, 12)
    for i in (-1, 0, 1): x = 1.75 + i * .63; tube("foot" + L_, [(s * x, -1.35, -13.85), (s * (x + i * .04), -1.75, -13.8), (s * (x + i * .05), -2.15, -14.15)], [.21, .16, .008], bone, HB, HT, 10, 12)
    tube("shin" + L_, [(s * 1.7, -.1, -10.95), (s * 1.75, -.55, -10.8), (s * 1.8, -.8, -10.4)], [.18, .12, .006], bone, HB, HT, 9, 14, .07)
for i in range(4): a = i / 5; tube("head", [(0, -.05 + a * 1.75, 1.45 - a * a * 1.1), (0, .1 + a * 1.9, 1.85 - a * a * .95), (0, .42 + a * 2.1, 2.1 - a * a * .95)], [.14 + .05 * math.sin(a * 3), .09, .006], bone, HB, HT, 10, 16, .06)
for i in range(13): y, z = (2.6, 3.2, 3.42, 3.38, 3.15, 2.85, 2.65, 2.65, 2.95, 3.4, 4.0, 4.6, 5.2)[i], (-1.0 - i * .85 if i < 8 else -7.9 - (i - 7) * .85); L = 1.0 - i * .06; tube("torso", [(0, y - .35, z - .1), (0, y + L * .45, z + .1), (0, y + L, z + .45)], [.27 - i * .013, .17 - i * .008, .006], bone, HB, HT, 10, 20, .07)
tube("jaw", [(0, -.2, -1.2), (.03, -.9, -1.12), (.08, -1.5, -1.12), (.16, -1.95, -1.22)], [.36, .36, .28, .06], tong, C(96, 20, 38), C(150, 44, 62), 16, 20, flat=.4)
for s in (-1, 1):
    for kind in ("eye", "soft"):                                              # eye: burning slit. soft: the pupil opened wide, for when it thinks it has found its baby
        N, M_ = 60, 80; th = np.linspace(0, math.pi * .62, N); ph = np.linspace(0, 2 * math.pi, M_, endpoint=False); T, H = np.meshgrid(th, ph, indexing="ij"); loc = np.stack([np.sin(T) * np.cos(H), -np.cos(T), np.sin(T) * np.sin(H)], -1).reshape(-1, 3); r, hh = T.ravel(), H.ravel()
        fib = .75 + .25 * np.sin(hh * 23 + 3 * np.sin(hh * 7)) * np.sin(r * 14); iris = .62 if kind == "eye" else .86; c = np.where(r[:, None] < iris, C(255, 168, 30) * fib[:, None], C(120, 60, 44) * .35); c = np.where((r[:, None] < iris) & (r[:, None] > iris - .12), C(150, 40, 8), c)
        if kind == "eye": c[(np.abs(loc[:, 0]) < .085 * np.sqrt(np.clip(1 - (loc[:, 2] / .5) ** 2, 0, 1))) & (r < .6)] = .001
        else: c[r < .56] = .002; c[((loc[:, 0] + .22) ** 2 + (loc[:, 2] - .26) ** 2 < .024) | ((loc[:, 0] - .2) ** 2 + (loc[:, 2] + .2) ** 2 < .006)] = 1
        a = -s * .10; ro = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]); q = np.array([(i * M_ + j, (i + 1) * M_ + j, (i + 1) * M_ + (j + 1) % M_, i * M_ + (j + 1) % M_) for i in range(N - 1) for j in range(M_)]); e = loc[q]; q = q if (np.cross(e[:, 2] - e[:, 0], e[:, 3] - e[:, 1]) * e.mean(1)).sum() > 0 else q[:, ::-1]
        add(kind + ("L" if s > 0 else "R"), loc @ ro.T * .235 + (s * .54, -1.19, .29), q, c, eyeM)
tot = 0; OBJ = {}
for p, L in PARTS.items():
    for o in bpy.context.selected_objects: o.select_set(False)
    with bpy.context.temp_override(active_object=L[0], selected_editable_objects=L): bpy.ops.object.join()
    OBJ[p] = L[0]; L[0].name = p; n = sum(len(x.vertices) - 2 for x in L[0].data.polygons); tot += n
rig = {}
for k, (par, pv) in RIG.items():
    for sd, m in ((("L", 1), ("R", -1)) if k in SIDED else (("", 1),)): rig[k + sd] = [par and par + (sd if par in SIDED else ""), [pv[0] * m, pv[1], pv[2]]]
for k in ("eye", "soft"):
    for sd, m in (("L", 1), ("R", -1)): rig[k + sd] = ["head", [m * .54, -1.19, .29]]
json.dump(rig, open(V / "projects/monster-dad/studio/monster_rig.json", "w"), indent=0); print("[monster]", len(OBJ), "pieces", tot, "tris", f"{time.time() - T0:.0f}s", flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "monster.blend"), compress=True)
for k in ("softL", "softR"): OBJ[k].hide_render = True
def light(loc, tgt, e, size, col): L = bpy.data.lights.new("l", "AREA"); L.energy = e; L.size = size; L.color = col; o = bpy.data.objects.new("l", L); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
light((-13, -20, 10), (0, 0, -6), 9000, 6, (1, .9, .78)); light((16, 9, 5), (0, 0, -6), 5000, 6, (.5, .62, 1)); light((-15, 11, 3), (0, 0, -6), 5000, 5, (.8, .5, 1)); light((5, -20, -10), (0, 0, -7), 1500, 8, (1, .75, .6))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.06, .075, .11, 1)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices()
for dv in pr.devices: dv.use = dv.type == "OPTIX"
sc.cycles.device = "GPU"; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.render.resolution_x, sc.render.resolution_y = 700, 1000
for tag, p, tg, lens in (("full", (0, -42, -5), (0, 0, -6), 80), ("back", (26, 30, -2), (0, .5, -6), 78), ("low", (-9, -24, -12.5), (0, 0, -5.6), 45)): cam.location = p; cam.data.lens = lens; cam.rotation_euler = (Vector(tg) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = str(OUT / f"monster_{tag}.png"); bpy.ops.render.render(write_still=True)
print("[monster] done", f"{time.time() - T0:.0f}s")
