"""Our home inside (snow-footprints): the small kitchen (fridge with the letter face down, the table where the fresh
bread lands, the sled jar on the windowsill) and the front hall (blue door, the mat where the two pairs of boots stand,
Mum's coat on its hook). Built without a front wall: cameras look toward +y. The kitchen is warm morning light, the hall
is cold moonlight from the door's window (the 2 a.m. watch).
Run:  blender -b -P scripts/blender/world/snow_home.py -- <out.png> [scale%] [view: kitchen | fridge | hall | boots]"""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/snow_home.png")
scn = scene(); rng = random.Random(5)
from snowkit import *
VIEW = os.environ.get("SET_VIEW") or (sys.argv[sys.argv.index("--") + 3] if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 3 else "kitchen")

FLOOR = tmat("floor", "old_wood_floor", 1.4)
WALL_K = mat("wall_k", hexc("#e8d6a8"), 0.8)      # kitchen: butter yellow
WALL_H = mat("wall_h", hexc("#a8b8a0"), 0.8)      # hall: sage
WOOD = mat("wood", hexc("#8a5a3a"), 0.6); WHITE = mat("white", hexc("#f2efe6"), 0.45); STEEL = mat("steel", hexc("#9aa0a8"), 0.35)
H = 2.8

# ------------------------------------------------------------------ shell: kitchen x -3..3, hall x 3.2..6.8, back wall y = 2.5
box("floor", (11, 7, 0.1), (1.9, -1, -0.05), FLOOR, bevel=0)
box("ceil", (11, 7, 0.1), (1.9, -1, H + 0.05), mat("ceil", hexc("#d8ccb0"), 0.9), bevel=0)
box("back_k", (6.2, 0.2, H), (0, 2.6, H / 2), WALL_K, bevel=0)
box("back_h", (3.8, 0.2, H), (5.0, 2.6, H / 2), WALL_H, bevel=0)
box("left", (0.2, 7, H), (-3.1, -1, H / 2), WALL_K, bevel=0)
box("divide", (0.2, 7, H), (3.1, -1, H / 2), WALL_K, bevel=0)
box("doorway", (0.24, 1.0, 2.1), (3.1, -0.2, 1.05), mat("gap", hexc("#1a120c"), 0.9), bevel=0)   # dark doorway between the rooms
box("right", (0.2, 7, H), (6.9, -1, H / 2), WALL_H, bevel=0)
for x0, x1, m in ((-3, 3, "#b89a6a"), (3.2, 6.8, "#7a8a70")):   # wainscot and skirting
    box("wainscot", (x1 - x0, 0.04, 0.9), ((x0 + x1) / 2, 2.48, 0.45), mat("wsc", hexc(m), 0.7), bevel=0)
    box("rail", (x1 - x0, 0.06, 0.05), ((x0 + x1) / 2, 2.46, 0.92), WHITE, bevel=0)

# ------------------------------------------------------------------ kitchen
FRIDGE = (-2.3, 2.1)
box("fridge", (0.9, 0.75, 1.9), (FRIDGE[0], FRIDGE[1], 0.95), mat("fridge", hexc("#e8ece8"), 0.3))
box("fridge_line", (0.92, 0.02, 0.02), (FRIDGE[0], FRIDGE[1] - 0.38, 1.3), STEEL, bevel=0)
box("handle", (0.04, 0.05, 0.35), (FRIDGE[0] + 0.35, FRIDGE[1] - 0.4, 1.0), STEEL)
LETTER = (FRIDGE[0] - 0.08, FRIDGE[1] - 0.385, 1.55)
box("letter", (0.3, 0.01, 0.4), LETTER, mat("paper_back", hexc("#efe8d8"), 0.8), rot=(0, math.radians(-4), 0), bevel=0)   # face down: blank back
cyl("magnet", 0.035, 0.02, (LETTER[0], LETTER[1] - 0.012, LETTER[2] + 0.15), mat("magnet", hexc("#e04a3a"), 0.4), rot=(math.radians(90), 0, 0))
for (x, z, c) in ((-2.0, 1.75, "#f2c230"), (-2.55, 1.15, "#5aa0e0")):   # a child's drawing and a fridge magnet
    box("fdraw", (0.22, 0.01, 0.18), (x, FRIDGE[1] - 0.385, z), mat("fd", hexc(c), 0.8), bevel=0)
box("counter", (2.6, 0.6, 0.9), (0.2, 2.2, 0.45), WOOD); box("counter_top", (2.7, 0.66, 0.05), (0.2, 2.2, 0.92), mat("ctop", hexc("#d8d0c0"), 0.5), bevel=0)
for k in range(4): box("drawer", (0.55, 0.02, 0.3), (-0.8 + k * 0.66, 1.89, 0.6), mat("drawer", hexc("#7a4a2e"), 0.6), bevel=0.01)
box("stove", (0.7, 0.6, 0.9), (1.9, 2.2, 0.45), mat("stove", hexc("#3a3a3e"), 0.5))
for dx in (-0.15, 0.15): cyl("ring", 0.1, 0.02, (1.9 + dx, 2.1, 0.92), STEEL)
model("vintage_electric_kettle", (1.75, 2.15, 0.92), height=0.25)
# window over the counter: snowy blue morning outside, frost in the corners; the sled jar on the sill
box("window", (1.4, 0.05, 1.0), (0.2, 2.5, 1.7), mat("win", hexc("#a8c8f0"), 0.1, emit=hexc("#c8e0ff"), strength=1.6), bevel=0)
for dx in (-0.72, 0, 0.72): box("mull", (0.06, 0.08, 1.06), (0.2 + dx, 2.46, 1.7), WHITE, bevel=0)
box("sill", (1.6, 0.25, 0.06), (0.2, 2.38, 1.17), WHITE, bevel=0)
for dx in (-0.6, 0.6): box("frost", (0.25, 0.02, 0.2), (0.2 + dx, 2.47, 1.3), mat("frost", hexc("#ffffff"), 0.3, emit=hexc("#ffffff"), strength=0.8), bevel=0)
JAR = (0.55, 2.38, 1.2)
cyl("jar", 0.09, 0.22, (JAR[0], JAR[1], JAR[2] + 0.11), mat("glass", hexc("#cfe4ee"), 0.05), verts=20)
cyl("jar_lid", 0.095, 0.03, (JAR[0], JAR[1], JAR[2] + 0.235), mat("lid", hexc("#c8a040"), 0.35), verts=20)
for k in range(7): cyl("coin", 0.03, 0.008, (JAR[0] + rng.uniform(-0.04, 0.04), JAR[1] + rng.uniform(-0.04, 0.04), JAR[2] + 0.02 + k * 0.012), mat("coin", hexc("#e0b848"), 0.3), verts=12)
box("jar_label", (0.1, 0.005, 0.05), (JAR[0], JAR[1] - 0.09, JAR[2] + 0.1), mat("label", hexc("#f4ecd8"), 0.8), bevel=0)
text("SLED", (JAR[0], JAR[1] - 0.095, JAR[2] + 0.09), 0.03, mat("ink2", hexc("#2a3a5a"), 0.6))
# the table and the fresh bread
TABLE = (0.0, 0.0)
box("table_top", (1.4, 0.9, 0.06), (TABLE[0], TABLE[1], 0.76), WOOD)
for sx in (-0.6, 0.6):
    for sy in (-0.38, 0.38): box("leg", (0.07, 0.07, 0.74), (TABLE[0] + sx, TABLE[1] + sy, 0.37), WOOD)
box("cloth", (0.9, 0.6, 0.01), (TABLE[0], TABLE[1], 0.795), mat("cloth", hexc("#c84a3a"), 0.8), bevel=0)
BREAD = (TABLE[0] + 0.1, TABLE[1] + 0.05, 0.8)
loaf(*BREAD, rot=0.2)
box("board", (0.5, 0.3, 0.02), (BREAD[0], BREAD[1], 0.79), mat("bboard", hexc("#b8885a"), 0.6), bevel=0.01)
for (x, y, r) in ((-0.95, 0.0, 90), (0.95, 0.0, -90)):
    box("chair_seat", (0.45, 0.45, 0.05), (x, y, 0.46), WOOD); box("chair_back", (0.05, 0.45, 0.5), (x + (0.22 if x < 0 else -0.22) * -1, y, 0.72), WOOD)
    for sx in (-0.18, 0.18):
        for sy in (-0.18, 0.18): box("cleg", (0.04, 0.04, 0.44), (x + sx, y + sy, 0.22), WOOD, bevel=0)
cyl("lamp_cord", 0.008, 0.6, (0, 0, H - 0.3), STEEL); cyl("lamp_shade", 0.22, 0.18, (0, 0, H - 0.65), mat("shade", hexc("#2a5a4a"), 0.5), verts=16)
light("lamp", "POINT", (0, 0, H - 0.8), hexc("#ffc880"), 110, 0.2)
light("k_fill", "AREA", (0, -3.0, 2.4), hexc("#ffe0b0"), 50, 2.0, (math.radians(55), 0, 0))
for k in range(3):   # upper cabinets, a plate rack, pans: a lived-in kitchen
    box("upper", (0.6, 0.35, 0.7), (-1.0 + k * 0.62 if k < 2 else 1.85, 2.32, 2.25), mat("upper", hexc("#7a4a2e"), 0.6), bevel=0.02)
for k in range(5): cyl("plate", 0.12, 0.015, (1.15 + k * 0.05, 2.35, 1.35), mat(f"plate{k % 2}", hexc(("#f2efe6", "#5a8ac0")[k % 2]), 0.4), rot=(0, math.radians(90), 0), verts=20)
for dx in (-0.15, 0.15): cyl("pan", 0.11, 0.08, (1.9 + dx, 2.1, 0.97), mat("pan", hexc("#2a2a2e"), 0.4), verts=16)
box("towel", (0.25, 0.02, 0.35), (1.9, 1.88, 0.7), mat("towel", hexc("#e8e0c8"), 0.9), bevel=0)
for k in range(3): box("towel_str", (0.25, 0.022, 0.03), (1.9, 1.88, 0.6 + k * 0.08), mat("tstr", hexc("#c84a3a"), 0.9), bevel=0)
box("rug", (1.9, 1.3, 0.012), (0, 0, 0.006), mat("rug", hexc("#4a6a8a"), 0.95, noise=0.2), bevel=0)
model("potted_plant_02", (-2.6, 0.2, 0), height=0.8)
model("fancy_picture_frame_01", (-1.0, 2.49, 1.75), height=0.4, real=True)
model("wall_clock", (-1.2, 2.48, 2.1), height=0.35)
box("calendar", (0.35, 0.01, 0.45), (-3.0 + 0.02, 0.6, 1.6), mat("cal", hexc("#f4ecd8"), 0.8), rot=(0, 0, math.radians(90)), bevel=0)
box("shelf", (0.06, 0.9, 0.04), (-2.96, -0.6, 1.8), WOOD, bevel=0)
for k in range(4): cyl("tin", 0.06, 0.16, (-2.95, -0.95 + k * 0.22, 1.9), mat(f"tin{k}", hexc(("#c84a3a", "#e8c040", "#4a8ac8", "#5a9a5a")[k]), 0.4))
light("window_light", "AREA", (0.2, 3.2, 1.8), hexc("#bcd6ff"), 60, 1.4, (math.radians(-90), 0, 0))

# ------------------------------------------------------------------ the front hall: the door is in the right wall (x = 6.8)
DOOR = (6.75, 0.6)
box("hdoor", (0.08, 1.0, 2.1), (DOOR[0], DOOR[1], 1.05), mat("hdoor", hexc("#3a6ec8"), 0.5), bevel=0.02)   # our blue door, inside
box("hdoor_win", (0.1, 0.4, 0.5), (DOOR[0] - 0.01, DOOR[1], 1.7), mat("moonwin", hexc("#9ab8f0"), 0.1, emit=hexc("#a8c4ff"), strength=1.8), bevel=0)
box("hdoor_knob", (0.06, 0.06, 0.06), (DOOR[0] - 0.08, DOOR[1] - 0.38, 1.0), mat("brass", hexc("#d0a848"), 0.3))
MAT = (6.1, 0.6)
box("doormat", (0.7, 1.1, 0.02), (MAT[0], MAT[1], 0.01), mat("doormat", hexc("#8a6a3a"), 0.95, noise=0.2), bevel=0)
def boot(x, y, col, tape=None, rot=90, star=False):
    m = mat("boot" + col, hexc(col), 0.6)
    box("boot_foot", (0.14, 0.3, 0.1), (x, y, 0.07), m, rot=(0, 0, math.radians(rot)), bevel=0.03)
    box("boot_shaft", (0.14, 0.14, 0.22), (x - 0.08 * math.sin(math.radians(rot)), y + 0.08 * math.cos(math.radians(rot)), 0.2), m, rot=(0, 0, math.radians(rot)), bevel=0.03)
    if tape:
        for z in (0.08, 0.2): box("tape", (0.16 if z > 0.1 else 0.16, 0.16 if z > 0.1 else 0.32, 0.035), (x - (0.08 if z > 0.1 else 0) * math.sin(math.radians(rot)), y + (0.08 if z > 0.1 else 0) * math.cos(math.radians(rot)), z), mat("tape", hexc(tape), 0.3), rot=(0, 0, math.radians(rot)), bevel=0.01)
BOOTS_NEW = [(MAT[0] - 0.1, MAT[1] - 0.35), (MAT[0] - 0.1, MAT[1] - 0.12)]      # mine: new, brown
BOOTS_TAPED = [(MAT[0] - 0.1, MAT[1] + 0.15), (MAT[0] - 0.1, MAT[1] + 0.38)]    # Mum's: grey, silver tape (split at 2 a.m.)
for (x, y) in BOOTS_NEW: boot(x, y, "#9a6438")
for (x, y) in BOOTS_TAPED: boot(x, y, "#6e6a66", tape="#d8dce2")
for k, (y, col) in enumerate(((-0.6, "#2e6a6e"), (-0.25, "#3a6ea5"))):   # coat hooks: Mum's teal coat, my blue scarf
    box("hook", (0.04, 0.04, 0.12), (6.82, y, 1.75), STEEL)
    box("coat" if k == 0 else "scarf", (0.12, 0.45 if k == 0 else 0.18, 0.9 if k == 0 else 0.6), (6.7, y, 1.25 if k == 0 else 1.4), mat(f"hang{k}", hexc(col), 0.85), bevel=0.04)
box("hook_rail", (0.04, 0.9, 0.08), (6.86, -0.45, 1.8), WOOD, bevel=0)
STEP = (5.0, 1.9)   # the little bench where Mum sits to change boots
box("bench_seat", (1.2, 0.4, 0.06), (STEP[0], STEP[1], 0.45), WOOD); [box("bleg", (0.06, 0.35, 0.42), (STEP[0] + s * 0.5, STEP[1], 0.21), WOOD) for s in (-1, 1)]
model("hanging_picture_frame_01", (4.4, 2.48, 1.7), height=0.5)
box("runner", (2.6, 0.8, 0.015), (4.6, 0.4, 0.008), mat("runner", hexc("#7a2f3a"), 0.9, noise=0.15), bevel=0)
light("moon", "AREA", (8.0, 0.6, 1.7), hexc("#9ab8ff"), 40, 0.5, (0, math.radians(-90), 0))   # through the door's window
light("moon_pool", "AREA", (6.2, 0.6, 2.5), hexc("#a8c4ff"), 90, 0.7, (0, math.radians(-25), 0))   # the window's light falling on the mat
light("hall_fill", "AREA", (4.5, -2.0, 2.5), hexc("#6a80c0"), 40, 2.0, (math.radians(35), 0, 0))     # night-blue fill: dark, never black
light("boot_key", "AREA", (5.3, 0.2, 0.9), hexc("#c8d8ff"), 12, 0.5, (0, math.radians(-70), 0))   # soft key on the boots for close-ups
light("hall_glow", "POINT", (3.6, -0.2, 1.6), hexc("#ffb870"), 25, 0.3)                            # the kitchen's warmth through the doorway

sky("#1a2240", "#3a4a70", 0.4)
SPOTS = {"fridge": FRIDGE, "table": TABLE, "jar": JAR[:2], "door": DOOR, "mat": MAT, "step": STEP}
if __name__ == "__main__":
    VIEWS = {"kitchen": ((0.6, -3.4, 1.55), (-0.3, 1.6, 1.0), 20, 4.0),               # the room: table, bread, fridge, window
             "fridge": ((LETTER[0] + 0.35, LETTER[1] - 1.1, 1.5), LETTER, 40, 2.8),   # plant shot: the letter, face down
             "hall": ((3.6, -2.6, 1.5), (6.4, 0.9, 0.9), 20, 4.0),                     # the hall: door, mat, bench, hooks
             "boots": ((5.2, 0.0, 0.55), (MAT[0] - 0.1, MAT[1], 0.1), 30, 2.0)}              # low on the two pairs of boots
    p_, a_, l_, fs = VIEWS[VIEW]
    render(OUT, SCALE, camera(p_, a_, lens=l_, fstop=fs), exposure=0.0, save_blend=False)
