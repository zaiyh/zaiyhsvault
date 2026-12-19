"""4-legged trot for a game model whose legs stand at the 4 corners (Hexhound, Brainstalker).
blender.exe -b -P quad_walk.py -- <game.fbx> <color.png> <out_walk.fbx> <hip_frac> [swing_deg] [leg_radius_frac]
Fresh rig: body + 4 leg bones (hip at hip_frac * height over each corner's foot centroid). Leg vertices = below the hip,
in that corner's quadrant, weight fading in over the top 30 % of the leg. Diagonal pairs swing together, body bobs.
Model faces -Y, feet at z=0, centred."""
import bpy, math, sys
from mathutils import Vector, Quaternion

a = sys.argv[sys.argv.index('--') + 1:]
FBX, COLOR, OUT, HIP = a[0], a[1], a[2], float(a[3])
SWING = math.radians(float(a[4]) if len(a) > 4 else 24)
RAD = float(a[5]) if len(a) > 5 else 0.2   # leg column radius around the foot centroid, x height
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.fps = 30
bpy.ops.import_scene.fbx(filepath=FBX)
me = [o for o in bpy.data.objects if o.type == 'MESH'][0]
for m in list(me.modifiers):
    me.modifiers.remove(m)
bpy.context.view_layer.objects.active = me
me.select_set(True)
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for o in [o for o in bpy.data.objects if o.type != 'MESH']:
    bpy.data.objects.remove(o)
me.vertex_groups.clear()
V = me.data.vertices
H = max(v.co.z for v in V)
cx = sum(v.co.x for v in V) / len(V)
cy = sum(v.co.y for v in V) / len(V)
zh = HIP * H
legs = {}
for sx, sy, n in ((1, -1, 'leg_FR'), (-1, -1, 'leg_FL'), (1, 1, 'leg_BR'), (-1, 1, 'leg_BL')):   # front = -Y
    feet = [v.co for v in V if v.co.z < 0.12 * H and (v.co.x - cx) * sx > 0 and (v.co.y - cy) * sy > 0]
    c = sum(feet, Vector()) / len(feet) if feet else Vector((cx + sx * 0.2 * H, cy + sy * 0.2 * H, 0))
    legs[n] = (sx, sy, Vector((c.x, c.y, zh)))
    print(n, 'feet verts', len(feet), 'hip', tuple(round(x, 2) for x in legs[n][2]))

arm = bpy.data.objects.new('Armature', bpy.data.armatures.new('Armature'))
S.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT')
eb = arm.data.edit_bones
b = eb.new('body')
b.head, b.tail = (cx, cy, 0.05 * H), (cx, cy, 0.6 * H)
for n, (sx, sy, hip) in legs.items():
    l = eb.new(n)
    l.head, l.tail, l.parent = hip, (hip.x, hip.y, 0.0), b
bpy.ops.object.mode_set(mode='OBJECT')
g = {n: me.vertex_groups.new(name=n) for n in ['body'] + list(legs)}
for v in V:
    w = 0.0
    if v.co.z < zh:
        best = max(legs.items(), key=lambda kv: (v.co.x - cx) * kv[1][0] + (v.co.y - cy) * kv[1][1])
        hip = best[1][2]
        d = math.hypot(v.co.x - hip.x, v.co.y - hip.y) / (RAD * H)   # belly/chest outside the leg column stay on the body
        r = min(1.0, max(0.0, (1.3 - d) / 0.3))
        t = min(1.0, (zh - v.co.z) / (0.3 * zh))
        w = t * t * (3 - 2 * t) * r * r * (3 - 2 * r)
        if w > 0:
            g[best[0]].add([v.index], w, 'REPLACE')
    g['body'].add([v.index], 1 - w, 'REPLACE')
me.parent = arm
me.modifiers.new('arm', 'ARMATURE').object = arm
mat = bpy.data.materials.new('Mon'); mat.use_nodes = True
tex = mat.node_tree.nodes.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(COLOR)
mat.node_tree.links.new(tex.outputs['Color'], mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
me.data.materials.clear(); me.data.materials.append(mat)


def wq(bn, qworld):
    R = arm.data.bones[bn].matrix_local.to_3x3()
    return (R.inverted() @ qworld.to_matrix() @ R).to_quaternion()


pb = arm.pose.bones
for p in pb:
    p.rotation_mode = 'QUATERNION'
N = 20   # frames per stride at 30 fps
for f in range(N + 1):
    t = 2 * math.pi * f / N
    for n, (sx, sy, hip) in legs.items():
        ph = 0.0 if (sx * sy) > 0 else math.pi          # diagonal pairs together
        pb[n].rotation_quaternion = wq(n, Quaternion((1, 0, 0), SWING * math.sin(t + ph)))
        pb[n].keyframe_insert('rotation_quaternion', frame=f + 1)
    pb['body'].location = (0, 0.025 * H * abs(math.sin(t)), 0)
    pb['body'].rotation_quaternion = wq('body', Quaternion((0, 1, 0), math.radians(2.5) * math.sin(t)))
    pb['body'].keyframe_insert('location', frame=f + 1)
    pb['body'].keyframe_insert('rotation_quaternion', frame=f + 1)
S.frame_start, S.frame_end = 1, N
arm.animation_data.action.name = 'Walk'
bpy.ops.object.select_all(action='DESELECT')
arm.select_set(True); me.select_set(True)
bpy.ops.export_scene.fbx(filepath=OUT, use_selection=True, apply_unit_scale=True, object_types={'ARMATURE', 'MESH'},
                         add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=False,
                         bake_anim_use_nla_strips=False, path_mode='STRIP')
print('DONE', OUT)
