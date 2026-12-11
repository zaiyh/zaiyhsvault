"""Roblox-style (R6) avatars for the Blender engine, built from a project's cast.json entry.
Blocky head, torso, arms and legs on pivots (rigid poses), a flat drawn face decal (one of the engine's face names),
blocky hair and clothes, and the film's blue parts (nose, ears, face, arms: 0..1). Front faces -y, like bloxy props.
  avatar(key, spec, loc, yaw_deg, pose, face, blue={"nose": 1, ...})  ->  root empty"""
import bpy, math, os
import numpy as np
import wkit as W

U = 0.28                                   # one stud: legs 2U, torso 2U, head 1.2U  ->  about 1.46 m tall
BLUE = "#4a7ae0"                           # a listener's blue (cast.json *_blue skins)
_M, _IMG = {}, {}
def P(hexcol, rough=0.55):
    if hexcol not in _M: _M[hexcol] = W.mat("av" + hexcol, W.hexc(hexcol), rough)
    return _M[hexcol]
def mix_hex(a, b, t):
    ca, cb = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(ca, cb))

# ------------------------------------------------------------------ faces: classic Roblox decals, drawn with numpy
FACES = {   # eyes, brows, mouth, extras
    "neutralTalk": ("oval", "", "talk", ""), "smug": ("half", "raised", "smirk", ""), "eyesClosedTalk": ("closed", "", "talk", ""),
    "proud": ("arcs", "raised", "bigsmile", ""), "grin": ("oval", "", "grin", ""), "embarrassed": ("small", "worried", "wavy", "blush sweat"),
    "laugh": ("arcs", "", "laugh", ""), "mischief": ("half", "angry", "smirk", ""), "happyArcs": ("arcs", "", "smile", ""),
    "starstruck": ("stars", "raised", "bigsmile", ""), "deadpan": ("half", "flat", "flat", ""), "determined": ("oval", "angry", "flat", ""),
    "surprised": ("wide", "raised", "o", ""), "confused": ("oval", "worried", "wavy", ""), "heartbroken": ("oval", "worried", "frown", "tears"),
    "cheeky": ("wink", "", "grin", ""), "bigHappy": ("big", "raised", "bigsmile", ""), "awkward": ("oval", "worried", "wavy", "sweat"),
    "blank": ("small", "", "flat", ""), "dotSmile": ("small", "", "smile", ""), "sweatSmile": ("arcs", "worried", "smile", "sweat"),
    "worried": ("oval", "worried", "frown", ""), "hopeful": ("big", "worried", "smile", ""), "excited": ("big", "raised", "bigsmile", "blush"),
    "squeeze": ("squeeze", "", "teeth", ""), "panicked": ("wide", "worried", "O", "sweat"), "terrified": ("wide", "worried", "teeth", "sweat"),
    "shocked": ("wide", "raised", "O", ""), "mouthSmall": ("oval", "", "o", ""), "gloomy": ("half", "worried", "frown", ""),
    "angryFrown": ("oval", "angry", "frown", ""), "suspicious": ("half", "angry", "flat", ""), "thinking": ("oval", "raised", "smirk", ""),
    "triumphant": ("arcs", "raised", "grin", ""), "nervous": ("oval", "worried", "wavy", "sweat"), "hollowShock": ("small", "raised", "O", ""),
    "inLove": ("hearts", "", "smile", "blush"), "sternTalk": ("oval", "angry", "talk", ""), "stern": ("oval", "angry", "flat", ""),
    "wink": ("wink", "", "smile", ""), "pout": ("oval", "worried", "pout", ""), "touched": ("arcs", "worried", "smile", "tear"),
    "holdingTears": ("big", "worried", "frown", "tear"), "angryTalk": ("oval", "angry", "teeth", ""), "fuming": ("half", "angry", "teeth", ""),
    "relieved": ("arcs", "", "smile", ""), "sleep": ("closed", "", "o", ""),
    "crying": ("big", "worried", "wavy", "cry blush"), "sick": ("tired", "worried", "frown", "sick sweat"), "sobbing": ("squeeze", "worried", "O", "cry blush"),
}
def face_image(face, spec, blue_nose=0.0, S=512):
    key = (face, spec.get("_key"), round(blue_nose, 2))
    if key in _IMG: return _IMG[key]
    eyes, brows, mouth, extra = FACES.get(face, FACES["neutralTalk"]); fs = spec.get("face", {})
    img = np.zeros((S, S, 4), np.float32); g = np.mgrid[0:S, 0:S].astype(np.float32); V = g[0] / (S - 1) * 2 - 1; X = g[1] / (S - 1) * 2 - 1
    def put(mask, col, a=1.0):
        c = [int(col[i:i + 2], 16) / 255 for i in (1, 3, 5)]; img[mask, :3] = c; img[mask, 3] = a
    def ell(cx, cy, rx, ry): return ((X - cx) / rx) ** 2 + ((V - cy) / ry) ** 2 < 1
    def seg(x0, y0, x1, y1, th):
        dx, dy = x1 - x0, y1 - y0; t = np.clip(((X - x0) * dx + (V - y0) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
        return np.hypot(X - x0 - t * dx, V - y0 - t * dy) < th
    def arc(cx, cy, rx, ry, th, a0, a1):
        r = np.hypot((X - cx) / rx, (V - cy) / ry); a = np.arctan2((V - cy) / ry, (X - cx) / rx)
        return (np.abs(r - 1) < th / rx) & (a >= a0) & (a <= a1)
    K, WH = "#141414", "#ffffff"
    es = fs.get("eyeSize", 1.0); EX, EY = 0.3, 0.16 + fs.get("eyeY", 0) * 2
    tall = 1.25 if fs.get("eyeShape") == "tall" else 0.85 if fs.get("eyeShape") == "wide" else 1.0
    for s in (-1, 1):
        x = s * EX
        if eyes in ("oval", "big", "half") or (eyes == "wink" and s < 0):
            rx, ry = 0.075 * es * (1.25 if eyes == "big" else 1), 0.13 * es * tall * (1.2 if eyes == "big" else 1)
            put(ell(x, EY, rx, ry), K); put(ell(x - rx * 0.3, EY + ry * 0.35, rx * 0.35, ry * 0.25), WH)
            if eyes == "half": img[(V > EY + ry * 0.15) & (np.abs(X - x) < rx * 1.3)] = 0; put(seg(x - rx * 1.3, EY + ry * 0.15, x + rx * 1.3, EY + ry * 0.15, 0.018), K)
        elif eyes == "wink": put(arc(x, EY - 0.04, 0.09, 0.07, 0.022, 0.2, 2.9), K)
        elif eyes == "arcs": put(arc(x, EY - 0.05, 0.1, 0.09, 0.024, 0.15, 3.0), K)
        elif eyes == "closed": put(arc(x, EY + 0.04, 0.1, 0.07, 0.022, -2.9, -0.2), K)
        elif eyes == "small": put(ell(x, EY, 0.04 * es, 0.05 * es), K)
        elif eyes == "tired":   # open but heavy: the upper lid low over the pupil, a lid line, a dull glint
            rx, ry = 0.075 * es, 0.12 * es * tall; put(ell(x, EY, rx, ry), K); img[(V > EY + ry * 0.35) & (np.abs(X - x) < rx * 1.3)] = 0
            put(seg(x - rx * 1.35, EY + ry * 0.38, x + rx * 1.35, EY + ry * 0.3, 0.02), K); put(ell(x - rx * 0.3, EY + ry * 0.05, rx * 0.28, ry * 0.18), "#d8d8d8")
        elif eyes == "wide":
            put(ell(x, EY, 0.13, 0.16), K); put(ell(x, EY, 0.11, 0.14), WH); put(ell(x, EY - 0.01, 0.045, 0.055), K)
        elif eyes == "stars":
            put(seg(x - 0.11, EY, x + 0.11, EY, 0.035) | seg(x, EY - 0.13, x, EY + 0.13, 0.035) | ell(x, EY, 0.06, 0.07), "#f2c230")
        elif eyes == "hearts":
            put(ell(x - 0.04, EY + 0.02, 0.05, 0.05) | ell(x + 0.04, EY + 0.02, 0.05, 0.05) | (seg(x - 0.075, EY + 0.0, x, EY - 0.1, 0.03) | seg(x + 0.075, EY, x, EY - 0.1, 0.03)), "#e0344a")
        elif eyes == "squeeze":
            put(seg(x - s * 0.1, EY + 0.06, x + s * 0.05, EY, 0.02) | seg(x + s * 0.05, EY, x - s * 0.1, EY - 0.06, 0.02), K)
        if fs.get("lashes") and eyes in ("oval", "big", "half"): put(seg(x + s * 0.06, EY + 0.1, x + s * 0.13, EY + 0.17, 0.014), K)
        if brows == "angry": put(seg(x - s * 0.12, EY + 0.25, x + s * 0.06, EY + 0.18, 0.025), K)
        elif brows == "worried": put(seg(x - s * 0.12, EY + 0.18, x + s * 0.06, EY + 0.25, 0.022), K)
        elif brows == "raised": put(arc(x, EY + 0.2, 0.1, 0.06, 0.02, 0.4, 2.7), K)
        elif brows == "flat": put(seg(x - 0.09, EY + 0.2, x + 0.09, EY + 0.2, 0.02), K)
        if fs.get("brows") == "thick" and brows: put(seg(x - 0.1, EY + 0.21, x + 0.08, EY + 0.21, 0.03) if brows == "flat" else np.zeros_like(X, bool), K)
        g_ = spec.get("gear", {}).get("glasses")
        if g_: put(arc(x, EY, 0.15, 0.15, 0.022, -3.2, 3.2), g_);
    if spec.get("gear", {}).get("glasses"): put(seg(-0.15, EY + 0.02, 0.15, EY + 0.02, 0.018), spec["gear"]["glasses"])
    mw, MY = fs.get("mouthWidth", 1.0), -0.3
    if mouth == "smile": put(arc(0, MY + 0.12, 0.2 * mw, 0.14, 0.025, -2.6, -0.55), K)
    elif mouth in ("bigsmile", "laugh", "grin"):
        m = ell(0, MY + 0.04, 0.22 * mw, 0.2 if mouth == "laugh" else 0.16) & (V < MY + 0.04); put(m, K)
        if mouth == "grin": put(m & (V > MY - 0.03), WH)
        else: put(ell(0, MY - 0.11, 0.1 * mw, 0.05) & m, "#d8505a")
    elif mouth == "talk": put(ell(0, MY, 0.08 * mw, 0.06), K); put(ell(0, MY - 0.025, 0.05 * mw, 0.025), "#d8505a")
    elif mouth == "flat": put(seg(-0.12 * mw, MY, 0.12 * mw, MY, 0.022), K)
    elif mouth == "frown": put(arc(0, MY - 0.14, 0.18 * mw, 0.12, 0.024, 0.6, 2.55), K)
    elif mouth == "o": put(ell(0, MY, 0.06, 0.075), K)
    elif mouth == "O": put(ell(0, MY - 0.02, 0.11, 0.15), K); put(ell(0, MY - 0.08, 0.07, 0.05), "#d8505a")
    elif mouth == "smirk": put(seg(-0.12 * mw, MY + 0.01, 0.05, MY - 0.01, 0.022) | arc(0.05, MY + 0.07, 0.09, 0.08, 0.022, -1.6, -0.2), K)
    elif mouth == "wavy": put((np.abs(V - (MY + 0.03 * np.sin(X * 30))) < 0.022) & (np.abs(X) < 0.15 * mw), K)
    elif mouth == "teeth":
        r = (np.abs(X) < 0.17 * mw) & (np.abs(V - MY) < 0.06); put(r, K); put((np.abs(X) < 0.15 * mw) & (np.abs(V - MY) < 0.042), WH)
        for k in (-2, -1, 0, 1, 2): put(seg(k * 0.055 * mw, MY - 0.045, k * 0.055 * mw, MY + 0.045, 0.008), K)
    elif mouth == "pout": put(ell(0, MY, 0.05, 0.04), K)
    if "blush" in extra:
        for s in (-1, 1): put(ell(s * 0.42, EY - 0.17, 0.1, 0.05), "#f08a9a", 0.8)
    if "sweat" in extra: put(ell(0.55, EY + 0.15, 0.04, 0.07) | (seg(0.55, EY + 0.21, 0.55, EY + 0.26, 0.015)), "#9fd8f0")
    if "tear" in extra or "tears" in extra:
        for s in ((-1, 1) if "tears" in extra else (1,)): put((np.abs(X - s * EX) < 0.03) & (V < EY - 0.1) & (V > EY - 0.5), "#9fd8f0", 0.9)
    if "sick" in extra:   # dark bags under the eyes, pale gray-green cheeks
        for s in (-1, 1):
            put(arc(s * EX, EY - 0.02, 0.11, 0.1, 0.026, -2.6, -0.55), "#6a4a5a", 0.75); put(arc(s * EX, EY - 0.06, 0.1, 0.09, 0.018, -2.5, -0.65), "#8a6a7a", 0.5)
            put(ell(s * 0.42, EY - 0.22, 0.11, 0.06), "#a8b098", 0.45)
    if "cry" in extra:   # real crying: wet lower lids, wide wobbling streams down to the chin, a drop at the end, a second glint
        for s in (-1, 1):
            put(arc(s * EX, EY - 0.02, 0.1, 0.12, 0.03, -2.7, -0.45), "#7fc4ec", 0.95)
            put((np.abs(X - s * (EX + 0.02) - 0.012 * np.sin(V * 22)) < 0.045) & (V < EY - 0.11) & (V > EY - 0.6), "#8fd0f2", 0.92)
            put(ell(s * (EX + 0.02), EY - 0.64, 0.055, 0.07), "#8fd0f2", 0.95); put(ell(s * (EX + 0.005), EY - 0.62, 0.018, 0.022), WH)
            if eyes == "big": put(ell(s * EX + 0.03, EY - 0.06, 0.02, 0.02), WH)
    if fs.get("freckles"):
        for s in (-1, 1):
            for dx, dy in ((0, 0), (0.06, -0.03), (-0.05, -0.04)): put(ell(s * 0.36 + dx, EY - 0.17 + dy, 0.018, 0.018), fs["freckles"])
    if blue_nose > 0.02: put(ell(0, -0.07, 0.09, 0.075), BLUE, min(1.0, blue_nose))
    im = bpy.data.images.new(f"face_{face}_{spec.get('_key')}", S, S, alpha=True); im.pixels.foreach_set(img.ravel()); im.pack()
    _IMG[key] = im; return im

def decal(name, img, size, loc, parent):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.name = name; o.scale = (size, size, 1)
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; t = nt.nodes.new("ShaderNodeTexImage"); t.image = img
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"]); b.inputs["Roughness"].default_value = 0.5
    if hasattr(m, "surface_render_method"): m.surface_render_method = "DITHERED"
    o.data.materials.append(m); return W._link_parent(o, parent)

# ------------------------------------------------------------------ poses: shoulder (rx, ry) for R (-x side) and L (+x), hips rx, extras
POSES = {
    "stand": {}, "idle": {},
    "sit": {"hips": (-90, -90), "R": (-25, 8), "L": (-25, -8), "sit": True},
    "sitFloor": {"hips": (-90, -90), "R": (-20, 10), "L": (-20, -10), "floor": True},
    "wave": {"R": (-15, 150), "head": (0, 0, 8)},
    "pointSide": {"R": (0, 90)},
    "pointUp": {"R": (-170, 10)},
    "shrugOut": {"R": (-35, 40), "L": (-35, -40), "head": (0, 10, 0)},
    "reachForward": {"R": (-80, 5), "L": (-80, -5), "lean": 8},
    "presentPlate": {"R": (-65, 10), "L": (-65, -10)},
    "cupHands": {"R": (-50, -30), "L": (-50, 30), "head": (-10, 0, 0)},   # the same, trying before her first spark (roof training)
    "cupSpark": {"R": (-50, -30), "L": (-50, 30), "head": (-10, 0, 0), "spark": True},   # hands low and together, a small gray spark in front, eyes on it (zaiyh: reachForward with a spark looked goofy)
    "handOver": {"R": (-80, 0), "L": (-20, -5)},
    "peek": {"R": (-40, 5), "L": (-40, -5), "lean": 12, "head": (0, -12, 0)},
    "tugForward": {"R": (-60, 5), "L": (-60, -5), "lean": -10},
    "yawnStretch": {"R": (-165, 20), "L": (-165, -20)},
    "walk": {"R": (25, 5), "L": (-25, -5), "hips": (-25, 25)},
    "walkCarry": {"R": (-65, 10), "L": (-65, -10), "hips": (-25, 25)},   # walking with a plate or cake held out
    "sweep": {"R": (-40, 12), "L": (-50, -12)},   # both hands low on a broom handle
    "talkHands": {"R": (-45, 15), "L": (-20, -8)},
    "kneelReach": {"hips": (58, 52), "kneel": 58, "R": (-12, 14), "L": (-118, -14), "lean": 20, "head": (22, 0, -6)},   # dropped to his knees, one arm stretched for the fire, eyes up at it
    "kneelDespair": {"hips": (58, 52), "kneel": 58, "R": (-150, 34), "L": (-150, -34), "lean": 30, "head": (-16, 0, 0)},   # on his knees, hands to his head
    "powerUp": {"R": (-14, 42), "L": (-14, -42), "lean": -8, "head": (16, 0, 0)},   # power exploding: arms flung down and out, chest up, head back (royals rage)
    "sitEat": {"hips": (-90, -90), "R": (-62, 14), "L": (-35, -8), "sit": True, "head": (-6, 0, 0)},
    "sitTalk": {"hips": (-90, -90), "R": (-45, 25), "L": (-25, -8), "sit": True},
    "despair": {"R": (-155, 28), "L": (-155, -28), "lean": 10, "head": (-12, 0, 0)},
}

# ------------------------------------------------------------------ hair and clothes
def hair(style, col, hat, H, root):
    h, z = 1.2 * U, H                                        # head size, head centre height
    def hb(sz, off, c=col, rot=(0, 0, 0)): W.box("hair", (sz[0] * U, sz[1] * U, sz[2] * U), (off[0] * U, off[1] * U, z + off[2] * U), P(c, 0.7), rot=rot, bevel=0.012, parent=root)
    if style == "capBack":
        hb((1.3, 1.3, 0.42), (0, 0, 0.6), hat); hb((0.95, 0.55, 0.1), (0, 0.85, 0.45), hat)          # cap and backward brim
        hb((1.28, 0.3, 0.35), (0, 0.5, 0.25)); hb((0.18, 0.9, 0.4), (-0.6, 0.15, 0.22)); hb((0.18, 0.9, 0.4), (0.6, 0.15, 0.22))
    elif style == "wispyBun":
        hb((1.3, 1.3, 0.35), (0, 0.02, 0.6)); hb((0.16, 1.1, 0.7), (-0.62, 0.1, 0.25)); hb((0.16, 1.1, 0.7), (0.62, 0.1, 0.25))
        hb((1.28, 0.2, 0.9), (0, 0.6, 0.2)); hb((0.5, 0.45, 0.42), (0, 0.5, 0.82), rot=(0.35, 0, 0))           # the bun, low at the back
        for k in range(3): hb((0.12, 0.1, 0.22), (-0.35 + k * 0.35, -0.6, 0.58), rot=(0.3, 0.2 * (k - 1), 0))   # wisps
    elif style == "slickBack":
        hb((1.27, 1.25, 0.32), (0, 0.06, 0.62), rot=(-0.12, 0, 0)); hb((1.27, 0.25, 0.85), (0, 0.6, 0.2))
        hb((0.14, 0.8, 0.45), (-0.62, 0.2, 0.3)); hb((0.14, 0.8, 0.45), (0.62, 0.2, 0.3))
        hb((0.9, 0.35, 0.2), (0.15, -0.5, 0.72), rot=(-0.4, 0, 0.1))                                          # the swoop
    elif style == "animeMessy":
        hb((1.32, 1.3, 0.4), (0, 0.03, 0.6))
        for k, (x, y, rz) in enumerate(((-0.45, -0.4, 0.5), (0, -0.55, 0), (0.45, -0.4, -0.5), (-0.5, 0.3, 0.6), (0.5, 0.3, -0.6), (0, 0.4, 0.1))):
            hb((0.35, 0.35, 0.7), (x, y, 0.85), rot=(-0.5 if y < 0 else 0.5, rz, rz))
        hb((0.16, 0.9, 0.5), (-0.63, 0.15, 0.25)); hb((0.16, 0.9, 0.5), (0.63, 0.15, 0.25))
    elif style == "bob":
        hb((1.3, 1.3, 0.38), (0, 0.02, 0.6)); hb((0.18, 1.2, 1.05), (-0.64, 0.05, 0.08)); hb((0.18, 1.2, 1.05), (0.64, 0.05, 0.08))
        hb((1.3, 0.2, 1.05), (0, 0.6, 0.08)); hb((1.1, 0.15, 0.25), (0, -0.6, 0.48))                          # fringe

def torso_clothes(spec, z0, root):
    o = spec["outfit"]["torso"]; kind, c = o.get("kind"), o["color"]; c2 = o.get("color2", "#f4f2ee")
    fy = -0.5 * U - 0.004; zc = z0 + U
    def fr(w, h, x, z, col, rot=(0, 0, 0), y=fy): W.box("cloth", (w * U, 0.012, h * U), (x * U, y, z), P(col), rot=rot, bevel=0, parent=root)
    if kind == "jacket":
        fr(0.55, 2.0, 0, zc, o.get("inner", "#ffffff")); fr(0.08, 2.0, -0.3, zc, o.get("trim", c)); fr(0.08, 2.0, 0.3, zc, o.get("trim", c))
        fr(2.0, 0.15, 0, z0 + 0.08 * U, o.get("trim", c))
    elif kind == "sweater":   # a knit band of blocky snowflakes, like the reference's jumpers
        for zz in (zc + 0.55 * U, zc - 0.45 * U):
            fr(2.0, 0.08, 0, zz + 0.2 * U, c2); fr(2.0, 0.08, 0, zz - 0.2 * U, c2)
            for k in range(5): fr(0.14, 0.14, -0.8 + k * 0.4, zz, c2, rot=(0, math.radians(45), 0))
        fr(2.0, 0.15, 0, z0 + 0.08 * U, c2)
    elif kind == "suit":
        fr(0.7, 1.2, 0, zc + 0.35 * U, o.get("shirt", "#ffffff")); fr(0.16, 1.1, 0, zc + 0.3 * U, o.get("tie", "#d8a838"), y=fy - 0.004)
        for s in (-1, 1): fr(0.12, 1.4, s * 0.38, zc + 0.25 * U, "#5a1018", rot=(0, s * 0.35, 0), y=fy - 0.002)       # lapels
    elif kind == "stripes":
        for k in range(o.get("bands", 6)):
            zz = z0 + (k + 0.5) * 2 * U / o.get("bands", 6)
            if k % 2: W.box("band", (2.02 * U, 1.02 * U, 2 * U / o.get("bands", 6)), (0, 0, zz), P(c2), bevel=0, parent=root)
    elif kind == "plaid":
        for k in range(4): fr(2.0, 0.07, 0, z0 + (k + 0.5) * 0.5 * U, c2); fr(0.07, 2.0, -0.75 + k * 0.5, zc, c2)
    gear = spec.get("gear", {})
    if "sash" in gear:
        W.box("sash", (0.3 * U, 1.04 * U, 2.6 * U), (0, 0, zc), P(gear["sash"]["color"]), rot=(0, math.radians(-38), 0), bevel=0, parent=root)
        W.cyl("rosette", 0.18 * U, 0.05, (0.45 * U, fy - 0.03, zc + 0.5 * U), P(gear["sash"].get("rosette", "#ffffff")), rot=(math.pi / 2, 0, 0), verts=12, parent=root)
    if "belt" in gear: W.box("belt", (2.04 * U, 1.04 * U, 0.18 * U), (0, 0, z0 + 0.1 * U), P(gear["belt"]), bevel=0, parent=root)

# ------------------------------------------------------------------ the avatar
def avatar(key, spec, loc=(0, 0, 0), yaw=0.0, pose="stand", face="neutralTalk", blue=None, seat_h=None):
    spec = dict(spec, _key=key); blue = blue or {}; pz = POSES.get(pose, {})
    def bv(part): v = blue.get(part, 0); return v if isinstance(v, (int, float)) else (v[-1]["v"] if v else 0)
    skin = spec["skin"]; head_skin = mix_hex(skin, BLUE, bv("face")); hand_skin = mix_hex(skin, BLUE, bv("arms"))
    out, legs = spec["outfit"], spec["outfit"]["legs"]
    root = bpy.data.objects.new(key, None); bpy.context.scene.collection.objects.link(root)
    def pivot(name, at, parent=None):
        e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e); e.location = at
        bpy.context.view_layer.update(); W._link_parent(e, parent or root); bpy.context.view_layer.update(); return e   # refresh, or children land wrong
    # legs
    hipZ = 2 * U
    for s, side in ((-1, "R"), (1, "L")):
        hp = pivot("hip" + side, (s * 0.5 * U, 0, hipZ))
        short = legs.get("style") == "shorts"
        W.box("leg", (0.98 * U, U, (1.1 if short else 2.0) * U), (s * 0.5 * U, 0, hipZ - (0.55 if short else 1.0) * U), P(legs["color"]), bevel=0.01, parent=hp)
        if short: W.box("shin", (0.9 * U, 0.92 * U, 0.9 * U), (s * 0.5 * U, 0, 0.45 * U), P(skin), bevel=0.01, parent=hp)
        W.box("shoe", (1.02 * U, 1.12 * U, 0.3 * U), (s * 0.5 * U, -0.06 * U, 0.15 * U), P(legs.get("shoes", "#222222")), bevel=0.02, parent=hp)
        if legs.get("style") == "cargo": W.box("pocket", (0.05, 0.4 * U, 0.4 * U), (s * 1.0 * U, 0, hipZ - 0.9 * U), P(mix_hex(legs["color"], "#000000", 0.2)), parent=hp)
        rx = pz.get("hips", (0, 0))[0 if s < 0 else 1]; hp.rotation_euler = (math.radians(rx), 0, 0)
    if legs.get("style") == "skirt":
        W.box("skirt", (2.25 * U, 1.25 * U, 1.1 * U), (0, 0, hipZ - 0.45 * U), P(legs["color"]), bevel=0.02, parent=root) if not pz.get("sit") else \
            W.box("skirt", (2.1 * U, 1.6 * U, 0.5 * U), (0, -0.4 * U, hipZ - 0.1 * U), P(legs["color"]), bevel=0.02, parent=root)
    # torso (with a lean pivot at the hips)
    body = pivot("body", (0, 0, hipZ))
    W.box("torso", (2 * U, U, 2 * U), (0, 0, hipZ + U), P(out["torso"]["color"]), bevel=0.012, parent=body)
    torso_clothes(spec, hipZ, body)
    shZ = hipZ + 1.8 * U; sl = out.get("sleeves", {}); slen = sl.get("length", 1.0)
    for s, side in ((-1, "R"), (1, "L")):
        ap = pivot("arm" + side, (s * 1.5 * U, 0, shZ), body)
        top = 2 * U * min(slen, 0.88)
        W.box("sleeve", (0.98 * U, 0.98 * U, top), (s * 1.5 * U, 0, shZ + 0.2 * U - top / 2), P(sl.get("color", out["torso"]["color"])), bevel=0.01, parent=ap)
        W.box("hand", (0.92 * U, 0.92 * U, 2 * U - top), (s * 1.5 * U, 0, shZ + 0.2 * U - top - (2 * U - top) / 2), P(hand_skin), bevel=0.01, parent=ap)
        rx, ry = pz.get(side, (0, s * -4)); ap.rotation_euler = (math.radians(rx), math.radians(ry if s < 0 else ry), 0)
    # head
    hc = hipZ + 2 * U + 0.65 * U
    hd = pivot("head", (0, 0, hipZ + 2 * U), body)
    W.box("neck", (0.5 * U, 0.5 * U, 0.15 * U), (0, 0, hipZ + 2.05 * U), P(skin), bevel=0, parent=hd)
    hb = W.box("head", (1.2 * U, 1.2 * U, 1.2 * U), (0, 0, hc), P(head_skin), bevel=0.32 * U, parent=hd); hb.modifiers["bevel"].segments = 5
    decal("face", face_image(face, spec, bv("nose")), 1.18 * U, (0, -0.6 * U - 0.004, hc - 0.02 * U), hd)
    if bv("ears") > 0.05:
        for s in (-1, 1): W.box("ear", (0.2 * U, 0.3 * U, 0.38 * U), (s * 0.66 * U, 0.05 * U, hc), P(mix_hex(skin, BLUE, bv("ears"))), bevel=0.02, parent=hd)
    hs = spec.get("hair", {}); hair(hs.get("style", "bob"), hs.get("color", "#3a2418"), hs.get("hat", hs.get("color")), hc, hd)
    gear, jw = spec.get("gear", {}), spec.get("jewelry", {})
    if "goggles" in gear:
        for s in (-1, 1): W.cyl("goggle", 0.2 * U, 0.12 * U, (s * 0.28 * U, -0.62 * U, hc + 0.72 * U), P(gear["goggles"], 0.2), rot=(math.pi / 2, 0, 0), verts=12, parent=hd)
    if "earrings" in jw:
        for s in (-1, 1): W.box("earring", (0.12 * U, 0.12 * U, 0.12 * U), (s * 0.66 * U, 0, hc - 0.35 * U), P(jw["earrings"], 0.3), parent=hd)
    hx, hy, hz = pz.get("head", (0, 0, 0)); hd.rotation_euler = (math.radians(hx), math.radians(hy), math.radians(hz))
    body.rotation_euler = (math.radians(-pz.get("lean", 0)), 0, 0)
    # place it
    z = loc[2]
    if pz.get("sit"): z += (seat_h if seat_h is not None else 0.5) - hipZ + 0.5 * U
    if pz.get("floor"): z += -hipZ + 0.5 * U
    root.location = (loc[0], loc[1], z); root.rotation_euler = (0, 0, math.radians(yaw))
    return root

def load_cast(project_dir):
    import json
    return json.load(open(os.path.join(project_dir, "cast.json")))
