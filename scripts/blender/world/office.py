"""The mayor's office at night, high in the tower (Grandma Blueberry, art-bible.md section 3).
Run:  blender -b -P scripts/blender/world/office.py -- <out.png> [scale%] [view: desk | tvback]
A shrine to himself, cold and still: deep navy walls, blue carpet, portraits of him, his bust, framed front pages
about him, an HONESTY AWARD trophy, a mirror. The polished desk with his name plate; his private TV faces his chair
and its bare back (no drop sticker) faces us. Behind his chair, the big window shows the dark town. On the desk
corner, the gift: Grandma's TV in a red bow, the only warm, red, crooked object ever in this room."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/office.png")
scn = scene(); rng = random.Random(21)
VIEW = os.environ.get("SET_VIEW") or sys.argv[sys.argv.index("--") + 3] if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 3 else "desk"
RW, RD, RH = 8.0, 7.0, 3.6      # window wall at +y, behind his desk

M_WALL = tmat("navy_wall", "painted_plaster_wall", 2.0, tint=hexc("#3a5ab0"), tint_amt=0.95)
M_PANEL = mat("navy_panel", hexc("#16224e"), 0.4)
M_CARPET = tmat("carpet", "dirty_carpet", 1.0, tint=hexc("#2f4cc0"), tint_amt=0.95)
M_CEIL = mat("ceiling", hexc("#dfe4f0"), 0.7)
M_GOLD = mat("gold", hexc("#e0b24a"), 0.3)
M_DESK = mat("desk", hexc("#3a2418"), 0.15)          # polished
M_LEATHER = mat("leather", hexc("#1a2450"), 0.35)
M_GLASS_NIGHT = mat("night", hexc("#0a0f24"), 0.05)
M_BLUEPIC = mat("bluepic", hexc("#1b3cff"), 0.5, emit=hexc("#1b3cff"), strength=0.4)
M_CREAM = mat("cream", hexc("#f2ead6"), 0.6)
M_INK = mat("ink", hexc("#1a1a1a"), 0.6)
M_RED = mat("bow", hexc("#d8322a"), 0.45)

# ------------------------------------------------------------------ room
box("floor", (RW, RD, 0.1), (0, 0, -0.05), M_CARPET, bevel=0)
box("ceiling", (RW, RD, 0.1), (0, 0, RH + 0.05), M_CEIL, bevel=0)
box("wall_l", (0.1, RD, RH), (-RW / 2, 0, RH / 2), M_WALL, bevel=0); box("wall_r", (0.1, RD, RH), (RW / 2, 0, RH / 2), M_WALL, bevel=0)
box("wall_b", (RW, 0.1, RH), (0, -RD / 2, RH / 2), M_WALL, bevel=0)
WW, W0, W1, WY = 3.0, 0.8, 3.1, RD / 2          # tall window behind the desk
for nm, sx, cx, sz, cz in (("ww_l", (RW - WW) / 2, -(RW + WW) / 4, RH, RH / 2), ("ww_r", (RW - WW) / 2, (RW + WW) / 4, RH, RH / 2),
                           ("ww_lo", WW, 0, W0, W0 / 2), ("ww_hi", WW, 0, RH - W1, (RH + W1) / 2)):
    box(nm, (sx, 0.1, sz), (cx, WY, cz), M_WALL, bevel=0)
for dx in (-WW / 2, -WW / 6, WW / 6, WW / 2): box("mullion", (0.08, 0.12, W1 - W0), (dx, WY - 0.02, (W0 + W1) / 2), M_GOLD, bevel=0)
box("transom", (WW, 0.12, 0.08), (0, WY - 0.02, W1 - 0.6), M_GOLD, bevel=0)
for s in (-1, 1): box("curtain", (0.5, 0.15, RH - 0.2), (s * (WW / 2 + 0.35), WY - 0.2, RH / 2), M_PANEL)
for nm, sz, lc in (("pan_l", (0.05, RD, 1.0), (-RW / 2 + 0.07, 0, 0.5)), ("pan_r", (0.05, RD, 1.0), (RW / 2 - 0.07, 0, 0.5)), ("pan_b", (RW, 0.05, 1.0), (0, -RD / 2 + 0.07, 0.5))):
    box(nm, sz, lc, M_PANEL, bevel=0); box(nm + "_rail", (sz[0] + 0.02 if sz[0] < 1 else sz[0], sz[1] + 0.02 if sz[1] < 1 else sz[1], 0.06), (lc[0], lc[1], 1.02), M_GOLD, bevel=0)
box("rug", (4.4, 3.4, 0.02), (0, 0.6, 0.01), mat("rug", hexc("#1b3cff"), 0.9), bevel=0)        # his blue, under everything
box("rug_border", (4.7, 3.7, 0.015), (0, 0.6, 0.005), M_GOLD, bevel=0)

# the dark town outside: rooftops below, a few warm windows (he looks down on them)
M_FAR = mat("far", hexc("#141a30"), 0.9); M_FW = mat("fw", hexc("#000000"), 0.5, emit=hexc("#ffb15a"), strength=3)
for k in range(14):
    x, y, top = -14 + k * 2.2, 20 + rng.uniform(-3, 3), rng.uniform(-6, -2)
    box("far_house", (2.0, 2.0, 10), (x, y, top - 5), M_FAR, bevel=0); prism("far_roof", 2.2, 2.2, 1.0, (x, y, top), M_FAR, rot_z=math.radians(90))
    if rng.random() < 0.6: box("far_win", (0.4, 0.05, 0.4), (x + rng.uniform(-0.5, 0.5), y - 1.03, top - 1.0), M_FW, bevel=0)

# ------------------------------------------------------------------ desk, chair, the TVs
DY = 1.6
box("desk_top", (2.6, 1.1, 0.08), (0, DY, 0.78), M_DESK)
for s in (-1, 1): box("desk_ped", (0.8, 1.0, 0.74), (s * 0.85, DY, 0.37), M_DESK)
box("desk_front", (2.5, 0.05, 0.6), (0, DY - 0.52, 0.45), M_DESK)
for s in (-1, 1):
    for k in range(3): box("drawer_knob", (0.08, 0.03, 0.03), (s * 0.85, DY - 0.53, 0.2 + k * 0.22), M_GOLD)
box("name_plate", (0.7, 0.04, 0.16), (0, DY - 0.56, 0.62), M_GOLD)                         # THE MAYOR
box("name_ink", (0.5, 0.01, 0.05), (0, DY - 0.585, 0.62), M_INK, bevel=0)
# his chair: tall, navy leather, perfectly square
box("chair_seat", (0.8, 0.75, 0.2), (0, DY + 1.0, 0.5), M_LEATHER); box("chair_back", (0.85, 0.2, 1.5), (0, DY + 1.35, 1.25), M_LEATHER)
for s in (-1, 1): box("chair_arm", (0.15, 0.7, 0.3), (s * 0.45, DY + 1.0, 0.72), M_LEATHER)
box("chair_base", (0.12, 0.12, 0.4), (0, DY + 1.0, 0.2), M_GOLD)
# his private TV on the desk, facing him; its bare back (no sticker) faces the room
tv = model("Television_01", (0, DY + 0.05, 0.82), rot_z=math.pi, height=0.5)
(tmn, tmx) = bbox(tv)
box("tv_glow", (tmx[0] - tmn[0] - 0.2, 0.01, 0.3), (0, tmx[1] + 0.01, 1.08), mat("tvg", hexc("#0c1430"), 0.2, emit=hexc("#cfe0ff"), strength=4), bevel=0)
light("tv_on_him", "AREA", (0, DY + 0.5, 1.1), hexc("#cfe0ff"), 60, 0.5, (math.radians(-90), 0, 0))
# the gift: Grandma's TV in a big red bow, crooked, on the desk corner
gift = model("Television_01", (0, 0, 0), height=0.42)                 # her own set, the same one from her parlour
(gmn, gmx) = bbox(gift); gx, gy, gz = (gmn[0] + gmx[0]) / 2, (gmn[1] + gmx[1]) / 2, (gmn[2] + gmx[2]) / 2
gw, gd, gh = gmx[0] - gmn[0] + 0.02, gmx[1] - gmn[1] + 0.02, gmx[2] - gmn[2] + 0.02
box("ribbon_v", (0.07, gd, gh), (gx, gy, gz), M_RED, bevel=0, parent=gift)          # bands wrapped round the set
box("ribbon_h", (gw, gd, 0.07), (gx, gy, gz), M_RED, bevel=0, parent=gift)
for s in (-1, 1): box("bow_loop", (0.16, 0.07, 0.12), (gx + s * 0.08, gy, gmx[2] + 0.05), M_RED, rot=(0, s * 0.5, 0), parent=gift)
box("bow_knot", (0.06, 0.08, 0.06), (gx, gy, gmx[2] + 0.04), M_RED, parent=gift)
gift.location = (-0.85, DY - 0.15, 0.82); gift.rotation_euler = (0, 0, math.radians(15))   # crooked, the only crooked thing heremodel("desk_lamp_arm_01", (0.95, DY + 0.25, 0.82), rot_z=math.radians(200), height=0.5, real=True)
light("desk_lamp", "POINT", (0.85, DY + 0.05, 1.2), hexc("#ffbf70"), 30, 0.1)               # warm on the papers only
for k in range(3): box("paper", (0.3, 0.4, 0.004), (0.55 + k * 0.03, DY - 0.15, 0.825 + k * 0.004), M_CREAM, rot=(0, 0, 0.1 * k), bevel=0)

# ------------------------------------------------------------------ the shrine: portraits, front pages, bust, trophy, mirror
def frame_pic(x, y, z, w, h, rot_z, pic):
    root = bpy.data.objects.new("frame", None); scn.collection.objects.link(root)   # parts are built at the origin, then the group is moved
    box("f", (w + 0.16, 0.06, h + 0.16), (0, 0, 0), M_GOLD, parent=root)
    if pic == "face":
        box("p", (w, 0.02, h), (0, -0.035, 0), M_CREAM, bevel=0, parent=root)
        box("head", (w * 0.6, 0.02, w * 0.6), (0, -0.05, h * 0.08), M_BLUEPIC, bevel=0, parent=root)        # him, in blue
        for e in (-1, 1): box("eye", (w * 0.08, 0.01, w * 0.08), (e * w * 0.13, -0.065, h * 0.14), M_CREAM, bevel=0, parent=root)
        box("smile", (w * 0.3, 0.01, w * 0.05), (0, -0.065, h * -0.02), M_CREAM, bevel=0, parent=root)
        box("shoulders", (w * 0.9, 0.02, h * 0.25), (0, -0.05, -h * 0.37), M_BLUEPIC, bevel=0, parent=root)
    else:   # a newspaper front page: headline bar, his photo, columns
        box("p", (w, 0.02, h), (0, -0.035, 0), M_CREAM, bevel=0, parent=root)
        box("headline", (w * 0.85, 0.01, h * 0.1), (0, -0.05, h * 0.36), M_INK, bevel=0, parent=root)
        box("photo", (w * 0.45, 0.01, h * 0.35), (-w * 0.18, -0.05, h * 0.05), M_BLUEPIC, bevel=0, parent=root)
        for k in range(5): box("col", (w * 0.3, 0.01, 0.015), (w * 0.25, -0.05, h * (0.18 - k * 0.07)), M_INK, bevel=0, parent=root)
    root.location = (x, y, z); root.rotation_euler = (0, 0, rot_z)
for i, x in enumerate((-2.8, -1.5)): frame_pic(x, -RD / 2 + 0.1, 2.1, 0.8, 1.0, math.pi, "face")
for x in (-2.75, 2.75): frame_pic(x, WY - 0.1, 2.0, 0.75, 1.0, 0, "face")                  # flanking the window: him, twice
frame_pic(-RW / 2 + 0.1, -1.6, 2.0, 1.0, 1.3, math.radians(90), "face")                       # the biggest, on the left wall
for k, y in enumerate((-0.2, 0.7, 1.6)): frame_pic(-RW / 2 + 0.1, y, 1.9 + (k % 2) * 0.25, 0.55, 0.75, math.radians(90), "news")
for k, y in enumerate((-2.2, -1.3)): frame_pic(RW / 2 - 0.1, y, 1.9, 0.55, 0.75, math.radians(-90), "news")
box("plinth", (0.6, 0.6, 1.1), (2.6, 2.6, 0.55), mat("marble", hexc("#e8e4dc"), 0.3))
model("marble_bust_01", (2.6, 2.6, 1.1), rot_z=math.radians(210), height=0.75, real=True)      # his bust, gazing at his chair
light("bust_spot", "SPOT", (2.6, 1.6, 3.4), hexc("#e8f0ff"), 120, 0.1, (math.radians(20), 0, 0))
# HONESTY AWARD trophy on a side table
box("trophy_table", (0.8, 0.5, 0.9), (2.9, -0.4, 0.45), M_DESK)
cyl("trophy_base", 0.14, 0.12, (2.9, -0.4, 0.96), M_INK); cyl("trophy_stem", 0.04, 0.2, (2.9, -0.4, 1.12), M_GOLD)
bpy.ops.mesh.primitive_cone_add(radius1=0.07, radius2=0.16, depth=0.24, location=(2.9, -0.4, 1.34), vertices=16); bpy.context.object.data.materials.append(M_GOLD)
for s in (-1, 1): box("trophy_handle", (0.05, 0.03, 0.14), (2.9 + s * 0.18, -0.4, 1.34), M_GOLD)
box("trophy_plate", (0.16, 0.01, 0.05), (2.9, -0.55, 0.96), M_GOLD, bevel=0)
model("ornate_mirror_01", (RW / 2 - 0.08, 1.0, 1.0), rot_z=math.radians(90), height=1.5, real=True)  # "him watching him"
model("potted_plant_02", (-3.3, 2.9, 0), height=1.2)

# ------------------------------------------------------------------ light: well lit (reads "rich"), cold
light("fill", "AREA", (0, -0.5, RH - 0.1), hexc("#dfe8ff"), 220, 4.0)
for x in (-2.5, 2.5): light("sconce", "POINT", (x, -RD / 2 + 0.3, 2.6), hexc("#ffd9a0"), 25, 0.1)
world = bpy.data.worlds.new("night"); scn.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = list(hexc("#141a3a")) + [1]
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6

if __name__ == "__main__":   # run directly: render the preview views; imported: just build the set
    VIEWS = {"desk": ((0.4, -3.0, 1.45), (0, DY + 0.6, 1.25), 22, 4.0),        # visitor's view: TV back, desk, his chair, the window
             "tvback": ((0.35, DY - 0.9, 1.05), (0, DY + 0.1, 1.05), 35, 2.0)}  # the bare back of his TV, no sticker
    p_, a_, l_, fs = VIEWS[VIEW]
    render(OUT, SCALE, camera(p_, a_, lens=l_, fstop=fs), exposure=0.0)
