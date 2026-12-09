"""Willow Pond on a grey afternoon (snow-footprints): the frozen pond where Hugo shovels his rink lane, ringed by pines,
reeds and a bench, with its warning sign. Hugo tells me what he saw here.
Run:  blender -b -P scripts/blender/world/snow_pond.py -- <out.png> [scale%] [view: wide | bench]"""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/snow_pond.png")
scn = scene(); rng = random.Random(77)
from snowkit import *
VIEW = os.environ.get("SET_VIEW") or (sys.argv[sys.argv.index("--") + 3] if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 3 else "wide")

snow_ground(0, 0, 100, 100)
ICE = mat("ice_pond", hexc("#9ec4dc"), 0.08, noise=0.12)
CLEAR = mat("ice_clear", hexc("#6a9ac0"), 0.05)
cyl("pond", 11.0, 0.06, (0, 8, 0.0), ICE, verts=10)                         # a blocky ten-sided pond
box("rink_lane", (3.0, 16, 0.02), (1.5, 8, 0.035), CLEAR, rot=(0, 0, math.radians(8)), bevel=0)   # Hugo's shovelled lane
for k in range(7): box("crack", (rng.uniform(0.8, 2.4), 0.03, 0.01), (rng.uniform(-7, 7), rng.uniform(2, 14), 0.04), mat("crack", hexc("#e8f4ff"), 0.3), rot=(0, 0, rng.uniform(0, 3)), bevel=0)
for k in range(30):   # banks of shovelled snow along the lane
    s = -1 if k % 2 else 1; y = 0.5 + (k // 2) * 1.05
    box("heap", (0.6, 0.9, rng.uniform(0.25, 0.45)), (1.5 + s * 1.9 + rng.uniform(-0.1, 0.1) + 0.14 * (y - 8), y, 0.15), SNOW, rot=(0, 0, rng.uniform(-0.3, 0.3)), bevel=0.08)
for k in range(26):   # reeds poking through at the edge
    a = rng.uniform(0, 2 * math.pi); r = rng.uniform(10.6, 11.6)
    box("reed", (0.05, 0.05, rng.uniform(0.6, 1.2)), (math.cos(a) * r, 8 + math.sin(a) * r, 0.4), mat("reed", hexc("#8a7a4a"), 0.8), rot=(rng.uniform(-0.2, 0.2), rng.uniform(-0.2, 0.2), 0), bevel=0)
for k in range(28):
    a = math.pi * (0.05 + 0.9 * k / 27); r = rng.uniform(14, 22)
    pine(math.cos(a) * r, 8 + math.sin(a) * r, rng.uniform(5, 9), rng)
BENCH = (-4.5, -2.5)
box("bench_seat", (2.0, 0.5, 0.08), (BENCH[0], BENCH[1], 0.48), mat("bwood", hexc("#6a4a34"), 0.7))
box("bench_back", (2.0, 0.08, 0.5), (BENCH[0], BENCH[1] + 0.25, 0.8), mat("bwood", hexc("#6a4a34"), 0.7))
box("bench_snow", (2.0, 0.45, 0.06), (BENCH[0], BENCH[1], 0.55), SNOW)
for s in (-1, 1): box("bench_leg", (0.08, 0.5, 0.46), (BENCH[0] + s * 0.85, BENCH[1], 0.23), mat("iron", hexc("#2a2a2e"), 0.4))
cyl("sign_post", 0.06, 2.0, (4.5, -2.8, 1.0), mat("post", hexc("#5a3e2a"), 0.8))
sign("WILLOW POND", (4.5, -2.85, 2.1), 1.8, 0.45, board="#2a4a3a", ink="#f2ecd8", size=0.22)
sign("THIN ICE - KEEP TO THE LANE", (4.5, -2.85, 1.6), 1.8, 0.28, board="#f2ecd8", ink="#a02a20", size=0.1)
box("shovel_blade", (0.45, 0.06, 0.4), (2.6, 0.2, 0.25), mat("hblade", hexc("#2a6ac8"), 0.4), rot=(math.radians(-60), 0, math.radians(20)))   # Hugo's blue shovel, stuck in a heap
cyl("shovel_shaft", 0.03, 1.1, (2.5, 0.0, 0.75), mat("shaft", hexc("#8a6a44"), 0.7), rot=(math.radians(-20), 0, 0))
prints([(-12, -6), (-6, -3.2), (BENCH[0] + 0.6, BENCH[1] - 0.6)], stride=0.45, glow=0.25, star=True)   # my prints to the bench, hours old
prints([(1.5, 14), (1.6, 0.4), (-2.6, -2.6)], stride=0.42, glow=0.35, star=False)                     # Hugo's, up his lane
flakes(0, 2, 18, 14, 6, 200, rng)

sky("#5a70a0", "#ffcc98", 0.6, mid="#d8b8b8")                   # late afternoon: the sun low behind the pines
sun = light("sun", "SUN", (0, 0, 30), hexc("#ffc488"), 4.5, rot=(math.radians(72), 0, math.radians(200))); sun.data.angle = math.radians(2)   # backlight: long shadows toward us
light("blue_fill", "SUN", (0, 0, 30), hexc("#8aa8e8"), 0.7, rot=(math.radians(35), 0, math.radians(20)))
backdrop("#d8d0d4", rng, centre=(0, 8), r0=34)
fog("#e0c8b8", 0.0035, centre=(0, 10, 10), size=(100, 100, 25))

SPOTS = {"bench": BENCH, "lane": (1.5, 1.0)}
if __name__ == "__main__":
    VIEWS = {"wide": ((-7.0, -9.0, 5.0), (1.0, 8.0, 0.5), 20, 8.0),            # the pond, the lane, the pines
             "bench": ((-2.0, -6.0, 1.4), (BENCH[0], BENCH[1], 0.9), 26, 2.8)}  # where Hugo finds me
    p_, a_, l_, fs = VIEWS[VIEW]
    render(OUT, SCALE, camera(p_, a_, lens=l_, fstop=fs), exposure=0.0, save_blend=False)
