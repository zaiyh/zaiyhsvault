"""Classic Roblox R6 rig for the Blender engine: 6 parts at R6 proportions (torso 2x2x1 studs, limbs 1x2x1, round head),
clothes painted as Shirt/Pants textures (shoes painted in, like real Roblox clothing), smooth hair/hat accessories,
and a classic face decal that changes with the emotion. Built from a cast.json entry; front faces -y.
  avatar(key, spec, loc, yaw, pose, face, blue={"nose": 1, ...}, seat_h)  ->  root empty"""
import bpy, bmesh, math
import numpy as np
import wkit as W
import avatar as AV          # faces (FACES, face_image), poses (POSES), mix_hex, load_cast
U, BLUE, load_cast, POSES = AV.U, AV.BLUE, AV.load_cast, AV.POSES

def rgb(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)

class Canvas:                # one face of a part; X, Y in 0..1, Y up (Blender's pixel rows start at the bottom)
    def __init__(s, col, w=128, h=128):
        s.a = np.zeros((h, w, 3), np.float32) + rgb(col); g = np.mgrid[0:h, 0:w].astype(np.float32)
        s.X, s.Y, s.w, s.h = g[1] / (w - 1), g[0] / (h - 1), w, h
    def put(s, m, col): s.a[m] = rgb(col); return s
    def rect(s, x0, y0, x1, y1, col): return s.put((s.X >= x0) & (s.X <= x1) & (s.Y >= y0) & (s.Y <= y1), col)
    def seg(s, x0, y0, x1, y1, th, col):
        dx, dy = x1 - x0, y1 - y0; t = np.clip(((s.X - x0) * dx + (s.Y - y0) * dy) / (dx * dx + dy * dy), 0, 1)
        return s.put(np.hypot(s.X - x0 - t * dx, s.Y - y0 - t * dy) < th, col)
    def disc(s, x, y, r, col): return s.put(np.hypot(s.X - x, s.Y - y) < r, col)
    def image(s, name):      # the painted-clothing look: soft darker edges
        e = np.minimum(np.minimum(s.X, 1 - s.X), np.minimum(s.Y, 1 - s.Y)); a = s.a * (0.8 + 0.2 * np.clip(e / 0.1, 0, 1))[..., None]
        im = bpy.data.images.new(name, s.w, s.h); im.pixels.foreach_set(np.concatenate([a, np.ones((s.h, s.w, 1), np.float32)], 2).ravel()); im.pack()
        return im

_MATS = {}
def imat(name, img):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img; nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.85; b.inputs["Specular IOR Level"].default_value = 0.2   # cloth is matte (zaiyh: "too shiny")
    return m
def cmat(hexcol, rough=0.42):
    if hexcol not in _MATS: _MATS[hexcol] = W.mat("r6" + hexcol, W.hexc(hexcol), rough)
    return _MATS[hexcol]

AXES = {"front": ((0, -1, 0), (1, 0, 0), (0, 0, 1)), "back": ((0, 1, 0), (-1, 0, 0), (0, 0, 1)),
        "left": ((-1, 0, 0), (0, -1, 0), (0, 0, 1)), "right": ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
        "top": ((0, 0, 1), (1, 0, 0), (0, 1, 0)), "bottom": ((0, 0, -1), (1, 0, 0), (0, -1, 0))}
def tbox(name, size, loc, mats, parent):
    """A part with one material per side ('front','back','left','right','top','bottom'), each UV-filled 0..1."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    return _finish(name, bm, size, loc, mats, parent)

def _finish(name, bm, size, loc, mats, parent):
    """Side materials and 0..1 planar UVs on a part centred at its origin; size = its bounding box."""
    uv = bm.loops.layers.uv.new(); order = list(AXES); bm.normal_update()
    for f in bm.faces:
        k = max(order, key=lambda k: f.normal.dot(__import__("mathutils").Vector(AXES[k][0])))
        _, u, v = AXES[k]; su = abs(sum(a * b for a, b in zip(u, size))); sv = abs(sum(a * b for a, b in zip(v, size)))
        f.material_index = order.index(k)
        for l in f.loops: l[uv].uv = (sum(a * b for a, b in zip(u, l.vert.co)) / su + 0.5, sum(a * b for a, b in zip(v, l.vert.co)) / sv + 0.5)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for k in order: me.materials.append(mats[k])
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = loc
    return W._link_parent(o, parent)

def sph(name, r, sc, loc, col, parent, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=r, location=loc, rotation=rot); o = bpy.context.object
    o.name = name; o.scale = sc; bpy.ops.object.shade_smooth(); o.data.materials.append(cmat(col, 0.5)); return W._link_parent(o, parent)
def cone(name, r, d, loc, rot, col, parent):
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=r, depth=d, location=loc, rotation=rot); o = bpy.context.object
    o.name = name; bpy.ops.object.shade_smooth(); o.data.materials.append(cmat(col, 0.5)); return W._link_parent(o, parent)

# ------------------------------------------------------------------ Shirt and Pants textures
def shirt(spec, hand_skin):
    o = spec["outfit"]["torso"]; kind, c = o.get("kind"), o["color"]; c2 = o.get("color2", "#f4f2ee"); gear = spec.get("gear", {})
    dark = AV.mix_hex(c, "#000000", 0.3)
    def pattern(cv, side=False):
        if kind == "stripes":
            n = o.get("bands", 6)
            for k in range(1, n, 2): cv.rect(0, k / n, 1, (k + 1) / n, c2)
        elif kind == "plaid":
            for k in range(4): cv.rect(0, 0.08 + k * 0.25, 1, 0.13 + k * 0.25, c2); cv.rect(0.1 + k * 0.25, 0, 0.15 + k * 0.25, 1, c2)
        elif kind == "sweater":
            for yy in (0.72, 0.36):
                cv.rect(0, yy + 0.08, 1, yy + 0.1, c2); cv.rect(0, yy - 0.1, 1, yy - 0.08, c2)
                cv.put(np.abs(cv.X * 10 % 2 - 1) * 0.1 + np.abs(cv.Y - yy) < 0.05, c2)
            for k in range(8): cv.rect(k / 8, 0, k / 8 + 0.03, 0.07, dark)                   # ribbed hem
        return cv
    F = pattern(Canvas(c, 256, 256))
    if kind == "jacket":
        F.rect(0.36, 0, 0.64, 1, o.get("inner", "#ffffff")); F.rect(0.33, 0, 0.37, 1, o.get("trim", c)); F.rect(0.63, 0, 0.67, 1, o.get("trim", c))
        F.rect(0, 0, 0.33, 0.07, o.get("trim", c)); F.rect(0.67, 0, 1, 0.07, o.get("trim", c))
        F.rect(0.08, 0.18, 0.26, 0.34, dark); F.rect(0.74, 0.18, 0.92, 0.34, dark)                 # pockets
        F.seg(0.2, 1, 0.36, 0.75, 0.025, o.get("trim", c)); F.seg(0.8, 1, 0.64, 0.75, 0.025, o.get("trim", c))
    elif kind == "sweater":
        F.put(np.hypot(F.X - 0.5, (F.Y - 1) * 1.6) < 0.18, c2)                                     # collar
    elif kind == "suit":
        v = (F.Y > 0.38) & (np.abs(F.X - 0.5) < 0.2 * (F.Y - 0.38) / 0.62 + 0.01); F.put(v, o.get("shirt", "#ffffff"))
        F.put(v & (np.abs(F.X - 0.5) < 0.035) & (F.Y < 0.93), o.get("tie", "#d8a838")); F.rect(0.45, 0.88, 0.55, 0.96, o.get("tie", "#d8a838"))
        F.put(np.abs(np.abs(F.X - 0.5) - (0.2 * (F.Y - 0.38) / 0.62 + 0.03)) < 0.025, dark)       # lapel lines
        for yy in (0.3, 0.18): F.disc(0.5, yy, 0.025, dark)
    elif kind == "uniform":   # academy blazer (royals, zaiyh 2026-12-09): lapels, shirt and tie, double buttons, crest pocket, piping
        lap, sh, tie = o.get("lapel", dark), o.get("shirt", "#f2f2f4"), o.get("tie", dark)
        btn, crest, pip = o.get("buttons", "#c8a040"), o.get("crest", "#c8a040"), o.get("piping", o.get("lapel", dark))
        w = 0.15 * (F.Y - 0.5) / 0.5 + 0.012                                                       # the open V at the neck
        v = (F.Y > 0.5) & (np.abs(F.X - 0.5) < w); F.put(v, sh)
        F.put(v & (np.abs(F.X - 0.5) < 0.028) & (F.Y < 0.9), tie); F.rect(0.465, 0.88, 0.535, 0.96, tie)   # tie and knot
        F.put((F.Y > 0.44) & ~v & (np.abs(F.X - 0.5) < w + 0.07), lap)                             # lapels beside the V
        F.put(np.abs(np.abs(F.X - 0.5) - (w + 0.07)) < 0.008, pip)                                 # lapel piping
        F.rect(0.496, 0, 0.504, 0.5, dark)                                                          # front edge
        for yy in (0.38, 0.26, 0.14):
            for xx in (0.42, 0.58): F.disc(xx, yy, 0.022, btn)                                     # double-breasted buttons
        F.rect(0.66, 0.6, 0.88, 0.625, pip)                                                         # breast pocket welt
        F.rect(0.72, 0.66, 0.82, 0.76, crest); F.put(np.hypot(F.X - 0.77, F.Y - 0.66) < 0.05, crest)   # shield crest
        F.disc(0.77, 0.7, 0.022, lap)
        for x0 in (0.07, 0.71): F.rect(x0, 0.2, x0 + 0.22, 0.235, pip)                             # lower pocket flaps
        F.rect(0, 0, 1, 0.03, pip)                                                                  # hem piping
    elif kind == "dress":   # a feminine kitchen dress (royals' Lina, zaiyh 2026-12-09): round collar, neck bow, frilled apron bib
        wh, rib = o.get("apron", "#f6f4ef"), o.get("bow", "#7fa6d6"); edge = AV.mix_hex(wh, "#000000", 0.12)
        F.put((F.Y > 0.3) & (np.abs(F.X - 0.5) < 0.17) & (F.Y < 0.66 + 0.035 * np.cos((F.X - 0.5) * 70)), wh)   # bib, scalloped top
        F.put((F.Y > 0.3) & (np.abs(np.abs(F.X - 0.5) - 0.17) < 0.012) & (F.Y < 0.68), edge)     # bib frill edges
        F.rect(0.08, 0.1, 0.92, 0.17, wh); F.rect(0.08, 0.1, 0.92, 0.112, edge)                   # apron waistband
        F.seg(0.33, 0.66, 0.2, 1.0, 0.018, wh); F.seg(0.67, 0.66, 0.8, 1.0, 0.018, wh)            # apron straps
        F.put(np.hypot((F.X - 0.41) / 1.2, F.Y - 0.98) < 0.1, wh); F.put(np.hypot((F.X - 0.59) / 1.2, F.Y - 0.98) < 0.1, wh)   # round collar
        F.put((np.abs(F.X - 0.5) < 0.09) & (np.abs(F.Y - 0.86) < 0.012 + 0.4 * np.abs(F.X - 0.5)), rib)   # neck bow
        F.disc(0.5, 0.86, 0.018, AV.mix_hex(rib, "#000000", 0.2))
        for yy in (0.55, 0.45, 0.35): F.disc(0.5, yy, 0.012, edge)                               # little bib buttons
    if "sash" in gear:
        F.seg(0.05, 1.05, 0.95, -0.05, 0.075, gear["sash"]["color"]); F.disc(0.7, 0.72, 0.085, gear["sash"].get("rosette", "#ffffff")); F.disc(0.7, 0.72, 0.04, gear["sash"]["color"])
    if "belt" in gear: F.rect(0, 0, 1, 0.08, gear["belt"]); F.rect(0.44, 0, 0.56, 0.08, "#c8a040")
    B = pattern(Canvas(c, 256, 256)); S = pattern(Canvas(c))
    if "belt" in gear: B.rect(0, 0, 1, 0.08, gear["belt"]); S.rect(0, 0, 1, 0.08, gear["belt"])
    if kind == "uniform":   # back seam, collar, hem piping; side seams
        pip = o.get("piping", o.get("lapel", dark)); B.rect(0.497, 0, 0.503, 0.85, dark); B.rect(0.3, 0.9, 0.7, 1, o.get("lapel", dark)); B.rect(0, 0, 1, 0.03, pip)
        S.rect(0.47, 0, 0.53, 1, dark); S.rect(0, 0, 1, 0.03, pip)
    if kind == "dress":   # apron band round the sides and a big bow tied at the back, collar at the back of the neck
        wh = o.get("apron", "#f6f4ef"); B.rect(0, 0.1, 1, 0.17, wh); S.rect(0, 0.1, 1, 0.17, wh)
        for sx in (-1, 1): B.put(np.hypot((B.X - 0.5 - sx * 0.1) / 1.6, B.Y - 0.135) < 0.07, wh)   # bow loops
        B.seg(0.48, 0.12, 0.4, -0.05, 0.025, wh); B.seg(0.52, 0.12, 0.6, -0.05, 0.025, wh)         # bow tails
        B.rect(0.3, 0.93, 0.7, 1, wh)
    torso = {"front": imat("shirtF", F.image("shirtF")), "back": imat("shirtB", B.image("shirtB")), "left": imat("shirtS", S.image("shirtS")),
             "top": cmat(c), "bottom": cmat(spec["outfit"]["legs"]["color"])}; torso["right"] = torso["left"]
    sl = spec["outfit"].get("sleeves", {}); slen = min(sl.get("length", 1.0), 0.86); scol = sl.get("color", c)
    A = Canvas(hand_skin); A.rect(0, 1 - slen, 1, 1, scol)
    if kind == "stripes":
        n = o.get("bands", 6)
        for k in range(1, n, 2): A.put((A.Y > 1 - slen) & (A.Y > k / n) & (A.Y < (k + 1) / n), c2)
    if kind == "jacket": A.rect(0, 1 - slen, 1, 1 - slen + 0.06, o.get("trim", c))
    if kind == "sweater": A.rect(0, 1 - slen, 1, 1 - slen + 0.07, c2)
    if kind == "dress":     # short puffed sleeve with a white frilled cuff
        b = 1 - slen; A.rect(0, b, 1, b + 0.06, o.get("apron", "#f6f4ef")); A.put((A.Y > b - 0.03) & (A.Y < b) & (np.cos(A.X * 40) > 0), o.get("apron", "#f6f4ef"))
    if kind == "uniform":   # cuff with two stripes of piping, and a shirt cuff peeking out
        pip = o.get("piping", o.get("lapel", dark)); b = 1 - slen
        A.rect(0, b, 1, b + 0.03, o.get("shirt", "#f2f2f4")); A.rect(0, b + 0.05, 1, b + 0.07, pip); A.rect(0, b + 0.1, 1, b + 0.115, pip)
    am = imat("sleeve", A.image("sleeve"))
    arm = {k: am for k in ("front", "back", "left", "right")}; arm["top"] = cmat(gear.get("epaulettes", scol)); arm["bottom"] = cmat(hand_skin)
    return torso, arm

def pants(spec, skin):
    L = spec["outfit"]["legs"]; c, style, shoe = L["color"], L.get("style", "pants"), L.get("shoes", "#222222")
    def side(k):
        cv = Canvas(c)
        if style == "shorts": cv.rect(0, 0, 1, 0.5, skin)
        if style == "skirt": cv.rect(0, 0, 1, 0.45, AV.mix_hex(skin, "#ffffff", 0.15)); cv.rect(0, 0.45, 1, 0.5, AV.mix_hex(c, "#ffffff", 0.25))
        if style == "cargo" and k in ("left", "right"): cv.rect(0.2, 0.45, 0.8, 0.65, AV.mix_hex(c, "#000000", 0.2))
        if style == "cargo" and k == "front": cv.rect(0.15, 0.42, 0.85, 0.47, AV.mix_hex(c, "#000000", 0.15))
        top = {"hightop": 0.28, "sneaker": 0.16, "flat": 0.1, "loafer": 0.12, "boot": 0.3}.get(L.get("shoeStyle"), 0.14)
        if style == "dress":     # flared skirt to below the knee with a scalloped hem, the apron down the front, stockings
            hem = 0.42 + 0.025 * np.cos(cv.X * 38); stock = L.get("stockings", "#f2efe8")
            cv.put(cv.Y < hem, stock); cv.put((cv.Y >= hem) & (cv.Y < hem + 0.04), AV.mix_hex(c, "#000000", 0.15))   # hem band
            for k2 in range(1, 4): cv.rect(k2 / 4 - 0.006, 0.47, k2 / 4 + 0.006, 1, AV.mix_hex(c, "#000000", 0.08))   # pleats
            if k == "front" and "apron" in L: cv.put((cv.Y >= hem + 0.08) & (np.abs(cv.X - 0.5) < 0.36), L["apron"])     # optional apron skirt
        if style == "uniform":   # pressed trousers: a crease down the front, a stripe down the outer side
            if k == "front": cv.rect(0.48, top, 0.52, 1, AV.mix_hex(c, "#000000", 0.18))
            if k in ("left", "right"): cv.rect(0.4, top, 0.6, 1, L.get("stripe", AV.mix_hex(c, "#000000", 0.3)))
            if L.get("shoeStyle") == "boot": cv.rect(0, top - 0.03, 1, top, L.get("stripe", "#c8a040"))   # boot cuff
        cv.rect(0, 0, 1, top, shoe)
        if L.get("shoeStyle") in ("sneaker", "hightop"):
            cv.rect(0, 0, 1, 0.035, "#e8e6e0" if shoe != "#f4f2ee" else "#a8a8b0")
            if k == "front":
                for yy in (top - 0.05, top - 0.09): cv.rect(0.35, yy, 0.65, yy + 0.015, "#888890")
        return imat("pants" + k, cv.image("pants" + k))
    m = {k: side(k) for k in ("front", "back", "left", "right")}; m["top"] = cmat(c); m["bottom"] = cmat(shoe); return m

# ------------------------------------------------------------------ real Roblox classic clothing (zaiyh, 2026-12-09)
# A Shirt/Pants template (585x559, from the catalog by ID) is cut into each side of a part, exactly as Roblox maps it.
# Sides are ours (AXES): "left" is -x = the character's right. Boxes: (x, y from the top, w, h) in template pixels.
TPL = {"torso": {"front": (231, 74, 128, 128), "back": (427, 74, 128, 128), "left": (165, 74, 64, 128), "right": (361, 74, 64, 128),
                 "top": (231, 8, 128, 64), "bottom": (231, 204, 128, 64)},
       "R": {"front": (217, 355, 64, 128), "left": (151, 355, 64, 128), "back": (85, 355, 64, 128), "right": (19, 355, 64, 128),
             "top": (217, 289, 64, 64), "bottom": (217, 485, 64, 64)},
       "L": {"front": (308, 355, 64, 128), "right": (374, 355, 64, 128), "back": (440, 355, 64, 128), "left": (506, 355, 64, 128),
             "top": (308, 289, 64, 64), "bottom": (308, 485, 64, 64)}}
_TPL = {}
def _template(path):
    if path not in _TPL:
        im = bpy.data.images.load(os.path.join(ROOT, path)); w, h = im.size
        _TPL[path] = np.array(im.pixels[:], np.float32).reshape(h, w, 4)   # rows from the bottom
    return _TPL[path]
def clothed(name, under, part, files):
    """Per-side materials for `part` ("torso", "R", "L"): the templates in `files` laid in order over the colour `under`."""
    mats = {}
    for side, (x, y, w, h) in TPL[part].items():
        out = np.zeros((h, w, 4), np.float32); out[..., :3] = rgb(under); out[..., 3] = 1
        for f in files:
            a = _template(f); H = a.shape[0]; c = a[H - y - h:H - y, x:x + w]; al = c[..., 3:4]
            out[..., :3] = out[..., :3] * (1 - al) + c[..., :3] * al
        im = bpy.data.images.new(f"{name}_{side}", w, h); im.pixels.foreach_set(out.ravel()); im.pack()
        mats[side] = imat(f"{name}_{side}", im)
    return mats

# ------------------------------------------------------------------ faces drawn the way Roblox face decals look:
# solid black tall oval eyes, thick black brows, thin black line mouths or open black mouths with white teeth.
# Same for every character (no per-character eye shapes); expressions from avatar.FACES (eyes, brows, mouth, extras).
_FIMG = {}
def roblox_face(face, blue_nose=0.0, S=2048):
    key = (face, round(blue_nose, 2))
    if key in _FIMG: return _FIMG[key]
    eyes, brows, mouth, extra = AV.FACES.get(face, AV.FACES["neutralTalk"])
    g = np.mgrid[0:S, 0:S].astype(np.float32); V = g[0] / (S - 1) * 2 - 1; X = g[1] / (S - 1) * 2 - 1   # decal spans 1.4 studs
    img = np.zeros((S, S, 4), np.float32)
    def put(m, col, a=1.0): img[m, :3] = rgb(col); img[m, 3] = a
    def ell(cx, cy, rx, ry): return ((X - cx) / rx) ** 2 + ((V - cy) / ry) ** 2 < 1
    def seg(x0, y0, x1, y1, th):
        dx, dy = x1 - x0, y1 - y0; t = np.clip(((X - x0) * dx + (V - y0) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
        return np.hypot(X - x0 - t * dx, V - y0 - t * dy) < th
    def arc(cx, cy, rx, ry, th, a0, a1):      # ellipse arc, angles in radians (0 = right, pi/2 = up)
        a = np.arctan2((V - cy) / ry, (X - cx) / rx); r = np.hypot((X - cx) / rx, (V - cy) / ry)
        return (np.abs(r - 1) * min(rx, ry) < th) & (a >= a0) & (a <= a1)
    K, WH, RED, LINE = "#050505", "#ffffff", "#c8323c", 0.017
    EX, EY, RX, RY = 0.25, 0.16, 0.055, 0.125            # Roblox eye spacing and size on the head
    for s in (-1, 1):
        x = s * EX
        if eyes in ("oval", "big") or (eyes == "wink" and s < 0):
            k = 1.15 if eyes == "big" else 1.0; put(ell(x, EY, RX * k, RY * k), K)
            put(ell(x - 0.018 * k, EY + 0.05 * k, 0.022 * k, 0.034 * k), WH); put(ell(x + 0.02 * k, EY - 0.05 * k, 0.011 * k, 0.016 * k), WH)   # shiny eyes, as in the reference
        elif eyes == "half":                               # heavy lid: the oval cut flat on top
            put(ell(x, EY - 0.03, RX, RY) & (V < EY + 0.02), K); put(ell(x - 0.015, EY - 0.04, 0.018, 0.026), WH); put(seg(x - 0.08, EY + 0.03, x + 0.08, EY + 0.03, LINE * 0.9), K)
        elif eyes in ("arcs", "wink"): put(arc(x, EY - 0.05, 0.075, 0.08, LINE * 1.2, 0.25, 2.9), K)              # ^ ^
        elif eyes == "closed": put(arc(x, EY + 0.03, 0.075, 0.05, LINE * 1.1, -2.9, -0.25), K)                    # sleeping
        elif eyes == "small": put(ell(x, EY, 0.035, 0.06), K)
        elif eyes == "wide":                               # shocked: white eyes, small black pupils
            put(ell(x, EY, 0.095, 0.15), K); put(ell(x, EY, 0.075, 0.13), WH); put(ell(x, EY - 0.01, 0.03, 0.045), K)
        elif eyes == "stars":
            put(seg(x - 0.09, EY, x + 0.09, EY, 0.03) | seg(x, EY - 0.12, x, EY + 0.12, 0.03) | ell(x, EY, 0.05, 0.06), "#f5c518")
        elif eyes == "hearts":
            put(ell(x - 0.035, EY + 0.02, 0.045, 0.045) | ell(x + 0.035, EY + 0.02, 0.045, 0.045) | seg(x - 0.065, EY, x, EY - 0.09, 0.03) | seg(x + 0.065, EY, x, EY - 0.09, 0.03), "#e8283c")
        elif eyes == "squeeze": put(seg(x - s * 0.07, EY + 0.06, x + s * 0.04, EY, LINE) | seg(x + s * 0.04, EY, x - s * 0.07, EY - 0.06, LINE), K)   # > <
        BY = EY + RY + 0.07
        if brows == "angry": put(seg(x - s * 0.1, BY - 0.04, x + s * 0.06, BY + 0.05, 0.026), K)   # low at the middle
        elif brows == "worried": put(seg(x - s * 0.1, BY + 0.04, x + s * 0.06, BY - 0.03, 0.022), K)   # high at the middle
        elif brows == "raised": put(arc(x, BY - 0.02, 0.085, 0.05, 0.022, 0.5, 2.65), K)
        elif brows == "flat": put(seg(x - 0.08, BY, x + 0.08, BY, 0.022), K)
    MY = -0.2
    if mouth == "smile": put(arc(0, MY + 0.1, 0.2, 0.12, LINE, -2.55, -0.6), K)
    elif mouth in ("bigsmile", "grin", "laugh"):           # open D-shaped mouth, white teeth on top
        h = {"laugh": 0.2, "grin": 0.12, "bigsmile": 0.16}[mouth]; w = 0.24 if mouth == "grin" else 0.2
        m = ell(0, MY + 0.06, w, h) & (V < MY + 0.06); put(m, K); put(m & (V > MY + 0.06 - 0.045), WH)
        if mouth == "grin": put(m & (V < MY + 0.06 - 0.075) & (V > MY + 0.06 - 0.11), WH)
        if mouth == "laugh": put(m & ell(0, MY - 0.11, 0.09, 0.05), RED)
    elif mouth == "talk": put(ell(0, MY, 0.07, 0.055), K); put(ell(0, MY - 0.022, 0.045, 0.022), RED)
    elif mouth == "flat": put(seg(-0.1, MY, 0.1, MY, LINE), K)
    elif mouth == "frown": put(arc(0, MY - 0.12, 0.16, 0.1, LINE, 0.6, 2.55), K)
    elif mouth == "o": put(ell(0, MY, 0.05, 0.06), K)
    elif mouth == "O": put(ell(0, MY - 0.03, 0.1, 0.14), K); put(ell(0, MY - 0.1, 0.06, 0.04), RED)
    elif mouth == "smirk": put(seg(-0.13, MY - 0.01, 0.05, MY - 0.01, LINE) | arc(0.05, MY + 0.06, 0.09, 0.07, LINE, -1.57, -0.15), K)
    elif mouth == "wavy": put((np.abs(V - (MY + 0.025 * np.sin(X * 32))) < LINE) & (np.abs(X) < 0.15), K)
    elif mouth == "teeth":                                 # gritted: black box, white teeth, black gaps
        put((np.abs(X) < 0.17) & (np.abs(V - MY) < 0.065), K); put((np.abs(X) < 0.15) & (np.abs(V - MY) < 0.045), WH)
        for k in (-2, -1, 0, 1, 2): put(seg(k * 0.05, MY - 0.045, k * 0.05, MY + 0.045, 0.008), K)
        put(seg(-0.15, MY, 0.15, MY, 0.007), K)
    elif mouth == "pout": put(arc(0, MY - 0.06, 0.06, 0.05, LINE, 0.4, 2.7), K)
    if "blush" in extra:
        for s in (-1, 1): put(ell(s * 0.4, EY - 0.18, 0.09, 0.04), "#f07a8c", 0.75)
    if "sweat" in extra: put(ell(0.5, EY + 0.12, 0.04, 0.065) | seg(0.5, EY + 0.17, 0.5, EY + 0.24, 0.014), "#8fd4f5")
    if "tear" in extra or "tears" in extra:
        for s in ((-1, 1) if "tears" in extra else (1,)): put((np.abs(X - s * EX) < 0.028) & (V < EY - 0.1) & (V > EY - 0.45), "#8fd4f5", 0.9)
    if blue_nose > 0.02: put(ell(0, -0.03, 0.07, 0.055), BLUE, min(1.0, blue_nose))
    img = img.reshape(S // 2, 2, S // 2, 2, 4).mean((1, 3))  # 2x supersampling: smooth edges
    im = bpy.data.images.new(f"rface_{face}_{key[1]}", S // 2, S // 2, alpha=True); im.pixels.foreach_set(img.ravel()); im.pack()
    _FIMG[key] = im; return im

def touch_face(src, fs, name):
    """A per-character copy of a face decal (cast "face": {"eyeTop": 0-1, the highest the eyes may sit, "lashes": true, "blush": true}):
    finds the eyes (dark ink above the mouth) on whatever expression it is, moves them down (so a long fringe does not hide
    them), adds two lashes at each eye's outer top corner and a soft blush under each eye. royals 2026-12-09."""
    if not any(fs.get(k) for k in ("eyeTop", "lashes", "blush")): return src
    if name in bpy.data.images: return bpy.data.images[name]
    w, h = src.size; a = np.array(src.pixels[:], np.float32).reshape(h, w, 4)      # row 0 is the bottom
    ink = (a[..., 3] > 0.5) & (a[..., :3].mean(-1) < 0.35); rows = np.where(ink.any(1))[0]
    if rows.size == 0: return src
    top, bot = rows.max(), rows.min(); gap = np.where(np.diff(rows) > h * 0.04)[0]    # the blank band between mouth and eyes
    cut = int((rows[gap[-1]] + rows[gap[-1] + 1]) / 2) if gap.size else (top + bot) // 2
    d = int(max(0, top - fs["eyeTop"] * h)) if fs.get("eyeTop") else 0        # eyes top no higher than eyeTop (0-1 from the bottom)
    if d and gap.size:
        d = max(0, min(d, rows[gap[-1] + 1] - rows[gap[-1]] - int(h * 0.04)))          # never onto the mouth
        a[cut - d:h - d] = a[cut:h].copy(); a[h - d:] = 0
    Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
    def put(m, col, al):   # paint over (straight alpha, values as stored in the PNG)
        c = np.array([int(col[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32); a0 = a[m, 3:4]; na = al + a0 * (1 - al)
        a[m, :3] = (c * al + a[m, :3] * a0 * (1 - al)) / np.maximum(na, 1e-6); a[m, 3] = na[:, 0]
    def seg(x0, y0, x1, y1, th):
        dx, dy = x1 - x0, y1 - y0; t = np.clip(((X - x0) * dx + (Y - y0) * dy) / (dx * dx + dy * dy), 0, 1)
        return np.hypot(X - x0 - t * dx, Y - y0 - t * dy) < th
    eye = (a[..., 3] > 0.5) & (a[..., :3].mean(-1) < 0.35) & (Y > cut - d)
    for side in (X < w / 2, X >= w / 2):
        ys, xs = np.where(eye & side)
        if xs.size < 20: continue
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); out = x0 if side[0, 0] else x1; s = -1 if side[0, 0] else 1
        if fs.get("lashes"):   # a lid line over the eye and three lashes flicking outward (up-pointing ones hide in fringes)
            inn = x1 if s < 0 else x0; put(seg(inn - s * w * 0.01, y1 + h * 0.012, out + s * w * 0.02, y1 + h * 0.022, h * 0.008), "#050505", 1.0)
            for ux, uy in ((0.055, 0.0), (0.05, 0.025), (0.035, 0.045)):
                put(seg(out + s * w * 0.02, y1 + h * 0.02, out + s * (0.02 + ux) * w, y1 + h * (0.02 + uy), h * 0.007), "#050505", 1.0)
        if fs.get("blush"):
            put((((X - (x0 + x1) / 2) / (w * 0.07)) ** 2 + ((Y - (y0 - h * 0.05)) / (h * 0.025)) ** 2) < 1, "#f2879a", 0.55)
    im = bpy.data.images.new(name, w, h, alpha=True); im.pixels.foreach_set(a.ravel()); im.pack(); return im

# ------------------------------------------------------------------ head: the classic round head with a face decal projected on the front
def head(spec, face, skin, blue_nose, hc, parent):
    o = dpart("head", "head", None, None, smooth=True)          # the real Roblox head from the user's dummy
    img = face_decal(face, spec.get("faceSet") != "comic"); span = 1.25                          # a Roblox face decal covers the head's front
    if spec.get("faceImage"):   # one fixed face picture for every expression (royals' Lina: the Neko worker's feminine eyes, zaiyh 2026-12-09)
        fp = os.path.join(RBX, spec["faceImage"]); var = os.path.splitext(fp)[0] + "_" + face + ".png"   # an expression variant of the fixed face (make_kit_faces.FIXED)
        img = bpy.data.images.load(var if os.path.exists(var) else fp, check_existing=True); span = spec.get("faceSpan", span)
    elif img is not None and spec.get("face"): img = touch_face(img, spec["face"], spec["_key"] + "_" + face)
    if img is None: img, span = roblox_face(face, blue_nose), 2.3  # fallback: drawn face
    m = bpy.data.materials.new("head_" + spec["_key"]); m.use_nodes = True; nt = m.node_tree; N, Ln = nt.nodes, nt.links; b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.7   # matte, so the face's black stays black
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.vector_type = "POINT"
    mp.inputs["Scale"].default_value = (1 / (span * U),) * 3; mp.inputs["Rotation"].default_value = (-math.pi / 2, 0, 0); mp.inputs["Location"].default_value = (0.5, 0.5, 0)
    # the decal spans 2.3 studs (reference: big, bold faces): Roblox-sized eyes and mouth
    tx = N.new("ShaderNodeTexImage"); tx.image = img; tx.interpolation = "Cubic"; tx.extension = "CLIP"
    sx = N.new("ShaderNodeSeparateXYZ"); lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = 0
    mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = list(W.hexc(skin)) + [1]
    Ln.new(tc.outputs["Object"], mp.inputs["Vector"]); Ln.new(mp.outputs["Vector"], tx.inputs["Vector"]); Ln.new(tc.outputs["Object"], sx.inputs[0])
    Ln.new(sx.outputs["Y"], lt.inputs[0]); Ln.new(lt.outputs[0], mu.inputs[0]); Ln.new(tx.outputs["Alpha"], mu.inputs[1])
    Ln.new(mu.outputs[0], mx.inputs[0]); Ln.new(tx.outputs["Color"], mx.inputs[7]); Ln.new(mx.outputs[2], b.inputs["Base Color"])
    o.data.materials.append(m); return W._link_parent(o, parent)

def hair(style, col, hat, hc, gear, parent):
    z = hc
    if style == "capBack":
        sph("hair", 0.62 * U, (1.02, 1.05, 0.62), (0, 0.1 * U, z + 0.05 * U), col, parent)
        sph("cap", 0.64 * U, (1, 1, 0.6), (0, 0.04 * U, z + 0.28 * U), hat, parent)
        sph("brim", 0.42 * U, (1, 0.85, 0.12), (0, 0.62 * U, z + 0.3 * U), hat, parent)
        if "goggles" in gear:
            for s in (-1, 1): sph("goggle", 0.17 * U, (1, 0.5, 1), (s * 0.24 * U, -0.6 * U, z + 0.48 * U), gear["goggles"], parent)
            sph("strap", 0.645 * U, (1, 1, 0.08), (0, 0.04 * U, z + 0.48 * U), "#3a3030", parent)
    elif style == "wispyBun":
        sph("hair", 0.65 * U, (1, 1, 0.62), (0, 0.08 * U, z + 0.24 * U), col, parent)
        sph("bun", 0.3 * U, (1, 1, 0.9), (0, 0.45 * U, z + 0.62 * U), col, parent)
        for s in (-1, 1): sph("puff", 0.22 * U, (0.8, 1, 1.1), (s * 0.56 * U, 0.15 * U, z + 0.05 * U), col, parent)
    elif style == "slickBack":
        sph("hair", 0.65 * U, (1, 1.08, 0.55), (0, 0.12 * U, z + 0.28 * U), col, parent)
        sph("back", 0.6 * U, (1.02, 0.7, 1), (0, 0.22 * U, z + 0.02 * U), col, parent)
        sph("swoop", 0.4 * U, (1.2, 0.7, 0.45), (0.1 * U, -0.32 * U, z + 0.5 * U), col, parent)
    elif style == "animeMessy":
        sph("hair", 0.66 * U, (1, 1, 0.62), (0, 0.06 * U, z + 0.26 * U), col, parent)
        for k in range(9):
            a = k / 9 * 2 * math.pi; x, y = math.sin(a), -math.cos(a)
            cone("spike", 0.2 * U, 0.55 * U, (x * 0.42 * U, y * 0.42 * U + 0.05 * U, z + 0.55 * U), (y * -0.9, x * 0.9, 0), col, parent)
        sph("fringe", 0.5 * U, (1.1, 0.4, 0.35), (0, -0.42 * U, z + 0.45 * U), col, parent)
    elif style == "bob":
        sph("hair", 0.66 * U, (1, 1, 0.62), (0, 0.06 * U, z + 0.25 * U), col, parent)
        sph("bob", 0.62 * U, (1.1, 0.95, 0.95), (0, 0.16 * U, z - 0.05 * U), col, parent)
        sph("fringe", 0.5 * U, (1.15, 0.35, 0.3), (0, -0.44 * U, z + 0.42 * U), col, parent)

# ------------------------------------------------------------------ the user's Roblox Studio exports (assets/roblox): dummy body, hair, face decals
import os, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
RBX = os.path.join(ROOT, "assets", "roblox")

def read_obj(path, uv=False):
    """{group: (verts, faces)} from an OBJ, Roblox studs; with uv=True, (verts, faces, per-face-corner UVs or None)."""
    V, T, G, UV, cur = [], [], {}, {}, None
    with open(path, errors="ignore") as f:
        for l in f:
            if l.startswith(("o ", "g ")): cur = l[2:].strip()
            elif l.startswith("v "): V.append(tuple(map(float, l.split()[1:4])))
            elif l.startswith("vt "): T.append(tuple(map(float, l.split()[1:3])))
            elif l.startswith("f "):
                cs = [c.split("/") for c in l.split()[1:]]
                G.setdefault(cur, []).append([int(c[0]) for c in cs])
                UV.setdefault(cur, []).append([int(c[1]) if len(c) > 1 and c[1] else 0 for c in cs])
    out = {}
    for g, fs in G.items():
        fs = [[i - 1 if i > 0 else len(V) + i for i in fc] for fc in fs]
        idx = sorted({i for fc in fs for i in fc}); m = {o: n for n, o in enumerate(idx)}
        r = ([V[i] for i in idx], [[m[i] for i in fc] for fc in fs])
        if uv:
            ok = T and all(i for fc in UV[g] for i in fc)
            r += ([[T[i - 1 if i > 0 else len(T) + i] for i in fc] for fc in UV[g]] if ok else None,)
        out[g] = r
    return out

def obj_head(path):
    """The head centre (studs) that roblox_hair.py writes for hair exported worn on an avatar, or None."""
    for l in open(path, errors="ignore"):
        if not l.startswith("#"): return None
        if l.startswith("# head "): return tuple(map(float, l.split()[2:5]))

def rb(p, c):   # Roblox studs (Y up, -Z front, +X = the character's right) -> Blender metres (Z up, -Y front, -X = right)
    return (-(p[0] - c[0]) * U, (p[2] - c[2]) * U, (p[1] - c[1]) * U)

DUMMY_PARTS = {"head": "Dummy1", "torso": "Dummy6", "armR": "Dummy2", "armL": "Dummy3", "legR": "Dummy4", "legL": "Dummy5"}
_DUMMY = {}
def dummy():
    """The user's R6 dummy, in Blender metres, feet at z=0, centred on the torso."""
    if not _DUMMY:
        g = read_obj(os.path.join(RBX, "dummy", "dummy.obj")); t = g[DUMMY_PARTS["torso"]][0]
        c = ((min(v[0] for v in t) + max(v[0] for v in t)) / 2, 0, (min(v[2] for v in t) + max(v[2] for v in t)) / 2)
        for k, n in DUMMY_PARTS.items():
            vs = [rb(v, c) for v in g[n][0]]; lo = [min(v[i] for v in vs) for i in range(3)]; hi = [max(v[i] for v in vs) for i in range(3)]
            _DUMMY[k] = (vs, g[n][1], [(a + b) / 2 for a, b in zip(lo, hi)], [b - a for a, b in zip(lo, hi)])
    return _DUMMY

def dpart(name, part, mats, parent, smooth=False):
    """A body part of the dummy; with mats, skinned with per-side clothing textures."""
    vs, fs, ctr, size = dummy()[part]
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v[i] - ctr[i] for i in range(3)) for v in vs], [], fs); me.validate()
    if smooth: me.shade_smooth()
    if mats is None:
        o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = ctr; return W._link_parent(o, parent)
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    return _finish(name, bm, size, ctr, mats, parent)

_FACEMAP = None
def face_decal(face, kit=True):
    """The Roblox face decal for a story face name, or None: the calm Face Kit 2 faces (faces/kit2, built by
    scripts/roblox/make_kit_faces.py) unless kit=False (cast faceSet "comic"), then the comic decals (faces/map.json)."""
    global _FACEMAP
    if face.startswith("comic:"): face, kit = face[6:], False   # one expressive comic face on a Kit 2 character (Aldric's sneer and rage)
    if kit:
        for f in (face, "neutralTalk"):
            path = os.path.join(RBX, "faces", "kit2", f + ".png")
            if os.path.exists(path): return bpy.data.images.load(path, check_existing=True)
    if _FACEMAP is None:
        p = os.path.join(RBX, "faces", "map.json"); _FACEMAP = json.load(open(p)) if os.path.exists(p) else {}
    f = _FACEMAP.get(face) or _FACEMAP.get("neutralTalk")
    if not f: return None
    path = os.path.join(RBX, "faces", f + ".png")
    return bpy.data.images.load(path, check_existing=True) if os.path.exists(path) else None

def fit_hair(allv):
    """Where the head sits under a loose (not worn) Roblox hair, and which way it faces: the way Studio wears every hair,
    measured on the user's worn export (me/twists_worn.obj; this finds its head to 0.03 studs):
    1. the hollow inside the hair is the head (round from above, 1.2 studs wide and tall): its spot is where that shape
       fits with no hair cutting into it and the most hair hugging it -> left/right and front/back;
    2. the inner roof of the hair rests 0.47 studs above the head centre, and a thin hair's top stays 0.05 above
       the head's top (centre + 0.6) -> height;
    3. the face is the side where the hair stops highest (the back hangs lowest). Returns (centre, quarter turns about Y)."""
    P = np.array(allv, np.float32); P = P[np.linspace(0, len(P) - 1, min(len(P), 4000)).astype(int)]
    lo, hi = P.min(0), P.max(0); mid = (lo + hi) / 2
    def inside(Q, r):   # the Roblox head: a round-topped cylinder, radius and half-height r
        rr = np.hypot(Q[:, 0], Q[:, 2]); edge = (Q[:, 1] > r - 0.15) & (rr > r - 0.15) & (np.hypot(rr - (r - 0.15), Q[:, 1] - (r - 0.15)) > 0.15)
        return (rr < r) & (np.abs(Q[:, 1]) < r) & ~edge
    best, (x, y, z) = -1e9, mid
    for yy in np.arange(hi[1] - 1.4, hi[1] - 0.3, 0.03):
        for xx in np.arange(mid[0] - 0.15, mid[0] + 0.16, 0.03):
            for zz in np.arange(lo[2] + 0.4, hi[2] - 0.39, 0.03):
                Q = P - (xx, yy, zz)
                if ((np.hypot(Q[:, 0], Q[:, 2]) < 0.3) & (Q[:, 1] > 0.4)).sum() < 3: continue   # a hair always covers the top of the head
                s = inside(Q, 0.75).sum() - inside(Q, 0.6).sum() - 25 * inside(Q, 0.57).sum()
                if s > best: best, (x, y, z) = s, (xx, yy, zz)
    def height(P, y):
        roof = P[(np.hypot(P[:, 0] - x, P[:, 2] - z) < 0.25) & (P[:, 1] > y)]
        # thin hair: the head (top +0.6) stays 0.05 under the hair's top
        return min(float(roof[:, 1].min()) - 0.47, float(roof[:, 1].max()) - 0.65) if len(roof) else y
    y = height(P, y); scale, y0 = 1.0, y
    band = P[(P[:, 1] - y > 0.3) & (P[:, 1] - y < 0.5)]   # the cap around the top of the head
    if len(band):
        r = min(np.abs(band[:, 0] - x).max(), np.abs(band[:, 2] - z).max())
        if r < 0.62:   # made for a smaller head: the head would poke through; grow it just enough to cover (never shrink)
            scale = 0.64 / r; P = (P - (x, y, z)) * scale + (x, y, z); y = height(P, y - 0.3)
    top, turns = -1e9, 0
    for k, d in enumerate(((0, -1), (-1, 0), (0, 1), (1, 0))):     # the side that should become the front (-Z)
        side = P[((P[:, 0] - x) * d[0] + (P[:, 2] - z) * d[1]) > 0.45]
        m = side[:, 1].min() if len(side) else hi[1]
        if m > top: top, turns = m, k
    return (x, y, z), turns, scale, y0

_HAIR = {}   # hair files -> (their meshes, where they sit on the head)
def roblox_hair(sets, hc, parent):
    """Hair/hat meshes exported from Studio, fitted on the dummy head (fit_hair).
    sets: [{"files": [...], "color": "#hex", "offset": [x, y, z] studs, "turns": 0-3 to override the facing,
            "alpha": true to cut the mesh out with the texture's transparency}]"""
    for st in sets:
        paths = [os.path.join(RBX, "hair", f) for f in st["files"]]
        hk = tuple(paths)
        if hk not in _HAIR:   # read and fitted once per hair: every shot used to redo it, with the same answer
            parts = [(g, p) for p in paths for g in read_obj(p, uv=True).values()]
            worn = obj_head(paths[0])   # exported worn on an avatar: the head is known, so put it back exactly
            _HAIR[hk] = (parts, (worn, 0, 1.0, worn[1]) if worn else fit_hair([v for (vs, _, _), _ in parts for v in vs]))
        parts, (c, k, s, y0) = _HAIR[hk]; k = st.get("turns", k)
        ox, oy, oz = st.get("offset", (0, 0, 0)); ca, sa = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
        def place(v):   # centre on the head, turn the face to -Z, then into Blender
            x, y, z = (v[0] - c[0]) * s, (v[1] - y0) * s + y0 - c[1], (v[2] - c[2]) * s; x, z = x * ca - z * sa, x * sa + z * ca
            bx, by, bz = rb((x + ox, y + oy, z + oz), (0, 0, 0)); return (bx, by, bz + hc)
        for (vs, fs, uvs), p in parts:
            me = bpy.data.meshes.new("hair"); me.from_pydata([place(v) for v in vs], [], fs); me.shade_smooth()
            tex = os.path.splitext(p)[0] + ".png"
            if uvs and os.path.exists(tex):   # the hair's own texture (its strands), tinted by "color" if given
                lay = me.uv_layers.new(); flat = [u for fc in uvs for u in fc]
                for i, d in enumerate(lay.data): d.uv = flat[i]
                m = bpy.data.materials.new("hairtex"); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes["Principled BSDF"]
                it = nt.nodes.new("ShaderNodeTexImage"); it.image = bpy.data.images.load(tex, check_existing=True)
                bs.inputs["Roughness"].default_value = 0.6; col = it.outputs["Color"]
                if st.get("alpha"): nt.links.new(it.outputs["Alpha"], bs.inputs["Alpha"])   # strand cards cut out by the texture (sky-drill: Big Bro's Kamina hair)
                if st.get("color") and st.get("keepAccents"):   # same recolour as below, baked, but red/yellow parts (goggles, streaks) keep their own paint
                    im = it.image; px = np.array(im.pixels[:], np.float32).reshape(-1, 4)
                    acc = (px[:, 0] - px[:, 2] > 0.12) & (px[:, 3] > 0.5)   # warm pixels: the painted-on accents, not the hair
                    hair_px = px[(px[:, 3] > 0.5) & ~acc]
                    lum = (px[:, :3] ** 2.2) @ np.array([0.2126, 0.7152, 0.0722], np.float32)
                    mean = max(1e-3, float(((hair_px[:, :3] ** 2.2) @ np.array([0.2126, 0.7152, 0.0722], np.float32)).mean()))
                    k = np.maximum(np.sqrt(lum / mean), 0.55)[:, None]; tint = np.array(W.hexc(st["color"])[:3], np.float32)
                    out = px.copy(); out[~acc, :3] = np.clip(k[~acc] * tint, 0, 1) ** (1 / 2.2)   # pixels are sRGB, tint is linear
                    ni = bpy.data.images.new(im.name + "_tint", im.size[0], im.size[1], alpha=True); ni.pixels[:] = out.ravel(); it.image = ni
                elif st.get("color"):   # recolour: keep the strands' light and dark, scaled so their average is exactly "color"
                    px = np.array(it.image.pixels[:], np.float32).reshape(-1, 4); px = px[px[:, 3] > 0.5] if (px[:, 3] > 0.5).any() else px
                    mean = max(1e-3, float(((px[:, :3] ** 2.2) @np.array([0.2126, 0.7152, 0.0722], np.float32)).mean()))
                    bw = nt.nodes.new("ShaderNodeRGBToBW"); nt.links.new(col, bw.inputs[0])
                    sc = nt.nodes.new("ShaderNodeMath"); sc.operation = "MULTIPLY"; sc.inputs[1].default_value = 1 / mean; nt.links.new(bw.outputs[0], sc.inputs[0])
                    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 0.5   # softer: dark patches keep the colour
                    nt.links.new(sc.outputs[0], pw.inputs[0])
                    fl = nt.nodes.new("ShaderNodeMath"); fl.operation = "MAXIMUM"; fl.inputs[1].default_value = 0.55   # near-black texture patches would read as a bald scalp
                    nt.links.new(pw.outputs[0], fl.inputs[0]); sc = fl
                    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 1.0
                    nt.links.new(sc.outputs[0], mx.inputs["A"]); mx.inputs["B"].default_value = list(W.hexc(st["color"])) + [1]; col = mx.outputs["Result"]
                nt.links.new(col, bs.inputs["Base Color"]); me.materials.append(m)
            else: me.materials.append(cmat(st.get("color", "#2a2020"), 0.55))
            me.validate(); o = bpy.data.objects.new("hair", me); bpy.context.scene.collection.objects.link(o)
            W._link_parent(o, parent)
# ------------------------------------------------------------------ the rig
BUILDS = {   # studs: torso width/height, limb width, leg and arm length, head scale
    "classic": dict(tw=2.0, th=2.0, lw=1.0, leg=2.0, arm=2.0, head=1.0),
    "bighead": dict(tw=2.0, th=2.0, lw=1.0, leg=2.0, arm=2.0, head=1.45),
    "slim":    dict(tw=1.7, th=2.0, lw=0.85, leg=2.5, arm=2.2, head=1.15),
    # the old souls reference (zaiyh, 2026-12-09: "our bodies are too big"): same R6 body, a bigger head; zaiyh
    # picked x1.15 from 1.0-1.35 (1.35, the measured 0.75 of the torso's width, was "too big"). Every new cast uses it ("build": "story" in each cast.json character).
    "story":   dict(tw=2.0, th=2.0, lw=1.0, leg=2.0, arm=2.0, head=1.15),
}
def avatar(key, spec, loc=(0, 0, 0), yaw=0.0, pose="stand", face="neutralTalk", blue=None, seat_h=None, build="classic"):
    build = spec.get("build", build)   # a cast entry's own build wins
    spec = dict(spec, _key=key); blue = blue or {}; pz = POSES.get(pose, {}); bd = BUILDS[build] if isinstance(build, str) else build
    def bv(part): v = blue.get(part, 0); return v if isinstance(v, (int, float)) else (v[-1]["v"] if v else 0)
    skin = spec["skin"]
    root = bpy.data.objects.new(key, None); bpy.context.scene.collection.objects.link(root)
    def pivot(name, at, parent=None):
        e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e); e.location = at
        return W._link_parent(e, parent or root)
    ot = spec.get("outfit", {}); st, pt = ot.get("shirtTemplate"), ot.get("pantsTemplate")
    if st or pt:   # real Roblox clothing: shirt over pants on the torso, shirt on the arms, pants on the legs
        hand = AV.mix_hex(skin, BLUE, bv("arms")); both = [f for f in (pt, st) if f]
        torso_m = clothed(key + "_torso", skin, "torso", both)
        arm_m = {s: clothed(f"{key}_arm{s}", hand, s, [st] if st else []) for s in "RL"}
        leg_m = {s: clothed(f"{key}_leg{s}", skin, s, [pt] if pt else []) for s in "RL"}
    else:
        torso_m, a, l = *shirt(spec, AV.mix_hex(skin, BLUE, bv("arms"))), pants(spec, skin)
        arm_m, leg_m = {"R": a, "L": a}, {"R": l, "L": l}
    D = dummy()                                          # every character uses the user's R6 dummy
    hipZ = D["legR"][2][2] + D["legR"][3][2] / 2
    for s, side in ((-1, "R"), (1, "L")):
        c = D["leg" + side][2]; hp = pivot("hip" + side, (c[0], c[1], hipZ))
        dpart("leg" + side, "leg" + side, leg_m[side], hp)
        hp.rotation_euler = (math.radians(pz.get("hips", (0, 0))[0 if s < 0 else 1]), 0, 0)
    body = pivot("body", (0, 0, hipZ))
    dpart("torso", "torso", torso_m, body)
    cape = spec.get("gear", {}).get("cape")
    if cape:   # a short noble cape from the shoulders to the knees, with a trim band and a clasp (royals)
        tc, ts = D["torso"][2], D["torso"][3]; top = tc[2] + ts[2] / 2; ln = ts[2] + 0.55 * D["legR"][3][2]
        cy = tc[1] + ts[1] / 2 + 0.06 * U
        cp = W.box("cape", (ts[0] * 1.08, 0.08 * U, ln), (tc[0], cy, top - ln / 2), cmat(cape["color"]), bevel=0.01); W._link_parent(cp, body)
        tb = W.box("capeTrim", (ts[0] * 1.1, 0.1 * U, 0.12 * U), (tc[0], cy, top - ln + 0.06 * U), cmat(cape.get("trim", "#d8a838")), bevel=0.005); W._link_parent(tb, body)
        cl = W.box("capeCollar", (ts[0] * 1.12, ts[1] * 0.9, 0.16 * U), (tc[0], tc[1] + 0.06 * U, top + 0.02 * U), cmat(cape.get("trim", "#d8a838")), bevel=0.01); W._link_parent(cl, body)
    nd = spec.get("gear", {}).get("neckDrill")
    if nd:   # a tiny drill on a cord round the neck, resting on the chest (sky-drill: Riko)
        tc, ts = D["torso"][2], D["torso"][3]; top = tc[2] + ts[2] / 2; fy = tc[1] - ts[1] / 2 - 0.05 * U
        th = math.atan2(0.32, 0.55); cord = cmat("#2a1e16")
        for s in (-1, 1): W.box("drillCord", (0.04 * U, 0.04 * U, math.hypot(0.32, 0.55) * U), (s * 0.16 * U, fy, top - 0.275 * U), cord, rot=(0, s * th, 0), bevel=0, parent=body)
        sph("drillCollar", 0.12 * U, (1, 1, 0.55), (0, fy - 0.04 * U, top - 0.6 * U), nd.get("collar", "#7a5a2a"), body)
        cone("drill", 0.11 * U, 0.42 * U, (0, fy - 0.04 * U, top - 0.84 * U), (math.pi, 0, 0), nd.get("color", "#b8bcc4"), body)
    for s, side in ((-1, "R"), (1, "L")):
        c, sz = D["arm" + side][2], D["arm" + side][3]
        ap = pivot("arm" + side, (c[0], c[1], c[2] + sz[2] / 2 - 0.25 * U), body)
        dpart("arm" + side, "arm" + side, arm_m[side], ap)
        rx, ry = pz.get(side, (0, 0)); ap.rotation_euler = (math.radians(rx), math.radians(ry), 0)
    hc = D["head"][2][2]; neck = D["torso"][2][2] + D["torso"][3][2] / 2
    hd = pivot("headpivot", (0, 0, neck), body)
    W._link_parent(head(spec, face, AV.mix_hex(skin, BLUE, bv("face")), bv("nose"), hc, None), hd)
    if bv("ears") > 0.05:
        for s in (-1, 1): sph("ear", 0.16 * U, (0.5, 0.8, 1), (s * 0.6 * U, 0.02 * U, hc), AV.mix_hex(skin, BLUE, bv("ears")), hd)
    for s in (-1, 1):
        if "earrings" in spec.get("jewelry", {}): sph("earring", 0.07 * U, (1, 1, 1), (s * 0.62 * U, -0.05 * U, hc - 0.32 * U), spec["jewelry"]["earrings"], hd)
    hs = spec.get("hair", {})
    if hs.get("roblox"):
        roblox_hair(hs["roblox"], hc, hd)
        g = spec.get("gear", {}).get("goggles")
        if g:   # goggles pushed up on the forehead, over the Roblox hair (sky-drill: Big Bro)
            for s in (-1, 1): sph("goggle", 0.17 * U, (1, 0.5, 1), (s * 0.24 * U, -0.64 * U, hc + 0.4 * U), g, hd)
            sph("strap", 0.66 * U, (1, 1, 0.08), (0, 0.0, hc + 0.4 * U), "#3a3030", hd)
        mh = spec.get("gear", {}).get("minerHelmet")
        if mh:   # a miner's hard hat over the hair, with a glowing lamp on the front (sky-drill: diggers)
            sph("helmet", 0.74 * U, (1, 1, 0.62), (0, 0.02 * U, hc + 0.36 * U), mh.get("color", "#c89a30"), hd)
            sph("helmetBrim", 0.82 * U, (1, 1.04, 0.07), (0, 0.0, hc + 0.36 * U), mh.get("color", "#c89a30"), hd)
            sph("lampRim", 0.17 * U, (1, 0.5, 1), (0, -0.74 * U, hc + 0.56 * U), "#3a3634", hd)
            lamp = sph("lamp", 0.12 * U, (1, 0.5, 1), (0, -0.79 * U, hc + 0.56 * U), "#fff4c8", hd)
            lamp.data.materials[0] = W.mat("helmetLamp", tuple(rgb("#fff4c8")), emit=tuple(rgb(mh.get("lamp", "#ffe8a0"))), strength=6.0)
    else: hair(hs.get("style", "bob"), hs.get("color", "#3a2418"), hs.get("hat", hs.get("color")), hc, spec.get("gear", {}), hd)
    hx, hy, hz = pz.get("head", (0, 0, 0)); hd.rotation_euler = (math.radians(hx), math.radians(hy), math.radians(hz)); hd.scale = (bd["head"],) * 3
    if pz.get("spark"):   # a small gray spark held in front of the cupped hands (royals: Lina learning magic, zaiyh 2026-12-10)
        at = (0, -1.7 * U, neck - 1.3 * U); core = W.mat("sparkGray", tuple(rgb("#e8ebf0")), emit=tuple(rgb("#dfe4ec")), strength=7.0)
        s = sph("spark", 0.13 * U, (1, 1, 1), at, "#e8ebf0", body); s.data.materials[0] = core
        for rot, L in (((0, 0, 0), 0.55), ((math.pi / 2, 0, 0), 0.55), ((0, math.pi / 2, 0), 0.55), ((0, math.pi / 4, 0), 0.3), ((0, -math.pi / 4, 0), 0.3)):
            W.box("spark", (0.025 * U, 0.025 * U, L * U), at, core, rot=rot, bevel=0, parent=body)   # a four-point twinkle
        ld = bpy.data.lights.new("sparkL", "POINT"); ld.energy = 12; ld.color = (0.88, 0.9, 0.95); ld.shadow_soft_size = 0.05
        lo = bpy.data.objects.new("sparkL", ld); bpy.context.scene.collection.objects.link(lo); lo.location = at; W._link_parent(lo, body)
    body.rotation_euler = (math.radians(-pz.get("lean", 0)), 0, 0)
    z = loc[2]
    if pz.get("sit"): z += (seat_h if seat_h is not None else 0.5) - hipZ + 0.5 * U
    if pz.get("floor"): z += -hipZ + 0.5 * U
    if pz.get("kneel"):   # on the knees: legs angled back and down, the hips raised so the knees (the legs' ends) rest on the ground
        th = math.radians(abs(pz.get("hips", (pz["kneel"], 0))[0])); Lz, Ly = D["legR"][3][2], D["legR"][3][1]
        z += -hipZ + Lz * math.cos(th) + Ly * math.sin(th) / 2
    root.location = (loc[0], loc[1], z); root.rotation_euler = (0, 0, math.radians(yaw)); root.scale = (spec.get("scale", 1.0),) * 3   # small kids / a tall Big Bro (sky-drill)
    root["base"] = list(loc); root["yaw"] = yaw; root["pose"] = pose; root["seat_h"] = -1.0 if seat_h is None else seat_h; root["spec"] = json.dumps(spec)   # an extra's own skin/hair, so a storyboard can rebuild it with another face   # so a storyboard can restage it
    return root
