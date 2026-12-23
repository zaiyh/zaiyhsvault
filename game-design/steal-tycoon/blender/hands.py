"""The four shop hands (zaiyh 2026-12-22): Frozen, Void, Demon, Spiral. Same slapping paw as SM_SlapPaw, but each gets its own
2048 colour + glow map painted in 3D (by position, so no seams), its own claws and its own extra pieces.
blender.exe -b -P hands.py -- <SM_SlapPaw.fbx> <raw_dir> <out_dir> [Name ...]
-> SM_Hand_<Name>.fbx (slots Skin, Bits), T_Hand_<Name>_C/_E.png, T_HandBits_<Name>_C/_E.png, prev_<Name>.png"""
import bpy, bmesh, sys, os, math, numpy as np
from mathutils import Vector, Matrix
FBX, RAW, OUT, *ONLY = sys.argv[sys.argv.index('--') + 1:]; os.makedirs(OUT, exist_ok=True); N = 2048
rng = np.random.default_rng(7)

def load(p, raw=False):
    im = bpy.data.images.load(p); im.colorspace_settings.name = 'Non-Color'; im.scale(N, N)
    a = np.empty(N * N * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(N, N, 4)[..., :3]
def save(name, a, size=None):
    h, w = a.shape[:2]; im = bpy.data.images.new(name, w, h); im.colorspace_settings.name = 'sRGB'
    b = np.ones((h, w, 4), np.float32); b[..., :3] = np.clip(a if a.ndim == 3 else a[..., None], 0, 1); im.pixels.foreach_set(b.ravel())
    im.filepath_raw = f'{OUT}/{name}.png'; im.file_format = 'PNG'; im.save(); return im
smooth = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def noise(p, s, seed=0):   # 3D value noise
    q = p * s + seed * 17.3; i = np.floor(q).astype(np.int64); f = q - i; f = f * f * (3 - 2 * f); out = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                h = ((i[..., 0] + dx) * 73856093 ^ (i[..., 1] + dy) * 19349663 ^ (i[..., 2] + dz) * 83492791) & 0xffffff
                h = ((h * 1103515245 + 12345) >> 8 & 0xffff) / 65535.0
                out = out + h * (f[..., 0] if dx else 1 - f[..., 0]) * (f[..., 1] if dy else 1 - f[..., 1]) * (f[..., 2] if dz else 1 - f[..., 2])
    return out
def fbm(p, s, o=4, seed=0): return sum(noise(p, s * 2 ** k, seed + k) * .5 ** k for k in range(o)) / sum(.5 ** k for k in range(o))
def cells(p, s, seed=0):   # distance to the nearest and second nearest cell point
    q = p * s; i = np.floor(q).astype(np.int64); d1 = np.full(q.shape[:-1], 9.0); d2 = d1.copy()
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1):
                c = i + (dx, dy, dz); h = (c[..., 0] * 73856093 ^ c[..., 1] * 19349663 ^ c[..., 2] * 83492791) + seed * 7919
                r = np.stack([((h * m >> 7) & 0xffff) / 65535.0 for m in (1103515245, 69069, 1664525)], -1)
                d = np.linalg.norm(c + r - q, axis=-1); m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); d1 = np.where(m, d, d1)
    return d1, d2
mix = lambda a, b, t: a + (np.asarray(b, np.float32) - a) * t[..., None]
def ramp(t, stops):
    t = np.clip(t, 0, 1); xs = [s[0] for s in stops]; return np.stack([np.interp(t, xs, [s[1][k] for s in stops]) for k in range(3)], -1)
C = lambda h: tuple(int(h[k:k + 2], 16) / 255 for k in (0, 2, 4))

def fresh():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=FBX)
    o = [x for x in bpy.data.objects if x.type == 'MESH'][0]; bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); return o

o = fresh(); me = o.data; V = np.array([v.co[:] for v in me.vertices]); print('PAW', len(V), V.min(0).round(3), V.max(0).round(3))
base = load(RAW + '/slap_paw.png'); uv = np.array([l.uv[:] for l in me.uv_layers.active.data])
pos = np.zeros((N, N, 3)); nor = np.zeros((N, N, 3)); got = np.zeros((N, N), bool); VN = np.array([v.normal[:] for v in me.vertices])
for tol in (.6, 1e-6):   # edge bleed first, then exact
    for p in me.polygons:
        t = uv[list(p.loop_indices)] * N; ids = list(p.vertices)
        x0, y0 = np.floor(t.min(0) - 3).astype(int); x1, y1 = np.ceil(t.max(0) + 3).astype(int); X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); a, b, c = t
        d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if abs(d) < 1e-9: continue
        w0 = ((b[1] - c[1]) * (X - c[0]) + (c[0] - b[0]) * (Y - c[1])) / d; w1 = ((c[1] - a[1]) * (X - c[0]) + (a[0] - c[0]) * (Y - c[1])) / d; w2 = 1 - w0 - w1
        m = (w0 > -tol) & (w1 > -tol) & (w2 > -tol); yy, xx = (Y[m] - .5).astype(int) % N, (X[m] - .5).astype(int) % N
        if tol > .1:
            k = ~got[yy, xx]; yy, xx = yy[k], xx[k]; w = np.stack([w0[m][k], w1[m][k], w2[m][k]], 1)
        else: w = np.stack([w0[m], w1[m], w2[m]], 1)
        pos[yy, xx] = w @ V[ids]; nor[yy, xx] = w @ VN[ids]; got[yy, xx] = True
print('covered', got.mean().round(3))
mx, mn = base.max(-1), base.min(-1); sat = (mx - mn) / np.maximum(mx, 1e-3); R, G, B = base[..., 0], base[..., 1], base[..., 2]
claw = smooth(.42, .30, sat) * smooth(.45, .6, mx); cuff = smooth(.02, .12, np.minimum(R, B) - G) * (1 - claw); skin = np.clip(1 - claw - cuff, 0, 1)
lum = base @ np.array([.3, .59, .11]); shade = np.clip(lum / np.where(cuff > .5, .24, np.where(claw > .5, .80, .52)), .25, 1.5)   # folds and highlights of the original paint
lo = V.min(0); hi = V.max(0); size = hi - lo; along = (pos[..., 0] - lo[0]) / size[0]   # 0 wrist .. 1 claw tips
veil = lambda col, k=.55: col * (1 - k + k * shade)[..., None]

def bits_strip(stops, emit, seed=1, grain=.12):   # 512 texture for the extra pieces: v runs root -> tip
    y = np.linspace(0, 1, 512)[:, None].repeat(512, 1); x = np.linspace(0, 1, 512)[None].repeat(512, 0)
    n = fbm(np.stack([x * 6, y * 14, x * 0], -1), 1.0, 4, seed); c = ramp(y + (n - .5) * .25, stops) * (1 - grain + 2 * grain * n)[..., None]
    return c, np.clip(np.interp(y, [s[0] for s in emit], [s[1] for s in emit]) * (.6 + .8 * n), 0, 1)
class Bits:
    def __init__(s): s.bm = bmesh.new(); s.uv = s.bm.loops.layers.uv.new('UVMap')
    def tube(s, pts, rad, sides=8, tip=True, twist=0.0, squash=1.0):   # rings along pts (Vectors), radius per point
        rings = []; n = len(pts); up = Vector((0, 0, 1))
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); a = d.cross(up if abs(d.dot(up)) < .95 else Vector((0, 1, 0))).normalized(); b = d.cross(a)
            rings.append([s.bm.verts.new(p + (a * math.cos(t) + b * math.sin(t) * squash) * rad[i]) for t in [2 * math.pi * k / sides + twist * i for k in range(sides)]])
        for i in range(n - 1):
            for k in range(sides):
                f = s.bm.faces.new([rings[i][k], rings[i][(k + 1) % sides], rings[i + 1][(k + 1) % sides], rings[i + 1][k]]); f.smooth = sides > 6
                for l, (uu, vv) in zip(f.loops, ((k, i), (k + 1, i), (k + 1, i + 1), (k, i + 1))): l[s.uv].uv = (uu / sides, vv / (n - 1) * .98 + .01)
        for r, vv in ((rings[0], .01), (rings[-1], .99)):
            f = s.bm.faces.new(r)
            for l in f.loops: l[s.uv].uv = (.5, vv)
    def spike(s, at, d, L, r, sides=6, bend=Vector((0, 0, 0)), seg=6, crystal=False):
        d = d.normalized(); ts = (0, .72, 1) if crystal else [k / seg for k in range(seg + 1)]
        s.tube([at + d * L * t + bend * L * t * t for t in ts], [r * (1, 1.12, .04)[k] if crystal else r * max(.03, (1 - t) ** .8) for k, t in enumerate(ts)], sides)
    def done(s, ob):
        bmesh.ops.recalc_face_normals(s.bm, faces=s.bm.faces); m = bpy.data.meshes.new('b'); s.bm.to_mesh(m); b = bpy.data.objects.new('Bits', m); bpy.context.scene.collection.objects.link(b)
        for u in list(b.data.uv_layers): u.name = ob.data.uv_layers.active.name
        return b
def surf(x, z, side):   # point and normal of the paw's surface at (x, z) on the y side (+1/-1)
    hit, p, n, _ = o.ray_cast(Vector((x, side * 5, z)), Vector((0, -side, 0))); return (p, n) if hit else (None, None)
def claws_out(k, bend=0.0):   # longer claws: push claw vertices away from their finger's claw root
    me = o.data; u = me.uv_layers.active.data; cl = np.zeros(len(me.vertices)); cn = cl.copy()
    for l in me.loops: t = u[l.index].uv; cl[l.vertex_index] += claw[int(t[1] * N) % N, int(t[0] * N) % N]; cn[l.vertex_index] += 1
    cl /= np.maximum(cn, 1); co = np.array([v.co[:] for v in me.vertices]); idx = np.where((cl > .5) & (co[:, 0] > lo[0] + .3 * size[0]))[0]; left = set(idx)
    while left:
        s = co[next(iter(left))]; g = np.array([i for i in left if np.linalg.norm(co[i] - s) < .16 * size[0]]); left -= set(g)
        root = co[g].mean(0); thumb = root[2] > lo[2] + .78 * size[2]; d = np.array((0.15, 0, 1.0)) if thumb else np.array((1.0, 0, 0)); a = (co[g] - root) @ d; a -= a.min()
        for i, q in zip(g, a): me.vertices[i].co = Vector(co[i] + d * q * k)

def look(name):
    global o
    p = pos; bit = Bits(); side = BACK; cx = lo[0] + .40 * size[0]; cz = lo[2] + .42 * size[2]; S = size[0]
    if name == 'Frozen':
        f = fbm(p, 9 / S, 4); d1, d2 = cells(p, 9 / S, 3); crack = smooth(.07, .0, d2 - d1); frost = smooth(.35, .9, nor[..., 2] * .6 + f)
        ice = ramp(.35 * f + .75 * shade - .22, [(0, C('0a3f8f')), (.35, C('1f86d8')), (.65, C('6fd0ff')), (1, C('e8fbff'))])
        col = mix(ice, C('f4fdff'), np.clip(crack * .55 + frost * .55, 0, 1)); col = mix(col, veil(ramp(f, [(0, C('16337a')), (1, C('3c6fd0'))])), cuff * .9); col = mix(col, ramp(shade - .3, [(0, C('7fd8ff')), (1, C('ffffff'))]), claw)
        em = np.clip(crack * .5 + claw * .15 + .06, 0, 1); emc = C('7fdcff')
        for k in range(17):
            x = cx + rng.uniform(-.17, .24) * S; z = cz + rng.uniform(-.24, .2) * S; q, n = surf(x, z, side)
            if q: L = rng.uniform(.09, .24) * S * (1.25 if abs(x - cx) < .1 * S else .8); bit.spike(q - n * .03 * S, n + Vector(rng.uniform(-.45, .45, 3)), L, L * .17, 6, crystal=True)
        for k in range(12):
            a = 2 * math.pi * k / 12; c = Vector((lo[0] + .13 * S, (lo[1] + hi[1]) / 2, WZ)); d = Vector((0, math.cos(a), math.sin(a))); hit, q, n, _ = o.ray_cast(c + d * S, -d)
            if hit: bit.spike(q - d * .02 * S, d + Vector((-.5, 0, 0)), rng.uniform(.08, .15) * S, .02 * S, 6, crystal=True)
        strip = ([(0, C('2f8fe0')), (.5, C('8fe0ff')), (1, C('ffffff'))], [(0, .12), (.6, .2), (1, .55)])
    if name == 'Void':
        f = fbm(p, 5 / S, 5); g = fbm(p + f[..., None] * .25 * S, 6 / S, 4, 9); d1, d2 = cells(p + (g[..., None] - .5) * .12 * S, 5.5 / S, 5); vein = smooth(.075, .012, d2 - d1)
        col = veil(ramp(g, [(0, C('07030f')), (.4, C('170a33')), (.62, C('43157d')), (.8, C('8a2be0')), (1, C('3fe0ff'))]), .45); s1, _ = cells(p, 46 / S, 11); star = smooth(.14, .05, s1) * (noise(p, 40 / S, 3) > .45)
        col = mix(col, C('d58cff'), vein); col = mix(col, (1, 1, 1), star * .95); col = mix(col, veil(ramp(f, [(0, C('0b0716')), (1, C('2a1a52'))])), cuff * .8)
        col = mix(col, ramp(shade - .3, [(0, C('35e0ff')), (1, C('e6fdff'))]), claw); em = np.clip(vein * .95 + star + smooth(.6, .85, g) * .55 + claw * .7, 0, 1); emc = C('b45cff')
        c = surf(cx, cz, side)[0] + Vector((0, side * .13 * S, 0))       # a small black hole hangs over the back of the hand
        ring = lambda R, r, tilt, n=44: bit.tube([c + Matrix.Rotation(tilt, 3, 'X') @ Vector((math.cos(t) * R, 0, math.sin(t) * R)) for t in [2 * math.pi * k / n for k in range(n + 1)]], [r * (.55 + .45 * math.sin(k * .43)) for k in range(n + 1)], 8, squash=.35)
        bmesh.ops.create_uvsphere(bit.bm, u_segments=24, v_segments=14, radius=.052 * S, matrix=Matrix.Translation(c))
        for fa in bit.bm.faces:
            fa.smooth = True
            for l in fa.loops: l[bit.uv].uv = (.5, .02)
        ring(.105 * S, .022 * S, .5 * side); ring(.15 * S, .011 * S, -.55 * side)
        for k in range(14):                                               # broken shards circling the wrist
            a = 2 * math.pi * k / 14 + .2; d = Vector((.1, math.cos(a), math.sin(a))); q = Vector((lo[0] + (.06 + .05 * (k % 3)) * S, (lo[1] + hi[1]) / 2, WZ)) + d * rng.uniform(.235, .30) * S
            L = rng.uniform(.05, .11) * S; e = Vector(rng.normal(size=3)).normalized(); bit.tube([q - e * L * .5, q, q + e * L * .5], [.002 * S, L * .28, .002 * S], 5)
        strip = ([(0, C('020104')), (.12, C('0a0418')), (.5, C('7a22d8')), (1, C('5cf0ff'))], [(0, 0), (.1, .02), (.45, .8), (1, 1)])
    if name == 'Demon':
        f = fbm(p, 7 / S, 5); d1, d2 = cells(p + (f[..., None] - .5) * .14 * S, 6 / S, 2); crack = smooth(.10, .015, d2 - d1) * smooth(.30, .55, fbm(p, 3 / S, 3, 5)); scale1, scale2 = cells(p, 24 / S, 8)
        col = veil(ramp(.7 * f + .3 * shade, [(0, C('3a0206')), (.45, C('9d0c12')), (.75, C('e02a1c')), (1, C('ff6a3a'))]), .6) * (.78 + .22 * smooth(.0, .18, scale2 - scale1))[..., None]
        tips = smooth(.62, .95, along); col = mix(col, veil(ramp(f, [(0, C('0a0506')), (1, C('2a0d10'))])), tips * .75); col = mix(col, ramp(crack, [(0, C('ff3a00')), (1, C('ffe27a'))]), crack)
        col = mix(col, veil(ramp(f, [(0, C('120a0c')), (1, C('3a2226'))])), cuff * .95); col = mix(col, ramp(shade - .25, [(0, C('050405')), (.7, C('2b2226')), (1, C('8f7f85'))]), claw); em = np.clip(crack, 0, 1); emc = C('ff5a10')
        claws_out(.75)
        for x, z, L in ((.50, .66, .20), (.55, .47, .25), (.52, .29, .20), (.40, .56, .15), (.41, .36, .16), (.29, .46, .12)):   # knuckle horns, swept back
            q, n = surf(lo[0] + x * S, lo[2] + z * size[2], side)
            if q: bit.spike(q - n * .03 * S, n + Vector((.25, 0, 0)), L * S, .040 * S, 10, Vector((-.85, 0, .12)), 9)
        for k in range(11):                                               # spiked wrist
            a = 2 * math.pi * k / 11; c = Vector((lo[0] + .14 * S, (lo[1] + hi[1]) / 2, WZ)); d = Vector((0, math.cos(a), math.sin(a))); hit, q, n, _ = o.ray_cast(c + d * S, -d)
            if hit: bit.spike(q - d * .02 * S, d + Vector((-.25, 0, 0)), .12 * S, .026 * S, 8, Vector((-.4, 0, 0)), 6)
        strip = ([(0, C('5a1008')), (.25, C('1c0f12')), (.75, C('3a2a2e')), (1, C('d8c4a8'))], [(0, .9), (.12, .35), (.25, 0), (1, 0)])
    if name == 'Spiral':
        ctr = np.array(surf(cx, cz, side)[0]); dx = (p[..., 0] - ctr[0]) / S; dz = (p[..., 2] - ctr[2]) / S; r = np.hypot(dx, dz) + 1e-4; ang = np.arctan2(dz, dx); f = fbm(p, 6 / S, 4)
        w = np.sin(ang * 2 - np.log(r * 14 + .35) * 7.5); gold = smooth(.45, .62, w); edge = smooth(.25, .45, w) - gold
        col = veil(ramp(f * .5 + .5 * (w * .5 + .5), [(0, C('1d0640')), (.4, C('5a12b0')), (.7, C('b01fd8')), (1, C('ff5ad0'))]), .5); col = mix(col, C('2a0650'), np.clip(edge, 0, 1) * .8)
        gd = ramp(.55 * shade + .45 * f - .1, [(0, C('8a4a04')), (.45, C('f0a818')), (.8, C('ffe27a')), (1, C('fffbe0'))]); col = mix(col, gd, gold); col = mix(col, veil(ramp(f, [(0, C('3a0a78')), (1, C('8a2ae0'))])), cuff * .9)
        col = mix(col, gd, claw); s1, _ = cells(p, 40 / S, 11); star = smooth(.12, .04, s1) * (noise(p, 30 / S, 3) > .5) * (1 - gold); col = mix(col, (1, .95, 1), star); em = np.clip(gold * .38 + star + claw * .3, 0, 1); emc = C('ffc845')
        claws_out(.25)
        for sd in (1, -1):                                                    # raised gold ridge along both painted arms, front and palm
            for arm in (0, math.pi):
                pts = []
                for k in range(64):
                    rr = .016 + .185 * k / 63; an = (math.pi / 2 + math.log(rr * 14 + .35) * 7.5) / 2 + arm; q, nn = surf(ctr[0] + math.cos(an) * rr * S, ctr[2] + math.sin(an) * rr * S, sd)
                    if not q or (pts and (q - pts[-1]).length > .05 * S): break
                    pts.append(q + nn * .006 * S)
                if len(pts) > 8: bit.tube(pts, [(.004 + .013 * math.sin(math.pi * min(.97, .06 + .94 * k / (len(pts) - 1)))) * S for k in range(len(pts))], 8)
        yc = (lo[1] + hi[1]) / 2; pts = []                                    # golden coil wound tight round the wrist
        for k in range(121):
            tt = k / 120; x = lo[0] + (.035 + .20 * tt) * S; d = Vector((0, math.cos(tt * 19), math.sin(tt * 19))); hit, q, nn, _ = o.ray_cast(Vector((x, yc, WZ)) + d * S, -d)
            if hit: pts.append(q + d * .012 * S)
        for _ in range(5): pts = [pts[0]] + [(pts[k - 1] + pts[k] * 2 + pts[k + 1]) / 4 for k in range(1, len(pts) - 1)] + [pts[-1]]
        bit.tube(pts, [(.006 + .019 * math.sin(math.pi * min(1, .1 + .85 * k / (len(pts) - 1)))) * S for k in range(len(pts))], 10)
        strip = ([(0, C('b86a08')), (.35, C('ffc93a')), (.7, C('fff0a0')), (1, C('ffe27a'))], [(0, .25), (.7, .4), (1, .8)])
    save(f'T_Hand_{name}_C', np.where(got[..., None], col, col[got].mean(0))); E1 = save(f'T_Hand_{name}_E', np.clip(em, 0, 1)[..., None] * np.array(emc))
    bc, be = bits_strip(*strip); save(f'T_HandBits_{name}_C', bc); save(f'T_HandBits_{name}_E', be[..., None] * bc)
    b = bit.done(o); mats = []
    for sl, pre in (('Skin', 'T_Hand_'), ('Bits', 'T_HandBits_')):
        m = bpy.data.materials.new(sl); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value = .3
        for suf, inp in (('_C', 'Base Color'), ('_E', 'Emission Color')):
            t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{OUT}/{pre}{name}{suf}.png', check_existing=False); nt.links.new(t.outputs[0], bs.inputs[inp])
        bs.inputs['Emission Strength'].default_value = 1.6; mats.append(m)
    o.data.materials.clear(); o.data.materials.append(mats[0]); b.data.materials.append(mats[1]); print(name, 'tris', sum(len(q.vertices) - 2 for q in o.data.polygons), '+ bits', sum(len(q.vertices) - 2 for q in b.data.polygons))
    bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.join(); o.name = 'SM_Hand_' + name
    bpy.ops.export_scene.fbx(filepath=f'{OUT}/SM_Hand_{name}.fbx', use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS', mesh_smooth_type='FACE', bake_anim=False, path_mode='STRIP')
    sc = bpy.context.scene; sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (.32, .36, .46, 1)
    for e, r in ((3.2, (.7, side * -.5, .3)), (1.2, (1.2, side * .9, 2.2))): l = bpy.data.lights.new('s', 'SUN'); l.energy = e; q = bpy.data.objects.new('s', l); q.rotation_euler = r; sc.collection.objects.link(q)
    cam = bpy.data.cameras.new('c'); cam.angle = math.radians(32); c = bpy.data.objects.new('c', cam); sc.collection.objects.link(c); sc.camera = c; mid = Vector((lo + hi) / 2)
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 24; sc.render.resolution_x = sc.render.resolution_y = 620; sc.view_settings.view_transform = 'Standard'; sc.render.film_transparent = True
    for tag, v in (('back', Vector((.35, side * 2.4, .55))), ('palm', Vector((-.4, side * -2.4, .3)))):
        c.location = mid + v.normalized() * 2.35 * S; c.rotation_euler = (mid - c.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = f'{OUT}/prev_{name}_{tag}.png'; bpy.ops.render.render(write_still=True)
BACK = -1; WZ = float(V[V[:, 0] < lo[0] + .18 * size[0]][:, 2].mean())
for nm in (ONLY or ['Frozen', 'Void', 'Demon', 'Spiral']):
    o = fresh(); look(nm); print('HAND', nm, 'done')
