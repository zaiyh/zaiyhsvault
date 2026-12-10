"""Blender video renderer: every frame of a project's shots, staged exactly as the approved Blender storyboard
(storyboard.py's stage(): actors, extras, face key, TV), then brought to life:
  camera  - the reference's ("old souls") grammar, measured in lab/camera-old-souls.md: a real 3D move on every shot that
            ENDS on the approved storyboard framing (dolly-in that settles, snap dolly on shocks, orbit arcs with a Dutch
            roll in the trouble act, crane on wides, pull-backs on quiet realisations, whip-ins with motion blur, shake on
            impacts, a constant light handheld drift);
  faces   - expression changes on their frames (final.json), talking mouths on the spoken words, blinks;
  bodies  - gestures switch pose in 3 frames, blue spreads (nose, ears, face, arms) as keyed, walkers walk;
  TV      - the mayor talks live on the screens (a feed rendered per frame in a studio far off set).
Frames are written as <frames dir>/<global frame 0000>.jpg, so the sets can render in separate runs into one folder.
  blender -b -P scripts/blender/render_video.py -- <frames dir> <scale%> <project dir> <set> [hatch]
  env RV_ONLY=01_hook,02_town (only these shots), RV_SAMPLES (EEVEE samples, default 16: same look as 24 in the 2026-12-09 test), RV_TRACE (ray tracing resolution, default 2 = half), RV_STILLS=1 (one frame at
  15/50/85 % of each shot instead of every frame: the motion check)"""
import bpy, os, sys, json, math, random, re
os.environ["BOARD_LIB"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import storyboard as SB                      # builds the set from the same argv (<out> <scale> <project> <set> [hatch])
import wkit as W, r6, berry as BERRY
from mathutils import Vector as V, Quaternion as Q

OUT, SCALE, PROJ = SB.OUTDIR, SB.SCALE, SB.PROJ
SAMPLES = int(os.environ.get("RV_SAMPLES", "16")); ONLY = set(filter(None, os.environ.get("RV_ONLY", "").split(",")))
STILLS = os.environ.get("RV_STILLS") == "1"
TRACE = os.environ.get("RV_TRACE", "1")
PROFILE = os.environ.get("RV_PROFILE") == "1"
DRY = os.environ.get("RV_DRY") == "1"       # ray tracing resolution scale: "1" full, "2" half
FIN = json.load(open(os.path.join(PROJ, "final.json")))["shots"]["shots"]
LABELS = json.load(open(os.path.join(PROJ, "board_labels.json")))
OFFS = [0]
for s in FIN: OFFS.append(OFFS[-1] + s["frames"])

# ------------------------------------------------------------------ faces: expression, talking, blinking
FACEDIR = os.path.abspath(os.path.join(r6.RBX, "faces"))
_MAP = {k: v for k, v in json.load(open(os.path.join(FACEDIR, "map.json"))).items() if not k.startswith("_")}
_IMG = {}
def face_img(face, kit, var="", look=None):
    """the decal picture for a face (+ '__open' talk frame / '__blink'), as r6.face_decal picks it"""
    lp = os.path.join(FACEDIR, "looks", look or "-", face + var + ".png")
    if kit and look and os.path.exists(lp): path = lp
    elif kit:
        name = face if os.path.exists(os.path.join(FACEDIR, "kit2", face + ".png")) else "neutralTalk"
        path = os.path.join(FACEDIR, "kit2", name + var + ".png")
    else: path = os.path.join(FACEDIR, _MAP.get(face, _MAP["neutralTalk"]) + var + ".png")
    if not os.path.exists(path): path = path.replace(var + ".png", ".png")
    if path not in _IMG: _IMG[path] = bpy.data.images.load(path, check_existing=True)
    return _IMG[path]

SCHED = []                                    # (image node, {global frame: image}) for the frame handler
def on_frame(scn, *_):
    f = scn.frame_current
    for node, plan in SCHED:
        im = plan.get(f)
        if im is not None and node.image != im: node.image = im
bpy.app.handlers.frame_change_pre.append(on_frame)

def face_node(root):
    for o in root.children_recursive:
        if o.type == "MESH" and o.name.startswith("head") and o.active_material:
            for n in o.active_material.node_tree.nodes:
                if n.type == "TEX_IMAGE": return n, o
    return None, None

CLOSED = {"sleep", "eyesClosedTalk", "happyArcs", "laugh"}
def face_plan(root, key, fa, f0, n, base_face):
    """per global frame: the expression (keys), its talk frame on every other 3 frames of a spoken word, a blink now and then"""
    node, _ = face_node(root)
    if node is None: return
    kit = SB.cast.get(key, {}).get("faceSet") != "comic"     # extras and the cast's calm faces: Face Kit 2
    keys = sorted((fa or {}).get("faces") or [{"f": 0, "v": base_face}], key=lambda k: k.get("f", 0))
    talk = (fa or {}).get("talk") or []
    rng = random.Random(f"{key}{f0}"); blinks, t = set(), rng.randint(8, 50)
    while t < n: blinks.update((t, t + 1, t + 2)); t += rng.randint(70, 130)
    plan = {}
    for lf in range(n):
        face = base_face
        for k in keys:
            if k.get("f", 0) <= lf: face = k["v"]
        var = ""
        for a, b in talk:
            if a <= lf < b - 1 and ((lf - a) // 3) % 2 == 0: var = "__open"
        if not var and lf in blinks and face not in CLOSED: var = "__blink"
        plan[f0 + lf] = face_img(face, kit, var, SB.cast.get(key, {}).get("_look"))
    SCHED.append((node, plan))

# ------------------------------------------------------------------ bodies: poses, blue, walking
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

def key_rot(o, f, rot):
    o.rotation_euler = rot; o.keyframe_insert("rotation_euler", frame=f)

def animate_pose(root, fa, f0, n, start_pose, seated):
    """gestures from final.json clips: hold, then reach the new pose in 3 frames (lessons: 2-4 frames)"""
    pv = pivots(root); cur = start_pose; keys = sorted((fa or {}).get("clips") or [], key=lambda c: c.get("at", 0))
    for c in keys:
        at, pose = c.get("at", 0), c.get("clip")
        if at <= 0 or at >= n - 1 or pose not in r6.POSES or pose == cur: continue
        if bool(r6.POSES[pose].get("sit")) != bool(r6.POSES.get(cur, {}).get("sit")) and not seated: continue
        a, b = pose_rot(cur), pose_rot(pose)
        for k, o in pv.items():
            if seated and k in ("hipR", "hipL", "body"): continue   # a seated body keeps its legs on the chair
            key_rot(o, f0 + at - 1, a[k]); key_rot(o, f0 + min(n - 1, at + 2), b[k])
        cur = pose

def val(v, lf):
    """a blue part's value at a local frame: a number, or keys [{f, v}] eased between"""
    if isinstance(v, (int, float)): return float(v)
    if not v: return 0.0
    ks = sorted(v, key=lambda k: k.get("f", 0))
    if lf <= ks[0]["f"]: return ks[0]["v"]
    for a, b in zip(ks, ks[1:]):
        if lf <= b["f"]:
            t = (lf - a["f"]) / max(1, b["f"] - a["f"]); t = t * t * (3 - 2 * t); return a["v"] + (b["v"] - a["v"]) * t
    return ks[-1]["v"]

def rgba(hexcol): return list(W.hexc(hexcol)) + [1.0]

def animate_blue(root, key, blue, f0, n):
    """keyed blue: the face's skin, a blue nose patch, the ears popping in, the arms' skin (avatar was built with the last value)"""
    if not blue: return
    spec = SB.cast[key]; skin = spec["skin"]; keyed = {p: v for p, v in blue.items() if isinstance(v, list)}
    pv = pivots(root); hd = pv.get("headpivot"); node, head = face_node(root)
    nose_v = blue.get("nose")
    if nose_v and head is not None:      # the kit decals have no nose: a small blue patch on the face's front
        bpy.context.view_layer.update(); inv = hd.matrix_world.inverted()
        pts = [inv @ (head.matrix_world @ V(c)) for c in head.bound_box]
        ymin = min(p.y for p in pts); zc = (min(p.z for p in pts) + max(p.z for p in pts)) / 2; U = r6.U
        # parts are parented keeping their world place, so give the nose its world spot and the head's turn
        at = hd.matrix_world @ V((0, ymin + 0.03 * U, zc - 0.07 * U))
        nose = r6.sph("bluenose", 0.13 * U, (1.0, 0.45, 0.8), tuple(at), r6.BLUE, hd, rot=tuple(hd.matrix_world.to_euler()))
        for lf in ([0, n - 1] if not isinstance(nose_v, list) else range(n)):
            s = val(nose_v, lf); nose.scale = (max(0.001, s),) * 3; nose.keyframe_insert("scale", frame=f0 + lf)
    if "face" in keyed and head is not None:
        mx = next((m for m in head.active_material.node_tree.nodes if m.type == "MIX"), None)
        if mx:
            for lf in range(n):
                mx.inputs[6].default_value = rgba(r6.AV.mix_hex(skin, r6.BLUE, val(keyed["face"], lf))); mx.inputs[6].keyframe_insert("default_value", frame=f0 + lf)
    if "ears" in keyed:
        for o in root.children_recursive:
            if o.name.startswith("ear") and not o.name.startswith("earring"):
                full = o.scale.copy()
                for lf in range(n):
                    o.scale = full * max(0.001, min(1.0, val(keyed["ears"], lf) / 0.6)); o.keyframe_insert("scale", frame=f0 + lf)
    # shortcut: the fade repaints the sleeves with r6.shirt (painted clothes); upgrade it if a template-clothed character fades
    if "arms" in keyed:                   # sleeve picture with plain skin and with blue skin, mixed by the keyed value
        _t0, a0 = r6.shirt(dict(spec, _key=key), skin); _t1, a1 = r6.shirt(dict(spec, _key=key), r6.AV.mix_hex(skin, r6.BLUE, 1.0))
        img0 = next(nd.image for nd in a0["front"].node_tree.nodes if nd.type == "TEX_IMAGE")
        img1 = next(nd.image for nd in a1["front"].node_tree.nodes if nd.type == "TEX_IMAGE")
        m = bpy.data.materials.new("sleeve_fade_" + key); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.42
        t0, t1 = nt.nodes.new("ShaderNodeTexImage"), nt.nodes.new("ShaderNodeTexImage"); t0.image, t1.image = img0, img1
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"
        nt.links.new(t0.outputs["Color"], mix.inputs[6]); nt.links.new(t1.outputs["Color"], mix.inputs[7]); nt.links.new(mix.outputs[2], b.inputs["Base Color"])
        hand = W.mat("hand_fade_" + key, W.hexc(skin), 0.42); hb = hand.node_tree.nodes["Principled BSDF"]
        for lf in range(n):
            v = val(keyed["arms"], lf); mix.inputs[0].default_value = v; mix.inputs[0].keyframe_insert("default_value", frame=f0 + lf)
            hb.inputs["Base Color"].default_value = rgba(r6.AV.mix_hex(skin, r6.BLUE, v)); hb.inputs["Base Color"].keyframe_insert("default_value", frame=f0 + lf)
        for o in root.children_recursive:
            if o.type == "MESH" and o.name.startswith("arm"):
                for k in range(len(o.material_slots)):
                    o.material_slots[k].material = hand if k == 5 else (m if k < 4 else o.material_slots[k].material)   # tbox order: front back left right top bottom

def animate_walk(root, fa, f0, n):
    """a walker (final.json `path`) crosses the ground along its facing, legs and arms swinging"""
    path = (fa or {}).get("path")
    if not path: return
    d = sum(math.dist(a["pos"], b["pos"]) for a, b in zip(path, path[1:])) * r6.U * 0.35   # story studs -> this set's scale
    yaw = root.rotation_euler.z; fwd = V((math.sin(yaw), -math.cos(yaw), 0)); start = root.location.copy(); pv = pivots(root)
    for lf in range(n):
        t = lf / max(1, n - 1); root.location = start + fwd * d * t; root.keyframe_insert("location", frame=f0 + lf)
        sw = math.sin(lf / 16 * 2 * math.pi) * math.radians(28)
        for k, s in (("hipR", 1), ("hipL", -1), ("armR", -0.8), ("armL", 0.8)):
            if k in pv: key_rot(pv[k], f0 + lf, (sw * s, 0, 0))

# ------------------------------------------------------------------ the generator's movement (zaiyh, 2026-12-09: "nobody's walking at all")
# act (story actor "bla"): from [x, y(, z)] -> the staged spot (or seq: a chain of {from, style, t}), style walk|back|run|crawl|stride|leap, t [t0, t1] (fractions
# of the shot), loop shovel|knock|tip|drop|slide|pull|write|headshake|tremble|doze|fidget|startle, poses [[fraction, pose]], arm {"R": deg} held-arm angle while
# walking, follow: the camera travels with this walker. Every move ENDS on the staged spot, so the storyboard frame holds.
def smooth(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)

GAIT = {"walk": (0.55, 30, 26, 0.022, 0), "back": (0.5, 24, 20, 0.018, -4), "run": (0.8, 46, 40, 0.045, 10),
        "crawl": (0.3, 10, 18, 0.01, 65), "stride": (1.0, 42, 30, 0.02, 4)}   # half-cycle length, leg and arm swing, bob, lean

def leap_rot(u):
    """(lift, lean, leg split, arm swing) through a jump: crouch, take off, split in the air, land, recover"""
    if u < 0.22: k_ = smooth(u / 0.22); return -0.07 * k_, 14 * k_, 0.0, 35 * k_
    if u < 0.3: k_ = smooth((u - 0.22) / 0.08); return -0.07 + 0.07 * k_, 14 - 10 * k_, 30 * k_, -60
    if u < 0.7: air = (u - 0.3) / 0.4; return 0.42 * 4 * air * (1 - air), 4, 48, -70
    if u < 0.8: k_ = smooth((u - 0.7) / 0.1); return -0.09 * k_, 4 + 12 * k_, 48 * (1 - k_), -70 + 50 * k_
    k_ = smooth((u - 0.8) / 0.2); return -0.09 * (1 - k_), 16 * (1 - k_), 0.0, -20 * (1 - k_)

def animate_act(root, act, f0, n):
    """returns the walker's world positions per local frame when it travels (for a following camera), else None"""
    if not act: return None
    pv = pivots(root); base = {k: V(tuple(o.rotation_euler)) for k, o in pv.items()}; rad = math.radians
    end = root.location.copy(); yaw_end = root.rotation_euler.z; arm = act.get("arm", {})
    poses = sorted(act.get("poses", [])); loop = act.get("loop")
    def pose_at(lf):   # the held pose at a local frame, blended over 4 frames into each change
        cur = {k: V(v) for k, v in base.items()}
        for fr, pz in poses:
            at = int(fr * (n - 1)); w = smooth((lf - at) / 4)
            if w <= 0 or pz not in r6.POSES: continue
            tgt = pose_rot(pz)
            for k in cur:
                if k in tgt: cur[k] = cur[k].lerp(V(tgt[k]), w)
        return cur
    # the moves: one ("from", "style", "t") or a chain ("seq"); each ends where the next starts, the last on the staged spot
    segs = act.get("seq") or ([dict(act)] if act.get("from") else [])
    if segs:
        pts = []
        for sg in segs:
            fr = sg["from"]; pts.append(V((fr[0], fr[1], fr[2] if len(fr) > 2 else end.z)))
        pts.append(end); ss = []
        for j, sg in enumerate(segs):
            a_, b_ = pts[j], pts[j + 1]; d2 = V((b_.x - a_.x, b_.y - a_.y, 0)); st_ = sg.get("style", "walk")
            yg = math.atan2(d2.x, -d2.y) if d2.length > 1e-3 else yaw_end
            ss.append(dict(a=a_, b=b_, style=st_, t=sg.get("t", (0.0, 1.0)), yaw=yg + (math.pi if st_ == "back" else 0)))
        path = []; walked = 0.0; prev = pts[0].copy()
        for lf in range(n):
            t = lf / max(1, n - 1); rot = pose_at(lf); lift = lean = 0.0
            sg = ss[0]
            for c in ss:
                if t >= c["t"][0]: sg = c
            t0, t1 = sg["t"]; u = min(1.0, max(0.0, (t - t0) / max(1e-3, t1 - t0))); style = sg["style"]; d = sg["b"] - sg["a"]
            if style == "leap":
                ue = smooth((u - 0.22) / 0.53); pos = sg["a"] + d * ue; lift, lean, sp, armsw = leap_rot(u)
                rot["hipR"] = rot["hipR"] + V((rad(-sp), 0, 0)); rot["hipL"] = rot["hipL"] + V((rad(sp), 0, 0))
                rot["armR"] = rot["armR"] + V((rad(armsw), 0, 0)); rot["armL"] = rot["armL"] + V((rad(armsw if armsw < 0 else -0.6 * armsw), 0, 0))
                prev = pos.copy()
            else:
                pos = sg["a"] + d * (smooth(u) if style == "stride" else u)
                walked += (pos - prev).length; prev = pos.copy()
                stride, amp, aamp, bob, lean = GAIT.get(style, GAIT["walk"]); s = math.sin(walked / stride * math.pi)
                fade = smooth(min(u, 1 - u) * (t1 - t0) * n / 6) if 0 < u < 1 else 0.0   # legs settle over ~6 frames at both ends
                rot["hipR"] = rot["hipR"] + V((rad(amp) * s * fade, 0, 0)); rot["hipL"] = rot["hipL"] + V((-rad(amp) * s * fade, 0, 0))
                for k_, m_ in (("armR", -1), ("armL", 1)):
                    if k_[-1] in arm: rot[k_] = V((rad(arm[k_[-1]]), rot[k_].y, rot[k_].z))   # a holding arm stays on its prop
                    else: rot[k_] = rot[k_] + V((rad(aamp) * s * m_ * fade, 0, 0))
                lift = bob * abs(s) * fade
                if style == "crawl":   # on hands and knees: legs out behind, body low and level, the free hand on the ground
                    for k_ in ("hipR", "hipL"): rot[k_] = rot[k_] + V((rad(70), 0, 0))
                    if "L" not in arm: rot["armL"] = V((rad(-65 + 12 * s), rot["armL"].y, rot["armL"].z))
                    if "R" not in arm: rot["armR"] = V((rad(-65 - 12 * s), rot["armR"].y, rot["armR"].z))
                    lift -= 0.32
                if style != "crawl": lean *= fade
            if "body" in rot: rot["body"] = rot["body"] + V((rad(lean), 0, 0))   # +x tips the body toward its front (-y)
            tl = ss[-1]["t"][1]; turn = smooth((t - tl) * n / 6) if t > tl else 0.0   # after arriving, turn to the staged look
            dy = (yaw_end - sg["yaw"] + math.pi) % (2 * math.pi) - math.pi
            root.rotation_euler = (0, 0, sg["yaw"] + dy * turn); root.keyframe_insert("rotation_euler", frame=f0 + lf)
            root.location = pos + V((0, 0, lift)); root.keyframe_insert("location", frame=f0 + lf); path.append(pos.copy())
            for k, o in pv.items(): key_rot(o, f0 + lf, tuple(rot[k]))
        return path
    if not (loop or poses or arm): return None
    for lf in range(n):   # in place: a work loop, pose changes, a held-arm angle
        t = lf / max(1, n - 1); rot = pose_at(lf)
        for sd, deg in arm.items(): rot["arm" + sd] = V((rad(deg), rot["arm" + sd].y, rot["arm" + sd].z))
        if loop == "shovel":   # dig, lift, flick: both arms on the shaft, the body bending into it
            c = math.sin(lf / 22 * 2 * math.pi); rot["armR"] = V((rad(-48 + 30 * c), rad(4), 0)); rot["armL"] = V((rad(-62 + 26 * c), rad(-10), 0))
            if "body" in rot: rot["body"] = V((rad(14 + 12 * c), 0, 0))
        elif loop == "knock": rot["armR"] = V((rad(-82 + (12 * math.sin(lf / 5 * 2 * math.pi) if t < 0.7 else 0)), rad(4), 0))
        elif loop == "tip": rot["armR"] = V((rad(-40 - 75 * smooth(t / 0.7)), rad(-25 * smooth(t / 0.7)), 0))
        elif loop == "drop": rot["armR"] = V((rad(-72 + 14 * smooth(t / 0.4)), 0, 0))
        elif loop == "slide": rot["armR"] = V((rad(-55 - 20 * smooth(t / 0.6)), rad(6), 0))
        elif loop == "pull":   # tugging a boot: both arms pull back in bursts
            c = max(0.0, math.sin(lf / 14 * 2 * math.pi)); rot["armR"] = V((rad(-75 + 25 * c), 0, 0)); rot["armL"] = V((rad(-75 + 25 * c), 0, 0))
        elif loop == "write": rot["armR"] = V((rad(-60 + 4 * math.sin(lf / 3)), rad(8 * math.sin(lf / 7)), 0))
        elif loop == "headshake" and "headpivot" in rot: rot["headpivot"] = rot["headpivot"] + V((0, 0, rad(18) * math.sin(lf / 7 * 2 * math.pi) * (1 - t)))
        elif loop == "tremble":   # knees shaking
            for k_, m_ in (("hipR", 1), ("hipL", -1)): rot[k_] = rot[k_] + V((rad(4) * m_ * math.sin(lf * 2.1), 0, 0))
        elif loop == "doze" and "headpivot" in rot: rot["headpivot"] = rot["headpivot"] + V((rad(14) * smooth((t % 0.5) / 0.35), 0, 0))
        elif loop == "fidget":
            rot["armR"] = rot["armR"] + V((rad(10) * math.sin(lf / 13 * 2 * math.pi), 0, 0)); rot["armL"] = rot["armL"] + V((rad(-6) * math.sin(lf / 17 * 2 * math.pi), 0, 0))
        elif loop == "startle":   # the whole body jolts on the sound
            j = smooth(t / 0.12) * (1 - 0.4 * smooth((t - 0.3) / 0.6)); rot["armR"] = rot["armR"] + V((rad(-40) * j, 0, 0)); rot["armL"] = rot["armL"] + V((rad(-40) * j, 0, 0))
        for k, o in pv.items(): key_rot(o, f0 + lf, tuple(rot[k]))
    return None

# ------------------------------------------------------------------ effects (zaiyh: "use effects"): blue sparkles, dust, leaves, fireflies
import bmesh
def glow(name, hexcol, strength):
    return bpy.data.materials.get(name) or W.mat(name, W.hexc(hexcol), 0.5, emit=W.hexc(hexcol), strength=strength)

def blue_events(blue):
    """(local frame, part) where each keyed blue part starts to rise"""
    out = []
    for part, v in (blue or {}).items():
        if not isinstance(v, list): continue
        ks = sorted(v, key=lambda k: k.get("f", 0))
        for a, b in zip(ks, ks[1:]):
            if b["v"] > a["v"] + 0.2: out.append((a["f"], part)); break
    return out

def sparkle_burst(center, f0, t0, n, rad, count=18, seed="s"):
    """glowing blue-white sparks that pop in around `center`, twinkle, drift out and up, and fade (bloom makes them stars)"""
    rng = random.Random(seed); objs = []
    mats = (glow("spark_blue", "#7fb2ff", 14.0), glow("spark_white", "#ffffff", 10.0))
    for k in range(count):
        d = V((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 0.7))).normalized(); r0 = rad * rng.uniform(0.5, 1.1)
        st_ = t0 + rng.randint(0, 6); life = rng.randint(10, 16); ph = rng.uniform(0, 6.3); size = rad * rng.uniform(0.025, 0.05)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=size, location=tuple(center)); o = bpy.context.object
        o.name = "spark"; o.data.materials.append(mats[k % 3 == 0]); objs.append(o)
        for lf in range(n):
            u = (lf - st_) / life
            if 0 <= u <= 1:
                s = math.sin(math.pi * u) * (0.75 + 0.25 * math.sin(lf * 1.9 + ph))
                o.location = center + d * r0 * (1 + 0.5 * u) + V((0, 0, rad * 0.35 * u))
            else: s = 0.001
            o.scale = (max(0.001, s),) * 3
            o.keyframe_insert("scale", frame=f0 + lf); o.keyframe_insert("location", frame=f0 + lf)
    return objs

def specks(name, count, box_size, r, mat_, center, seed):
    """one mesh of many tiny specks (dust, fireflies) scattered in a box around center"""
    rng = random.Random(seed); bm = bmesh.new()
    for _ in range(count):
        m = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r * rng.uniform(0.6, 1.4))
        off = V((rng.uniform(-1, 1) * box_size.x, rng.uniform(-1, 1) * box_size.y, rng.uniform(-1, 1) * box_size.z))
        bmesh.ops.translate(bm, verts=m["verts"], vec=off)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = center; me.materials.append(mat_)
    return o

def ambient_fx(i, st, f0, n):
    """dust in the indoor light; leaves drifting through the square by day, fireflies by night"""
    look = LABELS[i - 1]["look"]; aim, p = st["aim"], st["p"]; dist = max(0.3, (p - aim).length); objs = []
    mid = aim + (p - aim) * 0.45                     # between the lens and the subject, where specks catch the light
    if look.startswith("INTERIOR"):
        o = specks("dust", 55, V((0.7, 0.7, 0.45)) * dist, 0.0013 * dist, glow("dust", "#ffe0b0", 0.7), mid, f"dust{i}")
        for lf in range(n):   # a slow drift and turn, like air moving in a sunbeam
            o.location = mid + V((0.015 * lf * dist / 30, 0.0, 0.008 * math.sin(lf / 20) * dist)); o.rotation_euler = (0, 0, lf * 0.002)
            o.keyframe_insert("location", frame=f0 + lf); o.keyframe_insert("rotation_euler", frame=f0 + lf)
        objs.append(o)
    elif SB.SET.startswith("snow"):   # winter outside: snow falling past the lens (the set's own flakes hang still), no leaves or fireflies
        o = specks("snowfall", 110, V((1.3, 1.3, 1.2)) * dist, 0.004 * dist, glow("snowfall", "#f4f8ff", 1.5), mid, f"sn{i}")
        for lf in range(n):
            o.location = mid + V((0.05 * math.sin(lf / 15) * dist, 0, 0.4 * dist - 0.007 * dist * lf))
            o.keyframe_insert("location", frame=f0 + lf)
        objs.append(o)
    elif look.startswith("NIGHT"):
        o = specks("fireflies", 40, V((1.2, 1.2, 0.6)) * dist, 0.006 * dist, glow("firefly", "#d8ff8a", 9.0), mid, f"ff{i}")
        for lf in range(n):
            o.location = mid + V((0.03 * math.sin(lf / 13) * dist, 0.02 * math.cos(lf / 17) * dist, 0.015 * math.sin(lf / 9) * dist))
            o.keyframe_insert("location", frame=f0 + lf)
        objs.append(o)
    else:   # day and golden hour outside: leaves and petals tumbling across
        rng = random.Random(f"leaf{i}"); cols = [W.mat(f"leaf{c}", W.hexc(c), 0.7) for c in ("#e08a3a", "#e8c44a", "#c9603a", "#f2a0b4")]
        for k in range(16):
            o = W.box("leaf", (0.06 * dist / 3, 0.004, 0.04 * dist / 3), tuple(mid), cols[k % 4], bevel=0); objs.append(o)
            x0 = V((rng.uniform(-1.4, 1.4) * dist, rng.uniform(-1, 1) * dist * 0.6, rng.uniform(0.4, 1.4) * dist * 0.6)); ph = rng.uniform(0, 6.3)
            fall = rng.uniform(0.012, 0.02) * dist; wind = rng.uniform(0.01, 0.02) * dist
            for lf in range(n):
                o.location = mid + x0 + V((wind * lf + 0.08 * dist * math.sin(lf / 7 + ph), 0, -fall * lf))
                o.rotation_euler = (lf * 0.21 + ph, lf * 0.13, lf * 0.17)
                o.keyframe_insert("location", frame=f0 + lf); o.keyframe_insert("rotation_euler", frame=f0 + lf)
    return objs

_DAY = {}
def town_night(on):
    """the square's NIGHT_MOOD shots: moonlit dark-blue sky, a cold moon for the sun, the street lamps lit (the set is golden hour)"""
    scn = bpy.context.scene; bg = scn.world.node_tree.nodes["Background"]; sun = bpy.data.objects.get("sun")
    fog = bpy.data.materials.get("fog"); vol = next((nd for nd in fog.node_tree.nodes if nd.type == "PRINCIPLED_VOLUME"), None) if fog else None
    if not _DAY: _DAY.update(bg=bg.inputs["Strength"].default_value, sun=sun.data.energy if sun else 0, col=tuple(sun.data.color) if sun else None,
                             fog=tuple(vol.inputs["Color"].default_value) if vol else None)
    if vol: vol.inputs["Color"].default_value = (0.35, 0.45, 0.8, 1) if on else _DAY["fog"]   # night haze: blue, not amber
    for o in [o for o in bpy.data.objects if o.name.startswith("lamp_glow")]: bpy.data.objects.remove(o, do_unlink=True)
    if not on:
        bg.inputs["Strength"].default_value = _DAY["bg"]
        if sun: sun.data.energy, sun.data.color = _DAY["sun"], _DAY["col"]
        return
    bg.inputs["Strength"].default_value = 0.06
    if sun: sun.data.energy, sun.data.color = 0.35, (0.55, 0.65, 1.0)
    for x, y in ((-8, -19), (8, -19), (-12, -9), (12, -9), (-16.8, -20.5), (16.8, -20.5)):
        W.light("lamp_glow", "POINT", (x, y, 4.3), W.hexc("#ffb060"), 260, 0.3)

# ------------------------------------------------------------------ the rule's example: a liar puffs up into a blueberry
def has_berry(shot):
    return any(it.get("kind") == "blueberry" for v in shot.get("vfx", []) if v.get("type") == "objects" for it in v.get("items", []))

BERRY_T = 26        # local frame the puff starts (the word "blueberry" lands on 29)
def berry_person(st, f0, n):
    """a townsperson beside the first actor: goes blue, then puffs into a round berry (arms and legs sticking out, head
    on top, a leafy crown), with a wobble. Both face the open square (the key view's side); the actor turns side-on to
    point at the berry, and the shot's camera is moved to hold both"""
    otto = st["made"][0]; U = r6.U; o = otto.location.copy()
    at = o + V((5 * U, 1.5 * U, 0)); camp = (o + at) / 2 + V((0, 10 * U, 0))   # stage side: the barriers are behind them
    otto.rotation_euler.z = math.radians(SB.face_to((o.x, o.y), (at.x, at.y)) + 90); bpy.context.view_layer.update()   # right arm (pointSide) toward the berry
    spec = SB.extra_spec(random.Random("berry")); SB.cast["liar"] = spec
    blue = {"nose": [{"f": BERRY_T - 12, "v": 0}, {"f": BERRY_T - 8, "v": 1}], "face": [{"f": BERRY_T - 10, "v": 0}, {"f": BERRY_T - 2, "v": 1}],
            "arms": [{"f": BERRY_T - 8, "v": 0}, {"f": BERRY_T, "v": 1}]}
    lyaw = SB.face_to((at.x, at.y), (camp.x, camp.y)) + 20
    root = r6.avatar("liar", spec, (at.x, at.y, 0), lyaw, "stand", "nervous", {}, seat_h=None); bpy.context.view_layer.update()
    face_plan(root, "liar", {"faces": [{"f": 0, "v": "nervous"}, {"f": BERRY_T - 10, "v": "awkward"}, {"f": BERRY_T + 1, "v": "shocked"},
                                       {"f": BERRY_T + 16, "v": "panicked"}]}, f0, n, "nervous")
    animate_blue(root, "liar", blue, f0, n)
    pv = pivots(root); body = pv["body"]
    torso = next(c for c in root.children_recursive if c.type == "MESH" and c.name.startswith("torso"))
    tc = sum((torso.matrix_world @ V(c) for c in torso.bound_box), V()) / 8
    R = 2.0 * U; berry, crown, _rim = BERRY.build(tc, R, body)        # scripts/blender/world/berry.py: the detailed model
    parts = BERRY.burst(tc, R, spec["outfit"]["torso"]["color"]); st["extra"].extend(o for _k, o, _r in parts)
    BERRY.animate_burst(parts, tc, R, f0, BERRY_T + 3, n, ground=0.0)
    hp = SB.head_pos(root)
    for lf, part in blue_events(blue): st["extra"].extend(sparkle_burst(hp, f0, lf, n, 1.4 * U, count=12, seed=f"liar{part}"))
    st["extra"].extend(sparkle_burst(tc, f0, BERRY_T + 1, n, 2.8 * U, count=34, seed="berrypop"))   # the big pop
    hd = pv["headpivot"]; h0 = hd.location.copy(); full = [c.scale.copy() for c in crown]

    def puff(lf):   # 0 -> 1 with an overshoot and a settle: 1.18 at +7, 0.94 at +11, 1.0 from +15
        t = lf - BERRY_T
        if t <= 0: return 0.0
        for (a, va), (b, vb) in zip([(0, 0), (7, 1.18), (11, 0.94), (15, 1.0)], [(7, 1.18), (11, 0.94), (15, 1.0), (99, 1.0)]):
            if t <= b: u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return va + (vb - va) * u
        return 1.0
    for lf in range(n):
        s = puff(lf); f = f0 + lf; wob = 0.06 * math.sin(lf * 0.9) * math.exp(-max(0, lf - BERRY_T) / 12) if s else 0
        berry.scale = (max(0.001, s * (1 + wob)), max(0.001, s * (1 - wob)), max(0.001, s * (0.95 - wob))); berry.keyframe_insert("scale", frame=f)
        hd.location = h0 + V((0, 0, 0.5 * U * min(1, s))); hd.keyframe_insert("location", frame=f)   # the head settles into the crown's crater
        cs = max(0.001, min(1, (lf - BERRY_T - 5) / 4)) if lf > BERRY_T + 5 else 0.001
        for c, fs_ in zip(crown, full): c.scale = fs_ * cs; c.keyframe_insert("scale", frame=f)
    up = {"armR": (0, math.radians(80), 0), "armL": (0, math.radians(-80), 0), "hipR": (0, math.radians(18), 0), "hipL": (0, math.radians(-18), 0)}
    for k, r in up.items():   # limbs spring out to the sides as the body rounds
        if k in pv: key_rot(pv[k], f0 + BERRY_T, (0, 0, 0)); key_rot(pv[k], f0 + BERRY_T + 6, r)
    st["made"].append(root)
    ho, hl = SB.head_pos(otto), SB.head_pos(root); aim = (ho + hl) / 2 - V((0, 0, 0.9 * U)); own = SB.names(*st["made"])
    for off in (0, 15, -15, 30, -30):
        p = orbit(camp + V((0, 0, aim.z + 1.2 * U)), aim, off)
        if SB.clear(aim, p, own): break
    st.update(p=p, aim=aim, lens=22, fstop=4.0)

def animate_extra(root, pose, f0, n, rng):
    """background people never freeze (zaiyh: 'look more natural'): walkers walk across the ground with a bob and swing,
    standers shift their weight and glance around, sitters turn their heads, the cheering crowd waves"""
    pv = pivots(root); base = {k: tuple(o.rotation_euler) for k, o in pv.items()}; ph = rng.uniform(0, 6.3)
    def add(k, lf, dx=0.0, dy=0.0, dz=0.0):
        if k in pv: b = base[k]; key_rot(pv[k], f0 + lf, (b[0] + dx, b[1] + dy, b[2] + dz))
    glances = [(g, math.radians(rng.uniform(-28, 28))) for g in sorted(rng.sample(range(0, max(1, n)), min(2, n)))]   # head turns
    def head_yaw(lf):   # hold, turn over 6 frames, hold
        yaw, last = 0.0, 0.0
        for g, tgt in glances:
            if lf >= g: u = min(1.0, (lf - g) / 6); u = u * u * (3 - 2 * u); yaw = last + (tgt - last) * u; last = tgt
        return yaw
    if pose == "shovel":   # a background shoveller: dig, lift, flick
        for lf in range(n):
            c = math.sin(lf / 22 * 2 * math.pi + ph)
            if "armR" in pv: key_rot(pv["armR"], f0 + lf, (math.radians(-48 + 30 * c), math.radians(4), 0))
            if "armL" in pv: key_rot(pv["armL"], f0 + lf, (math.radians(-62 + 26 * c), math.radians(-10), 0))
            if "body" in pv: key_rot(pv["body"], f0 + lf, (math.radians(14 + 12 * c), 0, 0))
        return
    if pose == "walk":
        yaw = root.rotation_euler.z; fwd = V((math.sin(yaw), -math.cos(yaw), 0)); start = root.location.copy()
        speed = rng.uniform(0.028, 0.042); period = rng.uniform(15, 18)
        for lf in range(n):
            s = math.sin(lf / period * 2 * math.pi + ph)
            root.location = start + fwd * speed * lf + V((0, 0, 0.018 * abs(s))); root.keyframe_insert("location", frame=f0 + lf)
            for k, m in (("hipR", 1), ("hipL", -1), ("armR", -0.8), ("armL", 0.8)): add(k, lf, dx=s * math.radians(26) * m)
            add("headpivot", lf, dz=head_yaw(lf) * 0.5)
        return
    for lf in range(n):
        sway = math.sin(lf / 45 * 2 * math.pi + ph)
        if pose == "sit":
            add("body", lf, dx=math.radians(1.2) * sway); add("headpivot", lf, dz=head_yaw(lf), dx=math.radians(2) * sway)
        elif pose in ("wave", "pointUp"):
            w = math.sin(lf / 9 * 2 * math.pi + ph)
            add("armR", lf, dy=math.radians(14) * w); add("body", lf, dy=math.radians(1.5) * sway); add("headpivot", lf, dz=head_yaw(lf) * 0.4)
        else:   # standing: weight shift, a little arm drift, a glance or two
            add("body", lf, dy=math.radians(1.6) * sway); add("armR", lf, dx=math.radians(3) * sway); add("armL", lf, dx=-math.radians(3) * sway)
            add("headpivot", lf, dz=head_yaw(lf))

# ------------------------------------------------------------------ the TV: the mayor live, rendered per frame in a studio
FEED = os.path.abspath(OUT) + "_tv"
def anim_feed(i, fs, f0, n):
    tv = next((ac for ac in fs.get("actors", []) if ac["pos"][0] >= 100), {})
    base = ((tv.get("faces") or [{"v": "neutralTalk"}])[0])["v"]
    m = r6.avatar("tvmayor", SB.cast["mayor"], (400, 0, 0), 0.0, "stand", base, {}, seat_h=None); bpy.context.view_layer.update()
    face_plan(m, "mayor", tv, f0, n, base)
    h = SB.head_pos(m); bg = W.box("feed_bg", (4, 0.1, 4), (400, 1.2, 1.5), W.mat("feed_bg", W.hexc("#6a1f2a"), 0.7), bevel=0)
    cam = W.camera((400.15, -1.6, h.z + 0.1), (400, 0, h.z - 0.15), lens=40, fstop=0)
    key = W.light("feed_key", "AREA", (400.8, -1.4, h.z + 0.8), W.hexc("#fff0dc"), 80, 1.2); key.constraints.new("TRACK_TO").target = cam.constraints[0].target
    d = os.path.join(FEED, f"{i:03d}"); os.makedirs(d, exist_ok=True)
    scn = W.setup(100, cam, res=(480, 360), samples=8); scn.render.use_motion_blur = False
    scn.render.image_settings.file_format = "PNG"; scn.frame_start, scn.frame_end = f0, f0 + n - 1
    for lf in range(n):   # local file numbers 0001.., so the screen's image sequence starts at 1
        scn.frame_set(f0 + lf); scn.render.filepath = os.path.join(d, f"{lf + 1:04d}.png"); bpy.ops.render.render(write_still=True)
    for o in list(m.children_recursive) + [m, bg, key, cam.constraints[0].target, cam]: bpy.data.objects.remove(o, do_unlink=True)
    (c, sz, _) = SB.SCREEN
    bpy.ops.mesh.primitive_plane_add(size=1, location=c, rotation=(math.radians(90), 0, 0)); p = bpy.context.active_object
    p.name = "tvfeed"; p.scale = (sz[0], sz[1], 1)
    mt = bpy.data.materials.new("tvfeed"); mt.use_nodes = True; nt = mt.node_tree; nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 0.75; tx = nt.nodes.new("ShaderNodeTexImage")
    im = bpy.data.images.load(os.path.join(d, "0001.png")); im.source = "SEQUENCE"; tx.image = im
    tx.image_user.frame_start, tx.image_user.frame_duration, tx.image_user.frame_offset = f0, n, 0
    tx.image_user.use_auto_refresh = True
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tx.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs["Emission"], out.inputs["Surface"]); p.data.materials.append(mt)
    return p

# ------------------------------------------------------------------ the camera (lab/camera-old-souls.md)
def ease(kind, t):
    t = min(1.0, max(0.0, t))
    # the reference never parks: a fast start that keeps drifting to the last frame (pure ease-out read as a jump + a still)
    if kind == "glide": return 0.5 * t + 0.5 * (1 - (1 - t) ** 3)
    if kind == "snap": return 0.25 * t + 0.75 * (1 - (1 - t) ** 4)
    if kind == "out3": return 1 - (1 - t) ** 3
    if kind == "out5": return 1 - (1 - t) ** 5
    if kind == "inout": return 0.5 - 0.5 * math.cos(math.pi * t)
    return t

# liars-blue only: from the blue drop to 'my school', and the debate get Dutch angles (shot numbers are per project)
TROUBLE = set(range(22, 63)) | set(range(74, 81)) if PROJ.replace("\\", "/").rstrip("/").endswith("liars-blue") else set()
OVERRIDE = {   # the reveal sequence and the ending, as zaiyh listed them (notes.md, stage 5 must-haves)
    "04_blueberry": dict(move="pull", k=0.3, ease="glide"),       # starts tight, widens as the liar puffs into a berry
    "55_hatch": dict(move="dolly", k=0.7, ease="inout"),          # slow push in, the class noise fades
    "57_goo": dict(move="arc", arc=14, k=0.15, ease="inout"),
    "59_names": dict(move="tilt", tilt=(0.06, -0.02), k=0.08, ease="inout"),
    "60_grandmaline": dict(move="rack", k=0.25, ease="out3"),
    "61_bottom": dict(move="tilt", tilt=(0.05, -0.005), k=0.1, ease="inout"),
    "62_myschool": dict(move="dolly", k=0.9, ease="snap", whip=True, shake=1.4),
    "83_rightone": dict(move="rise", k=0.0, ease="inout"),
}

FEED_LIFT = {"37_neverlie": 0.12}   # QA 2026-12-09: the caption crossed the Mayor's chin on Grandma's TV
FACE_FRONT = {"03_patch"}   # the storyboard had Otto's back here, but the line is about the patch on his nose

def head_box(root):
    """(chin, crown) world points of an avatar's head mesh"""
    bpy.context.view_layer.update()
    for o in root.children_recursive:
        if o.name.startswith("head") and o.type == "MESH":
            pts = [o.matrix_world @ V(c) for c in o.bound_box]; c = sum(pts, V()) / 8
            return V((c.x, c.y, min(p.z for p in pts))), V((c.x, c.y, max(p.z for p in pts)))
    return None

def frame_faces(sid, st):
    """QA 2026-12-09: seated close-ups looked up from below (the ceiling lamp took the frame) and captions crossed chins.
    For close and medium shots of people: the camera at least at the subject's chin height, and the chin above 62 % of the
    frame (the caption baseline is at 71 %). Returns True when the framing changed."""
    if not st["made"] or st["frame"] == "wide" or (sid in OVERRIDE and sid not in FACE_FRONT): return False
    from bpy_extras.object_utils import world_to_camera_view
    p, aim = st["p"].copy(), st["aim"].copy(); d = (aim - p).length
    boxes = [b for b in (head_box(r) for r in st["made"]) if b]
    if not boxes or d < 1e-3: return False
    chin, crown = min(boxes, key=lambda b: ((b[0] + b[1]) / 2 - aim).length)   # the subject: the head nearest the aim
    changed = False
    if p.z < chin.z: p.z = chin.z + 0.25 * (crown.z - chin.z); changed = True    # eye level, not looking up the nose
    scn = bpy.context.scene; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920
    cam = bpy.data.objects.new("probe", bpy.data.cameras.new("probe")); scn.collection.objects.link(cam)
    cam.data.lens = st["lens"]; cam.data.sensor_fit = "AUTO"; cam.rotation_mode = "QUATERNION"
    top = crown + V((0, 0, 0.35 * (crown.z - chin.z)))   # the hair rises above the head mesh
    for _ in range(20):
        cam.location = p; cam.rotation_quaternion = look(p, aim, 0); bpy.context.view_layer.update()
        vc, vt = world_to_camera_view(scn, cam, chin).y, world_to_camera_view(scn, cam, top).y   # 0 bottom, 1 top
        if vc >= 0.38: break
        if vt >= 0.96:                                                      # no room for the hair: back off (QA: hair cut off in 24, 26, 38)
            q = aim + (p - aim) * 1.06
            if not SB.clear(aim, q, SB.names(*st["made"])): break           # a wall behind the camera: keep the framing
            p = q; changed = True
        else: aim = aim - V((0, 0, 0.04 * d)); changed = True               # tilt down: the head rises in the frame
    bpy.data.objects.remove(cam)
    if changed: st.update(p=p, aim=aim); print(f"REFRAME {sid} chin at {vc:.2f} of the height from the bottom", flush=True)
    return changed

def plan(i, sid, st):
    lab = LABELS[i - 1]["camera"]; m = re.search(r"push-in (\d+)", lab); push = int(m.group(1)) / 100 if m else 0.2
    frame = st["frame"]; trouble = i in TROUBLE; sgn = 1 if i % 2 else -1
    pl = dict(whip="whip-in" in lab, shake=0.9 if "shake" in lab else 0.0, roll0=0.0, roll1=0.0, arc=0.0, ease="glide")
    if not st["made"] and not st["feed"]: pl.update(move="truck", k=0.12)   # an empty room: slide across it
    elif frame == "wide": pl.update(move="crane" if i % 2 else "arc", k=0.3, arc=24 * sgn)
    elif frame == "medium": pl.update(move="arc", k=min(0.8, push * 1.5), arc=22 * sgn)
    elif push <= 0.14: pl.update(move="pull", k=0.3)
    elif i % 4 == 2: pl.update(move="arc", k=min(0.8, push * 1.3), arc=18 * sgn)
    else: pl.update(move="dolly", k=min(0.85, max(0.2, push * 1.8)))
    if (pl["shake"] or pl["whip"]) and pl["move"] != "truck": pl.update(ease="snap", k=max(pl["k"], 0.6))
    if trouble and pl["move"] in ("arc", "dolly") and i % 3 != 0: pl.update(roll0=7.0 * sgn, roll1=2.5 * sgn)
    # world building (zaiyh, 2026-12-09): every new place opens on the whole set, and every third close-up keeps the room
    opener = i == 1 or LABELS[i - 2]["set"] != LABELS[i - 1]["set"]
    if opener and LABELS[i - 1]["dur"] >= 0.9 and (st["made"] or st["feed"]):
        pl.update(move="establish", k=0.8 if frame == "wide" else 1.8, lens0=0.5, ease="glide", roll0=0.0, roll1=0.0)   # high and wide, gliding down onto the framing
    elif frame == "close-up" and i % 3 == 1 and not pl["whip"]:
        pl.update(lens0=0.6, lens1=0.6, deep=True)                    # an environmental close-up: the same spot, a wider lens, the set sharp
    pl.update(OVERRIDE.get(sid, {}))
    return pl

def look(pos, aim, roll):
    q = (aim - pos).to_track_quat("-Z", "Y"); return q @ Q((0, 0, 1), math.radians(roll))

def orbit(p, aim, deg):
    r = p - aim; c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return aim + V((r.x * c - r.y * s, r.x * s + r.y * c, r.z))

def safe_k(aim, end, k, own):
    """the farthest start for a dolly from `end` back along the view line that the set lets the camera stand at"""
    d = end - aim; want = d * (1 + k); free = SB.free_len(aim, aim + want, own)
    return max(0.0, min(k, (free - 0.15) / d.length - 1)) if d.length > 1e-4 else 0.0

def safe_arc(aim, end, deg, own):
    for f in (1.0, 0.6, 0.3):
        if SB.clear(aim, orbit(end, aim, deg * f), own): return deg * f
    return 0.0

def camera_track(i, sid, st, f0, n):
    pl = plan(i, sid, st); end, aim = st["p"], st["aim"]; own = SB.names(*st["made"]) if st["made"] else set()
    k = pl["k"]; mv = pl["move"]; rng = random.Random(sid); ph = [rng.uniform(0, 6.3) for _ in range(6)]
    if mv in ("dolly", "arc", "crane", "rack", "tilt", "establish"): k = safe_k(aim, end, k, own)
    arc = safe_arc(aim, end, pl["arc"], own) if mv == "arc" else 0.0
    if st.get("follow"): k, arc = min(k, 0.15), 0.0   # a travelling camera: the walk is the move
    rise = 0.0
    if mv == "establish":   # as high as the set allows above the pulled-back start (ceilings, signs)
        d = end - aim
        for r_ in (0.7, 0.45, 0.25, 0.0):
            if SB.clear(aim, aim + d * (1 + k) + V((0, 0, r_ * d.length * (1 + k))), own): rise = r_; break
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); bpy.context.scene.collection.objects.link(cam)
    L0, L1 = st["lens"] * pl.get("lens0", 1.0), st["lens"] * pl.get("lens1", 1.0)
    cam.data.lens = L0; cam.rotation_mode = "QUATERNION"; cam.data.clip_start = 0.02
    if st["fstop"]:   # deeper focus than the storyboard's, so the set reads as a place; environmental close-ups deepest
        cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = pl.get("fstop", 8.0 if pl.get("deep") else st["fstop"] * 1.6)
    hand = 0.35 if i in TROUBLE else 0.18          # degrees of handheld drift (reference: median jitter ~1 px of 360)
    for lf in range(n):
        t = lf / max(1, n - 1); e = ease(pl["ease"], t); a = aim.copy()
        if mv == "pull": p = aim + (end - aim) * (1 - k * (1 - e))   # starts closer, backs out onto the framing
        elif mv == "rise": p = end + V((0, 0, 0.35 * e * (end - aim).length)); a = aim + V((0, 0, 0.18 * e * (end - aim).length))
        elif mv == "truck":   # sideways across the view, plus a small push
            side = (end - aim).cross(V((0, 0, 1))).normalized() * (end - aim).length
            p = aim + (end - aim) * (1 + 0.1 * (1 - e)) + side * k * (0.5 - e) * (1 if i % 2 else -1)
        elif mv == "crane": p = aim + (end - aim) * (1 + k * (1 - e)) + V((0, 0, -0.3 * (1 - e) * (end - aim).length))
        elif mv == "establish": p = aim + (end - aim) * (1 + k * (1 - e)) + V((0, 0, rise * (1 - e) * (end - aim).length * (1 + k)))
        else: p = aim + (end - aim) * (1 + k * (1 - e))
        if L0 != L1: cam.data.lens = L0 + (L1 - L0) * e; cam.data.keyframe_insert("lens", frame=f0 + lf)
        if mv == "arc": p = orbit(p, aim, arc * (1 - e))
        if st.get("follow"): off = st["follow"][lf] - st["follow"][-1]; p = p + off; a = a + off   # travel with the walker
        if mv == "tilt": dz = pl["tilt"][0] + (pl["tilt"][1] - pl["tilt"][0]) * e; a = aim + V((0, 0, dz)); p = p + V((0, 0, dz))
        roll = pl["roll0"] + (pl["roll1"] - pl["roll0"]) * e
        # handheld drift, a decaying shake on impacts, and a whip-in over the first 5 frames
        yaw = hand * (math.sin(lf * 0.21 + ph[0]) + 0.5 * math.sin(lf * 0.53 + ph[1])); pit = hand * (math.sin(lf * 0.17 + ph[2]) + 0.5 * math.sin(lf * 0.47 + ph[3]))
        if pl["shake"]: s = pl["shake"] * math.exp(-lf / 6); yaw += s * math.sin(lf * 2.3 + ph[4]); pit += s * math.sin(lf * 2.9 + ph[5])
        if pl["whip"] and lf < 5: yaw += 32 * (1 - ease("out3", lf / 5)) * (1 if i % 2 else -1)
        q = look(p, a, roll) @ Q((0, 1, 0), math.radians(yaw)) @ Q((1, 0, 0), math.radians(pit))
        cam.location = p; cam.rotation_quaternion = q
        cam.keyframe_insert("location", frame=f0 + lf); cam.keyframe_insert("rotation_quaternion", frame=f0 + lf)
        if st["fstop"]:
            fd = (a - p).length
            if mv == "rack": fd = fd * (0.45 + 0.55 * ease("out3", min(1, t / 0.45)))   # focus pulls from the goo onto the name
            cam.data.dof.focus_distance = fd; cam.data.dof.keyframe_insert("focus_distance", frame=f0 + lf)
    for fc in (cam.animation_data.action.fcurves if hasattr(cam.animation_data.action, "fcurves") else []):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    return cam, pl

# ------------------------------------------------------------------ the shots of this set
def main():
    done = 0
    for i, shot in enumerate(SB.story["shots"], 1):
        if not SB.mine(shot) or (ONLY and shot["id"] not in ONLY): continue
        fs = FIN[i - 1]; f0, n = OFFS[i - 1], fs["frames"]; SCHED.clear()
        import time; t_stage = time.perf_counter()
        st = SB.stage(i, shot, feed_fn=lambda i_, face, fs=fs, f0=f0, n=n: anim_feed(i_, fs, f0, n))
        fin_actors = {a["character"]: a for a in fs.get("actors", []) if a["pos"][0] < 100}
        for ac, root in zip(st["acs"], st["made"]):
            fa = fin_actors.get(ac["key"]); face_plan(root, ac["key"], fa, f0, n, ac["face"])
            animate_pose(root, fa, f0, n, ac["pose"], ac["seat"] is not None)
            animate_blue(root, ac["key"], (fa or {}).get("blue"), f0, n); animate_walk(root, fa, f0, n)
            trail = animate_act(root, ac.get("act"), f0, n)
            if trail and ac["act"].get("follow"): st["follow"] = trail
        for k, root in enumerate(st["crowd"]):   # extras keep their own mood face, blink, and move like people
            node, _ = face_node(root)
            if node and node.image: face_plan(root, root.name.split(".")[0], None, f0, n, root.get("face") or "neutralTalk")
            animate_extra(root, root.get("pose", "stand"), f0, n, random.Random(f"{shot['id']}{k}"))
        for o in st.get("props", []):   # a trotting dog: across the ground with a bounce
            if o.name.startswith("dog") and o.get("from"):
                a_, b_ = V((o["from"][0], o["from"][1], 0)), o.location.copy()
                for lf in range(n):
                    u = lf / max(1, n - 1); o.location = a_.lerp(b_, u) + V((0, 0, 0.03 * abs(math.sin(lf / 5 * math.pi))))
                    o.keyframe_insert("location", frame=f0 + lf)
        if has_berry(shot) and st["made"]: berry_person(st, f0, n)
        for ac, root in zip(st["acs"], st["made"]):   # sparkles where the blue starts to spread
            for lf, part in blue_events((fin_actors.get(ac["key"]) or {}).get("blue")):
                c = SB.head_pos(root) - (V((0, 0, 1.6 * r6.U)) if part == "arms" else V())
                st["extra"].extend(sparkle_burst(c, f0, lf, n, 1.6 * r6.U, seed=f"{shot['id']}{ac['key']}{part}"))
        st["extra"].extend(ambient_fx(i, st, f0, n))
        if shot["id"] in FACE_FRONT and st["made"]:   # the face has to be seen: camera in front of it, a little to the side
            r0 = st["made"][0]; yw = r0.rotation_euler.z; h = SB.head_pos(r0)
            fwd = V((math.sin(yw), -math.cos(yw), 0)); side = V((math.cos(yw), math.sin(yw), 0))
            st.update(p=h + fwd * 1.6 + side * 0.45 + V((0, 0, 0.1)), aim=h + V((0, 0, 0.05)), lens=35, fstop=2.8)
        if not (shot.get("bl") or {}).get("keep"): frame_faces(shot["id"], st)   # keep: an insert framed on a thing, not a face
        if shot["id"] in FEED_LIFT:   # a face on a TV: tilt down so it sits above the caption (frame_faces only sees real heads)
            st["aim"] = st["aim"] - V((0, 0, FEED_LIFT[shot["id"]] * (st["aim"] - st["p"]).length))
        if DRY:                                  # RV_DRY=1: only list which shots frame_faces changes
            for o in list(bpy.context.scene.objects):
                if o.animation_data: o.animation_data_clear()
            SB.unstage(st, []); continue
        if SB.SET == "townSquare": town_night(LABELS[i - 1]["look"].startswith("NIGHT"))
        cam, pl = camera_track(i, shot["id"], st, f0, n)
        aim_e = bpy.data.objects.new("keyaim", None); bpy.context.scene.collection.objects.link(aim_e); aim_e.location = st["aim"]
        for kl in st["extra"]: kl.constraints.new("TRACK_TO").target = aim_e
        scn = W.setup(SCALE, cam, samples=SAMPLES); scn.render.use_motion_blur = True
        rto = getattr(scn.eevee, "ray_tracing_options", None)
        if rto is not None and hasattr(rto, "resolution_scale"): rto.resolution_scale = TRACE   # reflections/GI at 1/TRACE resolution
        if hasattr(scn.render, "motion_blur_shutter"): scn.render.motion_blur_shutter = 0.5
        scn.render.image_settings.file_format = "JPEG"; scn.render.image_settings.quality = 92
        frames = [f0 + int(n * p) for p in (0.15, 0.5, 0.85)] if STILLS else range(f0, f0 + n)
        import time; t_set = t_ren = 0.0; t_shot = time.perf_counter()
        if STILLS:
            for f in frames:
                t0 = time.perf_counter(); scn.frame_set(f); t1 = time.perf_counter()
                scn.render.filepath = os.path.join(OUT, f"{f:04d}.jpg"); bpy.ops.render.render(write_still=True); t_ren += time.perf_counter() - t1; t_set += t1 - t0
        else:   # the whole shot as one animation render: the engine keeps the scene between frames (stills re-synced it every frame)
            t1 = time.perf_counter(); scn.frame_start, scn.frame_end = f0, f0 + n - 1
            scn.render.filepath = os.path.join(OUT, "####"); scn.render.use_file_extension = True
            bpy.ops.render.render(animation=True); t_ren += time.perf_counter() - t1
        if PROFILE: print(f"PROFILE {shot['id']}: setup {t_shot - t_stage:.1f}s frame_set {t_set:.1f}s render {t_ren:.1f}s for {len(frames)} frames", flush=True)
        print(f"SHOT {i:03d} {shot['id']} frames {f0}-{f0 + n - 1} move {pl['move']} k {pl['k']:.2f}", flush=True); done += 1
        for o in list(scn.objects):   # drop this shot's animation so the next shot starts clean
            if o.animation_data: o.animation_data_clear()
        for mt in bpy.data.materials:
            if mt.node_tree and mt.node_tree.animation_data: mt.node_tree.animation_data_clear()
        SB.unstage(st, [aim_e, cam])
    print("render_video:", SB.SET, "hatch" if SB.HATCH else "", done, "shots")

main()
