# Mocap -> blocky rig clip. Uses Blender (pip install bpy) only as a prep tool; the engine still renders in Three.js.
#   python3 -I scripts/mocap_retarget.py <in.glb|in.fbx> <action> <out.json> [startSec] [lengthSec]
# Reads a Mixamo-rigged file, samples it at 30 fps and writes engine clip tracks (degrees, see src/engine/anim/clips.ts):
#   L/R.shoulderPitch, L/R.armZ           whole-arm direction (shoulder -> hand) in the chest frame
#   L/R.hipPitch, L/R.hipRoll             whole-leg direction (hip -> foot) in the hips frame
#   headPitch, headYaw                    head facing in the chest frame
#   torsoPitch                            chest lean relative to the hips;  rootY  hip bounce, scaled to the 2-unit leg
# The blocky rig has no elbows, knees, spine twist or body yaw, so those parts of the motion are dropped.
import sys, math, json, bpy
from mathutils import Vector, Matrix

src, action, out = sys.argv[1], sys.argv[2], sys.argv[3]
start = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
length = float(sys.argv[5]) if len(sys.argv) > 5 else None

bpy.ops.wm.read_factory_settings(use_empty=True)
(bpy.ops.import_scene.fbx if src.lower().endswith(".fbx") else bpy.ops.import_scene.gltf)(filepath=src)
arm = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]
arm.animation_data_create(); arm.animation_data.action = bpy.data.actions[action]
sc = bpy.context.scene; src_fps = sc.render.fps / sc.render.fps_base
f0, f1 = bpy.data.actions[action].frame_range
pre = next(b.name.split("Hips")[0] for b in arm.data.bones if b.name.endswith("Hips"))

def P(name):  # bone head in world space, converted to the engine's axes (Y up, character faces +Z, its left is +X)
    v = arm.matrix_world @ arm.pose.bones[pre + name].head
    return Vector((v.x, v.z, -v.y))

def frame(left, right, low, high):  # orthonormal body frame: X = to the character's left, Y = up, Z = forward
    x = (P(left) - P(right)).normalized(); y = (P(high) - P(low)); y = (y - x * y.dot(x)).normalized()
    return Matrix((x, y, x.cross(y))).transposed()  # columns are the axes

def arm_angles(d, s):
    sx = 1 if s == "L" else -1
    z = math.asin(max(-1, min(1, d.x))); p = math.atan2(d.z, -d.y)
    return p, z, sx

def sample(t):
    sc.frame_set(int(t), subframe=t - int(t))
    chest = frame("LeftArm", "RightArm", "Spine", "Neck")
    hips = frame("LeftUpLeg", "RightUpLeg", "Hips", "Spine1")
    cT, hT = chest.transposed(), hips.transposed()
    r = {}
    for s, side in (("L", "Left"), ("R", "Right")):
        d = (cT @ (P(side + "Hand") - P(side + "Arm"))).normalized()
        p, z, sx = arm_angles(d, s); r[s + ".arm"] = (p, z, sx)
        d = (hT @ (P(side + "Foot") - P(side + "UpLeg"))).normalized()
        r[s + ".hipPitch"] = math.degrees(math.asin(max(-1, min(1, d.z))))
        r[s + ".hipRoll"] = (1 if s == "L" else -1) * math.degrees(math.atan2(d.x, -d.y))
    f = (cT @ (P("HeadTop_End") - P("Head"))).normalized()  # head up vector; its tilt gives pitch and yaw cues
    side = (arm.matrix_world.to_3x3() @ arm.pose.bones[pre + "Head"].matrix.to_3x3()) @ Vector((1, 0, 0))
    side = cT @ Vector((side.x, side.z, -side.y))
    r["headPitch"] = math.degrees(math.asin(max(-1, min(1, f.z))))   # top of the head tipping forward = looking down
    r["headYaw"] = math.degrees(math.atan2(-side.z, side.x))  # the head's left axis swinging forward = turning right
    up = hT @ chest.col[1]
    r["torsoPitch"] = math.degrees(math.atan2(up.z, up.y))
    r["hipsY"] = P("Hips").y
    return r

arm.data.pose_position = "REST"; sc.frame_set(int(f0)); headRest = sample(f0)["headPitch"]; arm.data.pose_position = "POSE"
sc.frame_set(int(f0)); legLen = (P("LeftFoot") - P("LeftUpLeg")).length
first = f0 + start * src_fps
end = f1 if length is None else min(f1, first + length * src_fps)
n = int((end - first) / src_fps * 30)
rows = [sample(first + k * src_fps / 30) for k in range(n + 1)]
base = sorted(r["hipsY"] for r in rows)[len(rows) // 2]  # median hip height = standing
yaw0 = sorted(r["headYaw"] for r in rows)[len(rows) // 2]  # median facing = straight ahead

tracks = {}
def put(name, vals):
    out_keys, prev = [], None
    for k, v in enumerate(vals):
        if prev is not None:  # unwrap angles so the evaluator never spins through 360
            while v - prev > 180: v -= 360
            while v - prev < -180: v += 360
        prev = v; out_keys.append({"f": k, "v": round(v, 2), **({"ease": "linear"} if k else {})})
    if name.endswith("Pitch") and out_keys:  # shift whole turns so the clip starts within -180..180
        turn = 360 * round(out_keys[0]["v"] / 360)
        for k in out_keys: k["v"] = round(k["v"] - turn, 2)
    tracks[name] = out_keys
for s in ("L", "R"):
    pitches, rolls, prev = [], [], None
    for r in rows:
        p, z, sx = r[s + ".arm"]
        # one arm direction has two (pitch, z) answers: (p, z) and (p + 180, 180 - z), plus 360 turns of pitch.
        # Take the one closest to the previous frame so the arm never flips or spins near straight-out poses.
        cands = [(p + k * 2 * math.pi, z) for k in (-1, 0, 1)] + [(p + math.pi + k * 2 * math.pi, math.pi - z) for k in (-2, -1, 0)]
        p, z = min(cands, key=lambda c: (c[0] - prev[0]) ** 2 + (c[1] - prev[1]) ** 2) if prev else min(cands, key=lambda c: abs(c[1]))
        prev = (p, z)
        pitches.append(math.degrees(p)); rolls.append(math.degrees(z))
    # armZ is the raw sideways rotation (see Avatar.setPose); shoulderRoll's sign flip at pitch 90 would make mocap pop
    put(s + ".shoulderPitch", pitches); put(s + ".armZ", rolls)
    put(s + ".hipPitch", [r[s + ".hipPitch"] for r in rows]); put(s + ".hipRoll", [r[s + ".hipRoll"] for r in rows])
put("headPitch", [r["headPitch"] - headRest for r in rows])  # the rig's resting head tilt counts as level
put("headYaw", [r["headYaw"] - yaw0 for r in rows])
put("torsoPitch", [r["torsoPitch"] for r in rows])
put("rootY", [(r["hipsY"] - base) / legLen * 2 for r in rows])
json.dump({"source": src.split("/")[-1], "action": action, "frames": n + 1, "tracks": tracks}, open(out, "w"))
print("wrote", out, n + 1, "frames")
