"""Frost Lane at blue dawn (snow-footprints): our little house and porch, Mr. Lund's tall dark house next door, the
houses across the lane, and the boot trail glowing out of our gate toward the bakery. Recurring landmark: our blue door.
Run:  blender -b -P scripts/blender/world/snow_lane.py -- <out.png> [scale%] [view: wide | porch | trail]"""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/snow_lane.png")
scn = scene(); rng = random.Random(23)
from snowkit import *   # after scene(): its materials must survive the reset
VIEW = os.environ.get("SET_VIEW") or (sys.argv[sys.argv.index("--") + 3] if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 3 else "wide")

snow_ground(0, -10, 120, 90)
box("road", (120, 5.0, 0.04), (0, -7.5, 0.0), SNOW, bevel=0)   # trodden, greyer
for k in range(24): box("rut", (4.5, 0.25, 0.03), (-55 + k * 4.8, -7.0 + (k % 2) * 1.0, 0.02), SNOW_SH, bevel=0)
box("pavement", (120, 1.8, 0.08), (0, -4.3, 0.04), tmat("pave", "worn_brick_path", 1.2, tint=hexc("#e4eaf2"), tint_amt=0.75), bevel=0)   # shovelled, already dusted again

# ------------------------------------------------------------------ our house (front at y = 0), Lund's next door
_, DOOR = house(0, 3.0, 6.5, 6.0, 4.4, "#e8c890", rng, door="#3a6ec8", lit=0.7, name="ours")
_, LUND = house(9.0, 3.4, 6.0, 6.8, 7.2, "#8a9a90", rng, door="#2a3a34", lit=0.05, name="lund")   # tall, windows dark for years
house(-9.5, 3.2, 7.0, 6.0, 5.6, "#d8a8a0", rng, door="#7a2f2a", lit=0.5, name="west")
for k, (x, wall) in enumerate(((-14, "#b8c8d8"), (-5, "#e0c8a0"), (4, "#c8b0d8"), (13, "#d8d0b0"))):   # across the lane, facing us
    house(x, -18.0, 7.0, 6.0, rng.choice((4.8, 6.2, 7.4)), wall, rng, lit=0.4, rot_z=math.radians(180), name=f"across{k}")
fence(-2.8, -6.2, -0.6); fence(2.6, 5.6, -0.6)
box("gate_post", (0.2, 0.2, 1.1), (-2.6, -0.6, 0.55), mat("post", hexc("#6a4a34"), 0.8)); box("gate_post2", (0.2, 0.2, 1.1), (-1.0, -0.6, 0.55), mat("post", hexc("#6a4a34"), 0.8))
box("path", (1.4, 2.8, 0.02), (DOOR[0], -1.6, -0.006), mat("path_snow", hexc("#dde6f2"), 0.6), bevel=0)
sign("23", (DOOR[0] - 0.9, -0.12, 2.5), 0.5, 0.35, board="#f2efe6", ink="#2a3a5a")
sign("LUND", (LUND[0] + 1.2, -0.06, 1.2), 1.0, 0.3, board="#2a2a2a", ink="#c8c8c8", size=0.16)   # nameplate by his gate

# porch props: the shovel and the sled jar's sled, Mum's taped boots stay inside (home set)
box("shovel_blade", (0.45, 0.06, 0.4), (DOOR[0] + 1.0, -0.2, 0.3), mat("blade", hexc("#c83a2a"), 0.4), rot=(math.radians(-15), 0, 0))
cyl("shovel_shaft", 0.03, 1.1, (DOOR[0] + 1.0, -0.05, 0.95), mat("shaft", hexc("#8a6a44"), 0.7), rot=(math.radians(-15), 0, 0))
box("sled", (0.55, 1.3, 0.08), (DOOR[0] + 1.7, -0.25, 0.5), mat("sled", hexc("#b8402a"), 0.5), rot=(math.radians(-70), 0, 0))
for (x, y) in ((-7, -5.6), (7.5, -5.6), (-20, -5.6), (20, -5.6)): model("street_lamp_01", (x, y, 0), height=4.2)
for (x, y) in ((-7, -5.6), (7.5, -5.6)): light("lamp", "POINT", (x, y - 0.3, 3.9), hexc("#ffc880"), 120, 0.3)
for (x, y, w) in ((-12, -5.6, 3.0), (-1.5, -5.7, 1.8), (11, -5.6, 2.6), (17, -9.6, 3.5), (-6, -9.6, 2.2)): bank(x, y, w, 0.9, 0.7, rng)
for k in range(14): pine(-40 + k * 6.2 + rng.uniform(-1, 1), 14 + rng.uniform(0, 6), rng.uniform(5, 8), rng)

# ------------------------------------------------------------------ the prints
# the boot trail: out of our door, down the path, right along the lane toward the bakery (faded: made at 2 and 4)
prints([(DOOR[0], -0.4), (DOOR[0], -3.6), (30, -3.9)], stride=0.5, glow=0.55)
prints([(DOOR[0] + 0.3, -0.4), (DOOR[0] + 0.3, -3.3), (30, -3.4)], stride=0.5, glow=0.55)
# Hugo's prints up to our porch: grey, hours older
prints([(-25, -6.5), (-4.0, -5.0), (DOOR[0] - 0.4, -1.8), (DOOR[0] - 0.3, -0.6)], stride=0.42, glow=0.0, star=False)
# strangers' trails: the town keeps everything (the mayor walking backwards to the doughnut shop, among them)
prints([(-30, -8.5), (30, -8.2)], stride=0.55, glow=0.2, star=False)
prints([(30, -6.6), (-30, -6.9)], stride=0.4, glow=0.05, star=False)
flakes(0, -8, 30, 20, 7, 400, rng)
for bx in range(-40, 41, 6):   # ploughed berms along both kerbs
    for by in (-5.1, -9.9): bank(bx + rng.uniform(-1, 1), by, rng.uniform(3.5, 5.5), 0.7, rng.uniform(0.35, 0.6), rng)

# ------------------------------------------------------------------ blue dawn
sky("#1c2a5c", "#ffc4a0", 0.55, mid="#d88ea8")                     # deep blue overhead, a pink-gold band where the sun is coming up
sun = light("sun", "SUN", (0, 0, 30), hexc("#ffb07a"), 4.2, rot=(math.radians(68), 0, math.radians(-60))); sun.data.angle = math.radians(2)   # low warm key: long, crisp shadows
light("blue_fill", "SUN", (0, 0, 30), hexc("#7a9cff"), 0.55, rot=(math.radians(30), 0, math.radians(150)))   # cold sky fill: the shadows stay blue
backdrop("#c8acc4", rng, centre=(0, -5), r0=38)
fog("#b8a8d0", 0.0035)

STAGE_SPOTS = {"porch": DOOR, "lund_gate": LUND}
if __name__ == "__main__":
    VIEWS = {"wide": ((-5.0, -13.5, 5.5), (3.0, 2.0, 2.4), 20, 8.0),           # the lane from above: houses, trail, Lund's dark windows
             "porch": ((DOOR[0] + 1.2, -4.8, 1.6), (DOOR[0], -0.8, 0.8), 22, 2.8),   # low along the glowing trail to our door
             "trail": ((DOOR[0] - 1.0, -2.6, 1.3), (14, -3.8, 0.2), 28, 4.0)}       # down the trail toward the bakery
    p_, a_, l_, fs = VIEWS[VIEW]
    render(OUT, SCALE, camera(p_, a_, lens=l_, fstop=fs), exposure=0.0, save_blend=False)
