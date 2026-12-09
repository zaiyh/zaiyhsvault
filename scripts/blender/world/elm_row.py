"""Elm Row at six o'clock: the first Blender world test for Grandma Blueberry (liars-blue).
Run:  blender -b -P scripts/blender/world/elm_row.py -- <out.png> [scale%]
Builds everything by script (no downloaded assets): a narrow, slightly curving street of crooked pastel houses with
TV aerials, warm amber windows, a few cold TV-blue windows, lamp posts, cobbles, and the town hall at the far end with
the mayor's banner and his lit office window. Units are metres; a house storey is about 3 m."""
import bpy, bmesh, math, random, sys, os
import numpy as np

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else "out/blender/elm_row.png")
SCALE = int(argv[1]) if len(argv) > 1 else 50
rng = random.Random(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene

# ------------------------------------------------------------------ materials
def mat(name, color, rough=0.8, emit=None, strength=0.0, noise=0.0, bump=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    if noise:   # dusty, uneven paint: two tones mixed by noise, so walls never look clean
        tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 8.0
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        c0 = [max(0, c * (1 - noise)) for c in color[:3]] + [1]; c1 = list(color[:3]) + [1]
        ramp.color_ramp.elements[0].color = c0; ramp.color_ramp.elements[1].color = c1
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
            nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    else:
        b.inputs["Base Color"].default_value = list(color[:3]) + [1]
    if emit:
        b.inputs["Emission Color"].default_value = list(emit) + [1]; b.inputs["Emission Strength"].default_value = strength
    return m

hexc = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5))   # sRGB hex -> linear
# muted, dusty town palette (the story's blue is kept OUT of the architecture)
WALLS = [hexc(h) for h in ("#c9a98a", "#b8b49a", "#c7a3a0", "#a9b2a6", "#d2bf95", "#b79c86", "#a7a2b0", "#c4ad7f")]
M_ROOF = [mat("roof%d" % i, hexc(h), 0.9, noise=0.35, bump=0.3) for i, h in enumerate(("#5b4a44", "#4a4f55", "#6a4a3a"))]
M_TRIM = mat("trim", hexc("#e8dcc4"), 0.7, noise=0.15)
M_WOOD = mat("wood", hexc("#5a3e2b"), 0.75, noise=0.3, bump=0.2)
M_STONE = mat("stone", hexc("#8d857a"), 0.95, noise=0.45, bump=0.6)
M_STREET = mat("cobbles", hexc("#6f665c"), 0.85, noise=0.5, bump=1.0)
M_METAL = mat("metal", hexc("#2d2b2a"), 0.5)
M_WARM = mat("win_warm", hexc("#2a1a10"), 0.4, emit=hexc("#ffb15a"), strength=3.0)
M_WARM_DIM = mat("win_warm_dim", hexc("#2a1a10"), 0.4, emit=hexc("#ff9a48"), strength=1.2)
M_DARK = mat("win_dark", hexc("#1d2228"), 0.15)
M_TV = mat("win_tv", hexc("#0c1430"), 0.3, emit=hexc("#2f5cff"), strength=4.0)          # the mayor's influence: deep, unnatural blue
M_OFFICE = mat("win_office", hexc("#0c1430"), 0.3, emit=hexc("#9fc0ff"), strength=14.0)  # his window: brightest thing in the frame
M_LAMP = mat("lamp_glass", hexc("#ffd9a0"), 0.3, emit=hexc("#ffc27a"), strength=12.0)

# ------------------------------------------------------------------ helpers
def box(name, size, loc, m, rot=(0, 0, 0), bevel=0.04, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL"); bv.width = bevel; bv.segments = 2
    o.data.materials.append(m)
    if parent: o.parent = parent; o.matrix_parent_inverse = parent.matrix_world.inverted()
    return o

def cyl(name, r, h, loc, m, rot=(0, 0, 0), verts=12):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); return o

def prism(name, w, d, h, loc, m, rot_z=0.0):
    """gable roof: ridge along local y (depth), overhanging the walls"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    v = [bm.verts.new(p) for p in ((-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (0, -d / 2, h), (-w / 2, d / 2, 0), (w / 2, d / 2, 0), (0, d / 2, h))]
    for f in ((0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (0, 2, 5, 3)): bm.faces.new([v[i] for i in f])
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); scn.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (0, 0, rot_z); me.materials.append(m)
    s = o.modifiers.new("thick", "SOLIDIFY"); s.thickness = 0.18
    return o

# ------------------------------------------------------------------ the street
STREET_W, LEN = 7.0, 64.0
curve = lambda y: 0.0025 * (y - 8) ** 2 * (1 if y > 8 else 0)      # gentle bend to the right far down the street
bpy.ops.mesh.primitive_plane_add(size=1, location=(4, LEN / 2, 0)); st = bpy.context.object; st.scale = (40, LEN + 40, 1); st.data.materials.append(M_STREET)
for side in (-1, 1):   # kerbs follow the bend in short pieces
    for y in np.arange(-4, LEN, 2.0):
        box("kerb", (0.35, 2.02, 0.18), (curve(y) + side * (STREET_W / 2), y + 1, 0.09), M_STONE, bevel=0.03)
        box("pavement", (1.6, 2.02, 0.14), (curve(y) + side * (STREET_W / 2 + 0.95), y + 1, 0.07), M_STONE, bevel=0.02)

def house(side, y, w):
    """one crooked terraced house on the given side of the street, front facing the street"""
    floors = rng.choice((2, 2, 3, 3, 4)); H = floors * 3.0 + rng.uniform(-0.4, 0.8); D = 7.0
    x0 = curve(y + w / 2) + side * (STREET_W / 2 + 1.75 + D / 2)
    lean = math.radians(rng.uniform(-3.5, 3.5)); twist = math.radians(rng.uniform(-3.0, 3.0))
    root = bpy.data.objects.new("house", None); scn.collection.objects.link(root)
    root.location = (x0, y + w / 2, 0); root.rotation_euler = (lean * 0.4, lean * side, twist)
    wall = mat("wall", rng.choice(WALLS), 0.9, noise=0.22, bump=0.25)
    box("body", (D, w, H), (x0, y + w / 2, H / 2), wall, bevel=0.06, parent=root)
    fx = x0 - side * (D / 2)                     # street face
    box("plinth", (0.25, w + 0.02, 0.7), (fx - side * 0.06, y + w / 2, 0.35), M_STONE, parent=root)
    box("cornice", (0.35, w + 0.2, 0.22), (fx - side * 0.08, y + w / 2, H - 0.1), M_TRIM, parent=root)
    roof_h = rng.uniform(2.2, 3.6)
    r = prism("roof", D + 0.9, w + 0.5, roof_h, (x0, y + w / 2, H), rng.choice(M_ROOF)); r.parent = root; r.matrix_parent_inverse = root.matrix_world.inverted()
    # windows: columns across the front, one row per floor (ground floor: door + one window)
    cols = max(1, int(w // 2.3)); tv_done = not TV_HOUSES.pop(0)
    for fl in range(floors):
        for c in range(cols):
            cy = y + (c + 0.5) * w / cols
            if fl == 0 and c == 0:
                box("door", (0.12, 1.1, 2.2), (fx - side * 0.02, cy, 1.1 + 0.05), M_WOOD, parent=root)
                box("step", (0.6, 1.4, 0.2), (fx - side * 0.3, cy, 0.1), M_STONE, parent=root)
                continue
            roll = rng.random()
            glass = M_TV if (fl == 1 and not tv_done) else M_WARM if roll < 0.55 else M_WARM_DIM if roll < 0.72 else M_DARK
            tv_done |= glass is M_TV
            wz = fl * 3.0 + 1.65; ww, wh = 1.05, 1.5
            box("frame", (0.16, ww + 0.25, wh + 0.25), (fx - side * 0.03, cy, wz), M_TRIM, parent=root)
            box("glass", (0.06, ww, wh), (fx - side * 0.09, cy, wz), glass, bevel=0, parent=root)
            box("mullion", (0.1, 0.07, wh), (fx - side * 0.12, cy, wz), M_TRIM, bevel=0, parent=root)
            box("transom", (0.1, ww, 0.07), (fx - side * 0.12, cy, wz + wh * 0.15), M_TRIM, bevel=0, parent=root)
            box("sill", (0.4, ww + 0.4, 0.12), (fx - side * 0.15, cy, wz - wh / 2 - 0.12), M_TRIM, parent=root)
            if rng.random() < 0.4:   # one open shutter
                box("shutter", (0.08, 0.55, wh), (fx - side * 0.12, cy + (ww / 2 + 0.33) * rng.choice((-1, 1)), wz), M_WOOD, parent=root)
            if glass is M_TV:        # the cold glow spills onto the pavement below
                L = bpy.data.lights.new("tvspill", "AREA"); L.color = hexc("#3f6dff"); L.energy = 60; L.size = 1.0
                lo = bpy.data.objects.new("tvspill", L); scn.collection.objects.link(lo)
                lo.location = (fx - side * 0.5, cy, wz); lo.rotation_euler = (0, math.radians(90 * side), 0)
    # chimney and the TV aerial (every house on Elm Row has one)
    cx = x0 + side * rng.uniform(0.5, 2.0); cyy = y + rng.uniform(0.6, w - 0.6)
    box("chimney", (0.8, 0.8, 2.2), (cx, cyy, H + roof_h * 0.55), wall, parent=root)
    ax, ay, az = x0 - side * 0.8, y + w * rng.uniform(0.3, 0.7), H + roof_h
    mast = cyl("mast", 0.03, 2.2, (ax, ay, az + 1.0), M_METAL); mast.parent = root; mast.matrix_parent_inverse = root.matrix_world.inverted()
    for k, ln in enumerate((1.6, 1.3, 1.0, 0.7)):
        e = cyl("element", 0.018, ln, (ax, ay, az + 1.4 + k * 0.22), M_METAL, rot=(0, math.radians(90), math.radians(rng.uniform(-10, 10))))
        e.parent = root; e.matrix_parent_inverse = root.matrix_world.inverted()

TV_HOUSES = [False] * 40
for i in (3, 9, 15): TV_HOUSES[i] = True          # only three houses glow TV-blue: sparing, so it means something
for side in (-1, 1):
    y = -6.0
    while y < LEN - 6:
        w = rng.uniform(4.2, 6.2); house(side, y, w); y += w + rng.uniform(0.0, 0.25)

# lamp posts on alternating sides
for i, y in enumerate(np.arange(2, LEN - 8, 11.0)):
    side = 1 if i % 2 else -1; lx = curve(y) + side * (STREET_W / 2 + 0.5)
    cyl("post", 0.08, 4.2, (lx, y, 2.1), M_METAL); box("lamp", (0.45, 0.45, 0.6), (lx, y, 4.45), M_LAMP, bevel=0.05)
    L = bpy.data.lights.new("lamp", "POINT"); L.color = hexc("#ffc27a"); L.energy = 900; L.shadow_soft_size = 0.3
    lo = bpy.data.objects.new("lamp", L); scn.collection.objects.link(lo); lo.location = (lx, y, 4.2)

# ------------------------------------------------------------------ the town hall at the end of the street
HY = LEN + 2; hx = curve(HY)
hall = mat("hall", hexc("#b9b2a6"), 0.85, noise=0.3, bump=0.4)
box("hall", (26, 10, 14), (hx, HY, 7), hall, bevel=0.1)
box("hall_cornice", (27, 10.6, 0.8), (hx, HY, 14.2), M_TRIM)
for i in range(6): box("column", (1.0, 1.0, 9), (hx - 10 + i * 4, HY - 5.6, 4.5), M_TRIM, bevel=0.08)
box("tower", (7, 7, 30), (hx, HY + 1, 15), hall, bevel=0.1)
box("tower_cap", (8, 8, 1.0), (hx, HY + 1, 30.4), M_TRIM)
cap = prism("spire", 7.6, 7.6, 6.0, (hx, HY + 1, 30.9), M_ROOF[1]); cap.rotation_euler = (0, 0, math.radians(90))
cl = cyl("clock", 1.6, 0.3, (hx, HY - 2.6, 26), M_TRIM, rot=(math.radians(90), 0, 0), verts=32)
for k in range(12):
    box("clock_window", (1.5, 0.1, 2.2) if False else (1.3, 0.12, 2.0), (hx - 8 + (k % 6) * 3.2, HY - 5.08, 5 + (k // 6) * 5), M_DARK if k != 10 else M_WARM_DIM, bevel=0)
# the mayor's office: one tall window high in the tower, lit
box("office_window", (1.6, 0.12, 2.6), (hx, HY - 2.55, 20.5), M_OFFICE, bevel=0)
L = bpy.data.lights.new("office", "POINT"); L.color = hexc("#9fc0ff"); L.energy = 2500; L.shadow_soft_size = 1.0
lo = bpy.data.objects.new("office", L); scn.collection.objects.link(lo); lo.location = (hx, HY - 4.0, 20.5)

# the banner: a huge smiling face (painted here as pixels) hanging down the tower below the clock
W, Hh = 256, 512
img = bpy.data.images.new("banner", W, Hh); px = np.zeros((Hh, W, 4), np.float32); px[..., :3] = (0.93, 0.88, 0.76); px[..., 3] = 1
yy, xx = np.mgrid[0:Hh, 0:W]; cxp, cyp = W / 2, Hh * 0.58
head = (xx - cxp) ** 2 + (yy - cyp) ** 2 < (W * 0.36) ** 2
px[head, :3] = (0.05, 0.10, 0.45)                                          # the face is the mayor's deep blue
for ex in (-0.13, 0.13): px[(xx - cxp - ex * W) ** 2 + (yy - cyp - 0.06 * Hh) ** 2 < (W * 0.035) ** 2, :3] = 0.97
r = np.hypot(xx - cxp, yy - cyp + 0.02 * Hh); ang = np.arctan2(yy - cyp + 0.02 * Hh, xx - cxp)
px[(np.abs(r - W * 0.2) < W * 0.025) & (ang < -0.5) & (ang > -2.64), :3] = 0.97   # wide smile
px[int(Hh * 0.08):int(Hh * 0.16), int(W * 0.15):int(W * 0.85), :3] = (0.55, 0.12, 0.10)   # a red title band
img.pixels = px.ravel()
bm_ = mat("banner", (1, 1, 1), 0.9); nt = bm_.node_tree; t = nt.nodes.new("ShaderNodeTexImage"); t.image = img
nt.links.new(t.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
bpy.ops.mesh.primitive_plane_add(size=1, location=(hx, HY - 2.62, 15.5), rotation=(math.radians(90), 0, 0))
ban = bpy.context.object; ban.scale = (5.0, 10.0, 1); ban.data.materials.append(bm_)
sw = ban.modifiers.new("sway", "SIMPLE_DEFORM"); sw.deform_method = "BEND"; sw.angle = math.radians(6)

# ------------------------------------------------------------------ sky, sun, haze
world = bpy.data.worlds.new("dusk"); scn.world = world; world.use_nodes = True; wn = world.node_tree
bg = wn.nodes["Background"]; tc = wn.nodes.new("ShaderNodeTexCoord"); sep = wn.nodes.new("ShaderNodeSeparateXYZ")
ramp = wn.nodes.new("ShaderNodeValToRGB"); el = ramp.color_ramp.elements
el[0].position = 0.0; el[0].color = list(hexc("#f0a36a")) + [1]
el[1].position = 0.55; el[1].color = list(hexc("#2b3150")) + [1]
mid = el.new(0.18); mid.color = list(hexc("#b9867e")) + [1]
wn.links.new(tc.outputs["Generated"], sep.inputs[0]); wn.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
wn.links.new(ramp.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 1.1
# haze in a box around the town (a world volume would swallow the sky in Eevee)
fog = mat("fog", (1, 1, 1)); fn = fog.node_tree; fn.nodes.remove(fn.nodes["Principled BSDF"])
vol = fn.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = 0.0035
vol.inputs["Color"].default_value = list(hexc("#d8c4b4")) + [1]
fn.links.new(vol.outputs["Volume"], fn.nodes["Material Output"].inputs["Volume"])
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, LEN / 2, 20)); fb = bpy.context.object; fb.name = "haze"; fb.scale = (80, LEN + 60, 40); fb.data.materials.append(fog)
sun = bpy.data.lights.new("sun", "SUN"); sun.energy = 3.0; sun.color = hexc("#ffb27a"); sun.angle = math.radians(3)
so = bpy.data.objects.new("sun", sun); scn.collection.objects.link(so); so.rotation_euler = (math.radians(76), 0, math.radians(-120))

# ------------------------------------------------------------------ camera and render
cam = bpy.data.cameras.new("cam"); cam.lens = 32; co = bpy.data.objects.new("cam", cam); scn.collection.objects.link(co)
co.location = (-1.0, -6.0, 1.4)
tgt = bpy.data.objects.new("aim", None); scn.collection.objects.link(tgt); tgt.location = (hx * 0.5, HY, 16.0)
tr = co.constraints.new("TRACK_TO"); tr.target = tgt; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
scn.camera = co
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try: scn.render.engine = eng; break
    except TypeError: pass
r = scn.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, SCALE
scn.view_settings.view_transform = "AgX"; scn.view_settings.look = "AgX - Medium High Contrast" if "AgX - Medium High Contrast" in [i.identifier for i in scn.view_settings.bl_rna.properties["look"].enum_items] else "None"
ee = scn.eevee
for k, v in (("taa_render_samples", 64), ("use_shadows", True), ("use_volumetric_shadows", True), ("volumetric_end", 140.0), ("use_raytracing", True)):
    if hasattr(ee, k): setattr(ee, k, v)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
r.filepath = OUT; bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.splitext(OUT)[0] + ".blend")
print("WROTE", OUT)
