"""royals storyboard frames in Blender: builds one royals set (and variant) once, takes the set's own approved camera
views, then renders every board shot staged in it with that shot's cast changes (faces, poses, people added or hidden).
  blender -b -P scripts/blender/royals_board.py -- <out dir> <scale %> <set> [variant]
Shots come from projects/royals/board_shots.py SHOTS (words, "<set>[_<variant>]_<view>", note) and STAGING {shot: stage}:
  {"ren": "grin"}                          a face for an actor the set already places
  {"ren": ("kneelReach", "crying")}        a pose and a face
  {"+mom": (x, y, z, yaw, pose, face)}     someone added for this shot (cast.json key after the +)
  {"-aldric": None}                        someone hidden
Frames are written as <out dir>/<shot number 001..>.png; the rest of the board keeps its set-view stills."""
import bpy, sys, os, math, importlib, runpy, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "world"))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..")); PROJ = os.path.join(ROOT, "projects", "royals")
a = sys.argv[sys.argv.index("--") + 1:]; OUTDIR, SCALE, SET = os.path.abspath(a[0]), int(a[1]), a[2]
VAR = a[3] if len(a) > 3 else ""
sys.path.insert(0, PROJ); import board_shots as BS
import wkit as W, r6, time

def key_of(view):   # "hut_fire_ren~low" -> ("hut", "fire", "ren")
    parts = view.split("~")[0].split("_"); s = parts[0]; v = parts[1] if len(parts) > 2 and parts[1] in ("fire", "dark", "rage", "day") else ""
    return s, v, parts[-1]
MINE = [(i + 1, (sh[0], BS.view_of(i + 1), sh[2])) for i, sh in enumerate(BS.SHOTS) if not sh[1].startswith("fight@") and key_of(sh[1])[:2] == (SET, VAR)]
if os.environ.get("BOARD_ONLY"): MINE = [m for m in MINE if m[0] in {int(x) for x in os.environ["BOARD_ONLY"].split(",")}]   # re-render just these shots
if not MINE: print("no shots for", SET, VAR); sys.exit(0)
views = sorted({key_of(sh[1])[2] for _, sh in MINE})

# build the set by running its script as __main__ with W.render swapped for a recorder: each view's camera, render
# settings and per-view state (what is hidden, light levels, the aura cards' placement) are kept for the shots
STATE = {}; _render = W.render
def record(out, scale, cam_obj, **kw):
    v = os.path.splitext(out)[0].rsplit("_", 1)[-1]
    STATE[v] = dict(cam=cam_obj, kw=kw, hide={o.name: o.hide_render for o in bpy.data.objects},
                    energy={o.name: o.data.energy for o in bpy.data.objects if o.type == "LIGHT"},
                    xf={o.name: (tuple(o.location), tuple(o.rotation_euler)) for o in bpy.data.objects if o.name.startswith("aura")})
W.render = record
if VAR: os.environ["ROYALS_VARIANT"] = VAR
sys.argv = [sys.argv[0], "--", os.path.join(OUTDIR, f"_set_{SET}.png"), str(SCALE), ",".join(views), PROJ]
T_BUILD = time.time()
if os.environ.get("BOARD_CPROFILE"):   # where the set build's time goes: top functions by total time, into the log
    import cProfile, pstats; _pr = cProfile.Profile(); _pr.enable()
runpy.run_path(os.path.join(HERE, "world", f"royals_{SET}.py"), run_name="__main__"); print(f"TIME set build {time.time() - T_BUILD:.1f} s", flush=True)
if os.environ.get("BOARD_CPROFILE"): _pr.disable(); pstats.Stats(_pr).sort_stats("tottime").print_stats(20)
W.render = _render
CAST = r6.load_cast(PROJ)

def roots(key):
    return [o for o in bpy.data.objects if o.parent is None and o.type == "EMPTY" and o.name.split(".")[0] == key]
def tree(o): return [o] + list(o.children_recursive)

from mathutils import Vector, Matrix
def blank(path):
    """a frame with almost no detail (solid white, black, wall): mean neighbour difference under 0.007 on a 1/4-size
    gray copy. Measured on the 2026-12-10 sheet: blank shots 0.0016-0.0060, the darkest real night shot 0.0079"""
    import numpy as np
    im = bpy.data.images.load(path); w, h = im.size; a = np.array(im.pixels[:]).reshape(h, w, 4)[::4, ::4, :3].mean(2); bpy.data.images.remove(im)
    return np.abs(np.diff(a, axis=0)).mean() + np.abs(np.diff(a, axis=1)).mean() < 0.007

def angle(cam, how):
    """a new camera from a set view: the same aim (and focus), moved: push = closer on the same line, low = down near the
    aim's height looking up, high = up looking down, left/right = swung 28 deg round the aim"""
    if not how: return cam
    aim = cam.constraints[0].target; A = aim.location.copy(); L0 = cam.location - A
    def offset(h):
        L = L0.copy()
        if h == "push": return L * 0.42                                                 # much closer (0.6 barely read)
        if h == "low": return Vector((L.x * 0.7, L.y * 0.7, -min(1.4, 0.35 * L.length + 0.5)))   # near the floor, looking up
        if h == "high": return Vector((L.x * 0.7, L.y * 0.7, L.z + max(2.0, L.length * 0.8)))    # well above, looking down
        return Matrix.Rotation(math.radians(50 if h == "left" else -50), 3, "Z") @ L    # 50 deg round (28 read as the same shot)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); scn = bpy.context.scene   # the shot's own cast is staged now
    def clear(L):
        """how far from the aim the camera can sit on this line before a rendered surface is in the way (the moved
        cameras landed inside walls, pots, floors and heads: blank black/white/wood shots, zaiyh 2026-12-10)"""
        d = L.normalized(); o = A + d * 0.5; left = L.length - 0.5   # start 0.5 out: the aim often sits inside a head
        while left > 0:
            hit, loc, _, _, ob, _ = scn.ray_cast(dg, o, d, distance=left)
            if not hit: return L.length
            if ob is not None and (ob.hide_render or (ob.parent and ob.parent.hide_render)): left -= (loc - o).length + 0.01; o = loc + d * 0.01; continue
            return (loc - A).length - 0.3
        return L.length
    def seen(L):
        """the camera's own line back to the aim is open (no shoulder, flame or crystal pressed against the lens)"""
        d = -L.normalized(); o = A + L; left = L.length - 0.6
        while left > 0:
            hit, loc, _, _, ob, _ = scn.ray_cast(dg, o, d, distance=left)
            if not hit: return True
            if ob is not None and ob.hide_render: left -= (loc - o).length + 0.01; o = loc + d * 0.01; continue
            return False
        return True
    near = min(1.4, 0.8 * L0.length)   # closer than this to the aim read as a blur of a body or a face (shots 41, 83, 90, 91)
    best = None
    for h in (how,) + tuple(a for a in ("push", "low", "left", "high", "right") if a != how):
        L = offset(h); r = clear(L)
        if r >= near and not seen(L.normalized() * min(r, L.length)): r = 0.0
        if r >= min(L.length, max(1.2, 0.6 * L.length)): best = L.normalized() * min(r, L.length); break   # clear enough
        if best is None or r > best.length: best = L.normalized() * max(r, 0.3)
    if best.length < max(1.0, near): return cam                                         # nowhere clear: keep the set's own view
    c = cam.copy(); c.data = cam.data.copy(); bpy.context.scene.collection.objects.link(c); c.location = A + best
    if how == "push": c.data.lens = cam.data.lens * 1.35
    return c

# ------------------------------------------------------------------ video mode (env BOARD_VIDEO=<frames dir>)
# Each shot becomes moving footage that ENDS on its approved board framing: the camera starts a little off it and
# eases in (push-in, pull-back or a slow arc, rotating through the shots so cuts never repeat a move). Frames are
# written as <frames dir>/<global frame 0000>.jpg on the narration's clock (shot n starts on its first word's frame),
# never overwritten (a stopped run resumes; BOARD_VIDEO_OVERWRITE=1 re-renders). BOARD_VIDEO_STILLS=1 renders only
# the first, middle and last frame of each shot (the motion check). The duel shots come from the fight render.
VIDEO = os.environ.get("BOARD_VIDEO", ""); FPS = 30
if VIDEO: VIDEO = os.path.abspath(VIDEO)   # Blender resolved a relative path to C:\ (the frames left the vault)
if VIDEO:
    import wave
    _w = wave.open(os.path.join(ROOT, "public", "audio", "royals.wav")); TOTAL = round(_w.getnframes() / _w.getframerate() * FPS)
    _T = BS.timings(); START = [0] + [round(t * FPS) for t, _ in _T[1:]]
    SPAN = {i + 1: (START[i], START[i + 1] if i + 1 < len(START) else TOTAL) for i in range(len(START))}
    WORDF = [(round(w["t"] * FPS), round(w["end"] * FPS) + 1) for w in json.load(open(os.path.join(PROJ, "words.json")))["words"]]

def live_faces(n):
    """every shown face decal with its blink (<face>__blink.png) and open-mouth (<face>__open.png) pictures, a phase from
    its owner's name, and whether its owner speaks this shot: a line with a quote is the first person STAGING names;
    every other line is Ren's narration, so Ren talks whenever he is in the shot (zaiyh 2026-12-11: faces must talk)"""
    words = BS.SHOTS[n - 1][0]; quoted = any(q in words for q in "\"“")
    speaker = next((k.lstrip("+") for k in BS.STAGING.get(n, {}) if not k.startswith("-")), "") if quoted else ""   # narration is Ren's inner voice: no mouth moves (zaiyh 2026-12-11)
    out, seen = [], set()
    for o in bpy.data.objects:
        if o.type != "MESH" or o.hide_render or not o.material_slots: continue
        root = o
        while root.parent: root = root.parent
        if root.hide_render: continue
        for s in o.material_slots:
            if not s.material or not s.material.use_nodes: continue
            for nd in s.material.node_tree.nodes:
                if nd.type != "TEX_IMAGE" or not nd.image or "faces" not in nd.image.filepath.replace("\\", "/") or nd in seen: continue
                seen.add(nd); fp = bpy.path.abspath(nd.image.filepath); stem = os.path.splitext(fp)[0]
                var = [bpy.data.images.load(stem + sfx, check_existing=True) if os.path.exists(stem + sfx) else None for sfx in ("__blink.png", "__open.png")]
                ph = sum(map(ord, root.name)) * 7 % 97
                out.append((nd, nd.image, var[0], var[1], ph, root.name.split(".")[0] == speaker))
    return out

# ------------------------------------------------------------------ the Old Souls camera (zaiyh 2026-12-11; lab/camera-old-souls.md,
# lab/reports/royals-vs-old-souls-camera.md). Each shot frames whoever matters close or waist-up, from a high or low 3/4
# (never flat-on, the face off centre in the upper part of the frame), and travels: a push of 25-45 % that drifts sideways
# and tilts down onto the face, fast then still drifting; pulls on sad beats, Dutch on tense ones, an orbit now and then,
# a high wide glide where a new place opens, and a second angle (waist-up, then close) on a long sentence.
from mathutils import Quaternion
LENS = 32
FRAME_H = {"close": 5.0, "mcu": 7.0, "medium": 10.5}                     # frame height in head heights
ELEV = {"tense": -9, "fear": 16, "sad": 22, "cold": -10, "mock": -12, "proud": -14, "shock": 8, "awe": -16, "happy": 10, "calm": 12}
CAM_FIX = {107: "mcu", 47: "set", 48: "set", 49: "mcu", 50: "set", 51: "medium", 52: "set", 58: "set", 72: "set", 91: "set", 92: "set", 93: "set", 95: "set"}   # the rage inserts (eye, scream, ring) keep their designed framing (ring test 2026-12-11); 91 on its own high view so it does not repeat 83 (waist-up put the fence in front of him); kitchen 47-52 on their own views (the counter forced every close-up into the same picture, Ren left out); shot: "set" (keep the set view, still moving) or a size, after the storyboard review

def heads():
    """every shown avatar root -> (chin, crown) of its head mesh"""
    bpy.context.view_layer.update(); out = {}
    for r in [o for o in bpy.data.objects if o.parent is None and o.type == "EMPTY" and "spec" in o.keys() and not o.hide_render]:
        for o in r.children_recursive:
            if o.type == "MESH" and o.name.startswith("head") and not o.hide_render:
                pts = [o.matrix_world @ Vector(c) for c in o.bound_box]; c = sum(pts, Vector()) / 8
                out[r] = (Vector((c.x, c.y, min(p.z for p in pts))), Vector((c.x, c.y, max(p.z for p in pts)))); break
    return out

def free(a, b, own=()):
    """how far from a toward b is open: hidden things and `own` (the subject's own meshes) are seen through"""
    dg = bpy.context.evaluated_depsgraph_get(); scn = bpy.context.scene; d = b - a; L = d.length
    if L < 1e-4: return 0.0
    d.normalize(); o = a.copy(); left = L
    while left > 0:
        hit, loc, _, _, ob, _ = scn.ray_cast(dg, o, d, distance=left)
        if not hit: return L
        if ob is not None and (ob.hide_render or ob in own or (ob.parent and ob.parent.hide_render)):
            left -= (loc - o).length + 0.01; o = loc + d * 0.01; continue
        return (loc - a).length
    return L

def look(p, aim, roll=0.0):
    return (aim - p).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), math.radians(roll))

def ease(t): t = min(1.0, max(0.0, t)); return 0.3 * t + 0.7 * (1 - (1 - t) ** 3)   # fast, then still drifting (never parks)

def subject(n, H, A):
    for k in BS.STAGING.get(n, {}):
        if k.startswith("-"): continue
        for r in H:
            if r.name.split(".")[0] == k.lstrip("+"): return r
    near = [r for r in H if ((H[r][0] + H[r][1]) / 2 - A).length < 1.6]   # the set view was aimed at a person
    return min(near, key=lambda r: ((H[r][0] + H[r][1]) / 2 - A).length) if near else None

def opener(n): return n == 1 or BS.view_of(n).split("_")[0] != BS.view_of(n - 1).split("_")[0]

def move_of(n, s, kind):
    """the move for a part of a shot: k = how much farther the start is, lat/up = sideways and upward start offset (of the
    distance), roll = Dutch (start, end) degrees, arc = degrees round the subject"""
    mood = BS.MOOD.get(n, "calm")
    if kind == "establish": return dict(k=0.9, lat=0.25 * s, up=0.45, roll=(0, 0), arc=0)
    if mood == "sad" or n % 8 == 3: return dict(k=-0.28, lat=0.08 * s, up=0.0, roll=(0, 0), arc=0)       # pull back
    if mood in ("shock", "fear"): return dict(k=0.6, lat=0.1 * s, up=0.12, roll=(9 * s, 3 * s), arc=0)
    if mood in ("tense", "mock", "cold"): return dict(k=0.45, lat=0.14 * s, up=0.12, roll=(6 * s, 2 * s), arc=0)
    if n % 5 == 0: return dict(k=0.2, lat=0.0, up=0.08, roll=(0, 0), arc=34 * s)                          # an orbit
    return dict(k=0.42, lat=0.14 * s, up=0.14, roll=(0, 0), arc=0)

def part_cam(n, base_cam, size, side, H, subj, kind):
    """(end position, aim, move) for one part of a shot, clear of walls along the whole path, or None"""
    mv = move_of(n, side, kind)
    if subj is None or size == "set":   # a place or a thing: the set view itself, moving
        A = base_cam.constraints[0].target.location.copy() if base_cam.constraints else base_cam.location + base_cam.matrix_world.to_quaternion() @ Vector((0, 0, -5))
        return base_cam.location.copy(), A, mv, set()
    chin, crown = H[subj]; hh = max(0.05, crown.z - chin.z); hc = (chin + crown) / 2; own = set(tree(subj))
    span = FRAME_H[size] * hh; d = span / (2 * math.tan(math.atan(18 / LENS)))
    yw = subj.matrix_world.to_euler().z; base = Vector((math.sin(yw), -math.cos(yw), 0))   # the side his face is on (an R6 faces -y at yaw 0), never the back of his head
    e = math.radians(ELEV.get(BS.MOOD.get(n, "calm"), 10))
    for yaw in (28 * side, -28 * side, 45 * side, -45 * side, 12 * side, 0):
        h = Matrix.Rotation(math.radians(yaw), 3, "Z") @ base; v = Vector((h.x * math.cos(e), h.y * math.cos(e), math.sin(e)))
        reach = free(hc + v * 0.3, hc + v * d * (1.0 + max(0.0, mv["k"]) + 0.25), own) + 0.3
        if reach < d * 1.08: continue                       # no room even for the end framing on this side
        m = dict(mv); m["k"] = min(mv["k"], reach / d - 1.08) if mv["k"] > 0 else mv["k"]
        right = v.cross(Vector((0, 0, 1))).normalized()
        aim = hc - Vector((0, 0, 0.2 * span)) - right * (0.09 * span * side)   # face high (captions at 71 %) and off centre
        return hc + v * d, aim, m, own
    return None

def path(E, A, m, n_frames, own):
    """per-frame (position, rotation): starts k farther, sideways and higher, and eases onto the framing; shortened if
    the start would sit behind something"""
    D = E - A; L = D.length; right = D.cross(Vector((0, 0, 1))).normalized() if L > 1e-4 else Vector((1, 0, 0))
    for shrink in (1.0, 0.6, 0.3, 0.0):
        k, lat, up = m["k"] * shrink, m["lat"] * shrink, m["up"] * shrink
        S = A + D * (1 + k) + right * lat * L + Vector((0, 0, up * L))
        if m["arc"]: S = A + Matrix.Rotation(math.radians(m["arc"] * shrink), 3, "Z") @ (S - A)
        if free(A + (S - A).normalized() * 0.35, S, own) >= (S - A).length - 0.35 - 0.05 and (k == 0 or free(E, S, own) >= (S - E).length - 0.05): break   # the travel itself must be clear too (shot 53 flew through a tower)
    ph = [((hash((round(E.x, 2), i)) % 628) / 100) for i in range(4)]
    out = []
    for i in range(n_frames):
        t = i / max(1, n_frames - 1); u = ease(t)
        if m["arc"]: p = A + Matrix.Rotation(math.radians(m["arc"] * shrink * (1 - u)), 3, "Z") @ (D * (1 + k * (1 - u)) + Vector((0, 0, up * L * (1 - u))))
        else: p = A + D * (1 + k * (1 - u)) + right * lat * L * (1 - u) + Vector((0, 0, up * L * (1 - u)))
        roll = m["roll"][0] + (m["roll"][1] - m["roll"][0]) * u
        yaw = 0.2 * (math.sin(i * 0.21 + ph[0]) + 0.5 * math.sin(i * 0.53 + ph[1])); pit = 0.2 * (math.sin(i * 0.17 + ph[2]) + 0.5 * math.sin(i * 0.47 + ph[3]))
        out.append((p, look(p, A, roll) @ Quaternion((0, 1, 0), math.radians(yaw)) @ Quaternion((1, 0, 0), math.radians(pit))))
    return out

def plan_shot(n, cam, f0, f1):
    """a list of (first frame, per-frame placements) parts for shot n: one or two angles"""
    H = heads(); A0 = cam.constraints[0].target.location.copy() if cam.constraints else cam.location
    subj = subject(n, H, A0); side = 1 if (n // 2) % 2 else -1; fix = CAM_FIX.get(n) or ("set" if "_two" in BS.view_of(n) else None)   # n and n+2 swap sides (15 and 17 were the same close-up of Aldric)
    seq = ("mcu", "close", "medium", "close", "mcu", "close")
    size = fix or ("close" if BS.MOOD.get(n) in ("shock", "fear") else seq[n % len(seq)])
    parts = []
    if opener(n) and f1 - f0 >= 45 and fix is None:   # a new place opens: a high glide onto the set's own view, then onto the person
        cut = f0 + (f1 - f0) * 2 // 5 if subj is not None and n != 1 else f1   # shot 1: one glide; its cut to a near-same angle read as a quick clip (zaiyh 2026-12-11)
        parts.append((f0, cut, part_cam(n, cam, "set", side, H, None, "establish")))
        if cut < f1: parts.append((cut, f1, part_cam(n, cam, "mcu", -side, H, subj, "move")))
    elif subj is not None and f1 - f0 >= 72 and fix is None:   # a long sentence: waist-up, then close on a word
        ws = [round(w["t"] * FPS) for w in json.load(open(os.path.join(PROJ, "words.json")))["words"]]
        mid = (f0 + f1) // 2; cut = min((w for w in ws if f0 + 24 < w < f1 - 24), key=lambda w: abs(w - mid), default=mid)
        parts += [(f0, cut, part_cam(n, cam, "medium", side, H, subj, "move")), (cut, f1, part_cam(n, cam, "close", -side, H, subj, "move"))]
    else: parts.append((f0, f1, part_cam(n, cam, size, side, H, subj, "move")))
    out = []
    for a, b, pc in parts:
        if pc is None and subj is not None:   # blocked: a tighter framing of the face (either side) before falling back to the set view (shot 44 showed her back)
            pc = part_cam(n, cam, "close", side, H, subj, "move") or part_cam(n, cam, "close", -side, H, subj, "move")
        if pc is None: pc = part_cam(n, cam, "set", side, H, None, "move")   # nowhere clear near the person: the set view
        E, A, m, own = pc; out.append((a, path(E, A, m, b - a, own), LENS if own else cam.data.lens))
        print(f"CAM shot {n:03d} frames {a}-{b}: {'subject ' + subj.name if subj and own else 'set view'} k={m['k']:.2f} arc={m['arc']} roll={m['roll']}", flush=True)
    return out, subj

# ------------------------------------------------------------------ bodies move (zaiyh 2026-12-11: "not a single character is walking")
# walkers cross the ground with a stride and bob, the staged gesture lands on the shot's second word, the speaker nods and
# beats a hand on the words, everyone else breathes, shifts weight and glances round; sitters turn their heads.
import random
STILL_POSES = ("stand", "walk", "walkCarry", "sit", "sitTalk", "sitEat", "sitFloor")
def pivots(root):
    out = {}
    for o in root.children_recursive:
        if o.type == "EMPTY":
            for k in ("hipR", "hipL", "armR", "armL", "headpivot", "body"):
                if o.name == k or o.name.startswith(k + "."): out.setdefault(k, o)
    return out

def pose_rot(pose):
    pz = r6.POSES.get(pose, {}); rad = math.radians
    hp = pz.get("hips", (0, 0)); out = {"hipR": (rad(hp[0]), 0, 0), "hipL": (rad(hp[1]), 0, 0), "body": (rad(-pz.get("lean", 0)), 0, 0)}
    for s in ("R", "L"):
        rx, ry = pz.get(s, (0, 0)); out["arm" + s] = (rad(rx), rad(ry), 0)
    hx, hy, hz = pz.get("head", (0, 0, 0)); out["headpivot"] = (rad(hx), rad(hy), rad(hz)); return out

def animate_people(n, f0, f1, speaker, staged_pose):
    """keys every shown person's pivots (and a walker's root) for frames f0..f1-1; returns ({root: velocity per frame},
    everything keyed, to clear after the shot)"""
    rng = random.Random(n); walkers, keyed = {}, []; N = f1 - f0; rad = math.radians
    ws = [a for a, b in WORDF if f0 <= a < f1]; gest_f = ws[1] if len(ws) > 1 else f0 + 8
    for r in [o for o in bpy.data.objects if o.parent is None and o.type == "EMPTY" and "spec" in o.keys() and not o.hide_render]:
        key = r.name.split(".")[0]; pose = r.get("pose", "stand"); sit = r.get("seat_h", -1.0) >= 0 or pose.startswith("sit")
        pv = pivots(r)
        if not pv: continue
        base = {k: tuple(o.rotation_euler) for k, o in pv.items()}; ph = rng.uniform(0, 6.3); keyed += [(o, o.location.copy(), o.rotation_euler.copy()) for o in pv.values()]
        glances = [(g, rad(rng.uniform(-25, 25))) for g in sorted(rng.sample(range(0, max(1, N)), min(2, N)))]
        def head_yaw(lf):
            yaw, last = 0.0, 0.0
            for g, tgt in glances:
                if lf >= g: u = min(1.0, (lf - g) / 6); u = u * u * (3 - 2 * u); yaw = last + (tgt - last) * u; last = tgt
            return yaw
        talk = key == speaker
        sp = staged_pose.get(key)                         # the gesture STAGING gives this shot: rest -> pose on the 2nd word
        gesture = sp and sp not in STILL_POSES and not sit and not sp.startswith(("kneel", "lie"))
        rest = pose_rot("stand") if gesture else None
        carry = pose == "walkCarry"   # walking with something held out in both hands (shot 73: the cake): the arms stay put
        if pose in ("walk", "walkCarry"):   # swing from a straight stand: the "walk" pose is a frozen mid-step, and swinging on top of it limped
            for k in ("hipR", "hipL") + (() if carry else ("armR", "armL")):
                if k in base: base[k] = (0.0, 0.0, 0.0)
            yaw = r.rotation_euler.z; fwd = Vector((math.sin(yaw), -math.cos(yaw), 0)); start = r.location.copy()
            # a natural walk (as fight_test.walk_cycle): the speed comes from the stride, so the planted foot never slides
            amp = rad(20 if key in ("ren", "lina", "mom", "aldric") else rng.uniform(17, 23)); step = 15 if key == "ren" else rng.uniform(13, 16)
            speed = 2 * 2 * r6.U * math.sin(amp) / step; walkers[r] = fwd * speed; keyed.append((r, r.location.copy(), r.rotation_euler.copy()))
        for lf in range(N):
            f = f0 + lf; d = {k: [0.0, 0.0, 0.0] for k in pv}
            sway = math.sin(lf / 45 * 2 * math.pi + ph); breath = math.sin(lf / 38 * 2 * math.pi + ph)
            if pose in ("walk", "walkCarry"):
                ph_ = math.pi * lf / step + ph; s = math.sin(ph_); a = amp * s
                # the body dips as the legs spread (feet stay on the ground), plus a small lift as each foot passes under
                r.location = start + walkers[r] * lf + Vector((0, 0, -2 * r6.U * (1 - math.cos(a)) + 0.008 * abs(math.cos(ph_)))); r.keyframe_insert("location", frame=f)
                if "hipR" in d: d["hipR"][0] += a
                if "hipL" in d: d["hipL"][0] -= a
                if "armR" in d and not carry: d["armR"][0] += -0.6 * a - rad(4)   # arms opposite the legs, smaller, hanging a touch forward
                if "armL" in d and not carry: d["armL"][0] += 0.5 * a - rad(4)
                if "body" in d: d["body"][0] += rad(3); d["body"][2] += 0.12 * a   # upright with a slight lean, the chest turning against the hips
                if "headpivot" in d: d["headpivot"][2] -= 0.1 * a                    # the head stays looking ahead
            elif sit:
                if "body" in d: d["body"][0] += rad(1.2) * breath
                if "headpivot" in d: d["headpivot"][2] += head_yaw(lf); d["headpivot"][0] += rad(2) * sway
            else:
                if "body" in d: d["body"][1] += rad(1.6) * sway; d["body"][0] += rad(0.8) * breath
                for k, m in (("armR", 1), ("armL", -1)):
                    if k in d: d[k][0] += rad(3) * sway * m
                if "headpivot" in d: d["headpivot"][2] += head_yaw(lf) * (0.4 if talk else 1.0)
            if talk:   # nods and hand beats on the words
                for a in ws:
                    if 0 <= f - a < 8:
                        u = math.sin((f - a) / 8 * math.pi)
                        if "headpivot" in d: d["headpivot"][0] += rad(3.5) * u
                        if pose != "walk" and not gesture and (ws.index(a) % 3 == 0) and "armR" in d: d["armR"][0] += rad(-14) * u
            for k, o in pv.items():
                b = base[k]
                if gesture and k in rest:   # hold the rest pose, then reach the staged one in 3 frames
                    u = min(1.0, max(0.0, (f - gest_f) / 3)); u = u * u * (3 - 2 * u)
                    b = tuple(rest[k][i] + (base[k][i] - rest[k][i]) * u for i in range(3))
                o.rotation_euler = tuple(b[i] + d[k][i] for i in range(3)); o.keyframe_insert("rotation_euler", frame=f)
    return walkers, keyed

def cull(c, frames, place, big=8.0, margin=1.35):
    """hide the small things no sample of this shot's camera can see (speed: the sets hold ~45k objects, ~40M tris and
    each frame paid for all of them). Big things (walls, houses, over `big` m across) stay so their shadows stay."""
    import numpy as np
    bpy.context.view_layer.update()   # positions must include the drawings just shown, or they measure as shrunk to nothing
    scn = bpy.context.scene; obs = [o for o in scn.objects if o.type == "MESH" and not o.hide_render and not o.get("nocull")]   # nocull: things that move into view (smoke)
    if not obs: return []
    box = np.array([[tuple(o.matrix_world @ Vector(b)) for b in o.bound_box] for o in obs], np.float32)   # (N, 8, 3)
    diag = np.linalg.norm(box.max(1) - box.min(1), axis=1); seen = diag > big
    for f in frames:
        place(f); bpy.context.view_layer.update()
        M = np.array(c.matrix_world.inverted(), np.float32); p = box @ M[:3, :3].T + M[:3, 3]; z = -p[..., 2]   # depth in front
        fr = c.data.view_frame(scene=scn); d = -fr[0].z; xh = max(abs(v.x) for v in fr) / d; yh = max(abs(v.y) for v in fr) / d
        zz = np.maximum(z, 1e-3); u = p[..., 0] / zz / xh; v = p[..., 1] / zz / yh
        front = (z > 0.05).any(1); straddle = front & (z <= 0.05).any(1)                              # a box around the lens: keep
        inside = (u.max(1) > -margin) & (u.min(1) < margin) & (v.max(1) > -margin) & (v.min(1) < margin)
        seen |= straddle | (front & inside)
    hid = [o for o, s in zip(obs, seen) if not s]
    for o in hid: o.hide_render = True
    print(f"CULL {len(hid)} of {len(obs)} meshes hidden", flush=True)
    return hid

def video_shot(n, cam, kw):
    f0, f1 = SPAN[n]; scn = bpy.context.scene
    c = cam.copy(); c.data = cam.data.copy(); scn.collection.objects.link(c)
    words = BS.SHOTS[n - 1][0]; stg = BS.STAGING.get(n, {})
    speaker = next((k.lstrip("+") for k in stg if not k.startswith("-")), "") if any(q in words for q in "\"“") else ""
    staged = {k.lstrip("+"): (v[4] if k.startswith("+") else v[0]) for k, v in stg.items() if isinstance(v, tuple) and not k.startswith("-")}
    walkers, keyed = animate_people(n, f0, f1, speaker, staged)
    held = []   # what a carrying walker holds (the cake) rides on him: parented for the shot, put back after
    scn.frame_set(f0)   # the walker at his first step, not where the keying loop left him
    for r in [r for r in walkers if r.get("pose") == "walkCarry"]:
        for o in [o for o in bpy.data.objects if o.name.split(".")[0] == "cake" and o.parent is None and not o.hide_render]:
            mw = o.matrix_world.copy(); held.append((o, mw)); o.parent = r; o.matrix_world = mw
            for m in [o] + list(o.children_recursive): m["nocull"] = 1
    scn.frame_set(f0)
    parts, subj = plan_shot(n, cam, f0, f1)
    follow = walkers.get(subj, Vector()) if subj is not None else Vector()   # the camera travels with a walking subject
    c.constraints.clear(); c.rotation_mode = "QUATERNION"
    if subj is not None and CAM_FIX.get(n) != "set":   # focus rides on the subject's head, not the set view's old aim point (shot 37 started blurred)
        c.data.dof.focus_object = next((o for o in subj.children_recursive if o.type == "MESH" and o.name.startswith("head")), c.data.dof.focus_object)
    def place(f):
        a, pl, lens = max((p for p in parts if p[0] <= f), key=lambda p: p[0], default=parts[0])
        p, q = pl[min(len(pl) - 1, max(0, f - a))]; c.location = p + follow * (f - f0); c.rotation_quaternion = q; c.data.lens = lens
    W.setup(SCALE, c, kw.get("res", (1080, 1920)), kw["samples"], kw.get("exposure", 0.0)); r = scn.render
    r.image_settings.file_format = "JPEG"; r.image_settings.quality = 92; os.makedirs(VIDEO, exist_ok=True)
    ends = sorted({x for i, (a, *_) in enumerate(parts) for x in (a, (parts[i + 1][0] if i + 1 < len(parts) else f1) - 1)})
    frames = ends if os.environ.get("BOARD_VIDEO_STILLS") else range(f0, f1)   # stills: each angle's first and last frame
    over = os.environ.get("BOARD_VIDEO_OVERWRITE") == "1"
    live = live_faces(n)
    RRm = sys.modules.get("royals_rage")   # the rage set's fire and lightning move: drawings on 2s, spins, pulses, the blast
    for e in [e for sets in (RRm.VARS if RRm else []) for e in sets]: e.scale = (1, 1, 1)   # cull must see every drawing, or the hidden ones stay hidden
    hid = [] if os.environ.get("BOARD_NOCULL") else cull(c, sorted({f0 + (f1 - 1 - f0) * k // 6 for k in range(7)} | set(ends)), place)
    if RRm and RRm.VARS: RRm.begin(f0, f1, grow="went white" in words)
    def faces(f):   # blinks on each person's own rhythm; the speaker's mouth opens and shuts on the syllables of each word
        if RRm and RRm.CARDS: place(f); RRm.face_aura(tuple(c.location))   # flame cards face the moving camera every frame
        if RRm and (RRm.VARS or RRm.DRIFT):   # DRIFT alone: a set whose only motion is smoke (streets)
            RRm.show(f); w = next((v for r, v in walkers.items() if r.name.split(".")[0] == "ren"), None)
            RRm.follow(w * (f - f0) if w is not None else (0, 0, 0))
        on = any(a <= f < b and (f - a) // 3 % 2 == 0 for a, b in WORDF)
        for node, base, blink, mouth, ph, talk in live:
            b = blink and (f + ph) % (90 + ph % 50) < 4
            node.image = blink if b else (mouth if talk and mouth and on else base)
    if os.environ.get("BOARD_VIDEO_STILLS"):
        for f in frames:
            out = os.path.join(VIDEO, f"{f:04d}.jpg")
            if os.path.exists(out) and not over: continue
            faces(f); scn.frame_set(f); place(f); r.filepath = out; bpy.ops.render.render(write_still=True)
    else:   # one animation render per shot: Blender loads the scene once, not once a frame (5.3 s a frame was mostly that)
        todo = [f for f in frames if over or not os.path.exists(os.path.join(VIDEO, f"{f:04d}.jpg"))]
        if todo:
            for f in range(f0, f1):
                place(f); c.keyframe_insert("location", frame=f); c.keyframe_insert("rotation_quaternion", frame=f); c.data.keyframe_insert("lens", frame=f)
            def on_frame(scn_, *_): faces(scn_.frame_current)
            bpy.app.handlers.frame_change_pre.append(on_frame)
            scn.frame_start, scn.frame_end = todo[0], f1 - 1; r.use_overwrite = over; r.filepath = os.path.join(VIDEO, "####")
            t0 = time.time(); bpy.ops.render.render(animation=True)
            print(f"TIME shot {n:03d}: {(time.time() - t0) / max(1, f1 - todo[0]):.2f} s a frame", flush=True)
            bpy.app.handlers.frame_change_pre.remove(on_frame)
    for node, base, *_ in live: node.image = base
    for o in hid: o.hide_render = False
    for o, loc, rot in keyed: o.animation_data_clear(); o.location, o.rotation_euler = loc, rot   # the next shot starts from the staging
    for o, mw in held: o.parent = None; o.matrix_world = mw
    if RRm and RRm.VARS: RRm.end()
    bpy.data.objects.remove(c, do_unlink=True)

os.makedirs(OUTDIR, exist_ok=True)
for n, (words, view, note) in MINE:
    t_stage = time.time()
    st = STATE.get(key_of(view)[2])
    if st is None: print("no view", view); continue
    OBJ = {o.name: o for o in bpy.data.objects}   # one pass: objects.get(name) scanned all ~17k objects per call
    for name, h in st["hide"].items():
        o = OBJ.get(name)
        if o and o.hide_render != h: o.hide_render = h
    for name, e in st["energy"].items():
        o = OBJ.get(name)
        if o and o.data.energy != e: o.data.energy = e
    for name, (l, r) in st["xf"].items():
        o = OBJ.get(name)
        if o: o.location, o.rotation_euler = l, r
    made, hidden = [], []
    for k, v in BS.STAGING.get(n, {}).items():
        if k.startswith("-"):
            for r in roots(k[1:]):
                for o in tree(r): hidden.append((o, o.hide_render)); o.hide_render = True
            continue
        if k.startswith("+"):
            x, y, z, yaw, pose, face = v; made.append(r6.avatar(k[1:], CAST[k[1:]], loc=(x, y, z), yaw=yaw, pose=pose, face=face)); continue
        pose, face = (v if isinstance(v, tuple) else (None, v))
        for r in roots(k)[:1]:
            loc = tuple(r.get("base", r.location)); yaw = r.get("yaw", math.degrees(r.rotation_euler.z))
            pose = pose or r.get("pose", "stand"); sh = r.get("seat_h", -1.0)
            if sh >= 0 and pose not in ("sit", "sitTalk", "sitEat", "sitFloor"):   # a gesture in a chair: its arms and head, still sitting
                nm = pose + "_sit"
                if nm not in r6.POSES: g = r6.POSES[pose]; r6.POSES[nm] = dict(r6.POSES["sit"], **{q: g[q] for q in ("R", "L", "head") if q in g})
                pose = nm
            for o in tree(r): hidden.append((o, o.hide_render)); o.hide_render = True
            made.append(r6.avatar(k, CAST[k], loc=loc, yaw=yaw, pose=pose, face=face, seat_h=None if sh < 0 else sh))
    # everyone reacts (zaiyh: "bland facial expressions"): extras take the shot's mood, each a different face from their
    # neighbour; Aldric and the headmaster their rest face. Whoever STAGING names keeps that.
    mood = BS.MOOD.get(n, "calm"); pool = BS.MOODS[mood]; staged = {k.lstrip("+-") for k in BS.STAGING.get(n, {})}
    j = 0
    for r in [o for o in bpy.data.objects if o.parent is None and o.type == "EMPTY" and "spec" in o.keys() and not o.hide_render and o not in made]:
        k = r.name.split(".")[0]
        if k in staged: continue
        if k in BS.REST: face = BS.REST[k].get(mood, BS.REST[k]["_"]); spec = CAST[k]
        elif k.startswith("x") and "_" in k: face = pool[(j + n) % len(pool)]; j += 1; spec = json.loads(r["spec"])
        else: continue
        pose, sh = r.get("pose", "stand"), r.get("seat_h", -1.0)
        if sh >= 0 and pose not in ("sit", "sitTalk", "sitEat", "sitFloor"):
            nm = pose + "_sit"
            if nm not in r6.POSES: g = r6.POSES[pose]; r6.POSES[nm] = dict(r6.POSES["sit"], **{q: g[q] for q in ("R", "L", "head") if q in g})
            pose = nm
        for o in tree(r): hidden.append((o, o.hide_render)); o.hide_render = True
        made.append(r6.avatar(k, spec, loc=tuple(r.get("base", r.location)), yaw=r.get("yaw", math.degrees(r.rotation_euler.z)), pose=pose, face=face, seat_h=None if sh < 0 else sh))
    ppl = [o for o in bpy.data.objects if o.parent is None and o.type == "EMPTY" and "spec" in o.keys() and not o.hide_render]
    for i, a in enumerate(ppl):   # people standing inside each other (zaiyh, shot 5): flag every pair closer than 0.9 m
        if os.environ.get("BOARD_DUMP"): print(f"DUMP {n} {a.name} {tuple(round(v, 2) for v in a.location)}", flush=True)
        for b in ppl[i + 1:]:
            if (a.location - b.location).length < 0.9: print(f"OVERLAP shot {n:03d}: {a.name} and {b.name} {(a.location - b.location).length:.2f} m apart", flush=True)
    kw = dict(st["kw"]); kw["samples"] = min(kw.get("samples", 32), 24); kw["save_blend"] = False
    cam = angle(st["cam"], view.split("~")[1] if "~" in view else "")
    if os.environ.get("BOARD_PROFILE"):   # where a shot's time goes: cold render, same again (warm), 1 sample, tiny size
        P = os.environ["BOARD_PROFILE"]; os.makedirs(P, exist_ok=True)
        ob = [o for o in bpy.context.scene.objects if not o.hide_render]
        print("PROFILE objects shown", len(ob), "of", len(bpy.context.scene.objects), "| materials", len(bpy.data.materials), "| images", len(bpy.data.images), "| tris", sum(len(o.data.polygons) for o in ob if o.type == "MESH"), flush=True)
        for tag, kk, sc in (("cold", kw, SCALE), ("warm", kw, SCALE), ("1sample", dict(kw, samples=1), SCALE), ("tiny", dict(kw, samples=1), 10)):
            t0 = time.time(); _render(os.path.join(P, f"{n:03d}_{tag}.png"), sc, cam, **kk); print(f"PROFILE {tag}: {time.time() - t0:.1f} s", flush=True)
        sys.exit(0)
    if VIDEO:
        t0 = time.time(); video_shot(n, cam, kw); print(f"TIME shot {n:03d}: video {time.time() - t0:.1f} s", flush=True)
        if cam is not st["cam"]: bpy.data.objects.remove(cam, do_unlink=True)
        for m in made:
            for o in tree(m): bpy.data.objects.remove(o, do_unlink=True)
        for o, h in hidden: o.hide_render = h
        continue
    t0 = time.time(); print(f"TIME shot {n:03d}: staging {t0 - t_stage:.1f} s", flush=True); _render(os.path.join(OUTDIR, f"{n:03d}.png"), SCALE, cam, **kw); print(f"TIME shot {n:03d}: render {time.time() - t0:.1f} s", flush=True)
    if cam is not st["cam"] and blank(os.path.join(OUTDIR, f"{n:03d}.png")):   # a moved angle came out empty: use the set's own view
        print(f"TIME shot {n:03d}: blank at {view}, set view instead", flush=True); _render(os.path.join(OUTDIR, f"{n:03d}.png"), SCALE, st["cam"], **kw)
    if cam is not st["cam"]: bpy.data.objects.remove(cam, do_unlink=True)
    for m in made:
        for o in tree(m): bpy.data.objects.remove(o, do_unlink=True)
    for o, h in hidden: o.hide_render = h
    print(f"TIME shot {n:03d}: total {time.time() - t_stage:.1f} s", flush=True)
