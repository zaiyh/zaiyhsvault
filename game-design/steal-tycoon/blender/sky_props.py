"""Things in the sky (zaiyh 2026-12-22: "add some more design to the sky so it doesn't look as bare"): SM_SkyPlanet (ringed gas giant),
SM_SkyMoon (cracked moon leaking slime), SM_SkyIslandA/B/C (floating rocks with a lab dome, crystals, a slime fall).
blender -b -P sky_props.py -- <outdir>   Metres; planets radius 1 m (scaled in the level), islands ~20 m wide, pivot = middle of the grass top."""
import bpy, bmesh, sys, os, math, numpy as np
from mathutils import Vector, noise
OUT = sys.argv[sys.argv.index('--') + 1]; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
COL = {'Rock': (.20, .13, .30), 'RockLight': (.42, .30, .58), 'Grass': (.16, .52, .16), 'Metal': (.10, .10, .16), 'Trim': (.85, .55, .10), 'Slime': (.25, 1, .08), 'Crystal': (.62, .18, 1), 'Glass': (.35, .9, 1)}
M = {}
def mat(n, tex=None):
    if n in M: return M[n]
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    if tex: t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(tex); m.node_tree.links.new(t.outputs[0], b.inputs[0])
    else: b.inputs[0].default_value = (*COL[n], 1)
    if n in ('Slime', 'Crystal', 'Glass'): b.inputs['Emission Color'].default_value = (*COL[n], 1); b.inputs['Emission Strength'].default_value = .8
    M[n] = m; return m
parts = []
def ob(bm, n, smooth=False):
    me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); me.materials.append(mat(n)); o = bpy.data.objects.new('p', me); sc.collection.objects.link(o); parts.append(o)
    for f in me.polygons: f.use_smooth = smooth
    return o
def cone(at, r1, r2, h, n, seg=14, smooth=True):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h)
    for v in bm.verts: v.co += Vector(at) + Vector((0, 0, h / 2))
    return ob(bm, n, smooth)
def ball(at, r, n, squash=1, cut=None):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r)
    if cut is not None: bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < cut], context='VERTS')
    for v in bm.verts: v.co = Vector((v.co.x, v.co.y, v.co.z * squash)) + Vector(at)
    return ob(bm, n, True)
def spike(at, r, h, lean, n='Crystal'):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=r, radius2=r * .75, depth=h * .7); a = Vector((lean[0], lean[1], 1)).normalized(); q = Vector((0, 0, 1)).rotation_difference(a)
    for v in bm.verts: v.co = Vector(at) + q @ (v.co + Vector((0, 0, h * .35)))
    ob(bm, n); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=r * .75, radius2=0, depth=h * .3)
    for v in bm.verts: v.co = Vector(at) + q @ (v.co + Vector((0, 0, h * .85)))
    ob(bm, n)
def island(seed, R, deep):
    s = Vector((seed * 9.1, seed * 3.7, 0)); bm = bmesh.new(); rings = 11; seg = 40; rows = []
    edge = lambda a: R * (1 + .24 * noise.noise(Vector((math.cos(a) * 1.3, math.sin(a) * 1.3, 0)) + s))
    for k in range(rings + 1):
        t = k / rings; row = []
        for j in range(seg):
            a = 2 * math.pi * j / seg; r = edge(a) * (1 - t) ** .62 * (1 + .30 * noise.noise(Vector((math.cos(a) * 2.2, math.sin(a) * 2.2, t * 5)) + s) * min(1, t * 5)); z = -deep * t ** 1.1 * (1 + .25 * noise.noise(Vector((math.cos(a) * 3, math.sin(a) * 3, 7)) + s))
            row.append(bm.verts.new((math.cos(a) * r, math.sin(a) * r, z - .5)))
        rows.append(row)
    for k in range(rings):
        for j in range(seg): bm.faces.new([rows[k][j], rows[k + 1][j], rows[k + 1][(j + 1) % seg], rows[k][(j + 1) % seg]])
    bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); rock = ob(bm, 'Rock'); rock.data.materials.append(mat('RockLight'))
    for f in rock.data.polygons: f.material_index = int(noise.noise(f.center * .45 + s) > .12)
    bm = bmesh.new(); top = [bm.verts.new((math.cos(a) * edge(a) * 1.04, math.sin(a) * edge(a) * 1.04, .25 + .3 * noise.noise(Vector((a, seed, 0))))) for a in [2 * math.pi * j / seg for j in range(seg)]]
    low = [bm.verts.new((v.co.x * .99, v.co.y * .99, v.co.z - 1.2 - 1.1 * abs(noise.noise(Vector((j * .9, seed, 3)))))) for j, v in enumerate(top)]; c = bm.verts.new((0, 0, .7))
    for j in range(seg): bm.faces.new([top[j], top[(j + 1) % seg], c]); bm.faces.new([low[j], low[(j + 1) % seg], top[(j + 1) % seg], top[j]])
    ob(bm, 'Grass', True)
def fall(x, y, a, L, w=1.6):   # slime pouring off the edge
    d = Vector((math.cos(a), math.sin(a), 0)); p = d.cross(Vector((0, 0, 1))); bm = bmesh.new(); rows = []
    for k in range(9):
        t = k / 8; c = Vector((x, y, .8)) + d * (1.8 * min(1, t * 4)) + Vector((0, 0, -L * max(0, t - .12))); ww = w * (1 - .55 * t); rows.append([bm.verts.new(c + p * ww * q + d * (.45 * (1 - q * q))) for q in (-1, -.5, 0, .5, 1)])
    for k in range(8):
        for q in range(4): bm.faces.new([rows[k][q], rows[k][q + 1], rows[k + 1][q + 1], rows[k + 1][q]])
    o = ob(bm, 'Slime', True); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .3; ball(tuple(Vector((x, y, -L * .88 + .6)) + d * 1.9), w * .55, 'Slime', 1.5)
def export(name):
    global parts
    bpy.ops.object.select_all(action='DESELECT')
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); o = bpy.context.object; o.name = name; bm = bmesh.new(); bm.from_mesh(o.data)
    if 'Island' in name: bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(o.data); bm.free(); bpy.ops.export_scene.fbx(filepath=f'{OUT}/{name}.fbx', use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS', mesh_smooth_type='FACE', bake_anim=False, path_mode='STRIP')
    print('SKY', name, sum(len(p.vertices) - 2 for p in o.data.polygons), [m.name for m in o.data.materials], [round(v, 1) for v in o.dimensions]); parts = []; return o
def tex(name, a):
    h, w = a.shape[:2]; im = bpy.data.images.new(name, w, h); b = np.ones((h, w, 4), np.float32); b[..., :3] = np.clip(a, 0, 1); im.pixels.foreach_set(b.ravel()); im.filepath_raw = f'{OUT}/{name}.png'; im.file_format = 'PNG'; im.save(); return im.filepath_raw
W, H = 1024, 512; lon = np.linspace(0, 2 * np.pi, W, endpoint=False)[None].repeat(H, 0); lat = np.linspace(-np.pi / 2, np.pi / 2, H)[:, None].repeat(W, 1); P3 = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1); g = np.random.default_rng(4)
def fb(p, f, o=5):
    out = 0
    for k in range(o):
        for _ in range(3): d = g.normal(size=3); d /= np.linalg.norm(d); out = out + np.sin(p @ d * f * 2 ** k + g.uniform(0, 6.3)) * .5 ** k
    return out / 3
lerp = lambda t, S: np.stack([np.interp(t, [s[0] for s in S], [s[1][k] for s in S]) for k in range(3)], -1)
warp = fb(P3, 3.0); band = np.sin(lat * 11 + warp * .8) * .5 + .5 + fb(P3 * [1, 1, 4], 5) * .10; planet = lerp(band, [(0, (.30, .05, .55)), (.35, (.62, .14, .85)), (.6, (1, .42, .72)), (.85, (1, .74, .50)), (1, (1, .92, .74))])
d = np.arccos(np.clip(P3 @ np.array([.62, -.72, -.31]), -1, 1)); spot = np.clip((.30 - d) / .06, 0, 1)[..., None]; planet = planet * (1 - spot) + lerp(np.sin(d * 46) * .5 + .5, [(0, (.24, .95, .40)), (1, (.75, 1, .55))]) * spot
moon = .58 + .10 * fb(P3, 6); crack = np.abs(fb(P3, 2.6, 4)); 
for _ in range(46):
    q = g.normal(size=3); q /= np.linalg.norm(q); r = g.uniform(.05, .24); dd = np.arccos(np.clip(P3 @ q, -1, 1)) / r; moon = moon - .20 * np.clip(1 - dd, 0, 1) ** .5 + .16 * np.exp(-((dd - 1.05) / .10) ** 2)
mc = moon[..., None] * np.array([.86, .82, 1.0]); sl = np.clip((.11 - crack) / .05, 0, 1)[..., None]; mc = mc * (1 - sl) + np.array([.35, 1, .12]) * sl
glow = sl * np.array([.35, 1, .12]); tp = tex('T_SkyPlanet', planet); tm = tex('T_SkyMoon', mc); tex('T_SkyMoon_E', glow)
def sphere(n, t):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=1); uv = bm.loops.layers.uv.new('UVMap')
    for f in bm.faces:
        us = [math.atan2(l.vert.co.y, l.vert.co.x) / (2 * math.pi) % 1 for l in f.loops]; f.smooth = True
        for l, u in zip(f.loops, us): l[uv].uv = (u + (1 if max(us) - min(us) > .5 and u < .5 else 0), math.asin(max(-1, min(1, l.vert.co.z))) / math.pi + .5)
    me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); me.materials.append(mat(n, t)); o = bpy.data.objects.new('p', me); sc.collection.objects.link(o); parts.append(o)
sphere('Planet', tp); COL.update({'RingA': (1, .74, .50), 'RingB': (.62, .30, .85), 'RingC': (.35, .95, .85)})
for r0, r1, n in ((1.35, 1.62, 'RingB'), (1.66, 1.98, 'RingA'), (2.04, 2.14, 'RingC')):
    bm = bmesh.new(); v = [[bm.verts.new((math.cos(a) * r, math.sin(a) * r, z)) for a in [2 * math.pi * k / 96 for k in range(96)]] for r, z in ((r0, .006), (r1, .006), (r1, -.006), (r0, -.006))]
    for q in range(4):
        for k in range(96): bm.faces.new([v[q][k], v[(q + 1) % 4][k], v[(q + 1) % 4][(k + 1) % 96], v[q][(k + 1) % 96]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); ob(bm, n)
done = [export('SM_SkyPlanet')]; sphere('Moon', tm); done.append(export('SM_SkyMoon'))
island(1, 10, 15); cone((-1, 1, .4), 4.6, 4.3, 2.2, 'Metal', 24); cone((-1, 1, 2.5), 4.7, 4.7, .5, 'Trim', 24); ball((-1, 1, 2.9), 4.2, 'Glass', 1, 0); cone((-1, 1, 6.6), .25, .12, 4, 'Metal', 8); ball((-1, 1, 10.8), .5, 'Slime'); cone((5.2, -3.5, .3), 1.5, 1.5, 4.5, 'Slime', 16); cone((5.2, -3.5, 4.7), 1.8, 1.2, .9, 'Metal', 16); fall(6.6, 3.6, .5, 13); spike((-6.5, -4, 0), .8, 3.6, (-.3, -.2)); spike((-7.4, -2.8, 0), .5, 2.2, (-.5, .1)); done.append(export('SM_SkyIslandA'))
island(2, 7.5, 12)
for x, y, r, h, l in ((0, 0, 1.5, 8.5, (.05, .05)), (2.2, .8, 1.0, 5.6, (.35, .1)), (-2, 1.2, 1.1, 6.2, (-.3, .2)), (.6, -2.3, .9, 4.6, (.1, -.4)), (-1.6, -1.8, .7, 3.6, (-.35, -.3)), (3.9, -1.2, .6, 2.6, (.5, -.2))): spike((x, y, .2), r, h, l)
done.append(export('SM_SkyIslandB')); island(3, 6.5, 9)
for x, y, h in ((0, 0, 11), (-3.2, 1.8, 7), (2.8, -2.4, 8.5)): cone((x, y, .2), 1.3, 1.1, h, 'Metal', 12); cone((x, y, h), 1.5, 1.5, .5, 'Trim', 12); ball((x, y, h + .5), 1.15, 'Slime', 1.1, 0); cone((x, y, h * .45), 1.36, 1.3, .7, 'Slime', 12)
fall(-4.6, -2.6, 3.6, 9, 1.2); done.append(export('SM_SkyIslandC'))
for i, o in enumerate(done): o.location = (-70 + i * 32, 0, 0); o.scale = [(9,) * 3, (10,) * 3, (1,) * 3, (1,) * 3, (1,) * 3][i]; o.rotation_euler = ((.35, .25, 0) if i == 0 else (0, 0, 0))
sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (.25, .5, .95, 1); l = bpy.data.lights.new('s', 'SUN'); l.energy = 3; q = bpy.data.objects.new('s', l); q.rotation_euler = (.8, .4, 0); sc.collection.objects.link(q)
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = 170; c = bpy.data.objects.new('c', cam); sc.collection.objects.link(c); sc.camera = c; c.location = (-6, -200, 60); c.rotation_euler = (math.radians(74), 0, 0); sc.render.engine = 'CYCLES'; sc.cycles.samples = 12; sc.render.resolution_x = 1600; sc.render.resolution_y = 420; sc.view_settings.view_transform = 'Standard'; sc.render.filepath = OUT + '/preview.png'; bpy.ops.render.render(write_still=True)
