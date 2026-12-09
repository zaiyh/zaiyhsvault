"""Thaw Square (snow-footprints): Constable Pike's police hut with plaster casts of prints in its window, the clock
column, Dot's Doughnuts (where the mayor walks backwards to), St. Agnes Hospital at the top of the square, and the
trampled snow where Pike draws the line for the stride test. Grey noon by default; SET_LIGHT=sunrise for the coda.
Run:  blender -b -P scripts/blender/world/snow_square.py -- <out.png> [scale%] [view: wide | hut | doughnuts | hospital | test]"""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/snow_square.png")
scn = scene(); rng = random.Random(9)
from snowkit import *
VIEW = os.environ.get("SET_VIEW") or (sys.argv[sys.argv.index("--") + 3] if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 3 else "wide")
LIGHT = os.environ.get("SET_LIGHT", "noon")

snow_ground(0, 0, 120, 120)
box("trampled", (22, 18, 0.02), (0, -2, 0.0), mat("tramp", hexc("#d0d8e4"), 0.65), bevel=0)
box("square_paving", (8, 8, 0.05), (0, 4, 0.02), tmat("sq_pave", "cobblestone_floor_04", 1.4, tint=hexc("#e4e8ee"), tint_amt=0.7), bevel=0)   # shovelled round the clock, dusted again
# ------------------------------------------------------------------ the clock column (a landmark at the centre)
box("clock_base", (1.4, 1.4, 0.6), (0, 4, 0.3), mat("stone", hexc("#9a948c"), 0.7))
cyl("clock_post", 0.18, 3.6, (0, 4, 2.4), mat("iron", hexc("#2a3a34"), 0.4), verts=12)
box("clock_head", (1.0, 1.0, 1.0), (0, 4, 4.6), mat("iron", hexc("#2a3a34"), 0.4))
for rz in (0, 90, 180, 270):
    r = math.radians(rz); cx, cy = -math.sin(r) * 0.52, -math.cos(r) * 0.52
    cyl("face", 0.38, 0.03, (cx, 4 + cy, 4.6), mat("cface", hexc("#f4ecd8"), 0.4, emit=hexc("#fff4d8"), strength=0.4), rot=(math.radians(90), 0, r), verts=20)
box("clock_snow", (1.1, 1.1, 0.12), (0, 4, 5.16), SNOW)
# ------------------------------------------------------------------ Pike's police hut (west side, facing east)
HUT = (-9.0, 2.0)
box("hut", (3.0, 3.4, 2.8), (HUT[0], HUT[1], 1.4), mat("hut", hexc("#2a3a6a"), 0.6))
prism("hut_roof", 3.6, 3.8, 1.0, (HUT[0], HUT[1], 2.8), SNOW, rot_z=0)
box("hut_door", (0.1, 0.9, 2.0), (HUT[0] + 1.52, HUT[1] - 0.8, 1.0), mat("hut_door", hexc("#18223e"), 0.5))
box("hut_window", (0.1, 1.3, 0.9), (HUT[0] + 1.52, HUT[1] + 0.6, 1.6), mat("hut_win", hexc("#3a2a18"), 0.3, emit=hexc("#ffc070"), strength=1.8))
box("hut_sill", (0.4, 1.5, 0.08), (HUT[0] + 1.68, HUT[1] + 0.6, 1.13), SNOW)
for k in range(4):   # plaster casts of boot prints on the window shelf: white slabs with treads
    box("cast", (0.06, 0.18, 0.3), (HUT[0] + 1.66, HUT[1] + 0.12 + k * 0.32, 1.33), mat("plaster", hexc("#f4f0e6"), 0.7), bevel=0.02)
    box("cast_tread", (0.065, 0.1, 0.18), (HUT[0] + 1.69, HUT[1] + 0.12 + k * 0.32, 1.33), mat("tread", hexc("#c8c0b0"), 0.8), bevel=0)
sign("CONSTABLE", (HUT[0] + 1.58, HUT[1], 2.45), 2.4, 0.42, board="#f2ecd8", ink="#1a2a5a", rot_z=math.radians(90), size=0.26)
box("hut_lamp", (0.3, 0.3, 0.4), (HUT[0] + 1.6, HUT[1] - 1.5, 2.4), mat("blue_lamp", hexc("#2a4aa0"), 0.3, emit=hexc("#6a9aff"), strength=6))
box("measuring_board", (0.05, 1.2, 0.25), (HUT[0] + 1.56, HUT[1] - 0.2, 0.6), mat("ruler", hexc("#e8c84a"), 0.5))
for k in range(6): box("tick", (0.06, 0.02, 0.12), (HUT[0] + 1.58, HUT[1] - 0.75 + k * 0.22, 0.63), mat("tick", hexc("#1a1a1a"), 0.5), bevel=0)
# ------------------------------------------------------------------ Dot's Doughnuts (east side, facing west)
DOT = (10.0, 1.0)
_, DOT_DOOR = house(DOT[0], DOT[1], 6.0, 5.0, 4.2, "#f0a8c0", rng, door="#7a3a5a", lit=0.9, rot_z=math.radians(-90), name="dots", chimney=False)
sign("DOT'S DOUGHNUTS", (DOT[0] - 2.6, DOT[1], 3.6), 4.4, 0.6, board="#7a2a4a", ink="#ffe0ec", rot_z=math.radians(-90), lit=1.0)
bpy.ops.mesh.primitive_torus_add(major_radius=0.6, minor_radius=0.28, major_segments=12, minor_segments=6, location=(DOT[0] - 2.75, DOT[1], 4.6), rotation=(0, math.radians(90), 0))
dn = bpy.context.object; dn.data.materials.append(mat("dough", hexc("#d8964a"), 0.5))
bpy.ops.mesh.primitive_torus_add(major_radius=0.6, minor_radius=0.2, major_segments=12, minor_segments=6, location=(DOT[0] - 2.82, DOT[1], 4.6), rotation=(0, math.radians(90), 0))
bpy.context.object.data.materials.append(mat("icing", hexc("#f06a9a"), 0.4))
# the mayor's famous backwards trail to Dot's door: heels first, toes pointing away from where he went
prints([(DOT_DOOR[0] - 0.3, DOT_DOOR[1]), (2, -5), (-14, -9)], stride=0.5, glow=0.2, star=False)
# ------------------------------------------------------------------ St. Agnes Hospital (north, up the square)
house(0, 22, 16, 8, 9.5, "#e8e4dc", rng, door="#5a7a9a", lit=0.5, name="hospital", chimney=False)
sign("ST. AGNES HOSPITAL", (0, 17.9, 7.9), 8.0, 0.9, board="#2a5a7a", ink="#ffffff", size=0.55)
box("cross", (0.3, 0.1, 1.0), (0, 17.88, 9.2), mat("red_cross", hexc("#d83a3a"), 0.4, emit=hexc("#ff4a4a"), strength=1.0)); box("cross_h", (1.0, 0.1, 0.3), (0, 17.88, 9.2), mat("red_cross", hexc("#d83a3a"), 0.4, emit=hexc("#ff4a4a"), strength=1.0))
sign("NIGHT STAFF ENTRANCE", (5.2, 17.92, 2.6), 2.6, 0.35, board="#f2ecd8", ink="#2a3a5a", size=0.13)
# ------------------------------------------------------------------ the rest of the square: shops, lamps, banks, pines
for k, (x, wall) in enumerate(((-12, "#c8b090"), (12.5, "#a8c0a8"))):
    house(x, 16, 6.5, 6, 6.0, wall, rng, lit=0.4, name=f"sq_n{k}")
for k in range(3): house(-6 + k * 7, -18, 6.5, 6, rng.choice((5.0, 6.5)), rng.choice(("#d8c8a8", "#c0a8c8", "#a8b8c8")), rng, lit=0.3, rot_z=math.radians(180), name=f"sq_s{k}")
for (x, y) in ((-5, -6), (5, -6), (-5, 10), (5, 10)): model("street_lamp_01", (x, y, 0), height=4.2)
for (x, y, w) in ((-14, -4, 3.0), (14, -6, 2.4), (-3, 12.5, 2.0), (6, -11, 2.8)): bank(x, y, w, 1.0, 0.8, rng)
for k in range(10): pine(rng.choice((-1, 1)) * rng.uniform(18, 26), rng.uniform(-14, 20), rng.uniform(5, 8), rng)
for k in range(30):   # the town's tangle of old trails crossing the square
    a = rng.uniform(0, math.pi); x0, y0 = rng.uniform(-12, 12), rng.uniform(-12, 12)
    prints([(x0, y0), (x0 + math.cos(a) * 6, y0 + math.sin(a) * 6)], stride=0.5, glow=rng.choice((0, 0, 0.1, 0.2)), star=False)
# the stride test: Pike's chalk line beside the trail, and the tape on the snow
LINE = (-3.0, -4.0)
box("test_line", (0.08, 7.0, 0.015), (LINE[0], LINE[1], 0.012), mat("chalk", hexc("#e84a3a"), 0.6), bevel=0)
box("tape", (0.06, 1.0, 0.01), (LINE[0] + 0.5, LINE[1] - 1.5, 0.02), mat("tape_y", hexc("#e8c84a"), 0.4), bevel=0)
prints([(LINE[0] + 0.9, LINE[1] - 3.4), (LINE[0] + 0.9, LINE[1] + 3.4)], stride=1.0, glow=0.0)   # the old metre-long trail

if LIGHT == "sunrise":   # the coda: warm, low, golden-pink
    sky("#5a78c0", "#ffc890", 0.7, mid="#f0a8a0")
    sun = light("sun", "SUN", (0, 0, 30), hexc("#ffb070"), 3.5, rot=(math.radians(76), 0, math.radians(-120)))
    light("blue_fill", "SUN", (0, 0, 30), hexc("#8aa0e8"), 0.5, rot=(math.radians(35), 0, math.radians(60)))
    fog("#ffd0a8", 0.0035); HAZE = "#f0c8b8"
else:                    # cold noon, sun breaking through: crisp shadows, the whole town watching
    sky("#5c74a4", "#dcdce4", 0.6, mid="#a8b8d0")
    sun = light("sun", "SUN", (0, 0, 30), hexc("#fff0d8"), 4.2, rot=(math.radians(48), 0, math.radians(35))); sun.data.angle = math.radians(2)
    light("blue_fill", "SUN", (0, 0, 30), hexc("#8aa8e8"), 0.6, rot=(math.radians(40), 0, math.radians(215)))
    fog("#c4ccd8", 0.0035); HAZE = "#cfd4dc"
backdrop(HAZE, rng, centre=(0, 2), r0=36)
flakes(0, 0, 24, 20, 7, 300, rng)

SPOTS = {"hut_door": (HUT[0] + 2.2, HUT[1] - 0.8), "dots_door": DOT_DOOR, "line": LINE, "clock": (0, 2.6)}
if __name__ == "__main__":
    VIEWS = {"wide": ((-2.0, -11.5, 6.5), (0, 6.0, 2.5), 18, 8.0),                      # the square: hut, clock, Dot's, the hospital
             "hut": ((HUT[0] + 6.5, HUT[1] - 4.5, 1.6), (HUT[0] + 1.5, HUT[1], 1.5), 24, 4.0),   # Pike's hut and its plaster casts
             "doughnuts": ((DOT[0] - 9.0, DOT[1] - 4.0, 1.7), (DOT[0] - 2.5, DOT[1], 2.4), 22, 4.0),
             "hospital": ((3.0, 7.0, 1.6), (0, 18, 6.0), 22, 8.0),                               # looking up at the hospital and its sign
             "test": ((LINE[0] + 3.5, LINE[1] - 6.0, 1.6), (LINE[0] + 0.5, LINE[1], 0.3), 24, 4.0)}   # the line, the tape, the old trail
    p_, a_, l_, fs = VIEWS[VIEW]
    render(OUT, SCALE, camera(p_, a_, lens=l_, fstop=fs), exposure=0.0, save_blend=False)
