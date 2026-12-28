"""The real monster, sculpted: blender -b -P projects/monster-dad/studio/beast.py -- [res .03] [samples 48]. Head and shoulders sample, front -Y, z up.
Renders to out/monster-dad/look/beast_*.png and saves out/monster-dad/look/beast.blend."""
import bpy, sys, math, time, random
import numpy as np
from pathlib import Path
from mathutils import Vector
V = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(V / "scripts/blender/props")); import sculpt as S
A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []; RES = float(A[0]) if A else .03; SPP = int(A[1]) if len(A) > 1 else 48
OUT = V / "out/monster-dad/look"; T0 = time.time(); say = lambda *a: print("[beast]", *a, f"{time.time() - T0:.0f}s", flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
f = S.Field((-4.7, -3.1, -5.2), (4.7, 3.6, 2.4), RES)
# ---- body mass
f.ell((0, 1.9, -3.2), (2.5, 1.5, 2.2), .4); f.ell((0, .9, -4.6), (2.2, 1.4, 1.6), .5)
f.ell((1.75, 1.5, -1.95), (1.6, 1.15, 1.0), .45); f.ell((3.05, 1.1, -2.9), (1.15, 1.15, 1.4), .3); f.ell((3.3, .9, -4.6), (.85, .95, 1.4), .3)
f.ell((1.1, .05, -3.7), (1.25, .8, 1.05), .22); f.cap((0, .9, -.4), (0, 1.5, -2.4), 1.05, 1.5, .4)
for a, b in (((.75, .1, -.8), (.3, -.35, -2.9)), ((1.05, .6, -.7), (1.5, .2, -2.7)), ((.35, -.2, -1.5), (.15, -.4, -2.9))): f.cap(a, b, .2, .26, .14)
for a, b, r0, r1 in (((.25, -.35, -2.75), (2.3, .5, -2.05), .14, .17), ((.15, -.62, -3.3), (2.5, .3, -3.0), .34, .3), ((.2, -.72, -3.9), (2.45, .3, -3.45), .36, .26), ((.35, -.6, -4.4), (2.1, .3, -3.85), .3, .2),
                     ((2.6, .25, -2.2), (3.35, .15, -3.9), .5, .22), ((3.35, .6, -2.0), (3.85, .5, -3.8), .5, .2), ((3.0, 1.6, -2.1), (3.6, 1.5, -3.8), .45, .2), ((3.0, .05, -3.9), (2.95, -.05, -5.2), .42, .4), ((3.75, .8, -3.7), (3.8, .8, -5.2), .4, .4)): f.cap(a, b, r0, r1, .07)
f.cap((0, -.75, -2.95), (0, -.95, -5.2), .12, .1, .16, cut=True); f.cap((1.2, -.6, -4.75), (2.3, .2, -4.35), .07, .07, .12, cut=True)
f.ell((2.3, .75, -3.2), (.7, .75, 1.1), .3); f.ell((2.35, .9, -4.4), (.6, .7, 1.0), .3)      # fills the armpit
# ---- skull
f.ell((0, .45, .62), (1.12, 1.35, .98), .25); f.ell((0, -.35, .75), (.85, .75, .6), .25)
f.path([(0, -1.16, .62), (.42, -1.2, .62), (.85, -.92, .86), (1.2, -.38, 1.02)], [.2, .27, .27, .15], .1)          # brow, low in the middle: angry
f.cap((0, -.9, .55), (0, -1.85, .12), .3, .27, .15); f.ell((0, -1.2, -.05), (.78, .85, .42), .2)
f.ell((0, -2.0, .1), (.36, .25, .22), .1); f.ell((.27, -1.95, .06), (.2, .2, .17), .08)                             # broad nose
f.path([(.55, -1.35, .02), (1.0, -.85, .1), (1.28, -.1, .22), (1.15, .45, .3)], [.17, .24, .23, .15], .13)          # cheekbone
f.path([(0, -2.0, -.24), (.38, -1.88, -.2), (.72, -1.5, -.24), (.98, -.95, -.3), (1.08, -.4, -.42)], [.15, .19, .18, .16, .16], .1)   # snarling lip, lifted at the fangs
f.ell((1.1, .1, -.35), (.36, .55, .85), .2)                                                                          # jaw muscle
# ---- lower jaw, wide open and heavy
f.path([(0, -1.72, -1.52), (.45, -1.6, -1.48), (.85, -1.05, -1.3), (1.08, -.35, -.95), (1.12, .15, -.55)], [.27, .28, .25, .24, .28], .12)
f.ell((0, -.75, -1.55), (.85, 1.0, .3), .2); f.ell((0, -1.75, -1.72), (.42, .3, .3), .15); f.ell((.3, -1.86, -1.8), (.17, .17, .22), .1)
f.path([(1.15, -.3, -1.05), (1.5, .1, -1.2)], [.16, .02], .08); f.path([(.85, -.95, -1.45), (1.1, -.85, -1.85)], [.15, .02], .08)     # bone spurs on the jaw
# ---- carve
f.ell((0, -1.15, -.83), (.8, 1.2, .43), .12, cut=True); f.ell((0, -1.95, -.86), (.48, .5, .36), .1, cut=True)
f.ell((.55, -1.3, .3), (.3, .32, .19), .1, cut=True); f.ell((.2, -2.2, .03), (.1, .16, .085), .05, cut=True)
f.cap((.62, -1.75, .18), (.95, -1.15, -.08), .05, .04, .08, cut=True)                                                # snarl fold beside the nose
f.ell((1.02, .0, .72), (.18, .4, .26), .2, cut=True)                                                                  # sunken temple
f.path([(.55, -.05, 1.3), (.72, .45, 1.22), (.95, .3, 1.15), (.9, -.1, 1.2)], [.2, .2, .2, .2], .15)      # skin swells round the horn root
# ---- lids, ears
f.path([(.27, -1.38, .27), (.5, -1.45, .41), (.8, -1.22, .46)], [.07, .085, .07], .05); f.path([(.28, -1.42, .2), (.52, -1.43, .1), (.82, -1.2, .24)], [.055, .06, .05], .05)
f.path([(1.1, .45, .55), (1.65, .7, .8), (2.25, 1.0, .72)], [.26, .2, .03], .12); f.cap((1.25, .32, .6), (1.9, .68, .74), .12, .05, .08, cut=True)
v, q = f.mesh(); say("mesh", len(v), "verts")
v = S.smooth(q, v, 2).astype(np.float32); n = S.normals(v, q); X = np.abs(v[:, 0]); y, z = v[:, 1], v[:, 2]
g = lambda c, r: np.exp(-(((np.stack([X, y, z], 1) - c) / r) ** 2).sum(1))                                           # soft region mask
face = np.clip((-y - .1) / .8, 0, 1) * np.clip((z + 2.3) / .4, 0, 1); muz = g((.4, -1.7, .1), (.75, .75, .5)); browm = g((.5, -1.1, .85), (.9, .5, .35)); neck = np.clip((-.9 - z) / .8, 0, 1)
# ---- detail along the normal
wp = v + .12 * np.stack([S.noise(v, 1.7, s) for s in (11, 12, 13)], 1)
d = .045 * S.fbm(v, 1.3, 4, 1)
sn = np.sin((v[:, 2] * 1.0 + X * .75 - y * .28) * 26 + 3 * S.noise(v, 2.2, 5)); d += muz * .035 * sn * np.abs(sn) ** .3                              # snarl wrinkles
sb = np.sin((v[:, 2] - X * .35) * 30 + 2.5 * S.noise(v, 2.5, 6)); d += browm * .028 * sb
nw = np.sin((z + .35 * X + .25 * S.noise(v, .9, 7)) * 15); d += np.exp(-((z + 1.75) / .75) ** 2) * np.clip((.9 - y) / .8, 0, 1) * np.exp(-(X / 1.1) ** 2) * .03 * nw                                          # neck folds
F1, F2 = S.cells(wp, 5.2, 3); crease = np.clip((F2 - F1) / .3, 0, 1); big = np.clip(.35 + .65 * np.clip(z * .4 + y * .6, 0, 1) - .1 * neck, .12, 1)
d += .05 * big * (crease - .6); f1, f2 = S.cells(wp, 15, 8); fine = np.clip((f2 - f1) / .35, 0, 1); d += .015 * (fine - .6); g1, g2 = S.cells(wp, 34, 9); d += .0055 * (np.clip((g2 - g1) / .4, 0, 1) - .6) + .012 * S.fbm(v, 9, 3, 61)
stri = np.sin((v[:, 2] * 1.3 + X * .5) * 34 + 4 * S.noise(v, 1.6, 71)); d += .008 * stri * np.clip((-2.6 - z) / .6, 0, 1)
rd = S.ridged(wp, 2.1, 3, 21); vein = np.clip((rd - 1.28) / .3, 0, 1); d += .02 * vein * np.clip(1.3 * neck + g((1.1, .1, 0), (.5, .8, .9)), 0, 1.3)
v2 = (v + n * d[:, None]).astype(np.float32); say("detail")
# ---- colour from the sculpt itself: creases dark, ridges worn, bruised purple hide with paler sick skin on muzzle and throat
cav = d - S.smooth(q, d, 12); cav = np.clip(cav / .02, -1, 1); m1 = S.fbm(v, .8, 4, 31) * .5 + .5; m2 = S.fbm(v, 3.1, 3, 41) * .5 + .5
mix = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[:, None]; C = lambda *c: (np.array(c, float) / 255) ** 2.2
col = mix(C(58, 30, 84), C(92, 46, 116), m1); col = mix(col, C(34, 22, 52), (m2 - .5) * 1.6)
col = mix(col, C(150, 98, 128), np.clip(muz * .75 + g((0, -.6, -2.9), (.8, 1.0, 1.5)) * .55, 0, .8) * (.6 + .6 * m2)); col = mix(col, C(132, 52, 82), g((.5, -1.5, -.25), (.75, .6, .16)) * .7)
col = mix(col, C(74, 26, 54), g((.55, -1.35, .3), (.36, .3, .26)) * .85); inside = g((0, -1.0, -.85), (.75, 1.1, .4)); col = mix(col, C(92, 18, 34), inside * 1.6)
col = mix(col, col * .22, np.clip(-cav, 0, 1)); col = mix(col, col * 1.55 + .012, np.clip(cav, 0, 1) * .8); col = mix(col, C(188, 120, 146), vein * .16)
def mk(name, v, q, col=None, mat=None):
    me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set("co", np.asarray(v, np.float32).ravel()); m = q.shape[1]
    me.loops.add(q.size); me.loops.foreach_set("vertex_index", q.ravel().astype(np.int32)); me.polygons.add(len(q)); me.polygons.foreach_set("loop_start", np.arange(0, q.size, m, dtype=np.int32))
    me.polygons.foreach_set("use_smooth", np.ones(len(q), bool)); me.update(calc_edges=True)
    if col is not None:
        a = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.c_[col, np.ones(len(col))].astype(np.float32).ravel())
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    if mat: me.materials.append(mat)
    return o
def material(name, rough=.5, base=None, sss=0, emit=0, coat=0, vcol=False, rvar=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = rough
    if vcol: a = nt.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Col"; nt.links.new(a.outputs[0], b.inputs["Base Color"])
    else: b.inputs["Base Color"].default_value = (*base, 1)
    if sss: b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Radius"].default_value = (.12, .04, .04)
    if emit: b.inputs["Emission Color"].default_value = (*base, 1); b.inputs["Emission Strength"].default_value = emit
    if coat: b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = .12
    return m
hide = material("hide", .62, sss=.08, vcol=True); bone = material("bone", .6, vcol=True); tooth = material("tooth", .28, vcol=True, sss=.1, coat=.4)
mk("hide", v2, q, col, hide)
nt = hide.node_tree; b = nt.nodes["Principled BSDF"]; nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 26; nz.inputs["Detail"].default_value = 8; bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .28; bp.inputs["Distance"].default_value = .03
gm = nt.nodes.new("ShaderNodeNewGeometry"); nt.links.new(gm.outputs["Position"], nz.inputs["Vector"]); nt.links.new(nz.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 3; mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs[3].default_value = .48; mr.inputs[4].default_value = .8; nt.links.new(gm.outputs["Position"], n2.inputs["Vector"]); nt.links.new(n2.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], b.inputs["Roughness"])
# ---- curved tubes: teeth, horns, spines
def tube(pts, rs, mat, base, tip, seg=20, steps=26, ring=0, name="t", flat=1.0, grime=.5):
    P = np.array(pts, float); k = np.linspace(0, len(P) - 1, steps); 
    def cr(t, a): i = min(int(t), len(a) - 2); u = t - i; p = [a[max(i - 1, 0)], a[i], a[i + 1], a[min(i + 2, len(a) - 1)]]; return .5 * ((2 * p[1]) + (-p[0] + p[2]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u * u + (-p[0] + 3 * p[1] - 3 * p[2] + p[3]) * u ** 3)
    c = np.array([cr(t, P) for t in k]); r = np.array([cr(t, np.array(rs, float)) for t in k]).clip(.004); tan = np.gradient(c, axis=0); tan /= np.linalg.norm(tan, axis=1, keepdims=True)
    up = np.array([.31, .87, .2]); vs, cs = [], []
    for i in range(steps):
        a = np.cross(tan[i], up); a /= np.linalg.norm(a); b = np.cross(tan[i], a); s = i / (steps - 1)
        for j in range(seg):
            th = 2 * math.pi * j / seg; w = 1 + ring * (.45 * math.sin(s * math.pi * 44 + .5 * math.sin(th * 2)) + .35 * math.sin(s * 71 + th) + .3 * math.sin(s * 13)) * (1 - s) ** .7 + (.035 * math.sin(th * 7 + s * 5) * (ring > 0) * (1 - s))
            vs.append(c[i] + (a * math.cos(th) + b * math.sin(th) * flat) * r[i] * w); t = s ** 1.3; h = random.random() * .12; cs.append((np.array(base) * (1 - t) + np.array(tip) * t) * (.88 + h) * (1 - grime * (ring > 0) * (math.sin(s * math.pi * 44 + .5 * math.sin(th * 2)) < -.25) * (1 - .6 * s)))
    Q = np.array([(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(steps - 1) for j in range(seg)])
    return mk(name, np.array(vs), Q, np.array(cs), mat)
random.seed(5); TB, TT = C(120, 84, 42), C(226, 208, 168); HB, HT = C(44, 32, 34), C(150, 126, 98)
def lerp(p, t): t *= len(p) - 1; i = min(int(t), len(p) - 2); return np.array(p[i]) * (1 - t + i) + np.array(p[i + 1]) * (t - i)
UP = [(.1, -1.98, -.36), (.38, -1.88, -.34), (.68, -1.5, -.37), (.9, -1.0, -.42), (.98, -.5, -.5)]; LO = [(.1, -1.78, -1.33), (.4, -1.64, -1.3), (.74, -1.1, -1.14), (.92, -.62, -.96)]
for s in (-1, 1):
    for i in range(11):
        t = (i + random.uniform(-.18, .18) + .3) / 11; p = lerp(UP, min(t, 1)); L = (.62 if i == 3 else .4 if i in (1, 5) else random.uniform(.16, .3)) * (1.1 - .3 * t); w = .105 if i == 3 else .062 + L * .06
        tube([(s * p[0], p[1] + .03, p[2] + .14), (s * (p[0] + .02), p[1] - .05, p[2] - L * .5), (s * (p[0] - .03 + random.uniform(-.03, .03)), p[1] + .04, p[2] - L)], [w, w * .78, .008], tooth, TB, TT, 12, 12, name="tooth")
    for i in range(9):
        t = (i + random.uniform(-.18, .18) + .3) / 9; p = lerp(LO, min(t, 1)); L = (.66 if i == 2 else .36 if i in (0, 5) else random.uniform(.15, .28)) * (1.1 - .3 * t); w = .115 if i == 2 else .06 + L * .06
        tube([(s * p[0], p[1] + .02, p[2] - .16), (s * (p[0] + .05), p[1] - .07, p[2] + L * .5), (s * (p[0] + random.uniform(-.04, .04)), p[1], p[2] + L)], [w, w * .78, .008], tooth, TB, TT, 12, 12, name="tooth")
    tube([(s * .3, .1, .75), (s * .8, .1, 1.42), (s * 1.4, .28, 1.72), (s * 2.0, .45, 1.55), (s * 2.35, -.1, 1.05), (s * 2.2, -.85, 1.0), (s * 1.95, -1.35, 1.35)], [.4, .42, .37, .3, .22, .12, .01], bone, HB, HT, 40, 420, .11, "horn")   # heavy horns sweeping out, round and forward
    tube([(s * .5, -.75, 1.02), (s * .62, -.95, 1.32), (s * .66, -.92, 1.62)], [.15, .1, .006], bone, HB, HT, 16, 30, .1, "horn2")
    for i, (x, yy, zz, L) in enumerate(((1.3, 1.9, -1.15, .8), (2.1, 1.7, -1.2, .95), (2.95, 1.4, -1.65, .8), (3.6, 1.2, -2.2, .55))): tube([(s * x, yy, zz - .2), (s * (x + .1), yy + .12, zz + L * .5), (s * (x + .22), yy + .45, zz + L)], [.2, .13, .006], bone, HB, HT, 16, 40, .1, "spine")
for i in range(6): a = i / 5; tube([(0, -.05 + a * 1.75, 1.45 - a * a * 1.1), (0, .1 + a * 1.9, 1.85 - a * a * .95), (0, .42 + a * 2.1, 2.1 - a * a * .95)], [.14 + .05 * math.sin(a * 3), .09, .006], bone, HB, HT, 14, 30, .08, "spine", .6)
tube([(0, -.2, -1.2), (.03, -.9, -1.12), (.08, -1.5, -1.12), (.16, -1.95, -1.22)], [.36, .36, .28, .06], material("tongue", .25, vcol=True, sss=.2, coat=.7), C(96, 20, 38), C(150, 44, 62), 24, 40, name="tongue", flat=.4)
# ---- eyes: small, deep, burning
ei = bpy.data.materials.new("eye"); ei.use_nodes = True; nt = ei.node_tree; b = nt.nodes["Principled BSDF"]; at = nt.nodes.new("ShaderNodeVertexColor"); at.layer_name = "Col"
nt.links.new(at.outputs[0], b.inputs["Base Color"]); nt.links.new(at.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 1.6; b.inputs["Roughness"].default_value = .05; b.inputs["Coat Weight"].default_value = 1
for s in (-1, 1):
    N, M_ = 200, 256; th = np.linspace(0, math.pi, N); ph = np.linspace(0, 2 * math.pi, M_, endpoint=False); T, H = np.meshgrid(th, ph, indexing="ij"); loc = np.stack([np.sin(T) * np.cos(H), -np.cos(T), np.sin(T) * np.sin(H)], -1).reshape(-1, 3)
    r = T.ravel(); hh = H.ravel(); fib = .75 + .25 * np.sin(hh * 23 + 3 * np.sin(hh * 7)) * np.sin(r * 14); c = np.where(r[:, None] < .62, C(255, 168, 30) * fib[:, None], C(120, 60, 44) * .35)
    c = np.where((r[:, None] < .62) & (r[:, None] > .5), C(150, 40, 8), c); slit = (np.abs(loc[:, 0]) < .085 * np.sqrt(np.clip(1 - (loc[:, 2] / .5) ** 2, 0, 1))) & (r < .6); c[slit] = .001
    a = -s * .10; ro = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]); P = loc @ ro.T * .235 + (s * .54, -1.19, .29)
    mk("eye", P, np.array([(i * M_ + j, i * M_ + (j + 1) % M_, (i + 1) * M_ + (j + 1) % M_, (i + 1) * M_ + j) for i in range(N - 1) for j in range(M_)]), c, ei)
say("built")
# ---- light and pictures
def light(loc, tgt, e, size, col): L = bpy.data.lights.new("l", "AREA"); L.energy = e; L.size = size; L.color = col; o = bpy.data.objects.new("l", L); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
light((-5, -8, 5), (0, -1, -1), 1250, 2.5, (1, .9, .78)); light((7, 3.5, 3.5), (0, 0, 0), 480, 3, (.5, .62, 1)); light((-6.5, 4.5, 2), (0, 0, -.5), 800, 2, (.75, .4, 1)); light((2, -8, -5), (0, -1, -1), 110, 4, (1, .6, .45))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.035, .045, .07, 1)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices()
for dv in pr.devices: dv.use = dv.type == "OPTIX"
sc.cycles.device = "GPU"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.resolution_x, sc.render.resolution_y = 900, 1000
for tag, p, tg, lens in (("front", (0, -15, -.6), (0, 0, -.75), 62), ("side", (-9.5, -11.2, .5), (0, -.2, -.7), 62), ("face", (2.6, -9.5, -.9), (0, -1.1, -.25), 75)):
    cam.location = p; cam.data.lens = lens; cam.rotation_euler = (Vector(tg) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = str(OUT / f"beast_{tag}.png"); bpy.ops.render.render(write_still=True); say(tag)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "beast.blend"), compress=True); say("saved")
