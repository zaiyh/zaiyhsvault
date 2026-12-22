"""Stun turret (zaiyh 2026-12-22) + its lightning bolt. Style: the hub props (purple panels, brass, steel, painted edges, refs/props_before_after_2026-12-22.jpg);
proportions: the turret at 2:09 of his STB video. Barrel points +X (= Forward in Scene Graph), pivot bottom centre.
Slots: 0 Paint (baked 2048 colour + normal), 1 Glass (MI_Lab_Glass), 2 Glow.
blender.exe -b -P stun_turret.py -- <out_dir> [quick]   -> SM_TurretBase.fbx, SM_TurretHead.fbx, SM_ZapBolt.fbx, StunTurret.png, StunTurret_normal.png, view_*.png"""
import bpy, bmesh, math, os, random, sys
import numpy as np
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--') + 1:]; OUT = os.path.abspath(a[0]); QUICK = len(a) > 1; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; random.seed(3)
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'

# ---- painted materials: base colour, soft noise, dark creases, light worn edges, darker toward the floor
def paint(name, rgb, edge=None, bump=0.25, crease=0.25):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; T.nodes.clear(); N = T.nodes.new; K = T.links.new
    rgb = Vector(rgb); edge = Vector(edge) if edge else rgb * 0.45 + Vector((0.55, 0.55, 0.5))
    def mixc(fac, c1, c2, mode='MIX'):
        x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = mode
        for sock, v in ((x.inputs[0], fac), (x.inputs[6], c1), (x.inputs[7], c2)):
            if hasattr(v, 'links') or hasattr(v, 'is_output'): K(v, sock)
            else: sock.default_value = (*v, 1) if len_(v) else v
        return x.outputs[2]
    def ramp(v, lo, hi):
        r = N('ShaderNodeMapRange'); K(v, r.inputs[0]); r.inputs[1].default_value = lo; r.inputs[2].default_value = hi; return r.outputs[0]
    geo = N('ShaderNodeNewGeometry')
    no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 7.0; no.inputs['Detail'].default_value = 5.0; K(geo.outputs['Position'], no.inputs['Vector'])
    c = mixc(ramp(no.outputs[0], 0.35, 0.65), rgb * 0.78, [min(1.0, v * 1.15) for v in rgb])
    sep = N('ShaderNodeSeparateXYZ'); K(geo.outputs['Position'], sep.inputs[0])
    c = mixc(ramp(sep.outputs[2], 1.1, -0.35), c, rgb * 0.35)
    ao = N('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = 0.12; ao.samples = 16
    c = mixc(ramp(ao.outputs['AO'], 0.95, crease), c, rgb * 0.16)
    bv = N('ShaderNodeBevel'); bv.inputs['Radius'].default_value = 0.014; bv.samples = 8
    dot = N('ShaderNodeVectorMath'); dot.operation = 'DOT_PRODUCT'; K(bv.outputs[0], dot.inputs[0]); K(geo.outputs['Normal'], dot.inputs[1])
    e = N('ShaderNodeMath'); e.operation = 'MULTIPLY'; K(ramp(dot.outputs['Value'], 0.995, 0.93), e.inputs[0]); K(ramp(no.outputs[0], 0.3, 0.52), e.inputs[1])
    ed = N('ShaderNodeMath'); ed.operation = 'MULTIPLY'; K(e.outputs[0], ed.inputs[0]); K(ramp(ao.outputs['AO'], 0.45, 0.8), ed.inputs[1])
    c = mixc(ed.outputs[0], c, edge)
    em = N('ShaderNodeEmission'); K(c, em.inputs[0]); o = N('ShaderNodeOutputMaterial'); K(em.outputs[0], o.inputs[0])
    # second shader, used only for the normal bake
    d = N('ShaderNodeBsdfDiffuse'); d.name = 'NRM'; bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.01
    n2 = N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 24.0; n2.inputs['Detail'].default_value = 6.0; K(geo.outputs['Position'], n2.inputs['Vector'])
    K(n2.outputs[0], bp.inputs['Height']); K(bv.outputs[0], bp.inputs['Normal']); K(bp.outputs[0], d.inputs['Normal'])
    return m
def eye_paint(E0):   # off-white ball, green iris with a dark rim, slit pupil, all looking along +X
    m = bpy.data.materials.new('eye'); m.use_nodes = True; T = m.node_tree; T.nodes.clear(); N = T.nodes.new; K = T.links.new
    def vm(op, a, b=None):
        n = N('ShaderNodeVectorMath'); n.operation = op; K(a, n.inputs[0])
        if b is not None: n.inputs[1].default_value = b
        return n
    d = vm('NORMALIZE', vm('SUBTRACT', N('ShaderNodeNewGeometry').outputs['Position'], E0).outputs[0]).outputs[0]
    x = N('ShaderNodeSeparateXYZ'); K(d, x.inputs[0]); slit = vm('LENGTH', vm('MULTIPLY', d, (0, 1 / 0.12, 1 / 0.42)).outputs[0]).outputs['Value']
    c = (0.95, 0.90, 0.70, 1)
    for src, lo, hi, col in ((x.outputs[0], -0.2, -0.8, (0.75, 0.10, 0.06, 1)), (x.outputs[0], 0.735, 0.755, (0.05, 0.16, 0.01, 1)), (x.outputs[0], 0.80, 0.84, (0.16, 0.62, 0.02, 1)), (x.outputs[0], 0.84, 0.97, (0.80, 1.0, 0.06, 1)), (slit, 1.06, 0.96, (0.01, 0.012, 0.01, 1))):
        q = N('ShaderNodeMapRange'); K(src, q.inputs[0]); q.inputs[1].default_value = lo; q.inputs[2].default_value = hi
        z = N('ShaderNodeMix'); z.data_type = 'RGBA'; K(q.outputs[0], z.inputs[0]); z.inputs[7].default_value = col
        if isinstance(c, tuple): z.inputs[6].default_value = c
        else: K(c, z.inputs[6])
        c = z.outputs[2]
    em = N('ShaderNodeEmission'); K(c, em.inputs[0]); o = N('ShaderNodeOutputMaterial'); K(em.outputs[0], o.inputs[0]); N('ShaderNodeBsdfDiffuse').name = 'NRM'
    return m
def len_(v):
    try: return len(v)
    except TypeError: return 0
def plain(name, rgb, emit, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emit; b.inputs['Alpha'].default_value = alpha; b.inputs['Roughness'].default_value = 0.08; return m
M = dict(purple=paint('purple', (0.20, 0.035, 0.42), (0.55, 0.30, 0.85)), brass=paint('brass', (0.62, 0.36, 0.045), (1.0, 0.82, 0.35)), steel=paint('steel', (0.11, 0.13, 0.15), (0.45, 0.50, 0.54)),
         teal=paint('teal', (0.015, 0.23, 0.22), (0.12, 0.55, 0.52)), copper=paint('copper', (0.42, 0.115, 0.04), (0.95, 0.45, 0.2)), yellow=paint('yellow', (0.80, 0.50, 0.02), (1.0, 0.85, 0.35)),
         black=paint('black', (0.022, 0.022, 0.03), (0.2, 0.2, 0.24)), lid=paint('lid', (0.30, 0.06, 0.60), (0.62, 0.36, 0.95), 0.1, -3.0), Glass=plain('Glass', (0.55, 1.0, 0.95), 0.03, 0.10), Glow=plain('Glow', (0.10, 0.75, 1.0), 3.0))
parts = []
def reg(o, m, bevel=0.0, seg=2):
    o.data.materials.clear(); o.data.materials.append(M[m]); bpy.context.view_layer.objects.active = o
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); bpy.ops.object.modifier_apply(modifier='b')
    parts.append(o); return o
def axis(ax): return {'Z': (0, 0, 0), 'X': (0, math.pi / 2, 0), 'Y': (math.pi / 2, 0, 0)}[ax]
def cyl(m, r, d, at, ax='Z', r2=None, v=40, bevel=0.012):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=d, location=at, rotation=axis(ax)); return reg(bpy.context.object, m, bevel)
def tor(m, R, r, at, ax='Z', v=36, w=8):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=v, minor_segments=w, location=at, rotation=axis(ax)); return reg(bpy.context.object, m)
def ball(m, r, at, sc=(1, 1, 1), s=24, rings=14, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=s, ring_count=rings, radius=r, location=at, scale=sc, rotation=rot); return reg(bpy.context.object, m)
def box(m, size, at, rot=(0, 0, 0), bevel=0.03, seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=at, scale=size, rotation=rot); return reg(bpy.context.object, m, bevel, seg)
def rivet(at, ax, r=0.022): return ball('brass', r, at, s=10, rings=6)
def tube(m, pts, r, n=10, w=12):   # smooth pipe through points
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = w // 4; cu.resolution_u = n; sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1); cu.use_fill_caps = True
    for b, p in zip(sp.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
    o = bpy.data.objects.new('t', cu); S.collection.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.convert(target='MESH'); return reg(bpy.context.object, m)

# ---- base
cyl('steel', 0.54, 0.09, (0, 0, 0.045), v=48, bevel=0.02)
bm = bmesh.new(); n = 32; rows = [[bm.verts.new((0.50 * math.cos(2 * math.pi * (i + k * 1.2) / n), 0.50 * math.sin(2 * math.pi * (i + k * 1.2) / n), 0.08 + 0.10 * k)) for i in range(n)] for k in (0, 1)]
for i in range(n): f = bm.faces.new((rows[0][i], rows[0][(i + 1) % n], rows[1][(i + 1) % n], rows[1][i])); f.material_index = (i // 2) % 2
me = bpy.data.meshes.new('hz'); bm.to_mesh(me); hz = bpy.data.objects.new('hz', me); S.collection.objects.link(hz); me.materials.append(M['yellow']); me.materials.append(M['black']); parts.append(hz)
tor('brass', 0.49, 0.028, (0, 0, 0.19), v=48); cyl('purple', 0.47, 0.10, (0, 0, 0.22), r2=0.36, v=48, bevel=0.015)
for i in range(4):   # toes
    t = math.pi / 4 + i * math.pi / 2; c, s = math.cos(t), math.sin(t)
    box('steel', (0.26, 0.17, 0.12), (0.55 * c, 0.55 * s, 0.06), (0, 0, t), 0.035); cyl('brass', 0.045, 0.04, (0.60 * c, 0.60 * s, 0.13), v=14, bevel=0.01)
for i in range(8): t = math.pi / 8 + i * math.pi / 4; rivet((0.415 * math.cos(t), 0.415 * math.sin(t), 0.25), 'Z')
cyl('steel', 0.20, 0.20, (0, 0, 0.34)); tor('copper', 0.205, 0.03, (0, 0, 0.31)); tor('copper', 0.205, 0.03, (0, 0, 0.37)); cyl('brass', 0.27, 0.06, (0, 0, 0.44))
for o in parts: o.vertex_groups.new(name='base').add(list(range(len(o.data.vertices))), 1.0, 'REPLACE')   # everything so far stays still; the rest turns
# ---- yoke
box('purple', (0.30, 0.74, 0.09), (0, 0, 0.50), bevel=0.03)
for s in (-1, 1):
    box('purple', (0.24, 0.10, 0.42), (0, 0.345 * s, 0.67), bevel=0.035); box('brass', (0.27, 0.115, 0.05), (0, 0.345 * s, 0.56), bevel=0.012)
    cyl('brass', 0.14, 0.08, (0, 0.40 * s, 0.80), 'Y', v=32, bevel=0.018); cyl('steel', 0.075, 0.05, (0, 0.445 * s, 0.80), 'Y', v=6, bevel=0.012)
# ---- gun body
box('purple', (0.60, 0.50, 0.40), (-0.05, 0, 0.80), bevel=0.11, seg=5)
for x in (-0.22, 0.14): box('brass', (0.055, 0.525, 0.425), (x, 0, 0.80), bevel=0.10, seg=5)
for x in (-0.22, 0.14):
    for s in (-1, 1):
        for z in (0.70, 0.90): rivet((x, 0.262 * s, z), 'Y', 0.018)
cyl('steel', 0.19, 0.10, (0.27, 0, 0.80), 'X'); cyl('steel', 0.125, 0.34, (0.44, 0, 0.80), 'X')
for k, x in enumerate((0.345, 0.415, 0.485, 0.555)): tor('copper', 0.150 - 0.006 * k, 0.034, (x, 0, 0.80), 'X', v=32)
cyl('brass', 0.165, 0.07, (0.625, 0, 0.80), 'X', r2=0.185, v=32)
for i in range(3):   # prongs hold the spark ball
    t = math.pi / 2 + i * 2 * math.pi / 3; c, s = math.cos(t), math.sin(t)
    tube('steel', [(0.64, 0.15 * c, 0.80 + 0.15 * s), (0.73, 0.185 * c, 0.80 + 0.185 * s), (0.83, 0.13 * c, 0.80 + 0.13 * s)], 0.026); ball('brass', 0.036, (0.83, 0.13 * c, 0.80 + 0.13 * s), s=12, rings=8)
ball('Glow', 0.105, (0.765, 0, 0.80))
# ---- back: battery box, grille, pipe to the jar
box('teal', (0.20, 0.42, 0.34), (-0.42, 0, 0.79), bevel=0.05)
for z in (0.70, 0.76, 0.82, 0.88): box('steel', (0.03, 0.30, 0.028), (-0.525, 0, z), bevel=0.008)
for s in (-1, 1): tube('copper', [(-0.42, 0.13 * s, 0.94), (-0.44, 0.14 * s, 1.06), (-0.33, 0.13 * s, 1.13), (-0.19, 0.09 * s, 1.09)], 0.035); tor('brass', 0.042, 0.016, (-0.42, 0.13 * s, 0.965), v=16, w=8)
# ---- jar with the monster eye
J = Vector((-0.04, 0, 1.235)); R = 0.235
cyl('brass', 0.205, 0.07, (J.x, 0, 1.015), v=40); tor('steel', 0.19, 0.028, (J.x, 0, 1.06))
glass = ball('Glass', R, J, s=36, rings=20); parts.remove(glass)   # joined after the bake, or it shades the eye
cyl('Glow', 0.17, 0.03, (J.x, 0, 1.075), v=32, bevel=0.01)   # glowing goo lights the eye from below
cyl('brass', 0.10, 0.06, (J.x, 0, J.z + R - 0.005), v=28); cyl('steel', 0.028, 0.13, (J.x, 0, J.z + R + 0.08), v=12, bevel=0.006); ball('Glow', 0.052, (J.x, 0, J.z + R + 0.17), s=16, rings=10)
tor('copper', 0.055, 0.016, (J.x, 0, J.z + R + 0.06), v=20, w=8)
for i in range(3):   # cage bars, none in front of the eye
    t = (math.pi / 3, math.pi, -math.pi / 3)[i]
    tube('brass', [J + Vector((math.cos(t) * math.cos(p) * (R + 0.012), math.sin(t) * math.cos(p) * (R + 0.012), math.sin(p) * (R + 0.012))) for p in (-0.75, -0.2, 0.35, 0.9, 1.35)], 0.014)
E0 = J + Vector((0.035, 0, -0.005)); er = 0.178
M['eye'] = eye_paint(E0); ball('eye', er, E0, s=40, rings=24)
bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=24, radius=er * 1.07, location=E0); lid = bpy.context.object   # heavy eyelid: grumpy, not goofy
bm = bmesh.new(); bm.from_mesh(lid.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, er * 0.36), plane_no=(-0.42, 0, 0.91), clear_inner=True)
bm.to_mesh(lid.data); bm.free(); sd = lid.modifiers.new('s', 'SOLIDIFY'); sd.thickness = 0.02; sd.offset = 0.0; bpy.context.view_layer.objects.active = lid; bpy.ops.object.modifier_apply(modifier='s'); reg(lid, 'lid')

# ---- join, UV, bake
for o in parts:
    for p in o.data.polygons: p.use_smooth = True
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); T = bpy.context.object; T.name = 'SM_StunTurret'
bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38)) if hasattr(bpy.ops.object, 'shade_smooth_by_angle') else None
tri = T.modifiers.new('tri', 'TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='tri')
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.0025, area_weight=0.3); bpy.ops.object.mode_set(mode='OBJECT')
vs = [v.co for v in T.data.vertices]; print('BOUNDS', [(round(min(v[k] for v in vs), 3), round(max(v[k] for v in vs), 3)) for k in range(3)], 'tris', len(T.data.polygons))
RES = 1024 if QUICK else 2048
def bake(kind, path, data):
    im = bpy.data.images.new(kind, RES, RES, is_data=data)
    for m in T.data.materials:
        t = m.node_tree; n = t.nodes.new('ShaderNodeTexImage'); n.image = im; t.nodes.active = n
        if kind == 'NORMAL' and 'NRM' in t.nodes: t.links.new(t.nodes['NRM'].outputs[0], [q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'][0].inputs[0])
    S.cycles.samples = 8 if QUICK else 24; S.render.bake.margin = 12; bpy.ops.object.bake(type=kind)
    im.filepath_raw = path; im.file_format = 'PNG'; im.save(); return im
C = bake('EMIT', f'{OUT}/StunTurret.png', False)
px = np.empty(RES * RES * 4, np.float32); C.pixels.foreach_get(px); px = px.reshape(-1, 4); px[:, :3] *= 0.78; C.pixels.foreach_set(px.ravel()); C.save()   # the lab lights and M_MonsterTex brighten it
 Nm = bake('NORMAL', f'{OUT}/StunTurret_normal.png', True)
bpy.ops.object.select_all(action='DESELECT'); glass.select_set(True); T.select_set(True); bpy.context.view_layer.objects.active = T; [setattr(p, 'use_smooth', True) for p in glass.data.polygons]; bpy.ops.object.join()
tri = T.modifiers.new('tri', 'TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='tri')
# final 3 slots
pm = bpy.data.materials.new('Paint'); pm.use_nodes = True; t = pm.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.42
i1 = t.nodes.new('ShaderNodeTexImage'); i1.image = C; t.links.new(i1.outputs[0], b.inputs['Base Color']); i2 = t.nodes.new('ShaderNodeTexImage'); i2.image = Nm; nn = t.nodes.new('ShaderNodeNormalMap'); t.links.new(i2.outputs[0], nn.inputs['Color']); t.links.new(nn.outputs[0], b.inputs['Normal'])
old = [m.name for m in T.data.materials]; idx = [{'Glass': 1, 'Glow': 2}.get(old[p.material_index], 0) for p in T.data.polygons]
T.data.materials.clear()
for m in (pm, M['Glass'], M['Glow']): T.data.materials.append(m)
for p, i in zip(T.data.polygons, idx): p.material_index = i
def fbx(o, name): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.export_scene.fbx(filepath=f'{OUT}/{name}.fbx', use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP')
# base and head (turns on the same pivot) as two meshes sharing one texture
bpy.ops.object.select_all(action='DESELECT'); T.select_set(True); bpy.context.view_layer.objects.active = T; T.vertex_groups.active = T.vertex_groups['base']
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.vertex_group_select(); bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT')
B = [o for o in bpy.context.selected_objects if o != T][0]; B.name = 'SM_TurretBase'; T.name = 'SM_TurretHead'
bpy.ops.object.select_all(action='DESELECT'); B.select_set(True); bpy.context.view_layer.objects.active = B; bpy.ops.object.material_slot_remove_unused()
fbx(T, 'SM_TurretHead'); print('HEAD', len(T.data.polygons), 'BASE', len(B.data.polygons), [m.name for m in B.data.materials])
fbx(B, 'SM_TurretBase')
# ---- lightning bolt: 1 m along +X, Verse stretches it to the target
bm = bmesh.new()
for amp, r in ((0.10, 0.030), (0.17, 0.016), (0.15, 0.013)):
    pts = [Vector((i / 9, 0 if i in (0, 9) else random.uniform(-amp, amp), 0 if i in (0, 9) else random.uniform(-amp, amp))) for i in range(10)]
    rg = [[bm.verts.new(p + Vector((0, r * math.cos(k * math.pi / 2.5), r * math.sin(k * math.pi / 2.5)))) for k in range(5)] for p in pts]
    for q, w in zip(rg, rg[1:]):
        for k in range(5): bm.faces.new((q[k], q[(k + 1) % 5], w[(k + 1) % 5], w[k]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('SM_ZapBolt'); bm.to_mesh(me); me.materials.append(M['Glow']); z = bpy.data.objects.new('SM_ZapBolt', me); S.collection.objects.link(z); fbx(z, 'SM_ZapBolt'); z.hide_render = True
# ---- pictures
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; bg = S.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.55, 0.6, 0.75, 1); bg.inputs[1].default_value = 0.7
for rot, e in (((50, 0, 30), 3.0), ((60, 0, 200), 1.2)): l = bpy.data.lights.new('s', 'SUN'); l.energy = e; q = bpy.data.objects.new('s', l); S.collection.objects.link(q); q.rotation_euler = [math.radians(x) for x in rot]
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co
S.cycles.samples = 24 if QUICK else 64; S.cycles.use_denoising = False; S.view_settings.view_transform = 'Standard'; S.render.film_transparent = True
for name, d in (('three', (1, -0.85, 0.35)), ('side', (0, -1, 0.05)), ('front', (1, 0, 0.1)), ('back', (-1, 0.7, 0.5))):
    d = Vector(d).normalized(); co.location = Vector((0.08, 0, 0.8)) + d * 6; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); cam.ortho_scale = 1.95
    S.render.resolution_x = S.render.resolution_y = 600 if QUICK else 1000; S.render.filepath = f'{OUT}/view_{name}.png'; bpy.ops.render.render(write_still=True)
print('TURRET_OK')
