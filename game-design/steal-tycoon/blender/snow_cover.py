"""SM_SnowCover: all the snow of the DEEP FREEZE event as one mesh in level coordinates (zaiyh 2026-12-23 "start the winter event").
Ground sheet at z 1155 (paths 1158, pads 1162 and the belt 1172 stick out of it), drifts against walls, labs and the belt's kerb,
puffy caps draped over every stall, machine, wall, lab roof and skyline roof, icicles on the labs' front edge.
Slot 0 = snow, 1 = ice. Needs blender/out/snow/places.json (uefn/build_winter.py PART 'measure'). Run: blender -b -P blender/snow_cover.py"""
import bpy, bmesh, json, math, os, random
import numpy as np
from mathutils import Vector, Quaternion, Matrix
from mathutils.bvhtree import BVHTree
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out').replace('\\', '/'); D = json.load(open(OUT + '/snow/places.json')); random.seed(4); rng = np.random.default_rng(4)
Z0 = 1155.0
# mesh: file, grid step (cm, model space), snow depth (cm, world), lowest z that gets snow (model space), triangles to keep per copy
CAPS = {'SM_LabPodGlass': ('labpod_stairs/SM_LabPod', 30, 15, 700, 1500), 
        'SM_GearStall': ('gear_stall/SM_GearStall', 11, 9, 230, 900), 'SM_ShopStore': ('crisp/SM_LabStoreStall', 13, 10, 262, 1100), 'SM_RebirthShop': ('rebirth_shop/SM_RebirthShop', 9, 9, 260, 800),
        'SM_KeypadStand': ('crisp/SM_KeypadStand', 9, 7, 330, 90), 'SM_WheelStand': ('stands/SM_WheelStand', 15, 7, 60, 350), 'SM_FuseMachine': ('fuse_machine/SM_FuseMachine', 14, 7, 60, 450), 'SM_WavePortal': ('wave_portal/SM_WavePortal', 13, 7, 60, 400),
        'SM_StarGate': ('star_gate/SM_StarGate', 24, 7, 60, 400), 'SM_TheMachine': ('props/SM_TheMachine', 26, 18, 500, 700), 'SM_BeltEnd': ('beltend/SM_BeltEnd', 28, 14, 300, 400),
        'SM_SkylineA': ('skyline/SM_SkylineA', 45, 24, 700, 500), 'SM_SkylineB': ('skyline/SM_SkylineB', 45, 24, 700, 500), 'SM_SkylineC': ('skyline/SM_SkylineC', 45, 24, 700, 500), 'SM_BorderPillar': ('border/SM_BorderPillar', 15, 12, 900, 60)}
for n in {a['mesh'] for a in D['actors']}:
    if n.startswith('SM_BorderWall_'): CAPS[n] = ('border/' + n, (50, 11), 13, 900, 90)
def clear(): bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
def source(f):   # triangles of a model in cm, Blender axes (Unreal's y is minus Blender's)
    clear(); bpy.ops.import_scene.fbx(filepath=f'{OUT}/{f}.fbx'); V, F = [], []
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        o.data.calc_loop_triangles(); k = len(V); V += [(o.matrix_world @ v.co) * 100 for v in o.data.vertices]; F += [tuple(k + i for i in t.vertices) for t in o.data.loop_triangles]
    return V, F
def drape(V, F, step, depth, low, steep):   # snow lying on whatever faces up (steep: also leaves and sloped roofs)
    sx, sy = step if isinstance(step, tuple) else (step, step); T = BVHTree.FromPolygons(V, F); A = np.array(V); lo, hi = A.min(0), A.max(0)
    xs, ys = np.arange(lo[0] - sx, hi[0] + sx * 1.5, sx), np.arange(lo[1] - sy, hi[1] + sy * 1.5, sy); H = np.full((len(xs), len(ys)), np.nan)
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            p, n, _, _ = T.ray_cast(Vector((x, y, hi[2] + 50)), Vector((0, 0, -1)))
            if p and p.z > low and abs(n.z) > (.15 if steep else .42): H[i, j] = p.z
    lim = (2.4 if steep else 1.05) * max(sx, sy); q = np.stack([H[:-1, :-1], H[1:, :-1], H[1:, 1:], H[:-1, 1:]]); ok = ~np.isnan(q).any(0); ok[ok] &= (q[:, ok].max(0) - q[:, ok].min(0)) < lim
    seen = np.zeros_like(ok)   # drop crumbs under 5 cells
    for s in zip(*np.nonzero(ok)):
        if seen[s]: continue
        st, grp = [s], []; seen[s] = 1
        while st:
            a, b = st.pop(); grp.append((a, b))
            for c in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= c[0] < ok.shape[0] and 0 <= c[1] < ok.shape[1] and ok[c] and not seen[c]: seen[c] = 1; st.append(c)
        if len(grp) < 5:
            for c in grp: ok[c] = 0
    P = np.pad(ok, 1); full = P[:-1, :-1] & P[1:, :-1] & P[:-1, 1:] & P[1:, 1:]; used = P[:-1, :-1] | P[1:, :-1] | P[:-1, 1:] | P[1:, 1:]
    d = np.where(full, 9., 0.)
    for _ in range(4): E = np.pad(d, 1); d = np.where(full, np.minimum(d, 1 + np.minimum.reduce([E[2:, 1:-1], E[:-2, 1:-1], E[1:-1, 2:], E[1:-1, :-2]])), 0)
    N = np.pad(np.where(used, H, np.nan), 1, constant_values=np.nan); nb = np.stack([N[1 + a:N.shape[0] - 1 + a, 1 + b:N.shape[1] - 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)])
    with np.errstate(all='ignore'): import warnings; warnings.simplefilter('ignore'); up = np.maximum(np.nanmean(nb, 0), H)
    Zs = np.where(d > 0, up + depth * np.minimum(1, (d / 3) ** .6) * (.9 + .2 * rng.random(H.shape)), H - 2.5); ids = {}; vs, fs = [], []
    def vid(i, j):
        if (i, j) not in ids: ids[i, j] = len(vs); vs.append((xs[i], ys[j], Zs[i, j]))
        return ids[i, j]
    for i, j in zip(*np.nonzero(ok)): fs.append((vid(i, j), vid(i + 1, j), vid(i + 1, j + 1), vid(i, j + 1)))
    return vs, fs
def thin(vs, fs, tris):
    if not fs: return vs, fs
    me = bpy.data.meshes.new('t'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(o); have = 2 * len(fs)
    if have > tris: m = o.modifiers.new('d', 'DECIMATE'); m.ratio = tris / have
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); r = [tuple(v.co) for v in e.vertices], [tuple(p.vertices) for p in e.polygons]; bpy.data.objects.remove(o); return r
VS, FS, MAT = [], [], []
def put(vs, fs, M=None, mat=0):
    k = len(VS); VS.extend([tuple(M @ Vector(v)) for v in vs] if M else vs); FS.extend(tuple(k + i for i in f) for f in fs); MAT.extend([mat] * len(fs))
def matrix(a):   # Unreal placement -> Blender axes, still in cm
    x, y, z = a['loc']; q = a['quat']; return Matrix.Translation((x, -y, z)) @ Quaternion((q[3], -q[0], q[1], -q[2])).to_matrix().to_4x4() @ Matrix.Diagonal((*a['scale'], 1))
def icicles(V, F):   # along the roof edge over the lab's front windows
    T = BVHTree.FromPolygons(V, F); vs, fs = [], []; x = -960
    while x < 960:
        x += random.uniform(12, 34); p, n, _, _ = T.ray_cast(Vector((x, -400, 905)), Vector((0, 1, 0)))
        if abs(x) < 530 or not p or p.y > 60: continue
        L, r = random.choice((24, 34, 46, 66, 90)) * random.uniform(.8, 1.2), random.uniform(4.5, 8); k = len(vs); vs += [(p.x + r * math.cos(t), p.y - 2 + r * math.sin(t), p.z + 4) for t in (0, 1.257, 2.513, 3.77, 5.027)] + [(p.x, p.y - 2, p.z - L)]; fs += [(k + (i + 1) % 5, k + i, k + 5) for i in range(5)]
    return vs, fs
rep = {}
for n, (f, step, depth, low, tris) in CAPS.items():
    who = [a for a in D['actors'] if a['mesh'] == n]
    if not who: continue
    V, F = source(f); vs, fs = thin(*drape(V, F, step, depth / who[0]['scale'][2], low, any(k in n for k in ('Stall', 'Shop'))), tris); rep[n] = (len(who), len(fs)); ice = icicles(V, F) if n == 'SM_LabPodGlass' else None
    for a in who:
        put(vs, fs, matrix(a))
        if ice: put(*ice, matrix(a), 1)
clear(); print('SN caps', rep, 'icicles', MAT.count(1) // 5)
# ground: heights on a 40 cm grid, then thinned out where it is flat
X0, X1, Y0, Y1, ST = -3740, 13940, -4190, 4190, 40; gx, gy = np.arange(X0, X1 + 1, ST, float), np.arange(Y0, Y1 + 1, ST, float); X, Y = np.meshgrid(gx, gy, indexing='ij')
def noise(cells):   # smooth 0..1 noise with bumps about `cells` grid steps wide
    f = np.fft.rfft2(rng.standard_normal(X.shape)); kx, ky = np.fft.fftfreq(X.shape[0])[:, None], np.fft.rfftfreq(X.shape[1])[None]; n = np.fft.irfft2(f * np.exp(-(kx ** 2 + ky ** 2) * (cells * 2.2) ** 2), X.shape); return np.clip(.5 + n / n.std() * .22, 0, 1)
n1, n2 = noise(9), noise(4); ramp = lambda d, w: np.clip(1 - d / w, 0, 1) ** 2; box = lambda x, y, hx, hy: np.hypot(np.maximum(abs(X - x) - hx, 0), np.maximum(abs(Y - y) - hy, 0))
clearway = np.minimum.reduce([box(5000, 0, 9000, 412)] + [box(x, 0, 170, 2500) for x in (1300, 4500, 7700, 10900)] + [box(x, s * 1250, 540, 500) for x in (2900, 6100, 9300) for s in (1, -1)] + [box(-300, 1750, 420, 760), box(-1500, 0, 1300, 1300)])
Hg = 11 * np.clip((n1 - .5) * 2.6, 0, 1) * np.clip(clearway / 160, 0, 1)
Hg = np.maximum(Hg, 36 * ramp(np.minimum(np.minimum(4172 - abs(Y), X + 3722), 13922 - X), 210) * (.45 + .9 * n2))
kerb = np.maximum(abs(Y) - 412, 0) + np.maximum(X - 13800, 0) + np.maximum(-450 - X, 0); lanes = np.minimum.reduce([abs(X - x) for x in (1300, 4500, 7700, 10900)]); Hg = np.maximum(Hg, 17 * (kerb > 0) * ramp(kerb, 95) * np.clip((lanes - 190) / 120, 0, 1) * (.5 + .7 * n2) * np.clip((box(-300, 1100, 420, 800) - 40) / 120, 0, 1))
inside = np.zeros(X.shape, bool)
for a in D['actors']:
    if a['mesh'] != 'SM_LabPodGlass': continue
    R = matrix(a).inverted(); lx, ly = R[0][0] * X - R[0][1] * Y + R[0][3], R[1][0] * X - R[1][1] * Y + R[1][3]   # lab's own axes, Blender: the front is at y = -130, the back at 1639
    d = np.hypot(np.maximum(abs(lx) - 1040, 0), np.maximum(np.maximum(-20 - ly, ly - 1600), 0)); keep = ((ly > 100) | (abs(lx) > 420)) & (lx < 1000); Hg = np.where(keep, np.maximum(Hg, 25 * ramp(d, 140) * (.5 + .7 * n2)), np.where((d < 420) & (lx >= 1000), 0, Hg)); inside |= (abs(lx) < 960) & (ly > 80) & (ly < 1500)
# the star carpet stays clear (playtest 5: snow patches lay over it): flat beside it, and no snow at all under it
lane = np.zeros(X.shape, bool)
for a in D['actors']:
    if a['mesh'] != 'SM_StarLane': continue
    T = BVHTree.FromPolygons(*source('starlane/SM_StarLane')); R = matrix(a).inverted()
    for i, j in zip(*np.nonzero((X > -2500) & (X < 760) & (Y > 360) & (Y < 2090))): lane[i, j] = T.ray_cast(R @ Vector((X[i, j], -Y[i, j], 1400)), Vector((0, 0, -1)))[0] is not None
d = np.where(lane, 0., 9.)
for _ in range(8): E = np.pad(d, 1, constant_values=9); d = np.minimum(d, 1 + np.minimum.reduce([E[2:, 1:-1], E[:-2, 1:-1], E[1:-1, 2:], E[1:-1, :-2]]))
Hg *= np.clip((d - 1) / 3, 0, 1); inside |= lane; print('SN lane cells', int(lane.sum()), 'snow beside it', round(float(Hg[d <= 1].max()), 1)); clear()
ok = ~(inside[:-1, :-1] & inside[1:, :-1] & inside[1:, 1:] & inside[:-1, 1:]); I = np.arange(X.size).reshape(X.shape)
vs = [(x, -y, Z0 + h) for x, y, h in zip(X.ravel(), Y.ravel(), Hg.ravel())]; fs = [(I[i, j + 1], I[i + 1, j + 1], I[i + 1, j], I[i, j]) for i, j in zip(*np.nonzero(ok))]
vs, fs = thin(vs, fs, 16000); put(vs, fs); print('SN ground', len(fs), 'highest', round(float(Hg.max())), 'cm; over the belt', round(float(Hg[(abs(Y) < 410) & (X > -400) & (X < 13800)].max()), 1), 'over a path', round(float(Hg[(lanes < 150) & (abs(Y) > 450) & (abs(Y) < 2200)].max()), 1))
me = bpy.data.meshes.new('SM_SnowCover'); me.from_pydata([(x / 100, y / 100, z / 100) for x, y, z in VS], [], FS); me.validate(); o = bpy.data.objects.new('SM_SnowCover', me); bpy.context.collection.objects.link(o)
for n in ('Snow', 'Ice'): me.materials.append(bpy.data.materials.new(n))
if len(me.polygons) == len(MAT): me.polygons.foreach_set('material_index', MAT)
else: print('SN lost faces', len(MAT) - len(me.polygons))
me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); uv = me.uv_layers.new(name='UVMap'); idx = np.zeros(len(me.loops), int); me.loops.foreach_get('vertex_index', idx); C = np.array(VS)[idx]; uv.data.foreach_set('uv', (C[:, :2] / 400).ravel())   # 4 m per repeat, straight from above
bpy.context.view_layer.objects.active = o; o.select_set(True); down = sum(1 for p in me.polygons if p.material_index == 0 and p.normal.z < 0); print('SN faces', len(me.polygons), 'snow facing down', down)
bpy.ops.export_scene.fbx(filepath=OUT + '/snow/SM_SnowCover.fbx', use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', use_triangles=True, bake_space_transform=False)
