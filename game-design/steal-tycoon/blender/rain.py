# SM_Rain (2026-12-22): 7,000 falling drops + 600 ground splashes, one quad each, for uefn/build_rain.py. The material moves every quad around the
# player's own camera; UV1 = where the drop starts (x, y, 0-1 of the box), UV2 = (start height, random 0-1; +1 = splash). blender -b -P rain.py -- <abs out folder>
import bpy, sys, random
out = sys.argv[sys.argv.index('--') + 1]; random.seed(7); bpy.ops.wm.read_factory_settings(use_empty=True)
V, F, A, B, C = [], [], [], [], []
for i in range(7600):
    x, y, z, r = (random.random() for _ in range(4)); r = r * .998 + .001 + (i >= 7000); X, Y, Z = -45 + 190 * random.random(), -48 + 96 * random.random(), 10 * random.random(); n = len(V)
    for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)): V.append((X + u * .1, Y, Z + v * .1)); A.append((u, v)); B.append((x, 1 - y)); C.append((z, 1 - r))   # 1 - v: Unreal flips V on import
    F.append((n, n + 1, n + 2, n + 3))
me = bpy.data.meshes.new('SM_Rain'); me.from_pydata(V, [], F)
for nm, d in (('UVMap', A), ('Start', B), ('Rand', C)):
    l = me.uv_layers.new(name=nm)
    for p in me.polygons:
        for li in p.loop_indices: l.data[li].uv = d[me.loops[li].vertex_index]
me.materials.append(bpy.data.materials.new('Rain')); ob = bpy.data.objects.new('SM_Rain', me); bpy.context.scene.collection.objects.link(ob); ob.select_set(True); bpy.context.view_layer.objects.active = ob
bpy.ops.export_scene.fbx(filepath=out + '/SM_Rain.fbx', use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP')
print('RAIN tris', 2 * len(F), 'size', [round(d, 1) for d in ob.dimensions])
