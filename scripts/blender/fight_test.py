r"""Fight test in the Blender engine (zaiyh, 2026-12-09): two R6 characters with swords in an empty snowy yard, staged on
zaiyh's anime duel reference (projects/royals/notes.md, technique only), with impact frames and fight sounds.
  blender -b -P scripts/blender/fight_test.py -- <out dir> <scale %> [stills]
Writes <out dir>/frames/<frame 0000>.jpg, then <out dir>/fight_test.mp4 (picture + sounds from sfx/), all from Blender.
On the PC (from the vault folder, PowerShell):
  & "C:\Users\isaia\Downloads\roblox short soundtrack\blender\blender-5.3.1-windows-x64\blender.exe" -b -P scripts/blender/fight_test.py -- out/fight_test 100
Env: FT_ASSEMBLE=1 only joins frames already rendered; FT_CYCLES=1 renders with Cycles on the CPU (cloud checks: EEVEE renders black there).
"stills" renders only the check frames listed in CHECK instead (no video).
Shots are in SHOTS below: one dict per shot with its length, the actors' pose keys, the camera keys, effects and sounds."""
import bpy, os, sys, math, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "world"))
import wkit as W, r6
from mathutils import Vector as V

a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = os.path.abspath(a[0] if a else "out/fight_test"); SCALE = int(a[1]) if len(a) > 1 else 100
STILLS = len(a) > 2 and a[2] == "stills"
ROOT = os.path.abspath(os.path.join(HERE, "..", "..")); SFX = os.path.join(ROOT, "sfx")
FPS, U = 30, r6.U
rad = math.radians

# ------------------------------------------------------------------ the yard: an empty field of snow under a pale sky
scn = W.scene(); scn.render.fps = FPS
world = bpy.data.worlds.new("sky"); scn.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (0.70, 0.78, 0.90, 1); bg.inputs["Strength"].default_value = 1.5
snow = W.mat("snow", (0.90, 0.92, 0.96), rough=0.85, noise=0.10, bump=0.25)
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0)); gr = bpy.context.object; gr.name = "ground"; gr.data.materials.append(snow)
sun = bpy.data.lights.new("sun", "SUN"); sun.energy = 3.2; sun.angle = rad(6); sun.color = (1.0, 0.97, 0.92)
so = bpy.data.objects.new("sun", sun); scn.collection.objects.link(so); so.rotation_euler = (rad(52), 0, rad(-35))
fill = bpy.data.lights.new("fill", "SUN"); fill.energy = 0.9; fill.color = (0.75, 0.82, 1.0); fill.use_shadow = False
fo = bpy.data.objects.new("fill", fill); scn.collection.objects.link(fo); fo.rotation_euler = (rad(60), 0, rad(150))
# a few far snow drifts so the horizon is not a ruler line
rng = random.Random(4)
for k in range(26):
    ang, d = rng.uniform(0, 2 * math.pi), rng.uniform(35, 90)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(math.cos(ang) * d, math.sin(ang) * d, -0.6), segments=16, ring_count=8)
    o = bpy.context.object; o.scale = (rng.uniform(4, 9), rng.uniform(3, 7), rng.uniform(1.0, 2.2)); o.data.materials.append(snow)
# mist: a thin volume so the far field fades into the sky
# (no volume mist: it greyed the sky)

# ------------------------------------------------------------------ cast: Ren (gray, an Ordinary), Aldric (gold, the prince), a judge
CAST = {
    "ren":    {"skin": "#d9a27a", "hair": {"roblox": [{"files": ["library/Eren/Eren_Handle12.obj"], "color": "#2a2624", "offset": [0, 0.3, 0]}]},
               "outfit": {"torso": {"kind": "plain", "color": "#7e838c"}, "sleeves": {"color": "#7e838c"}, "legs": {"color": "#45484f", "shoes": "#22242a"}}},
    "aldric": {"skin": "#f0cfae", "hair": {"roblox": [{"files": ["library/KidGojoSatoruModel/KidGojoSatoruModel_Handle89.obj"], "color": "#e8c860", "offset": [0, 0.3, 0]}]},
               "outfit": {"torso": {"kind": "jacket", "color": "#e0b030", "inner": "#f4f0e6", "trim": "#8a5a10"}, "sleeves": {"color": "#e0b030"},
                          "legs": {"color": "#f4f0e6", "shoes": "#6a4a2a"}}},
    "judge":  {"skin": "#b98562", "hair": {"roblox": [{"files": ["library/Levi/Levi_Handle96.obj"], "color": "#3a3634"}]},
               "outfit": {"torso": {"kind": "jacket", "color": "#2f3e5e", "inner": "#e8e4dc", "trim": "#c8a040"}, "sleeves": {"color": "#2f3e5e"},
                          "legs": {"color": "#24242a", "shoes": "#141414"}}},
}
REN, ALD = (0.0, -2.3), (0.0, 2.3)          # metres; Ren faces +y (yaw 180), Aldric faces -y (yaw 0)
JUDGE = (-5.0, 0.0)

def make(key, pos, yaw):
    root = r6.avatar(key, CAST[key], loc=(pos[0], pos[1], 0), yaw=yaw, pose="stand", face="neutralTalk")
    return root
ACT = {k: make(k, p, y) for k, p, y in (("ren", REN, 180), ("aldric", ALD, 0), ("judge", JUDGE, 90))}

def pivots(root):
    out = {}
    for o in root.children_recursive:
        if o.type == "EMPTY":
            for k in ("hipR", "hipL", "armR", "armL", "headpivot", "body"):
                if o.name == k or o.name.startswith(k + "."): out.setdefault(k, o)
    return out
PV = {k: pivots(r) for k, r in ACT.items()}

# swords: blade forward (-y) out of the right fist when the arm hangs, so raising the arm forward points it up
steel = W.mat("steel", (0.82, 0.85, 0.9), rough=0.18); gold = W.mat("gilt", (0.85, 0.62, 0.15), rough=0.3); grip = W.mat("grip", (0.22, 0.13, 0.07), rough=0.7)
def sword(name, parent=None, at=(0, 0, 0)):
    root = bpy.data.objects.new(name, None); scn.collection.objects.link(root)
    for nm, size, loc, m in (("blade", (0.022, 0.86, 0.085), (0, -0.53, 0), steel), ("tip", (0.022, 0.1, 0.05), (0, -1.0, 0), steel),
                             ("guard", (0.05, 0.045, 0.30), (0, -0.08, 0), gold), ("grip", (0.06, 0.2, 0.06), (0, 0.04, 0), grip),
                             ("pommel", (0.08, 0.06, 0.08), (0, 0.16, 0), gold)):
        o = W.box(f"{name}_{nm}", size, (0, 0, 0), m, bevel=0.006); o.parent = root; o.location = loc
    if parent: root.parent = parent
    root.location = at; return root
def hand_of(pv):   # the fist sits at the bottom of the arm, a little in front of the pivot
    return (0, -0.02, -(2 * U - 0.25 * U) + 0.06)
SWORD = {k: sword(f"sword_{k}", PV[k]["armR"], hand_of(PV[k])) for k in ("ren", "aldric")}
FLY = sword("sword_fly"); FLY.scale = (1.15,) * 3          # Aldric's sword once it leaves his hand
def flyshow(f):
    for o in [FLY] + list(FLY.children): o.hide_render = False; o.keyframe_insert("hide_render", frame=f)

# ------------------------------------------------------------------ poses (degrees; arm x < 0 = forward/up, hips x < 0 = leg forward)
P = {
    "stand":  {},
    "guard":  {"R": (-55, 10), "L": (-15, -25), "lean": 8, "hips": (-22, 18), "drop": 0.05},
    "windup": {"R": (-165, 0), "L": (-30, -30), "lean": -8, "hips": (-22, 18), "drop": 0.02},
    "slash":  {"R": (-25, 14), "L": (20, -30), "lean": 26, "hips": (-42, 34), "drop": 0.13},
    "swipeA": {"R": (-90, -55), "L": (-10, -20), "lean": 10, "hips": (-22, 18), "drop": 0.05, "head": (0, 0, -15)},
    "swipeB": {"R": (-85, 70), "L": (15, -35), "lean": 16, "hips": (-30, 24), "drop": 0.08, "head": (0, 0, 10)},
    "lunge":  {"R": (-88, 4), "L": (35, -20), "lean": 24, "hips": (-55, 40), "drop": 0.18},
    "recoil": {"R": (-135, 40), "L": (-135, -40), "lean": -22, "head": (25, 0, 0)},
    "lower":  {"R": (8, 6), "L": (0, 0), "head": (-6, 0, 0)},
    "begin":  {"R": (-170, 8)},
    "enough": {"R": (-92, 0), "lean": 6},
    "sitUp":  {"hips": (-90, -90), "R": (-35, 10), "L": (45, -12), "lean": -22, "head": (-14, 0, 0), "floor": True},
    "run":    {"R": (-70, 10), "L": (40, -10), "lean": 24, "hips": (-40, 30)},
    "runB":   {"R": (-50, 10), "L": (-10, -10), "lean": 24, "hips": (30, -40)},
}
HIPZ = None
def set_pose(key, pose, f, root_extra=None):
    pz = P[pose]; pv = PV[key]; global HIPZ
    for s in ("R", "L"):
        rx, ry = pz.get(s, (0, 0)); o = pv["arm" + s]; o.rotation_euler = (rad(rx), rad(ry if s == "R" else ry), 0); o.keyframe_insert("rotation_euler", frame=f)
    hp = pz.get("hips", (0, 0))
    for i, s in enumerate(("R", "L")):
        o = pv["hip" + s]; o.rotation_euler = (rad(hp[i]), 0, 0); o.keyframe_insert("rotation_euler", frame=f)
    b = pv["body"]; b.rotation_euler = (rad(-pz.get("lean", 0)), 0, 0); b.keyframe_insert("rotation_euler", frame=f)
    hx, hy, hz = pz.get("head", (0, 0, 0)); h = pv["headpivot"]; h.rotation_euler = (rad(hx), rad(hy), rad(hz)); h.keyframe_insert("rotation_euler", frame=f)

def place(key, f, xy=None, yaw=None, z=0.0, fall=0.0):
    """the whole body: position, facing, height (crouch / floor) and a fall about the feet (deg, - = backwards)"""
    r = ACT[key]; base = {"ren": (REN, 180), "aldric": (ALD, 0), "judge": (JUDGE, 90)}[key]
    x, y = xy if xy is not None else base[0]; yw = base[1] if yaw is None else yaw
    r.location = (x, y, z); r.rotation_euler = (rad(fall), 0, rad(yw))
    r.keyframe_insert("location", frame=f); r.keyframe_insert("rotation_euler", frame=f)

def drop_of(pose):
    pz = P[pose]
    if pz.get("floor"): return -(2 * U) + 0.5 * U * 0.6
    return -pz.get("drop", 0.0)

# ------------------------------------------------------------------ faces: the decal swaps on its frame
FACE_IMG = {}
def face_image(face):
    if face not in FACE_IMG: FACE_IMG[face] = r6.face_decal(face)
    return FACE_IMG[face]
def face_node(root):
    for o in root.children_recursive:
        if o.type == "MESH" and o.name.startswith("head") and o.active_material:
            for n in o.active_material.node_tree.nodes:
                if n.type == "TEX_IMAGE": return n
FNODE = {k: face_node(r) for k, r in ACT.items()}
FACE_PLAN = {}                                # frame -> {actor: face}
def on_frame(s, *_):
    for k, face in FACE_PLAN.get(s.frame_current, {}).items():
        im = face_image(face)
        if FNODE[k] is not None and im is not None and FNODE[k].image != im: FNODE[k].image = im
bpy.app.handlers.frame_change_pre.append(on_frame)

# ------------------------------------------------------------------ effects: snow bursts, a clash spark
snowfx = W.mat("puff", (1, 1, 1), rough=1.0, emit=(1, 1, 1), strength=0.6)
spark = W.mat("spark", (1, 0.95, 0.75), emit=(1, 0.9, 0.6), strength=40.0)
FX = []
def burst(center, f, n=10, size=0.07, spread=0.9, life=14, up=0.35, seed=1):
    r = random.Random(seed)
    for k in range(n * 3):
        bpy.ops.mesh.primitive_ico_sphere_add(radius=size * r.uniform(0.6, 1.3), subdivisions=2, location=center)
        o = bpy.context.object; o.data.materials.append(snowfx); FX.append(o)
        d = V((r.uniform(-1, 1), r.uniform(-1, 1), 0)).normalized() * spread * r.uniform(0.5, 1.0) + V((0, 0, up * r.uniform(0.5, 1.5)))
        o.scale = (0.01,) * 3; o.keyframe_insert("scale", frame=f - 1); o.location = center; o.keyframe_insert("location", frame=f - 1)
        o.scale = (1,) * 3; o.keyframe_insert("scale", frame=f + 2)
        o.location = V(center) + d; o.scale = (1.6,) * 3; o.keyframe_insert("location", frame=f + life); o.keyframe_insert("scale", frame=f + life - 4)
        o.scale = (0.01,) * 3; o.keyframe_insert("scale", frame=f + life)
def star(center, f, life=6):
    g = bpy.data.objects.new("star", None); scn.collection.objects.link(g); g.location = center; FX.append(g)
    for k in range(4):
        o = W.box("ray", (0.02, 0.02, 1.1 if k % 2 == 0 else 0.6), (0, 0, 0), spark, rot=(0, rad(45 * k), 0), bevel=0); o.parent = g; o.location = (0, 0, 0); FX.append(o)
    g.scale = (0.01,) * 3; g.keyframe_insert("scale", frame=f - 1); g.scale = (1.4,) * 3; g.keyframe_insert("scale", frame=f + 1)
    g.scale = (0.01,) * 3; g.keyframe_insert("scale", frame=f + life)
# roblox-vfx anime_cel: a slash is a hard flat crescent born at FULL size (no grow-in), white core + saturated rim, gone in 3-4 frames
def slash(center, f, rim, tilt=35, r=1.0, life=4):
    import bmesh
    for k, (rad_, wid, col, stren) in enumerate(((r * 1.08, 0.16, rim, 14.0), (r, 0.09, (1, 1, 1), 30.0))):
        me = bpy.data.meshes.new("slash"); bm = bmesh.new(); N = 24; ring = []
        for i in range(N + 1):   # an arc in the local YZ plane (faces a camera on the x axis), thin at both ends
            t = i / N; th = rad(-75 + 150 * t); w = wid * math.sin(math.pi * t) + 0.004
            ring.append((bm.verts.new((0, rad_ * math.cos(th), rad_ * math.sin(th))), bm.verts.new((0, (rad_ - w) * math.cos(th), (rad_ - w) * math.sin(th)))))
        for a, b in zip(ring, ring[1:]): bm.faces.new((a[0], b[0], b[1], a[1]))
        bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new("slash", me); scn.collection.objects.link(o); FX.append(o)
        o.data.materials.append(W.mat(f"slash{k}", col, emit=col, strength=stren))
        o.location = V(center) + V((0.01 * k, 0, 0)); o.rotation_euler = (rad(tilt), 0, 0); o.keyframe_insert("rotation_euler", frame=f)
        o.rotation_euler = (rad(tilt + 25), 0, 0); o.keyframe_insert("rotation_euler", frame=f + life)   # it turns and goes; never scales
        for fr, hid in ((f - 1, True), (f, False), (f + life, True)): o.hide_render = hid; o.keyframe_insert("hide_render", frame=fr)
REN_RIM, ALD_RIM = (0.25, 0.55, 1.0), (1.0, 0.62, 0.08)

# ------------------------------------------------------------------ camera
cam = bpy.data.cameras.new("cam"); CO = bpy.data.objects.new("cam", cam); scn.collection.objects.link(CO); scn.camera = CO
AIM = bpy.data.objects.new("aim", None); scn.collection.objects.link(AIM)
tr = CO.constraints.new("TRACK_TO"); tr.target = AIM; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
cam.dof.use_dof = True; cam.dof.focus_object = AIM; cam.dof.aperture_fstop = 2.8
def cam_key(f, pos, aim, lens=35):
    CO.location = pos; AIM.location = aim; cam.lens = lens
    CO.keyframe_insert("location", frame=f); AIM.keyframe_insert("location", frame=f); cam.keyframe_insert("lens", frame=f)
def shake(f0, f1, amp=0.06, seed=3):
    """an impact shake: the aim jumps side to side and settles (amp in metres at the aim)"""
    r = random.Random(seed); base = V(AIM.location)
    for f in range(f0, f1):
        k = (f - f0); a_ = amp * (0.74 ** k) * (1 if k % 2 == 0 else -1)
        AIM.location = base + V((a_ * r.uniform(0.6, 1), a_ * r.uniform(-0.3, 0.3), a_ * r.uniform(0.4, 1))); AIM.keyframe_insert("location", frame=f)

# ------------------------------------------------------------------ the shots (frames are local; cam keys: (frame, pos, aim, lens))
H = 1.3   # head height in metres
def ren_h(z=0): return (REN[0], REN[1], H + z)
def ald_h(z=0): return (ALD[0], ALD[1], H + z)
SHOTS = []
def shot(id, n, setup, cams, impact=(), sounds=(), blur=True, fx=None):
    SHOTS.append(dict(id=id, n=n, setup=setup, cams=cams, impact=list(impact), sounds=list(sounds), blur=blur, fx=fx))

def S_close_ald(f0, n):
    place("aldric", f0); set_pose("aldric", "guard", f0); FACE_PLAN.setdefault(f0, {})["aldric"] = "smug"; FACE_PLAN.setdefault(f0 + 14, {})["aldric"] = "angryFrown"
shot("ald_close", 26, S_close_ald, [(0, (0.35, 0.6, 1.36), ald_h(0.02), 50), (25, (0.3, 0.95, 1.35), ald_h(0.02), 50)],
     sounds=[("riser_05", 25, 0)])
def S_close_ren(f0, n):
    place("ren", f0); set_pose("ren", "guard", f0); FACE_PLAN.setdefault(f0, {})["ren"] = "deadpan"
shot("ren_close", 26, S_close_ren, [(0, (-0.35, -0.6, 1.36), ren_h(0.02), 50), (25, (-0.3, -0.95, 1.35), ren_h(0.02), 50)],
     sounds=[("sword_shing", 2, -6)])
shot("sky", 16, lambda f0, n: None, [(0, (0, -6, 1.2), (0, 20, 9), 30), (15, (0, -6, 1.2), (0, 20, 10), 30)], sounds=[("wind_soft", 0, -10)])
def S_standoff(f0, n):
    for k in ("ren", "aldric"): place(k, f0); set_pose(k, "guard", f0)
    place("judge", f0); set_pose("judge", "stand", f0)
    FACE_PLAN.setdefault(f0, {}).update(ren="deadpan", aldric="angryFrown", judge="stern")
shot("standoff", 72, S_standoff, [(0, (17, 0, 2.6), (0, 0, 0.7), 40), (71, (15, 0, 2.4), (0, 0, 0.7), 40)], sounds=[("wind_soft", 0, -8)])
def S_begin(f0, n):
    place("judge", f0); set_pose("judge", "stand", f0); set_pose("judge", "stand", f0 + 2); set_pose("judge", "begin", f0 + 5)
    FACE_PLAN.setdefault(f0, {})["judge"] = "sternTalk"
shot("begin", 18, S_begin, [(0, (-3.3, 1.7, 1.35), (-5, 0, 1.45), 40), (17, (-3.5, 1.5, 1.35), (-5, 0, 1.5), 40)],
     sounds=[("bell_pop", 4, -2), ("riser_11", 17, -2)])
def S_dash(f0, n):
    place("aldric", f0, xy=(0, 4.6)); place("aldric", f0 + n - 1, xy=(0, 1.2))
    for k in range(0, n, 4): set_pose("aldric", "run" if (k // 4) % 2 == 0 else "runB", f0 + k)
    FACE_PLAN.setdefault(f0, {})["aldric"] = "angryFrown"
    for k in range(0, n, 4): burst((0, 4.6 - 3.4 * k / n, 0.05), f0 + k + 1, n=4, size=0.1, spread=0.5, life=10, seed=k)
shot("dash", 20, S_dash, [(0, (0.6, 7.2, 0.22), (0, 3.5, 0.35), 24), (19, (0.6, 3.6, 0.22), (0, 0.5, 0.45), 24)],
     impact=[(0, 20, "lines")], sounds=[("whoosh_air", 0, 0), ("riser_burst", 20, 0)])
def S_clash(f0, n):
    place("ren", f0, xy=(0, -0.62)); place("aldric", f0, xy=(0, 0.62))
    set_pose("ren", "guard", f0); set_pose("ren", "swipeA", f0 + 3); set_pose("ren", "swipeB", f0 + 7)
    set_pose("aldric", "guard", f0); set_pose("aldric", "windup", f0 + 3); set_pose("aldric", "slash", f0 + 7)
    FACE_PLAN.setdefault(f0, {}).update(ren="determined", aldric="angryFrown")
    star((0, 0, 1.25), f0 + 7, 7); burst((0, 0, 0.05), f0 + 7, n=12, size=0.14, spread=1.3, life=16, seed=7)
    slash((0.05, -0.15, 1.2), f0 + 7, REN_RIM, tilt=40, r=0.9); slash((0.08, 0.15, 1.25), f0 + 7, ALD_RIM, tilt=-40, r=1.0)
# roblox-vfx beats: a dark beat right before the brightest frame, then impact frames with black separators
shot("clash", 26, S_clash, [(0, (3.0, -0.3, 1.1), (0, 0, 1.05), 32), (25, (2.5, -0.25, 1.05), (0, 0, 1.05), 32)],
     impact=[(5, 2, "dark"), (7, 1, "white"), (8, 1, "ink"), (9, 1, "black"), (10, 1, "redInk"), (11, 1, "black"), (12, 1, "invert")],
     sounds=[("telescope_clang", 7, 2), ("cannon_fire", 7, -4), ("whoosh_quick", 3, 0)])
def S_hit(f0, n):
    place("ren", f0, xy=(0, -0.62)); place("aldric", f0, xy=(0, 0.62)); place("aldric", f0 + 5, xy=(0, 0.62)); place("aldric", f0 + 12, xy=(0, 1.3))
    set_pose("ren", "guard", f0); set_pose("ren", "lunge", f0 + 3)
    set_pose("aldric", "slash", f0); set_pose("aldric", "recoil", f0 + 6)
    for o in [SWORD["aldric"]] + list(SWORD["aldric"].children):
        o.hide_render = False; o.keyframe_insert("hide_render", frame=f0); o.hide_render = True; o.keyframe_insert("hide_render", frame=f0 + 5)
    FACE_PLAN.setdefault(f0, {}).update(ren="determined", aldric="angryFrown"); FACE_PLAN.setdefault(f0 + 5, {})["aldric"] = "shocked"
    star((0, 0.3, 1.1), f0 + 5, 6); slash((0, 0.25, 1.1), f0 + 4, REN_RIM, tilt=-20, r=1.1)
shot("ren_hits", 22, S_hit, [(0, (-2.8, -0.9, 0.55), (0, 0, 1.0), 30), (21, (-2.4, -0.8, 0.55), (0, 0, 1.0), 30)],
     impact=[(3, 1, "dark"), (5, 2, "ink"), (7, 1, "white")], sounds=[("cannon_fire", 5, 0), ("telescope_clang", 5, -6), ("crowd_gasp", 8, -10)])
def S_spin(f0, n):
    flyshow(f0)
    for k in range(0, n, 2):
        t = k / (n - 1); FLY.location = (0.1, 1.6 + 2.2 * t, 1.6 + 2.6 * math.sin(t * 1.3)); FLY.rotation_euler = (rad(4.5 * k * 2), rad(12), 0)
        FLY.keyframe_insert("location", frame=f0 + k); FLY.keyframe_insert("rotation_euler", frame=f0 + k)
shot("sword_spin", 48, S_spin, [(0, (1.6, 0.2, 1.4), (0.1, 1.8, 2.3), 35), (47, (1.4, 1.5, 2.2), (0.1, 3.6, 3.6), 35)],
     sounds=[("whoosh_air", 0, -4), ("magic_shimmer", 2, -12)], blur=False)
def S_fall(f0, n):
    place("aldric", f0, xy=(0, 1.3)); set_pose("aldric", "recoil", f0)
    place("aldric", f0 + 7, xy=(0, 1.75), z=0.14, fall=-90); place("aldric", f0 + 9, xy=(0, 1.78), z=0.2, fall=-84); place("aldric", f0 + 11, xy=(0, 1.8), z=0.14, fall=-90)
    FACE_PLAN.setdefault(f0, {})["aldric"] = "shocked"
    burst((0, 2.2, 0.05), f0 + 7, n=14, size=0.16, spread=1.2, life=18, seed=11)
shot("ald_falls", 24, S_fall, [(0, (3.4, 0.7, 1.5), (0, 1.6, 0.6), 32), (23, (3.0, 0.8, 1.3), (0, 1.9, 0.3), 32)],
     impact=[(7, 1, "white")], sounds=[("thud_pile", 7, 0), ("riser_15", 7, -6)])
def S_lands(f0, n):
    place("aldric", f0, xy=(0, 1.8), z=0.14, fall=-90); FACE_PLAN.setdefault(f0, {})["aldric"] = "shocked"
    flyshow(f0)
    FLY.location = (-0.7, 2.6, 2.6); FLY.rotation_euler = (rad(-70), 0, 0); FLY.keyframe_insert("location", frame=f0); FLY.keyframe_insert("rotation_euler", frame=f0)
    FLY.location = (-0.7, 2.6, 0.95); FLY.rotation_euler = (rad(-78), 0, 0); FLY.keyframe_insert("location", frame=f0 + 6); FLY.keyframe_insert("rotation_euler", frame=f0 + 6)
    burst((-0.7, 2.6, 0.05), f0 + 6, n=7, size=0.08, spread=0.5, life=12, seed=5)
shot("sword_lands", 22, S_lands, [(0, (0.6, 0.6, 0.45), (-0.6, 2.6, 0.7), 30), (21, (0.5, 0.9, 0.42), (-0.6, 2.6, 0.7), 30)],
     impact=[(6, 1, "invert")], sounds=[("metal_clatter", 6, -2)])
def S_ground(f0, n):
    place("aldric", f0, xy=(0, 1.8), z=0.14, fall=-90); set_pose("aldric", "stand", f0)
    place("aldric", f0 + 3, xy=(0, 1.8), z=0.14, fall=-90); place("aldric", f0 + 10, xy=(0, 1.8), z=drop_of("sitUp"), fall=0); set_pose("aldric", "sitUp", f0 + 10)
    FACE_PLAN.setdefault(f0, {})["aldric"] = "angryFrown"
shot("ald_ground", 38, S_ground, [(0, (1.4, -0.3, 1.2), (0, 1.8, 0.55), 35), (37, (1.1, 0.1, 1.05), (0, 1.8, 0.6), 35)], sounds=[("riser_fear", 0, -14)])
def S_calm(f0, n):
    place("ren", f0, xy=(0, -0.62)); set_pose("ren", "lunge", f0); set_pose("ren", "lower", f0 + 10)
    place("aldric", f0, xy=(0, 1.8), z=drop_of("sitUp")); set_pose("aldric", "sitUp", f0)
    FACE_PLAN.setdefault(f0, {}).update(ren="deadpan", aldric="angryFrown")
shot("ren_calm", 38, S_calm, [(0, (-1.0, -2.6, 1.45), (0.05, -0.4, 1.2), 40), (37, (-0.9, -2.3, 1.45), (0.05, -0.4, 1.2), 40)],
     sounds=[("sword_shing", 12, -8)])
def S_enough(f0, n):
    place("judge", f0); set_pose("judge", "stand", f0); set_pose("judge", "stand", f0 + 2); set_pose("judge", "enough", f0 + 5)
    FACE_PLAN.setdefault(f0, {})["judge"] = "sternTalk"
shot("enough", 20, S_enough, [(0, (-3.3, 1.6, 1.35), (-5, 0, 1.45), 40), (19, (-3.5, 1.4, 1.35), (-5, 0, 1.47), 40)], sounds=[("bell_pop", 5, -4)])
def S_fury(f0, n):
    place("aldric", f0, xy=(0, 1.8), z=drop_of("sitUp")); set_pose("aldric", "sitUp", f0); FACE_PLAN.setdefault(f0, {})["aldric"] = "angryFrown"
shot("ald_fury", 40, S_fury, [(0, (0.35, -0.2, 0.95), (0, 1.8, 0.85), 50), (39, (0.3, 0.35, 0.92), (0, 1.8, 0.85), 50)],
     impact=[(0, 2, "redInk")], sounds=[("riser_11", 0, 0), ("cannon_fire", 0, -6)])
def S_end(f0, n):
    place("ren", f0, xy=(0, -0.62)); set_pose("ren", "lower", f0)
    place("aldric", f0, xy=(0, 1.8), z=drop_of("sitUp")); set_pose("aldric", "sitUp", f0)
    place("judge", f0); set_pose("judge", "stand", f0)
    FACE_PLAN.setdefault(f0, {}).update(ren="deadpan", aldric="angryFrown", judge="stern")
shot("end_wide", 36, S_end, [(0, (9, -7, 4.2), (0, 0.4, 0.5), 35), (35, (10.5, -8.2, 5.0), (0, 0.4, 0.5), 35)], sounds=[("wind_soft", 0, -8)])

OFFS = [0]
for s in SHOTS: OFFS.append(OFFS[-1] + s["n"])
TOTAL = OFFS[-1]
CHECK = [OFFS[i] + int(s["n"] * 0.5) for i, s in enumerate(SHOTS)] + [OFFS[6] + 8, OFFS[7] + 5]

# ------------------------------------------------------------------ impact frames, applied to the written frame
def focus_lines(w, h, seed):
    """anime speed lines from the frame edge toward the middle; redrawn on 2s (roblox-vfx anime_cel: shapes hold on 2s)"""
    r = random.Random(seed // 2); ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = xs - w * 0.5, ys - h * 0.5; ang = np.arctan2(dy, dx).ravel(); rr = (np.hypot(dx, dy) / (0.5 * math.hypot(w, h))).ravel()
    m = np.zeros(w * h, np.float32)
    for _ in range(46):
        a, wd, r0 = r.uniform(-math.pi, math.pi), r.uniform(0.004, 0.012), r.uniform(0.45, 0.75)
        d = np.abs((ang - a + math.pi) % (2 * math.pi) - math.pi)
        m = np.maximum(m, ((d < wd * (rr - r0) / (1 - r0)) & (rr > r0)).astype(np.float32))
    return m[:, None]
def impact(path, mode, f=0):
    im = bpy.data.images.load(path); w, h = im.size; px = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(px)
    c = px.reshape(-1, 4)[:, :3]; li = c @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    th = float(np.percentile(li, 45))   # the darker shapes (people, swords) go black, the snow and sky white
    ink = np.clip((li - th) / 0.05, 0, 1)[:, None]
    if mode == "white": c[:] = c + (1 - c) * 0.82
    elif mode == "invert": c[:] = 1 - c
    elif mode == "ink": c[:] = ink
    elif mode == "dark": c[:] = (c * 0.5 + li[:, None] * 0.5) * 0.35   # the dark beat before the flash
    elif mode == "black": c[:] = 0.02                                  # a separator between impact frames
    elif mode == "lines": lm = focus_lines(w, h, f); c[:] = c * (1 - 0.85 * lm) + 0.85 * lm
    else: c[:] = np.array([0.02, 0.02, 0.02]) * (1 - ink) + np.array([0.92, 0.08, 0.06]) * ink
    im.pixels.foreach_set(px); im.filepath_raw = path; im.file_format = "JPEG"; im.save(); bpy.data.images.remove(im)

# ------------------------------------------------------------------ render
def hide_all_actors():
    for k, r in ACT.items():
        for o in [r] + list(r.children_recursive):
            o.hide_render = True
def show(keys):
    for k in keys:
        for o in [ACT[k]] + list(ACT[k].children_recursive): o.hide_render = False

FR = os.path.join(OUT, "frames"); os.makedirs(FR, exist_ok=True)
ASSEMBLE = os.environ.get("FT_ASSEMBLE") == "1"   # skip rendering: only put the frames already in <out>/frames together
W.setup(SCALE, CO, res=(1080, 1920), samples=16); scn.render.use_motion_blur = True
if hasattr(scn.render, "motion_blur_shutter"): scn.render.motion_blur_shutter = 0.5
scn.render.image_settings.file_format = "JPEG"; scn.render.image_settings.quality = 92
if os.environ.get("FT_CYCLES") == "1":   # cloud checks only (no GPU there, EEVEE renders black): Cycles on the CPU
    scn.render.engine = "CYCLES"; scn.cycles.device = "CPU"; scn.cycles.samples = 12; scn.cycles.use_denoising = True
WHO = {"ald_close": ["aldric"], "ren_close": ["ren"], "sky": [], "standoff": ["ren", "aldric", "judge"], "begin": ["judge"],
       "dash": ["aldric"], "clash": ["ren", "aldric"], "ren_hits": ["ren", "aldric"], "sword_spin": [], "ald_falls": ["aldric"],
       "sword_lands": ["aldric"], "ald_ground": ["aldric"], "ren_calm": ["ren", "aldric"], "enough": ["judge"], "ald_fury": ["aldric"],
       "end_wide": ["ren", "aldric", "judge"]}
for i, s in enumerate(SHOTS):
    f0, n = OFFS[i], s["n"]
    frames = [f for f in CHECK if f0 <= f < f0 + n] if STILLS else list(range(f0, f0 + n))
    if not frames or ASSEMBLE: continue
    hide_all_actors(); show(WHO[s["id"]])
    for k in ACT:   # everyone back to the start pose, then this shot's keys
        place(k, f0); set_pose(k, "stand", f0)
    for k in ("ren", "aldric"):   # a sword shows with its owner; Aldric's is gone once Ren knocks it away (shot 8 on)
        vis = k in WHO[s["id"]] and not (k == "aldric" and i > 7)
        for o in [SWORD[k]] + list(SWORD[k].children): o.hide_render = not vis; o.keyframe_insert("hide_render", frame=f0)
    for o in [FLY] + list(FLY.children): o.hide_render = True; o.keyframe_insert("hide_render", frame=f0)
    FACE_PLAN.setdefault(f0, {}).update({k: "neutralTalk" for k in ACT if k not in FACE_PLAN.get(f0, {})})
    s["setup"](f0, n)
    for (lf, pos, aim, lens) in s["cams"]: cam_key(f0 + lf, pos, aim, lens)
    for (lf, nf, mode) in s["impact"]:
        if mode in ("white", "ink", "redInk") and nf: shake(f0 + lf, f0 + min(n - 1, lf + 12), amp=0.07, seed=lf)
    scn.render.use_motion_blur = s["blur"]
    # a face holds until the next swap: fill the plan for every frame of the shot
    cur = {}
    for f in range(f0, f0 + n):
        cur.update(FACE_PLAN.get(f, {})); FACE_PLAN[f] = dict(cur)
    for f in frames:
        scn.frame_set(f); scn.render.filepath = os.path.join(FR, f"{f:04d}.jpg"); bpy.ops.render.render(write_still=True)
    for (lf, nf, mode) in s["impact"]:
        for f in range(f0 + lf, f0 + lf + nf):
            p = os.path.join(FR, f"{f:04d}.jpg")
            if os.path.exists(p) and f in frames: impact(p, mode, f)
    print(f"SHOT {i + 1:02d} {s['id']} frames {f0}-{f0 + n - 1}", flush=True)
    for o in list(scn.objects):
        if o.animation_data: o.animation_data_clear()
    if CO.data.animation_data: CO.data.animation_data_clear()
    for o in FX: bpy.data.objects.remove(o, do_unlink=True)
    FX.clear()

if STILLS:
    print("fight_test: stills done", CHECK); sys.exit(0)

# ------------------------------------------------------------------ the video: frames + sounds, put together in Blender's sequencer
vs = bpy.data.scenes.new("edit"); vs.render.fps = FPS; vs.render.resolution_x, vs.render.resolution_y = scn.render.resolution_x, scn.render.resolution_y
vs.render.resolution_percentage = SCALE; ed = vs.sequence_editor_create()
strips = ed.strips if hasattr(ed, "strips") else ed.sequences
first = os.path.join(FR, "0000.jpg"); st = strips.new_image("frames", first, 1, 1)
for f in range(1, TOTAL): st.elements.append(f"{f:04d}.jpg")
ch = 2
for i, s in enumerate(SHOTS):
    for (name, lf, gain) in s["sounds"]:
        p = next((q for q in (os.path.join(SFX, name + ".wav"), os.path.join(SFX, "warrior_risers", name + ".wav")) if os.path.exists(q)), "")
        if not os.path.exists(p): print("missing sound", name); continue
        peak = {"riser_05": 1.37, "riser_11": 0.83, "riser_15": 0.61, "riser_burst": 2.0}.get(name, 0.0)   # risers peak on the frame
        start = 1 + OFFS[i] + lf - int(round(peak * FPS))
        so_ = strips.new_sound(name, p, ch, max(1, start)); so_.volume = 10 ** (gain / 20); ch = 2 + (ch - 1) % 6
vs.frame_start, vs.frame_end = 1, TOTAL
r = vs.render
if hasattr(r.image_settings, "media_type"): r.image_settings.media_type = "VIDEO"
r.image_settings.file_format = "FFMPEG"; r.ffmpeg.format = "MPEG4"; r.ffmpeg.codec = "H264"; r.ffmpeg.constant_rate_factor = "HIGH"
r.ffmpeg.audio_codec = "AAC"; r.ffmpeg.audio_bitrate = 192
r.filepath = os.path.join(OUT, "fight_test.mp4"); r.use_file_extension = False
if os.environ.get("FT_DRY") == "1": print("fight_test: edit ready (dry run)", len(st.elements), "frames"); sys.exit(0)
bpy.ops.render.render(animation=True, scene=vs.name)
print("fight_test: wrote", r.filepath)
