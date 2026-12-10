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
    MOVES = ("push", "arc_l", "pull", "arc_r", "rise")

def live_faces(n):
    """every shown face decal with its blink (<face>__blink.png) and open-mouth (<face>__open.png) pictures, a phase from
    its owner's name, and whether its owner speaks this shot (a line in quotes: the first person STAGING names)"""
    words = BS.SHOTS[n - 1][0]; speaker = next(iter(BS.STAGING.get(n, {})), "").lstrip("+-") if words.lstrip()[:1] in "\"“" else ""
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

def video_shot(n, cam, kw):
    f0, f1 = SPAN[n]; scn = bpy.context.scene
    c = cam.copy(); c.data = cam.data.copy(); scn.collection.objects.link(c)
    A = c.constraints[0].target.location.copy(); end = c.location.copy(); L = end - A; mv = MOVES[n % len(MOVES)]
    if mv == "push": start = A + L * 1.12                                            # dolly in that settles
    elif mv == "pull": start = A + L * 0.92                                          # a quiet pull back
    elif mv == "rise": start = A + Vector((L.x, L.y, L.z - 0.06 * L.length)) * 1.04   # small crane up
    else: start = A + Matrix.Rotation(math.radians(7 if mv == "arc_l" else -7), 3, "Z") @ L   # slow orbit
    last = max(f0 + 1, f1 - 1)
    def at(f): u = min(1.0, max(0.0, (f - f0) / (last - f0))); return start.lerp(end, 1 - (1 - u) ** 4)   # eases out: settles on the board framing
    W.setup(SCALE, c, kw.get("res", (1080, 1920)), kw["samples"], kw.get("exposure", 0.0)); r = scn.render
    r.image_settings.file_format = "JPEG"; r.image_settings.quality = 92; os.makedirs(VIDEO, exist_ok=True)
    frames = sorted({f0, (f0 + f1) // 2, f1 - 1}) if os.environ.get("BOARD_VIDEO_STILLS") else range(f0, f1)
    over = os.environ.get("BOARD_VIDEO_OVERWRITE") == "1"
    live = live_faces(n)
    for f in frames:   # one frame at a time: skips frames already on disk, so a stopped run resumes
        out = os.path.join(VIDEO, f"{f:04d}.jpg")
        if os.path.exists(out) and not over: continue
        for node, base, blink, mouth, ph, talk in live:   # faces are alive: blinks on each person's own rhythm, the speaker's mouth flaps
            b = blink and (f + ph) % (90 + ph % 50) < 4
            node.image = blink if b else (mouth if talk and mouth and (f // 4) % 2 else base)
        scn.frame_set(f); c.location = at(f); r.filepath = out; bpy.ops.render.render(write_still=True)
    for node, base, *_ in live: node.image = base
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
