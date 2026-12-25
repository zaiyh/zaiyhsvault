"""The Saturday board (LAB MELTDOWN): a big billboard on two short legs, like the update board in zaiyh's reference (2026-12-19, 5:10).
Out: blender/out/board/SM_SaturdayBoard.fbx (cm, the same picture on both sides, origin on the ground). Slots: 0 frame, 1 hazard border, 2 legs, 3 picture.
blender.exe -b -P saturday_board.py -- <out dir>"""
import bpy, sys, os
OUT = sys.argv[sys.argv.index('--') + 1]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
M = [bpy.data.materials.new(n) for n in ('Frame', 'Hazard', 'Legs', 'Picture')]; parts = []
def slab(name, size, at, bevel, mat, seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=at); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = seg; b.limit_method = 'ANGLE'; bpy.ops.object.modifier_apply(modifier='b')
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode='OBJECT')
    o.data.materials.append(M[mat]); parts.append(o); return o
W, H, MID = 6.0, 3.0, 2.55                                   # picture size and the height of its middle, metres
slab('frame', (W + .8, .34, H + .8), (0, 0, MID), .13, 0)
for y in (-.155, .155): slab('border', (W + .42, .10, H + .42), (0, y, MID), .03, 1, 2)
for x in (-2.05, 2.05):
    slab('leg', (.5, .3, 1.0), (x, .02, .5), .05, 2, 2); slab('foot', (1.3, 1.1, .16), (x, 0, .08), .05, 2, 2)
for k in (1, -1):                                            # front (-Y) and back (+Y), both readable
    a, z, y = k * W / 2, H / 2, -.215 * k
    d = bpy.data.meshes.new('picture'); d.from_pydata([(-a, y, MID - z), (a, y, MID - z), (a, y, MID + z), (-a, y, MID + z)], [], [(0, 1, 2, 3)])
    for l, uv in zip(d.uv_layers.new(name='UVMap').data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = uv
    d.materials.append(M[3]); p = bpy.data.objects.new('picture', d); bpy.context.collection.objects.link(p); parts.append(p)
    assert d.polygons[0].normal.y * k < 0, 'picture faces inward'
for q in parts: q.data.uv_layers[0].name = 'UVMap'
bpy.ops.object.select_all(action='DESELECT')
for q in parts: q.select_set(True)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = bpy.context.object; o.name = 'SM_SaturdayBoard'
bpy.context.scene.cursor.location = (0, 0, 0); bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
o.data.calc_loop_triangles(); zs = [v.co.z for v in o.data.vertices]
assert abs(min(zs)) < .001 and [m.name for m in o.data.materials] == ['Frame', 'Hazard', 'Legs', 'Picture'], (min(zs), [m.name for m in o.data.materials])
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_SaturdayBoard.fbx'), use_selection=True, object_types={'MESH'}, mesh_smooth_type='FACE', add_leaf_bones=False)
print('BOARD ok', len(o.data.loop_triangles), 'triangles, height', round(max(zs), 2))
