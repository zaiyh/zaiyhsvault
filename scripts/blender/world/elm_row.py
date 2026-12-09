"""Elm Row at six o'clock (Grandma Blueberry, art-bible.md sections 1, 5, 7).
Run:  blender -b -P scripts/blender/world/elm_row.py -- <out.png> [scale%]
A narrow, bending street of crooked terraced houses with worn plaster, TV aerials on every roof all pointing up the
hill at the town hall, warm amber windows, three TV-blue windows with blue-drop stickers, washing lines, bunting,
a cat, milk bottles, puddles, and the straight, clean town hall at the top with the mayor's banner and lit window.
Textures and street furniture: CC0 Poly Haven library (scripts/blender/fetch_polyhaven.py)."""
import bpy, math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/elm_row.png")
scn = scene(); rng = random.Random(7)

# ------------------------------------------------------------------ materials (blue stays out of the town: bible section 5)
PASTELS = [hexc(h) for h in ("#e0c4a4", "#cfd0b4", "#e0bab6", "#c4cdbd", "#ead6a8", "#d4b49a", "#c9c0cc", "#e2c890")]
PLASTERS = ["painted_plaster_wall", "worn_plaster_wall", "peeling_painted_wall", "yellow_plaster_02", "red_plaster_weathered"]
M_ROOF = [tmat("roof_clay", "clay_roof_tiles_02", 2.0, tint=hexc("#9a7a6a"), tint_amt=0.3), tmat("roof_slate", "roof_slates_02", 2.0)]
M_TRIM = mat("trim", hexc("#ece2cc"), 0.7, noise=0.15)
DOORS = [tmat(f"door{i}", "distressed_painted_planks", 1.2, tint=hexc(h), tint_amt=0.8) for i, h in enumerate(("#4f6b4a", "#7a2f2a", "#b88a2e", "#5a4a3a"))]
M_STONE = tmat("stone", "old_stone_wall", 1.5)
M_STREET = tmat("cobbles", "cobblestone_floor_04", 1.4, bump=1.2)
M_PAVE = tmat("pavement", "worn_brick_path", 1.6)
M_METAL = mat("metal", hexc("#2d2b2a"), 0.5)
M_WARM = mat("win_warm", hexc("#2a1a10"), 0.4, emit=hexc("#ffb15a"), strength=4.0)
M_WARM_DIM = mat("win_warm_dim", hexc("#2a1a10"), 0.4, emit=hexc("#ff9a48"), strength=1.6)
M_DARK = mat("win_dark", hexc("#1d2228"), 0.12)
M_TV = mat("win_tv", hexc("#0c1430"), 0.3, emit=hexc("#2f5cff"), strength=6.0)           # the mayor's blue
M_DROP = mat("drop", hexc("#1b3cff"), 0.25, emit=hexc("#1b3cff"), strength=1.5)
M_OFFICE = mat("win_office", hexc("#0c1430"), 0.3, emit=hexc("#9fc0ff"), strength=14.0)
M_LAMP = mat("lamp_glass", hexc("#ffd9a0"), 0.3, emit=hexc("#ffc27a"), strength=12.0)
M_PUDDLE = mat("puddle", hexc("#15161a"), 0.03)
M_CAT = mat("cat", hexc("#1c1a1a"), 0.7)
M_MILK = mat("milk", hexc("#f4f1ea"), 0.15)
CLOTHS = [mat(f"cloth{i}", hexc(h), 0.9) for i, h in enumerate(("#e9e2d0", "#d98c7a", "#e8c46a", "#9fb48a", "#e8b4bc"))]

# ------------------------------------------------------------------ the street
STREET_W, LEN = 7.0, 64.0
curve = lambda y: 0.0025 * (y - 8) ** 2 * (1 if y > 8 else 0)
bpy.ops.mesh.primitive_plane_add(size=1, location=(4, LEN / 2, 0)); st = bpy.context.object; st.scale = (40, LEN + 40, 1); bpy.ops.object.transform_apply(scale=True); st.data.materials.append(M_STREET)
for side in (-1, 1):
    for y in np.arange(-4, LEN, 2.0):
        box("kerb", (0.35, 2.02, 0.18), (curve(y) + side * (STREET_W / 2), y + 1, 0.09), M_STONE, bevel=0.03)
        box("pavement", (1.6, 2.02, 0.14), (curve(y) + side * (STREET_W / 2 + 0.95), y + 1, 0.07), M_PAVE, bevel=0.02)
for (px, py, r) in ((0.6, -1.5, 1.3), (-1.4, 6.0, 0.9), (1.0, 14.0, 1.1)):   # puddles catch the windows and the tower
    p = cyl("puddle", r, 0.01, (px, py, 0.012), M_PUDDLE, verts=24); p.scale = (1.0, 1.6, 1)

FRONTS = []   # (side, y, z, street-face x) of upper windows, for washing lines and bunting

def house(side, y, w, tv):
    floors = rng.choice((2, 2, 3, 3, 4)); H = floors * 3.0 + rng.uniform(-0.4, 0.8); D = 7.0
    x0 = curve(y + w / 2) + side * (STREET_W / 2 + 1.75 + D / 2)
    lean = math.radians(rng.uniform(-3.5, 3.5)); twist = math.radians(rng.uniform(-3.0, 3.0))
    root = bpy.data.objects.new("house", None); scn.collection.objects.link(root)
    root.location = (x0, y + w / 2, 0); root.rotation_euler = (lean * 0.4, lean * side, twist)
    wall = tmat("wall", rng.choice(PLASTERS), 2.5, tint=rng.choice(PASTELS), tint_amt=0.55)
    box("body", (D, w, H), (x0, y + w / 2, H / 2), wall, bevel=0.06, parent=root)
    fx = x0 - side * (D / 2)
    box("plinth", (0.25, w + 0.02, 0.7), (fx - side * 0.06, y + w / 2, 0.35), M_STONE, parent=root)
    box("cornice", (0.35, w + 0.2, 0.22), (fx - side * 0.08, y + w / 2, H - 0.1), M_TRIM, parent=root)
    roof_h = rng.uniform(2.2, 3.6)
    prism("roof", D + 0.9, w + 0.5, roof_h, (x0, y + w / 2, H), rng.choice(M_ROOF), parent=root)
    cols = max(1, int(w // 2.3)); tv_left = tv
    for fl in range(floors):
        for c in range(cols):
            cy = y + (c + 0.5) * w / cols
            if fl == 0 and c == 0:
                box("door", (0.12, 1.1, 2.2), (fx - side * 0.02, cy, 1.15), rng.choice(DOORS), parent=root)
                box("step", (0.6, 1.4, 0.2), (fx - side * 0.3, cy, 0.1), M_STONE, parent=root)
                for k in range(rng.choice((0, 1, 2, 2))):   # milk bottles on the step
                    cyl("milk", 0.055, 0.24, (fx - side * 0.42, cy + 0.42 + k * 0.13, 0.32), M_MILK, parent=root)
                continue
            roll = rng.random()
            glass = M_TV if (fl == 1 and tv_left) else M_WARM if roll < 0.55 else M_WARM_DIM if roll < 0.72 else M_DARK
            tv_left = tv_left and glass is not M_TV
            wz = fl * 3.0 + 1.65; ww, wh = 1.05, 1.5
            box("frame", (0.16, ww + 0.25, wh + 0.25), (fx - side * 0.03, cy, wz), M_TRIM, parent=root)
            box("glass", (0.06, ww, wh), (fx - side * 0.09, cy, wz), glass, bevel=0, parent=root)
            box("mullion", (0.1, 0.07, wh), (fx - side * 0.12, cy, wz), M_TRIM, bevel=0, parent=root)
            box("transom", (0.1, ww, 0.07), (fx - side * 0.12, cy, wz + wh * 0.15), M_TRIM, bevel=0, parent=root)
            box("sill", (0.4, ww + 0.4, 0.12), (fx - side * 0.15, cy, wz - wh / 2 - 0.12), M_TRIM, parent=root)
            if rng.random() < 0.4:
                box("shutter", (0.08, 0.55, wh), (fx - side * 0.12, cy + (ww / 2 + 0.33) * rng.choice((-1, 1)), wz), rng.choice(DOORS), parent=root)
            if glass is M_TV:
                # the membership badge: a blue drop sticker in the corner of the TV window, and the cold spill below
                drop_mesh("sticker", 0.26, (fx - side * 0.14, cy + side * 0.32, wz - 0.48), M_DROP, rot=(0, 0, math.radians(90)))
                light("tvspill", "AREA", (fx - side * 0.5, cy, wz), hexc("#3f6dff"), 60, 1.0, (0, math.radians(90 * side), 0))
            if fl >= 1: FRONTS.append((side, cy, wz + 0.9, fx - side * 0.2))
    cx = x0 + side * rng.uniform(0.5, 2.0); cyy = y + rng.uniform(0.6, w - 0.6)
    box("chimney", (0.8, 0.8, 2.2), (cx, cyy, H + roof_h * 0.55), M_STONE, parent=root)
    # the TV aerial: every one turned the same way, toward the tower (bible section 7)
    ax, ay, az = x0 - side * 0.8, y + w * rng.uniform(0.3, 0.7), H + roof_h
    cyl("mast", 0.03, 2.2, (ax, ay, az + 1.0), M_METAL, parent=root)
    for k, ln in enumerate((1.6, 1.3, 1.0, 0.7)):
        cyl("element", 0.018, ln, (ax, ay, az + 1.4 + k * 0.22), M_METAL, rot=(0, math.radians(90), 0), parent=root)
    if rng.random() < 0.35:   # a window box of flowers
        box("flowerbox", (0.35, 1.2, 0.3), (fx - side * 0.25, y + w / 2 + 0.6, 4.45), DOORS[3], parent=root)
        for k in range(5): cyl("flower", 0.09, 0.2, (fx - side * 0.25, y + w / 2 + 0.15 + k * 0.22, 4.7), rng.choice(CLOTHS), verts=8, parent=root)
    return x0, H

TV_SET = {(-1, 3), (1, 2), (-1, 6)}           # three TV-blue houses, no more (bible: blue used sparingly)
for side in (-1, 1):
    y, i = -6.0, 0
    while y < LEN - 6:
        w = rng.uniform(4.2, 6.2); house(side, y, w, (side, i) in TV_SET); y += w + rng.uniform(0.0, 0.25); i += 1

# ------------------------------------------------------------------ life across the street: washing lines and bunting
def line_across(y, z, sag, items, mats, kind):
    xl, xr = curve(y) - (STREET_W / 2 + 1.6), curve(y) + (STREET_W / 2 + 1.6); n = 24
    pts = [(xl + (xr - xl) * t, y, z - sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, n)]
    for a, b in zip(pts, pts[1:]):
        mid = [(p + q) / 2 for p, q in zip(a, b)]; ln = math.dist(a, b); ang = math.atan2(b[2] - a[2], b[0] - a[0])
        cyl("rope", 0.012, ln, mid, M_METAL, rot=(0, math.pi / 2 - ang, 0), verts=6)
    for k in range(items):
        t = (k + 0.7) / (items + 0.4); x = xl + (xr - xl) * t; zz = z - sag * 4 * t * (1 - t)
        m = mats[k % len(mats)]
        if kind == "wash": box("wash", (rng.uniform(0.5, 0.8), 0.03, rng.uniform(0.6, 1.0)), (x, y, zz - 0.45), m, bevel=0.01)
        else: prism("flag", 0.28, 0.02, -0.34, (x, y, zz), m, rot_z=0)
line_across(16.0, 9.6, 0.7, 6, CLOTHS, "wash")
line_across(30.0, 10.2, 0.8, 5, CLOTHS[::-1], "wash")
line_across(24.0, 11.4, 0.5, 16, [CLOTHS[1], CLOTHS[2], CLOTHS[0]], "flag")

# a cat on a sill, near the camera (a detail that rewards a second look)
cx, cy, cz = -STREET_W / 2 - 1.75 - 0.05, 2.8, 4.65
box("cat_body", (0.22, 0.5, 0.22), (cx, cy, cz), M_CAT, bevel=0.05); box("cat_head", (0.2, 0.2, 0.19), (cx, cy - 0.3, cz + 0.12), M_CAT, bevel=0.04)
for e in (-0.06, 0.06): prism("ear", 0.07, 0.05, 0.09, (cx + e, cy - 0.3, cz + 0.21), M_CAT)
cyl("tail", 0.03, 0.5, (cx, cy + 0.3, cz - 0.2), M_CAT, rot=(math.radians(15), 0, 0), verts=6)

# street lamps (library model, with a warm light in the lantern)
for i, y in enumerate(np.arange(2, LEN - 8, 11.0)):
    side = 1 if i % 2 else -1; lx = curve(y) + side * (STREET_W / 2 + 0.5)
    m = model("street_lamp_01", (lx, y, 0.14), rot_z=math.radians(90 if side < 0 else -90), height=4.6)
    if m is None: cyl("post", 0.08, 4.2, (lx, y, 2.1), M_METAL); box("lamp", (0.45, 0.45, 0.6), (lx, y, 4.45), M_LAMP, bevel=0.05)
    light("lamp", "POINT", (lx - side * 0.4, y, 4.3), hexc("#ffc27a"), 900, 0.3)
model("painted_wooden_bench", (-STREET_W / 2 - 0.9, 0.5, 0.14), rot_z=math.radians(90), height=0.95)   # foreground
model("planter_box_01", (STREET_W / 2 + 1.0, 4.5, 0.14), height=0.7)
model("wooden_crate_01", (-STREET_W / 2 - 1.1, 8.0, 0.14), rot_z=0.4, height=0.5)

# ------------------------------------------------------------------ the town hall: the only straight, clean building
HY = LEN + 2; hx = curve(HY)
hall = tmat("hall", "white_sandstone_bricks", 3.0, tint=hexc("#f2ede4"), tint_amt=0.3)
box("hall", (26, 10, 14), (hx, HY, 7), hall, bevel=0.1)
box("hall_cornice", (27, 10.6, 0.8), (hx, HY, 14.2), M_TRIM)
for i in range(6): box("column", (1.0, 1.0, 9), (hx - 10 + i * 4, HY - 5.6, 4.5), M_TRIM, bevel=0.08)
box("tower", (7, 7, 30), (hx, HY + 1, 15), hall, bevel=0.1)
box("tower_cap", (8, 8, 1.0), (hx, HY + 1, 30.4), M_TRIM)
prism("spire", 7.6, 7.6, 6.0, (hx, HY + 1, 30.9), M_ROOF[1], rot_z=math.radians(90))
cyl("clock", 1.6, 0.3, (hx, HY - 2.6, 26), M_TRIM, rot=(math.radians(90), 0, 0), verts=32)
for k in range(12):
    box("hall_window", (1.3, 0.12, 2.0), (hx - 8 + (k % 6) * 3.2, HY - 5.08, 5 + (k // 6) * 5), M_DARK if k != 10 else M_WARM_DIM, bevel=0)
box("office_window", (1.6, 0.12, 2.6), (hx, HY - 2.55, 20.5), M_OFFICE, bevel=0)
light("office", "POINT", (hx, HY - 4.0, 20.5), hexc("#9fc0ff"), 2500, 1.0)
drop_mesh("hall_drop", 1.2, (hx + 2.6, HY - 2.6, 23.2), M_DROP, rot=(0, 0, 0))   # his logo, the same drop as the stickers

# the banner: the mayor's smiling face in his deep blue, slogan band in red
W, Hh = 256, 512
img = bpy.data.images.new("banner", W, Hh); px = np.zeros((Hh, W, 4), np.float32); px[..., :3] = (0.93, 0.88, 0.76); px[..., 3] = 1
yy, xx = np.mgrid[0:Hh, 0:W]; cxp, cyp = W / 2, Hh * 0.58
px[(xx - cxp) ** 2 + (yy - cyp) ** 2 < (W * 0.36) ** 2, :3] = (0.05, 0.10, 0.45)
for ex in (-0.13, 0.13): px[(xx - cxp - ex * W) ** 2 + (yy - cyp - 0.06 * Hh) ** 2 < (W * 0.035) ** 2, :3] = 0.97
r = np.hypot(xx - cxp, yy - cyp + 0.02 * Hh); ang = np.arctan2(yy - cyp + 0.02 * Hh, xx - cxp)
px[(np.abs(r - W * 0.2) < W * 0.025) & (ang < -0.5) & (ang > -2.64), :3] = 0.97
px[int(Hh * 0.08):int(Hh * 0.16), int(W * 0.15):int(W * 0.85), :3] = (0.55, 0.12, 0.10)
img.pixels = px.ravel()
bm_ = mat("banner", (1, 1, 1), 0.9); nt = bm_.node_tree; t = nt.nodes.new("ShaderNodeTexImage"); t.image = img
nt.links.new(t.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
# hung from the hall's cornice over the entrance, in front of the columns, so the office window above stays clear
bpy.ops.mesh.primitive_plane_add(size=1, location=(hx, HY - 6.25, 9.2), rotation=(math.radians(90), 0, 0))
ban = bpy.context.object; ban.scale = (4.6, 9.2, 1); ban.data.materials.append(bm_)

# ------------------------------------------------------------------ sky (violet, never clear blue), sun, haze
world = bpy.data.worlds.new("dusk"); scn.world = world; world.use_nodes = True; wn = world.node_tree
bg = wn.nodes["Background"]; tc = wn.nodes.new("ShaderNodeTexCoord"); sep = wn.nodes.new("ShaderNodeSeparateXYZ")
ramp = wn.nodes.new("ShaderNodeValToRGB"); el = ramp.color_ramp.elements
el[0].position = 0.0; el[0].color = list(hexc("#f2a66e")) + [1]
el[1].position = 0.6; el[1].color = list(hexc("#3b2f5e")) + [1]
mid = el.new(0.2); mid.color = list(hexc("#b97f86")) + [1]
wn.links.new(tc.outputs["Generated"], sep.inputs[0]); wn.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
wn.links.new(ramp.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 1.1
fog = mat("fog", (1, 1, 1)); fn = fog.node_tree; fn.nodes.remove(fn.nodes["Principled BSDF"])
vol = fn.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = 0.0035
vol.inputs["Color"].default_value = list(hexc("#d8c4b4")) + [1]
fn.links.new(vol.outputs["Volume"], fn.nodes["Material Output"].inputs["Volume"])
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, LEN / 2, 20)); fb = bpy.context.object; fb.name = "haze"; fb.scale = (80, LEN + 60, 40); fb.data.materials.append(fog)
sun = light("sun", "SUN", (0, 0, 30), hexc("#ffb27a"), 3.0, rot=(math.radians(76), 0, math.radians(-120))); sun.data.angle = math.radians(3)

cam = camera((-0.6, -6.0, 1.1), (curve(LEN) * 0.5, LEN + 2, 16.5), lens=30)
render(OUT, SCALE, cam)
