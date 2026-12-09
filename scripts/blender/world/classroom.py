"""The classroom and its TV (Grandma Blueberry, art-bible.md section 4).
Run:  blender -b -P scripts/blender/world/classroom.py -- <out.png> [scale%] [view: room | wall | hatch]
Ordinary, friendly and full: pale green walls, sun through tall windows whose blinds throw stripes across the
wooden desks, a blackboard ("honest", "truth"), kids' drawings (several are the mayor, in blue crayon), a world map,
the class rabbit, a STAR PUPIL chart. The TV is a rounded wooden cabinet on a tall cart, higher than the teacher,
with a small glossy blue drop on its back. In the hatch view its back is off: a glass tub of glowing blue goo and a
taped list of names, lighting the room blue from inside."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/classroom.png")
scn = scene(); rng = random.Random(31)
VIEW = os.environ.get("SET_VIEW") or sys.argv[sys.argv.index("--") + 3] if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 3 else "room"
RW, RD, RH = 9.0, 9.0, 3.4      # blackboard wall at +y, windows on the left (-x)

M_WALL = tmat("green_wall", "painted_plaster_wall", 2.0, tint=hexc("#c4e0b4"), tint_amt=0.9)
M_FLOOR = tmat("floor", "wood_floor_worn", 1.6)
M_CEIL = mat("ceiling", hexc("#d9ccb0"), 0.8)
M_TRIM = mat("trim", hexc("#f4efe0"), 0.6)
M_WOOD = mat("wood", hexc("#a87444"), 0.5)
M_BOARD = mat("board", hexc("#2f4a3a"), 0.85, noise=0.15)
M_CHALK = mat("chalk", hexc("#f2f2ea"), 0.9, emit=hexc("#f2f2ea"), strength=0.15)
M_PAPER = mat("paper", hexc("#f6f0de"), 0.85)
M_INK = mat("ink", hexc("#2a2a2a"), 0.8)
M_BLUE = mat("crayon_blue", hexc("#1b3cff"), 0.8)           # only the mayor's drawings use it
M_METAL = mat("metal", hexc("#8c8c88"), 0.4)
M_SLAT = mat("slat", hexc("#f2ead2"), 0.6)
CRAYONS = [mat(f"crayon{i}", hexc(h), 0.85) for i, h in enumerate(("#d65a4a", "#e8c44a", "#5f9a4a", "#e88a5a", "#8a5a9a", "#a86a3a"))]

def group(build, loc, rot=(0, 0, 0)):
    """build parts at the origin under an empty, then move the empty into place"""
    root = bpy.data.objects.new("group", None); scn.collection.objects.link(root); build(root)
    root.location = loc; root.rotation_euler = rot; return root

# ------------------------------------------------------------------ room shell, with three tall windows on the left wall
box("floor", (RW, RD, 0.1), (0, 0, -0.05), M_FLOOR, bevel=0)
box("ceiling", (RW, RD, 0.1), (0, 0, RH + 0.05), M_CEIL, bevel=0)
for nm, sz, lc in (("wall_r", (0.1, RD, RH), (RW / 2, 0, RH / 2)), ("wall_f", (RW, 0.1, RH), (0, RD / 2, RH / 2)), ("wall_b", (RW, 0.1, RH), (0, -RD / 2, RH / 2))):
    box(nm, sz, lc, M_WALL, bevel=0)
WINS, WW, W0, W1 = (-2.6, 0.2, 3.0), 1.6, 0.9, 3.0
edges = [-RD / 2] + [e for y in WINS for e in (y - WW / 2, y + WW / 2)] + [RD / 2]
for a, b in zip(edges[0::2], edges[1::2]): box("wall_l", (0.1, b - a, RH), (-RW / 2, (a + b) / 2, RH / 2), M_WALL, bevel=0)
for y in WINS:
    box("wl_low", (0.1, WW, W0), (-RW / 2, y, W0 / 2), M_WALL, bevel=0); box("wl_high", (0.1, WW, RH - W1), (-RW / 2, y, (RH + W1) / 2), M_WALL, bevel=0)
    box("sill", (0.3, WW + 0.2, 0.06), (-RW / 2 + 0.12, y, W0), M_TRIM)
    box("mullion", (0.08, 0.06, W1 - W0), (-RW / 2, y, (W0 + W1) / 2), M_TRIM, bevel=0)
    for k in range(13):   # blinds, half open and tilted: the sun comes through in stripes
        z = W1 - 0.08 - k * 0.12
        if z < W0 + 0.6: break
        box("slat", (0.08, WW, 0.012), (-RW / 2 + 0.15, y, z), M_SLAT, rot=(0, math.radians(35), 0), bevel=0)
box("skirting", (RW, 0.04, 0.12), (0, -RD / 2 + 0.07, 0.06), M_WOOD, bevel=0)
for k in range(5):   # trees outside the windows
    tx, ty = -9.0 - rng.uniform(0, 3), -4 + k * 2.4
    box("trunk", (0.4, 0.4, 3.0), (tx, ty, 1.5), M_WOOD); lv = box("leaves", (2.6, 2.6, 2.4), (tx, ty, 4.0), mat("leaf", hexc("#6aa64e"), 0.8), rot=(0, 0, rng.uniform(0, 1))); lv.visible_shadow = False   # never block the sun stripes

# ------------------------------------------------------------------ front wall: blackboard, clock, teacher's desk
FY = RD / 2 - 0.06
box("board", (4.2, 0.05, 1.5), (-0.6, FY, 1.75), M_BOARD, bevel=0); box("board_frame", (4.4, 0.04, 1.7), (-0.6, FY + 0.01, 1.75), M_WOOD, bevel=0)
box("chalk_tray", (4.2, 0.12, 0.04), (-0.6, FY - 0.06, 0.98), M_WOOD)
text("honest", (-1.6, FY - 0.03, 2.05), 0.32, M_CHALK); text("truth", (0.4, FY - 0.03, 2.05), 0.32, M_CHALK)
text("Spelling test on Friday!", (-0.6, FY - 0.03, 1.3), 0.14, M_CHALK)
model("wall_clock", (2.6, FY, 2.45), height=0.45)
box("tdesk_top", (1.5, 0.75, 0.05), (-2.6, 2.9, 0.76), M_WOOD); box("tdesk_body", (1.4, 0.7, 0.72), (-2.6, 2.95, 0.37), mat("td", hexc("#8a5a34"), 0.5))
cyl("apple", 0.06, 0.1, (-2.2, 2.75, 0.84), mat("apple", hexc("#d8322a"), 0.4), verts=10); box("apple_stem", (0.01, 0.01, 0.04), (-2.2, 2.75, 0.91), M_WOOD)
for k, c in enumerate(CRAYONS[:3]): box("book", (0.3, 0.22, 0.05), (-3.0, 2.85, 0.81 + k * 0.05), c)
model("SchoolChair_01", (-2.6, 3.55, 0), height=0.95)

# ------------------------------------------------------------------ the class TV on its tall cart (higher than the teacher)
def class_tv(root, hatch=False):
    wood = mat("tv_wood", hexc("#b07a48"), 0.4); dark = mat("tv_dark", hexc("#3a2a20"), 0.5)
    for sx in (-1, 1):   # the cart
        for sy in (-1, 1):
            box("cart_leg", (0.04, 0.04, 1.2), (sx * 0.36, sy * 0.26, 0.66), M_METAL, parent=root)
            cyl("wheel", 0.05, 0.04, (sx * 0.36, sy * 0.26, 0.05), mat("wheel", hexc("#2a2a2a"), 0.6), rot=(0, math.radians(90), 0), parent=root)
    box("cart_top", (0.82, 0.62, 0.04), (0, 0, 1.26), M_METAL, parent=root); box("cart_low", (0.82, 0.62, 0.03), (0, 0, 0.3), M_METAL, parent=root)
    if not hatch: box("cabinet", (0.78, 0.6, 0.62), (0, 0, 1.59), wood, bevel=0.07, parent=root)   # rounded, friendly
    else:   # hollow shell, back open
        for nm, sz, lc in (("c_top", (0.78, 0.6, 0.07), (0, 0, 1.865)), ("c_bot", (0.78, 0.6, 0.07), (0, 0, 1.315)),
                           ("c_l", (0.07, 0.6, 0.62), (-0.355, 0, 1.59)), ("c_r", (0.07, 0.6, 0.62), (0.355, 0, 1.59)), ("c_front", (0.78, 0.07, 0.62), (0, -0.265, 1.59))):
            box(nm, sz, lc, wood, bevel=0.03, parent=root)
    box("bezel", (0.6, 0.02, 0.46), (-0.06, -0.305, 1.6), dark, bevel=0.04, parent=root)
    box("screen", (0.5, 0.02, 0.38), (-0.06, -0.315, 1.6), mat("tv_screen", hexc("#ffffff"), 0.2, emit=hexc("#fff4dc"), strength=1.4), bevel=0.03, parent=root)
    drop_mesh("screen_logo", 0.05, (0.13, -0.328, 1.47), mat("logo", hexc("#1b3cff"), 0.3, emit=hexc("#1b3cff"), strength=0.5)).parent = root   # faint, in the corner
    for k in range(2): cyl("knob", 0.03, 0.03, (0.3, -0.31, 1.7 - k * 0.16), M_TRIM, rot=(math.radians(90), 0, 0), parent=root)
    for k in range(4): box("speaker", (0.08, 0.02, 0.015), (0.3, -0.31, 1.46 - k * 0.03), dark, bevel=0, parent=root)
    sticker = mat("sticker", hexc("#1b3cff"), 0.08, emit=hexc("#1b3cff"), strength=0.6)          # glossy
    if not hatch:
        box("back_panel", (0.56, 0.02, 0.44), (0, 0.305, 1.59), dark, bevel=0, parent=root)
        d = drop_mesh("back_drop", 0.1, (0.12, 0.32, 1.63), sticker, rot=(0, 0, math.pi)); d.parent = root
        for sx in (-1, 1):
            for sz in (-1, 1): cyl("screw", 0.012, 0.01, (sx * 0.24, 0.318, 1.59 + sz * 0.19), M_METAL, rot=(math.radians(90), 0, 0), parent=root)
        return
    # the reveal: the back panel lies on the lower shelf, drop up; inside the hatch, the tub of goo and the list
    box("back_panel", (0.56, 0.44, 0.02), (0, 0.02, 0.33), dark, bevel=0, parent=root)
    d = drop_mesh("back_drop", 0.1, (0.12, 0.0, 0.345), sticker, rot=(math.radians(-90), 0, 0)); d.parent = root
    for k in range(4): cyl("screw", 0.012, 0.01, (-0.2 + k * 0.05, -0.18, 0.325), M_METAL, parent=root)
    box("cavity", (0.62, 0.02, 0.48), (0, -0.22, 1.59), mat("cavity", hexc("#0c0c14"), 0.9), bevel=0, parent=root)
    goo = bpy.data.materials.new("goo"); goo.use_nodes = True; nt = goo.node_tree; bs = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9.0; nz.inputs["Detail"].default_value = 6.0
    rp = nt.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color = list(hexc("#0a1a8a")) + [1]; rp.color_ramp.elements[1].color = list(hexc("#2a50ff")) + [1]
    nt.links.new(nz.outputs["Fac"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], bs.inputs["Base Color"]); nt.links.new(rp.outputs["Color"], bs.inputs["Emission Color"])
    bs.inputs["Emission Strength"].default_value = 1.0; bs.inputs["Roughness"].default_value = 0.1
    cyl("goo", 0.14, 0.26, (0, 0.12, 1.56), goo, verts=24, parent=root)
    glass = mat("tub_glass", hexc("#dfeaf0"), 0.05); glass.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.08
    if hasattr(glass, "surface_render_method"): glass.surface_render_method = "BLENDED"
    cyl("tub_base", 0.165, 0.03, (0, 0.12, 1.42), M_METAL, verts=24, parent=root)   # Eevee glass reads as frosted: show the goo bare between metal rims
    cyl("tub_lid", 0.165, 0.03, (0, 0.12, 1.73), M_METAL, verts=24, parent=root)
    box("name_list", (0.14, 0.005, 0.18), (0.0, 0.285, 1.56), M_PAPER, bevel=0, parent=root)
    for k in range(7): box("name", (0.1 - (k % 3) * 0.015, 0.004, 0.008), (-0.01, 0.29, 1.63 - k * 0.022), M_INK, bevel=0, parent=root)
    for s in (-1, 1): box("tape", (0.05, 0.006, 0.025), (s * 0.05, 0.29, 1.655), mat("tape", hexc("#f0e6b0"), 0.6), rot=(0, s * 0.4, 0), bevel=0, parent=root)
    L = light("goo_light", "POINT", (0, 0.75, 1.5), hexc("#3f6dff"), 14, 0.2)   # lights the face of whoever opens it, not the goo; L.parent = root
group(lambda r: class_tv(r, hatch=(VIEW == "hatch")), (1.7, 3.2, 0))

# ------------------------------------------------------------------ desks in rows, a little lived-in
for row, y in enumerate((-2.6, -1.2, 0.2)):
    for x in (-2.6, -0.9, 0.8, 2.5):
        model("SchoolDesk_01", (x, y, 0), rot_z=math.pi, height=0.76)
        model("SchoolChair_01", (x, y - 0.5, 0), rot_z=math.pi, height=0.95)
        if rng.random() < 0.6: box("book", (0.22, 0.3, 0.03), (x + rng.uniform(-0.15, 0.15), y, 0.775), rng.choice(CRAYONS), rot=(0, 0, rng.uniform(-0.4, 0.4)))
        if rng.random() < 0.4: box("pencil_case", (0.2, 0.06, 0.05), (x - 0.15, y + 0.1, 0.785), rng.choice(CRAYONS))

# ------------------------------------------------------------------ the right wall: drawings (the clue), spelling list, star chart, rabbit
RX = RW / 2 - 0.06
def drawing(kind, col):
    def build(r):
        box("sheet", (0.42, 0.01, 0.32), (0, 0, 0), M_PAPER, bevel=0, parent=r)
        if kind == "mayor":   # a kid's portrait of him in blue crayon: big smile
            box("head", (0.16, 0.01, 0.16), (0, -0.008, 0.04), M_BLUE, bevel=0, parent=r)
            box("body", (0.24, 0.01, 0.1), (0, -0.008, -0.1), M_BLUE, bevel=0, parent=r)
            box("smile", (0.08, 0.008, 0.015), (0, -0.016, 0.01), M_PAPER, bevel=0, parent=r)
            for e in (-1, 1): box("eye", (0.025, 0.008, 0.025), (e * 0.035, -0.016, 0.07), M_PAPER, bevel=0, parent=r)
        elif kind == "house":
            box("walls", (0.18, 0.01, 0.12), (0, -0.008, -0.06), col, bevel=0, parent=r); prism("roof", 0.22, 0.01, 0.1, (0, -0.008, 0.0), CRAYONS[0], parent=r)
            box("sun", (0.06, 0.01, 0.06), (0.14, -0.008, 0.1), CRAYONS[1], bevel=0, parent=r)
        else:   # a rabbit / a flower
            box("blob", (0.14, 0.01, 0.1), (0, -0.008, -0.04), col, bevel=0, parent=r)
            for e in (-1, 1): box("ear", (0.03, 0.01, 0.1), (e * 0.03, -0.008, 0.06), col, bevel=0, parent=r)
    return build
KINDS = ["house", "mayor", "rabbit", "mayor", "house", "rabbit", "mayor", "house", "mayor", "rabbit"]
for i, k in enumerate(KINDS):
    y, z = -1.9 + (i % 5) * 0.55, 2.2 - (i // 5) * 0.45
    group(drawing(k, CRAYONS[(i + 2) % 6]), (RX, y, z), rot=(0, math.radians(rng.uniform(-6, 6)), math.radians(-90)))
text("OUR TOWN", (RX, -0.8, 2.62), 0.12, CRAYONS[0], rot_z=math.radians(-90))
def spelling(r):
    box("sheet", (0.5, 0.01, 0.7), (0, 0, 0), M_PAPER, bevel=0, parent=r)
    for k, w in enumerate(("SPELLING", "honest", "truth", "kind", "brave")):
        t = text(w, (0, -0.01, 0.24 - k * 0.12), 0.07 if k else 0.08, CRAYONS[0] if k == 0 else M_INK); t.parent = r
group(spelling, (RX, 1.55, 1.9), rot=(0, 0, math.radians(-90)))
def stars(r):
    box("sheet", (0.9, 0.01, 0.6), (0, 0, 0), M_PAPER, bevel=0, parent=r)
    t = text("STAR PUPIL", (0, -0.01, 0.2), 0.08, CRAYONS[0]); t.parent = r
    for row in range(4):
        box("rowline", (0.8, 0.006, 0.005), (0, -0.008, 0.12 - row * 0.1), M_INK, bevel=0, parent=r)
        for k in range(rng.randint(1, 6)): box("star", (0.04, 0.006, 0.04), (-0.3 + k * 0.1, -0.01, 0.08 - row * 0.1), mat("star", hexc("#f2c230"), 0.4), rot=(0, math.radians(45), 0), bevel=0, parent=r)
group(stars, (RX, 2.8, 1.75), rot=(0, 0, math.radians(-90)))
def hutch(r):
    for sx in (-1, 1):
        for sy in (-1, 1): box("leg", (0.05, 0.05, 0.6), (sx * 0.42, sy * 0.22, 0.3), M_WOOD, parent=r)
    box("floor", (0.95, 0.5, 0.04), (0, 0, 0.62), M_WOOD, parent=r); box("back", (0.95, 0.04, 0.5), (0, 0.24, 0.89), M_WOOD, parent=r)
    box("roof", (1.0, 0.56, 0.05), (0, 0, 1.16), mat("hutch_roof", hexc("#d65a4a"), 0.6), parent=r)
    for s in (-1, 1): box("side", (0.04, 0.5, 0.5), (s * 0.46, 0, 0.89), M_WOOD, parent=r)
    for k in range(9): box("bar", (0.012, 0.012, 0.5), (-0.4 + k * 0.1, -0.24, 0.89), M_METAL, bevel=0, parent=r)
    box("hay", (0.5, 0.3, 0.06), (0.15, 0.05, 0.67), mat("hay", hexc("#e8c86a"), 0.9), parent=r)
    white = mat("rabbit", hexc("#f4f1ea"), 0.7)
    box("bunny", (0.18, 0.26, 0.16), (-0.18, 0, 0.72), white, parent=r); box("bunny_head", (0.14, 0.13, 0.13), (-0.18, -0.15, 0.82), white, parent=r)
    for e in (-1, 1): box("bunny_ear", (0.035, 0.02, 0.13), (-0.18 + e * 0.035, -0.15, 0.95), white, parent=r)
    box("bunny_nose", (0.03, 0.01, 0.02), (-0.18, -0.22, 0.82), mat("nose", hexc("#e88aa8"), 0.6), parent=r)
group(hutch, (RW / 2 - 0.45, -3.4, 0), rot=(0, 0, math.radians(-90)))

# ------------------------------------------------------------------ back wall: world map (no blue sea: blue belongs to him), coats and bags
def world_map(r):
    box("map", (2.0, 0.02, 1.2), (0, 0, 0), mat("sea", hexc("#9fc4b4"), 0.8), bevel=0, parent=r)
    box("map_frame", (2.1, 0.015, 1.3), (0, 0.01, 0), M_WOOD, bevel=0, parent=r)
    land = mat("land", hexc("#e8d08a"), 0.8)
    for (x, z, w, h) in ((-0.6, 0.2, 0.4, 0.5), (-0.45, -0.3, 0.25, 0.35), (0.1, 0.25, 0.35, 0.3), (0.15, -0.15, 0.3, 0.4), (0.6, 0.2, 0.5, 0.35), (0.75, -0.35, 0.2, 0.15)):
        box("land", (w, 0.01, h), (x, -0.015, z), land, bevel=0, parent=r)
group(world_map, (0.5, -RD / 2 + 0.07, 2.0), rot=(0, 0, math.pi))
for k in range(5):
    x = -3.4 + k * 0.55; box("hook", (0.03, 0.08, 0.03), (x, -RD / 2 + 0.1, 1.55), M_METAL)
    box("bag", (0.32, 0.16, 0.4), (x, -RD / 2 + 0.16, 1.3), CRAYONS[k % 6], bevel=0.04)

# ------------------------------------------------------------------ light: a sunny morning
world = bpy.data.worlds.new("day"); scn.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = list(hexc("#f4efe0")) + [1]
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.45 if VIEW != "hatch" else 0.08
sun = light("sun", "SUN", (0, 0, 10), hexc("#ffe8c0"), 11.0, rot=(0, math.radians(-58), math.radians(12))); sun.data.angle = math.radians(1)
light("fill", "AREA", (0.5, 0, RH - 0.1), hexc("#fff2dc"), 45 if VIEW != "hatch" else 8, 5.0)
if VIEW == "hatch": sun.data.energy = 0.6
if VIEW == "hatch": light("dim", "AREA", (-2, -2, RH - 0.1), hexc("#ffe8c8"), 30, 3.0)   # the room falls quiet; the goo carries the light

if __name__ == "__main__":   # run directly: render the preview views; imported: just build the set
    VIEWS = {"room": ((3.5, -4.0, 1.65), (-0.6, 3.6, 1.45), 20, 5.6),
             "wall": ((0.6, -0.9, 1.6), (RX, 0.2, 1.9), 26, 4.0),
             "hatch": ((1.85, 4.25, 1.6), (1.7, 3.3, 1.55), 22, 2.8)}
    p_, a_, l_, fs = VIEWS[VIEW]
    render(OUT, SCALE, camera(p_, a_, lens=l_, fstop=fs), exposure=0.0)
