# Poses the mini beast with the same maths as walker_giant.verse Pose() (2026-12-18 scary pass) and renders stills,
# so zaiyh sees the new poses before playing, and the pose signs get checked.
# Run: blender.exe -b out_mini/mini_beast.blend -P pose_preview.py -- <out_dir>
import bpy, math, os, sys
from mathutils import Vector, Matrix
OUT = os.path.abspath(sys.argv[sys.argv.index("--") + 1]); os.makedirs(OUT, exist_ok=True)
SIZE = 0.38828
SOCKF = (-48.28, -48.28, -132.44, -132.44, 81.81, 81.81); SOCKL = (85.0, -85.0, 75.0, -75.0, 75.0, -75.0)
SOCKU = (-37.0, -37.0, -70.42, -70.42, 37.84, 37.84); BYAW = (70.0, -70.0, 125.0, -125.0, 40.0, -40.0)
PHASE = (0.0, math.pi, math.pi, 0.0, math.pi, 0.0); UPPER = (320.0,) * 4 + (300.0,) * 2; REACH = (670.0,) * 4 + (515.0,) * 2
NECKF, NECKU, BODYZ, CROUCHCM = 138.08, 113.06, 420.0, 140.0

def rot(yaw, up, roll):                   # Verse yaw/pitch/roll with the measured signs folded in: + yaw = left, + pitch = up
    return Matrix.Rotation(math.radians(yaw), 3, "Z") @ Matrix.Rotation(math.radians(-up), 3, "Y") @ Matrix.Rotation(math.radians(roll), 3, "X")

def sink(gait):
    T = (math.atan2(-math.sin(2 * gait), -math.cos(2 * gait)) + math.pi) / (2 * math.pi)
    return T / 0.15 if T < 0.15 else (1 - (T - 0.15) / 0.85) ** 2

def pose(gait=0.0, run=0.0, crouch=0.0, rear=0.0, look=0.0, tilt=0.0, at=(0, 0, 0)):
    P = {n: bpy.data.objects["SM_MiniBeast_" + n] for n in ("Torso", "Head", "Thigh", "Shin", "UpperArm", "Forearm")}
    made = []
    def put(src, loc, R):
        c = src.copy(); c.data = src.data; c.hide_render = False; bpy.context.scene.collection.objects.link(c)
        c.matrix_world = Matrix.Translation(Vector(at) + loc) @ R.to_4x4(); made.append(c)
    bob = SIZE * (-(10 + 18 * run) * sink(gait))                  # breathing left out: a still frame
    bodyz = SIZE * (BODYZ - CROUCHCM * crouch - 70 * run) + bob
    body_at = Vector((0, 0, bodyz)); BR = rot(4 * math.sin(gait), -(3 + 11 * run + 5 * crouch - 18 * rear), (3 + 4 * run) * math.sin(gait))
    put(P["Torso"], body_at * 0.01, BR)
    put(P["Head"], (body_at + BR @ Vector((NECKF * SIZE, 0, NECKU * SIZE))) * 0.01, rot(look, -(8 + 30 * crouch + 6 * run), tilt))
    for i in range(6):
        p = gait + PHASE[i]; fwd = -1 if BYAW[i] > 0 else 1; reaching = max(run, rear) if i >= 4 else 0.0
        limb_yaw = BYAW[i] * (1 - 0.6 * reaching) + fwd * (14 + 12 * run) * math.sin(p)
        hip = body_at + BR @ Vector((SOCKF[i] * SIZE, SOCKL[i] * SIZE, SOCKU[i] * SIZE))
        s = max(-0.95, min(0.95, (REACH[i] - hip.z / SIZE) / UPPER[i]))
        plant = math.degrees(math.atan2(s, math.sqrt(1 - s * s)))
        lift = (plant + (9 + 17 * run) * max(0, math.cos(p))) * (1 - reaching) + (12 + 14 * math.sin(p)) * reaching + (35 * rear if i >= 4 else 0)
        UR = rot(limb_yaw, lift, 0)
        knee = hip + UR @ Vector((UPPER[i] * SIZE, 0, 0))
        put(P["UpperArm" if i >= 4 else "Thigh"], hip * 0.01, UR)
        put(P["Forearm" if i >= 4 else "Shin"], knee * 0.01, rot(limb_yaw, reaching * (48 + 10 * math.sin(p)) - (1 - reaching) * (4 + 12 * run) * max(0, math.cos(p)), 0))
    return made

sc = bpy.context.scene
for o in list(sc.objects):                 # drop the old line-up copies, keep originals, lights, floor, camera
    if o.type == "MESH" and "." in o.name and o.data.name.startswith("SM_MiniBeast"):
        bpy.data.objects.remove(o)
sc.render.resolution_x, sc.render.resolution_y = 960, 720; sc.cycles.samples = 48
cam = sc.camera
def shot(name, made, loc, look_at, lens=35):
    cam.location = loc; cam.rotation_euler = (Vector(look_at) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens; cam.data.type = "PERSP"
    sc.render.filepath = os.path.join(OUT, "p_%s.png" % name); bpy.ops.render.render(write_still=True)
    for o in made:
        bpy.data.objects.remove(o)
mid = (0.2, 0, 1.3)
shot("1_stalk", pose(gait=0.25, run=0.0), (5.0, 4.2, 1.6), mid)
shot("2_peer", pose(crouch=1.0, look=28.0, tilt=43.0), (3.6, 2.0, 1.3), (0.5, 0, 1.0))
shot("3_freeze", pose(gait=0.0, run=0.0, look=-30.0), (4.5, -3.2, 1.4), mid)
shot("4_bolt", pose(gait=1.2, run=1.0), (5.0, 3.5, 1.2), mid)
shot("5_windup", pose(gait=0.6, run=1.0, rear=1.0), (4.2, 2.6, 1.5), (0.3, 0, 1.4))
print("POSE_OK")
