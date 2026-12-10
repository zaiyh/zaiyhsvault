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
MODULE = {"parlour": "parlour", "classroom": "classroom", "townSquare": "town_square", "mayorOffice": "office",
          "snow_lane": "snow_lane", "snow_home": "snow_home", "snow_bakery": "snow_bakery", "snow_pond": "snow_pond", "snow_square": "snow_square"}[SET]
S = importlib.import_module(MODULE)          # builds the set into the scene
import wkit as W, r6, dressing
if not SET.startswith("snow"): dressing.dress(SET, S)   # extra set dressing along the walls (world/dressing.py); the snow sets dress themselves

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
        "mayorOffice": ((0.4, -3.0, 1.45), (0, DY + 0.6, 1.25), 22), "townSquare": ((5.0, -32.0, 1.8), (0, -4, 16), 20),
        # snow-footprints: each set module's key view. Its shots carry their own staging (actor "bl", shot "bl"), see actors_of / stage
        "snow_lane": ((-5.0, -13.5, 5.5), (3.0, 2.0, 2.4), 20), "snow_home": ((0.6, -3.4, 1.55), (-0.3, 1.6, 1.0), 20),
        "snow_bakery": ((-4.0, -14.0, 2.6), (0, -2.5, 2.8), 22), "snow_pond": ((-7.0, -9.0, 5.0), (1.0, 8.0, 0.5), 20),
        "snow_square": ((-2.0, -11.5, 6.5), (0, 6.0, 2.5), 18)}
if HATCH: VIEW["classroom"] = ((1.85, 4.25, 1.6), (1.7, 3.3, 1.55), 22)

story = json.load(open(os.path.join(PROJ, "story.json"))); labels = {x["id"]: x for x in json.load(open(os.path.join(PROJ, "board_labels.json")))}
cast = r6.load_cast(PROJ); os.makedirs(OUTDIR, exist_ok=True)
STAND_POSES = {"presentPlate", "handOver", "pointSide", "pointUp", "wave", "shrugOut", "reachForward", "peek", "tugForward", "yawnStretch", "walk"}

def seated(pose):
    """the sitting version of a standing gesture: sit's legs and body, the gesture's arms and head"""
    name = pose + "_sit"
    if name not in r6.POSES:
        g = r6.POSES[pose]; r6.POSES[name] = dict(r6.POSES["sit"], **{k: g[k] for k in ("R", "L", "head") if k in g})
    return name

def actors_of(shot):
    out = []
    for ac in shot.get("actors", []):
        if ac["pos"][0] >= 100: continue                       # off screen (a voice on the TV)
        base = ac["character"].split("_")[0]
        if ac.get("bl"): bx, by, bz, lx, ly, bs = ac["bl"]; spot = (bx, by, bz, (lx, ly), bs)   # the generator's own Blender spot
        else: spot = STAGE.get(SET, {}).get(base)
        if spot is None: continue
        clip = (ac.get("clips") or [{}])[0].get("clip"); x, y, z, look, seat = spot
        pose = clip if clip in r6.POSES else ("sit" if seat else "stand")
        if pose in STAND_POSES and seat is not None and pose != "walk":
            pose = seated(pose)                                  # a gesture in a chair: arms and head only, still sitting (not standing in it)
        elif pose in STAND_POSES: seat = None
        if pose == "sit" and seat is None: pose = "stand"
        face = (ac.get("faces") or [{"v": "neutralTalk"}])[-1]["v"]
        out.append(dict(key=ac["character"], loc=(x, y, z), yaw=face_to((x, y), look), pose=pose, face=face, blue=ac.get("blue") or {}, seat=seat,
                        act=ac.get("bla") or {}))   # bla: the generator's movement (render_video.animate_act) and held prop
    return out

# ------------------------------------------------------------------ props held in a hand (zaiyh: "props held correctly in people's hands")
# Built in the arm's own frame: the arm pivot sits at the shoulder, the arm hangs along -z, the character's front is -y.
# The fist is at GRIP below the pivot; a prop's parts are placed around it, so the prop turns with the arm.
GRIP = -1.72 * r6.U
HELD = {   # part: (kind, size or (r, h), local offset from the fist, rotation in degrees, colour[, glow])
    "magnifier": [("cyl", (0.022, 0.2), (0, 0, -0.08), (0, 0, 0), "#5a3a22"),          # handle out of the fist
                  ("cyl", (0.1, 0.03), (0, 0, -0.27), (90, 0, 0), "#c9a640"),          # brass ring, facing front
                  ("cyl", (0.085, 0.034), (0, 0, -0.27), (90, 0, 0), "#cfe8ff", "#9fd0ff")],   # the lens catches light
    "shovel": [("cyl", (0.022, 1.0), (0, 0, -0.2), (0, 0, 0), "#7a5232"),               # shaft: grip end above the fist
               ("box", (0.3, 0.035, 0.34), (0, -0.04, -0.82), (-12, 0, 0), "#c83a2a")],
    "loaves": [("box", (0.24, 0.13, 0.11), (0, -0.09, -0.06), (0, 0, 0), "#c98a4a"),
               ("box", (0.24, 0.13, 0.11), (0, -0.09, 0.06), (0, 0, 8), "#d49656")],
    "loaf": [("box", (0.26, 0.14, 0.12), (0, -0.09, -0.04), (0, 0, 0), "#c98a4a")],
    "jar": [("cyl", (0.09, 0.22), (0, -0.1, -0.05), (0, 0, 0), "#dfeef2"), ("cyl", (0.095, 0.04), (0, -0.1, 0.08), (0, 0, 0), "#c83a2a")],
    "tape": [("box", (0.1, 0.1, 0.05), (0, -0.06, -0.04), (90, 0, 0), "#e8c22a"), ("box", (0.02, 0.6, 0.004), (0, -0.4, -0.04), (0, 0, 0), "#f2e070")],
    "note": [("box", (0.15, 0.006, 0.11), (0, -0.06, -0.08), (0, 0, 0), "#f4efe2")],
    "letter": [("box", (0.2, 0.006, 0.14), (0, -0.06, -0.1), (0, 0, 0), "#f4efe2")],
    "coin": [("cyl", (0.035, 0.008), (0, -0.07, -0.05), (90, 0, 0), "#e2b33a")],
}

def hold_prop(root, what, side="R"):
    """what: a HELD name, or "shovel+L" style for the left hand. Returns the parts (children of the arm pivot)."""
    if "+" in what: what, side = what.split("+")
    arm = next((o for o in root.children_recursive if o.type == "EMPTY" and (o.name == "arm" + side or o.name.startswith(f"arm{side}."))), None)
    if arm is None or what not in HELD: return []
    from mathutils import Matrix
    out = []
    for part in HELD[what]:
        kind, sz, off, rot, col = part[:5]
        m = W.mat(f"held_{what}{len(out)}", W.hexc(col), 0.5, **({"emit": W.hexc(part[5]), "strength": 0.6} if len(part) > 5 else {}))
        r = tuple(math.radians(a) for a in rot)
        o = W.cyl("held", sz[0], sz[1], (0, 0, 0), m, rot=r) if kind == "cyl" else W.box("held", sz, (0, 0, 0), m, rot=r, bevel=0.008)
        o.parent = arm; o.matrix_parent_inverse = Matrix.Identity(4); o.location = (off[0], off[1], GRIP + off[2]); out.append(o)
    return out

# ------------------------------------------------------------------ extras: story.json's crowds, restaged per Blender set
import random
# a wide pool per mood, dealt out without repeats in a shot, and about 2 in 5 extras wear the classic (comic) decals
MOOD_FACES = {"calm": ["neutralTalk", "dotSmile", "hopeful", "thinking", "relieved", "smug", "mouthSmall", "blank", "deadpan", "touched",
                       "cheeky", "wink", "sweatSmile", "proud"],
              "cheer": ["grin", "laugh", "bigHappy", "excited", "proud", "happyArcs", "starstruck", "triumphant", "cheeky", "wink", "inLove", "dotSmile"],
              "worried": ["worried", "nervous", "awkward", "confused", "suspicious", "sweatSmile", "embarrassed", "gloomy", "pout", "mouthSmall"],
              "stunned": ["shocked", "surprised", "hollowShock", "panicked", "terrified", "confused", "nervous"]}
NO_EXTRAS = {"04_blueberry"}   # zaiyh: Otto showing off the liar turning into a blueberry needs nobody else in the frame
SKINS = ["#f0d2b4", "#e0b48c", "#c08a64", "#8d5a3c", "#5e3a26", "#f5dcc8", "#d6a07a"]
CLOTH = ["#c0392b", "#e67e22", "#f1c40f", "#27ae60", "#16a085", "#8e44ad", "#d35400", "#7f8c8d", "#ecf0f1", "#2c3e50", "#a0522d", "#e8a0b4"]   # no saturated blue: it is the mayor's
HAIRS = ["slickBack", "animeMessy", "bob", "wispyBun", "capBack"]
HAIR_COL = ["#1a1414", "#3a2418", "#6b4226", "#a0522d", "#e8c048", "#d8d0c4"]

WINTER = SET.startswith("snow")   # snow-footprints: townsfolk in coats and knits, each with a hair from zaiyh's library
import glob
LIB_HAIR = sorted(glob.glob(os.path.join(HERE, "..", "..", "assets", "roblox", "hair", "library", "*", "*.obj")))
CAST_HAIR = {os.path.basename(f) for c in json.load(open(os.path.join(PROJ, "cast.json"))).values() for h in (c.get("hair") or {}).get("roblox", []) for f in h["files"]}
import re as _re
_IP = _re.compile(r"Gojo|Yuji|Sukuna|Megumi|Spiderman|Akaza|Muzan|Nanami|Nobara|Toji|Eren|Mcdonalds|[\\/]Me[\\/]", _re.I)   # no famous characters' hair, nor zaiyh's own
LIB_HAIR = [h for h in LIB_HAIR if os.path.basename(h) not in CAST_HAIR and not _IP.search(h)]   # never a named character's hair

def extra_spec(rng):
    kind = rng.choice(["sweater", "jacket", "jacket", "plaid"] if WINTER else [None, "stripes", "sweater", "jacket", "plaid"]); c = rng.choice(CLOTH)
    torso = {"color": c, "color2": rng.choice(CLOTH)}
    if kind: torso["kind"] = kind
    return {"skin": rng.choice(SKINS), "build": "story" if WINTER else "classic", "outfit": {"torso": torso, "sleeves": {"color": c, "length": 1.0 if WINTER else rng.choice([0.45, 1.0])},
            "legs": {"color": rng.choice(["#3a3a3e", "#2c3e50", "#6b4f3a", "#7f8c8d", "#1a1a1e"]), "style": rng.choice(["pants", "pants", "shorts"]), "shoes": rng.choice(["#222222", "#f4f2ee", "#6b4226"])}},
            "hair": extra_hair(rng)}

# extras wear real Roblox hair meshes fitted to the head (the sphere hair sat on top like a cap); never the narrator's twists,
# and Otto's messy cut never in his blond
EXTRA_HAIR = [["grandma/Part1_worn.obj", "grandma/Part3_worn.obj"], ["mayor/sweptback_worn.obj"], ["otto/messy_worn.obj"],
              ["teacher/Part15_worn.obj"], ["me/Browncharmerhair1.obj"], ["me/Part77.obj"]]
def extra_hair(rng):
    if WINTER and LIB_HAIR:
        col = rng.choice(HAIR_COL); f = os.path.relpath(rng.choice(LIB_HAIR), os.path.join(HERE, "..", "..", "assets", "roblox", "hair")).replace("\\", "/")
        return {"style": "bob", "color": col, "roblox": [{"files": [f], "color": col}]}
    files = rng.choice(EXTRA_HAIR); col = rng.choice([c for c in HAIR_COL if not (files[0].startswith("otto") and c == "#e8c048")])
    st = {"files": files, "color": col}
    if files[0] in HAIR_OFFSET: st["offset"] = HAIR_OFFSET[files[0]]
    return {"style": "bob", "color": col, "roblox": [st]}

# per-hair corrections, studs, Roblox axes (y up, +z back). Fix fits in Studio (Workspace.HairFit) and bake them into the
# _worn.obj instead; the Mayor's refit (2026-12-09) is baked in, so this is empty.
HAIR_OFFSET = {}

def extra_spots(shot, taken, rng):
    """(x, y, z, look, seat, pose) for the shot's crowd in this set; nobody within 0.7 of a cast member"""
    bc = (shot.get("bl") or {}).get("crowd")
    if bc:   # the generator's own crowd(s): n people in an area [x0, y0, x1, y1], all looking at one point, standing or walking
        out, spots = [], []
        for c in (bc if isinstance(bc, list) else [bc]):
            x0, y0, x1, y1 = c["area"]; mine_ = []
            for _ in range(c["n"] * 4):
                x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
                if len(mine_) < c["n"] and all(math.hypot(x - p[0], y - p[1]) > 0.75 for p in spots) and all(math.hypot(x - t[0], y - t[1]) > 0.8 for t in taken):
                    pose = c.get("pose", "stand") if c.get("pose") != "mix" else rng.choice(["walk", "walk", "stand", "pointSide", "wave", "talkHands"])
                    if pose == "walk": lk =(x + rng.choice((-20, 20)), y + rng.uniform(-4, 4))   # passers-by cross the frame
                    else: lk = c.get("look") or (x + rng.uniform(-9, 9), y + rng.choice((-20, 20)))
                    p = (x, y, 0, tuple(lk), None, pose); spots.append(p); mine_.append(p)
            out += [(p, c.get("mood", "calm"), c.get("hold")) for p in mine_]
        return out
    crowds = shot.get("crowds") or []
    if not crowds: return []
    n = sum(c.get("count", 0) for c in crowds); mood = crowds[0].get("mood", "calm"); spots = []
    if SET == "classroom" and not HATCH:   # classmates in the empty chairs, facing the board
        for y in (-2.6, -1.2, 0.2):
            for x in (-2.6, -0.9, 0.8, 2.5): spots.append((x, y - 0.5, 0, (x, y + 5), 0.45, "sit"))
    elif SET == "townSquare" and n >= 20:   # the debate audience behind the barriers, facing the stage
        for r_, y in enumerate((SY - 7.2, SY - 8.2, SY - 9.2)):
            for k in range(10):
                x = -4.5 + k + (0.5 if r_ % 2 else 0) + rng.uniform(-0.15, 0.15)
                spots.append((x, y + rng.uniform(-0.15, 0.15), 0, (x * 0.4, SY), None, rng.choice(["wave", "pointUp", "stand"]) if mood == "cheer" else "stand"))
    elif SET == "townSquare":   # townsfolk walking along both sides of the square
        for s in (-1, 1):
            for k in range(6): spots.append((s * rng.uniform(4.6, 6.4), SY - 10 + k * 1.3, 0, (s * 5.5, SY + (20 if k % 2 else -20)), None, "walk"))
    spots = [p for p in spots if all(math.hypot(p[0] - t[0], p[1] - t[1]) > 0.7 for t in taken)]
    rng.shuffle(spots)
    return [(p, mood) for p in spots[:min(n, 26)]]

def extras(shot, acs):
    if shot["id"] in NO_EXTRAS: return []
    rng = random.Random(shot["id"]); out = []; deck = []
    for k, ((x, y, z, look, seat, pose), mood, *hold) in enumerate(extra_spots(shot, [a["loc"] for a in acs], rng)):
        if not deck: deck = list(MOOD_FACES.get(mood, MOOD_FACES["calm"])); rng.shuffle(deck)
        face, spec, name = deck.pop(), extra_spec(rng), f"extra{k}"
        if rng.random() < 0.3: spec["faceSet"] = "comic"
        else: spec["_look"] = f"crowd{rng.randrange(8)}"   # extras do not share one face either
        cast[name] = spec                      # render_video.py reads the face set from here for talking and blinking
        r = r6.avatar(name, spec, (x, y, z), face_to((x, y), look), pose, face, {}, seat_h=seat)
        r["face"], r["pose"] = face, pose; out.append(r)
        if hold and hold[0]: hold_prop(r, hold[0]); r["pose"] = hold[0] if hold[0] == "shovel" and pose != "walk" else pose   # shovellers shovel
    return out

def head_pos(root):
    for o in root.children_recursive:
        if o.name.startswith("head") and o.type == "MESH": return o.matrix_world.translation.copy()
    return root.location.copy()

from mathutils import Vector as V
def names(*roots): return {o.name for r in roots for o in list(r.children_recursive) + [r]}
def free_len(a, b, own):
    """how far the segment a -> b runs before it hits something that is not in `own` (the camera's line of sight)"""
    dg = bpy.context.evaluated_depsgraph_get(); d = b - a; L = d.length; d.normalize(); o, gone = a.copy(), 0.0
    while gone < L:
        hit, loc, _n, _i, ob, _m = bpy.context.scene.ray_cast(dg, o, d, distance=L - gone)
        if not hit: return L
        gone += (loc - o).length + 1e-3; o = loc + d * 1e-3
        if ob.original.name not in own: return gone
    return L
def clear(a, b, own): return free_len(a, b + (b - a).normalized() * 0.2, own) >= (b - a).length + 0.2   # 0.2 margin: no wall in the lens

def face_cam(root, frame, i, low=False):
    """close-up / medium on root's head: the shot's own angle first (varied by shot), then the nearest unblocked one"""
    h = head_pos(root); base = root.rotation_euler.z; own = names(root)
    close = frame == "close-up"; d = 1.7 if close else 3.4          # 1.35 cropped the hair top; mediums back far enough to show the place (zaiyh)
    first = [22, -28, 35, -18][i % 4]; dz0 = -0.3 if low else [0.08, 0.08, 0.3, -0.15][i % 4]   # high / low / eye level, like the reference
    stage = loc_z(root) > 0.5
    if stage: first, dz0 = [25, -25][i % 2], 0.3   # at the podium: in front and a little above, so the podium sits low in frame
    chest = h - V((0, 0, 0.45))
    for dz in (dz0, 0.45, 0.9):
        for off in [first, -22, 45, -45, 70, -70, 0, 100, -100]:
            y = base + math.radians(off); p = V((h.x + math.sin(y) * d, h.y - math.cos(y) * d, h.z + dz))
            if clear(h, p, own) and (stage or clear(chest, p, own)):   # nothing in front of the face, nor across the lower frame
                return p, V((h.x, h.y, h.z + (0.1 if close else -0.4))), (35 if close else 28), y
    y = base + math.radians(first); return V((h.x + math.sin(y) * d, h.y - math.cos(y) * d, h.z + dz0)), h, 35, y

def ots_cam(a, b):
    """over B's shoulder onto A's face"""
    ha, hb = head_pos(a), head_pos(b); fwd = V((ha.x - hb.x, ha.y - hb.y, 0)).normalized(); side = V((-fwd.y, fwd.x, 0))
    p = hb - fwd * 0.55 + side * 0.35 + V((0, 0, 0.12))
    return (p, ha) if clear(ha, p, names(a, b)) else None

def loc_z(root): return root.matrix_world.translation.z

def wide_cam(points, own):
    """a wide that holds every point (heads, the TV), from the set's key-view side, pulled in if a wall is in the way"""
    c = sum(points, V()) / len(points); spread = max((p - q).length for p in points for q in points)
    vp, va, _ = VIEW[SET]; dirn = V((vp[0] - va[0], vp[1] - va[1], 0)).normalized()
    want = max(3.0, spread * 2.4 + 1.5)
    best = None
    for up in (0.9, 1.6, 2.4):   # higher until nothing (barrier, podium) stands between the camera and the people
        p = c + dirn * want + V((0, 0, up)); got = free_len(c, p, own) - 0.3   # own: the actors never count as a wall
        cand = c + (p - c).normalized() * got if got < (p - c).length else p
        if best is None or (cand - c).length > (best - c).length: best = cand
        if got >= (p - c).length: break
    return best, c

# the class TV and Grandma's TV: where the screen is (world centre, size) and its corner drop
if SET == "classroom" and not HATCH: SCREEN = ((1.64, 2.8735, 1.6), (0.46, 0.34), (1.83, 2.872, 1.47))
elif SET == "parlour":
    SCREEN = (((S.mn[0] + S.mx[0]) / 2 - 0.04, S.mn[1] - 0.012, S.mn[2] + (S.mx[2] - S.mn[2]) * 0.55),
              ((S.mx[0] - S.mn[0]) * 0.62, (S.mx[2] - S.mn[2]) * 0.55), None)   # parlour.py's sw/sh; its `sh` name is reused later
else: SCREEN = None
FEED = os.path.abspath(OUTDIR) + "_tv"

def tv_feed(i, face):
    """render the mayor live in a little studio far off set (x 400), then put that picture on the TV screen"""
    m = r6.avatar("mayor", cast["mayor"], (400, 0, 0), 0.0, "stand", face, {}, seat_h=None); bpy.context.view_layer.update()
    h = head_pos(m); bg = W.box("feed_bg", (4, 0.1, 4), (400, 1.2, 1.5), W.mat("feed_bg", W.hexc("#6a1f2a"), 0.7), bevel=0)
    cam = W.camera((400.15, -1.6, h.z + 0.1), (400, 0, h.z - 0.15), lens=40, fstop=0)
    key = W.light("feed_key", "AREA", (400.8, -1.4, h.z + 0.8), W.hexc("#fff0dc"), 80, 1.2); key.constraints.new("TRACK_TO").target = cam.constraints[0].target
    path = os.path.join(FEED, f"{i:03d}.png"); W.render(path, 100, cam, res=(480, 360), samples=8, save_blend=False)
    for o in list(m.children_recursive) + [m, bg, key, cam.constraints[0].target, cam]: bpy.data.objects.remove(o, do_unlink=True)
    (c, sz, _) = SCREEN
    bpy.ops.mesh.primitive_plane_add(size=1, location=c, rotation=(math.radians(90), 0, 0)); p = bpy.context.active_object
    p.name = "tvfeed"; p.scale = (sz[0], sz[1], 1)
    mt = bpy.data.materials.new("tvfeed"); mt.use_nodes = True; nt = mt.node_tree; nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 0.75; tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(path, check_existing=False); out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tx.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs["Emission"], out.inputs["Surface"]); p.data.materials.append(mt)
    return p

# the reveal close-ups with nobody on camera: hatch, goo, the list, Grandma's line, the last line (TV root at 1.7, 3.2; list faces +y)
HATCH_VIEW = {"55_hatch": ((1.95, 4.2, 1.8), (1.7, 3.35, 1.55), 28, 2.8), "57_goo": ((1.95, 3.85, 1.62), (1.7, 3.32, 1.56), 35, 2.8),
              "59_names": ((1.72, 3.86, 1.58), (1.7, 3.485, 1.56), 45, 2.8), "60_grandmaline": ((1.69, 3.74, 1.57), (1.7, 3.488, 1.564), 50, 1.4),
              "61_bottom": ((1.71, 3.74, 1.52), (1.7, 3.488, 1.50), 50, 1.4)}

def mine(shot):
    """is this shot staged by this run (its set, its light: SET_LIGHT=sunrise for snow_square's coda, and the hatch view)"""
    return (shot["set"] == SET and (shot.get("bl") or {}).get("light") == os.environ.get("SET_LIGHT")
            and not ((shot["id"] in HATCH_SHOTS) != HATCH and SET == "classroom"))

def build_props(items):
    """a shot's story props from the generator (shot "bl" props): blocky boxes and cylinders, and Lund's dog.
    box: {size, at, color, yaw, tilt}; cyl: {r, h, at, color, tilt}; dog: {at, yaw, color}. Returns the objects to remove."""
    out = []
    for k, p in enumerate(items):
        m = W.mat(f"prop{k}", W.hexc(p.get("color", "#8a6a44")), p.get("rough", 0.6), **({"emit": W.hexc(p["glow"]), "strength": 3.0} if p.get("glow") else {}))
        rot = (math.radians(p.get("tilt", 0)), math.radians(p.get("roll", 0)), math.radians(p.get("yaw", 0)))
        if p.get("kind") == "dog":   # a scruffy brown dog trotting, front -y like the cast, its lead trailing behind on the snow
            root = bpy.data.objects.new("dog", None); bpy.context.scene.collection.objects.link(root); out.append(root)
            col, dark = W.mat("dogfur", W.hexc(p.get("color", "#7a5232")), 0.9), W.mat("dogdark", W.hexc("#3a2618"), 0.8)
            parts = [((0.26, 0.6, 0.26), (0, 0, 0.42), col), ((0.24, 0.26, 0.24), (0, -0.36, 0.62), col), ((0.14, 0.14, 0.1), (0, -0.52, 0.57), dark),
                     ((0.06, 0.06, 0.12), (0.09, -0.36, 0.78), dark), ((0.06, 0.06, 0.12), (-0.09, -0.36, 0.78), dark), ((0.05, 0.22, 0.05), (0, 0.38, 0.58), col),
                     ((0.1, 0.36, 0.02), (0, 0.6, 0.01), W.mat("lead", W.hexc("#c83a2a"), 0.5))]
            parts += [((0.08, 0.08, 0.3), (sx * 0.08, sy, 0.15), col) for sx in (-1, 1) for sy in (-0.2, 0.2)]
            for sz, lc, mm in parts:
                o = W.box("dogpart", sz, lc, mm, bevel=0.02); o.parent = root; out.append(o)
            root.location = (p["at"][0], p["at"][1], 0); root.rotation_euler = (0, 0, math.radians(p.get("yaw", 0)))
            if p.get("from"): root["from"] = list(p["from"])   # render_video trots it from here to `at`
        elif p.get("kind") == "cyl": out.append(W.cyl("prop", p["r"], p["h"], tuple(p["at"]), m, rot=rot))
        else: out.append(W.box("prop", tuple(p["size"]), tuple(p["at"]), m, rot=rot, bevel=0.01))
    return out

def stage(i, shot, feed_fn=None):
    """build shot i's actors, extras, face key and TV picture; returns them with the approved camera (p, aim, lens, fstop).
    feed_fn(i, face) -> the TV screen plane, or None for the still feed (render_video.py passes an animated one)"""
    tv = next((ac for ac in shot.get("actors", []) if ac["pos"][0] >= 100), None)
    feed = (feed_fn or tv_feed)(i, (tv.get("faces") or [{"v": "neutralTalk"}])[-1]["v"]) if tv and SCREEN else None
    made, extra, acs = [], [], actors_of(shot)
    for ac in acs:
        made.append(r6.avatar(ac["key"], cast[ac["key"]], ac["loc"], ac["yaw"], ac["pose"], ac["face"], ac["blue"], seat_h=ac["seat"]))
        for h in ([ac["act"]["hold"]] if isinstance(ac["act"].get("hold"), str) else ac["act"].get("hold") or []): hold_prop(made[-1], h)
    crowd = extras(shot, acs)
    bl = shot.get("bl") or {}
    props = build_props(bl.get("props", []))   # kept apart from `extra`: those are lights, aimed at the camera target
    bpy.context.view_layer.update()
    frame = bl.get("frame") or labels.get(shot["id"], {}).get("camera", "close-up").split(",")[0].strip()
    lens, fstop = 24, 0
    if bl.get("cam"):   # the generator's own framing (plant and payoff shots repeat one exactly)
        p, a_, lens, fstop = bl["cam"]
        if made:   # a soft key on the first face, from the camera's side
            h = head_pos(made[0]); d = (V(tuple(p)) - h); d.z = 0
            if d.length > 1e-3: d.normalize(); extra.append(W.light("facekey", "AREA", tuple(h + d * 0.9 + V((-d.y * 0.4, d.x * 0.4, 0.55))), W.hexc("#ffd9b0"), 30, 0.8))
    elif shot["id"] in HATCH_VIEW:
        p, a_, lens, fstop = HATCH_VIEW[shot["id"]]
    elif made and frame == "wide":
        pts = [head_pos(r) for r in made] + ([V(SCREEN[0])] if feed else []); p, a_ = wide_cam(pts, names(*made))
    elif made:
        o = ots_cam(made[0], made[1]) if len(made) > 1 and i % 2 == 0 else None
        if o: p, a_ = o; lens, fstop = 32, 4.0
        else:
            p, a_, lens, yaw = face_cam(made[0], frame, i, low=acs[0]["key"].startswith("mayor")); fstop = 4.0 if loc_z(made[0]) > 0.5 or frame != "close-up" else 3.2   # mediums keep the town sharp behind them (zaiyh: show the world); the mayor from below; the podium stays legible
            h = head_pos(made[0]); fwd = (math.sin(yaw), -math.cos(yaw))
            key = W.light("facekey", "AREA", (h.x + fwd[0] * 0.9 - fwd[1] * 0.5, h.y + fwd[1] * 0.9 + fwd[0] * 0.5, h.z + 0.6), W.hexc("#ffd9b0"), 35, 0.8); extra.append(key)   # a soft key on the face
    elif feed:   # the mayor on the TV: the screen fills the frame, or its corner drop
        c, _, logo = SCREEN
        if shot["id"] == "53_corner" and logo: a_ = V(logo); p = a_ + V((0.06, -0.32, 0.03)); lens, fstop = 50, 2.8
        else: a_ = V(c); p = a_ + V((0.06, -0.8, 0.04)); lens, fstop = 35, 2.8
    else:
        p, a_, lens = VIEW[SET]
    pv = V(tuple(p)); keep = []
    # nobody of the crowd between the lens and the subject (a giant blurred extra hid the shot; zaiyh storyboard 2026-12-09);
    # the moves start up to ~1.8x further back, so measure to there too
    near = max(3.2, min((head_pos(r) - pv).length for r in made) * 1.3) if made else 3.2
    for r in crowd:
        if (head_pos(r) - pv).length < near and (head_pos(r) - pv).dot(V(tuple(a_)) - pv) > 0:
            for o in list(r.children_recursive) + [r]: bpy.data.objects.remove(o, do_unlink=True)
        else: keep.append(r)
    return dict(acs=acs, made=made, crowd=keep, extra=extra, props=props, feed=feed, p=pv, aim=V(tuple(a_)), lens=lens, fstop=fstop, frame=frame)

def unstage(st, more=()):
    for r in st["made"] + st["crowd"]:
        for o in list(r.children_recursive) + [r]: bpy.data.objects.remove(o, do_unlink=True)
    for o in st.get("props", []):
        if o.name in bpy.data.objects: bpy.data.objects.remove(o, do_unlink=True)
    for o in st["extra"] + ([st["feed"]] if st["feed"] else []) + list(more): bpy.data.objects.remove(o, do_unlink=True)

def main():
    n = 0
    for i, shot in enumerate(story["shots"], 1):
        if not mine(shot): continue
        st = stage(i, shot)
        cam = W.camera(tuple(st["p"]), tuple(st["aim"]), lens=st["lens"], fstop=st["fstop"])
        for k in st["extra"]: k.constraints.new("TRACK_TO").target = cam.constraints[0].target
        W.render(os.path.join(OUTDIR, f"{i:03d}.png"), SCALE, cam, samples=16, save_blend=False); n += 1
        unstage(st, [c.target for c in cam.constraints if c.target] + [cam])
    print("storyboard:", SET, "hatch" if HATCH else "", n, "frames")

if os.environ.get("BOARD_LIB") != "1": main()
