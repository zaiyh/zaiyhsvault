"""royals set 4: the academy roof at sunset, where Ren trains Lina ("So every sunset, I trained her on the roof. On day
thirty, she made one... She screamed so loud the pigeons flew off."). The flat terrace on the west wing's roof
(royals_world.ROOF), above the courtyard, with the bell tower right beside it (where Lina will die) and the keep's
gold towers behind; west, the sun goes down over the mountains and the gray streets.
Dressing: a straw training dummy and a target, chalk practice circles and scorch marks, a roof hatch house, a water
barrel, chimney stacks, a laundry line of gray clothes, a bench and an old blanket, string lights, pigeons, a tally of
days in chalk on the parapet (day thirty).
Run:  blender -b -P scripts/blender/world/royals_roof.py -- <out.png> [scale%] [views] [project dir]
Views: wide (over the terrace into the sunset), two (Ren and Lina training, sun behind), close (Lina in the low sun),
tower (the terrace and the bell tower beside it)."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wkit as W
from wkit import hexc
import royals_world as RW
from royals_world import P, T, B, C, R, GOLD, TRIM

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/royals_roof.png")
VIEW = A[2] if len(A) > 2 else "wide"; PROJ = A[3] if len(A) > 3 else "projects/royals"
scn = W.scene(); rng = random.Random(44)
RW.build(look="sunset", academy_d="full", gray="far", city="far", road="far", snow=False)

RX, RY, Z = RW.ROOF; X0, X1, Y0, Y1 = RX - 9, RX + 9, RY - 6, RY + 6
PLANK = T("distressed_painted_planks", 1.2, "#8a6a4a", 0.8); WOOD = T("rough_wood", 1.0, "#6e4426", 0.9); IRON = P("#2a2624", rough=0.45)
CHALK = P("#f2f0e8", rough=0.9)

# ------------------------------------------------------------------ the deck: weathered planks, tar-paper patches, chalk circles, scorch marks
B((X1 - X0, Y1 - Y0, 0.08), (RX, RY, Z + 0.04), PLANK, bevel=0)
for k in range(6): B((rng.uniform(1, 2), rng.uniform(0.8, 1.5), 0.02), (rng.uniform(X0 + 1, X1 - 1), rng.uniform(Y0 + 1, Y1 - 1), Z + 0.09), P("#3a3634", rough=0.9), rot=(0, 0, R(rng.uniform(0, 90))), bevel=0)
TC = (RX + 1.0, RY - 0.5)                                                               # the training circle
for r in (2.4, 2.5):
    for k in range(40):
        a = k / 40 * 2 * math.pi; B((0.06, 0.4, 0.01), (TC[0] + math.cos(a) * r, TC[1] + math.sin(a) * r, Z + 0.09), CHALK, rot=(0, 0, a), bevel=0)
for (x, y, s) in ((TC[0] + 3.2, TC[1] + 1.5, 0.6), (TC[0] + 3.6, TC[1] - 0.8, 0.4), (TC[0] - 0.5, TC[1] + 2.9, 0.5)):
    C(s, 0.01, (x, y, Z + 0.09), P("#2a2420", rough=1.0), verts=12)                       # scorch marks from failed sparks

# the straw dummy and a painted target on the parapet's end
DX, DY = TC[0] + 3.6, TC[1] + 0.4
B((0.14, 0.14, 1.8), (DX, DY, Z + 0.9), WOOD, bevel=0.01); B((1.3, 0.12, 0.12), (DX, DY, Z + 1.45), WOOD, bevel=0.01)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.38, location=(DX, DY, Z + 1.2), segments=12, ring_count=8); o = bpy.context.object; o.scale = (0.9, 0.8, 1.3); o.data.materials.append(P("#d8b860", rough=0.95, noise=0.3))
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22, location=(DX, DY, Z + 1.85), segments=12, ring_count=8); bpy.context.object.data.materials.append(P("#c8a850", rough=0.95, noise=0.3))
for k in range(3): B((0.82, 0.04, 0.06), (DX, DY - 0.33, Z + 1.0 + k * 0.25), P("#6a4a2a"), bevel=0)   # rope ties
for k, (r, col) in enumerate(((0.55, "#f4efe4"), (0.42, "#a8322a"), (0.28, "#f4efe4"), (0.14, "#a8322a"))):
    C(r, 0.05 + k * 0.01, (X1 - 0.2, TC[1] - 2.2, Z + 1.9), P(col), rot=(0, R(90), 0), verts=24)
B((0.1, 0.1, 1.9), (X1 - 0.12, TC[1] - 2.2, Z + 0.95), WOOD, bevel=0)

# ------------------------------------------------------------------ roof furniture: hatch house, water barrel, chimneys, laundry, bench, lights
HX, HY = X0 + 2.0, Y1 - 2.0
B((2.6, 2.4, 2.6), (HX, HY, Z + 1.3), RW.WHITE_STONE(), bevel=0.04); W.prism("hatchRoof", 3.0, 2.9, 0.9, (HX, HY, Z + 2.6), RW.SLATE(), rot_z=0)
B((1.0, 0.1, 2.0), (HX + 0.3, HY - 1.22, Z + 1.0), P("#5e3a22", rough=0.5), bevel=0.02); C(0.05, 0.05, (HX + 0.65, HY - 1.3, Z + 1.0), GOLD(), rot=(R(90), 0, 0), verts=8)
B((0.3, 0.3, 0.4), (HX - 0.6, HY - 1.35, Z + 2.2), P("#3a2a10", emit="#ffc461", strength=6), bevel=0.02); W.light("hatchL", "POINT", (HX - 0.6, HY - 1.6, Z + 2.2), hexc("#ffc070"), 60, 0.2)
W.model("Barrel_01", (X0 + 1.2, Y0 + 1.4, Z), height=1.4, real=True); W.model("Barrel_01", (X0 + 2.2, Y0 + 1.1, Z), height=1.0, real=True)
for (x, y) in ((X0 + 5.5, Y1 - 0.9), (X1 - 4.0, Y1 - 0.9)):
    B((1.2, 1.0, 2.6), (x, y, Z + 1.3), T("old_stone_wall", 1.0, "#8a7a6a", 0.7), bevel=0.03)
    for k in range(3): C(0.16, 0.5, (x - 0.35 + k * 0.35, y, Z + 2.85), P("#a0522d", rough=0.7), verts=10)   # chimney pots
for (x0_, x1_) in ((X0 + 0.8, X0 + 7.5),):                                                  # laundry line of gray clothes
    for x in (x0_, x1_): B((0.08, 0.08, 2.2), (x, Y0 + 0.6, Z + 1.1), WOOD, bevel=0)
    B((x1_ - x0_, 0.02, 0.02), ((x0_ + x1_) / 2, Y0 + 0.6, Z + 2.1), P("#d8d0c0"), bevel=0)
    for k in range(7):
        x = x0_ + 0.6 + k * 0.9; col = rng.choice(("#8a8884", "#6a6a6a", "#a8a49c", "#5a5a60"))
        B((rng.uniform(0.4, 0.6), 0.03, rng.uniform(0.5, 0.8)), (x, Y0 + 0.6, Z + 1.75), P(col, rough=0.95), rot=(0, R(rng.uniform(-4, 4)), 0), bevel=0)
W.model("painted_wooden_bench", (X0 + 4.5, Y1 - 2.0, Z), rot_z=R(180), height=0.9)
B((1.6, 1.0, 0.03), (TC[0] - 2.8, TC[1] + 2.6, Z + 0.1), P("#5a6a8a", rough=0.95), rot=(0, 0, R(12)), bevel=0)   # an old blanket
for k in range(2): C(0.15, 0.08, (TC[0] - 3.1 + k * 0.5, TC[1] + 2.6, Z + 0.14), P("#d8c8a8"), verts=12)          # two soup bowls she brought up
for (x, y) in ((X0 + 0.4, Y0 + 0.4), (X1 - 0.4, Y0 + 0.4), (X1 - 0.4, Y1 - 0.4), (X0 + 7.0, Y1 - 0.4)):
    B((0.08, 0.08, 2.6), (x, y, Z + 2.2), WOOD, bevel=0)
LIGHT = P("#ffd890", emit="#ffc860", strength=12)
pts = [(X0 + 0.4, Y0 + 0.4), (X1 - 0.4, Y0 + 0.4), (X1 - 0.4, Y1 - 0.4), (X0 + 7.0, Y1 - 0.4)]
for (a, b) in zip(pts, pts[1:]):
    for k in range(12):
        t = (k + 0.5) / 12; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; zz = Z + 3.4 - 0.5 * 4 * t * (1 - t)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(x, y, zz), segments=8, ring_count=5); bpy.context.object.data.materials.append(LIGHT)
for (x, y) in ((X0 + 3.0, Y1 - 1.0), (X1 - 1.5, RY)): W.model("potted_plant_02", (x, y, Z), height=0.9, real=True)
W.model("planter_pot_clay", (X1 - 1.2, Y1 - 1.2, Z), height=0.6, real=True)
for k in range(3): W.model("wooden_crate_02", (X1 - 1.3, Y0 + 1.0 + k * 0.05, Z + k * 0.55), rot_z=R(k * 15), height=0.55, real=True)

# the tally of training days in chalk on the parapet: XXXX XXXX ... thirty
for k in range(30):
    g = k // 5; i = k % 5
    xx = X0 + 9.5 + g * 0.6 + i * 0.09
    if i == 4: B((0.5, 0.02, 0.03), (xx - 0.18, Y1 - 0.22, Z + 0.62), CHALK, rot=(0, R(-35), 0), bevel=0)
    else: B((0.03, 0.02, 0.32), (xx, Y1 - 0.22, Z + 0.62), CHALK, bevel=0)
W.text("DAY 30", (X0 + 11.2, Y1 - 0.23, Z + 0.86), 0.16, CHALK)

def pigeon(x, y, z, yaw):
    root = bpy.data.objects.new("pigeon", None); scn.collection.objects.link(root)
    ps = [B((0.14, 0.24, 0.14), (0, 0, 0.1), P("#8a8e98")), B((0.1, 0.1, 0.1), (0, -0.13, 0.2), P("#6a7080")),
          B((0.03, 0.05, 0.02), (0, -0.2, 0.19), P("#d8a060"), bevel=0), B((0.02, 0.2, 0.1), (0.08, 0.02, 0.12), P("#c8ccd4"), bevel=0),
          B((0.02, 0.2, 0.1), (-0.08, 0.02, 0.12), P("#c8ccd4"), bevel=0), B((0.1, 0.12, 0.03), (0, 0.15, 0.07), P("#5a5e68"), bevel=0)]
    for p_ in ps: p_.parent = root
    root.location = (x, y, z); root.rotation_euler = (0, 0, R(yaw))
for k in range(9): pigeon(X0 + 1.5 + k * 1.7 + rng.uniform(-0.3, 0.3), Y0 - 0.05, Z + 1.22, rng.uniform(150, 210))
for k in range(4): pigeon(X1 + 0.05, Y0 + 1.5 + k * 2.4, Z + 1.22, rng.uniform(60, 120))

# ------------------------------------------------------------------ people: Ren teaching, Lina trying (sun on her face)
import r6
cast = r6.load_cast(PROJ) if RW.PEOPLE else {}   # the storyboard stages its own cast
def who(k, x, y, yaw, pose="stand", face="neutralTalk"):
    if k in cast: return r6.avatar(k, cast[k], (x, y, Z + 0.08), yaw=yaw, pose=pose, face=face)
who("lina", TC[0] - 1.0, TC[1] + 0.2, 68, "cupHands", "determined")          # the sun behind her
who("ren", TC[0] + 1.0, TC[1] - 0.6, -112, "pointSide", "grin")

if __name__ == "__main__":
    VIEWS = {"wide":  ((X1 - 1.0, Y1 + 1.5, Z + 5.0), (X0 - 30.0, Y0 - 10.0, Z - 2.0), 18, 0),
             "two":   ((TC[0] + 2.2, TC[1] - 4.2, Z + 1.6), (TC[0] - 0.3, TC[1] + 0.1, Z + 1.35), 26, 0),
             "close": ((TC[0] + 1.0, TC[1] - 2.7, Z + 1.4), (TC[0] - 1.0, TC[1] + 0.2, Z + 1.45), 50, 2.8),
             "tower": ((X1 - 1.0, Y1 - 1.0, Z + 2.2), (RW.BELL[0], RW.BELL[1], 30.0), 20, 0),
             "side":  ((TC[0] - 3.0, TC[1] - 3.6, Z + 1.2), (TC[0], TC[1] + 0.2, Z + 1.35), 28, 0)}   # the two of them from the front left, low, the sunset behind (shot 58; side on, a training dummy blocked them)
    base = os.path.splitext(OUT)[0]
    for v in VIEW.split(","):
        p_, a_, l_, fs = VIEWS[v]
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=0.0, save_blend=False)
