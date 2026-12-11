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
ROYALS = os.environ.get("FT_SET") == "royals"   # zaiyh: the real duel is in the academy courtyard with the approved cast
if ROYALS:
    _before = set(bpy.data.objects)
    import royals_courtyard as CY_                 # builds the courtyard set (its own world, sun and people)
    for o in set(bpy.data.objects) - _before:
        if o.parent is None: o.location.y -= CY_.RING[1]   # the duel ring's centre at the origin, where the fight is staged
    for o in [o for o in set(bpy.data.objects) - _before if o.parent is None and o.type == "EMPTY" and o.name.split(".")[0] in ("ren", "aldric", "headmaster")]:
        for c in list(o.children_recursive) + [o]: bpy.data.objects.remove(c, do_unlink=True)   # the set's own preview Ren/Aldric/headmaster: the fight stages them
    scn = bpy.context.scene; scn.render.fps = FPS
    import avatar as _av; RCAST = _av.load_cast(os.path.join(ROOT, "projects", "royals"))
else:   # the rough test's empty snow yard and placeholder walls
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

    # ------------------------------------------------------------------ the academy courtyard (royals script: the duel is at the castle; snow stays
    # on the ground): blocky stone walls with merlons, corner towers with gold pyramid roofs, gold banners, a gate. Far enough out
    # (x +-21, y +-22) that the standoff camera at x 17 stays inside.
    stone = W.mat("stone", (0.6, 0.58, 0.54), rough=0.9, noise=0.2, bump=0.3); stone_d = W.mat("stoneDark", (0.44, 0.43, 0.42), rough=0.9, noise=0.2, bump=0.3)
    roofm = W.mat("roofGold", (0.8, 0.56, 0.14), rough=0.35); bannerm = W.mat("banner", (0.86, 0.62, 0.12), rough=0.6); voidm = W.mat("void", (0.04, 0.04, 0.05), rough=1.0)
    CX, CY, WH = 21.0, 22.0, 8.0
    for s in (-1, 1):
        W.box("wallX", (1.6, 2 * CY, WH), (s * CX, 0, WH / 2), stone, bevel=0.05); W.box("wallY", (2 * CX, 1.6, WH), (0, s * CY, WH / 2), stone, bevel=0.05)
        for t in np.arange(-CY + 1.5, CY - 1, 2.2): W.box("merlon", (1.6, 1.0, 1.1), (s * CX, t, WH + 0.55), stone, bevel=0.04)
        for t in np.arange(-CX + 1.5, CX - 1, 2.2): W.box("merlon", (1.0, 1.6, 1.1), (t, s * CY, WH + 0.55), stone, bevel=0.04)
        for t in (-14, -7, 0, 7, 14):   # banners hang on the inner faces of the long walls, windows between them
            W.box("banner", (0.08, 1.6, 3.6), (s * (CX - 0.85), t, WH - 2.4), bannerm, bevel=0.01)
            W.box("window", (0.06, 0.9, 1.6), (s * (CX - 0.82), t + 3.5, WH - 3.0), voidm, bevel=0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            W.box("tower", (5, 5, 14), (sx * CX, sy * CY, 7), stone_d, bevel=0.06)
            bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=3.9, depth=4.5, location=(sx * CX, sy * CY, 16.25), rotation=(0, 0, rad(45)))
            bpy.context.object.data.materials.append(roofm)
    W.box("gate", (6, 0.3, 5.5), (0, CY - 0.75, 2.75), voidm, bevel=0); W.box("gateArch", (7.4, 1.9, 1.2), (0, CY, 6.1), stone_d, bevel=0.05)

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
if ROYALS: CAST = {"ren": RCAST["ren"], "aldric": RCAST["aldric"], "judge": RCAST["headmaster"]}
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

# the gold class watches in a ring (royals script: "Nobody clapped"): still, silent. Not in ACT, so every shot keeps them.
# Gaps on +-x and +-y keep the standoff, dash and tracking cameras clear.
HAIRS = [("Adrian/Adrian_Handle56", "#3a2a1e"), ("Blake/Blake_Handle92", "#14110f"), ("Bobby/Bobby_Handle120", "#8a5a2a"),
         ("CuteGirl/CuteGirl_Handle4", "#d8b060"), ("Charlie/Charlie_Handle10", "#5a3a22"), ("Danny/Danny_Handle93", "#1c1a1a"),
         ("Bowie/Bowie_Handle77", "#b0502a"), ("Brett/Brett_Handle114", "#e0c070")]
SKINS = ["#f0cfae", "#d9a27a", "#b98562", "#f3d6bd", "#8d5a3c"]
for i, a_ in enumerate((30, 50, 128, 146, 164, 182, 200, 218, 236, 302)):   # 320 stood right in front of the final wide
    hf, hc_ = HAIRS[i % len(HAIRS)]; rr = 7.5 + 0.6 * (i % 2)
    if ROYALS: spec = RCAST["gold_student_a" if i % 2 else "gold_student_b"]
    else: spec = {"skin": SKINS[i % len(SKINS)], "hair": {"roblox": [{"files": [f"library/{hf}.obj"], "color": hc_, "offset": [0, 0.3, 0]}]},
            "outfit": {"torso": {"kind": "jacket", "color": "#d8a828", "inner": "#f4f0e6", "trim": "#8a5a10"}, "sleeves": {"color": "#d8a828"},
                       "legs": {"color": "#f4f0e6" if i % 3 else "#3a3a44", "shoes": "#3a2a1a"}}}
    r6.avatar(f"student{i}", spec, loc=(rr * math.cos(rad(a_)), rr * math.sin(rad(a_)), 0), yaw=a_ - 90, pose="stand",
              face=("deadpan", "stern")[i % 2])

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
    # anticipation / follow-through / reaction keys (2026-12-09 animation pass: the move between the poses)
    "crouch":  {"R": (-40, 10), "L": (-25, -25), "lean": 30, "hips": (-50, 40), "drop": 0.2},
    "slashFT": {"R": (10, 20), "L": (30, -30), "lean": 32, "hips": (-46, 38), "drop": 0.16, "head": (8, 0, 0)},
    "swipeFT": {"R": (-60, 95), "L": (20, -40), "lean": 20, "hips": (-32, 26), "drop": 0.1, "head": (0, 0, 14)},
    "coil":    {"R": (-30, 30), "L": (-40, -20), "lean": -6, "hips": (-30, 30), "drop": 0.12, "head": (-5, 0, 0)},
    "lungeFT": {"R": (-80, 0), "L": (45, -25), "lean": 30, "hips": (-60, 45), "drop": 0.22},
    "hitBack": {"R": (-110, 55), "L": (-150, -30), "lean": -30, "head": (35, 0, 8), "hips": (20, -25)},
    "flail":   {"R": (-170, 30), "L": (-170, -30), "head": (20, 0, 0), "hips": (10, -15)},
    "sprawl":  {"R": (-160, 60), "L": (-160, -60), "head": (10, 0, 0), "hips": (15, -20)},
    "elbows":  {"R": (40, 15), "L": (40, -15), "lean": -10, "head": (-25, 0, 0), "hips": (-40, -40)},
    "pre":     {"R": (-20, 8)},
    # wide swings (zaiyh: the swing comes from around, not a plain Roblox chop): the sword arm, held out, sweeps round the
    # shoulder (3rd value: turn about the vertical, - = his right/back, + = across to his left) while the whole body twists with it
    "wideWind": {"R": (-95, -45, -120), "L": (-30, 20), "lean": -4, "hips": (-25, 20), "drop": 0.08, "head": (0, 0, -10)},
    "wideHit":  {"R": (-85, -45, -10), "L": (10, -20), "lean": 18, "hips": (-40, 32), "drop": 0.14},
    "wideFT":   {"R": (-75, -45, 95), "L": (25, -30), "lean": 24, "hips": (-45, 36), "drop": 0.16, "head": (0, 0, 10)},
    "coilWide": {"R": (-35, -45, -115), "L": (-35, 25), "lean": 4, "hips": (-35, 30), "drop": 0.14, "head": (0, 0, -8)},
    "wideUp":   {"R": (-95, -45, -5), "L": (30, -20), "lean": 26, "hips": (-55, 40), "drop": 0.2},
    "wideUpFT": {"R": (-125, -45, 90), "L": (40, -25), "lean": 28, "hips": (-58, 42), "drop": 0.2, "head": (0, 0, 10)},
}
# Easing (Blender's own, set for the keys inserted next): "EXPO" accelerates INTO the next key (a strike),
# "BACK" overshoots and settles out of it (follow-through, knockback), "LINEAR" for steady travel, "BEZIER" eases both ends.
PREF = bpy.context.preferences.edit; IP0 = PREF.keyframe_new_interpolation_type
import atexit; atexit.register(lambda: setattr(PREF, "keyframe_new_interpolation_type", IP0))
def key(o, path, f, ip=None):
    """a fresh key with its easing (a replaced key would keep its old one); every other key in the script stays BEZIER"""
    try: o.keyframe_delete(path, frame=f)
    except RuntimeError: pass
    PREF.keyframe_new_interpolation_type = ip or "BEZIER"; o.keyframe_insert(path, frame=f); PREF.keyframe_new_interpolation_type = "BEZIER"
HIPZ = None
def set_pose(key_, pose, f, root_extra=None, ip=None):
    pz = P[pose] if isinstance(pose, str) else pose; pv = PV[key_]; global HIPZ
    for s in ("R", "L"):
        a_ = tuple(pz.get(s, (0, 0))) + (0,); o = pv["arm" + s]; o.rotation_euler = (rad(a_[0]), rad(a_[1]), rad(a_[2])); key(o, "rotation_euler", f, ip)
    hp = pz.get("hips", (0, 0))
    for i, s in enumerate(("R", "L")):
        o = pv["hip" + s]; o.rotation_euler = (rad(hp[i]), 0, 0); key(o, "rotation_euler", f, ip)
    b = pv["body"]; b.rotation_euler = (rad(pz.get("lean", 0)), 0, 0); key(b, "rotation_euler", f, ip)   # + lean = forward (the sign was inverted until 2026-12-09)
    hx, hy, hz = pz.get("head", (0, 0, 0)); h = pv["headpivot"]
    if ROYALS and key_ == "aldric": hx -= 14   # chin up (negative = up): the approved cast's blond fringe hid his eyes in every close-up; reads proud too
    h.rotation_euler = (rad(hx), rad(hy), rad(hz)); key(h, "rotation_euler", f, ip)

def place(who, f, xy=None, yaw=None, z=0.0, fall=0.0, ip=None):
    """the whole body: position, facing, height (crouch / floor) and a fall about the feet (deg, - = backwards)"""
    r = ACT[who]; base = {"ren": (REN, 180), "aldric": (ALD, 0), "judge": (JUDGE, 90)}[who]
    x, y = xy if xy is not None else base[0]; yw = base[1] if yaw is None else yaw
    r.location = (x, y, z); r.rotation_euler = (rad(fall), 0, rad(yw))
    key(r, "location", f, ip); key(r, "rotation_euler", f, ip)

def idle(key, pose, f0, n, amt=1.0, every=14, seed=0):
    """a held pose that breathes: lean, arms and head drift a little (nobody stands frozen in a held shot)"""
    base = P[pose]; r = random.Random(seed)
    for k, f in enumerate(range(f0, f0 + n + every, every)):
        s = amt * (1 if k % 2 else -1); d = dict(base)
        d["lean"] = base.get("lean", 0) + 2.0 * s
        for side, amp in (("R", 3), ("L", -2)):
            a_ = list(base.get(side, (0, 0))); a_[0] += amp * s; d[side] = tuple(a_)
        hx, hy, hz = base.get("head", (0, 0, 0)); d["head"] = (hx + 1.5 * s, hy, hz + r.uniform(-3, 3) * amt)
        set_pose(key, d, f)

YAW0 = {"ren": 180, "aldric": 0, "judge": 90}
def run_cycle(who, f0, f1, y0, y1, step=5, x=0.0, head=10):   # head: pitch; close-ups pass a negative one so the face (eyes) clears the hair
    """a real run, keyed every frame: legs and the free arm swing in opposition, the sword arm pumps back, the body leans,
    twists with the stride and bobs (hips drop at full stride so the feet stay on the snow), and the root covers the ground"""
    for f in range(f0, f1 + 1):
        t = (f - f0) / max(1, f1 - f0); ph = math.pi * (f - f0) / step; s = math.sin(ph); a = 42 * s
        set_pose(who, {"hips": (-a, a), "L": (-62 * s - 10, -10), "R": (40 * s + 15, 12),
                       "lean": 24 + 3 * abs(math.cos(ph)), "head": (head, 0, -4 * s)}, f)   # head tips up to look ahead over the forward lean
        z = -2 * U * (1 - math.cos(math.radians(a))) + 0.03 * abs(math.cos(ph))
        place(who, f, xy=(x, y0 + (y1 - y0) * t), yaw=YAW0[who] + 6 * s, z=z)
def contacts(f0, f1, step=5):   # the frames a foot strikes the snow (full stride)
    return [f for f in range(f0, f1 + 1) if (f - f0) % step == step // 2]

def drop_of(pose):
    pz = P[pose]
    if pz.get("floor"): return -(2 * U) + 0.5 * U * 0.6
    return -pz.get("drop", 0.0)

# ------------------------------------------------------------------ faces: the decal swaps on its frame
FACE_IMG = {}
def face_image(face, who=None):
    spec = CAST.get(who, {}) if who else {}
    if spec.get("faceImage"):
        fp = os.path.join(r6.RBX, spec["faceImage"]); var = os.path.splitext(fp)[0] + "_" + face + ".png"
        fp = var if os.path.exists(var) else fp
        if fp not in FACE_IMG: FACE_IMG[fp] = bpy.data.images.load(fp, check_existing=True)
        return FACE_IMG[fp]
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
        im = face_image(face, k)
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
REN_RIM, ALD_RIM = (0.62, 0.66, 0.78), (1.0, 0.62, 0.08)   # Ren's slash rim silver-gray (his power is gray)

# ------------------------------------------------------------------ sword auras (zaiyh): Aldric's blade crackles gold, Ren's black and
# red like Conqueror's Haki (zaiyh's reference: Roger vs Whitebeard): each bolt is a hot near-white core inside a fat glow, jagging
# along the blade then leaping off it into the air with a branch; Ren's carry a black streak beside them. Redrawn on 2s (anime_cel).
# Kept small: Ren is holding back.
M_GOLD = W.mat("boltGold", (1.0, 0.95, 0.7), emit=(1.0, 0.92, 0.6), strength=30.0)
M_GOLDGLOW = W.mat("boltGoldGlow", (1.0, 0.7, 0.1), emit=(1.0, 0.62, 0.08), strength=7.0)
# royals script: Ren's power is GRAY now (white only at the very end), so his bolts are silver-gray with the black streak;
# a few RED bolts join the clash only, to foreshadow the power that comes out later (zaiyh)
M_GRAY = W.mat("boltGray", (0.93, 0.95, 1.0), emit=(0.92, 0.94, 1.0), strength=26.0)
M_GRAYGLOW = W.mat("boltGrayGlow", (0.5, 0.53, 0.6), emit=(0.5, 0.53, 0.6), strength=3.5)
M_RED = W.mat("boltRed", (1.0, 0.6, 0.65), emit=(1.0, 0.55, 0.6), strength=30.0)
M_REDGLOW = W.mat("boltRedGlow", (1.0, 0.05, 0.1), emit=(1.0, 0.04, 0.08), strength=8.0)
M_BLACK = W.mat("boltBlack", (0.01, 0.01, 0.012), rough=1.0)
AURA = {}
for k in ("ren", "aldric"):   # bolts hang off an empty under the sword, so the per-shot sword show/hide (direct children only) leaves them alone
    AURA[k] = bpy.data.objects.new(f"aura_{k}", None); scn.collection.objects.link(AURA[k]); AURA[k].parent = SWORD[k]
def tube(pts, r, mat, parent=None):
    cu = bpy.data.curves.new("bolt", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 1
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (q[0], q[1], q[2], 1)
    o = bpy.data.objects.new("bolt", cu); scn.collection.objects.link(o); o.data.materials.append(mat)
    if parent: o.parent = parent
    FX.append(o); return o
def flash_for(o, f, n=2):
    for fr, hid in ((f - 1, True), (f, False), (f + n, True)): o.hide_render = hid; o.keyframe_insert("hide_render", frame=fr)
def blade_bolt(r, reach=0.3):
    """a jagged bolt: starts on the blade (local -y), runs along it a little, then leaps off into the air; returns (main, branch)"""
    y = r.uniform(-0.95, -0.2); pts = [(0, y, r.uniform(-0.03, 0.03))]
    out = V((r.uniform(-1, 1), r.uniform(-0.4, 0.4), r.choice((-1, 1)) * r.uniform(0.5, 1))).normalized()
    for k in range(1, 8):
        t = k / 7; p = V(pts[-1]) + V((0, r.uniform(-0.06, 0.02) * (1 - t), 0)) + out * reach * t / 3.5
        p += V((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))) * 0.035   # the zigzag
        pts.append(tuple(p))
    j = r.randint(2, 4); d = V((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))).normalized() * reach * 0.12
    br = [pts[j]] + [tuple(V(pts[j]) + d * i + V((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))) * 0.02) for i in (1, 2, 3)]
    return pts, br
def bolt(pts, who, parent=None, f=0, s=1.0):
    """one bolt as core + glow (+ black streak beside it for Ren's gray and the red), shown for 2 frames from f"""
    core, glow = {"ren": (M_GRAY, M_GRAYGLOW), "red": (M_RED, M_REDGLOW), "aldric": (M_GOLD, M_GOLDGLOW)}[who]
    flash_for(tube(pts, 0.005 * s, core, parent), f); flash_for(tube(pts, 0.016 * s, glow, parent), f)
    if who != "aldric": flash_for(tube([(x + 0.018, y, z - 0.012) for x, y, z in pts], 0.006 * s, M_BLACK, parent), f)
def aura(who, f0, f1, seed=0, n=2, reach=0.3):
    """crackle on the sword from f0 to f1: gold for Aldric, black and red for Ren"""
    r = random.Random(seed)
    for f in range(f0, f1, 2):
        for _ in range(n):
            main, br = blade_bolt(r, reach); bolt(main, who, AURA[who], f, 1.7); bolt(br, who, AURA[who], f, 1.2)   # thick enough to read in wides
def expand(center, f, seed=0, flashes=3, r0=0.25, r1=0.5):
    """zaiyh: the swords hit, then the coating lightning bursts outward from the contact point, gold and black-red, and
    dies; modest (r1 = 0.5 m) because Ren is not using his full strength"""
    r = random.Random(seed); c = V(center)
    for k in range(flashes):
        reach = r0 + (r1 - r0) * k / max(1, flashes - 1)
        for i in range(6):
            d = V((r.uniform(-1, 1), r.uniform(-0.5, 0.5), r.uniform(-0.6, 1))).normalized(); pts = [tuple(c)]
            for s in range(1, 7):
                pts.append(tuple(c + d * reach * s / 6 + V((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))) * 0.04))
            bolt(pts, ("aldric", "ren", "aldric", "ren", "aldric", "red")[i], None, f + 2 * k, 1.3 - 0.25 * k)   # one red in six: foreshadowing
def eye_glow(who, f0, f1):
    """Conqueror's-Haki red eyes: a hot red dot plus a soft red halo over each eye, on the head mesh, from f0 to f1"""
    hd = next(c for c in PV[who]["headpivot"].children if c.type == "MESH" and c.name.startswith("head"))
    bb = [V(v) for v in hd.bound_box]; lo = V((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb)))
    hi = V((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb))); sz = hi - lo; mid = (lo + hi) / 2
    hot = W.mat("eyeHot", (0.95, 0.97, 1.0), emit=(0.95, 0.97, 1.0), strength=30.0)      # gray-white: Ren's power is gray (royals script)
    halo = W.mat("eyeHalo", (0.55, 0.58, 0.66), emit=(0.55, 0.58, 0.66), strength=4.0)
    for s in (-1, 1):   # Ren's fringe hides his eyes, so they glow just under it; spacing tuned on the close-up frame
        at = (mid.x + s * 0.12 * sz.x, lo.y + 0.05 * sz.y, mid.z + 0.08 * sz.z)
        for m, rr in ((hot, 0.07), (halo, 0.16)):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=rr * sz.x, segments=12, ring_count=6, location=at)
            o = bpy.context.object; o.scale = (1, 0.25, 0.7); o.data.materials.append(m); o.parent = hd; FX.append(o)   # removed after the shot (show() would unhide it later)
            for fr, hid in ((0, True), (f0, False), (f1, True)): o.hide_render = hid; o.keyframe_insert("hide_render", frame=fr)
def spiral(center, f, life=12, seed=0):
    """at the clash the two auras meet: a gold strand and a black-red strand twist round each other and rise, small"""
    r = random.Random(seed); cx, cy, cz = center
    for k, fr in enumerate(range(f, f + life, 2)):
        grow = 0.6 + 0.4 * k / max(1, life // 2)
        for strand, who in enumerate(("aldric", "ren")):
            ph = k * 0.9 + strand * math.pi; pts = []
            for i in range(14):
                t = i / 13; a = ph + t * math.pi * 3
                rad_ = (0.08 + 0.22 * t) * grow
                pts.append((cx + rad_ * math.cos(a) + r.uniform(-0.02, 0.02), cy + rad_ * math.sin(a) + r.uniform(-0.02, 0.02), cz - 0.2 + 0.55 * t * grow))
            bolt(pts, who, None, fr, 1.2)
        if k % 2 == 0:   # a thin red thread flickers through the twist every other drawing: a hint, not a third colour
            bolt([(x * 0.8 + cx * 0.2 + r.uniform(-0.03, 0.03), y * 0.8 + cy * 0.2, z) for x, y, z in pts], "red", None, fr, 0.6)

# ------------------------------------------------------------------ gold fire (royals script: "He threw gold fire. I walked right through it.")
# zaiyh's reference (2026-12-09, a Roblox anime fire VFX): sharp jagged cel flames, yellow inside an orange-red rim, crisp edges
# and a strong glow, with glowing ribbons swirling round the base. So: flat flame shards turned to the camera (two drawings
# that swap on 2s, so the fire boils), and spiral ribbons (yellow-white core, orange rim) spinning round it.
# Tried before and dropped: volume fire (washed out on the snow), solid teardrop cones ("too goofy"), soft wispy tongues.
import bmesh
def fire_tex(name, mode):
    """zaiyh's reference texture: a hot white-yellow core that glows (blooms), through gold and orange to a red edge that fades
    out wispy, with brush-stroke streaks running along the ribbon / up the flame, churning every frame.
    mode "ribbon": across = distance from the ribbon's centre line (UV v); "shard": distance from the flame's base centre"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
    N.remove(N["Principled BSDF"]); M = lambda op, a, b=None, clamp=False: _math(N, L, op, a, b, clamp)
    tc = N.new("ShaderNodeTexCoord"); sx = N.new("ShaderNodeSeparateXYZ")
    if mode == "ribbon":
        L.new(tc.outputs["UV"], sx.inputs[0]); along = sx.outputs["X"]; across = M("ABSOLUTE", M("MULTIPLY", M("SUBTRACT", sx.outputs["Y"], 0.5), 2.0))
    else:
        L.new(tc.outputs["Object"], sx.inputs[0]); along = sx.outputs["Z"]
        across = M("SQRT", M("ADD", M("POWER", M("MULTIPLY", sx.outputs["X"], 2.2), 2.0), M("POWER", M("MULTIPLY", M("SUBTRACT", sx.outputs["Z"], 0.1), 0.62), 2.0)), clamp=True)
    tm = N.new("ShaderNodeValue"); d = tm.outputs[0].driver_add("default_value").driver; d.type = "SCRIPTED"; d.expression = "frame"
    flow = M("SUBTRACT", M("MULTIPLY", along, 3.0), M("MULTIPLY", tm.outputs[0], 0.22 if mode == "ribbon" else 0.12))   # the pattern streams up the flame / along the ribbon
    def noise(sx_, sy_, scale, w_div, detail):
        cx = N.new("ShaderNodeCombineXYZ"); L.new(M("MULTIPLY", flow, sx_), cx.inputs[0]); L.new(M("MULTIPLY", across, sy_), cx.inputs[1])
        nz = N.new("ShaderNodeTexNoise"); nz.noise_dimensions = "4D"; nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = detail
        dr = nz.inputs["W"].driver_add("default_value").driver; dr.type = "SCRIPTED"; dr.expression = f"frame / {w_div}"
        L.new(cx.outputs[0], nz.inputs["Vector"]); return nz.outputs["Fac"]
    big = noise(1.0, 16.0, 1.6, 6, 4.0); fine = noise(2.5, 42.0, 2.4, 3, 6.0)   # broad strokes + fine hair streaks
    # zaiyh: "get rid of the grainy look": the streak noise read as wood grain, so only a gentle wobble of the broad noise is
    # left (the bands still breathe and flow) and the fine streaks and dark strokes are gone: smooth, glossy core-to-rim
    shade = M("ADD", M("MULTIPLY", across, 0.9), M("MULTIPLY", M("SUBTRACT", big, 0.5), 0.12), clamp=True)
    cr = N.new("ShaderNodeValToRGB"); el = cr.color_ramp.elements
    el[0].color = (1.0, 0.95, 0.45, 1); el[1].position = 0.97; el[1].color = (0.85, 0.05, 0.0, 0)
    for pos, c in ((0.2, (1.0, 0.72, 0.04, 1)), (0.5, (1.0, 0.36, 0.0, 1)), (0.78, (0.9, 0.1, 0.0, 1)), (0.86, (0.85, 0.06, 0.0, 0.85))): el.new(pos).color = c
    L.new(shade, cr.inputs["Fac"])
    # shadows: dark red-brown strokes where the fine streaks dip, only away from the hot core (depth, like inked anime fire)
    dark = M("MULTIPLY", fine, 0.0)   # shadow strokes off (part of the grain zaiyh disliked)
    # gloss (zaiyh, 2026-12-10: "a little bit more shiny, a more glossy look"): a thin near-white highlight streak running
    # along one side of the body, like light on a glossy surface; it breathes with the broad noise and stays off the rim
    side = M("MULTIPLY", M("SUBTRACT", sx.outputs["Y"], 0.5), 2.0) if mode == "ribbon" else M("MULTIPLY", sx.outputs["X"], 2.2)
    band = M("SUBTRACT", 1.0, M("DIVIDE", M("ABSOLUTE", M("SUBTRACT", side, -0.42)), 0.16), clamp=True)
    gloss = M("MULTIPLY", M("MULTIPLY", M("POWER", band, 2.0), M("ADD", 0.75, M("MULTIPLY", big, 0.5))),
              M("MULTIPLY", M("SUBTRACT", 0.8, across), 3.0, clamp=True), clamp=True)
    glc = N.new("ShaderNodeMix"); glc.data_type = "RGBA"; glc.inputs[7].default_value = (1.0, 0.97, 0.82, 1)
    L.new(M("MULTIPLY", gloss, 0.85), glc.inputs[0]); L.new(cr.outputs["Color"], glc.inputs[6])
    mxc = N.new("ShaderNodeMix"); mxc.data_type = "RGBA"; mxc.inputs[7].default_value = (0.28, 0.03, 0.0, 1)
    L.new(dark, mxc.inputs[0]); L.new(glc.outputs[2], mxc.inputs[6])
    em = N.new("ShaderNodeEmission"); L.new(mxc.outputs[2], em.inputs["Color"])
    L.new(M("ADD", M("ADD", M("MULTIPLY", M("POWER", M("SUBTRACT", 1.0, shade), 3.0), 2.6), 0.9), M("MULTIPLY", gloss, 2.4)), em.inputs["Strength"])   # the streak crosses the bloom threshold: it shines   # only the core crosses the bloom threshold (9 washed it all to cream under AgX)
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
    L.new(cr.outputs["Alpha"], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], N["Material Output"].inputs["Surface"]); return m
def _math(N, L, op, a, b=None, clamp=False):
    n = N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L.new(v, n.inputs[i])
    return n.outputs[0]
F_RIBBON = fire_tex("fireRibbon", "ribbon"); F_SHARD = fire_tex("fireShard", "shard")
def shard_mesh(name, r, spikes):
    """a flat jagged flame (local XZ plane): a rounded base and a crown of sharp, uneven spikes, the tallest near the middle"""
    pts = [(0.5 * math.cos(a), 0.28 * math.sin(a)) for a in [math.pi + math.pi * k / 8 for k in range(1, 8)]]   # rounded bottom, left to right
    top = [(-0.5, 0.05)]
    for k in range(spikes):
        x0 = -0.5 + k / spikes; x1 = x0 + 1 / spikes; mid = 1 - abs((x0 + x1) / 2) * 1.6
        top += [(x0 + 0.15 / spikes, r.uniform(0.15, 0.4) * mid + 0.1), ((x0 + x1) / 2 + r.uniform(-0.08, 0.08) / spikes, r.uniform(0.7, 1.5) * mid + 0.2)]
    top.append((0.5, 0.05))
    outline = pts + list(reversed(top))   # bottom left -> right, then the crown back right -> left
    bm = bmesh.new(); vs = [bm.verts.new((x, 0, z)) for x, z in outline]; bm.faces.new(vs)
    bmesh.ops.triangulate(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return me
_r = random.Random(7)
SHARDS = [shard_mesh(f"shard{i}", _r, _r.choice((3, 4, 5))) for i in range(8)]
def ribbon_mesh(name, span, rise, width):
    """a spiral ribbon: an arc of the unit circle that climbs as it goes, widest in the middle, sharp at both ends"""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new(); prev = None; n = 96; tv = {}   # 96 (was 28): smooth curves in close-ups (zaiyh: "higher resolution")
    for i in range(n + 1):
        t = i / n; a = span * t; w = width * math.sin(math.pi * t) ** 0.7 + 0.004
        c = V((math.cos(a), math.sin(a), rise * t)); pair = (bm.verts.new(c + V((0, 0, w / 2))), bm.verts.new(c - V((0, 0, w / 2))))
        tv[pair[0]] = (t, 0.0); tv[pair[1]] = (t, 1.0)   # UV: u along the ribbon, v across it (the texture's core is v = 0.5)
        if prev:
            fc = bm.faces.new((prev[0], pair[0], pair[1], prev[1]))
            for lp in fc.loops: lp[uv].uv = tv[lp.vert]
        prev = pair
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return me
def _cam_fwd(f, p):
    cf0, cams = CUR_SHOT; cp = V([c for c in cams if c[0] <= f - cf0 or c is cams[0]][-1][1])   # this shot's camera at frame f
    fwd = cp - p; fwd.z = 0; return fwd.normalized() if fwd.length else V((0, -1, 0))
def _path(keys, f):
    i = max(j for j in range(len(keys)) if keys[j][0] <= f) if f >= keys[0][0] else 0
    j = min(i + 1, len(keys) - 1); fa, pa, sa = keys[i]; fb, pb, sb = keys[j]
    t = 0 if fb == fa else max(0.0, min(1.0, (f - fa) / (fb - fa))); return V(pa).lerp(V(pb), t), sa + (sb - sa) * t
def _shown(o, f_on, f_off):
    for fr, hid in ((f_on - 1, True), (f_on, False), (f_off, True)): o.hide_render = hid; o.keyframe_insert("hide_render", frame=fr)
def glow_mat():
    """the fire's aura: a soft gold glow round each flame, brightest in the middle and fading out at the edge (no hard rim)"""
    m = bpy.data.materials.new("fireGlow"); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
    N.remove(N["Principled BSDF"]); M = lambda op, a, b=None, clamp=False: _math(N, L, op, a, b, clamp)
    tc = N.new("ShaderNodeTexCoord"); sx = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sx.inputs[0])
    d = M("SQRT", M("ADD", M("POWER", M("MULTIPLY", sx.outputs["X"], 2.0), 2.0), M("POWER", M("MULTIPLY", M("SUBTRACT", sx.outputs["Z"], 0.35), 1.4), 2.0)))
    a = M("MULTIPLY", M("POWER", M("SUBTRACT", 1.0, d, clamp=True), 2.0), 0.45)
    em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1.0, 0.62, 0.12, 1); em.inputs["Strength"].default_value = 2.0
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
    L.new(a, mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], N["Material Output"].inputs["Surface"]); return m
F_GLOW = glow_mat()
def glow_card():
    bm = bmesh.new(); vs = [bm.verts.new(c) for c in ((-0.5, 0, -0.15), (0.5, 0, -0.15), (0.5, 0, 1.1), (-0.5, 0, 1.1))]; bm.faces.new(vs)
    me = bpy.data.meshes.new("glowCard"); bm.to_mesh(me); bm.free(); me.materials.append(F_GLOW); return me
GLOW_CARD = glow_card()
def flame(f_on, f_off, keys, seed=0):
    """one cel flame following keys = [(frame, (x, y, z), size)]: rim, body and core layers, two drawings swapping on 2s,
    always turned to the camera, with a soft gold glow (aura) behind it that pulses with the flicker"""
    r = random.Random(seed); objs = []
    for d in range(2):   # two drawings
        sh = r.choice(SHARDS)
        for mat, s_, dz, push in ((F_SHARD, 1.0, 0.0, 0.0), (F_SHARD, 0.6, -0.05, 0.03)):   # the texture does core-to-rim; a smaller second shard adds a hot inner tongue
            me = sh.copy(); me.materials.append(mat); o = bpy.data.objects.new("flame", me); scn.collection.objects.link(o); FX.append(o)
            objs.append((o, d, s_, dz, push))
    g = bpy.data.objects.new("flameGlow", GLOW_CARD); scn.collection.objects.link(g); FX.append(g)
    objs.append((g, -1, 1.9, -0.1, -0.08))   # drawing -1: shown the whole time, a little behind the flame
    for f in range(f_on, f_off + 1):
        p, sz = _path(keys, f); fwd = _cam_fwd(f, p); yaw = math.atan2(fwd.x, -fwd.y); dr = ((f - f_on) // 2) % 2
        for o, d, s_, dz, push in objs:
            o.hide_render = (d not in (dr, -1)) or not (f_on <= f < f_off); key(o, "hide_render", f, "CONSTANT")
            if (f - f_on) % 2 == 0:   # the drawing moves on 2s...
                pul = r.uniform(0.9, 1.1) if d == -1 else 1.0
                o.location = p + fwd * push * sz + V((0, 0, dz * sz)); o.scale = (sz * s_ * pul, sz * s_ * pul, sz * s_ * 1.15 * pul); o["tilt"] = r.uniform(-0.12, 0.12)
                key(o, "location", f, "CONSTANT"); key(o, "scale", f, "CONSTANT")
            o.rotation_euler = (0, o.get("tilt", 0.0), yaw); key(o, "rotation_euler", f, "CONSTANT")   # ...but faces the camera every frame (a cut left slivers)
    return objs
def aura_glow(keys, f_on, f_off):
    """one big soft gold glow card, keys = [(frame, base, size)], facing the camera"""
    g = bpy.data.objects.new("auraGlow", GLOW_CARD); scn.collection.objects.link(g); FX.append(g); _shown(g, f_on, f_off)
    for f in range(f_on, f_off + 1, 2):
        p, sz = _path(keys, f); fwd = _cam_fwd(f, p); g.location = p - fwd * 0.2; g.scale = (sz, sz, sz)
        g.rotation_euler = (0, 0, math.atan2(fwd.x, -fwd.y)); key(g, "location", f, "CONSTANT"); key(g, "scale", f, "CONSTANT"); key(g, "rotation_euler", f, "CONSTANT")
# zaiyh (2026-12-09): keep the fire's exact shape and look, but make it shinier and less plain: embers fly off it, four-point
# anime twinkles flash on it, and it throws a warm pool of glow on the snow
def _emit_mat(name, col, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
    N.remove(N["Principled BSDF"]); em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = col + (1,)
    em.inputs["Strength"].default_value = strength; L.new(em.outputs[0], N["Material Output"].inputs["Surface"]); return m
def star_mesh(name, inner, mat):
    """a flat four-point sparkle (local XZ): long points on the axes, pinched waist"""
    bm = bmesh.new(); c = bm.verts.new((0, 0, 0)); ring = []
    for k in range(8):
        a = math.pi * k / 4; rr = 1.0 if k % 2 == 0 else inner; ring.append(bm.verts.new((rr * math.cos(a), 0, rr * math.sin(a))))
    for k in range(8): bm.faces.new((c, ring[k], ring[(k + 1) % 8]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat); return me
EMBER = star_mesh("ember", 0.45, _emit_mat("emberHot", (1.0, 0.72, 0.25), 9.0))      # chunky little ember, blooms
TWINKLE = star_mesh("twinkle", 0.12, _emit_mat("twinkleWhite", (1.0, 0.95, 0.75), 14.0))   # thin cross sparkle
def sparks(keys, f_on, f_off, seed=0, rate=2, twinkles=0.35):
    """embers thrown off a fire, keys = [(frame, centre, radius)]: rate a frame, each flies out and up, slows, shrinks and
    dies in 8-16 frames (on 2s); some are twinkles instead, a bright cross that flashes in place for 4 frames"""
    r = random.Random(seed)
    for f in range(f_on, f_off):
        for _ in range(rate):
            c, rad = _path(keys, f); d = V((r.gauss(0, 1), r.gauss(0, 1), abs(r.gauss(0, 1)) * 0.6)).normalized()
            tw = r.random() < twinkles; life = 4 if tw else r.randint(8, 16)
            o = bpy.data.objects.new("spark", TWINKLE if tw else EMBER); scn.collection.objects.link(o); FX.append(o); _shown(o, f, min(f + life, f_off + 6))
            p0 = c + d * rad * r.uniform(0.5, 0.9); v = d * rad * r.uniform(0.05, 0.1) + V((0, 0, rad * r.uniform(0.02, 0.05)))
            s0 = max(0.05, rad * (r.uniform(0.16, 0.24) if tw else r.uniform(0.07, 0.11))); roll = r.uniform(0, 0.8)   # smaller vanished in the wide
            for g in range(0, life + 1, 2):
                t = g / life; fr = f + g
                o.location = p0 + v * (g - 0.35 * g * g / life); k = s0 * ((math.sin(math.pi * t) * 1.3) if tw else (1 - t * 0.8))
                fwd = _cam_fwd(fr, o.location); o.scale = (k, k, k); o.rotation_euler = (0, roll, math.atan2(fwd.x, -fwd.y))
                for path in ("location", "scale", "rotation_euler"): key(o, path, fr, "CONSTANT")
def ground_glow(keys, f_on, f_off):
    """the warm pool of light the fire throws on the snow: a flat disc, keys = [(frame, (x, y), radius)]"""
    m = bpy.data.materials.new("groundGlow"); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
    N.remove(N["Principled BSDF"]); M = lambda op, a, b=None, clamp=False: _math(N, L, op, a, b, clamp)
    tc = N.new("ShaderNodeTexCoord"); vl = N.new("ShaderNodeVectorMath"); vl.operation = "LENGTH"; L.new(tc.outputs["Object"], vl.inputs[0])
    a = M("MULTIPLY", M("POWER", M("SUBTRACT", 1.0, vl.outputs["Value"], clamp=True), 1.8), 0.55)
    em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1.0, 0.5, 0.12, 1); em.inputs["Strength"].default_value = 1.6
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
    L.new(a, mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N["Material Output"].inputs["Surface"])
    bpy.ops.mesh.primitive_circle_add(vertices=32, radius=1.0, fill_type="NGON"); o = bpy.context.object; o.data.materials.append(m)
    FX.append(o); _shown(o, f_on, f_off)
    for f in range(f_on, f_off + 1, 2):
        p, rad = _path([(fk, (x, y, 0.02), rk) for fk, (x, y), rk in keys], f); o.location = p; o.scale = (rad, rad, 1)
        key(o, "location", f, "CONSTANT"); key(o, "scale", f, "CONSTANT")
def fireball(keys, f_on, f_off, seed=0, n=16):
    """a big ball of fire, keys = [(frame, centre, radius)]: n cel flames spread over a sphere round the centre (they face the
    camera, so the ball reads round with a jagged flaming edge), a hot core of bigger flames, and one big glow behind it all"""
    r = random.Random(seed)
    for k in range(n + 4):
        core = k >= n
        if core: d = V((r.uniform(-0.2, 0.2), r.uniform(-0.2, 0.2), r.uniform(-0.25, 0.1)))
        else:
            d = V((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized() * 0.62
        s = r.uniform(1.15, 1.4) if core else r.uniform(0.75, 1.0)
        flame(f_on, f_off, [(f, tuple(V(c) + d * rad - V((0, 0, 0.45 * rad * s))), rad * s) for f, c, rad in keys], seed=seed * 100 + k)
    aura_glow([(f, tuple(V(c) - V((0, 0, 1.0 * rad))), rad * 2.6) for f, c, rad in keys], f_on, f_off)
    sparks(keys, f_on, f_off, seed=seed + 7, rate=3)
    ground_glow([(f, (c[0], c[1]), rad * 2.2) for f, c, rad in keys], f_on, f_off)
def swirl(keys, f_on, f_off, seed=0, n=3):
    """glowing ribbons spiralling round the fire: keys = [(frame, centre, radius)]; each ribbon spins (on 2s), tilted"""
    r = random.Random(seed)
    for k in range(n):
        span, rise, w = r.uniform(3.2, 4.6), r.uniform(0.15, 0.45), r.uniform(0.06, 0.13); h0 = r.uniform(0.0, 0.9); tilt = (r.uniform(-0.3, 0.3), r.uniform(-0.3, 0.3))
        a0 = r.uniform(0, 6.3); spin = r.uniform(0.35, 0.55) * r.choice((1, 1, -1)); rr = r.uniform(0.85, 1.15)
        for mat, ws, rs in ((F_RIBBON, 1.8, 1.0),):   # one textured ribbon: white-yellow centre line, orange to red edges, streaks
            me = ribbon_mesh("ribbon", span, rise, w * ws); me.materials.append(mat)
            o = bpy.data.objects.new("ribbon", me); scn.collection.objects.link(o); FX.append(o); _shown(o, f_on, f_off)
            for f in range(f_on, f_off + 1, 2):
                c, rad_ = _path(keys, f); o.location = c + V((0, 0, h0 * rad_)); o.scale = (rad_ * rr * rs,) * 2 + (rad_,)
                o.rotation_euler = (tilt[0], tilt[1], a0 + spin * (f - f_on)); key(o, "location", f, "CONSTANT"); key(o, "scale", f, "CONSTANT"); key(o, "rotation_euler", f, "CONSTANT")
def fire_light(keys):
    li = bpy.data.lights.new("fireLight", "POINT"); li.color = (1.0, 0.72, 0.3); o = bpy.data.objects.new("fireLight", li)
    scn.collection.objects.link(o); FX.append(o)
    for f, p, e in keys: o.location = p; li.energy = e * 0.25; key(o, "location", f); li.keyframe_insert("energy", frame=f)   # x0.25: full energy tinted everything pink
def walk_cycle(who, f0, f1, y0, y1, step=12, x=0.0):
    """a calm, unhurried walk (Ren through the fire): small stride, arms loose, upright"""
    for f in range(f0, f1 + 1):
        t = (f - f0) / max(1, f1 - f0); ph = math.pi * (f - f0) / step; s = math.sin(ph); a = 18 * s
        set_pose(who, {"hips": (-a, a), "L": (-12 * s, -6), "R": (-30 + 8 * s, 8), "lean": 3, "head": (-6, 0, 0)}, f)
        place(who, f, xy=(x, y0 + (y1 - y0) * t), yaw=YAW0[who], z=-U * (1 - math.cos(math.radians(a))) + 0.01 * abs(math.cos(ph)))

# ------------------------------------------------------------------ after the hit (royals script): "A tiny cut on his cheek." "Aldric got
# up shaking, his face bright red."
def head_mesh(who): return next(c for c in PV[who]["headpivot"].children if c.type == "MESH" and c.name.startswith("head"))
def make_cut():
    hd = head_mesh("aldric"); bb = [V(v) for v in hd.bound_box]
    lo = V((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb))); hi = V((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb)))
    sz = hi - lo; mid = (lo + hi) / 2; cm = W.mat("cut", (0.62, 0.02, 0.03), rough=0.4)
    o = W.box("cheekCut", (0.3 * sz.x, 0.03 * sz.y, 0.012 * sz.z), (mid.x + 0.24 * sz.x, lo.y + 0.11 * sz.y, mid.z - 0.08 * sz.z), cm, rot=(0, rad(18), 0), bevel=0)
    o.parent = hd; o.hide_render = True; return o
CUT = make_cut()
def red_face(f_from, f_to):
    """Aldric's skin goes red with fury; keyed on the head material's skin colour, so it stays red afterwards"""
    mx = next(n for n in head_mesh("aldric").data.materials[0].node_tree.nodes if n.type == "MIX")
    sk = mx.inputs[6]; c0 = list(sk.default_value); red = (0.85, 0.16, 0.12, 1)
    sk.default_value = c0; sk.keyframe_insert("default_value", frame=f_from)
    sk.default_value = [0.4 * a + 0.6 * b for a, b in zip(c0, red)]; sk.keyframe_insert("default_value", frame=f_to)
def tremble(who, f0, f1, amp=0.007, seed=0):
    """shaking with rage: tiny jitter on top of whatever the body is doing (sampled per frame, then keyed)"""
    r = random.Random(seed); o = ACT[who]; base = []
    for f in range(f0, f1): scn.frame_set(f); base.append(o.location.copy())
    for f, b in zip(range(f0, f1), base):
        o.location = b + V((r.uniform(-amp, amp), r.uniform(-amp, amp), r.uniform(0, amp))); key(o, "location", f, "LINEAR")

# ------------------------------------------------------------------ camera
cam = bpy.data.cameras.new("cam"); CO = bpy.data.objects.new("cam", cam); scn.collection.objects.link(CO); scn.camera = CO
AIM = bpy.data.objects.new("aim", None); scn.collection.objects.link(AIM)
tr = CO.constraints.new("TRACK_TO"); tr.target = AIM; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
cam.dof.use_dof = True; cam.dof.focus_object = AIM; cam.dof.aperture_fstop = 2.8
def cam_key(f, pos, aim, lens=35, ip=None):
    """ip="CONSTANT" holds this framing until the next key: a cut inside a shot (no blur across it)"""
    CO.location = pos; AIM.location = aim; cam.lens = lens
    key(CO, "location", f, ip); key(AIM, "location", f, ip); key(cam, "lens", f, ip)
def cams_with_cuts(f0, cams):
    """cam keys (frame, pos, aim, lens[, "cut"]): a "cut" key jumps to the new framing (the key before it holds)"""
    for i, c in enumerate(cams):
        nxt_cut = i + 1 < len(cams) and len(cams[i + 1]) > 4 and cams[i + 1][4] == "cut"
        cam_key(f0 + c[0], c[1], c[2], c[3], ip="CONSTANT" if nxt_cut else None)
def shake(f0, f1, amp=0.06, seed=3):
    """an impact shake: the aim jumps side to side and settles (amp in metres at the aim), around the shot's own aim at each frame"""
    r = random.Random(seed); base = {}
    for f in range(f0, f1): scn.frame_set(f); base[f] = V(AIM.location)
    for f in range(f0, f1):
        k = (f - f0); a_ = amp * (0.74 ** k) * (1 if k % 2 == 0 else -1)
        AIM.location = base[f] + V((a_ * r.uniform(0.6, 1), a_ * r.uniform(-0.3, 0.3), a_ * r.uniform(0.4, 1))); key(AIM, "location", f)

# ------------------------------------------------------------------ the shots (frames are local; cam keys: (frame, pos, aim, lens))
H = 1.3   # head height in metres
def ren_h(z=0): return (REN[0], REN[1], H + z)
def ald_h(z=0): return (ALD[0], ALD[1], H + z)
SHOTS = []
def shot(id, n, setup, cams, impact=(), sounds=(), blur=True, fx=None):
    SHOTS.append(dict(id=id, n=n, setup=setup, cams=cams, impact=list(impact), sounds=list(sounds), blur=blur, fx=fx))

def S_close_ald(f0, n):
    place("aldric", f0); idle("aldric", "guard", f0, n, seed=1); FACE_PLAN.setdefault(f0, {})["aldric"] = "comic:smug"   # smug is his normal face (zaiyh, 2026-12-10)
shot("ald_close", 26, S_close_ald, [(0, (0.35, 0.6, 1.36), ald_h(0.02), 50), (25, (0.3, 0.95, 1.35), ald_h(0.02), 50)],
     sounds=[("riser_05", 25, 0)])
def S_close_ren(f0, n):
    place("ren", f0); idle("ren", "guard", f0, n, amt=0.6, seed=2); FACE_PLAN.setdefault(f0, {})["ren"] = "deadpan"
shot("ren_close", 26, S_close_ren, [(0, (-0.35, -0.6, 1.36), ren_h(0.02), 50), (25, (-0.3, -0.95, 1.35), ren_h(0.02), 50)],
     sounds=[("sword_shing", 2, -6)])
shot("sky", 16, lambda f0, n: None, [(0, (0, -6, 1.2), (0, 20, 9), 30), (15, (0, -6, 1.2), (0, 20, 10), 30)], sounds=[("wind_soft", 0, -10)])
def S_standoff(f0, n):
    for i, k in enumerate(("ren", "aldric")): place(k, f0); idle(k, "guard", f0 + 3 * i, n, amt=0.6, every=18, seed=3 + i)   # tension from stillness, not frozen
    place("judge", f0); idle("judge", "stand", f0, n, amt=0.4, every=20, seed=5)
    FACE_PLAN.setdefault(f0, {}).update(ren="deadpan", aldric="comic:smug", judge="suspicious")
shot("standoff", 72, S_standoff, [(0, (17, 0, 2.6), (0, 0, 0.7), 40), (71, (15, 0, 2.4), (0, 0, 0.7), 40)], sounds=[("wind_soft", 0, -8)])
def S_begin(f0, n):
    place("judge", f0); set_pose("judge", "stand", f0); set_pose("judge", "pre", f0 + 2, ip="BACK"); set_pose("judge", "begin", f0 + 5)   # small dip, then the arm snaps up and settles
    FACE_PLAN.setdefault(f0, {})["judge"] = "sternTalk"
shot("begin", 18, S_begin, [(0, (-3.3, 1.7, 1.35), (-5, 0, 1.45), 40), (17, (-3.5, 1.5, 1.35), (-5, 0, 1.5), 40)],
     sounds=[("bell_pop", 4, -2), ("riser_11", 17, -2)])
# royals script: "He threw gold fire. I walked right through it." Aldric throws a stream of real-looking gold fire; it swallows Ren
def S_goldfire(f0, n):
    place("aldric", f0, xy=(0, 3.6)); set_pose("aldric", "guard", f0)
    set_pose("aldric", {"R": (-55, 10), "L": (35, -20), "lean": -6, "hips": (-22, 18), "drop": 0.05, "head": (0, 0, -8)}, f0 + 4, ip="EXPO")   # loads the throw
    set_pose("aldric", {"R": (-40, 10), "L": (-95, -8), "lean": 16, "hips": (-35, 28), "drop": 0.1}, f0 + 7, ip="BACK")                   # and throws
    set_pose("aldric", {"R": (-40, 10), "L": (-88, -8), "lean": 13, "hips": (-35, 28), "drop": 0.1}, f0 + n - 1)
    place("ren", f0, xy=(0, -4.6)); idle("ren", "guard", f0, n, amt=0.4, seed=31)
    FACE_PLAN.setdefault(f0, {}).update(aldric="comic:smug", ren="deadpan")
    hand = V((0.34, 3.0, 1.3)); tgt = V((0, -4.6, 0.9))
    # zaiyh: "a big ball of fire": it forms in his hand, flies across the yard growing, and swallows Ren whole
    fireball([(f0 + 7, tuple(hand), 0.15), (f0 + 16, tuple(tgt), 0.95), (f0 + n, tuple(tgt + V((0, 0, 0.1))), 1.15)], f0 + 7, f0 + n, seed=30)
    swirl([(f0 + 7, tuple(hand), 0.25), (f0 + 16, tuple(tgt - V((0, 0, 0.6))), 0.8), (f0 + n, tuple(tgt - V((0, 0, 0.6))), 0.95)], f0 + 7, f0 + n, seed=35, n=3)
    fire_light([(f0 + 6, tuple(hand), 0), (f0 + 8, tuple(hand), 400), (f0 + 16, tuple(tgt + V((0, 0.8, 0.4))), 1600), (f0 + n, tuple(tgt + V((0, 0.8, 0.6))), 1300)])
shot("gold_fire", 32, S_goldfire, [(0, (1.2, 5.6, 1.6), (0, -1.5, 1.0), 30), (15, (1.1, 5.2, 1.55), (0, -2.5, 1.0), 32),
                                   (16, (0.8, -7.6, 1.3), (0, -4.6, 1.2), 35, "cut"), (31, (0.75, -7.3, 1.3), (0, -4.6, 1.25), 35)],
     sounds=[("whoosh_air", 6, -2), ("fire", 7, -2), ("cannon_fire", 16, -10)])
def S_walk(f0, n):
    # Ren walks out of the fire, unhurried; the flames part round him; his eyes glow gray; a little gray crackles on his blade
    walk_cycle("ren", f0, f0 + n - 1, -4.6, -3.0)
    eye_glow("ren", f0 + 6, f0 + n); aura("ren", f0, f0 + n, seed=33, n=2, reach=0.06)
    FACE_PLAN.setdefault(f0, {})["ren"] = "deadpan"
    # zaiyh: he walks out of the ball and only its aura is left round him: the gold glow and swirling ribbons stay, and a ring
    # of small flames on the snow burns down
    r = random.Random(34)
    for k in range(9):
        a_ = 2 * math.pi * k / 9 + r.uniform(-0.2, 0.2); p = (0.9 * math.cos(a_), -4.6 + 0.9 * math.sin(a_), 0.1); sz = r.uniform(0.35, 0.5)
        flame(f0, f0 + n, [(f0, p, sz), (f0 + n // 2, p, sz * 0.75), (f0 + n, p, 0.1)], seed=100 + k)
    aura_glow([(f0, (0, -4.6, 0.25), 2.6), (f0 + n, (0, -4.0, 0.25), 1.6)], f0, f0 + n)
    sparks([(f0, (0, -4.6, 0.5), 0.9), (f0 + n, (0, -4.3, 0.4), 0.8)], f0, f0 + n, seed=37, rate=2)   # embers keep drifting off the aura
    ground_glow([(f0, (0, -4.6), 2.0), (f0 + n, (0, -4.4), 1.4)], f0, f0 + n)
    swirl([(f0, (0, -4.6, 0.1), 1.0), (f0 + n, (0, -4.6, 0.3), 1.3)], f0, f0 + n, seed=36, n=3)   # the swirl keeps turning where he stood
    fire_light([(f0, (0, -4.3, 1.0), 1300), (f0 + n, (0, -4.6, 1.2), 700)])
shot("walk_through", 44, S_walk, [(0, (0.35, -1.3, 0.85), (0, -4.2, 1.15), 32), (43, (0.3, -0.8, 0.85), (0, -3.3, 1.2), 36)],
     sounds=[("fire", 0, -6), ("magic_shimmer", 6, -12)])
def S_dash(f0, n):
    # the duel's push-off: a low crouch held 3 frames, a spray of snow, then a real run away from the low camera
    set_pose("aldric", "crouch", f0); set_pose("aldric", "crouch", f0 + 2, ip="EXPO")
    place("aldric", f0, xy=(0, 4.6), z=drop_of("crouch")); place("aldric", f0 + 2, xy=(0, 4.6), z=drop_of("crouch"))
    run_cycle("aldric", f0 + 3, f0 + n - 1, 4.6, 2.6)
    FACE_PLAN.setdefault(f0, {})["aldric"] = "comic:smug"
    for f in contacts(f0 + 3, f0 + n - 1): burst((0, 4.6 - 2.0 * (f - f0 - 3) / (n - 4), 0.05), f, n=4, size=0.1, spread=0.5, life=10, seed=f)
    burst((0, 4.6, 0.05), f0 + 3, n=7, size=0.08, spread=1.1, life=10, up=0.4, seed=21)   # kept small: a big spray filled the low camera
shot("dash", 20, S_dash, [(0, (0.6, 7.2, 0.22), (0, 3.5, 0.35), 24), (19, (0.6, 5.4, 0.22), (0, 1.6, 0.45), 24)],
     impact=[(0, 20, "lines")], sounds=[("whoosh_air", 0, 0), ("riser_burst", 20, 0)])
# the duel's high tracking shot (1.9-2.8 s there): over Aldric's shoulder as both charge in, snow kicked at every stride
def S_track(f0, n):
    run_cycle("aldric", f0, f0 + n - 1, 3.8, 1.6); run_cycle("ren", f0, f0 + n - 1, -3.6, -1.4)
    for f in contacts(f0, f0 + n - 1):
        t = (f - f0) / (n - 1)
        burst((0, 3.8 - 2.2 * t, 0.05), f, n=3, size=0.09, spread=0.4, life=9, seed=f); burst((0, -3.6 + 2.2 * t, 0.05), f, n=3, size=0.09, spread=0.4, life=9, seed=f + 50)
    FACE_PLAN.setdefault(f0, {}).update(aldric="comic:smug", ren="determined")
shot("run_track", 18, S_track, [(0, (1.7, 6.3, 2.9), (0, 1.8, 0.45), 30), (17, (1.7, 4.0, 2.9), (0, -0.5, 0.45), 30)],
     sounds=[("whoosh_air", 0, -8)])
# the duel's split-second face inserts right before the clash (2.9-3.5 s there): the attacker shouting, the other one calm
# zaiyh (2026-12-09): the run into the clash must be a real, quick run. The old half-speed inserts strode in place (legs
# moving, almost no ground covered) and read as walking on air. Now each insert is a full-speed run covering ~0.12 m a
# frame (the stride's own speed, so feet don't slide), with the close-up cameras travelling with the runner; the inserts
# overlap in time (anime cheat) and the eye lock ends exactly where the clash starts (Aldric 1.05, Ren -0.75).
def S_shout(f0, n):
    run_cycle("aldric", f0, f0 + n - 1, 2.1, 1.15, head=-22)
    FACE_PLAN.setdefault(f0, {})["aldric"] = "angryFrown"   # the kit's angryTalk decal reads as laughing
shot("ald_shout", 8, S_shout, [(0, (0.25, 0.58, 1.0), (0, 2.1, 1.15), 40), (7, (0.22, -0.37, 1.0), (0, 1.15, 1.15), 42)],   # head and shoulders, tracking him
     impact=[(0, 8, "lines")], sounds=[("whoosh_quick", 0, -6)])
def S_stare(f0, n):
    run_cycle("ren", f0, f0 + n - 1, -2.1, -0.75, head=-22); FACE_PLAN.setdefault(f0, {})["ren"] = "determined"
    eye_glow("ren", f0, f0 + n)
# zaiyh: tight on his eyes as they glow, then zoom out to head and shoulders (the camera runs with him)
shot("ren_stare", 12, S_stare, [(0, (-0.25, -0.57, 1.0), (0, -2.1, 1.22), 95), (5, (-0.25, 0.04, 1.0), (0, -1.49, 1.22), 95),
                                (11, (-0.22, 0.73, 1.0), (0, -0.75, 1.15), 40)], sounds=[("magic_shimmer", 0, -10)])
def S_lock(f0, n):
    run_cycle("aldric", f0, f0 + n - 1, 2.25, 1.05, head=-15); run_cycle("ren", f0, f0 + n - 1, -1.95, -0.75, head=-15)
    FACE_PLAN.setdefault(f0, {}).update(aldric="comic:smug", ren="determined")
    aura("aldric", f0 + 1, f0 + n, seed=1, n=3, reach=0.08); aura("ren", f0 + 2, f0 + n, seed=2, n=3, reach=0.08)   # lightning coats the blades as they lock eyes
shot("eye_lock", 10, S_lock, [(0, (5.2, 0.2, 1.2), (0, 0.2, 1.1), 30), (9, (4.6, 0.15, 1.18), (0, 0.15, 1.1), 30)],
     sounds=[("wind_soft", 0, -10), ("magic_shimmer", 2, -12)])
def S_clash(f0, n):
    # Aldric carries the dash in (still moving at 1.05), winds up while closing, the slash accelerates into contact (frame 7);
    # both blades bounce off: follow-through, then each is shoved back and settles into guard
    # as in the duel, the attacker leaps in with the sword overhead, hangs a moment, and drops into the strike
    # both swing WIDE: the arm loads out behind the right shoulder with the body twisted away (-30), then the body unwinds
    # and the blade sweeps round to meet the other one in the middle, and carries on across to the left (follow-through)
    place("aldric", f0, xy=(0, 1.05)); place("aldric", f0 + 3, xy=(0, 0.85), z=0.35, yaw=-30, ip="EXPO")
    place("aldric", f0 + 7, xy=(0, 0.62), z=drop_of("wideHit"), yaw=15, ip="BACK"); place("aldric", f0 + 12, xy=(0, 0.72), z=drop_of("wideFT"), yaw=30)
    place("aldric", f0 + 16, xy=(0, 0.85), yaw=20); place("aldric", f0 + 22, xy=(0, 0.85), yaw=0)
    place("ren", f0, xy=(0, -0.75)); place("ren", f0 + 4, xy=(0, -0.68), z=drop_of("wideWind"), yaw=150, ip="EXPO")
    place("ren", f0 + 7, xy=(0, -0.62), z=drop_of("wideHit"), yaw=195, ip="BACK"); place("ren", f0 + 12, xy=(0, -0.7), z=drop_of("wideFT"), yaw=210)
    place("ren", f0 + 16, xy=(0, -0.8), yaw=200); place("ren", f0 + 22, xy=(0, -0.8), yaw=180)
    set_pose("aldric", "run", f0); set_pose("aldric", "wideWind", f0 + 3); set_pose("aldric", "wideWind", f0 + 5, ip="EXPO")
    set_pose("aldric", "wideHit", f0 + 7, ip="BACK"); set_pose("aldric", "wideFT", f0 + 10); set_pose("aldric", "guard", f0 + 21)
    set_pose("ren", "guard", f0); set_pose("ren", "wideWind", f0 + 4, ip="EXPO")
    set_pose("ren", "wideHit", f0 + 7, ip="BACK"); set_pose("ren", "wideFT", f0 + 10); set_pose("ren", "guard", f0 + 21)
    FACE_PLAN.setdefault(f0, {}).update(ren="determined", aldric="comic:smug")
    star((0, 0, 1.25), f0 + 7, 7); burst((0, 0, 0.05), f0 + 7, n=12, size=0.14, spread=1.3, life=16, seed=7)
    aura("aldric", f0, f0 + 7, seed=3, n=3, reach=0.08); aura("ren", f0, f0 + 7, seed=4, n=3, reach=0.08)   # still coating the blades
    expand((0, 0.1, 1.15), f0 + 13, seed=6, flashes=4)  # right after the hit frames (7-12 are flash/ink/separators): the coating bursts out, modest
    spiral((0, 0.1, 1.1), f0 + 15, life=10, seed=5)     # and gold and black-red twist round each other and fade, small
    slash((0.05, -0.15, 1.05), f0 + 7, REN_RIM, tilt=75, r=0.9); slash((0.08, 0.15, 1.1), f0 + 7, ALD_RIM, tilt=105, r=1.0)   # near-flat arcs: wide sweeps
# roblox-vfx beats: a dark beat right before the brightest frame, then impact frames with black separators
# camera, in three framings cut on the beats (the impact frames hide the cuts):
#  0-6  low over Ren's shoulder looking UP at Aldric leaping in, slow push (the duel's leap toward the lens)
#  7-15 high 3/4 wide for the contact, so both wide sweeps read
#  16-  side medium as they are shoved apart and settle
shot("clash", 26, S_clash, [(0, (-1.1, -1.9, 0.5), (0.2, 0.9, 1.4), 22), (6, (-1.0, -1.7, 0.5), (0.2, 0.75, 1.3), 22),   # off Ren's LEFT shoulder: his back never hides Aldric
                            (7, (3.6, -0.4, 2.4), (0, 0.1, 0.95), 28, "cut"), (15, (3.4, -0.38, 2.3), (0, 0.1, 0.95), 28),
                            (16, (3.3, 0.05, 1.15), (0, 0.05, 1.0), 28, "cut"), (25, (3.1, 0.05, 1.12), (0, 0.05, 1.0), 28)],
     impact=[(5, 2, "dark"), (7, 1, "white"), (8, 1, "ink"), (9, 1, "black"), (10, 1, "redInk"), (11, 1, "black"), (12, 1, "invert")],
     sounds=[("telescope_clang", 7, 2), ("cannon_fire", 7, -4), ("whoosh_quick", 3, 0), ("thunder", 7, -14)])
def S_hit(f0, n):
    # Ren coils (a short draw back), then the lunge accelerates and he travels into it; Aldric starts another windup and is
    # caught: head snaps back, body thrown back still tipping (the fall shot picks up that tilt)
    # Ren's winning cut is a wide RISING sweep: blade loaded low behind his right hip, body coiled away, then he steps in and
    # it comes round and up through Aldric's sword, finishing high on the left
    place("ren", f0, xy=(0, -0.8), z=drop_of("coilWide"), yaw=155); place("ren", f0 + 2, xy=(0, -0.86), z=drop_of("coilWide"), yaw=150, ip="EXPO")
    place("ren", f0 + 5, xy=(0, -0.3), z=drop_of("wideUp"), yaw=190, ip="BACK"); place("ren", f0 + 12, xy=(0, -0.24), z=drop_of("wideUpFT"), yaw=210)
    set_pose("ren", "coilWide", f0); set_pose("ren", "coilWide", f0 + 2, ip="EXPO"); set_pose("ren", "wideUp", f0 + 5, ip="BACK")
    set_pose("ren", "wideUpFT", f0 + 8); set_pose("ren", "wideUpFT", f0 + 17)
    place("aldric", f0, xy=(0, 0.85)); place("aldric", f0 + 5, xy=(0, 0.85), ip="BACK"); place("aldric", f0 + 13, xy=(0, 1.3), fall=-12); place("aldric", f0 + n - 1, xy=(0, 1.32), fall=-14)
    set_pose("aldric", "guard", f0); set_pose("aldric", "windup", f0 + 4); set_pose("aldric", "hitBack", f0 + 5, ip="BACK"); set_pose("aldric", "recoil", f0 + 12)
    for o in [SWORD["aldric"]] + list(SWORD["aldric"].children):
        o.hide_render = False; o.keyframe_insert("hide_render", frame=f0); o.hide_render = True; o.keyframe_insert("hide_render", frame=f0 + 5)
    FACE_PLAN.setdefault(f0, {}).update(ren="determined", aldric="angryFrown"); FACE_PLAN.setdefault(f0 + 5, {})["aldric"] = "shocked"
    star((0, 0.45, 1.1), f0 + 5, 6); slash((0, 0.4, 1.0), f0 + 4, REN_RIM, tilt=60, r=1.1)
shot("ren_hits", 22, S_hit, [(0, (-1.1, -2.0, 0.8), (0.25, 0.45, 1.0), 26), (4, (-1.0, -1.85, 0.78), (0.25, 0.45, 1.0), 26),   # off Ren's left: the coil loads out to his right, Aldric in view
                             (5, (-3.6, -0.3, 1.9), (0, 0.35, 0.9), 26, "cut"), (21, (-3.0, 0.1, 1.65), (0, 0.7, 0.9), 28)],   # cut on the hit, slow push-in toward Aldric   # cut on the hit, slow push-in through the aftermath   # wide enough to keep Aldric as he's thrown
     impact=[(3, 1, "dark"), (5, 1, "ink"), (6, 3, "whiteout"), (9, 12, "fade")],   # the duel's decisive hit: a held whiteout fading back over the aftermath
     sounds=[("cannon_fire", 5, 0), ("telescope_clang", 5, -6), ("crowd_gasp", 8, -10)])
def S_spin(f0, n):
    flyshow(f0)
    for k in range(0, n, 2):
        t = k / (n - 1); FLY.location = (0.1, 1.6 + 2.2 * t, 1.6 + 2.6 * math.sin(t * 1.3)); FLY.rotation_euler = (rad(4.5 * k * 2), rad(12), 0)
        FLY.keyframe_insert("location", frame=f0 + k); FLY.keyframe_insert("rotation_euler", frame=f0 + k)
shot("sword_spin", 48, S_spin, [(0, (1.6, 0.2, 1.4), (0.1, 1.8, 2.3), 35), (47, (1.4, 1.5, 2.2), (0.1, 3.6, 3.6), 35)],
     sounds=[("whoosh_air", 0, -4), ("magic_shimmer", 2, -12)], blur=False)
def S_fall(f0, n):
    # the tip-over keeps the hit's momentum: it accelerates (gravity), arms trail up, one bounce, a short slide, then he goes slack
    place("aldric", f0, xy=(0, 1.32), fall=-14, ip="EXPO"); set_pose("aldric", "recoil", f0); set_pose("aldric", "flail", f0 + 5)
    place("aldric", f0 + 7, xy=(0, 1.7), z=0.14, fall=-90); place("aldric", f0 + 9, xy=(0, 1.76), z=0.2, fall=-84); place("aldric", f0 + 11, xy=(0, 1.8), z=0.14, fall=-90)
    set_pose("aldric", "sprawl", f0 + 9); set_pose("aldric", "stand", f0 + 16)
    FACE_PLAN.setdefault(f0, {})["aldric"] = "shocked"
    burst((0, 2.2, 0.05), f0 + 7, n=14, size=0.16, spread=1.2, life=18, seed=11)
shot("ald_falls", 24, S_fall, [(0, (3.4, 0.7, 1.5), (0, 1.6, 0.6), 32), (23, (3.0, 0.8, 1.3), (0, 1.9, 0.3), 32)],
     impact=[(7, 1, "white")], sounds=[("thud_pile", 7, 0), ("riser_15", 7, -6)])
def S_lands(f0, n):
    place("aldric", f0, xy=(0, 1.8), z=0.14, fall=-90); FACE_PLAN.setdefault(f0, {})["aldric"] = "shocked"
    flyshow(f0)
    # tip first: +90 about x points the blade straight down; it stabs 0.2 m into the snow, then quivers and settles
    FLY.location = (-0.7, 2.6, 2.6); FLY.rotation_euler = (rad(72), 0, 0); FLY.keyframe_insert("location", frame=f0); FLY.keyframe_insert("rotation_euler", frame=f0)
    FLY.location = (-0.7, 2.6, 0.95); FLY.rotation_euler = (rad(88), 0, 0); FLY.keyframe_insert("location", frame=f0 + 6); FLY.keyframe_insert("rotation_euler", frame=f0 + 6)
    for df, ang in ((7, 83), (8, 92), (9, 85.5), (10, 90), (12, 87.5), (15, 88)):
        FLY.rotation_euler = (rad(ang), 0, 0); FLY.keyframe_insert("rotation_euler", frame=f0 + df)
    burst((-0.7, 2.6, 0.05), f0 + 6, n=7, size=0.08, spread=0.5, life=12, seed=5)
shot("sword_lands", 22, S_lands, [(0, (0.6, 0.6, 0.45), (-0.6, 2.6, 0.7), 30), (21, (0.5, 0.9, 0.42), (-0.6, 2.6, 0.7), 30)],
     impact=[(6, 1, "invert")], sounds=[("metal_clatter", 6, -2)])
def S_ground(f0, n):
    # he pushes up on his elbows, then sits up (a little overshoot), then breathes hard
    place("aldric", f0, xy=(0, 1.8), z=0.14, fall=-90); set_pose("aldric", "stand", f0)
    place("aldric", f0 + 4, xy=(0, 1.8), z=0.14, fall=-90); set_pose("aldric", "stand", f0 + 4)
    place("aldric", f0 + 10, xy=(0, 1.8), z=0.5 * (0.14 + drop_of("sitUp")), fall=-50); set_pose("aldric", "elbows", f0 + 10, ip="BACK")
    place("aldric", f0 + 15, xy=(0, 1.8), z=drop_of("sitUp"), fall=0); idle("aldric", "sitUp", f0 + 15, n - 15, amt=1.6, every=10, seed=8)
    FACE_PLAN.setdefault(f0, {})["aldric"] = "comic:fuming"
shot("ald_ground", 38, S_ground, [(0, (1.4, -0.3, 1.2), (0, 1.8, 0.55), 35), (37, (1.1, 0.1, 1.05), (0, 1.8, 0.6), 35)], sounds=[("riser_fear", 0, -14)])
def S_cheek(f0, n):   # royals script: "A tiny cut on his cheek."
    place("aldric", f0, xy=(0, 1.8), z=drop_of("sitUp")); idle("aldric", "sitUp", f0, n, amt=1.0, every=10, seed=40)
    FACE_PLAN.setdefault(f0, {})["aldric"] = "comic:fuming"
shot("cheek_cut", 18, S_cheek, [(0, (0.6, 1.05, 0.95), (0.05, 1.8, 0.9), 55), (17, (0.55, 1.15, 0.95), (0.05, 1.8, 0.9), 58)],
     sounds=[("sword_shing", 0, -14)])
def S_crowd(f0, n):   # royals script: "Nobody clapped." The gold class just stares; the camera drifts across them in silence
    place("judge", f0); idle("judge", "stand", f0, n, amt=0.3, every=20, seed=41); FACE_PLAN.setdefault(f0, {})["judge"] = "suspicious"
shot("crowd_silent", 30, S_crowd, [(0, (-4.4, -5.4, 1.45), (-6.8, 3.6, 1.3), 38), (29, (-4.3, -5.1, 1.45), (-6.8, 3.6, 1.3), 40)],   # down the row of faces, so many read in a portrait frame
     sounds=[("wind_soft", 0, -6)], blur=False)
def S_calm(f0, n):
    # Ren holds the lunge a beat, then steps back out of it and lowers the sword, slowly
    place("ren", f0, xy=(0, -0.24), z=drop_of("wideUpFT"), yaw=210); place("ren", f0 + 5, xy=(0, -0.24), z=drop_of("wideUpFT"), yaw=210); place("ren", f0 + 18, xy=(0, -0.62))
    set_pose("ren", "wideUpFT", f0); set_pose("ren", "wideUpFT", f0 + 5); set_pose("ren", "lower", f0 + 18); idle("ren", "lower", f0 + 18, n - 18, amt=0.5, every=16, seed=9)
    place("aldric", f0, xy=(0, 1.8), z=drop_of("sitUp")); idle("aldric", "sitUp", f0, n, amt=1.4, every=10, seed=10)
    FACE_PLAN.setdefault(f0, {}).update(ren="deadpan", aldric="comic:fuming")
shot("ren_calm", 38, S_calm, [(0, (-1.0, -2.6, 1.45), (0.05, -0.4, 1.2), 40), (37, (-0.9, -2.3, 1.45), (0.05, -0.4, 1.2), 40)],
     sounds=[("sword_shing", 12, -8)])
def S_enough(f0, n):
    place("judge", f0); set_pose("judge", "stand", f0); set_pose("judge", "pre", f0 + 2, ip="BACK"); set_pose("judge", "enough", f0 + 5)
    FACE_PLAN.setdefault(f0, {})["judge"] = "sternTalk"
shot("enough", 20, S_enough, [(0, (-3.3, 1.6, 1.35), (-5, 0, 1.45), 40), (19, (-3.5, 1.4, 1.35), (-5, 0, 1.47), 40)], sounds=[("bell_pop", 5, -4)])
FISTS = {"R": (10, 14), "L": (10, -14), "lean": 6, "hips": (-6, 6), "head": (-8, 0, 0)}   # standing, fists clenched at his sides
def S_fury(f0, n):
    # royals script: "Aldric got up shaking, his face bright red. 'You'll pay for that, Gray Boy.'" He sits trembling, then
    # gets up (the camera rises with him), stands shaking, and his face floods red
    place("aldric", f0, xy=(0, 1.8), z=drop_of("sitUp")); set_pose("aldric", "sitUp", f0); place("aldric", f0 + 9, xy=(0, 1.8), z=drop_of("sitUp"))
    set_pose("aldric", "sitUp", f0 + 9); set_pose("aldric", "elbows", f0 + 15, ip="EXPO")
    place("aldric", f0 + 22, xy=(0, 1.8), ip="BACK"); set_pose("aldric", FISTS, f0 + 22, ip="BACK"); set_pose("aldric", FISTS, f0 + n - 1)
    tremble("aldric", f0, f0 + n, amp=0.008, seed=11); red_face(f0 + 4, f0 + 20)
    FACE_PLAN.setdefault(f0, {})["aldric"] = "comic:fuming"
    # zaiyh 2026-12-11 "it blurs when he stands up": the focus sat on a fixed aim while he rose, so his face went soft; no depth of field here
    for f, s in ((f0 - 1, 2.8), (f0, 64.0), (f0 + n - 1, 64.0), (f0 + n, 2.8)): cam.dof.aperture_fstop = s; cam.keyframe_insert("dof.aperture_fstop", frame=f)
shot("ald_fury", 40, S_fury, [(0, (0.35, -0.2, 0.95), (0, 1.8, 0.85), 50), (9, (0.35, -0.15, 0.95), (0, 1.8, 0.85), 50),
                              (22, (0.32, 0.1, 1.3), (0, 1.8, 1.32), 50), (39, (0.3, 0.35, 1.3), (0, 1.8, 1.32), 50)],
     impact=[(0, 2, "redInk")], sounds=[("riser_11", 0, 0), ("cannon_fire", 0, -6)], blur=False)
def S_end(f0, n):
    place("ren", f0, xy=(0, -0.62)); idle("ren", "lower", f0, n, amt=0.5, every=16, seed=12)
    place("aldric", f0, xy=(0, 1.8)); set_pose("aldric", FISTS, f0); set_pose("aldric", FISTS, f0 + n - 1); tremble("aldric", f0, f0 + n, amp=0.006, seed=13)   # on his feet now, still shaking, staring at Ren
    place("judge", f0); idle("judge", "stand", f0, n, amt=0.4, every=18, seed=14)
    FACE_PLAN.setdefault(f0, {}).update(ren="deadpan", aldric="comic:fuming", judge="suspicious")
shot("end_wide", 96, S_end, [(0, (9, -7, 4.2), (0, 0.4, 0.5), 35), (95, (11.9, -9.2, 5.7), (0, 0.4, 0.5), 35)], sounds=[("wind_soft", 0, -8)])   # 96 frames (was 36): the slower voice needs ~2 s more on "He stared at me..."

OFFS = [0]
for s in SHOTS: OFFS.append(OFFS[-1] + s["n"])
TOTAL = OFFS[-1]
IDX = {s["id"]: i for i, s in enumerate(SHOTS)}
CHECK = [OFFS[i] + int(s["n"] * 0.5) for i, s in enumerate(SHOTS)] + [OFFS[IDX["clash"]] + 8, OFFS[IDX["ren_hits"]] + 5]
if os.environ.get("FT_FRAMES"): CHECK = [int(x) for x in os.environ["FT_FRAMES"].split(",")]   # stills of just these frames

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
def impact(path, mode, f=0, t=0.0):
    im = bpy.data.images.load(path); w, h = im.size; px = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(px)
    c = px.reshape(-1, 4)[:, :3]; li = c @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    th = float(np.percentile(li, 45))   # the darker shapes (people, swords) go black, the snow and sky white
    ink = np.clip((li - th) / 0.05, 0, 1)[:, None]
    if mode == "white": c[:] = c + (1 - c) * 0.82
    elif mode == "invert": c[:] = 1 - c
    elif mode == "ink": c[:] = ink
    elif mode == "dark": c[:] = (c * 0.5 + li[:, None] * 0.5) * 0.35   # the dark beat before the flash
    elif mode == "whiteout": c[:] = c + (1 - c) * 0.97
    elif mode == "fade": c[:] = c + (1 - c) * 0.9 * (1 - t) ** 1.5         # t: 0..1 through the fade
    elif mode == "black": c[:] = 0.02                                 # a separator between impact frames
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
W.setup(SCALE, CO, res=(1080, 1920), samples=24); scn.render.use_motion_blur = True
if hasattr(scn.render, "motion_blur_shutter"): scn.render.motion_blur_shutter = 0.5
scn.render.image_settings.file_format = "JPEG"; scn.render.image_settings.quality = 92
if os.environ.get("FT_CYCLES") == "1":   # cloud checks only (no GPU there, EEVEE renders black): Cycles on the CPU
    scn.render.engine = "CYCLES"; scn.cycles.device = "CPU"; scn.cycles.samples = 12; scn.cycles.use_denoising = True
WHO = {"ald_close": ["aldric"], "ren_close": ["ren"], "sky": [], "standoff": ["ren", "aldric", "judge"], "begin": ["judge"],
       "dash": ["aldric"], "run_track": ["ren", "aldric"], "ald_shout": ["aldric"], "ren_stare": ["ren"], "eye_lock": ["ren", "aldric"], "clash": ["ren", "aldric"], "ren_hits": ["ren", "aldric"], "sword_spin": [], "ald_falls": ["aldric"],
       "sword_lands": ["aldric"], "ald_ground": ["aldric"], "ren_calm": ["ren", "aldric"], "enough": ["judge"], "ald_fury": ["aldric"], "gold_fire": ["aldric", "ren"], "walk_through": ["ren"],
       "cheek_cut": ["aldric"], "crowd_silent": ["judge"],
       "end_wide": ["ren", "aldric", "judge"]}
for i, s in enumerate(SHOTS):
    f0, n = OFFS[i], s["n"]
    frames = [f for f in CHECK if f0 <= f < f0 + n] if STILLS else list(range(f0, f0 + n))
    if not frames or ASSEMBLE: continue
    hide_all_actors(); show(WHO[s["id"]])
    for k in ACT:   # everyone back to the start pose, then this shot's keys
        place(k, f0); set_pose(k, "stand", f0)
    for k in ("ren", "aldric"):   # a sword shows with its owner; Aldric's is gone once Ren knocks it away (after ren_hits)
        vis = k in WHO[s["id"]] and not (k == "aldric" and i > IDX["ren_hits"])
        for o in [SWORD[k]] + list(SWORD[k].children): o.hide_render = not vis; o.keyframe_insert("hide_render", frame=f0)
    for o in [FLY] + list(FLY.children): o.hide_render = True; o.keyframe_insert("hide_render", frame=f0)
    CUT.hide_render = i <= IDX["ren_hits"]; CUT.keyframe_insert("hide_render", frame=f0)   # the cheek cut is there from the hit on
    FACE_PLAN.setdefault(f0, {}).update({k: "neutralTalk" for k in ACT if k not in FACE_PLAN.get(f0, {})})
    CUR_SHOT = (f0, s["cams"])   # flame() turns its gold core toward this shot's camera
    s["setup"](f0, n)
    cams_with_cuts(f0, s["cams"])
    hits = [lf for (lf, nf, mode) in s["impact"] if mode in ("white", "ink", "redInk") and nf]
    cuts = [c[0] for c in s["cams"] if len(c) > 4 and c[4] == "cut" and hits and c[0] > hits[0]]
    if hits: shake(f0 + hits[0], f0 + min(n - 1, hits[0] + 7, *[c - 1 for c in cuts]), amp=0.05, seed=hits[0])   # stops before a cut   # one small shake per shot, the impact frames do the rest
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
            if os.path.exists(p) and f in frames: impact(p, mode, f, (f - f0 - lf) / max(1, nf - 1))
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
        if name.startswith(("riser", "warrior")) or name in ("bell_pop", "magic_shimmer", "transition"): continue   # zaiyh 2026-12-10: no risers, dings or transition sounds, ever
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
