"""royals set 5: the top of the bell tower at midnight ("Meet me at the bell tower at midnight." ... "At midnight, the bell
tower fell. Lina was inside."). The belfry of the academy's bell tower (royals_world.BELL, belfry floor at 34 m): the
great bell in its timber frame, a ladder up through the trapdoor, the rope, pigeons asleep in the arches, and the
moonlit night all round: the academy roofs below, the royal city's gold windows and the crystal on the plateau.
Fair-play clues for the trap, readable on a still: the main beam under the bell is sawn almost through (fresh sawdust
on the boards), and a GOLD THREAD is caught on a nail beside the cut. The forged note is pinned to a post.
Run:  blender -b -P scripts/blender/world/royals_belltower.py -- <out.png> [scale%] [views] [project dir]
Views: wide (the lit belfry from the night sky, city behind), inside (up through the trapdoor to the bell and Lina),
close (Lina with her lantern), clue (the sawn beam and the gold thread)."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wkit as W
from wkit import hexc
import royals_world as RW
from royals_world import P, T, B, C, R, GOLD, TRIM

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/royals_belltower.png")
VIEW = A[2] if len(A) > 2 else "wide"; PROJ = A[3] if len(A) > 3 else "projects/royals"
scn = W.scene(); rng = random.Random(55)
RW.build(look="night", academy_d="full", gray="far", city="far", road="far", snow=False)

BX, BY = RW.BELL; Z = 34.0                                      # belfry floor (top of the tower's shaft)
TIMBER = T("rough_wood", 0.8, "#5a3a22", 0.9); PLANK = T("old_wood_floor", 1.0, "#6a4a30", 0.85); IRON = P("#2a2624", rough=0.45)

# ------------------------------------------------------------------ the belfry room: plank floor, parapets on all sides, arches between the piers
B((7.2, 7.2, 0.1), (BX, BY, Z + 0.05), PLANK, bevel=0)
for s in (-1, 1): B((0.8, 6.6, 1.0), (BX + s * 3.6, BY, Z + 0.5), RW.WHITE_STONE(), bevel=0.03)   # the x-side parapets (y sides come with the tower)
for (axis, s) in (("x", -1), ("x", 1), ("y", -1), ("y", 1)):                                      # a round arch over each opening
    for j in range(9):
        a = j / 8 * math.pi; along = -math.cos(a) * 2.5; up = math.sin(a) * 1.6
        loc = (BX + along, BY + s * 3.3, Z + 5.4 + up) if axis == "x" else (BX + s * 3.3, BY + along, Z + 5.4 + up)
        B((0.7, 1.2, 0.6) if axis == "x" else (1.2, 0.7, 0.6), loc, RW.WHITE_STONE(), bevel=0.02)
# the trapdoor, open, with the ladder coming up from the floor below
TD = (BX - 2.0, BY + 1.9)
B((1.2, 1.2, 0.12), (TD[0], TD[1], Z + 0.06), P("#0a0808"), bevel=0)
B((1.2, 0.1, 1.2), (TD[0], TD[1] + 0.65, Z + 0.62), TIMBER, rot=(R(-12), 0, 0), bevel=0.01)          # its lid, thrown open
for s in (-1, 1): B((0.08, 0.08, 2.6), (TD[0] + s * 0.4, TD[1] - 0.2, Z - 0.3), TIMBER, rot=(R(-15), 0, 0), bevel=0)
for k in range(5): B((0.8, 0.06, 0.06), (TD[0], TD[1] - 0.2 - k * 0.05 + 0.3, Z - 1.0 + k * 0.45), TIMBER, bevel=0)

# ------------------------------------------------------------------ the bell frame: two A-frames, the headstock, the sawn main beam
FZ = Z + 0.1
for s in (-1, 1):
    fx = BX + s * 2.3
    B((0.3, 5.6, 0.3), (fx, BY, FZ + 0.15), TIMBER, bevel=0.02)                                   # sill
    for t_ in (-1, 1): B((0.28, 0.28, 4.4), (fx, BY + t_ * 1.2, FZ + 2.1), TIMBER, rot=(R(-t_ * 15), 0, 0), bevel=0.02)   # raking posts
    B((0.4, 0.5, 0.5), (fx, BY, FZ + 4.2), TIMBER, bevel=0.02)                                    # bearing block
    for k in range(4): C(0.04, 0.1, (fx + 0.21, BY - 0.15 + k * 0.1, FZ + 4.2), IRON, rot=(0, R(90), 0), verts=6)
MAIN = (BX, BY - 1.2, FZ + 1.4)                                                                    # the beam they cut
B((4.9, 0.3, 0.3), MAIN, TIMBER, bevel=0.02)
B((0.06, 0.34, 0.24), (MAIN[0] + 0.7, MAIN[1], MAIN[2] - 0.02), P("#e8c890", rough=0.9), bevel=0)   # the saw cut: fresh pale wood
for k in range(14):                                                                                # sawdust on the boards right under it
    B((rng.uniform(0.04, 0.1), rng.uniform(0.04, 0.1), 0.02), (MAIN[0] + 0.7 + rng.uniform(-0.25, 0.25), MAIN[1] + rng.uniform(-0.25, 0.25), Z + 0.11), P("#e8c890", rough=0.95), bevel=0)
C(0.012, 0.06, (MAIN[0] + 0.95, MAIN[1] - 0.16, MAIN[2] + 0.05), IRON, rot=(R(90), 0, 0), verts=6)   # a nail ...
GT = P("#ffcf40", emit="#ffb820", strength=1.2, rough=0.3)                                          # ... with a gold thread caught on it
pts = [(MAIN[0] + 0.95, MAIN[1] - 0.2, MAIN[2] + 0.05), (MAIN[0] + 1.0, MAIN[1] - 0.22, MAIN[2] - 0.1), (MAIN[0] + 0.92, MAIN[1] - 0.24, MAIN[2] - 0.3), (MAIN[0] + 1.02, MAIN[1] - 0.22, MAIN[2] - 0.45)]
for (a, b) in zip(pts, pts[1:]):
    m = [(a[i] + b[i]) / 2 for i in range(3)]; L = math.dist(a, b)
    B((0.008, 0.008, L), m, GT, rot=(0, math.atan2(b[0] - a[0], b[2] - a[2]), 0), bevel=0)
# the bell rope down through a hole in the floor, a coil of spare rope, the hammer
B((0.05, 0.05, 3.0), (BX + 0.5, BY + 0.6, Z + 1.6), P("#c8a870", rough=0.9), bevel=0)
C(0.12, 0.02, (BX + 0.5, BY + 0.6, Z + 0.1), P("#0a0808"), verts=12)
for k in range(5): C(0.35 - k * 0.02, 0.06, (BX + 2.6, BY - 2.6, Z + 0.13 + k * 0.06), P("#c8a870", rough=0.9), verts=16)
W.model("wooden_crate_02", (BX - 2.6, BY - 2.5, Z + 0.1), rot_z=R(20), height=0.5, real=True)
W.model("Barrel_01", (BX + 2.6, BY + 2.6, Z + 0.1), height=0.7, real=True)
# the forged note pinned to the post by the ladder: "MEET ME AT THE BELL TOWER AT MIDNIGHT - R"
NP = (TD[0] + 0.55, TD[1] + 0.9)
B((0.25, 0.25, 2.6), (NP[0], NP[1], Z + 1.3), TIMBER, bevel=0.01)
B((0.42, 0.02, 0.34), (NP[0], NP[1] - 0.14, Z + 1.55), P("#f2e8d2", rough=0.9), rot=(0, R(4), 0), bevel=0)
for k, ln in enumerate(("MEET ME AT", "THE BELL TOWER", "AT MIDNIGHT", "- R")):
    W.text(ln, (NP[0], NP[1] - 0.16, Z + 1.64 - k * 0.07), 0.05, P("#2a2a3a", rough=0.6))
# cobwebs in the arch corners, pigeons asleep on the parapets, droppings
for k in range(6):
    a, b_ = (BX + rng.choice((-3.2, 3.2)), BY + rng.choice((-3.2, 3.2)))
    for j in range(5): B((0.005, 0.005, 0.9), (a + (j - 2) * 0.05, b_, Z + 6.6 - j * 0.1), P("#d8d8e0", rough=0.5), rot=(R(30 + j * 20), 0, R(45)), bevel=0)
def pigeon(x, y, z, yaw):
    root = bpy.data.objects.new("pigeon", None); scn.collection.objects.link(root)
    ps = [B((0.14, 0.24, 0.14), (0, 0, 0.1), P("#8a8e98")), B((0.1, 0.1, 0.1), (0, -0.1, 0.17), P("#6a7080")),
          B((0.03, 0.05, 0.02), (0, -0.17, 0.16), P("#d8a060"), bevel=0), B((0.1, 0.12, 0.03), (0, 0.15, 0.07), P("#5a5e68"), bevel=0)]
    for p_ in ps: p_.parent = root
    root.location = (x, y, z); root.rotation_euler = (0, 0, R(yaw))
for k in range(7): pigeon(BX - 3.0 + k * 1.0, BY + rng.choice((-3.6, 3.6)), Z + 1.0, rng.uniform(0, 360))

# ------------------------------------------------------------------ light: Lina's lantern, the cold moon, a faint glow from below
LX, LY = BX + 1.3, BY + 1.6
import r6
cast = r6.load_cast(PROJ) if RW.PEOPLE else {}   # the storyboard stages its own cast
if "lina" in cast: r6.avatar("lina", cast["lina"], (LX, LY, Z + 0.1), yaw=-15, pose="presentPlate", face="worried")
LAN = (LX + 0.25, LY - 0.45, Z + 0.95)
B((0.18, 0.18, 0.26), LAN, P("#3a2a10", emit="#ffc461", strength=9), bevel=0.02); C(0.11, 0.04, (LAN[0], LAN[1], LAN[2] + 0.15), IRON, verts=10)
B((0.02, 0.02, 0.18), (LAN[0], LAN[1], LAN[2] + 0.26), IRON, bevel=0)
W.light("lantern", "POINT", (LAN[0], LAN[1] - 0.1, LAN[2]), hexc("#ffb860"), 320, 0.15)
W.light("moonFill", "AREA", (BX, BY, Z + 6.5), hexc("#7a90d8"), 500, 5.0)                          # moonlight spilling in through the arches
W.light("moonKey", "SPOT", (BX + 14, BY - 16, Z + 12), hexc("#9ab0ff"), 2500, 0.5, rot=(R(60), 0, R(42)))
W.light("belowL", "POINT", (BX, BY - 6, Z - 6), hexc("#ffb070"), 400, 1.0)

if __name__ == "__main__":
    VIEWS = {"wide":   ((BX - 16.0, BY - 22.0, Z + 6.0), (BX, BY, Z + 3.5), 28, 0),
             "inside": ((BX - 2.8, BY - 2.8, Z + 1.3), (BX + 0.6, BY + 1.0, Z + 1.9), 16, 0),
             "close":  ((LX + 0.3, LY - 1.9, Z + 1.3), (LX, LY, Z + 1.25), 40, 2.8),
             "clue":   ((MAIN[0] + 1.1, MAIN[1] - 1.2, MAIN[2] + 0.2), (MAIN[0] + 0.85, MAIN[1], MAIN[2] - 0.1), 40, 2.8)}
    base = os.path.splitext(OUT)[0]
    for v in VIEW.split(","):
        p_, a_, l_, fs = VIEWS[v]
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=0.6, save_blend=False)
