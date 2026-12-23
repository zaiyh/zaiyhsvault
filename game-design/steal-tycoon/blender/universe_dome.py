"""The boss event's sky: a ball around the whole map seen from inside (slot Sky) and a tilted spiral galaxy disc (slot Galaxy) behind
the boss, towards +X. 1 unit = 1 m. UV0 = the wrap-round nebula picture, UV1 = six flat star tiles so stars never stretch.
blender -b -P blender/universe_dome.py"""
import bpy, bmesh, math, os
from mathutils import Vector
R, N = 1100.0, 16
bpy.ops.wm.read_factory_settings(use_empty=True)
bm = bmesh.new(); u0 = bm.loops.layers.uv.new('UVMap'); u1 = bm.loops.layers.uv.new('Stars'); V = {}
def vert(d):
    k = tuple(round(c, 5) for c in d)
    if k not in V: V[k] = bm.verts.new(d * R)
    return V[k]
for ax in range(3):
    for sg in (1, -1):
        def dirn(i, j):
            a, b = math.tan((i / N - .5) * math.pi / 2), math.tan((j / N - .5) * math.pi / 2); v = [0, 0, 0]; v[ax] = sg; v[(ax + 1) % 3] = a; v[(ax + 2) % 3] = b; return Vector(v).normalized()
        for i in range(N):
            for j in range(N):
                c = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; c = c if sg > 0 else c[::-1]      # faces look inwards
                f = bm.faces.new([vert(dirn(*q)) for q in c]); f.smooth = True; mid = sum((dirn(*q) for q in c), Vector()) / 4; ml = math.atan2(mid.y, mid.x)
                for l, q in zip(f.loops, c):
                    d = dirn(*q); lon = math.atan2(d.y, d.x) if math.hypot(d.x, d.y) > 1e-4 else ml
                    while lon - ml > math.pi: lon -= 2 * math.pi
                    while lon - ml < -math.pi: lon += 2 * math.pi
                    l[u0].uv = (lon / (2 * math.pi) + .5, math.asin(max(-1, min(1, d.z))) / math.pi + .5); l[u1].uv = (q[0] / N, q[1] / N)
bm.normal_update(); assert all(f.normal.dot(f.calc_center_median()) < 0 for f in bm.faces), 'a face looks outwards'
# galaxy: centre 24 degrees up towards +X, 22 degrees in radius, leaned back so it reads as a disc
el = math.radians(24); c = Vector((math.cos(el), 0, math.sin(el))) * R * .97; r = R * .97 * math.tan(math.radians(22)); face = -c.normalized()
side = Vector((0, 1, 0)); up = face.cross(side).normalized();
q = [bm.verts.new(c + (side * a * math.cos(.35) + up * a * math.sin(.35)) * r + (up * b * math.cos(.35) - side * b * math.sin(.35)) * r * .62) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
f = bm.faces.new(q); f.normal_update()
if f.normal.dot(face) < 0: f.normal_flip()
f.material_index = 1
uv = {q[0]: (0, 0), q[1]: (1, 0), q[2]: (1, 1), q[3]: (0, 1)}
for l in f.loops: l[u0].uv = uv[l.vert]; l[u1].uv = uv[l.vert]
me = bpy.data.meshes.new('SM_Universe'); bm.to_mesh(me); [me.materials.append(bpy.data.materials.new(n)) for n in ('Sky', 'Galaxy')]
o = bpy.data.objects.new('SM_Universe', me); bpy.context.collection.objects.link(o); o.select_set(True)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'SM_Universe.fbx')
bpy.ops.export_scene.fbx(filepath=out, use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False); print('DOME', len(me.polygons), out)
