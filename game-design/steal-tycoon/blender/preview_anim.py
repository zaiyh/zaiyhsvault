"""4 side-view frames across an animated GLB/FBX's action, side by side in one PNG.
blender.exe -b -P preview_anim.py -- <file.glb|fbx> <out.png>"""
import bpy, math, os, sys

SRC, OUT = sys.argv[sys.argv.index('--') + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
(bpy.ops.import_scene.gltf if SRC.lower().endswith('.glb') else bpy.ops.import_scene.fbx)(filepath=SRC)
meshes = [o for o in bpy.data.objects if o.type == 'MESH']
arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
act = arm.animation_data.action if arm.animation_data and arm.animation_data.action else bpy.data.actions[0]
f0, f1 = map(int, act.frame_range)
S.frame_set(f0)
dg = bpy.context.evaluated_depsgraph_get()
zs = [(o.evaluated_get(dg).matrix_world @ v.co).z for o in meshes for v in o.evaluated_get(dg).to_mesh().vertices]
H = max(zs) - min(zs)
S.render.engine = 'BLENDER_EEVEE'
S.render.resolution_x, S.render.resolution_y = 1200, 340
S.render.film_transparent = False
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True
S.world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.55, 0.57, 0.62, 1)
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sun.data.energy = 3
sun.rotation_euler = (math.radians(50), 0, math.radians(-30)); S.collection.objects.link(sun)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); cam.data.type = 'ORTHO'
S.collection.objects.link(cam); S.camera = cam
# 4 copies of the time: render each frame into its own strip via border render is fiddly; render 4 PNGs and stitch
cam.data.ortho_scale = H * 1.6
cam.location = (H * 5, 0, min(zs) + H * 0.5); cam.rotation_euler = (math.radians(90), 0, math.radians(90))
S.render.resolution_x = 300
tmp = []
for i in range(4):
    S.frame_set(f0 + round(i * (f1 - f0) / 4))
    p = OUT + f'.{i}.png'; S.render.filepath = p; bpy.ops.render.render(write_still=True); tmp.append(p)
imgs = [bpy.data.images.load(p) for p in tmp]
w, h = imgs[0].size
out = bpy.data.images.new('strip', w * 4, h)
px = [0.0] * (w * 4 * h * 4)
for i, im in enumerate(imgs):
    src = list(im.pixels)
    for y in range(h):
        px[(y * w * 4 + i * w) * 4:(y * w * 4 + i * w + w) * 4] = src[y * w * 4:(y + 1) * w * 4]
out.pixels = px
out.filepath_raw = OUT; out.file_format = 'PNG'; out.save()
for p in tmp:
    os.remove(p)
print('DONE', OUT, 'frames', f0, f1, 'H', round(H, 3))
