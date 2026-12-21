"""Close-up look check of a finished static prop with its real textures: front, back, 3/4 and top views, plus a
transparent front render for a UI icon.
blender.exe -b -P prop_closeups.py -- <SM.fbx> <color.png> <normal.png> <out_dir> [roughness]"""
import bpy, math, os, sys
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]
FBX, COL, NRM, OUT = a[:4]; ROUGH = float(a[4]) if len(a) > 4 else 0.35
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
bpy.ops.import_scene.fbx(filepath=FBX)
o = [x for x in bpy.data.objects if x.type == 'MESH'][0]
m = bpy.data.materials.new('m'); m.use_nodes = True; T = m.node_tree; b = T.nodes['Principled BSDF']
def img(p, data=False):
    n = T.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(p)
    if data: n.image.colorspace_settings.name = 'Non-Color'
    return n
T.links.new(img(COL).outputs['Color'], b.inputs['Base Color'])
nm = T.nodes.new('ShaderNodeNormalMap'); T.links.new(img(NRM, True).outputs['Color'], nm.inputs['Color']); T.links.new(nm.outputs['Normal'], b.inputs['Normal'])
b.inputs['Roughness'].default_value = ROUGH
o.data.materials.clear(); o.data.materials.append(m)
P = [o.matrix_world @ Vector(c) for c in o.bound_box]
lo = Vector([min(p[k] for p in P) for k in range(3)]); hi = Vector([max(p[k] for p in P) for k in range(3)])
C = (lo + hi) / 2; R = max(hi - lo)
print('BOUNDS', [round(v, 3) for v in lo], [round(v, 3) for v in hi], 'tris', len(o.data.polygons))
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; S.world.node_tree.nodes['Background'].inputs[0].default_value = (0.55, 0.6, 0.75, 1)
S.world.node_tree.nodes['Background'].inputs[1].default_value = 0.7
for rot, e in (((50, 0, 30), 3.0), ((60, 0, 200), 1.2)):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = e; q = bpy.data.objects.new('s', l); S.collection.objects.link(q); q.rotation_euler = [math.radians(x) for x in rot]
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = R * 1.12; co = bpy.data.objects.new('c', cam); S.collection.objects.link(co); S.camera = co
S.render.engine = 'CYCLES'; S.cycles.samples = 24; S.cycles.use_denoising = False; S.view_settings.view_transform = 'Standard'
S.render.film_transparent = True
for name, d, res in (('front', (0, -1, 0), 900), ('back', (0, 1, 0), 900), ('three', (0.75, -1, 0.35), 900), ('top', (0.02, -0.25, 1), 900)):
    d = Vector(d).normalized(); co.location = C + d * R * 3; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    S.render.resolution_x = S.render.resolution_y = res
    S.render.filepath = os.path.join(OUT, f'{name}.png'); bpy.ops.render.render(write_still=True)
