"""Lucky Wheel spinning disc (the stand is a Meshy model). Headless:
blender.exe -b -P lucky_wheel.py -- <out_dir>
Needs T_WheelFace.png in <out_dir> (run wheel_face.py first). Writes SM_LuckyWheel.fbx.
Disc lies in the XZ plane, face toward -Y, pivot = centre, axle along Y, radius 2.2 m.
Wedge K is centred at angle K*45 deg measured clockwise from straight up (the pointer), as seen from the front.
The order MUST match WheelPrizes in monster_lab_game.verse.
"""
import bpy, bmesh, sys, os, math

OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else os.path.dirname(__file__)
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# Prize wedges: (label lines, colour). Order = WheelPrizes in Verse.
WEDGES = [
    (("x2", "5 MIN"), (0.62, 0.15, 0.95)),
    (("CASH", "BAG"), (0.15, 0.75, 0.30)),
    (("x2", "10 MIN"), (0.95, 0.45, 0.10)),
    (("+5", "LUCK"), (0.10, 0.70, 0.90)),
    (("x2", "5 MIN"), (0.62, 0.15, 0.95)),
    (("+15", "LUCK"), (0.10, 0.45, 0.95)),
    (("x2", "10 MIN"), (0.95, 0.45, 0.10)),
    (("x2", "30 MIN"), (0.98, 0.80, 0.10)),
]
R = 2.2

# face texture comes from wheel_face.py (icons + Impact text)
img = bpy.data.images.load(os.path.join(OUT, 'T_WheelFace.png'))


# ---- mesh: face disc (UV = planar), back disc, rim tube with pegs, hub cap
MATS = {}


def mat(name, rgb, emit=0.0, tex=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1)
    if tex:
        t = m.node_tree.nodes.new('ShaderNodeTexImage')
        t.image = img
        m.node_tree.links.new(t.outputs['Color'], b.inputs['Base Color'])
    if emit:
        b.inputs['Emission Color'].default_value = (*rgb, 1)
        b.inputs['Emission Strength'].default_value = emit
    MATS[name] = m


mat('WheelFace', (1, 1, 1), tex=True)
mat('Rim', (0.95, 0.72, 0.15))
mat('Back', (0.10, 0.35, 0.40))
mat('Glow', (0.4, 1.0, 0.3), 4.0)

parts = []


def add(o, m):
    o.data.materials.append(MATS[m])
    parts.append(o)
    return o


# face disc: cylinder along Y
bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=R, depth=0.12, location=(0, 0, 0), rotation=(math.radians(90), 0, 0))
face = add(bpy.context.active_object, 'Back')
# front face gets the texture: separate front cap via a thin disc slightly in front
bpy.ops.mesh.primitive_circle_add(vertices=96, radius=R * 0.94, fill_type='NGON', location=(0, -0.061, 0), rotation=(math.radians(90), 0, 0))
front = add(bpy.context.active_object, 'WheelFace')
bm = bmesh.new()
bm.from_mesh(front.data)
uv = bm.loops.layers.uv.verify()
for f in bm.faces:
    for l in f.loops:
        v = l.vert.co   # local circle coords x, y (before object rotation): image up = local +y -> world +Z
        l[uv].uv = (0.5 + v.x / (2 * R * 0.94), 0.5 + v.y / (2 * R * 0.94))   # camera at -Y: world +X = screen right
bm.to_mesh(front.data)
bm.free()
# rim torus
bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=0.11, major_segments=96, minor_segments=16, location=(0, 0, 0), rotation=(math.radians(90), 0, 0))
add(bpy.context.active_object, 'Rim')
# pegs at wedge borders (glowing bulbs)
for k in range(8):
    a = math.radians(k * 45 + 22.5)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, segments=16, ring_count=8, location=(R * 0.9 * math.sin(a), -0.12, R * 0.9 * math.cos(a)))
    add(bpy.context.active_object, 'Glow')
# hub
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.3, depth=0.3, location=(0, -0.1, 0), rotation=(math.radians(90), 0, 0))
add(bpy.context.active_object, 'Rim')

for o in bpy.data.objects:
    o.select_set(o in parts)
bpy.context.view_layer.objects.active = front
bpy.ops.object.join()
o = bpy.context.active_object
o.name = 'SM_LuckyWheel'
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_LuckyWheel.fbx'), use_selection=True, apply_unit_scale=True,
                         mesh_smooth_type='FACE', add_leaf_bones=False)

# preview render from the front
cam = bpy.data.cameras.new('c')
co = bpy.data.objects.new('c', cam)
sc.collection.objects.link(co)
co.location = (0, -9, 0)
co.rotation_euler = (math.radians(90), 0, 0)
sc.camera = co
sun = bpy.data.lights.new('s', 'SUN')
so = bpy.data.objects.new('s', sun)
sc.collection.objects.link(so)
so.rotation_euler = (math.radians(70), 0, 0); sun.energy = 2.5; sc.view_settings.view_transform = "Standard"
sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
sc.render.resolution_x = sc.render.resolution_y = 512
sc.render.filepath = os.path.join(OUT, 'wheel_preview.png')
bpy.ops.render.render(write_still=True)
print('WHEEL OK')
