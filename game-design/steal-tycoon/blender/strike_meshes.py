# Meteor (lumpy rock + flame tail) and lightning bolt (jagged column) for the strike events. Units: cm in UEFN = 0.01 here.
# Run: blender -b -P strike_meshes.py  -> out/SM_Meteor.fbx, out/SM_Bolt.fbx
import bpy, bmesh, math, random, os
OUT = os.path.join(os.path.dirname(__file__), 'out'); random.seed(7)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def export(name):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, name + '.fbx'), use_selection=True, apply_scale_options='FBX_SCALE_UNITS', mesh_smooth_type='FACE', add_leaf_bones=False)
# meteor: 120 cm lumpy rock, tail going up and back (it falls from +X+Y+Z)
reset()
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.6)
rock = bpy.context.object
for v in rock.data.vertices: v.co *= 0.85 + random.random() * 0.3
bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.55, radius2=0.0, depth=2.6, location=(0, 0, 0))
tail = bpy.context.object
d = (0.9, 0.5, 3.0); L = math.sqrt(sum(c * c for c in d)); n = [c / L for c in d]
tail.location = [c * 1.3 for c in n]
tail.rotation_mode = 'QUATERNION'
from mathutils import Vector
tail.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector(n))
bpy.ops.object.select_all(action='SELECT'); bpy.context.view_layer.objects.active = rock; bpy.ops.object.join()
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); rock.name = 'SM_Meteor'
export('SM_Meteor')
# bolt: jagged zig-zag column 30 m tall, pivot at the bottom (where it hits)
reset()
bm = bmesh.new(); pts = []; x = y = 0.0
for i in range(13):
    z = i * 2.5
    pts.append((x, y, z)); x = random.uniform(-0.6, 0.6); y = random.uniform(-0.6, 0.6)
pts[0] = (0, 0, 0)
r = 0.12; rings = []
for (px, py, pz) in pts:
    ring = [bm.verts.new((px + r * math.cos(a * math.pi / 3), py + r * math.sin(a * math.pi / 3), pz)) for a in range(6)]
    rings.append(ring)
for a, b in zip(rings, rings[1:]):
    for k in range(6): bm.faces.new((a[k], a[(k + 1) % 6], b[(k + 1) % 6], b[k]))
bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
me = bpy.data.meshes.new('SM_Bolt'); bm.to_mesh(me); ob = bpy.data.objects.new('SM_Bolt', me); bpy.context.collection.objects.link(ob)
export('SM_Bolt')
print('STRIKE_OK')
