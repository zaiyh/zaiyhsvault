"""royals storyboard frames in Blender: builds one royals set (and variant) once, takes the set's own approved camera
views, then renders every board shot staged in it with that shot's cast changes (faces, poses, people added or hidden).
  blender -b -P scripts/blender/royals_board.py -- <out dir> <scale %> <set> [variant]
Shots come from projects/royals/board_shots.py SHOTS (words, "<set>[_<variant>]_<view>", note) and STAGING {shot: stage}:
  {"ren": "grin"}                          a face for an actor the set already places
  {"ren": ("kneelReach", "crying")}        a pose and a face
  {"+mom": (x, y, z, yaw, pose, face)}     someone added for this shot (cast.json key after the +)
  {"-aldric": None}                        someone hidden
Frames are written as <out dir>/<shot number 001..>.png; the rest of the board keeps its set-view stills."""
import bpy, sys, os, math, importlib, runpy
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
runpy.run_path(os.path.join(HERE, "world", f"royals_{SET}.py"), run_name="__main__")
W.render = _render
CAST = r6.load_cast(PROJ)

def roots(key):
    return [o for o in bpy.data.objects if o.parent is None and o.type == "EMPTY" and o.name.split(".")[0] == key]
def tree(o): return [o] + list(o.children_recursive)

from mathutils import Vector, Matrix
def angle(cam, how):
    """a new camera from a set view: the same aim (and focus), moved: push = closer on the same line, low = down near the
    aim's height looking up, high = up looking down, left/right = swung 28 deg round the aim"""
    if not how: return cam
    aim = cam.constraints[0].target; A = aim.location.copy(); L = cam.location - A
    if how == "push": L = L * 0.42                                                     # much closer (0.6 barely read)
    elif how == "low": L = Vector((L.x * 0.7, L.y * 0.7, -min(1.4, 0.35 * L.length + 0.5)))   # near the floor, looking up
    elif how == "high": L = Vector((L.x * 0.7, L.y * 0.7, L.z + max(2.0, L.length * 0.8)))      # well above, looking down
    else: L = Matrix.Rotation(math.radians(50 if how == "left" else -50), 3, "Z") @ L   # 50 deg round (28 read as the same shot)
    c = cam.copy(); c.data = cam.data.copy(); bpy.context.scene.collection.objects.link(c); c.location = A + L
    if how == "push": c.data.lens = cam.data.lens * 1.35
    return c

os.makedirs(OUTDIR, exist_ok=True)
for n, (words, view, note) in MINE:
    st = STATE.get(key_of(view)[2])
    if st is None: print("no view", view); continue
    for name, h in st["hide"].items():
        o = bpy.data.objects.get(name)
        if o: o.hide_render = h
    for name, e in st["energy"].items():
        o = bpy.data.objects.get(name)
        if o: o.data.energy = e
    for name, (l, r) in st["xf"].items():
        o = bpy.data.objects.get(name)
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
    kw = dict(st["kw"]); kw["samples"] = min(kw.get("samples", 32), 24); kw["save_blend"] = False
    cam = angle(st["cam"], view.split("~")[1] if "~" in view else "")
    t0 = time.time(); _render(os.path.join(OUTDIR, f"{n:03d}.png"), SCALE, cam, **kw); print(f"TIME shot {n:03d}: render {time.time() - t0:.1f} s", flush=True)
    if cam is not st["cam"]: bpy.data.objects.remove(cam, do_unlink=True)
    for m in made:
        for o in tree(m): bpy.data.objects.remove(o, do_unlink=True)
    for o, h in hidden: o.hide_render = h
