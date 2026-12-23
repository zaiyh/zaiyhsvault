"""The mutation wave you can see coming (zaiyh 2026-12-22 "overwhelming"): a curling wall of energy as wide as the map that sweeps
down the belt. Local +X = the way it travels, origin on the ground in the middle, metres. UV u = along the wall / 10 m, v = 0
ground .. 1 crest. blender.exe -b -P wave_wall.py -- <out.fbx> [preview.png]"""
import bpy, sys, math
A = sys.argv[sys.argv.index('--') + 1:]; bpy.ops.wm.read_factory_settings(use_empty=True)
W, H, NU, NV = 100.0, 15.0, 150, 22; vs, fs, uv = [], [], []
def prof(t):                                                       # side view: leans back, rises, curls forward at the crest
    a = -0.35 + 2.55 * t ** 1.55; return a
pts = [(0.0, 0.0)]
for k in range(NV): a = prof((k + .5) / NV); s = 1.36 / NV; pts.append((pts[-1][0] + math.sin(a) * s, pts[-1][1] + math.cos(a) * s))
top = max(p[1] for p in pts)
for i in range(NU + 1):
    u = i / NU; y = (u - .5) * W; crest = 1 + .16 * math.sin(u * 23) + .09 * math.sin(u * 57 + 1); lag = 7 * (2 * u - 1) ** 2 + 1.2 * math.sin(u * 19); mid = .72 + .28 * min(1, abs(y) / 14)   # lower over the belt so it doesn't hide the monsters
    for k, (x, z) in enumerate(pts): vs.append((x / top * H * .8 * crest - lag, y, z / top * H * crest * mid)); uv.append((y / 10, k / NV))
for i in range(NU):
    for k in range(NV): a = i * (NV + 1) + k; fs.append((a, a + NV + 1, a + NV + 2, a + 1))
m = bpy.data.meshes.new('SM_WaveWall'); m.from_pydata(vs, [], fs); l = m.uv_layers.new()
for lp in m.loops: l.data[lp.index].uv = uv[lp.vertex_index]
for p in m.polygons: p.use_smooth = True
o = bpy.data.objects.new('SM_WaveWall', m); bpy.context.scene.collection.objects.link(o); m.materials.append(bpy.data.materials.new('Wave')); bpy.context.view_layer.objects.active = o; o.select_set(True)
print('WAVE tris', len(fs) * 2, 'x', round(min(v[0] for v in vs), 1), round(max(v[0] for v in vs), 1), 'z', round(max(v[2] for v in vs), 1))
bpy.ops.export_scene.fbx(filepath=A[0], use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP')
