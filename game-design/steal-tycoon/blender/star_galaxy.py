"""The moving galaxy for the Star Conveyor (zaiyh 2026-12-22): lifts the painted star face off SM_StarGate as its own thin mesh
3 cm in front, with flat UVs centred on the galaxy's middle. blender.exe -b -P star_galaxy.py -- <SM_StarGate.fbx> <out.fbx>"""
import bpy, bmesh, sys, numpy as np
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=A[0]); o = [x for x in bpy.data.objects if x.type == 'MESH'][0]
bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
b = bmesh.new(); b.from_mesh(o.data); b.normal_update()
hits = []; from mathutils.bvhtree import BVHTree
t = BVHTree.FromBMesh(b)
for x in np.arange(-1.2, 1.21, .1):
    for z in np.arange(2.2, 5.6, .1):
        h = t.ray_cast(Vector((x, -20, z)), Vector((0, 1, 0)))
        if h[0]: hits.append((x, z, h[0].y))
H = np.array(hits); c, e = np.histogram(H[:, 2], bins=np.arange(H[:, 2].min(), H[:, 2].max() + .05, .04)); y0 = e[c.argmax()] + .02
print('PLANE y', round(float(y0), 3), 'share', round(c.max() / len(H), 2))
ok = lambda f: f.normal.y < -.6 and abs(f.calc_center_median().y - y0) < .09
b.faces.ensure_lookup_table(); s = min((f for f in b.faces if ok(f)), key=lambda f: (f.calc_center_median() - Vector((0, y0, 3.6))).length); todo = [s]; got = {s}
while todo:
    f = todo.pop()
    for ed in f.edges:
        for g in ed.link_faces:
            if g not in got and ok(g): got.add(g); todo.append(g)
P = np.array([v.co for f in got for v in f.verts]); print('STAR faces', len(got), 'x', P[:, 0].min().round(2), P[:, 0].max().round(2), 'z', P[:, 2].min().round(2), P[:, 2].max().round(2), 'y', P[:, 1].min().round(3), P[:, 1].max().round(3), 'area', round(sum(f.calc_area() for f in got), 2))
bmesh.ops.delete(b, geom=[f for f in b.faces if f not in got], context='FACES')
b.to_mesh(o.data); b.free(); o.name = 'SM_StarGalaxy'

m = o.data; CZ, HALF = 3.3, 2.9; yf = float(P[:, 1].min()) - .03
u = m.uv_layers.active or m.uv_layers.new()
for v in m.vertices: v.co.y = yf
for l in m.loops: p = m.vertices[l.vertex_index].co; u.data[l.index].uv = (.5 + p.x / (2 * HALF), .5 + (p.z - CZ) / (2 * HALF))
m.materials.clear(); m.materials.append(bpy.data.materials.new('Galaxy'))
if m.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
bpy.ops.export_scene.fbx(filepath=A[1], use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP')
