"""Moving loop on an existing game rig (body bone, + wing_L/R on bats) for monsters Meshy can't rig.
blender.exe -b -P walk_anims.py -- <game.fbx> <out_walk.fbx> <hop|pogo|crawl|glide|waddle|fly> [preview_dir]
Exports armature + mesh with ONE action (the walk loop) so UEFN can import it as an anim on the same skeleton.
The model faces -Y; the body bone points up (+Z), so bone-local Y = world up."""
import bpy, math, os, sys
from mathutils import Quaternion

a = sys.argv[sys.argv.index('--') + 1:]
FBX, OUT, KIND = a[:3]
PREV = a[3] if len(a) > 3 else None
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.fps = 30
bpy.ops.import_scene.fbx(filepath=FBX)
arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
me = [o for o in bpy.data.objects if o.type == 'MESH'][0]
for act in list(bpy.data.actions):
    bpy.data.actions.remove(act)
arm.animation_data_clear()
H = max((me.matrix_world @ v.co).z for v in me.data.vertices)   # model height in scene units
UP = H / arm.scale.z if arm.scale.z else H                        # bone-local up distance per model height
pb = arm.pose.bones
for p in pb:
    p.rotation_mode = 'QUATERNION'


def wq(bn, qworld):  # world-space rotation -> pose-bone local quaternion
    R = arm.data.bones[bn].matrix_local.to_3x3()
    return (R.inverted() @ qworld.to_matrix() @ R).to_quaternion()


N = {'hop': 20, 'pogo': 18, 'crawl': 30, 'glide': 30, 'waddle': 16, 'fly': 12}[KIND]   # frames per cycle at 30 fps
body = pb['body']
for f in range(N + 1):
    t = f / N                       # 0..1 around the cycle
    s = math.sin(2 * math.pi * t)
    up, sx, sy, roll, pitch = 0.0, 1.0, 1.0, 0.0, 0.0
    if KIND in ('hop', 'pogo'):     # one hop per cycle: squash on landing, stretch in the air
        air = max(0.0, math.sin(math.pi * t))
        up = (0.35 if KIND == 'pogo' else 0.22) * air
        land = max(0.0, 1 - min(t, 1 - t) * 8)          # 1 at t=0/1, gone by t=0.125
        k = 0.0 if KIND == 'pogo' else 1.0
        sy = 1 - 0.18 * land * k + 0.08 * air * k
        sx = 1 + 0.12 * land * k - 0.04 * air * k
        pitch = -6 * air if KIND == 'hop' else 0
    elif KIND == 'crawl':           # inchworm: stretch forward then bunch up
        sy = 1 + 0.10 * s
        sx = 1 - 0.04 * s
        up = 0.02 * max(0.0, s)
        pitch = 4 * s
    elif KIND == 'glide':           # tentacle scoot: pulse down/up with a side sway
        up = 0.05 * (1 - math.cos(2 * math.pi * t)) / 2
        sy = 1 - 0.07 * math.cos(2 * math.pi * t)
        sx = 1 + 0.05 * math.cos(2 * math.pi * t)
        roll = 5 * s
    elif KIND == 'waddle':          # side-to-side rock with a step bounce on each side
        roll = 9 * s
        up = 0.035 * abs(s)
    elif KIND == 'fly':             # fast flap, leaning forward, bob
        up = 0.08 + 0.04 * s
        pitch = 12
    body.location = (0, UP * up, 0)
    body.scale = (sx, sy, sx)
    q = Quaternion((0, 1, 0), math.radians(roll)) @ Quaternion((1, 0, 0), math.radians(-pitch))
    body.rotation_quaternion = wq('body', q)
    for d in ('location', 'scale', 'rotation_quaternion'):
        body.keyframe_insert(d, frame=f + 1)
    if KIND == 'fly' and 'wing_R' in pb:
        for sgn, n in ((1, 'wing_R'), (-1, 'wing_L')):
            pb[n].rotation_quaternion = wq(n, Quaternion((0, 1, 0), -sgn * 0.7 * s))
            pb[n].keyframe_insert('rotation_quaternion', frame=f + 1)
S.frame_start, S.frame_end = 1, N   # frame N+1 == frame 1, so the loop is seamless
arm.animation_data.action.name = 'Walk'

bpy.ops.object.select_all(action='DESELECT')
arm.select_set(True)
me.select_set(True)
bpy.ops.export_scene.fbx(filepath=OUT, use_selection=True, apply_unit_scale=True, object_types={'ARMATURE', 'MESH'},
                         add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=False,
                         bake_anim_use_nla_strips=False, path_mode='STRIP')
print('DONE', OUT, 'frames', N)

if PREV:   # 4 frames across the cycle, side view, one strip
    os.makedirs(PREV, exist_ok=True)
    S.render.engine = 'BLENDER_EEVEE'
    S.render.resolution_x, S.render.resolution_y = 360, 400
    S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True
    S.world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.55, 0.57, 0.62, 1)
    sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sun.data.energy = 3
    sun.rotation_euler = (math.radians(50), 0, math.radians(-30)); S.collection.objects.link(sun)
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); cam.data.type = 'ORTHO'
    cam.data.ortho_scale = H * 1.9; S.collection.objects.link(cam); S.camera = cam
    cam.location = (H * 4, 0, H * 0.6); cam.rotation_euler = (math.radians(90), 0, math.radians(90))
    base = os.path.splitext(os.path.basename(OUT))[0]
    for i in range(4):
        S.frame_set(1 + round(i * N / 4))
        S.render.filepath = os.path.join(PREV, f'{base}_{i}.png')
        bpy.ops.render.render(write_still=True)
