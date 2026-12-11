"""sky-drill set 1: the underground village ("In this world, nobody has ever seen the sky. Everyone lives underground... Grown-ups
dig tunnels. Farmers dig for mushrooms. Kids carry the dirt away." / "Whenever someone gets too loud, the ceiling shakes."
/ "Then came the quake. Crack! The ceiling split open, and something fell through.").
One big cave hall, 44 x 34 m, rock ceiling 12 m up. Back wall (+y): the dirt houses, the chief's red-door house in the
middle. Left (-x): the digging tunnel with its timber frames, rails and the mine cart; the kids' dirt heap. Right (+x): the
mushroom farm. The cave's light: warm lanterns and tall cyan glowing mushrooms (no sun has ever been down here).
QUAKE=1: the ceiling split over the square, rubble everywhere, the giant metal face lying in its crater.
Run:  blender -b -P scripts/blender/world/skydrill_village.py -- <out.png> [scale%] [views] [project dir]
Views: wide, farm, tunnel, kids, ceiling, chief, riko, quake.  Env: QUAKE=1, PEOPLE=0 (the storyboard stages its own cast)."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wkit as W
from wkit import hexc
import skydrill_props as SP
from skydrill_props import box, cyl, ball, place

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/skydrill_village.png")
VIEW = A[2] if len(A) > 2 else "wide"; PROJ = A[3] if len(A) > 3 else "projects/sky-drill"
QUAKE = os.environ.get("QUAKE") == "1"; PEOPLE = os.environ.get("PEOPLE", "1") == "1"
scn = W.scene(); rng = random.Random(7)
R = math.radians; TOOL = 0.75   # hand props were drawn for a 2 m man; an R6 character is about 1.5 m
XW, YB, YF, ZC = 22.0, 17.0, -17.0, 12.0   # half width, back wall, open front, ceiling height

# ------------------------------------------------------------------ the cave: dirt floor, rock walls, rock ceiling with stalactites
FLOOR = W.mat("dirtfloor", hexc("#6e4a2e"), 0.95, noise=0.35, bump=0.3)
WALL = W.mat("cavewall", hexc("#5e4a3c"), 0.9, noise=0.4, bump=0.5)
W.box("floor", (2 * XW + 4, YB - YF + 4, 0.4), (0, (YB + YF) / 2, -0.2), FLOOR, bevel=0)
for k in range(46):   # the walls: lumpy rock blocks round three sides, leaning in a little
    t = k / 45
    if t < 0.3:   x, y, rz = -XW, YF + 4 + t / 0.3 * (YB - YF - 4), 90       # left wall
    elif t < 0.7: x, y, rz = -XW + (t - 0.3) / 0.4 * 2 * XW, YB, 0           # back wall
    else:         x, y, rz = XW, YB - (t - 0.7) / 0.3 * (YB - YF - 4), 90    # right wall
    w, d, h = rng.uniform(3, 5), rng.uniform(2, 3.5), ZC + rng.uniform(0.5, 2)
    W.box("wall", (w, d, h), (x + rng.uniform(-0.6, 0.6), y + rng.uniform(-0.6, 0.6), h / 2), WALL, rot=(rng.uniform(-0.06, 0.06), rng.uniform(-0.06, 0.06), R(rz) + rng.uniform(-0.2, 0.2)), bevel=0.2)
W.box("ceiling", (2 * XW + 6, YB - YF + 6, 1.6), (0, (YB + YF) / 2, ZC + 0.8), WALL, bevel=0)
for k in range(40):   # stalactites, thicker over the walls
    x, y = rng.uniform(-XW + 1, XW - 1), rng.uniform(YF + 3, YB - 1)
    if QUAKE and abs(x) < 6 and abs(y - 2) < 5: continue   # the split: nothing hangs there now
    place("stalactite", (x, y, ZC), rz=rng.uniform(0, 360), s=rng.uniform(0.7, 1.6), h=rng.uniform(0.8, 2.0))

# ------------------------------------------------------------------ the dirt houses along the back wall, the chief's in the middle
for x in (-15.5, -8.5, 8.5, 15.5):
    place("burrow_hut", (x, YB - 2.6, 0), rz=0, w=rng.choice((2.8, 3.2)), h=rng.choice((2.4, 2.8)))
place("chief_hut", (0, YB - 3.2, 0))
place("ladder", (-12.2, YB - 1.4, 0), rot=(-12, 0, 0), h=4.2)                            # up to a ledge house
W.box("ledge", (5, 2.2, 0.5), (-12, YB - 1.4, 4.2), WALL, bevel=0.1)
place("burrow_hut", (-12, YB - 0.9, 4.45), w=2.4, h=2.0)
for x in (-4.5, 4.5):   # a lamp each side of the chief's door
    place("lamp_post", (x, YB - 5.0, 0), rz=180 if x > 0 else 0)

# ------------------------------------------------------------------ the digging tunnel (left): timber frames into the wall, rails, the cart
TX = -XW + 0.8
W.box("tunnel_dark", (0.6, 3.6, 3.4), (TX - 0.6, 3.0, 1.7), W.mat("tunnel", hexc("#0c0806"), 1.0), bevel=0)
for k, x in enumerate((TX + 0.4, TX + 2.6)):
    place("support_frame", (x, 3.0, 0), rz=90, w=3.4, h=3.3)
place("lantern", (TX + 2.6, 3.0 + 1.2, 3.4))
W.light("tunnelL", "POINT", (TX + 2.6, 4.2, 2.9), hexc("#ffb050"), 260, 0.3)
place("rails", (-14.5, 3.0, 0), rz=90, length=13.0)
place("mine_cart", (-12.0, 3.0, 0), rz=0)
place("mine_cart", (-17.0, 3.0, 0), rz=0, load=False)
for (x, y, rz) in ((-17.6, 0.6, 15), (-17.0, 0.3, -10)): place("pickaxe", (x, y, 0), rot=(0, 18, rz), s=TOOL)   # leaning on the frame
place("shovel", (-16.4, 5.6, 0), rot=(-14, 0, 30), s=TOOL)
place("rope_coil", (-15.0, 5.8, 0)); place("water_barrel", (-18.6, 7.0, 0))
for (x, y, s) in ((-19, -2, 1.2), (-19.5, 9.5, 1.6), (-6, 14, 0.9), (19, 9, 1.4), (19.5, -3, 1.1)): place("boulder", (x, y, 0), rz=rng.uniform(0, 360), s=s)

# ------------------------------------------------------------------ the kids' dirt heap (front left): where the carried dirt goes
HEAP = (-9.0, -6.0)
for k, (dx, dy, r, h) in enumerate(((0, 0, 2.0, 1.4), (1.6, 0.8, 1.2, 0.9), (-1.4, 1.0, 1.0, 0.7))):
    ball(r, (HEAP[0] + dx, HEAP[1] + dy, 0), "#7a5232" if k % 2 else "#6a4428", scale=(1, 1, h / r))
for (dx, dy) in ((2.4, -1.0), (2.9, -0.3), (-2.4, -1.4)): place("dirt_basket", (HEAP[0] + dx, HEAP[1] + dy, 0), rz=rng.uniform(0, 360), s=0.8)
place("wheelbarrow", (HEAP[0] + 3.0, HEAP[1] + 2.2, 0), rz=-40, s=0.8)

# ------------------------------------------------------------------ the mushroom farm (right): beds in rows, crates, the cave's glow
for row in range(4):
    for col in range(2):
        place("mushroom_bed", (8.5 + col * 5.6, -5.0 + row * 2.6, 0), length=4.4)
for (x, y) in ((11.2, 6.8), (12.0, 7.4), (16.8, -7.2)): place("mushroom_crate", (x, y, 0), rz=rng.uniform(-20, 20))
GLOW_AT = [(5.5, -9.0, 3.2), (19.0, 2.0, 4.2), (18.0, 11.5, 3.6), (-5.0, 10.5, 2.8), (-19.0, -7.0, 3.8), (1.0, -12.5, 2.4), (-14.0, 11.0, 3.0)]
for (x, y, h) in GLOW_AT:
    place("mushroom_giant", (x, y, 0), rz=rng.uniform(0, 360), h=h)
    W.light("glowL", "POINT", (x, y, h - 0.3), hexc("#60e8e0"), 180 * h / 3, 0.8)
for (x, y) in ((6.5, -10.5), (17.5, 4.0), (-4.0, 12.0), (-20.0, -5.0), (3.0, -13.0)): place("mushroom_cluster", (x, y, 0), rz=rng.uniform(0, 360))

# ------------------------------------------------------------------ the square in the middle: lamp posts round it, a well-worn floor
W.box("square", (12, 10, 0.02), (0, 2, 0.01), W.mat("worn", hexc("#80583a"), 0.9, noise=0.3), bevel=0)
for (x, y, rz) in ((-6.5, -3.5, 0), (6.5, -3.5, 180), (-6.5, 7.5, 0), (6.5, 7.5, 180)):
    place("lamp_post", (x, y, 0), rz=rz)
    W.light("lampL", "POINT", (x + (0.52 if rz == 0 else -0.52), y, 2.1), hexc("#ffb050"), 220, 0.3)
W.light("fill", "AREA", (0, 0, ZC - 0.5), hexc("#8a6a5a"), 900, 30.0)   # soft cave bounce so the shadows aren't black

# ------------------------------------------------------------------ the quake: the ceiling split over the square, the face in its crater
FACE_AT = (0.0, 2.0)
if QUAKE:
    W.box("crack_sky", (10, 7, 0.4), (0, 2, ZC + 1.7), W.mat("crackdark", hexc("#050403"), 1.0), bevel=0)
    for k in range(14):   # jagged broken edge round the hole
        a = k / 14 * 2 * math.pi; W.box("crack", (2.2, 1.6, 1.8), (math.cos(a) * 5.6, 2 + math.sin(a) * 4.2, ZC - 0.2), WALL, rot=(rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5), a), bevel=0.1)
    ball(5.0, (FACE_AT[0], FACE_AT[1], -1.2), "#5a3a22", scale=(1, 1, 0.4))   # crater rim pushed up
    place("giant_face", (FACE_AT[0], FACE_AT[1] - 0.4, -0.8), rot=(-14, 4, 0), w=6.0)
    for (x, y, s) in ((-5, -1, 1.4), (4.5, -2, 1.2), (6, 5, 1.0), (-6, 6, 1.6), (0, -4.5, 1.0)): place("rubble", (x, y, 0), n=14, spread=s)
    for (x, y) in ((-3.5, -3.0), (3.8, 6.4)): place("boulder", (x, y, 0), rz=rng.uniform(0, 360), s=0.8)

world = bpy.data.worlds.new("cave"); scn.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = list(hexc("#1a120c")) + [1]
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.4

# ------------------------------------------------------------------ people: diggers at the tunnel, farmers at the beds, kids at the heap, the chief at his door
import r6
cast = r6.load_cast(PROJ) if PEOPLE else {}
def who(key, loc, yaw, pose="stand", face="neutralTalk"):
    if key in cast: r6.avatar(key, cast[key], loc, yaw=yaw, pose=pose, face=face)
if not QUAKE:
    who("digger", (-15.6, 2.0, 0), 250, "walk", "determined")
    who("farmer", (10.0, -2.4, 0), 200, "kneelReach", "smug")
    who("kid", (HEAP[0] + 1.8, HEAP[1] - 2.0, 0), 160, "walk", "excited")
    who("chief", (0, YB - 5.6, 0), 180, "stand", "stern")
    who("riko", (-10.5, 0.4, 0), 200, "stand", "hopeful")
    who("bigbro", (-8.8, 0.9, 0), 190, "talkHands", "grin")
else:
    who("riko", (-1.8, -3.6, 0), 20, "stand", "shocked")
    who("bigbro", (1.6, -3.2, 0), -20, "reachForward", "determined")
    who("chief", (-7.0, 9.5, 0), 160, "despair", "sick")

if __name__ == "__main__":
    F = FACE_AT
    VIEWS = {"wide":    ((0, YF + 3, 5.5), (0, 6, 2.5), 18, 0),
             "farm":    ((6.0, -9.5, 1.9), (12.0, -1.0, 0.8), 26, 2.8),
             "tunnel":  ((-11.0, -1.5, 1.6), (-18.5, 3.0, 1.6), 24, 2.8),
             "kids":    ((-5.0, -11.0, 1.5), (HEAP[0], HEAP[1], 1.0), 30, 2.8),
             "ceiling": ((0, -6.0, 1.0), (0, 6.0, ZC - 1.0), 14, 0),
             "chief":   ((1.8, YB - 10.5, 1.5), (0, YB - 4.0, 1.6), 32, 2.8),
             "riko":    ((-8.0, -3.4, 1.2), (-10.2, 0.6, 1.1), 38, 2.0),
             "quake":   ((3.5, -11.0, 3.0), (F[0], F[1], 2.2), 22, 0)}
    base = os.path.splitext(OUT)[0]
    for v in VIEW.split(","):
        p_, a_, l_, fs = VIEWS[v]
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=-0.2, save_blend=False)
