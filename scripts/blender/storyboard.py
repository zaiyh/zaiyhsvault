"""Blender storyboard: one frame per shot of a project's story.json, staged in the Blender sets with the R6 cast.
Run once per set (the set is built once, then each shot's actors and camera are swapped in):
  blender -b -P scripts/blender/storyboard.py -- <outdir> <scale%> <project dir> <set> [hatch]
Frames are written as <outdir>/<shot number 001..>.png. What a shot shows comes from story.json (set, actors, clip -> pose,
last face -> expression, blue parts) and board_labels.json (close-up / medium / wide). The sets' layouts differ from the old
engine's, so each set has its own spots (STAGE) for each character instead of story.json's positions."""
import bpy, sys, os, json, math, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "world"))
a = sys.argv[sys.argv.index("--") + 1:]; OUTDIR, SCALE, PROJ, SET = os.path.abspath(a[0]), int(a[1]), a[2], a[3]
HATCH = len(a) > 4 and a[4] == "hatch"
HATCH_SHOTS = {"54_unscrew", "55_hatch", "56_inside", "57_goo", "58_taped", "59_names", "60_grandmaline", "61_bottom", "62_myschool"}
if HATCH: os.environ["SET_VIEW"] = "hatch"
MODULE = {"parlour": "parlour", "classroom": "classroom", "townSquare": "town_square", "mayorOffice": "office"}[SET]
S = importlib.import_module(MODULE)          # builds the set into the scene
import wkit as W, r6

def face_to(p, t): return math.degrees(math.atan2(t[0] - p[0], -(t[1] - p[1])))   # yaw that turns a character (front -y) toward t
# per set: character -> (x, y, floor z, look-at (x, y), seat height or None). Base names: mayor_blue* use "mayor".
SY, DY = getattr(S, "SY", 0), getattr(S, "DY", 0)
STAGE = {
    "parlour":     {"grandma": (-0.35, -0.5, 0, (0, 1.95), 0.45), "me": (0.7, 0.45, 0, (-0.35, -0.5), None),
                    "mayor": (0.9, -1.3, 0, (-0.35, -0.5), None)},
    "classroom":   {"me": (0.8, -0.3, 0, (1.7, 3.2), 0.45), "otto": (2.5, -0.3, 0, (0.8, -0.3), 0.45),
                    "teacher": (-2.6, 2.3, 0, (0.5, -1.0), None), "grandma": (-0.9, -0.3, 0, (1.7, 3.2), 0.45)},
    "mayorOffice": {"mayor": (0, DY + 1.0, 0, (0, DY), 0.6), "me": (0.9, DY - 1.1, 0, (0, DY + 1.0), None),
                    "grandma": (-0.9, DY - 1.1, 0, (0, DY + 1.0), None)},
    "townSquare":  {"mayor": (-1.4, SY + 0.1, 1.1, (-1.4, SY - 6), None), "grandma": (1.4, SY + 0.1, 1.1, (1.4, SY - 6), None),
                    "me": (0.6, SY - 5.0, 0, (-1.4, SY), None), "otto": (1.6, SY - 5.5, 0, (-1.4, SY), None),
                    "teacher": (-0.6, SY - 5.8, 0, (-1.4, SY), None)},
}
if HATCH: STAGE["classroom"]["me"] = (2.25, 3.85, 0, (1.7, 3.2), None)   # behind the class TV, at the open hatch
# shots with no one on set look at the set's key view (camera, aim, lens)
VIEW = {"parlour": ((-1.3, -2.4, 1.45), (0.55, 2.6, 1.0), 24), "classroom": ((3.5, -4.0, 1.65), (-0.6, 3.6, 1.45), 20),
        "mayorOffice": ((0.4, -3.0, 1.45), (0, DY + 0.6, 1.25), 22), "townSquare": ((5.0, -32.0, 1.8), (0, -4, 16), 20)}
if HATCH: VIEW["classroom"] = ((1.85, 4.25, 1.6), (1.7, 3.3, 1.55), 22)

story = json.load(open(os.path.join(PROJ, "story.json"))); labels = {x["id"]: x for x in json.load(open(os.path.join(PROJ, "board_labels.json")))}
cast = r6.load_cast(PROJ); os.makedirs(OUTDIR, exist_ok=True)
STAND_POSES = {"presentPlate", "handOver", "pointSide", "pointUp", "wave", "shrugOut", "reachForward", "peek", "tugForward", "yawnStretch", "walk"}

def actors_of(shot):
    out = []
    for ac in shot.get("actors", []):
        if ac["pos"][0] >= 100: continue                       # off screen (a voice on the TV)
        base = ac["character"].split("_")[0]; spot = STAGE[SET].get(base)
        if spot is None: continue
        clip = (ac.get("clips") or [{}])[0].get("clip"); x, y, z, look, seat = spot
        pose = clip if clip in r6.POSES else ("sit" if seat else "stand")
        if pose in STAND_POSES: seat = None
        if pose == "sit" and seat is None: pose = "stand"
        face = (ac.get("faces") or [{"v": "neutralTalk"}])[-1]["v"]
        out.append(dict(key=ac["character"], loc=(x, y, z), yaw=face_to((x, y), look), pose=pose, face=face, blue=ac.get("blue") or {}, seat=seat))
    return out

def head_pos(root):
    for o in root.children_recursive:
        if o.name.startswith("head") and o.type == "MESH": return o.matrix_world.translation.copy()
    return root.location.copy()

n = 0
for i, shot in enumerate(story["shots"], 1):
    if shot["set"] != SET or ((shot["id"] in HATCH_SHOTS) != HATCH and SET == "classroom"): continue
    made = []
    for ac in actors_of(shot):
        made.append(r6.avatar(ac["key"], cast[ac["key"]], ac["loc"], ac["yaw"], ac["pose"], ac["face"], ac["blue"], seat_h=ac["seat"]))
    bpy.context.view_layer.update()
    frame = labels.get(shot["id"], {}).get("camera", "close-up").split(",")[0].strip()
    if made and frame != "wide":
        h = head_pos(made[0]); yaw = made[0].rotation_euler.z + math.radians(22)
        fwd = (math.sin(yaw), -math.cos(yaw)); d = 1.35 if frame == "close-up" else 2.4
        aim = (h.x, h.y, h.z - (0.05 if frame == "close-up" else 0.35))
        cam = W.camera((h.x + fwd[0] * d, h.y + fwd[1] * d, h.z + 0.08), aim, lens=35 if frame == "close-up" else 30, fstop=2.8)
        key = W.light("facekey", "AREA", (h.x + fwd[0] * 0.9 - fwd[1] * 0.5, h.y + fwd[1] * 0.9 + fwd[0] * 0.5, h.z + 0.6), W.hexc("#ffd9b0"), 35, 0.8)
        key.rotation_euler = (aim[0] - key.location.x, aim[1] - key.location.y, 0); key.constraints.new("TRACK_TO").target = cam.constraints[0].target   # a soft key on the face, as in the reference
    else:
        p_, a_, l_ = VIEW[SET]; cam = W.camera(p_, a_, lens=l_, fstop=0)
    W.render(os.path.join(OUTDIR, f"{i:03d}.png"), SCALE, cam, samples=16, save_blend=False); n += 1
    for r in made:
        for o in list(r.children_recursive) + [r]: bpy.data.objects.remove(o, do_unlink=True)
    if bpy.data.objects.get("facekey"): bpy.data.objects.remove(bpy.data.objects["facekey"], do_unlink=True)
    for o in [c.target for c in cam.constraints if c.target] + [cam]: bpy.data.objects.remove(o, do_unlink=True)
print("storyboard:", SET, "hatch" if HATCH else "", n, "frames")
