"""royals set 1: the academy courtyard in winter (opening, the duel). Built on the shared world map (royals_world.py).
Run:  blender -b -P scripts/blender/world/royals_courtyard.py -- <out.png> [scale%] [view] [project dir]
Views: wide (crane over the gate: yard, keep, bell tower), landmark (from the duel ring to the palace's crystal crown),
close (Ren and Aldric at the ring, students behind), corner (the gate corner: notice board, supplies, the gray wing).
Layout (metres): yard inside x +-19.5, y -21 .. 18; the keep's great doors at (0, 18) with the royals' balcony over them;
the duel ring at RING (0, -1), r 7; cloister arcades down both long walls; statues of four kings; braziers round the ring."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wkit as W
from wkit import hexc
import royals_world as RW
from royals_world import P, T, B, C, R, GOLD, TRIM, WHITE_STONE, WIN_GOLD, WIN_DARK

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/royals_courtyard.png")
VIEW = A[2] if len(A) > 2 else "wide"
PROJ = A[3] if len(A) > 3 else "projects/royals"
scn = W.scene(); rng = random.Random(8)

RW.build(look="day", academy_d="full", gray="far", city="far", road="far", snow=True)
XI, Y0, Y1 = 19.5, -21.0, 18.0          # the yard's inner edges (walls x +-21 are 1.8 thick; the keep front is y 20)
RING = (0.0, -1.0)
SNOW = P("#eef2f8", noise=0.12, rough=0.85)

# ------------------------------------------------------------------ ground: swept paving, snow banked along the edges
B((2 * XI, Y1 - Y0, 0.1), (0, (Y0 + Y1) / 2, 0.03), T("cobblestone_floor_04", 0.9, "#8e8a86", 0.75), bevel=0)
B((6, 22, 0.12), (0, -10, 0.05), T("white_sandstone_bricks", 1.0, "#e4dccb", 0.5), bevel=0)        # the processional path, gate -> ring
B((6, 10, 0.12), (0, 12, 0.05), T("white_sandstone_bricks", 1.0, "#e4dccb", 0.5), bevel=0)         # ring -> stairs
for k in range(40):                                                                             # banks of swept snow along walls and arcades
    side = k % 4; t = rng.uniform(0, 1)
    x, y = ((-XI + 4.4, Y0 + t * (Y1 - Y0)), (XI - 4.4, Y0 + t * (Y1 - Y0)), (-XI + t * 2 * XI, Y0 + 0.8), (-XI + t * 2 * XI, Y1 - 6.2))[side]
    if side >= 2 and abs(x) < 4: continue
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(x, y, 0), segments=12, ring_count=6)
    o = bpy.context.object; o.scale = (rng.uniform(0.8, 1.6), rng.uniform(0.8, 1.6), rng.uniform(0.22, 0.4)); o.data.materials.append(SNOW)

# the duel ring: a gold inlay circle, a sun mosaic in the middle, and numbered start marks
rx, ry = RING
C(7.15, 0.04, (rx, ry, 0.1), GOLD(), verts=64); C(6.9, 0.05, (rx, ry, 0.1), T("white_sandstone_bricks", 0.8, "#ece4d2", 0.5), verts=64)
C(1.6, 0.06, (rx, ry, 0.13), GOLD(), verts=32)
for k in range(12):
    a = k * math.pi / 6; B((0.35, 1.6, 0.04), (rx + math.cos(a) * 2.6, ry + math.sin(a) * 2.6, 0.13), GOLD(), rot=(0, 0, a + R(90)), bevel=0)
for s in (-1, 1): B((1.6, 0.22, 0.04), (rx, ry + s * 4.6, 0.13), P("#a8322a"), bevel=0)                 # the two start lines

# ------------------------------------------------------------------ cloister arcades down both long walls
AX = XI - 3.8
for s in (-1, 1):
    x = s * AX
    B((3.8, Y1 - Y0 - 6, 0.5), (s * (XI - 1.9), (Y0 + Y1 - 6) / 2 + 0.5, 4.9), WHITE_STONE(), bevel=0.04)   # arcade roof
    B((4.2, Y1 - Y0 - 6, 0.25), (s * (XI - 1.9), (Y0 + Y1 - 6) / 2 + 0.5, 5.25), T("roof_slates_02", 1.5, "#4a5266", 0.5), bevel=0)
    B((3.6, Y1 - Y0 - 6, 0.08), (s * (XI - 1.9), (Y0 + Y1 - 6) / 2 + 0.5, 0.08), T("white_sandstone_bricks", 0.7, "#ddd4c0", 0.5), bevel=0)
    for k in range(9):
        y = Y0 + 2.0 + k * 3.8
        C(0.3, 4.4, (x, y, 2.4), TRIM(), verts=12); B((0.8, 0.8, 0.3), (x, y, 4.5), TRIM()); B((0.8, 0.8, 0.25), (x, y, 0.2), TRIM())
        if k < 8:   # the arch between two columns (a flattened half-ring of blocks)
            for j in range(7):
                a = j / 6 * math.pi; ay = y + 1.9 - math.cos(a) * 1.6; az = 3.2 + math.sin(a) * 1.1
                B((0.5, 0.6, 0.5), (x, ay, az + 0.4), WHITE_STONE(), bevel=0.02)
            # under each bay a door, a window or a sign into the castle's rooms
            wy = y + 1.9
            if k % 2 == 0: RW.arch_window(s * (XI + 0.05), wy, 2.2, 1.0, 1.8, WIN_GOLD() if s > 0 else WIN_DARK(), face="x")
            W.light("arcadeL", "POINT", (s * (XI - 1.6), wy, 4.2), hexc("#ffc880"), 40, 0.2)
            C(0.03, 0.6, (s * (XI - 1.6), wy, 4.4), P("#2a2420"), verts=6)                              # hanging lantern
            B((0.32, 0.32, 0.42), (s * (XI - 1.6), wy, 3.95), P("#3a2a10", emit="#ffc461", strength=5), bevel=0.02)
    # upper storey over the arcade: lit windows of the dormitories and classrooms in the wall
    for k in range(9):
        RW.arch_window(s * (XI + 0.02), Y0 + 3 + k * 4.0, 7.0, 0.9, 1.4, WIN_GOLD() if rng.random() < 0.65 else WIN_DARK(), face="x", frame=TRIM())
    for k in range(4): RW.banner(s * (XI + 0.12), Y0 + 6 + k * 8.5, 6.6, 1.3, 3.2, rot_z=R(-90 * s))

# rooms behind the arcades, named so the place reads (east: the gold side; west: the service wing the gray kids use)
SIGN = P("#2a2014", rough=0.5); BOARD = P("#e8dcc0", rough=0.7)
def plaque(x, y, z, body, face_x, w=1.6, size=0.22):
    rz = R(-90 if face_x < 0 else 90)
    B((0.08, w, 0.5), (x, y, z), GOLD() if face_x < 0 else P("#7a7268"), bevel=0.01)
    W.text(body, (x + face_x * 0.05, y, z - size * 0.35), size, SIGN, rot_z=rz)
def door(x, y, face_x, col="#6a3e22", label=None):
    B((0.25, 1.5, 2.6), (x, y, 1.3), P(col, rough=0.5), bevel=0.02)
    C(0.75, 0.25, (x, y, 2.6), P(col, rough=0.5), rot=(0, R(90), 0), verts=16)
    C(0.06, 0.05, (x + face_x * 0.14, y + 0.45, 1.3), GOLD(), rot=(0, R(90), 0), verts=8)
    if label: plaque(x + face_x * 0.05, y, 3.65, label, face_x, w=max(1.6, len(label) * 0.17))
for (y, lab) in ((Y0 + 5.8, "LIBRARY"), (Y0 + 13.4, "DUEL HALL"), (Y0 + 21.0, "GOLD DORMITORY"), (Y0 + 28.6, "TREASURY")):
    door(XI + 0.02, y, -1, label=lab)
for (y, lab) in ((Y0 + 5.8, "KITCHENS"), (Y0 + 13.4, "SERVICE"), (Y0 + 21.0, "LAUNDRY"), (Y0 + 28.6, "STORES")):
    door(-XI - 0.02, y, 1, col="#5a5248", label=lab)

# ------------------------------------------------------------------ statues of four kings on plinths, braziers round the ring
MARBLE = P("#eeeae2", rough=0.35, noise=0.06)
def king(x, y, yaw, name):
    root = bpy.data.objects.new("king", None); scn.collection.objects.link(root)
    ps = [B((1.6, 1.6, 1.8), (0, 0, 0.9), WHITE_STONE(), bevel=0.05), B((1.9, 1.9, 0.25), (0, 0, 1.9), TRIM()), B((1.9, 1.9, 0.25), (0, 0, 0.12), TRIM())]
    u = 0.5   # an R6 king, 2x scale, in marble: legs, torso, arms, head, crown, cape, sword
    ps += [B((u * 0.95, u * 0.95, u * 2), (-u * 0.5, 0, 2.05 + u), MARBLE, bevel=0.02), B((u * 0.95, u * 0.95, u * 2), (u * 0.5, 0, 2.05 + u), MARBLE, bevel=0.02),
           B((u * 2, u, u * 2), (0, 0, 2.05 + 3 * u), MARBLE, bevel=0.02), B((u * 0.95, u * 0.95, u * 2), (-u * 1.5, 0, 2.05 + 3 * u), MARBLE, bevel=0.02),
           B((u * 0.95, u * 0.95, u * 2), (u * 1.5, -u * 0.3, 2.05 + 3.3 * u), MARBLE, rot=(R(-30), 0, 0), bevel=0.02),
           C(u * 0.6, u * 1.2, (0, 0, 2.05 + 4.6 * u), MARBLE, verts=16), B((u * 2.2, u * 0.25, u * 3.6), (0, u * 0.6, 2.05 + 2.6 * u), MARBLE, rot=(R(6), 0, 0), bevel=0.02)]
    for k in range(5):
        a = k / 5 * 2 * math.pi; ps.append(B((u * 0.2, u * 0.2, u * 0.45), (math.cos(a) * u * 0.55, math.sin(a) * u * 0.55, 2.05 + 5.4 * u), GOLD(), bevel=0))
    ps.append(C(u * 0.62, u * 0.18, (0, 0, 2.05 + 5.25 * u), GOLD(), verts=16))
    ps += [B((0.12, 0.08, 1.7), (u * 1.5, -u * 1.3, 2.05 + 4.2 * u), GOLD(), rot=(R(-30), 0, 0), bevel=0)]   # raised gold sword
    ps.append(B((1.5, 0.06, 0.4), (0, -0.83, 1.15), GOLD(), bevel=0))
    t = W.text(name, (0, -0.88, 1.05), 0.17, SIGN); ps.append(t)
    for p_ in ps: p_.parent = root
    root.location = (x, y, 0); root.rotation_euler = (0, 0, R(yaw))
for (x, y, yaw, n) in ((-11.5, 9.5, -20, "KING ALDEN I"), (11.5, 9.5, 20, "KING ROLAN II"), (-11.5, -12.5, 200, "KING EDRIC"), (11.5, -12.5, 160, "KING SOREN")):
    king(x, y, yaw, n)

FIRE = P("#ff8a2a", emit="#ffb040", strength=18, rough=0.3); FIRE2 = P("#ffd060", emit="#ffe080", strength=30, rough=0.3)
IRON = P("#2e2a28", rough=0.45)
def brazier(x, y):
    C(0.07, 1.1, (x, y, 0.55), IRON, verts=8)
    for k in range(3):
        a = k * 2 * math.pi / 3; B((0.06, 0.06, 1.2), (x + math.cos(a) * 0.3, y + math.sin(a) * 0.3, 0.5), IRON, rot=(math.sin(a) * R(18), -math.cos(a) * R(18), 0), bevel=0)
    C(0.5, 0.3, (x, y, 1.2), IRON, verts=16); C(0.52, 0.06, (x, y, 1.36), GOLD(), verts=16)
    for k in range(5):   # cel flames, blocky like the rest
        a = k / 5 * 2 * math.pi
        RW.cone(0.16, 0.6, (x + math.cos(a) * 0.2, y + math.sin(a) * 0.2, 1.65), FIRE, verts=4, rot_z=k * 20)
    RW.cone(0.22, 0.9, (x, y, 1.8), FIRE2, verts=4)
    W.light("fireL", "POINT", (x, y, 2.0), hexc("#ff9a40"), 260, 0.3)
for k in range(6):
    a = k / 6 * 2 * math.pi + R(30); brazier(rx + math.cos(a) * 9.2, ry + math.sin(a) * 9.2)

# ------------------------------------------------------------------ yard life and clutter: racks, benches, supplies, trees, the board
WOOD = T("rough_wood", 1.0, "#8a5e3c", 0.6)
def weapon_rack(x, y, rz):
    root = bpy.data.objects.new("rack", None); scn.collection.objects.link(root)
    ps = [B((2.2, 0.12, 0.12), (0, 0, 1.4), WOOD, bevel=0.01), B((2.2, 0.12, 0.12), (0, 0, 0.4), WOOD, bevel=0.01)]
    for s in (-1, 1): ps.append(B((0.14, 0.5, 1.6), (s * 1.05, 0, 0.8), WOOD, bevel=0.01))
    for k in range(6):
        sx = -0.85 + k * 0.34
        ps += [B((0.06, 0.03, 1.1), (sx, -0.08, 0.95), P("#c8ccd2", rough=0.25), rot=(R(-8), 0, 0), bevel=0),
               B((0.2, 0.06, 0.05), (sx, -0.1, 1.5), GOLD() if k % 2 else P("#6a4a2a"), bevel=0)]
    ps += [B((0.12, 0.12, 1.3), (0.9 - k * 0.15, 0.15, 0.7), P("#a07a52"), rot=(R(10), 0, 0), bevel=0) for k in range(3)]   # wooden practice staves
    for p_ in ps: p_.parent = root
    root.location = (x, y, 0); root.rotation_euler = (0, 0, rz)
for y in (-15.5, -6.5, 4.5): weapon_rack(-AX + 1.4, y, R(90))
for y in (-14, -4, 6): W.model("painted_wooden_bench", (AX - 1.3, y, 0), rot_z=R(-90), height=0.9)
for (x, y, h) in ((-13.5, Y0 + 1.3, 0.9), (-12.3, Y0 + 1.1, 0.8), (-13.0, Y0 + 2.4, 0.95)): W.model("Barrel_01", (x, y, 0), height=h, real=True)
for (x, y, h, r_) in ((13.0, Y0 + 1.2, 0.7, 10), (13.8, Y0 + 2.2, 0.6, -15), (13.3, Y0 + 1.4, 0.55, 40)): W.model("wooden_crate_01", (x, y, 0), rot_z=R(r_), height=h, real=True)
W.model("wooden_crate_02", (13.3, Y0 + 1.5, 0.7), rot_z=R(25), height=0.45, real=True)
W.model("wicker_basket_01", (-11.6, Y0 + 1.4, 0), height=0.45, real=True)
for (x, y) in ((-16, 15.5), (16, 15.5), (-7.5, -18.5), (7.5, -18.5)):                           # trees in stone planters, snow on the soil
    B((2.6, 2.6, 0.8), (x, y, 0.4), WHITE_STONE(), bevel=0.05); B((2.3, 2.3, 0.1), (x, y, 0.82), SNOW, bevel=0)
    RW.tree(x, y, h=5.5, z=0.8, rot=rng.uniform(0, 6))
for (x, y) in ((-5, 12.5), (5, 12.5), (-4.5, -14), (4.5, -14)): RW.lamp(x, y, h=4.2, real=True)
for (x, y) in ((-7.6, 13.6), (7.6, 13.6)): W.model("marble_bust_01", (x, y, 1.7), rot_z=R(180), height=0.7, real=True); B((0.8, 0.8, 1.7), (x, y, 0.85), WHITE_STONE())

# the notice board by the gate: the duel rankings, gold names first, Ren last in gray (a story prop, readable)
NB = (-8.6, -17.8); _nb0 = set(scn.objects)
B((3.4, 0.25, 2.2), (NB[0], NB[1], 2.0), WOOD, bevel=0.03); B((3.1, 0.1, 1.9), (NB[0], NB[1] - 0.12, 2.0), BOARD, bevel=0)
for s in (-1, 1): B((0.18, 0.18, 3.1), (NB[0] + s * 1.6, NB[1], 1.55), WOOD)
W.prism("nbroof", 0.9, 3.9, 0.5, (NB[0], NB[1], 3.1), T("roof_slates_02", 1.0, "#4a5266", 0.5), rot_z=R(90))
W.text("DUEL RANKINGS", (NB[0], NB[1] - 0.2, 2.62), 0.2, SIGN); W.text("GOLD CLASS", (NB[0], NB[1] - 0.2, 2.4), 0.13, P("#9a6a1c"))
for k, (n, col) in enumerate((("1. PRINCE ALDRIC", "#9a6a1c"), ("2. LADY MIRELLE", "#9a6a1c"), ("3. LORD CASSIAN", "#9a6a1c"), ("4. LADY OPHE", "#9a6a1c"), ("31. REN  (GRAY)", "#6a6a6a"))):
    W.text(n, (NB[0] - 1.35, NB[1] - 0.2, 2.15 - k * 0.24), 0.14, P(col, rough=0.5), align="LEFT")
for k in range(3): B((0.6, 0.02, 0.45), (NB[0] + 0.9 - k * 0.2, NB[1] - 0.18, 1.45 + k * 0.05), P(("#f4ecd8", "#e8d8b0", "#f0e0c8")[k]), rot=(0, R(rng.uniform(-8, 8)), 0), bevel=0)   # pinned papers
RW.turn_since(_nb0, NB[0], NB[1], R(180))   # built facing -y; turn it to face the yard

# a royal red carpet from the ring up the stairs to the great doors (colour against all the white and gold)
CARPET = P("#9a1f24", rough=0.85, noise=0.15)
B((2.4, 5.4, 0.06), (0, 13.7, 0.12), CARPET, bevel=0)
for k in range(6): B((2.4, 0.72, 0.04), (0, 16.6 - (5 - k) * 0.7 + 0.01, 0.22 * (k + 1) + 0.02), CARPET, bevel=0)
for s in (-1, 1): B((0.08, 5.4, 0.07), (s * 1.24, 13.7, 0.12), GOLD(), bevel=0)

# a frozen fountain between the ring and the keep stairs: three gold-lipped basins, icicles
FX = (0.0, 8.4)
C(2.6, 0.6, (FX[0], FX[1], 0.3), WHITE_STONE(), verts=32); C(2.7, 0.1, (FX[0], FX[1], 0.62), GOLD(), verts=32)
C(2.35, 0.1, (FX[0], FX[1], 0.58), P("#cfe2f0", rough=0.08), verts=32)
C(0.35, 2.0, (FX[0], FX[1], 1.4), WHITE_STONE(), verts=16); C(1.2, 0.3, (FX[0], FX[1], 2.4), WHITE_STONE(), verts=24); C(1.25, 0.06, (FX[0], FX[1], 2.56), GOLD(), verts=24)
C(0.2, 0.9, (FX[0], FX[1], 3.0), WHITE_STONE(), verts=12); RW.sun_crest(FX[0], FX[1] - 0.02, 3.7, 0.5)
for k in range(14):
    a = k / 14 * 2 * math.pi; RW.cone(0.05, rng.uniform(0.2, 0.5), (FX[0] + math.cos(a) * 1.15, FX[1] + math.sin(a) * 1.15, 2.1), P("#e6f2fa", rough=0.05), verts=6, rot_z=0).rotation_euler = (R(180), 0, 0)

# ------------------------------------------------------------------ people: the cast in the yard, with life behind them
import r6
cast = r6.load_cast(PROJ) if RW.PEOPLE else {}   # the storyboard stages its own cast
def who(k, x, y, yaw, pose="stand", face="neutralTalk"):
    if k in cast: return r6.avatar(k, cast[k], (x, y, 0), yaw=yaw, pose=pose, face=face, build=cast[k].get("build", "classic"))
who("ren", rx - 0.3, ry - 4.4, 175, face="determined")
who("aldric", rx + 0.4, ry + 4.4, 5, pose="pointSide", face="smug")
who("gold_student_a", rx + 5.0, ry + 6.6, 30, pose="talkHands", face="smug")
who("gold_student_b", rx + 6.2, ry + 5.8, -60, face="laugh")
who("gray_student_a", -AX + 2.6, -9.5, 110, face="deadpan")                                     # sweeping by the racks
B((0.05, 0.05, 1.3), (-AX + 2.2, -9.75, 0.7), P("#8a6a44"), rot=(R(-20), R(25), 0), bevel=0)        # his broom
B((0.35, 0.12, 0.25), (-AX + 1.95, -10.0, 0.12), P("#c8a868"), rot=(0, R(25), 0), bevel=0)
SWX, SWY, SWYAW = 0.7, -12.1, 135                                                               # "Gray kids get brooms.": a gray kid in the corner view, a broom in his hand (zaiyh 2026-12-11)
who("gray_student_b", SWX, SWY, SWYAW, pose="stand", face="deadpan")
_f = (math.sin(R(SWYAW)), -math.cos(R(SWYAW))); _r = (-math.cos(R(SWYAW)), -math.sin(R(SWYAW)))   # his forward and his right
_bx, _by = SWX + _r[0] * 0.44 + _f[0] * 0.1, SWY + _r[1] * 0.44 + _f[1] * 0.1
B((0.05, 0.05, 1.3), (_bx, _by, 0.72), P("#8a6a44"), rot=(0, 0, R(SWYAW)), bevel=0)        # the handle, upright in his right hand
B((0.42, 0.14, 0.14), (_bx, _by, 0.07), P("#c8a868"), rot=(0, 0, R(SWYAW)), bevel=0)      # the bristles on the ground
who("royal_guard", 3.4, Y0 + 1.6, 0, face="stern")                                              # at the gate
RW.extras(cast, [   # the yard at work: gold students in groups, gray students carrying and sweeping, guards on the doors and the wall
    ("gold_student_a", -9.6, 11.6, 140, "talkHands", "smug"), ("gold_student_b", -10.8, 12.4, 200, "stand", "laugh"), ("gold_student_a", -9.9, 13.2, 250, "stand", "neutralTalk"),
    ("gold_student_b", 9.8, -10.4, 30, "pointSide", "laugh"), ("gold_student_a", 10.9, -11.4, -40, "stand", "smug"),
    ("gold_student_a", 3.6, 15.2, 0, "wave", "grin"), ("gold_student_b", 2.4, 15.5, 20, "stand", "neutralTalk"),
    ("gold_student_b", AX - 1.3, -14.0, -90, "stand", "smug"), ("gold_student_a", AX - 1.3, -4.0, -90, "stand", "neutralTalk"),
    ("gray_student_b", -12.6, Y0 + 2.6, 160, "reachForward", "deadpan"), ("gray_student_a", -AX + 2.4, 2.0, 90, "stand", "deadpan"),
    ("gray_student_b", 12.6, Y0 + 3.0, 200, "presentPlate", "neutralTalk"),
    ("royal_guard", -2.6, 13.4, 0, "stand", "stern"), ("royal_guard", 2.6, 13.4, 0, "stand", "stern"),
    ("royal_guard", -21.0, -6.0, 90, "stand", "stern", RW.WH), ("royal_guard", 21.0, 8.0, -90, "stand", "stern", RW.WH),
], seed=3)
hm = who("headmaster", 0.0, 17.4, 0, face="stern")                                              # on the royals' balcony over the doors
if hm: hm.location.z = 10.2

if __name__ == "__main__":
    VIEWS = {"wide":     ((3.0, -34.0, 32.0), (-4.0, 4.0, 3.0), 18, 0),
             "landmark": ((20.6, -8.0, 10.9), (95.0, 260.0, 45.0), 26, 0),
             "close":    ((-3.2, ry - 9.6, 1.5), (0.0, ry + 1.0, 1.1), 50, 2.8),
             "corner":   ((6.0, -6.0, 2.4), (-12.0, Y0 + 1.0, 1.6), 22, 0)}
    base = os.path.splitext(OUT)[0]
    for v in VIEW.split(","):   # several views from one build: out_<view>.png
        p_, a_, l_, fs = VIEWS[v]
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=-0.1, save_blend=False)
