"""Meshy raw FBX -> static game prop (no rig): feet on z=0, centred, height H metres, decimated, Meshy UVs/textures kept.
Also renders an orthographic front view (transparent bg) and prints the model bounds so a hole/screen can be measured.
blender.exe -b -P meshy_static.py -- <raw.fbx> <out_dir> <SM_Name> <height_m> [tris] [yaw_deg]"""
import bpy, math, os, sys

a = sys.argv[sys.argv.index('--') + 1:]
RAW, OUT, NAME, H = a[0], a[1], a[2], float(a[3])
TRIS = int(a[4]) if len(a) > 4 else 20000
YAW = math.radians(float(a[5])) if len(a) > 5 else 0.0
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
bpy.ops.import_scene.fbx(filepath=RAW)
o = [x for x in bpy.data.objects if x.type == 'MESH'][0]
bpy.context.view_layer.objects.active = o
o.select_set(True)
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
o.rotation_euler.z += YAW
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for x in [x for x in bpy.data.objects if x != o]:
    bpy.data.objects.remove(x, do_unlink=True)
vs = [v.co for v in o.data.vertices]
z0, z1 = min(v.z for v in vs), max(v.z for v in vs)
s = H / (z1 - z0)
o.scale = (s, s, s)
bpy.ops.object.transform_apply(scale=True)
vs = [v.co for v in o.data.vertices]
cx = (min(v.x for v in vs) + max(v.x for v in vs)) / 2
cy = (min(v.y for v in vs) + max(v.y for v in vs)) / 2
z0 = min(v.z for v in vs)
o.location = (-cx, -cy, -z0)
bpy.ops.object.transform_apply(location=True)
n = len(o.data.polygons)
if n > TRIS:
    d = o.modifiers.new('d', 'DECIMATE'); d.ratio = TRIS / n
    bpy.ops.object.modifier_apply(modifier='d')
o.name = NAME
vs = [v.co for v in o.data.vertices]
B = [(min(v[k] for v in vs), max(v[k] for v in vs)) for k in range(3)]
print('BOUNDS', NAME, [(round(lo, 3), round(hi, 3)) for lo, hi in B], 'tris', len(o.data.polygons))
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, NAME + '.fbx'), use_selection=True, apply_unit_scale=True,
                         mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP')
# ortho front render: camera on -Y looking +Y; 1 px = W/RES metres; image x maps to world x, image y to world z
RES = 512
W = max(B[0][1] - B[0][0], B[2][1] - B[2][0]) * 1.1
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = W
co = bpy.data.objects.new('c', cam); S.collection.objects.link(co)
co.location = (0, B[1][0] - 10, (B[2][0] + B[2][1]) / 2); co.rotation_euler = (math.radians(90), 0, 0)
S.camera = co
sun = bpy.data.lights.new('s', 'SUN'); sun.energy = 3
so = bpy.data.objects.new('s', sun); S.collection.objects.link(so); so.rotation_euler = (math.radians(60), 0, math.radians(20))
S.render.engine = 'BLENDER_WORKBENCH'
S.render.film_transparent = True
S.render.resolution_x = S.render.resolution_y = RES
S.render.filepath = os.path.join(OUT, NAME + '_front.png')
bpy.ops.render.render(write_still=True)
print('ORTHO', NAME, 'scale_m', round(W, 4), 'centre_z', round((B[2][0] + B[2][1]) / 2, 4))
