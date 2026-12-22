"""Sharper monster textures at the SAME 2048 size (zaiyh 2026-12-21). meshy_to_game.py packed the UVs so loosely that only ~23% of
the picture was used (Meshy's own uses ~75%), and it baked metal parts too dark (DIFFUSE pass of a metallic material).
This packs the same mesh's UVs tightly, writes ONLY the new UVs into copies of the game + walk FBX (bones, weights and animation stay
byte for byte), and bakes colour + normal (+ the old glow texture, moved to the new layout) again from the raw Meshy model.
blender.exe -b -P rebake_sharp.py -- <monster> [raw_dir_name] [search distance, default 0.01]   -> meshy/sharp/<monster>/
Prints FIT (raw -> game distance / height, must be < 0.01), DENSITY (texels per unit) and UVERR (UV match, must be < 0.001)."""
import bpy, glob, math, os, sys
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
from io_scene_fbx import parse_fbx, encode_bin
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import uv_charts
a = sys.argv[sys.argv.index('--') + 1:]
M = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'meshy'); N = a[0]; RAWN = a[1] if len(a) > 1 else N
SPECIAL = {'coatrat': ('coatrat2', .01), 'syringler': ('syringler', .04), 'moldmunch': ('moldmunch', .04), 'reactorrex': ('reactorrex', .03)}   # other raw model / wider search
if len(a) == 1 and N in SPECIAL: a += [*SPECIAL[N]]; RAWN = a[1]
G = f'{M}/game/{N}'; OUT = f'{M}/sharp/{N}'; RES = 2048; os.makedirs(OUT, exist_ok=True)
GAME = [f for f in glob.glob(G + '/*_Meshy.fbx')][0].replace('\\', '/'); NAME = os.path.basename(GAME)[:-4]
RAW = sorted(glob.glob(f'{M}/raw/{RAWN}/*.fbx') + glob.glob(f'{M}/raw/{RAWN}/*/*.fbx'))[0].replace('\\', '/'); TEX = RAW[:-4]
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene


def load(path, name):   # one mesh in world space, no rig, rest pose
    old = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=path)
    new = [o for o in bpy.data.objects if o not in old]
    for o in new:
        if o.type == 'ARMATURE': o.data.pose_position = 'REST'
    bpy.context.view_layer.update()
    ms = [o for o in new if o.type == 'MESH']
    for o in ms:
        w = o.matrix_world.copy(); o.modifiers.clear(); o.parent = None; o.matrix_world = Matrix(); o.data.transform(w)
    one(ms[0])
    for o in ms: o.select_set(True)
    if len(ms) > 1: bpy.ops.object.join()
    ms[0].name = name; return ms[0]


def one(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o


def uvs(o, layer=None):
    q = np.empty(len(o.data.loops) * 2, 'f4'); (o.data.uv_layers[layer] if layer else o.data.uv_layers.active).data.foreach_get('uv', q); return q.reshape(-1, 2)


def pixels(path):
    im = bpy.data.images.load(path, check_existing=False); W, h = im.size; q = np.empty(W * h * 4, 'f4'); im.pixels.foreach_get(q); bpy.data.images.remove(im); return q.reshape(h, W, 4)[..., :3]


def density(o, res):
    q = uvs(o); U = A = 0.0
    for p in o.data.polygons:
        c = q[p.loop_start:p.loop_start + p.loop_total]; x, y = c[:, 0], c[:, 1]
        U += abs(float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))) / 2; A += p.area
    return round(math.sqrt(U / A) * res), round(U, 2)


# 1. new UV layout on the same mesh
lo = load(GAME, 'game'); lo.data.uv_layers.active.name = 'old'; old = uvs(lo).copy(); d0 = density(lo, 2048)
lo.data.uv_layers.new(name='new'); lo.data.uv_layers.active = lo.data.uv_layers['new']; lo.data.uv_layers['new'].active_render = True
print('CHARTS', N, uv_charts.layout(lo), flush=True); new = uvs(lo, 'new').copy()

# 2. the new UVs into copies of the FBX files; faces are matched by their old UVs (no two faces share a spot in the old layout)
tri = np.array([p.loop_start for p in lo.data.polygons]); assert all(p.loop_total == 3 for p in lo.data.polygons)
cen = old.reshape(-1, 3, 2).mean(1); kd = KDTree(len(cen)); [kd.insert((c[0], c[1], 0), i) for i, c in enumerate(cen)]; kd.balance()
ADD = {'B': 'bool', 'C': 'char', 'Z': 'int8', 'Y': 'int16', 'I': 'int32', 'L': 'int64', 'F': 'float32', 'D': 'float64', 'R': 'bytes', 'S': 'string',
       'i': 'int32_array', 'l': 'int64_array', 'f': 'float32_array', 'd': 'float64_array', 'b': 'bool_array', 'c': 'byte_array'}


def conv(e):
    n = encode_bin.FBXElem(e.id)
    for p, t in zip(e.props, e.props_type): getattr(n, 'add_' + ADD[chr(t)])(p)
    n.elems = [conv(c) for c in e.elems if c is not None]; return n


def kid(e, i): return [c for c in e.elems if c is not None and c.id == i]


def patch(src, dst, old=old, kd=kd):
    root, ver = parse_fbx.parse(src); done = 0; err = 0.0; far = 0
    for g in kid(kid(root, b'Objects')[0], b'Geometry'):
        for L in kid(g, b'LayerElementUV')[:1]:
            u, ix = kid(L, b'UV')[0], kid(L, b'UVIndex')
            q = np.array(u.props[0], 'f8').reshape(-1, 2); q = q[np.array(ix[0].props[0])] if ix else q
            pv = np.array(kid(g, b'PolygonVertexIndex')[0].props[0]); assert len(pv) == len(q) and (pv[2::3] < 0).all() and (pv < 0).sum() * 3 == len(pv)
            f = q.reshape(-1, 3, 2); r = np.empty_like(f); at = 0
            for k in range(len(f)):
                # same place in the file first; the search by old UV mixes faces up where the old layout overlaps (Valerie's wing, 2026-12-22)
                if at < len(cen) and np.abs(f[k] - old[at * 3:at * 3 + 3]).max() < 1e-4: j = at; at += 1   # Blender drops empty faces, so count its own
                else: assert kd, f'{src}: faces in another order'; c = f[k].mean(0); _, j, _ = kd.find((c[0], c[1], 0)); far += 1
                o, w = old[j * 3:j * 3 + 3], new[j * 3:j * 3 + 3]
                D = np.abs(f[k][:, None] - o[None]).max(2); m = D.argmin(1); err = max(err, float(D.min(1).max())); r[k] = w[m]
            u.props[0] = r.reshape(-1); ix[0].props[0] = np.arange(len(q), dtype='i4'); done += len(f)
    encode_bin.write(dst, conv(root), ver); print('UVERR', N, os.path.basename(src), 'faces', done, 'of', len(cen), 'err', round(err, 6), 'searched', far, flush=True)


encode_orig = encode_bin.FBXElem.add_float64_array
encode_bin.FBXElem.add_float64_array = lambda s, d: encode_orig(s, np.asarray(d, 'f8').ravel()) if isinstance(d, np.ndarray) else encode_orig(s, d)
PREV = f'{OUT}/{NAME}.fbx'; prev = None; w2 = f'{OUT}/{NAME}_Walk.fbx'
if os.path.exists(PREV):   # the files this run replaces: scored below, and a walk rigged from them (Meshy rig) still has their layout
    o = load(PREV, 'prev'); prev = uvs(o).copy() if len(o.data.polygons) == len(lo.data.polygons) else None; bpy.data.objects.remove(o)
    if prev is not None: ppx = pixels(f'{OUT}/{NAME}_color.png')
    if prev is not None and os.path.exists(w2) and not os.path.exists(f'{G}/{NAME}_Walk.fbx'): patch(w2, w2, prev, None)
patch(GAME, f'{OUT}/{NAME}.fbx')
w = f'{G}/{NAME}_Walk.fbx'
if os.path.exists(w): patch(w, f'{OUT}/{NAME}_Walk.fbx')

# 3. bake from the raw model
hi = load(RAW, 'high'); bx = lambda o: [Vector(f(v.co[i] for v in o.data.vertices) for i in range(3)) for f in (min, max)]
l0, l1 = bx(lo); h0, h1 = bx(hi); H = l1.z - l0.z; s = H / (h1.z - h0.z)
hi.data.transform(Matrix.Translation((0, 0, l0.z - h0.z * s)) @ Matrix.Scale(s, 4))
tree = BVHTree.FromPolygons([v.co for v in lo.data.vertices], [p.vertices for p in lo.data.polygons])
pts = [v.co.copy() for v in list(hi.data.vertices)[::max(1, len(hi.data.vertices) // 3000)]]
fit = min((sum(tree.find_nearest(Matrix.Rotation(math.radians(d), 3, 'Z') @ p)[3] for p in pts) / len(pts) / H, d) for d in range(0, 360, 90))
mv = Vector((0, 0, 0))
if fit[0] > .01:   # turned by another angle (lampgrub): match the footprint centres, coarse search then 1 degree steps
    c0 = (l0 + l1) / 2

    def at(d):
        q = [Matrix.Rotation(math.radians(d), 3, 'Z') @ p for p in pts]; t = Vector([c0[i] - (min(p[i] for p in q) + max(p[i] for p in q)) / 2 for i in (0, 1)] + [0])
        return sum(tree.find_nearest(p + t)[3] for p in q) / len(q) / H, d, t
    b = min((at(d) for d in range(0, 360, 6)), key=lambda q: q[0]); fit = min((at(b[1] + d) for d in range(-6, 7)), key=lambda q: q[0]); mv = fit[2]
hi.data.transform(Matrix.Translation(mv) @ Matrix.Rotation(math.radians(fit[1]), 4, 'Z'))
if fit[0] > .01: sys.exit(f'NOFIT {N} {fit[0]:.4f} rot {fit[1]}: this raw model is not the one the game model was made from')
raw = bpy.data.images.load(TEX + '.png')
print('FIT', N, round(fit[0], 4), 'rot', fit[1], '| DENSITY raw', density(hi, raw.size[0]), 'old', d0, 'new', density(lo, RES), flush=True)


def mat(o, name, col, nor, uv=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; o.data.materials.clear(); o.data.materials.append(m)
    o.data.polygons.foreach_set('material_index', [0] * len(o.data.polygons))
    n = m.node_tree; b = n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.6
    c = n.nodes.new('ShaderNodeTexImage'); c.image = col; n.links.new(c.outputs['Color'], b.inputs['Base Color'])
    t = n.nodes.new('ShaderNodeTexImage'); t.image = nor; nor.colorspace_settings.name = 'Non-Color'
    k = n.nodes.new('ShaderNodeNormalMap'); n.links.new(t.outputs['Color'], k.inputs['Color']); n.links.new(k.outputs['Normal'], b.inputs['Normal'])


mat(hi, 'hi', raw, bpy.data.images.load(TEX + '_normal.png'))
lm = bpy.data.materials.new('lo'); lm.use_nodes = True; lo.data.materials.clear(); lo.data.materials.append(lm); nt = lm.node_tree
lo.data.polygons.foreach_set('material_index', [0] * len(lo.data.polygons))
tgt = nt.nodes.new('ShaderNodeTexImage'); nt.nodes.active = tgt
pr = bpy.context.preferences.addons['cycles'].preferences
for dt in ('OPTIX', 'CUDA'):
    try: pr.compute_device_type = dt; pr.get_devices(); [setattr(d, 'use', True) for d in pr.devices]; break
    except TypeError: pass
S.render.engine = 'CYCLES'; S.cycles.device = 'GPU'; S.cycles.samples = 8; bk = S.render.bake; bk.margin = 16
CAGES = [float(x) for x in str(a[2] if len(a) > 2 else 0.01).split(',')]


def bake(kind, tag, **k):
    img = bpy.data.images.new(f'{NAME}_{tag}', RES, RES)
    if kind == 'NORMAL': img.colorspace_settings.name = 'Non-Color'
    tgt.image = img; bpy.ops.object.bake(type=kind, **k)
    img.filepath_raw = f'{OUT}/{NAME}_{tag}.png'; img.file_format = 'PNG'; img.save()




def scraps(uv, px, n=20000):
    """% of the surface whose colour is not the colour of the raw model's nearest surface (scraps from another part of the model)."""
    rng = np.random.default_rng(1); V = np.array([v.co for v in lo.data.vertices]); F = np.array([p.vertices[:] for p in lo.data.polygons]); A = np.array([p.area for p in lo.data.polygons]); f = rng.choice(len(F), n, p=A / A.sum())
    b = rng.dirichlet((2, 2, 2), n); P = np.einsum('ij,ijk->ik', b, V[F[f]]); t = np.einsum('ij,ijk->ik', b, uv.reshape(-1, 3, 2)[f]); at = lambda im, t: im[(t[:, 1] % 1 * im.shape[0]).astype(int) % im.shape[0], (t[:, 0] % 1 * im.shape[1]).astype(int) % im.shape[1]]
    q = np.array([near(p) for p in P]); return round(100 * float((np.abs(at(px, t) - at(rpx, q)).max(1) > .3).mean()), 2)


hi.data.calc_loop_triangles(); HT = np.array([t.loops[:] for t in hi.data.loop_triangles]); HV = np.array([t.vertices[:] for t in hi.data.loop_triangles]); hv = np.array([v.co for v in hi.data.vertices]); huv = uvs(hi); hb = BVHTree.FromPolygons(hv.tolist(), HV.tolist()); rpx = pixels(TEX + '.png')


def near(p):
    loc, _, f, _ = hb.find_nearest(Vector(p)); a, b, c = hv[HV[f]]; e0, e1, e2 = b - a, c - a, np.array(loc) - a; A, B, C, D, E = e0 @ e0, e0 @ e1, e1 @ e1, e2 @ e0, e2 @ e1; d = A * C - B * B
    g, h = ((C * D - B * E) / d, (A * E - B * D) / d) if d > 1e-20 else (0., 0.); return (1 - g - h) * huv[HT[f, 0]] + g * huv[HT[f, 1]] + h * huv[HT[f, 2]]


def backwards(px, n=60000):
    """% of the surface whose bump points into the model (grey patches in game)."""
    rng = np.random.default_rng(1); A = np.array([p.area for p in lo.data.polygons]); f = rng.choice(len(A), n, p=A / A.sum()); t = np.einsum('ij,ijk->ik', rng.dirichlet((2, 2, 2), n), uvs(lo, 'new').reshape(-1, 3, 2)[f])
    return round(100 * float((px[(t[:, 1] % 1 * RES).astype(int) % RES, (t[:, 0] % 1 * RES).astype(int) % RES, 2] < .5).mean()), 2)


# several search distances can be given (0.002,0.005,0.01): the one with the least wrong colour + backwards bump is kept
tries = []
for cage in CAGES + ([None] if len(CAGES) > 1 else []):
    if cage is None: cage = min(tries, key=lambda t: t[1] + t[2])[0]; print('CAGES', N, tries, 'kept', cage, flush=True)
    if cage != getattr(bk, 'cage_extrusion', None) or not tries or abs(tries[-1][0] - cage) > 1e-9:
        bk.cage_extrusion = cage; bk.max_ray_distance = max(0.08, cage * 2.5); one(lo); hi.select_set(True); bk.use_selected_to_active = True
        for k in ('color', 'normal'):
            if f'{NAME}_{k}' in bpy.data.images: bpy.data.images.remove(bpy.data.images[f'{NAME}_{k}'])
        bake('DIFFUSE', 'color', pass_filter={'COLOR'}); bake('NORMAL', 'normal', normal_space='TANGENT')
    if len(tries) < len(CAGES): tries.append((cage, scraps(uvs(lo, 'new'), pixels(f'{OUT}/{NAME}_color.png')), backwards(pixels(f'{OUT}/{NAME}_normal.png'))))
print('SCRAPS', N, 'before', scraps(prev, ppx) if prev is not None else None, 'after', min(tries, key=lambda t: t[1] + t[2]), flush=True)
em = f'{G}/{NAME}_emissive.png'
if os.path.exists(em):
    e = nt.nodes.new('ShaderNodeTexImage'); e.image = bpy.data.images.load(em); um = nt.nodes.new('ShaderNodeUVMap'); um.uv_map = 'old'
    nt.links.new(um.outputs['UV'], e.inputs['Vector']); x = nt.nodes.new('ShaderNodeEmission'); nt.links.new(e.outputs['Color'], x.inputs['Color'])
    nt.links.new(x.outputs['Emission'], nt.nodes['Material Output'].inputs['Surface']); nt.nodes.active = tgt
    one(lo); bk.use_selected_to_active = False; bake('EMIT', 'emissive')

# 4. picture: raw | game now | new files, loaded back from disk
L = lambda p: bpy.data.images.load(p); hi.hide_render = lo.hide_render = True
o1 = load(GAME, 'a'); o2 = load(f'{OUT}/{NAME}.fbx', 'b')
for o, d in ((o1, G), (o2, OUT)): mat(o, 'm', L(f'{d}/{NAME}_color.png'), L(f'{d}/{NAME}_normal.png'))
S.render.engine = 'BLENDER_EEVEE'; S.render.resolution_x = S.render.resolution_y = 700; S.render.image_settings.file_format = 'JPEG'
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; S.world.node_tree.nodes['Background'].inputs['Color'].default_value = (.55, .57, .62, 1)
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sun.data.energy = 3; sun.rotation_euler = (math.radians(50), 0, math.radians(-30)); S.collection.objects.link(sun)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); cam.data.type = 'ORTHO'; S.collection.objects.link(cam); S.camera = cam; cam.rotation_euler = (math.radians(90), 0, 0)
wd = max(H, l1.x - l0.x) * 1.05
for tag, o in (('raw', hi), ('old', o1), ('new', o2)):
    for q in (hi, lo, o1, o2): q.hide_render = q is not o
    for v, sc, z in (('full', wd, .5), ('close', H * .42, .62)):
        cam.data.ortho_scale = sc; cam.location = (0, l0.y - 5, l0.z + H * z)
        S.render.filepath = f'{OUT}/cmp_{v}_{tag}.jpg'; bpy.ops.render.render(write_still=True)
print('DONE', N, flush=True)
