"""royals set 3: the academy kitchen and the gray soup hall, where Lina serves ("She served soup at the academy...
She saved me the biggest bowl every day."). A stone hall in the academy's west wing, built into the world west of the
castle (royals_world.py); its south windows look down the lane to the gray streets. North half: the kitchen (hearth with
two cauldrons on chains, steam, racks of pots, shelves of jars, sacks, vegetables). A serving counter splits the room;
south half: long plain tables for the gray kids. Gold kids eat in the GOLD HALL through the gilded door.
Run:  blender -b -P scripts/blender/world/royals_kitchen.py -- <out.png> [scale%] [views] [project dir]
Views: wide (from the hall over the tables to the counter and hearth), counter (Lina serving, Ren in front),
hearth (the kitchen side, cauldrons and steam), window (the tables and the gray town outside)."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wkit as W
from wkit import hexc
import royals_world as RW
from royals_world import P, T, B, C, R, GOLD, TRIM, WHITE_STONE

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/royals_kitchen.png")
VIEW = A[2] if len(A) > 2 else "wide"; PROJ = A[3] if len(A) > 3 else "projects/royals"
scn = W.scene(); rng = random.Random(31)
RW.build(look="day", academy_d="far", gray="far", city="far", road="far", snow=True)

X0, X1, Y0, Y1, Z, H = -72.0, -50.0, -12.0, 6.0, 0.0, 6.5
XC, YC = (X0 + X1) / 2, (Y0 + Y1) / 2
STONE = T("old_stone_wall", 2.0, "#a09484", 0.7); WOOD = T("rough_wood", 1.0, "#6e4426", 0.92); FLOOR = T("worn_brick_path", 1.2, "#9a6e52", 0.8)
CY = -1.0                                   # the serving counter's line (kitchen north of it, hall south)

# ------------------------------------------------------------------ shell
WINS = [(x, 1.5, 1.8, 2.6) for x in (-68.0, -63.5, -58.5, -54.0)]
RW.wall("x", X0, X1, Y0, Z, H, 0.7, STONE, WINS)                                             # south: windows onto the lane and the gray town
RW.wall("x", X0, X1, Y1, Z, H, 0.7, STONE)                                                   # north: the hearth wall
RW.wall("y", Y0, Y1, X0, Z, H, 0.7, STONE, [(-6.0, 0, 1.6, 2.6)])                           # west: back door to the yard
RW.wall("y", Y0, Y1, X1, Z, H, 0.7, STONE, [(-7.0, 0, 1.8, 2.8)])                           # east: the gilded door to the GOLD HALL
for (x, b, w_, h_) in WINS:
    RW.window_frame("x", x, Y0 + 0.35, Z + b, w_, h_, 1, frame=WOOD, sill=STONE)
    W.light("winL", "AREA", (x, Y0 + 0.8, Z + b + h_ / 2), hexc("#dfe8ff"), 160, w_, (R(90), 0, 0))
B((X1 - X0, Y1 - Y0, 0.3), (XC, YC, Z + H + 0.15), WOOD, bevel=0)
for k in range(7): B((0.35, Y1 - Y0, 0.45), (X0 + 1.5 + k * 3.2, YC, Z + H - 0.22), WOOD, bevel=0.02)          # ceiling beams
B((X1 - X0, Y1 - Y0, 0.2), (XC, YC, Z - 0.1), FLOOR, bevel=0)
B((X1 - X0 - 1.4, Y1 - CY - 0.8, 0.03), (XC, (CY + Y1) / 2, Z + 0.02), T("cobblestone_floor_04", 0.8, "#7a6e64", 0.7), bevel=0)   # kitchen flags

# ------------------------------------------------------------------ the hearth: a deep stone fireplace, fire, two cauldrons on chains
HX = -61.0
B((7.5, 1.6, 4.4), (HX, Y1 - 1.1, Z + 2.2), T("old_stone_wall", 1.2, "#8a7a6a", 0.7), bevel=0.05)
B((5.0, 1.4, 2.6), (HX, Y1 - 1.25, Z + 1.3), P("#1c1612"), bevel=0)                          # the opening
B((8.0, 1.9, 0.35), (HX, Y1 - 1.0, Z + 2.8), WOOD, bevel=0.03)                               # mantel beam
B((3.0, 1.4, H - 4.4), (HX, Y1 - 1.1, Z + 4.4 + (H - 4.4) / 2), T("old_stone_wall", 1.2, "#8a7a6a", 0.7), bevel=0.03)   # chimney breast
FIRE = P("#ff7a20", emit="#ff9a30", strength=22); FIRE2 = P("#ffd060", emit="#ffe080", strength=35)
for k in range(9): B((0.35, 0.35, 0.3), (HX - 1.6 + k * 0.4, Y1 - 1.3, Z + 0.15), P("#4a2a1a"), rot=(0, 0, R(rng.uniform(-40, 40))), bevel=0.02)   # logs
for k in range(10):
    RW.cone(0.22, rng.uniform(0.5, 1.0), (HX - 1.8 + k * 0.4, Y1 - 1.3 + rng.uniform(-0.2, 0.2), Z + 0.6), FIRE if k % 2 else FIRE2, verts=4, rot_z=k * 17)
W.light("hearthL", "POINT", (HX, Y1 - 2.2, Z + 1.0), hexc("#ff8a30"), 900, 0.8)
SOUP = P("#c8782a", rough=0.3, emit="#a05a1a", strength=0.4); IRON = P("#2a2624", rough=0.45)
def cauldron(x, y, z, r):
    C(r, r * 1.1, (x, y, z), IRON, verts=24); C(r * 1.05, 0.08, (x, y, z + r * 0.55), IRON, verts=24)
    C(r * 0.95, 0.03, (x, y, z + r * 0.5), SOUP, verts=24)
    for s in (-1, 1): B((0.05, 0.05, 1.4), (x + s * r * 0.9, y, z + r * 0.6 + 0.7), IRON, rot=(0, R(-s * 18), 0), bevel=0)   # chains
    steam(x, y, z + r * 0.6 + 0.2, r * 1.3)
def steam(x, y, z, s):
    """soft rising steam: a small volume of noise-thinned mist"""
    m = bpy.data.materials.new("steam"); m.use_nodes = True; nt = m.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
    vol = nt.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Color"].default_value = (1, 1, 1, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.5
    gr = nt.nodes.new("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul2 = nt.nodes.new("ShaderNodeMath"); mul2.operation = "MULTIPLY"; mul2.inputs[1].default_value = 1.6
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(tc.outputs["Object"], gr.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], mul.inputs[0]); nt.links.new(gr.outputs["Fac"], mul.inputs[1]); nt.links.new(mul.outputs["Value"], mul2.inputs[0])
    nt.links.new(mul2.outputs["Value"], vol.inputs["Density"]); nt.links.new(vol.outputs["Volume"], nt.nodes["Material Output"].inputs["Volume"])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(x, y, z + s * 0.9), segments=16, ring_count=8)
    o = bpy.context.object; o.scale = (s * 0.7, s * 0.7, s * 1.3); o.data.materials.append(m); return o
cauldron(HX - 1.1, Y1 - 1.6, Z + 0.95, 0.6); cauldron(HX + 1.2, Y1 - 1.6, Z + 0.95, 0.5)
for k in range(5): W.model("brass_candleholders" if k % 2 else "wooden_candlestick", (HX - 3.2 + k * 1.6, Y1 - 1.0, Z + 2.98), height=0.25, real=True)

# ------------------------------------------------------------------ kitchen clutter: racks of pots, shelves of jars, sacks, crates of vegetables, bread
def pot(x, y, z, r, col="#7a7a78"):
    C(r, r * 1.2, (x, y, z), P(col, rough=0.35), verts=16); B((r * 1.2, 0.04, 0.04), (x + r * 1.1, y, z + r * 0.3), P("#3a2a20"), bevel=0)
for k in range(9):                                                                              # pot rack over the work table
    B((0.04, 0.04, 0.5), (-69.0 + k * 0.6, 2.2, Z + H - 1.0), IRON, bevel=0)
    pot(-69.0 + k * 0.6, 2.2, Z + H - 1.45, rng.uniform(0.14, 0.22), rng.choice(("#8a8a88", "#b06a3a", "#5a5a5a")))
B((5.6, 0.08, 0.08), (-66.6, 2.2, Z + H - 0.75), IRON, bevel=0)
B((5.0, 1.4, 0.12), (-66.6, 2.2, Z + 0.92), WOOD, bevel=0.02)                                  # big work table
for sx in (-1, 1):
    for sy in (-1, 1): B((0.12, 0.12, 0.9), (-66.6 + sx * 2.3, 2.2 + sy * 0.55, Z + 0.45), WOOD, bevel=0)
VEG = (("#e07a2a", 0.07), ("#5a9a3a", 0.14), ("#d8c8a0", 0.09), ("#8a2a4a", 0.08), ("#e8d860", 0.07))
for k in range(18):
    col, r = rng.choice(VEG); bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(-68.8 + rng.uniform(0, 4.4), 2.2 + rng.uniform(-0.5, 0.5), Z + 1.0 + r), segments=10, ring_count=6)
    bpy.context.object.data.materials.append(P(col, rough=0.5))
for k in range(4): B((0.5, 0.25, 0.18), (-66.0 + k * 0.6, 2.4, Z + 1.07), P("#c8904a", rough=0.7), bevel=0.06)   # loaves
B((0.6, 0.6, 0.06), (-64.8, 1.9, Z + 0.99), WOOD, bevel=0.01); B((0.04, 0.3, 0.02), (-64.8, 1.9, Z + 1.04), P("#c8ccd2", rough=0.2), bevel=0)   # board and knife
for y in (-4.0, 0.2):                                                                          # west wall shelves of jars
    for lvl in range(4):
        B((0.5, 3.2, 0.06), (X0 + 0.6, y + 1.6, Z + 0.6 + lvl * 0.8), WOOD, bevel=0.01)
        for j in range(7):
            col = rng.choice(("#c8a050", "#8a3a2a", "#3a6a3a", "#d8d0b8", "#6a4a8a", "#b06a2a"))
            C(rng.uniform(0.08, 0.13), rng.uniform(0.2, 0.34), (X0 + 0.6, y + 0.3 + j * 0.42, Z + 0.78 + lvl * 0.8), P(col, rough=0.15), verts=12)
            C(0.1, 0.04, (X0 + 0.6, y + 0.3 + j * 0.42, Z + 0.97 + lvl * 0.8), P("#a08060"), verts=12)
for k in range(6):                                                                             # sacks of flour and turnips
    x, y = -70.6 + (k % 3) * 0.7, 4.4 + (k // 3) * 0.7
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.38, location=(x, y, Z + 0.34), segments=12, ring_count=8)
    o = bpy.context.object; o.scale = (0.8, 0.8, 1.15); o.data.materials.append(P("#d8c8a0", rough=0.9, noise=0.2))
    B((0.16, 0.16, 0.08), (x, y, Z + 0.78), P("#8a6a3a"), bevel=0.02)
for (x, y, h) in ((-53.2, 4.4, 1.0), (-52.4, 4.6, 0.9), (-52.8, 3.6, 0.8)): W.model("Barrel_01", (x, y, 0), height=h, real=True)
for (x, y, r_) in ((-55.0, 4.6, 10), (-55.3, 4.4, -12)): W.model("wooden_crate_01", (x, y, 0 if r_ > 0 else 0.62), rot_z=R(r_), height=0.6, real=True)
for k in range(10):                                                                            # strings of onions and herbs along the beams
    x = X0 + 1.5 + (k % 5) * 3.2 + 0.4; y = -0.2 + (k // 5) * 3.0
    for j in range(5):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(x, y, Z + H - 0.6 - j * 0.12), segments=8, ring_count=5)
        bpy.context.object.data.materials.append(P(rng.choice(("#c89a5a", "#7a9a4a", "#a0522d")), rough=0.6))
for x in (-66.0, -59.0, -54.0):
    C(0.02, 0.8, (x, -5.0, Z + H - 0.6), IRON, verts=6); B((0.3, 0.3, 0.4), (x, -5.0, Z + H - 1.15), P("#3a2a10", emit="#ffc461", strength=5), bevel=0.02)
    W.light("lanternL", "POINT", (x, -5.0, Z + H - 1.3), hexc("#ffc070"), 90, 0.2)

# ------------------------------------------------------------------ the serving counter, the soup pot, the biggest bowl
B((16.0, 1.0, 1.05), (XC + 1.0, CY, Z + 0.52), WOOD, bevel=0.03); B((16.4, 1.2, 0.08), (XC + 1.0, CY, Z + 1.08), T("rough_wood", 0.8, "#8a5a36", 0.85), bevel=0.02)
for k in range(8): B((1.6, 0.05, 0.8), (XC + 1.0 - 7.0 + k * 2.0, CY - 0.53, Z + 0.5), T("rough_wood", 0.8, "#5a3420", 0.9), bevel=0.01)   # panels
def bowl(x, y, z, r, soup=True, col="#d8c8a8"):
    C(r, r * 0.55, (x, y, z + r * 0.27), P(col, rough=0.4), verts=16); C(r * 0.6, 0.02, (x, y, z + 0.01), P(col, rough=0.4), verts=16)
    if soup: C(r * 0.9, 0.02, (x, y, z + r * 0.5), SOUP, verts=16)
pot(-60.0, CY + 0.1, Z + 1.45, 0.42, "#6a6a68"); C(0.4, 0.02, (-60.0, CY + 0.1, Z + 1.66), SOUP, verts=16); steam(-60.0, CY + 0.1, Z + 1.5, 0.5)
B((0.05, 0.05, 0.8), (-59.8, CY + 0.2, Z + 1.9), P("#a0a0a0", rough=0.25), rot=(R(20), R(-15), 0), bevel=0)   # ladle
for k in range(4):
    for j in range(5 - k): bowl(-57.8 + j * 0.02, CY + 0.1, Z + 1.12 + k * 0.12 + j * 0.0, 0.18, soup=False)   # stack of empty bowls
for k in range(6): bowl(-56.6 + k * 0.5, CY - 0.1, Z + 1.12, 0.17)                              # filled bowls lined up
bowl(-61.6, CY - 0.15, Z + 1.12, 0.3, col="#e8d8b8")                                            # THE biggest bowl, set aside for Ren, with a spoon
B((0.04, 0.3, 0.02), (-61.3, CY - 0.15, Z + 1.32), P("#a0a0a0", rough=0.25), rot=(0, 0, R(30)), bevel=0)
SIGN = P("#2a2014", rough=0.5)
B((4.2, 0.12, 0.9), (XC + 1.0, CY, Z + 3.6), WOOD, bevel=0.03)
for s in (-1, 1): B((0.04, 0.04, 2.5), (XC + 1.0 + s * 1.8, CY, Z + 5.3), IRON, bevel=0)
W.text("SOUP  -  GRAY LINE", (XC + 1.0, CY - 0.08, Z + 3.45), 0.3, P("#efe4c8"))
B((1.2, 0.08, 1.6), (-55.5, Y1 - 0.42, Z + 2.2), P("#2e2a26"), bevel=0.02)                     # slate menu board
for k, ln in enumerate(("TODAY", "TURNIP SOUP", "BREAD (1)", "NO SECONDS")):
    W.text(ln, (-55.5, Y1 - 0.48, Z + 2.65 - k * 0.3), 0.13, P("#efe8dc", rough=0.9))

# ------------------------------------------------------------------ the gray hall: long plain tables and benches, the gilded GOLD HALL door
for row, y in enumerate((-4.6, -8.4)):
    for x0_ in (-69.5, -59.5):
        x = x0_ + 4.0
        B((8.0, 1.1, 0.1), (x, y, Z + 0.82), WOOD, bevel=0.02)
        for s in (-1, 1):
            B((0.12, 0.9, 0.8), (x + s * 3.6, y, Z + 0.4), WOOD, bevel=0)
            B((8.0, 0.35, 0.08), (x, y + s * 0.85, Z + 0.46), WOOD, bevel=0.01)
            for t_ in (-1, 1): B((0.1, 0.3, 0.42), (x + t_ * 3.5, y + s * 0.85, Z + 0.21), WOOD, bevel=0)
        for k in range(7):
            if rng.random() < 0.55: bowl(x - 3.0 + k * 1.0, y + rng.choice((-0.3, 0.3)), Z + 0.87, 0.15, soup=rng.random() < 0.5)
            if rng.random() < 0.3: B((0.25, 0.14, 0.1), (x - 2.8 + k * 1.0, y, Z + 0.92), P("#c8904a", rough=0.7), bevel=0.04)
for k in range(3): W.model("wooden_stool_02", (-52.2, -9.5 + k * 0.9, 0), height=0.5)
B((0.12, 1.7, 2.7), (X1 - 0.3, -7.0, Z + 1.35), GOLD(), bevel=0.02)                                 # the gilded door
for s in (-1, 1): B((0.16, 0.16, 2.9), (X1 - 0.35, -7.0 + s * 0.95, Z + 1.45), WHITE_STONE(), bevel=0.01)
B((0.12, 2.2, 0.45), (X1 - 0.38, -7.0, Z + 3.2), WHITE_STONE(), bevel=0.01)
W.text("GOLD HALL", (X1 - 0.45, -7.0, Z + 3.08), 0.24, P("#9a6a1c"), rot_z=R(-90))
W.model("metal_trash_can", (X0 + 0.7, -10.8, 0), height=0.7); W.model("wicker_basket_02", (X0 + 0.8, -2.3, 0), height=0.4, real=True)
W.model("wall_clock", (XC, Y0 + 0.4, Z + 4.8), height=0.5)

# ------------------------------------------------------------------ the hall, lived in: crumbs and spills, a chores board, a faded banner, a mop, a water barrel, trays, sconces, cobwebs, a drain
for k in range(40): B((0.03, 0.03, 0.015), (rng.uniform(-69, -52), rng.choice((-4.6, -8.4)) + rng.uniform(-0.45, 0.45), Z + 0.885), P("#c8a060"), bevel=0)
for k in range(3): o = C(rng.uniform(0.12, 0.25), 0.005, (rng.uniform(-68, -53), rng.choice((-4.6, -8.4)) + rng.uniform(-0.3, 0.3), Z + 0.875), SOUP, verts=12); o.scale = (1.4, 0.8, 1)
for k in range(4): o = C(rng.uniform(0.2, 0.4), 0.005, (rng.uniform(-69, -52), rng.uniform(-11, -2.5), Z + 0.012), P("#5a4a3a", rough=0.3), verts=12); o.scale = (1.5, 0.8, 1)   # spills on the floor
B((1.8, 0.08, 1.2), (-61.0, Y0 + 0.42, Z + 2.6), WOOD, bevel=0.02); B((1.6, 0.04, 1.0), (-61.0, Y0 + 0.46, Z + 2.6), P("#c8b898", rough=1.0), bevel=0)   # chores board
for k, ln in enumerate(("CHORES", "SCRUB POTS - TOMAS", "FLOOR - ELSA", "BINS - REN", "NO TALKING TO GOLD")):
    W.text(ln, (-61.0, Y0 + 0.49, Z + 3.0 - k * 0.17), 0.1 if k else 0.13, P("#2a2014") if k < 4 else P("#8a1f1f"), rot_z=math.pi)
for k in range(3): B((0.12, 0.02, 0.12), (-61.6 + k * 0.6, Y0 + 0.5, Z + 3.08), P("#c83a3a"), bevel=0)   # pins
B((3.2, 0.04, 1.2), (-66.0, Y0 + 0.42, Z + 5.0), P("#7a7a80", rough=1.0), bevel=0)                 # a faded banner
W.text("GRAY HALL", (-66.0, Y0 + 0.45, Z + 4.9), 0.28, P("#b8b4ac"), rot_z=math.pi)
C(0.25, 0.4, (X0 + 1.2, -9.0, Z + 0.2), P("#6a6a68", rough=0.4), verts=12); B((0.05, 0.05, 1.4), (X0 + 1.3, -9.0, Z + 0.8), WOOD, rot=(R(10), R(-10), 0), bevel=0)   # mop and bucket
B((0.3, 0.3, 0.12), (X0 + 1.4, -9.1, Z + 0.1), P("#a8a090", rough=1.0), bevel=0.05)
C(0.4, 1.0, (X0 + 1.0, -6.8, Z + 0.5), WOOD, verts=14); C(0.41, 0.05, (X0 + 1.0, -6.8, Z + 0.25), IRON, verts=14); C(0.41, 0.05, (X0 + 1.0, -6.8, Z + 0.8), IRON, verts=14)   # water barrel
C(0.36, 0.02, (X0 + 1.0, -6.8, Z + 1.0), P("#4a5a6a", rough=0.05), verts=14); B((0.05, 0.5, 0.05), (X0 + 1.1, -6.6, Z + 1.1), P("#8a7a5a"), rot=(R(-25), 0, 0), bevel=0)
for k in range(8): B((0.5, 0.36, 0.03), (-52.6, -3.0, Z + 0.9 + k * 0.035), P("#8a6a4a", rough=0.7), rot=(0, 0, R(rng.uniform(-6, 6))), bevel=0.005)   # tray stack
B((0.7, 0.7, 0.88), (-52.6, -3.0, Z + 0.44), WOOD, bevel=0.02)
for x in (-70.0, -65.8, -56.3):                                                                     # sconces on the south wall
    B((0.2, 0.2, 0.3), (x, Y0 + 0.5, Z + 3.0), IRON, bevel=0.02); C(0.04, 0.16, (x, Y0 + 0.55, Z + 3.25), P("#efe4c8"), verts=8)
    RW.cone(0.025, 0.06, (x, Y0 + 0.55, Z + 3.36), P("#ffd070", emit="#ffc050", strength=20), verts=6, rot_z=0)
for (cx, cy) in ((X0 + 0.4, Y0 + 0.4), (X1 - 0.4, Y0 + 0.4), (X0 + 0.4, Y1 - 0.4)):
    for j in range(5): B((0.005, 0.005, 0.7), (cx, cy, Z + H - 0.5 - j * 0.06), P("#d8d8e0", rough=0.5), rot=(R(30 + j * 25), 0, R(45)), bevel=0)   # cobwebs
B((0.5, 0.5, 0.02), (XC, -7.0, Z + 0.012), IRON, bevel=0)                                           # floor drain
for k in range(5): B((0.04, 0.46, 0.022), (XC - 0.2 + k * 0.1, -7.0, Z + 0.02), P("#14120e"), bevel=0)

# ------------------------------------------------------------------ people: Lina behind the counter, Ren in front with his tray, the gray line
import r6
cast = r6.load_cast(PROJ) if RW.PEOPLE else {}   # the storyboard stages its own cast
def who(k, x, y, yaw, pose="stand", face="neutralTalk"):
    if k in cast: return r6.avatar(k, cast[k], (x, y, Z), yaw=yaw, pose=pose, face=face)
who("lina", -61.4, CY + 0.9, 0, "presentPlate", "neutralTalk")
who("ren", -61.6, CY - 1.3, 180, "stand", "grin")
RW.extras(cast, [("gray_student_a", -59.8, CY - 1.9, 165, "stand", "deadpan"), ("gray_student_b", -58.6, CY - 2.6, 170, "stand", "neutralTalk"),
                 ("gray_student_a", -57.4, CY - 3.2, 190, "stand", "deadpan"),
                 ("gray_student_b", -66.0, -5.45, 180, "sit", "neutralTalk", 0.0, 0.5), ("gray_student_a", -64.5, -3.75, 0, "sit", "laugh", 0.0, 0.5),
                 ("gray_student_b", -55.0, -9.25, 180, "sit", "deadpan", 0.0, 0.5), ("gray_student_a", -53.5, -7.55, 0, "sit", "neutralTalk", 0.0, 0.5),
                 ("gray_student_a", -67.0, 2.9, 0, "reachForward", "neutralTalk")], seed=31)
# the hall at lunch: gray kids and a few worn-out workers along the benches, eating, talking, staring into their bowls
CAMS = ((-64.2, CY - 2.8), (-59.6, -4.5), (-56.5, 1.4)); taken = {(-66.0, -5.45), (-64.5, -3.75), (-55.0, -9.25), (-53.5, -7.55), (-59.8, CY - 1.9), (-58.6, CY - 2.6), (-57.4, CY - 3.2), (-67.0, 2.9), (-61.6, CY - 1.3)}   # the soup queue too
diners = []
for y in (-4.6, -8.4):
    for xc in (-65.5, -55.5):
        for s in (-1, 1):
            for k in range(7):   # 1.1 m apart: at 0.76 their shoulders and arms ran into each other (zaiyh)
                x = xc - 3.3 + k * 1.1; yy = y + s * 0.85
                if rng.random() > 0.5 or any(math.hypot(x - cx, yy - cy) < 1.6 for (cx, cy) in CAMS) or any(math.hypot(x - a, yy - b) < 1.0 for (a, b) in taken): continue
                tpl = rng.choice(("gray_student_a", "gray_student_b", "gray_student_a", "gray_student_b", "mom", "dad"))
                diners.append((tpl, x, yy, 0 if s > 0 else 180, rng.choice(("sitEat", "sitEat", "sitTalk", "sit")), rng.choice(("neutralTalk", "laugh", "deadpan", "gloomy", "grin", "eyesClosedTalk")), 0.0, 0.5))
                bowl(x, y + s * 0.3, Z + 0.87, 0.15)
                if rng.random() < 0.5: B((0.03, 0.18, 0.015), (x + 0.15, y + s * 0.3, Z + 0.89), P("#a0a0a0", rough=0.25), rot=(0, 0, R(rng.uniform(-30, 30))), bevel=0)   # spoon
                if rng.random() < 0.4: C(0.06, 0.12, (x - 0.2, y + s * 0.2, Z + 0.93), P("#9a8a70", rough=0.6), verts=10)   # cup
RW.extras(cast, diners, seed=32)

if __name__ == "__main__":
    VIEWS = {"wide":    ((-53.0, -11.0, 3.6), (-64.0, 2.0, 1.4), 16, 0),
             "counter": ((-64.2, CY - 2.8, 1.5), (-61.2, CY + 0.5, 1.4), 28, 2.8),
             "hearth":  ((-56.5, 1.4, 1.8), (-61.5, Y1 - 1.2, 1.3), 18, 0),
             "window":  ((-59.6, -4.5, 2.4), (-57.0, -110.0, -4.0), 20, 0)}
    base = os.path.splitext(OUT)[0]
    for v in VIEW.split(","):
        p_, a_, l_, fs = VIEWS[v]
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=0.0, save_blend=False)
