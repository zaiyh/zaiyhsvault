"""Slap animation preview from a Fortnite-like camera, using the poses and the curve in verse/slap_glove.verse.
blender.exe -b -P slap_preview.py -- <SM_SlapPaw.fbx> <color.png> <slap_glove.verse> <out_dir> <new|old> [first last]   (30 fps frames)"""
import bpy, math, re, sys, os
from mathutils import Matrix, Vector
A = sys.argv[sys.argv.index('--') + 1:]; FBX, COL, VERSE, OUT, MODE = A[:5]; FR = range(int(A[5]), int(A[6]) + 1) if len(A) > 6 else range(26)
os.makedirs(OUT, exist_ok=True)
K = [(float(t), [float(x) for x in p.split(',')]) for t, p in re.findall(r'slap_key\{At := ([\d.]+), Pose := array\{([^}]*)\}\}', open(VERSE, encoding='utf-8').read())]
def slope(i, n): return (K[i + 1][1][n] - K[i - 1][1][n]) / (K[i + 1][0] - K[i - 1][0]) if 0 < i < len(K) - 1 else 0
def pose(t):
    if MODE == 'old': return [75, -5, 10, 100 * math.sin(math.pi * t / .27) if t < .27 else 0, 0, 0, 1, 1]
    i = max(k for k in range(len(K) - 1) if K[k][0] <= t); h = K[i + 1][0] - K[i][0]; u = min(1, (t - K[i][0]) / h); v = 1 - u
    return [a * (1 + 2 * u) * v * v + b * (3 - 2 * u) * u * u + (slope(i, n) * v - slope(i + 1, n) * u) * h * u * v for n, (a, b) in enumerate(zip(K[i][1], K[i + 1][1]))]
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
bpy.ops.import_scene.fbx(filepath=FBX); paw = [x for x in bpy.data.objects if x.type == 'MESH'][0]
bpy.context.view_layer.objects.active = paw; paw.select_set(True); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
def mat(c, tex=None):
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = .5
    if tex: n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(tex); m.node_tree.links.new(n.outputs[0], b.inputs[0])
    return m
paw.data.materials.clear(); paw.data.materials.append(mat((1, 1, 1), COL))
def person(x, y, c):   # 1.8 m stand-in
    m = mat(c)
    for r, d, z in ((.2, .75, 1.12), (.09, .8, .4)):
        for s in ((0,) if r > .1 else (-.11, .11)):
            bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=(x, y + s, z)); bpy.context.object.data.materials.append(m)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.14, location=(x, y, 1.66)); bpy.context.object.data.materials.append(m)
person(0, 0, (.25, .22, .3)); person(2.5, 0, (.75, .3, .15))
bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.data.materials.append(mat((.12, .3, .14)))
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; S.world.node_tree.nodes['Background'].inputs[0].default_value = (.35, .4, .6, 1)
l = bpy.data.lights.new('s', 'SUN'); l.energy = 3; q = bpy.data.objects.new('s', l); S.collection.objects.link(q); q.rotation_euler = (.7, -.5, 0)
cam = bpy.data.cameras.new('c'); cam.angle = math.radians(80); c = bpy.data.objects.new('c', cam); S.collection.objects.link(c); S.camera = c
c.location = (-2.9, -.4, 1.95); c.rotation_euler = Vector((1, 0, -.12)).to_track_quat('-Z', 'Y').to_euler()
S.render.engine = 'CYCLES'; S.cycles.samples = 8; S.cycles.use_denoising = False; S.render.resolution_x, S.render.resolution_y = 640, 400; S.view_settings.view_transform = 'Standard'
S.render.use_persistent_data = True
R = lambda a, ax: Matrix.Rotation(math.radians(a), 4, ax)
for f in FR:
    r, u, w, turn, tilt, twist, size, st = pose(f / 30)
    # Verse axes Forward/Left/Up = Blender X/Y/Z, both right-handed; the anchor is at the character's middle (0.96 m)
    paw.matrix_world = Matrix.Translation((w / 100, -r / 100, .96 + u / 100)) @ R(turn - 90, 'Z') @ R(twist, 'X') @ R(tilt, 'Y') @ Matrix.Diagonal((size * st, size, size, 1))
    S.render.filepath = f'{OUT}/{MODE}_{f:02d}.png'; bpy.ops.render.render(write_still=True)
