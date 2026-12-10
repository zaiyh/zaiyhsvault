"""royals set 8: the crystal room in the palace's glass crown ("In my kingdom, a crystal decides what you are... When I
touched it, it cracked." / "It floated over the rooftops, straight to the palace. Straight to the crystal." / "The
crystal doesn't test gray kids. It drains them."). The round hall inside the glass crown on top of the palace
(royals_world.palace, the landmark every other set can see); the whole royal city lies below the glass.
Plant for the twist, visible but quiet: eight gray channels cut into the marble run from the walls to the plinth,
faintly glowing gray (the drained light flowing in). The BOOK OF NAMES on its lectern: gray names crossed out.
Run:  blender -b -P scripts/blender/world/royals_palace.py -- <out.png> [scale%] [views] [project dir]
Views: wide (from the stair head: crystal, court and the city through the glass), touch (Ren's hand on the cracked
crystal), drain (low along a gray channel to the plinth), book (the book of names)."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wkit as W
from wkit import hexc
import royals_world as RW
from royals_world import P, T, B, C, R, GOLD, TRIM

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/royals_palace.png")
VIEW = A[2] if len(A) > 2 else "wide"; PROJ = A[3] if len(A) > 3 else "projects/royals"
scn = W.scene(); rng = random.Random(88)
RW.CRACKED = True
RW.build(look="day", academy_d="far", gray="far", city="full", road="far", snow=True)
scn.objects["crystalL"].data.energy = 2500                      # the landmark light is for far views; inside, gentler
_cm = RW._M.get(("#ffe9a8", "#ffe9a8", 14.0, 0.1, 0.0))                                     # and the crystal itself glows less up close, so it keeps its facets
if _cm: _cm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.5

PX, PY = RW.PALACE; ZF = RW.CITY_Z + 42 + 23.0                  # the crown's floor
CX_, CY_, CZ = RW.CRYSTAL; RR = 9.0                              # room radius (inside the glass)
MARBLE = P("#f2eee6", rough=0.2, noise=0.05); GRAYC = P("#9a9ca4", emit="#c8ccd8", strength=1.2, rough=0.3)

# ------------------------------------------------------------------ the floor: white marble, a gold sun inlay, eight gray drain channels
C(RR, 0.12, (PX, PY, ZF + 0.06), MARBLE, verts=64)
for k in range(0, 16, 3):                                                                # marble rings, alternating tone
    C(RR - 0.3 - k * 0.5, 0.125, (PX, PY, ZF + 0.065 + k * 0.0005), P("#e8e2d6" if k % 2 else "#f4f0e8", rough=0.2), verts=64)
for k in range(8):                                                                       # the drain channels
    a = k / 8 * 2 * math.pi + R(22.5); L = RR - 3.4; mx, my = PX + math.cos(a) * (3.0 + L / 2), PY + math.sin(a) * (3.0 + L / 2)
    B((L, 0.3, 0.03), (mx, my, ZF + 0.13), P("#3a3c44", rough=0.6), rot=(0, 0, a), bevel=0)
    B((L, 0.16, 0.02), (mx, my, ZF + 0.145), GRAYC, rot=(0, 0, a), bevel=0)
    C(0.35, 0.3, (PX + math.cos(a) * (RR - 0.3), PY + math.sin(a) * (RR - 0.3), ZF + 0.3), P("#3a3c44"), verts=12)   # where each channel comes in from below
for k in range(16):                                                                      # gold sun rays round the plinth
    a = k / 16 * 2 * math.pi; B((1.1, 0.16, 0.02), (PX + math.cos(a) * 3.6, PY + math.sin(a) * 3.6, ZF + 0.135), GOLD(), rot=(0, 0, a), bevel=0)

# ------------------------------------------------------------------ the plinth, the rail, the cracked crystal
for k, (r, h) in enumerate(((3.0, 0.4), (2.4, 0.4), (1.8, 0.5))):
    zz = ZF + 0.12 + sum(hh for _, hh in ((3.0, 0.4), (2.4, 0.4), (1.8, 0.5))[:k])
    C(r, h, (PX, PY, zz + h / 2), MARBLE, verts=48); C(r + 0.04, 0.06, (PX, PY, zz + h - 0.02), GOLD(), verts=48)
for k in range(40):                                                                      # gold rail ring, open towards the stair (-y)
    a = k / 40 * 2 * math.pi
    if abs(math.sin(a) + 1) < 0.08: continue
    C(0.04, 1.0, (PX + math.cos(a) * 4.6, PY + math.sin(a) * 4.6, ZF + 0.6), GOLD(), verts=8)
for k in range(64):
    a = k / 64 * 2 * math.pi
    if abs(math.sin(a) + 1) < 0.1: continue
    B((0.46, 0.08, 0.06), (PX + math.cos(a) * 4.6, PY + math.sin(a) * 4.6, ZF + 1.12), GOLD(), rot=(0, 0, a + R(90)), bevel=0)

# ------------------------------------------------------------------ the court round the wall: banners on the ribs, braziers, a throne, the stair, the book
for k in range(12):
    a = k * math.pi / 6 + R(15)
    if abs(math.sin(a) + 1) < 0.3: continue                                              # keep the stair side clear
    RW.banner(PX + math.cos(a) * (RR - 0.2), PY + math.sin(a) * (RR - 0.2), ZF + 6.5, 1.4, 4.0, rot_z=a + R(90))
FIRE = P("#ffb040", emit="#ffc860", strength=20)
for k in range(4):
    a = k * math.pi / 2 + R(45); x, y = PX + math.cos(a) * 6.8, PY + math.sin(a) * 6.8
    C(0.08, 1.1, (x, y, ZF + 0.6), GOLD(), verts=8); C(0.4, 0.25, (x, y, ZF + 1.25), GOLD(), verts=16)
    RW.cone(0.25, 0.6, (x, y, ZF + 1.65), FIRE, verts=4, rot_z=k * 20); W.light("brazL", "POINT", (x, y, ZF + 1.9), hexc("#ffb050"), 200, 0.3)
TY = PY + 7.2                                                                            # the throne, facing the crystal from the north side
B((3.0, 1.8, 0.5), (PX, TY, ZF + 0.25), MARBLE, bevel=0.03); B((3.2, 2.0, 0.06), (PX, TY, ZF + 0.52), GOLD(), bevel=0)
B((1.2, 0.9, 0.5), (PX, TY, ZF + 0.8), P("#8a1f24", rough=0.8), bevel=0.04); B((1.3, 0.25, 2.2), (PX, TY + 0.45, ZF + 1.6), GOLD(), bevel=0.04)
for s in (-1, 1): B((0.2, 0.9, 0.5), (PX + s * 0.65, TY, ZF + 1.15), GOLD(), bevel=0.03)
RW.sun_crest(PX, TY + 0.3, ZF + 2.9, 0.5)
SX, SY = PX, PY - (RR - 1.4)                                                             # the stair head (the way up from the palace)
B((2.4, 2.0, 0.14), (SX, SY, ZF + 0.07), P("#14100c"), bevel=0)
for s in (-1, 1): B((0.12, 2.0, 1.0), (SX + s * 1.25, SY, ZF + 0.5), GOLD(), bevel=0.01)
BK = (PX + 4.0, PY - 6.0)                                                                # lectern with the book of names
B((0.5, 0.4, 1.0), (BK[0], BK[1], ZF + 0.5), P("#5e3a22", rough=0.5), bevel=0.02); B((0.9, 0.7, 0.06), (BK[0], BK[1], ZF + 1.05), GOLD(), rot=(R(-18), 0, 0), bevel=0)
B((0.8, 0.55, 0.05), (BK[0], BK[1] - 0.02, ZF + 1.1), P("#f2e8d2", rough=0.9), rot=(R(-18), 0, 0), bevel=0)
INK, GRY = P("#2a2014"), P("#7a7a80")
for k, (nm, gray) in enumerate((("LADY MIRELLE  GOLD", False), ("TOMAS  GRAY", True), ("LORD CASSIAN  GOLD", False), ("ELSA  GRAY", True), ("BRAM  GRAY", True), ("REN  ???", False))):
    # printed ON the page (zaiyh: "the names appear twice"): the text stood up at 72 deg off a page tilted -18 deg, so the
    # letters and their reflection read as two lines. Now flat in the page's plane, 3 mm above it, top line farthest away
    th = R(-18); v = 0.18 - k * 0.07; w = 0.03
    yy = BK[1] - 0.02 + v * math.cos(th) - w * math.sin(th); zz = ZF + 1.1 + v * math.sin(th) + w * math.cos(th)
    t = W.text(nm, (BK[0] - 0.36, yy, zz), 0.045, GRY if gray else INK, align="LEFT", extrude=0.0005); t.rotation_euler = (th, 0, 0)
    if gray: B((0.5, 0.008, 0.002), (BK[0] - 0.12, yy + 0.012 * math.cos(th), zz + 0.012 * math.sin(th) + 0.001), P("#8a1f1f"), rot=(th, 0, 0), bevel=0)   # crossed out

# ------------------------------------------------------------------ people: Ren's hand on the crystal, the court watching
import r6
cast = r6.load_cast(PROJ) if RW.PEOPLE else {}   # the storyboard stages its own cast
PLT = ZF + 0.12 + 1.3                                                                   # plinth top
if "ren" in cast: r6.avatar("ren", cast["ren"], (PX, PY - 1.45, PLT), yaw=180, pose="reachForward", face="shocked")
if "headmaster" in cast: r6.avatar("headmaster", cast["headmaster"], (PX - 2.6, PY - 5.6, ZF + 0.12), yaw=200, pose="stand", face="stern")
if "aldric" in cast: r6.avatar("aldric", cast["aldric"], (PX + 2.4, PY - 5.4, ZF + 0.12), yaw=150, pose="stand", face="smug")
RW.extras(cast, [("royal_guard", SX - 1.8, SY + 0.2, 180, "stand", "stern", ZF + 0.12), ("royal_guard", SX + 1.8, SY + 0.2, 180, "stand", "stern", ZF + 0.12),
                 ("gray_student_a", PX - 4.2, PY - 7.0, 180, "stand", "worried", ZF + 0.12), ("gray_student_b", PX - 3.4, PY - 8.0, 160, "stand", "deadpan", ZF + 0.12),   # clear of the guards (they stood inside one, zaiyh)
                 ("gold_student_a", PX + 4.2, PY - 4.2, 140, "stand", "smug", ZF + 0.12)], seed=88)

if __name__ == "__main__":
    VIEWS = {"wide":  ((SX + 0.4, SY - 0.2, ZF + 2.4), (PX, PY + 1.0, CZ - 0.5), 16, 0),
             "touch": ((PX + 2.6, PY - 2.0, PLT + 1.3), (PX, PY - 1.0, PLT + 1.1), 28, 2.8),
             "drain": ((PX + math.cos(R(202.5)) * 8.0, PY + math.sin(R(202.5)) * 8.0, ZF + 0.5), (PX, PY, ZF + 1.6), 22, 0),
             "book":  ((BK[0] + 0.15, BK[1] - 0.55, ZF + 2.1), (BK[0], BK[1], ZF + 1.12), 40, 2.8),
             "royals": ((PX + 1.6, PY - 2.6, ZF + 1.7), (PX - 0.3, PY - 5.5, ZF + 1.45), 42, 2.8)}   # past the plinth to Aldric and the headmaster watching (they stand at PY - 5.5)
    base = os.path.splitext(OUT)[0]
    for v in VIEW.split(","):
        p_, a_, l_, fs = VIEWS[v]
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=-0.3, save_blend=False)
