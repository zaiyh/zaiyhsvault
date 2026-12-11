# Mixamo FBX (no skin) -> small R6 motion JSON that Studio turns into KeyframeSequences.
# Run: blender.exe -b -P scripts/blender/mixamo_to_r6.py -- assets/mixamo/_incoming assets/mixamo/r6 [step]
# Each key: [t, torso pos xyz, torso quat, head quat, left arm, right arm, left leg, right leg] (quats x,y,z,w),
# all in Roblox axes. Torso/head are rotations relative to the rest pose; limbs are the swing from
# "hanging straight down" to the shoulder->hand / hip->foot direction, so R6's elbow-less blocks aim where the hand is.
import bpy, sys, json, os, glob
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index('--') + 1:]
SRC, DST = argv[0], argv[1]
STEP = int(argv[2]) if len(argv) > 2 else 2
LOOP = ('idle', 'looking', 'walk', 'talking', 'arguing', 'sitting')
NAMES = ['Hips', 'Spine2', 'Head', 'LeftArm', 'LeftHand', 'RightArm', 'RightHand',
         'LeftUpLeg', 'LeftFoot', 'RightUpLeg', 'RightFoot', 'LeftToeBase']
DOWN = Vector((0, -1, 0))
os.makedirs(DST, exist_ok=True)


def r(v):
    return [round(x, 4) for x in v]


def quat(q):  # Roblox CFrame.new(x,y,z, qx,qy,qz,qw) order
    return r((q.x, q.y, q.z, q.w))


for path in sorted(glob.glob(os.path.join(SRC, '*.fbx'))):
    name = os.path.splitext(os.path.basename(path))[0]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    pb = {p.name.split(':')[-1]: p for p in arm.pose.bones}
    B = {k: pb[k] for k in NAMES}
    f0, f1 = map(int, arm.animation_data.action.frame_range)
    mw = arm.matrix_world

    def rest_pos(k):
        return mw @ B[k].bone.head_local

    # Blender -> Roblox axes, from the rest pose itself (forward = ankle -> ball of foot).
    fwd = rest_pos('LeftToeBase') - rest_pos('LeftFoot')
    fwd.z = 0
    fwd.normalize()
    up = Vector((0, 0, 1))
    right = fwd.cross(up).normalized()
    Mb = Matrix((right, up, fwd)).transposed()
    Mr = Matrix(((1, 0, 0), (0, 1, 0), (0, 0, -1))).transposed()
    M = Mr @ Mb.transposed()
    scale = 2.0 / (rest_pos('LeftUpLeg').z - rest_pos('LeftFoot').z)  # R6 leg = 2 studs
    rest = {k: (mw @ B[k].bone.matrix_local).to_3x3().normalized().to_quaternion() for k in NAMES}
    hip0 = rest_pos('Hips')

    def to_rbx(q):
        return (M @ q.to_matrix() @ M.transposed()).to_quaternion()

    keys = []
    for f in range(f0, f1 + 1, STEP):
        bpy.context.scene.frame_set(f)
        W = {k: mw @ B[k].matrix for k in NAMES}
        pos = {k: W[k].to_translation() for k in NAMES}

        def delta(k):
            return to_rbx(W[k].to_3x3().normalized().to_quaternion() @ rest[k].inverted())

        torso = delta('Spine2')
        tinv = torso.inverted()
        head = tinv @ delta('Head')

        def limb(a, b):
            d = tinv @ (M @ (pos[b] - pos[a]))
            return DOWN.rotation_difference(d.normalized())

        off = M @ (pos['Hips'] - hip0) * scale
        keys.append([round((f - f0) / 30, 4)] + r(off) + quat(torso) + quat(head)
                    + quat(limb('LeftArm', 'LeftHand')) + quat(limb('RightArm', 'RightHand'))
                    + quat(limb('LeftUpLeg', 'LeftFoot')) + quat(limb('RightUpLeg', 'RightFoot')))

    out = {'name': name, 'loop': name.startswith(LOOP), 'len': keys[-1][0], 'k': keys}
    with open(os.path.join(DST, name + '.json'), 'w') as fh:
        json.dump(out, fh, separators=(',', ':'))
    print('OK', name, len(keys), 'keys', out['len'], 's')
