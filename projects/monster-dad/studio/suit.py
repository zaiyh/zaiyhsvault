"""Dad's costume: a homemade copy of beast.py that fits an R6 body. blender -b -P projects/monster-dad/studio/suit.py -- [samples 32]
Six rigid pieces (head, torso, two arms, two legs), each cut down to a Roblox-size mesh with painted vertex colours BEFORE rendering, so the picture shows the real mesh.
R6 in studs, z up, front -Y: legs 0-2, torso and arms 2-4, head 4-5.2. Renders out/monster-dad/look/suit_*.png, saves suit.blend."""
import bpy, sys, math, time, random
import numpy as np
from pathlib import Path
from mathutils import Vector, Matrix
V = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(V / "scripts/blender/props")); import sculpt as S
A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []; SPP = int(A[0]) if A else 32
OUT = V / "out/monster-dad/look"; T0 = time.time(); say = lambda *a: print("[suit]", *a, f"{time.time() - T0:.0f}s", flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; random.seed(3)
C = lambda *c: (np.array(c, float) / 255) ** 2.2
mix = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[:, None]
def box(f, c, h, r, k=.08, cut=False, mirror=True):                          # rounded block: the Roblox shape language
    for m in ((1, -1) if mirror and abs(c[0]) > 1e-6 else (1,)):
        Cn = np.array(c, float) * (m, 1, 1); H = np.array(h, float); sl, (x, y, z) = f._box(Cn - H - 2.5 * k, Cn + H + 2.5 * k)
        q = np.stack(np.meshgrid(np.abs(x - Cn[0]) - H[0] + r, np.abs(y - Cn[1]) - H[1] + r, np.abs(z - Cn[2]) - H[2] + r, indexing="ij"), -1)
        f._put(sl, (np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r).astype(np.float32), k, cut)
def material(name, rough, base=None, emit=0, sheen=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = rough; b.inputs["Sheen Weight"].default_value = sheen
    if base is None:
        a = nt.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Col"; nt.links.new(a.outputs[0], b.inputs["Base Color"])
        if emit: nt.links.new(a.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    else: b.inputs["Base Color"].default_value = (*base, 1)
    return m
cloth = material("cloth", .85, sheen=.25); foam = material("foam", .65); eyem = material("eye", .25, emit=.5); PARTS = {p: [] for p in ("head", "torso", "armL", "armR", "legL", "legR", "dad")}
def mk(part, v, q, col, mat):
    me = bpy.data.meshes.new(part); me.from_pydata(np.asarray(v).tolist(), [], np.asarray(q).tolist()); me.polygons.foreach_set("use_smooth", np.ones(len(q), bool))
    me.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[col, np.ones(len(v))].astype(np.float32).ravel()); me.materials.append(mat)
    o = bpy.data.objects.new(part, me); sc.collection.objects.link(o); PARTS[part].append(o); return o
def skin(part, f, budget, extra=None):                                        # field -> painted hide -> cut to budget
    v, q = f.mesh(); v = S.smooth(q, v, 2).astype(np.float32); n = S.normals(v, q); wp = v + .06 * np.stack([S.noise(v, 2.5, s) for s in (1, 2, 3)], 1)
    a, b = S.cells(wp, 4.2, 3); crease = np.clip((b - a) / .16, 0, 1); d = .018 * (crease - 1) + .012 * S.fbm(v, 2.2, 3, 5); v2 = v + n * d[:, None]
    cav = np.clip((d - S.smooth(q, d, 10)) / .01, -1, 1); under = np.clip(-n[:, 2] * .5 + .1, 0, 1)
    col = mix(C(64, 34, 92), C(98, 52, 124), S.fbm(v, 1.1, 3, 9) * .5 + .5); col = mix(col, C(48, 26, 72), (1 - crease) * .6); col = mix(col, C(46, 26, 74), under)
    if extra: col = extra(v, n, col)
    col = mix(col, col * 1.35, np.clip(cav, 0, 1) * .5); o = mk(part, v2, q, col, cloth)
    m = o.modifiers.new("d", "DECIMATE"); m.ratio = min(1, budget / (2 * len(q))); return v2, n
def tube(part, pts, rs, base, tip, seg=10, steps=14, ring=0, mat=None):
    P = np.array(pts, float); R = np.array(rs, float); k = np.linspace(0, len(P) - 1, steps)
    def cr(t, a): i = min(int(t), len(a) - 2); u = t - i; p = [a[max(i - 1, 0)], a[i], a[i + 1], a[min(i + 2, len(a) - 1)]]; return .5 * (2 * p[1] + (p[2] - p[0]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u * u + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * u ** 3)
    c = np.array([cr(t, P) for t in k]); r = np.array([cr(t, R) for t in k]).clip(.004); tan = np.gradient(c, axis=0); tan /= np.linalg.norm(tan, axis=1, keepdims=True); vs, cs = [], []
    for i in range(steps):
        a = np.cross(tan[i], (.31, .87, .2)); a /= np.linalg.norm(a); b = np.cross(tan[i], a); s = i / (steps - 1); g = ring and i % 3 == 0
        for j in range(seg): th = 2 * math.pi * j / seg; vs.append(c[i] + (a * math.cos(th) + b * math.sin(th)) * r[i] * (.88 if g else 1)); cs.append((base * (1 - s) + tip * s) * (.55 if g else 1))
    Q = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(steps - 1) for j in range(seg)]
    mk(part, vs, Q, np.array(cs), mat or foam)
def stitch(part, v, n, pts, col=C(226, 190, 120), gap=.13, L=.075, w=.016):     # big hand stitches lying on the cloth
    P = np.array(pts, float); 
    for a, b in zip(P, P[1:]):
        N = max(1, int(np.linalg.norm(b - a) / gap)); dr = (b - a) / np.linalg.norm(b - a)
        for i in range(N):
            c = a + (b - a) * (i + .5) / N; j = ((v - c) ** 2).sum(1).argmin(); nn = n[max(0, j)]; p = c + nn * (nn @ (v[j] - c)) + nn * .015; t = dr - nn * (dr @ nn); t /= np.linalg.norm(t) + 1e-9; s = np.cross(nn, t)
            vs = [p + t * x * L / 2 + s * y * w + nn * z * w for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; mk(part, vs, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], np.tile(col, (8, 1)), foam)
HB, HT = C(74, 56, 50), C(184, 158, 122); TB, TT = C(196, 170, 120), C(240, 228, 196); G = lambda v, c, r: np.exp(-(((np.c_[np.abs(v[:, 0]), v[:, 1:]] - c) / r) ** 2).sum(1))
# ---- torso: foam muscles over the 2 x 2 x 1 block
f = S.Field((-1.6, -1.2, 1.7), (1.6, 1.2, 4.5), .028); box(f, (0, 0, 3), (1.06, .6, 1.06), .22); box(f, (.5, -.52, 3.45), (.47, .2, .36), .16, .06); f.ell((.78, .1, 3.98), (.42, .5, .24), .12)
for i in range(3): box(f, (.27, -.58, 2.92 - i * .33), (.24, .1, .14), .08, .05)
f.path([(.95, -.45, 3.0), (.8, -.6, 2.7), (.78, -.55, 2.3)], [.1, .1, .08], .08); f.ell((0, 0, 4.05), (.75, .55, .22), .12)
v, n = skin("torso", f, 9000, lambda v, n, c: mix(c, C(140, 88, 122), G(v, (0, -.7, 2.85), (.62, .4, .85)) * .6)); say("torso")
stitch("torso", v, n, [(0, -.75, 3.85), (0, -.75, 2.05)]); stitch("torso", v, n, [(1.1, -.35, 3.6), (1.1, -.35, 2.1)]); stitch("torso", v, n, [(-1.1, -.35, 3.6), (-1.1, -.35, 2.1)])
for z in np.arange(2.05, 4.0, .085): mk("torso", [(x, y, z + dz) for x in (-.06, .06) for y in (.6, .69) for dz in (0, .045)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], np.tile(C(190, 180, 160), (8, 1)), foam)   # zip
for s in (-1, 1):
    for x, L in ((.62, .42), (.98, .34)): tube("torso", [(s * x, .2, 4.02), (s * (x + .05), .27, 4.1 + L * .55), (s * (x + .1), .42, 4.1 + L)], [.13, .09, .01], HB, HT, 9, 9, 1)
# ---- arms and legs, one side built and mirrored
for s, a, l in ((-1, "armR", "legR"), (1, "armL", "legL")):
    f = S.Field((s * 1.5 - .9, -1.0, 1.4), (s * 1.5 + .9, 1.0, 4.4), .028); X = s * 1.55
    box(f, (X, 0, 3), (.54, .56, 1.04), .2, mirror=False); f.ell((X + s * .06, 0, 3.72), (.6, .62, .4), .1, mirror=False); f.ell((X, -.12, 3.12), (.57, .56, .34), .1, mirror=False); box(f, (X, 0, 2.2), (.62, .64, .3), .2, mirror=False)
    v, n = skin(a, f, 5000); stitch(a, v, n, [(X - .6, -.7, 2.52), (X + .6, -.7, 2.52)])
    for i in (-1, 0, 1): tube(a, [(X + i * .34, -.42, 2.1), (X + i * .37, -.62, 1.88), (X + i * .34, -.56, 1.58)], [.13, .11, .01], HB, HT, 9, 9)
    tube(a, [(X + s * .5, .15, 3.75), (X + s * .72, .2, 3.95), (X + s * .82, .28, 4.2)], [.12, .08, .01], HB, HT, 9, 9, 1)
    f = S.Field((s * .5 - .9, -1.2, -.15), (s * .5 + .9, 1.0, 2.3), .028); X = s * .52
    box(f, (X, 0, 1.05), (.5, .54, 1.0), .18, mirror=False); f.ell((X, -.1, 1.55), (.52, .58, .42), .1, mirror=False); box(f, (X, -.2, .24), (.56, .72, .25), .16, mirror=False)
    v, n = skin(l, f, 5000); stitch(l, v, n, [(X - .5, -.6, .62), (X + .5, -.6, .62)])
    for i in (-1, 0, 1): tube(l, [(X + i * .33, -.78, .22), (X + i * .35, -1.0, .2), (X + i * .34, -1.14, .04)], [.13, .1, .01], HB, HT, 9, 8)
say("limbs")
# ---- head: the beast's face in foam blocks, hollow, sits over the Roblox head
f = S.Field((-2.0, -2.1, 3.7), (2.0, 1.5, 6.6), .028); Z = 5.15
box(f, (0, .05, Z + .2), (1.05, .95, .8), .34); box(f, (0, -.85, Z + .03), (.66, .5, .2), .16, .1); f.ell((0, -1.32, Z + .12), (.3, .16, .14), .07)
f.path([(0, -1.02, Z + .56), (.42, -1.1, Z + .68), (.92, -.8, Z + .92), (1.08, -.4, Z + 1.0)], [.15, .2, .2, .1], .07); f.path([(.5, -1.15, Z + .05), (.95, -.8, Z + .14), (1.12, -.1, Z + .2)], [.13, .18, .12], .09)
f.path([(0, -1.36, Z - .1), (.42, -1.28, Z - .06), (.8, -.92, Z - .08), (.98, -.4, Z - .16)], [.11, .14, .14, .13], .07)
f.path([(0, -1.2, Z - .88), (.45, -1.12, Z - .86), (.85, -.72, Z - .76), (1.0, -.1, Z - .5)], [.18, .2, .19, .2], .09); box(f, (0, -.3, Z - .85), (.85, .8, .16), .12); f.ell((0, -1.2, Z - .98), (.3, .2, .17), .08)
box(f, (0, -.95, Z - .48), (.72, .75, .24), .16, .07, cut=True); f.ell((.5, -1.06, Z + .4), (.31, .24, .19), .06, cut=True); f.ell((.15, -1.47, Z + .12), (.07, .1, .06), .03, cut=True)
f.path([(1.0, .3, Z + .45), (1.42, .42, Z + .62), (1.8, .6, Z + .52)], [.2, .15, .03], .08); f.ell((0, .05, 4.12), (.8, .62, .16), .1)
def face(v, n, c):
    c = mix(c, C(168, 104, 142), G(v, (.3, -1.3, Z + .1), (.6, .45, .3)) * .8); c = mix(c, C(150, 62, 96), G(v, (.5, -1.2, Z - .1), (.6, .5, .1)) * .7); c = mix(c, C(60, 26, 58), G(v, (.5, -1.05, Z + .4), (.34, .25, .22)) * .8)
    return mix(c, C(26, 8, 16), np.clip(G(v, (0, -.75, Z - .48), (.66, .62, .22)) * 2.2, 0, 1))
v, n = skin("head", f, 11000, face)
stitch("head", v, n, [(0, -.75, Z + .95), (0, -.2, Z + 1.05), (0, .7, Z + 1.0)]); stitch("head", v, n, [(.95, -.65, Z + .02), (1.1, .0, Z - .02), (1.1, .7, Z)]); stitch("head", v, n, [(-.95, -.65, Z + .02), (-1.1, .0, Z - .02), (-1.1, .7, Z)]); stitch("head", v, n, [(-.7, -1.1, Z - .92), (.7, -1.1, Z - .92)])
def lerp(p, t): t *= len(p) - 1; i = min(int(t), len(p) - 2); return np.array(p[i]) * (1 - t + i) + np.array(p[i + 1]) * (t - i)
UP = [(.1, -1.34, Z - .16), (.42, -1.26, Z - .12), (.78, -.92, Z - .14), (.94, -.5, Z - .2)]; LO = [(.1, -1.17, Z - .74), (.44, -1.08, Z - .74), (.8, -.7, Z - .66)]
for s in (-1, 1):
    for i, L in enumerate((.2, .24, .44, .22, .26, .18, .14)): p = lerp(UP, i / 6.4 + .03); w = .055 + L * .09; tube("head", [(s * p[0], p[1], p[2] + .06), (s * p[0], p[1] - .03, p[2] - L * .5), (s * p[0], p[1] + .02, p[2] - L)], [w, w * .75, .008], TB, TT, 8, 7)
    for i, L in enumerate((.16, .4, .2, .24, .15)): p = lerp(LO, i / 4.6 + .05); w = .055 + L * .09; tube("head", [(s * p[0], p[1], p[2] - .08), (s * p[0], p[1] - .03, p[2] + L * .5), (s * p[0], p[1], p[2] + L)], [w, w * .75, .008], TB, TT, 8, 7)
    tube("head", [(s * .45, .1, Z + .75), (s * .85, .12, Z + 1.12), (s * 1.35, .22, Z + 1.36), (s * 1.8, .25, Z + 1.12), (s * 1.95, -.2, Z + .78), (s * 1.82, -.7, Z + .78), (s * 1.66, -.98, Z + 1.0)], [.3, .31, .28, .23, .16, .08, .01], HB, HT, 12, 40, 1)
    tube("head", [(s * .42, -.62, Z + .85), (s * .5, -.76, Z + 1.12), (s * .53, -.72, Z + 1.36)], [.12, .08, .008], HB, HT, 9, 10, 1)
for i in range(3): tube("head", [(0, .0 + i * .36, Z + .92 - i * .03), (0, .08 + i * .38, Z + 1.18 - i * .06), (0, .22 + i * .4, Z + 1.36 - i * .08)], [.12, .08, .008], HB, HT, 8, 8, 1)
for s in (-1, 1):                                                              # s=1 (his left): painted eye; s=-1: a big orange coat button sewn on where the eye fell off
    c0 = np.array((s * .5, -1.04, Z + .4)); nn = np.array((s * .16, -.98, .06)); nn /= np.linalg.norm(nn); t = np.cross((0, 0, 1), nn); t /= np.linalg.norm(t); u = np.cross(nn, t); vs, cs, Q = [], [], []; R_, M_ = 16, 36
    for i in range(R_):
        r = i / (R_ - 1)
        for j in range(M_):
            th = 2 * math.pi * j / M_; x, y = r * math.cos(th), r * math.sin(th)
            if s > 0: h = .13 * math.sqrt(max(0, 1 - r * r)); co = C(255, 160, 26) * (.8 + .2 * math.sin(th * 14)) if r < .72 else C(150, 44, 14); co = C(12, 6, 8) if abs(x) < .15 * math.sqrt(max(0, 1 - (y / .7) ** 2)) and abs(y) < .7 else co; sz = .26
            else: h = .1 if .74 < r < .97 else (.055 if r <= .74 else 0); co = C(222, 116, 20) if r > .74 else C(188, 84, 14); hole = min(math.hypot(abs(x) - .24, abs(y) - .24), 9) < .13; co = C(20, 8, 8) if hole else co; sz = .245
            vs.append(c0 + (t * x + u * y) * sz + nn * h); cs.append(co)
    for i in range(R_ - 1):
        for j in range(M_): Q.append((i * M_ + j, (i + 1) * M_ + j, (i + 1) * M_ + (j + 1) % M_, i * M_ + (j + 1) % M_))
    mk("head", vs, Q, np.array(cs), eyem if s > 0 else foam)
    if s < 0:
        for a in (1, -1): tube("head", [c0 + (t * -.055 + u * -.055 * a) * 1 + nn * .06, c0 + nn * .085, c0 + (t * .055 + u * .055 * a) + nn * .06], [.014, .014, .014], C(30, 14, 34), C(30, 14, 34), 6, 5)
say("head")
# ---- the man inside: a plain stand-in for the Roblox head
f = S.Field((-.9, -.9, 3.8), (.9, .9, 5.5), .03); x, y, z = np.meshgrid(*f.ax, indexing="ij"); a, b = np.hypot(x, y) - .32, np.abs(z - 4.6) - .32; f.d = (np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0) - .28).astype(np.float32); v, q = f.mesh(); mk("dad", v, q, np.tile(C(232, 184, 148), (len(v), 1)), foam)
for s in (-1, 1):
    tube("dad", [(s * .2, -.6, 4.68), (s * .2, -.6, 4.84)], [.06, .06], C(20, 14, 14), C(20, 14, 14), 10, 5); tube("dad", [(0, -.65, 4.52), (s * .2, -.66, 4.5), (s * .36, -.58, 4.4)], [.075, .08, .01], C(50, 30, 20), C(50, 30, 20), 8, 8)
# ---- one mesh per body part, and the counts Roblox cares about
for p in PARTS:
    dg = bpy.context.evaluated_depsgraph_get()
    for o in PARTS[p]: 
        if o.modifiers: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); o.modifiers.clear(); o.data = me
    with bpy.context.temp_override(active_object=PARTS[p][0], selected_editable_objects=PARTS[p]): bpy.ops.object.join()
    PARTS[p] = PARTS[p][0]; PARTS[p].name = p; print("[suit]", p, sum(len(x.vertices) - 2 for x in PARTS[p].data.polygons), "tris", [round(x, 2) for x in PARTS[p].dimensions], flush=True)
def light(loc, tgt, e, size, col): L = bpy.data.lights.new("l", "AREA"); L.energy = e; L.size = size; L.color = col; o = bpy.data.objects.new("l", L); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
light((-5, -8, 8), (0, 0, 3), 1250, 3, (1, .9, .78)); light((7, 3.5, 6), (0, 0, 3), 520, 3, (.5, .62, 1)); light((-6.5, 4.5, 5), (0, 0, 3), 700, 2, (.8, .5, 1)); light((3, -9, 1.5), (0, 0, 3), 260, 5, (1, .8, .7))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.05, .065, .1, 1)
fl = bpy.data.meshes.new("floor"); fl.from_pydata([(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [], [(0, 1, 2, 3)]); fl.materials.append(material("floor", .9, (.035, .05, .07))); sc.collection.objects.link(bpy.data.objects.new("floor", fl))
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices()
for dv in pr.devices: dv.use = dv.type == "OPTIX"
sc.cycles.device = "GPU"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.render.resolution_x, sc.render.resolution_y = 900, 1000
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "suit.blend"), compress=True)
def rot(p, piv, ax, deg): PARTS[p].matrix_world = Matrix.Translation(piv) @ Matrix.Rotation(math.radians(deg), 4, ax) @ Matrix.Translation(-Vector(piv)) @ PARTS[p].matrix_world
def shot(tag, p, tg, lens): cam.location = p; cam.data.lens = lens; cam.rotation_euler = (Vector(tg) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = str(OUT / f"suit_{tag}.png"); bpy.ops.render.render(write_still=True); say(tag)
shot("front", (0, -17, 3.6), (0, 0, 3.25), 72)
rot("armL", (1.5, 0, 3.9), "X", 150); rot("armR", (-1.5, 0, 3.9), "X", 70); rot("legL", (.5, 0, 2), "X", 25); rot("legR", (-.5, 0, 2), "X", -20)      # the pose every R6 suit must survive: joints only turn
shot("roar", (-7.5, -14, 2.2), (0, 0, 3.6), 66)
for p in ("armL", "armR", "legL", "legR"): PARTS[p].matrix_world = Matrix()
PARTS["head"].matrix_world = Matrix.Translation((2.75, -.7, -3.95)) @ Matrix.Rotation(math.radians(0), 4, "Z"); shot("off", (0, -18, 3.6), (.8, 0, 2.7), 70)
