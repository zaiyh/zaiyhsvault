"""The square under the town hall at golden hour: the debate (Grandma Blueberry, art-bible.md sections 1, 3, 5, 8).
Run:  blender -b -P scripts/blender/world/town_square.py -- <out.png> [scale%] [view: wide | stage]
The hall: tall, white, perfectly symmetrical, with columns, a clock tower, a spire; the mayor's banner hangs down the
tower, and his office window sits under the clock. In front, the debate stage with its podium, flags and bunting;
crooked blocky townhouses close the square. Golden light floods everything warm, so the mayor's blue will stand alone."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/town_square.png")
scn = scene(); rng = random.Random(11)
VIEW = os.environ.get("SET_VIEW") or sys.argv[sys.argv.index("--") + 3] if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 3 else "wide"

M_COBBLE = tmat("cobbles", "cobblestone_floor_04", 1.4)
M_HALL = mat("hall", hexc("#f4efe4"), 0.45, noise=0.06)   # clean white: too perfect, like a photo of a building
M_WHITE = mat("trim", hexc("#f6f1e6"), 0.5)
M_SPIRE = mat("spire", hexc("#4f5660"), 0.6)
M_GOLD = mat("gold", hexc("#d9ac4a"), 0.35)
M_DARK = mat("hall_win", hexc("#2a2a30"), 0.2)
M_OFFICE = mat("office", hexc("#0c1430"), 0.3, emit=hexc("#9fc0ff"), strength=6.0)
M_STAGE = tmat("stage", "rough_wood", 1.0, tint=hexc("#9a6a44"), tint_amt=0.6)
M_SKIRT = mat("skirt", hexc("#c23a32"), 0.8)                    # red stage skirt: warm, not blue
PASTELS = ["#e0b49a", "#d9c79a", "#e6a99a", "#c9c09a", "#edd08a", "#d8a47a"]
WARM = mat("win_warm", hexc("#2a1a10"), 0.4, emit=hexc("#ffb15a"), strength=2.5)

# ------------------------------------------------------------------ ground
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -20, 0)); g = bpy.context.object; g.scale = (90, 80, 1)
bpy.ops.object.transform_apply(scale=True); g.data.materials.append(M_COBBLE)

# ------------------------------------------------------------------ the town hall (front face at y = -5)
box("hall", (26, 10, 14), (0, 0, 7), M_HALL, bevel=0.05)
box("hall_base", (27, 11, 1.0), (0, 0, 0.5), M_WHITE)
box("hall_cornice", (27.2, 10.8, 0.8), (0, 0, 14.2), M_WHITE)
prism("pediment", 12, 2.0, 2.6, (0, -5.2, 14.6), M_WHITE, rot_z=math.radians(90))
for i in range(8):   # columns, perfectly even
    x = -10.5 + i * 3.0
    cyl("column", 0.45, 9.0, (x, -5.8, 5.5), M_WHITE, verts=16); box("capital", (1.2, 1.2, 0.35), (x, -5.8, 10.15), M_WHITE)
box("portico_roof", (24, 2.2, 0.6), (0, -5.8, 10.6), M_WHITE)
for k in range(4): box("step", (14 - k * 0.6, 1.0, 0.25), (0, -7.4 + k * 0.5, 0.125 + k * 0.25), M_WHITE)
box("door", (3.0, 0.2, 5.0), (0, -5.05, 3.5), mat("door", hexc("#5a3a28"), 0.4))
for row in range(2):
    for i in range(6):
        x = (-10.5 + i * 4.2) if i < 3 else (2.1 + (i - 3) * 4.2)
        box("hall_window", (1.6, 0.15, 2.6), (x, -5.05, 4.5 + row * 5.0), M_DARK, bevel=0)
        box("hall_frame", (1.9, 0.1, 2.9), (x, -5.0, 4.5 + row * 5.0), M_WHITE, bevel=0)
box("tower", (7, 7, 22), (0, 1, 25.5), M_HALL, bevel=0.05)
box("tower_cap", (8, 8, 1.0), (0, 1, 36.9), M_WHITE)
prism("spire", 7.6, 7.6, 7.0, (0, 1, 37.4), M_SPIRE, rot_z=math.radians(90))
cyl("clock", 1.8, 0.3, (0, -2.65, 33.0), M_WHITE, rot=(math.radians(90), 0, 0), verts=32)
box("hand_h", (0.15, 0.1, 1.0), (0, -2.85, 32.6), M_SPIRE, bevel=0); box("hand_m", (0.12, 0.1, 1.5), (0, -2.85, 33.6), M_SPIRE, bevel=0)   # six o'clock
box("office_window", (1.6, 0.12, 2.4), (0, -2.56, 29.0), M_OFFICE, bevel=0)
box("office_frame", (2.0, 0.1, 2.8), (0, -2.52, 29.0), M_GOLD, bevel=0)
light("office", "POINT", (0, -3.6, 29.0), hexc("#9fc0ff"), 400, 0.5)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -2.62, 20.5), rotation=(math.radians(90), 0, 0))   # banner down the tower
ban = bpy.context.object; ban.scale = (5.6, 11.2, 1); ban.data.materials.append(banner_mat())
box("banner_border", (6.2, 0.05, 11.8), (0, -2.58, 20.5), mat("navy", hexc("#14246e"), 0.6, emit=hexc("#14246e"), strength=0.3), bevel=0)
for s in (-1, 1): cyl("banner_rod", 0.08, 6.2, (0, -2.7, 26.15 if s > 0 else 14.85), M_GOLD, rot=(0, math.radians(90), 0))
drop_mesh("hall_drop", 1.6, (4.6, -5.25, 12.0), mat("drop", hexc("#1b3cff"), 0.3, emit=hexc("#1b3cff"), strength=0.8))

# ------------------------------------------------------------------ the debate stage, right under the banner
SY = -13.0
box("stage", (10, 5, 1.1), (0, SY, 0.55), M_STAGE)
box("stage_skirt", (10.1, 0.08, 0.9), (0, SY - 2.52, 0.5), M_SKIRT, bevel=0)
for k in range(3): box("stage_step", (2.0, 0.5, 0.35 * (k + 1)), (3.6, SY - 2.75 - 0.5 * (2 - k), 0.175 * (k + 1)), M_STAGE)
# podiums at the R6 cast's chest (about 0.9 above the stage): at 1.3 they hid the speakers' mouths
box("podium", (1.0, 0.6, 0.85), (-1.4, SY - 0.6, 1.525), M_STAGE); box("podium_top", (1.12, 0.72, 0.06), (-1.4, SY - 0.6, 1.98), M_GOLD)
box("podium_plate", (0.7, 0.05, 0.3), (-1.4, SY - 0.93, 1.6), M_GOLD)
cyl("mic_stand", 0.02, 0.32, (-1.4, SY - 0.75, 2.17), M_SPIRE); box("mic", (0.07, 0.12, 0.07), (-1.4, SY - 0.82, 2.36), M_SPIRE)
box("podium2", (1.0, 0.6, 0.85), (1.4, SY - 0.6, 1.525), M_STAGE); box("podium2_top", (1.12, 0.72, 0.06), (1.4, SY - 0.6, 1.98), M_STAGE)   # Grandma's: plainer
for s in (-1, 1):
    cyl("flagpole", 0.05, 5.0, (s * 4.6, SY + 2.0, 3.6), M_GOLD)
    box("flag", (1.4, 0.03, 0.9), (s * 4.6 + s * 0.7, SY + 2.0, 5.5), mat("flag", hexc("#e8c44a"), 0.8), bevel=0)
for k in range(6):   # crowd barriers
    box("barrier", (2.2, 0.08, 0.9), (-6.6 + k * 2.6, SY - 6.0, 0.6), mat("barrier", hexc("#d9d2c2"), 0.5), bevel=0.01)

def bunting(y, z, x0, x1, n):
    cols = [mat(f"bunt{i}", hexc(h), 0.8) for i, h in enumerate(("#d65a4a", "#e8c44a", "#f2e6c8", "#e88a5a"))]
    for k in range(n):
        t = (k + 0.5) / n; x = x0 + (x1 - x0) * t; zz = z - 1.2 * 4 * t * (1 - t)
        prism("pennant", 0.45, 0.02, -0.6, (x, y, zz), cols[k % 4])
bunting(SY + 3.0, 8.0, -16, 16, 28); bunting(-24, 7.0, -20, 20, 30)

# ------------------------------------------------------------------ crooked blocky townhouses close the square
def townhouse(x, y, w, rot_z):
    H = rng.choice((7.5, 9.0, 10.5)); root = bpy.data.objects.new("townhouse", None); scn.collection.objects.link(root)
    root.location = (x, y, 0); root.rotation_euler = (0, math.radians(rng.uniform(-2.5, 2.5)), rot_z)
    wall = tmat("tw", rng.choice(("painted_plaster_wall", "worn_plaster_wall", "yellow_plaster_02")), 2.5, tint=hexc(rng.choice(PASTELS)), tint_amt=0.6)
    box("tbody", (w, 6, H), (x, y, H / 2), wall, parent=root)
    prism("troof", w + 0.6, 6.6, 2.6, (x, y, H), tmat("troof", "clay_roof_tiles_02", 2.0), rot_z=math.radians(90), parent=root)
    for fl in range(int(H // 3)):
        for c in range(int(w // 2.4)):
            wx = x - w / 2 + (c + 0.5) * w / int(w // 2.4)
            if fl == 0 and c == 0: box("tdoor", (1.1, 0.2, 2.2), (wx, y - 3.0, 1.1), mat("td", hexc(rng.choice(("#4f6b4a", "#7a2f2a", "#b88a2e"))), 0.6), parent=root); continue
            box("twin", (1.0, 0.15, 1.4), (wx, y - 3.02, 1.7 + fl * 3.0), WARM if rng.random() < 0.6 else M_DARK, bevel=0, parent=root)
            box("tsill", (1.3, 0.3, 0.12), (wx, y - 3.1, 0.95 + fl * 3.0), M_WHITE, parent=root)
    if rng.random() < 0.5: box("awning", (w * 0.8, 1.4, 0.12), (x, y - 3.6, 3.0), mat("aw", hexc(rng.choice(("#d65a4a", "#e8c44a", "#5f9a4a"))), 0.8), rot=(math.radians(-12), 0, 0), parent=root)
    cyl("aerial", 0.03, 1.8, (x + 1, y, H + 3.2), M_SPIRE, parent=root)
for side in (-1, 1):
    for k in range(4):   # facing into the square from both sides
        x = side * 22; y = -8 - k * 7.5
        townhouse(x, y, 7.0, math.radians(-90 * side))
for k in range(6): townhouse(-25 + k * 10, -38, 9.5, math.radians(180))

for (x, y) in ((-8, -19), (8, -19), (-12, -9), (12, -9)): model("street_lamp_01", (x, y, 0), height=4.6)
for (x, y, r) in ((-14, -20, 90), (14, -20, -90)): model("painted_wooden_bench", (x, y, 0), rot_z=math.radians(r), height=0.95)
for (x, y) in ((-6, -7.0), (6, -7.0)): model("planter_box_01", (x, y, 0), height=0.7)

# ------------------------------------------------------------------ golden hour
world = bpy.data.worlds.new("gold"); scn.world = world; world.use_nodes = True; wn = world.node_tree
bg = wn.nodes["Background"]; tc = wn.nodes.new("ShaderNodeTexCoord"); sep = wn.nodes.new("ShaderNodeSeparateXYZ")
ramp = wn.nodes.new("ShaderNodeValToRGB"); el = ramp.color_ramp.elements
el[0].position = 0.0; el[0].color = list(hexc("#ffd68a")) + [1]; el[1].position = 0.55; el[1].color = list(hexc("#f0a060")) + [1]
mid = el.new(0.18); mid.color = list(hexc("#ffc070")) + [1]
wn.links.new(tc.outputs["Generated"], sep.inputs[0]); wn.links.new(sep.outputs["Z"], ramp.inputs["Fac"]); wn.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 1.0
sun = light("sun", "SUN", (0, 0, 30), hexc("#ffbe5c"), 5.0, rot=(math.radians(74), 0, math.radians(-35))); sun.data.angle = math.radians(2)
fog = mat("fog", (1, 1, 1)); fn = fog.node_tree; fn.nodes.remove(fn.nodes["Principled BSDF"])
vol = fn.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = 0.0012; vol.inputs["Color"].default_value = list(hexc("#ffd2a0")) + [1]
fn.links.new(vol.outputs["Volume"], fn.nodes["Material Output"].inputs["Volume"])
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -15, 20)); fb = bpy.context.object; fb.scale = (100, 90, 40); fb.data.materials.append(fog)

if __name__ == "__main__":   # run directly: render the preview views; imported: just build the set
    VIEWS = {"wide": ((5.0, -32.0, 1.8), (0, -4, 16), 20, 8.0),      # the whole hall over the square, banner and window
             "stage": ((-2.6, -18.2, 1.5), (-1.2, SY - 0.6, 4.0), 24, 2.8)}   # low on the podium, banner towering behind
    p_, a_, l_, fs = VIEWS[VIEW]
    render(OUT, SCALE, camera(p_, a_, lens=l_, fstop=fs), exposure=-0.2)
