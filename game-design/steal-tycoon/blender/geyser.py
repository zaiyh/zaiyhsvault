"""SM_Geyser: an energy fountain for the wave / event show (verse/wave_show.verse). Same material and UVs as SM_WaveWall: u = around, v = 0 at the ground .. 1 at the tip.
blender -b -P geyser.py -- <absolute out dir>. Origin on the ground, 15 m tall, about 6 m wide, two layers of water plus a splash crown."""
import bpy, sys, math, random
out = sys.argv[sys.argv.index('--') + 1]; bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(4)
def shell(prof, seg, wob, turns, ph):
    vs, fs, uv = [], [], []
    for j, (r, z, v) in enumerate(prof):
        for i in range(seg + 1):
            a = 2 * math.pi * (i / seg) + turns * 2 * math.pi * v; k = 1 + wob * math.sin(3 * a + ph + 5 * v) + wob * .6 * math.sin(5 * a - ph * 2)
            vs.append((r * k * math.cos(a), r * k * math.sin(a), z)); uv.append((i / seg * 2.0, v))
    for j in range(len(prof) - 1):
        for i in range(seg): a = j * (seg + 1) + i; fs.append((a, a + 1, a + seg + 2, a + seg + 1))
    return vs, fs, uv
col = lambda R, H: [(R * r, H * z, v) for r, z, v in ((2.3, 0, 0), (1.45, .05, .08), (1.0, .14, .18), (.82, .28, .32), (.78, .45, .48), (.86, .62, .62), (1.0, .77, .74), (1.25, .90, .83), (1.6, .985, .90), (2.0, 1.0, .945), (2.35, .95, .975), (2.6, .84, 1.0))]
crown = [(1.6, 0, 0), (2.5, .9, .35), (3.3, 1.5, .7), (3.9, 1.35, 1.0)]
V, F, U = [], [], []
for pr, seg, wob, tu, ph in ((col(1.05, 15.0), 40, .12, .35, 0), (col(.62, 12.2), 28, .15, -.5, 2.1), (crown, 40, .14, .1, 1.0)):
    v, f, u = shell(pr, seg, wob, tu, ph); n = len(V); V += v; U += u; F += [tuple(q + n for q in p) for p in f]
me = bpy.data.meshes.new('SM_Geyser'); me.from_pydata(V, [], F); l = me.uv_layers.new(name='UVMap')
for p in me.polygons:
    p.use_smooth = True
    for li in p.loop_indices: l.data[li].uv = U[me.loops[li].vertex_index]
me.materials.append(bpy.data.materials.new('Wave')); ob = bpy.data.objects.new('SM_Geyser', me); bpy.context.scene.collection.objects.link(ob); ob.select_set(True); bpy.context.view_layer.objects.active = ob
bpy.ops.export_scene.fbx(filepath=out + '/SM_Geyser.fbx', use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP')
print('GEYSER tris', sum(len(p.vertices) - 2 for p in me.polygons), 'size', [round(d, 2) for d in ob.dimensions])
