"""Two props for the boss fight: SM_MiniUniverse, the glass ball with a galaxy inside that he throws (radius 60 cm; slots Sky, Galaxy, Glass),
and SM_BossRing, the shockwave of his slam (a wall in a circle, radius and height 100 cm, scaled by the game; slot Wave).
blender -b -P blender/boss_props.py"""
import bpy, bmesh, math, os
from mathutils import Matrix, Vector
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
def save(name, bm, slots):
    bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new(name); bm.to_mesh(me); [me.materials.append(bpy.data.materials.new(n)) for n in slots]
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.select_set(True)
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, name + '.fbx'), use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False); print('PROP', name, len(me.polygons), 'faces', [round(d, 2) for d in o.dimensions])
def ball(bm, r, slot, inward, U=48, V=24):
    u0, u1 = bm.loops.layers.uv.verify(), bm.loops.layers.uv.get('Stars') or bm.loops.layers.uv.new('Stars')
    pt = lambda i, j: Vector((math.sin(math.pi * j / V) * math.cos(2 * math.pi * i / U), math.sin(math.pi * j / V) * math.sin(2 * math.pi * i / U), math.cos(math.pi * j / V))) * r
    vs = {(i, j): bm.verts.new(pt(i, j)) for j in range(V + 1) for i in range(U if 0 < j < V else 1)}; g = lambda i, j: vs[(i % U if 0 < j < V else 0, j)]
    for j in range(V):
        for i in range(U):
            c = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; c = [q for k, q in enumerate(c) if g(*q) not in [g(*p) for p in c[:k]]]; c = c[::-1] if inward else c
            f = bm.faces.new([g(*q) for q in c]); f.smooth = True; f.material_index = slot
            for l, (a, b) in zip(f.loops, c): l[u0].uv = (a / U, 1 - b / V); l[u1].uv = (a / U, .5 - .5 * b / V)
bm = bmesh.new(); bm.loops.layers.uv.new('UVMap'); bm.loops.layers.uv.new('Stars'); ball(bm, .565, 0, True); bm.loops.layers.uv.verify()
t = Matrix.Rotation(math.radians(52), 3, 'X') @ Matrix.Rotation(math.radians(18), 3, 'Y'); q = [bm.verts.new(t @ Vector((a * .55, b * .55, 0))) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; f = bm.faces.new(q); f.material_index = 1
for l, uv in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[bm.loops.layers.uv[0]].uv = uv; l[bm.loops.layers.uv[1]].uv = uv
ball(bm, .60, 2, False); bm.normal_update()
assert all(f.normal.dot(f.calc_center_median()) * (-1 if f.material_index == 0 else 1) > 0 for f in bm.faces if f.material_index != 1), 'a ball faces the wrong way'
save('SM_MiniUniverse', bm, ('Sky', 'Galaxy', 'Glass'))
bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap'); N, H = 96, 6                         # leans outwards like a breaking wave; 20 texture lengths around, so the flow closes without a seam
pt = lambda i, j: Vector((math.cos(2 * math.pi * i / N), math.sin(2 * math.pi * i / N), 0)) * (.86 + .14 * (j / H) ** 2) + Vector((0, 0, j / H))
vs = [[bm.verts.new(pt(i, j)) for i in range(N)] for j in range(H + 1)]
for j in range(H):
    for i in range(N):
        f = bm.faces.new([vs[j][i], vs[j][(i + 1) % N], vs[j + 1][(i + 1) % N], vs[j + 1][i]]); f.smooth = True
        for l, (a, b) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))): l[uv].uv = (a / N * 20, b / H)
save('SM_BossRing', bm, ('Wave',))
