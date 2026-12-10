"""royals set 7: the gray streets, the Ordinaries' quarter below the academy ("Gray kids get brooms." / "On Mom's birthday,
I walked home with a cake. There was smoke over the gray streets."). Overcast, desaturated. Built on the shared world
(royals_world.gray_streets "full"): rows of patched gray houses facing each other across mud lanes. This set dresses
the market lane (y LANE) where it crosses the main north lane at the well, the quarter's only square.
Story props, readable: a board of MISSING posters (the gray kids who passed the test), a gold ROYAL DECREE pinned over
them ("THE TEST IS AN HONOUR"), the GRAY QUARTER sign, a bread stall with almost nothing on it.
Life doing jobs: drawing water, sweeping, carrying, hanging laundry, kids by the well.
Run:  blender -b -P scripts/blender/world/royals_streets.py -- <out.png> [scale%] [views] [project dir]
Views: wide (high over the gray roofs to the academy and the palace crown), lane (eye level down the market lane),
square (the well and the MISSING posters), ren (Ren walking home with the cake)."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wkit as W
from wkit import hexc
import royals_world as RW
from royals_world import P, T, B, C, R, GOLD

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/royals_streets.png")
VIEW = A[2] if len(A) > 2 else "wide"; PROJ = A[3] if len(A) > 3 else "projects/royals"
scn = W.scene(); rng = random.Random(77)
RW.build(look="overcast", academy_d="far", gray="full", city="far", road="far", snow=False)

LANE = -130.0                                                   # the market lane (house fronts at y -127.5 and -132.5)
MUD = P("#4e4236", rough=0.95, noise=0.35); PUDDLE = P("#4a525e", rough=0.04); OLDW = T("rough_wood", 0.9, "#5a4a3a", 0.85)
COB = T("cobblestone_floor_04", 0.9, "#6e6a64", 0.7); IRON = P("#2a2624", rough=0.5); SIGN = P("#2a2420", rough=0.6)

# ------------------------------------------------------------------ ground: mud lanes, broken cobbles, puddles, wheel ruts
B((130, 5.4, 0.08), (0, LANE, 0.03), MUD, bevel=0)
B((12, 80, 0.08), (0, -135, 0.03), MUD, bevel=0)
for k in range(60):                                                                     # surviving patches of cobbles
    B((rng.uniform(0.8, 2.2), rng.uniform(0.6, 1.6), 0.05), (rng.uniform(-40, 40), LANE + rng.uniform(-2.2, 2.2), 0.07), COB, rot=(0, 0, R(rng.uniform(0, 30))), bevel=0)
for k in range(30):
    x, y = (rng.uniform(-40, 40), LANE + rng.uniform(-2, 2)) if k % 2 else (rng.uniform(-5, 5), rng.uniform(-170, -100))
    o = C(rng.uniform(0.3, 0.9), 0.02, (x, y, 0.08), PUDDLE, verts=16); o.scale = (1, rng.uniform(0.45, 0.8), 1); o.rotation_euler = (0, 0, R(rng.uniform(0, 180)))
for s in (-1, 1): B((80, 0.18, 0.02), (0, LANE + s * 0.75, 0.08), P("#3a3028", rough=1.0), bevel=0)   # ruts

# ------------------------------------------------------------------ the well in the square
WX, WY = 0.0, LANE
C(1.0, 0.8, (WX, WY, 0.4), T("old_stone_wall", 0.8, "#8a8478", 0.7), verts=20); C(0.8, 0.82, (WX, WY, 0.42), P("#14181c"), verts=20)
for s in (-1, 1): B((0.16, 0.16, 2.4), (WX + s * 0.95, WY, 1.2), OLDW, bevel=0.01)
W.prism("wellRoof", 2.6, 1.6, 0.7, (WX, WY, 2.4), P("#5a5048", noise=0.3), rot_z=R(90))
C(0.08, 2.0, (WX, WY, 1.85), OLDW, rot=(0, R(90), 0), verts=8); B((0.02, 0.02, 1.0), (WX, WY, 1.3), P("#c8a870"), bevel=0)
B((0.3, 0.3, 0.3), (WX + 0.9, WY - 0.6, 0.15), OLDW, bevel=0.02)

# ------------------------------------------------------------------ MISSING posters and the royal decree, on the wall of the house by the square
PB = (-7.6, LANE + 2.45)                                                                # board on the north row's front, facing the lane (-y)
B((4.0, 0.12, 2.2), (PB[0], PB[1], 1.9), OLDW, bevel=0.02)
FACESK = ["#f0cfae", "#d9a27a", "#b98562", "#8d5a3c", "#f3d6bd", "#e8b896"]
for k, nm in enumerate(("TOMAS", "ELSA", "BRAM", "NELL", "PIP", "ODA")):
    x = PB[0] - 1.45 + (k % 3) * 1.45; z = 2.45 - (k // 3) * 1.05; rot_ = rng.uniform(-6, 6)
    B((0.9, 0.02, 0.95), (x, PB[1] - 0.08, z), P("#e8dcc0", rough=0.95), rot=(0, R(rot_), 0), bevel=0)
    W.text("MISSING", (x, PB[1] - 0.1, z + 0.3), 0.13, P("#8a1f1f"))
    B((0.32, 0.01, 0.32), (x, PB[1] - 0.1, z), P(rng.choice(FACESK)), bevel=0)               # a drawn blocky face
    B((0.34, 0.01, 0.1), (x, PB[1] - 0.105, z + 0.17), P(rng.choice(RW.HAIRC)), bevel=0)
    for s in (-1, 1): B((0.04, 0.01, 0.06), (x + s * 0.07, PB[1] - 0.11, z + 0.03), P("#1a1a1a"), bevel=0)
    W.text(nm, (x, PB[1] - 0.1, z - 0.33), 0.11, SIGN)
B((1.2, 0.03, 1.5), (PB[0] + 2.9, PB[1] - 0.05, 2.1), P("#f4efe4"), bevel=0); B((1.3, 0.04, 0.12), (PB[0] + 2.9, PB[1] - 0.06, 2.85), GOLD(), bevel=0)
RW.sun_crest(PB[0] + 2.9, PB[1] - 0.09, 2.45, 0.26)
for k, ln in enumerate(("ROYAL DECREE", "THE TEST IS", "AN HONOUR", "REPORT ALL", "SPARKS")):
    W.text(ln, (PB[0] + 2.9, PB[1] - 0.09, 2.08 - k * 0.17), 0.1 if k else 0.12, P("#9a6a1c") if k == 0 else SIGN)
# the GRAY QUARTER sign on a post where the north lane comes in
B((0.14, 0.14, 3.2), (6.6, -101.0, 1.6), OLDW, bevel=0.01); B((2.2, 0.1, 0.55), (5.5, -101.0, 2.8), OLDW, rot=(0, R(-4), 0), bevel=0.02)
W.text("GRAY QUARTER", (5.5, -101.08, 2.7), 0.2, P("#d8d0c0"))

# ------------------------------------------------------------------ stalls, carts, barrels, laundry, smoke
def stall(x, y, face, goods):
    """a market stall against a house front; face = +1 opens to +y, -1 to -y"""
    B((2.2, 0.8, 0.08), (x, y, 0.9), OLDW, bevel=0.02)
    for sx in (-1, 1):
        for sy in (-1, 1): B((0.08, 0.08, 0.9 if sy == face else 2.2), (x + sx * 1.0, y + sy * 0.35, 0.45 if sy == face else 1.1), OLDW, bevel=0)
    B((2.5, 1.3, 0.04), (x, y + face * 0.15, 2.1), P(rng.choice(("#8a6a5a", "#6a7a7a", "#7a7060")), rough=1.0), rot=(R(face * 16), 0, 0), bevel=0)
    goods(x, y)
def bread_goods(x, y):
    for k in range(3): B((0.32, 0.18, 0.13), (x - 0.6 + k * 0.5, y, 1.0), P("#b88a4a", rough=0.8), bevel=0.04)
    B((0.9, 0.04, 0.35), (x, y + 0.42, 1.3), OLDW, bevel=0.01)   # sign at the back, facing the lane; W.text("BREAD 1 COPPER", (x, y + 0.39, 1.26), 0.08, P("#efe4c8"))
def turnip_goods(x, y):
    for k in range(5):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.08, location=(x - 0.5 + k * 0.25, y, 1.02), segments=8, ring_count=6); bpy.context.object.data.materials.append(P("#d8c8d8"))
stall(-15.0, LANE + 1.9, -1, bread_goods); stall(14.0, LANE - 1.9, 1, turnip_goods)
for (x, y, r_) in ((-21.0, LANE - 1.6, 15), (24.0, LANE + 1.7, -10)):
    B((1.6, 0.9, 0.5), (x, y, 0.65), OLDW, rot=(0, 0, R(r_)), bevel=0.02)                  # handcarts
    for s in (-1, 1): C(0.35, 0.06, (x + s * 0.0, y + s * 0.5, 0.35), OLDW, rot=(R(90), 0, R(r_)), verts=12)
    B((0.06, 1.4, 0.06), (x - 1.2, y, 0.55), OLDW, rot=(0, R(-15), R(r_ + 90)), bevel=0)
for (x, y) in ((-10.5, LANE + 2.0), (9.5, LANE - 2.0), (-27.0, LANE + 2.0), (30.0, LANE - 2.0)):
    W.model("Barrel_01", (x, y, 0), height=0.9, real=True)
for (x, y) in ((-11.5, LANE + 2.1), (20.0, LANE - 2.1)): W.model("wooden_crate_01", (x, y, 0), rot_z=R(rng.uniform(0, 40)), height=0.6, real=True)
for (x, y) in ((-4.0, LANE + 2.1), (4.2, LANE - 2.2)): W.model("wicker_basket_02", (x, y, 0), height=0.4, real=True)
for x in range(-36, 37, 9):                                                             # laundry lines across the lane
    B((0.02, 5.2, 0.02), (x, LANE, 4.0), P("#c8c0b0"), bevel=0)
    for k in range(4):
        B((rng.uniform(0.35, 0.6), 0.03, rng.uniform(0.4, 0.7)), (x + 0.05, LANE - 1.8 + k * 1.2, 3.6), P(rng.choice(("#8a8884", "#6a6a6a", "#a8a49c", "#5a5a60", "#7a6a5a"))), rot=(0, 0, R(90)), bevel=0)
sm = bpy.data.materials.new("chimneySmoke"); sm.use_nodes = True; nt = sm.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
vol = nt.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Color"].default_value = (0.6, 0.6, 0.62, 1); vol.inputs["Density"].default_value = 0.25
nt.links.new(vol.outputs["Volume"], nt.nodes["Material Output"].inputs["Volume"])
for k in range(8):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(rng.uniform(-40, 40), rng.choice((-124, -136, -112, -148)) + 1, rng.uniform(10, 14)), segments=12, ring_count=6)
    o = bpy.context.object; o.scale = (1.2, 1.2, 2.6); o.rotation_euler = (R(15), 0, 0); o.data.materials.append(sm)
for (x, y) in ((-8.0, LANE - 2.4), (17.0, LANE + 2.4)): RW.lamp(x, y, h=3.8, real=True, warm=False)   # unlit: no oil to spare
C(0.08, 3.6, (26.0, LANE - 2.4, 1.6), IRON, rot=(R(14), 0, 0), verts=8)                    # a leaning broken lamp post

# ------------------------------------------------------------------ people at work, Ren walking home with the cake
import r6
cast = r6.load_cast(PROJ) if RW.PEOPLE else {}   # the storyboard stages its own cast
if "ren" in cast:
    RNX, RNY = 1.6, LANE - 6.5
    r6.avatar("ren", cast["ren"], (RNX, RNY, 0), yaw=-20, pose="presentPlate", face="grin")
    CK = (RNX - 0.1, RNY - 0.42, 0.98)   # the cake in his hands: two tiers, white frosting, three candles
    C(0.22, 0.14, (CK[0], CK[1], CK[2]), P("#f6efe4", rough=0.5), verts=24); C(0.15, 0.1, (CK[0], CK[1], CK[2] + 0.12), P("#f2d8e0", rough=0.5), verts=24)
    for k in range(3):
        C(0.012, 0.08, (CK[0] - 0.06 + k * 0.06, CK[1], CK[2] + 0.21), P("#6a9ae8"), verts=6)
        RW.cone(0.012, 0.03, (CK[0] - 0.06 + k * 0.06, CK[1], CK[2] + 0.27), P("#ffd070", emit="#ffc050", strength=20), verts=6, rot_z=0)
RW.extras(cast, [("gray_student_a", WX + 0.9, WY - 1.1, 150, "reachForward", "deadpan"), ("gray_student_b", WX - 1.5, WY - 0.6, -120, "wave", "grin"),
                 ("gray_student_a", -16.6, LANE - 0.6, 200, "presentPlate", "neutralTalk"), ("mom", -15.0, LANE + 1.0, 0, "stand", "deadpan"),
                 ("gray_student_b", 10.0, LANE + 0.4, 90, "stand", "deadpan"), ("mom", 14.0, LANE - 1.0, 180, "talkHands", "neutralTalk"),
                 ("gray_student_a", -28.0, LANE + 1.2, 80, "reachForward", "worried"), ("gray_student_b", 3.0, -112.0, 10, "stand", "deadpan"),
                 ("mom", -3.2, LANE - 2.0, 160, "stand", "worried")], seed=77)

if __name__ == "__main__":
    VIEWS = {"wide":   ((-14.0, -168.0, 22.0), (20.0, 40.0, 10.0), 20, 0),
             "lane":   ((-30.0, LANE + 0.6, 1.6), (10.0, LANE - 0.3, 2.0), 20, 0),
             "square": ((-3.5, LANE - 2.2, 1.6), (PB[0], PB[1], 1.9), 22, 0),
             "ren":    ((1.2, LANE - 10.4, 1.4), (1.6, LANE - 6.4, 1.2), 34, 2.8)}
    base = os.path.splitext(OUT)[0]
    for v in VIEW.split(","):
        p_, a_, l_, fs = VIEWS[v]
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=0.2, save_blend=False)
