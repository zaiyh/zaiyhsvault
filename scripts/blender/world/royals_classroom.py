"""royals set 2: the gold class, a tiered lecture hall high in the academy's north wing ("I'm the only gray kid in the
gold class. Prince Aldric sits behind me. He copies my homework.") The windows look north to the royal city and the
palace's crystal crown (the shared world map, royals_world.py). Gold-trimmed white desks rise in four tiers; the gray
benches sit bare on the top tier at the back. The board reads the lesson the story will overturn: GOLD IS BORN.
Run:  blender -b -P scripts/blender/world/royals_classroom.py -- <out.png> [scale%] [views] [project dir]
Views: wide (from the board up the tiers), board (from Ren's row to the board), close (Ren with Aldric behind),
window (past the students out to the palace), back (the gray benches)."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wkit as W
from wkit import hexc
import royals_world as RW
from royals_world import P, T, B, C, R, GOLD, TRIM, WHITE_STONE, WIN_GOLD

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/royals_classroom.png")
VIEW = A[2] if len(A) > 2 else "wide"; PROJ = A[3] if len(A) > 3 else "projects/royals"
scn = W.scene(); rng = random.Random(12)
RW.build(look="day", academy_d="far", gray="far", city="far", road="far", snow=True)

X0, X1, Y0, Y1, Z, H = -9.0, 9.0, 65.0, 79.0, 12.0, 7.5     # the room
YC = (Y0 + Y1) / 2
WALLM = T("painted_plaster_wall", 2.5, "#f2e8d6", 0.65); PANEL = T("rough_wood", 1.2, "#6a3e22", 0.92)
WOODF = T("old_wood_floor", 1.6, "#9a6a40", 0.85)

# ------------------------------------------------------------------ shell: walls with openings, coffered ceiling, marble front floor
WINS = [(x, 1.4, 2.2, 4.2) for x in (-6.5, -2.2, 2.2, 6.5)]
RW.wall("x", X0, X1, Y1, Z, H, 0.5, WALLM, WINS)                                                # north: the window wall
RW.wall("x", X0, X1, Y0, Z, H, 0.5, WALLM, [(-6.0, 0, 1.6, 2.8), (6.0, 0, 1.6, 2.8)])           # south: two doors to the corridor
RW.wall("y", Y0, Y1, X0, Z, H, 0.5, WALLM)                                                      # west: the board wall
RW.wall("y", Y0, Y1, X1, Z, H, 0.5, WALLM, [(YC - 3.5, 4.4, 1.6, 2.0), (YC, 4.4, 1.6, 2.0), (YC + 3.5, 4.4, 1.6, 2.0)])   # east: high windows over the gray benches
for (x, b, w_, h_) in WINS:
    RW.window_frame("x", x, Y1 - 0.25, Z + b, w_, h_, -1, frame=GOLD())
    C(w_ / 2, 0.5, (x, Y1, Z + b + h_ + 0.02), WALLM, rot=(R(90), 0, 0), verts=16)               # round head above (blind arch)
    W.light("winL", "AREA", (x, Y1 - 0.6, Z + b + h_ / 2), hexc("#e8f0ff"), 260, w_, (R(-90), 0, 0))
for y in (YC - 3.5, YC, YC + 3.5): RW.window_frame("y", y, X1 - 0.25, Z + 4.4, 1.6, 2.0, -1, frame=GOLD())
# wainscot (dark wood panels to 1.3 m) and a gold picture rail all round
for (axis, a0, a1, f, inw) in (("x", X0, X1, Y0 + 0.28, 1), ("x", X0, X1, Y1 - 0.28, -1), ("y", Y0, Y1, X0 + 0.28, 1), ("y", Y0, Y1, X1 - 0.28, -1)):
    L = a1 - a0; c = (a0 + a1) / 2
    B((L, 0.08, 1.3) if axis == "x" else (0.08, L, 1.3), ((c, f) if axis == "x" else (f, c)) + (Z + 0.65,), PANEL, bevel=0)
    B((L, 0.12, 0.08) if axis == "x" else (0.12, L, 0.08), ((c, f) if axis == "x" else (f, c)) + (Z + 5.6,), GOLD(), bevel=0)
    for k in range(int(L // 1.6)):
        cc = a0 + 0.8 + k * 1.6
        B((1.2, 0.1, 0.9) if axis == "x" else (0.1, 1.2, 0.9), ((cc, f + inw * 0.02) if axis == "x" else (f + inw * 0.02, cc)) + (Z + 0.65,), T("rough_wood", 1.2, "#5e3a22", 0.6), bevel=0.01)
# royal-blue patterned wallpaper between the wainscot and the picture rail (only where no opening is)
PAPER = T("quatrefoil_jacquard_fabric", 0.9, "#2c3f7a", 0.85)
def paper(axis, a0, a1, f, z0, z1):
    L = a1 - a0; c = (a0 + a1) / 2
    B((L, 0.04, z1 - z0) if axis == "x" else (0.04, L, z1 - z0), ((c, f) if axis == "x" else (f, c)) + (Z + (z0 + z1) / 2,), PAPER, bevel=0)
for (a0, a1) in ((X0 + 0.3, -7.8), (-5.2, -3.5), (-0.9, 0.9), (3.5, 5.2), (7.8, X1 - 0.3)): paper("x", a0, a1, Y1 - 0.27, 1.32, 5.55)
for (a0, a1) in ((X0 + 0.3, -6.9), (-5.1, 5.1), (6.9, X1 - 0.3)): paper("x", a0, a1, Y0 + 0.27, 1.32, 5.55)
paper("y", Y0 + 0.3, Y1 - 0.3, X0 + 0.27, 1.32, 5.55); paper("y", Y0 + 0.3, Y1 - 0.3, X1 - 0.27, 1.32, 4.2)
B((X1 - X0, Y1 - Y0, 0.3), (0, YC, Z + H + 0.15), WALLM, bevel=0)                              # ceiling
for k in range(5): B((0.4, Y1 - Y0, 0.5), (X0 + 1.8 + k * 3.6, YC, Z + H - 0.25), PANEL, bevel=0.02)   # coffer beams
for k in range(3): B((X1 - X0, 0.4, 0.5), (0, Y0 + 3.5 + k * 3.5, Z + H - 0.25), PANEL, bevel=0.02)
for x in (-4.5, 0.0, 4.5): RW.chandelier(x, YC, Z + H - 1.6, r=1.0, n=8, energy=220)
B((X1 - X0, Y1 - Y0, 0.2), (0, YC, Z - 0.1), WOODF, bevel=0)
RW.floor_checker(X0 + 0.25, -3.6, Y0 + 0.25, Y1 - 0.25, Z + 0.03, tile=0.9)

# ------------------------------------------------------------------ the tiers: four rows of gold desks, then the gray benches
DESK = P("#f4efe4", rough=0.45); BENCH_G = T("rough_wood", 1.0, "#8a8478", 0.7)
ROWX = [-2.6 + r * 2.2 for r in range(5)]; STEP = 0.42
SEATS = {}                                                     # (row, side, k) -> (x, y, seat top z)
for r, x in enumerate(ROWX):
    zt = Z + STEP * (r + 1)
    B((X1 - (x - 1.0), Y1 - Y0 - 0.6, STEP), ((X1 + x - 1.0) / 2, YC, zt - STEP / 2), WOODF, bevel=0.02)          # tier step
    B((0.12, Y1 - Y0 - 0.6, 0.06), (x - 1.0, YC, zt + 0.02), GOLD(), bevel=0)                                      # gold nosing
    for side in (-1, 1):
        ya, yb = (Y0 + 1.0, YC - 0.9) if side < 0 else (YC + 0.9, Y1 - 1.0); yc, L = (ya + yb) / 2, yb - ya
        if r < 4:   # a long white desk with a gold edge, books and inkwells; a bench behind it
            B((0.7, L, 0.08), (x - 0.25, yc, zt + 0.78), DESK, bevel=0.02); B((0.72, L + 0.02, 0.04), (x - 0.25, yc, zt + 0.84), GOLD(), bevel=0)
            B((0.1, L, 0.72), (x - 0.58, yc, zt + 0.38), DESK, bevel=0.01)                                         # modesty panel
            for s in (0, 1): B((0.6, 0.08, 0.76), (x - 0.25, ya + 0.05 + s * (L - 0.1), zt + 0.38), DESK, bevel=0.01)
            B((0.45, L, 0.08), (x + 0.55, yc, zt + 0.45), T("rough_wood", 1.0, "#8a5a36", 0.6), bevel=0.01)          # bench
            B((0.08, L, 0.6), (x + 0.8, yc, zt + 0.8), T("rough_wood", 1.0, "#8a5a36", 0.6), bevel=0.01)
            for k in range(4):
                sy = ya + (k + 0.5) * L / 4; SEATS[(r, side, k)] = (x + 0.55, sy, zt + 0.49)
                if rng.random() < 0.8:
                    B((0.22, 0.3, 0.05), (x - 0.25, sy + rng.uniform(-0.2, 0.2), zt + 0.88), P(rng.choice(("#7a2a2a", "#2a3a6a", "#3a5a3a", "#6a4a2a"))), rot=(0, 0, R(rng.uniform(-20, 20))), bevel=0.005)
                if rng.random() < 0.5: C(0.03, 0.06, (x - 0.45, sy + 0.25, zt + 0.89), P("#1a1a20"), verts=8)
                if rng.random() < 0.4: B((0.2, 0.28, 0.005), (x - 0.15, sy - 0.15, zt + 0.865), P("#f4ecd8"), rot=(0, 0, R(rng.uniform(-30, 30))), bevel=0)   # homework sheet
        else:       # the gray benches: bare boards, no desks
            B((0.45, L, 0.08), (x + 0.2, yc, zt + 0.45), BENCH_G, bevel=0.01)
            for k in range(3): B((0.4, 0.08, 0.45), (x + 0.2, ya + 0.3 + k * (L - 0.6) / 2, zt + 0.22), BENCH_G, bevel=0.01)
            for k in range(4): SEATS[(r, side, k)] = (x + 0.2, ya + (k + 0.5) * L / 4, zt + 0.49)
B((X1 - ROWX[4] + 1.0, 0.06, 0.25), ((X1 + ROWX[4] - 1.0) / 2, YC, Z + STEP * 5 + 0.12), P("#6a6a6a"), bevel=0)    # nothing gold up here
W.text("ORDINARIES", (ROWX[4] - 0.9, YC, Z + STEP * 5 + 0.02), 0.16, P("#4a4a4a"), rot_z=R(-90))

# ------------------------------------------------------------------ the front: the board, the lectern, the crystal model
BX = X0 + 0.3
B((0.12, 9.0, 3.2), (BX, YC, Z + 2.9), P("#23302a", rough=0.8), bevel=0)                          # chalkboard
for s in (-1, 1): B((0.18, 0.14, 3.4), (BX + 0.02, YC + s * 4.55, Z + 2.9), PANEL, bevel=0.01)
for z_ in (Z + 1.25, Z + 4.55): B((0.2, 9.3, 0.14), (BX + 0.02, YC, z_), PANEL, bevel=0.01)
CH = P("#f2f0e8", rough=0.9)
for (body, y, z_, sz) in (("LESSON 12", YC + 2.6, Z + 4.0, 0.3), ("GOLD IS BORN", YC, Z + 3.3, 0.55), ("NOT MADE", YC, Z + 2.65, 0.4),
                          ("NEVER OUTSHINE THE ROYALS", YC, Z + 1.75, 0.24)):
    W.text(body, (BX + 0.08, y, z_), sz, CH, rot_z=R(90))
for k in range(5):   # chalk diagram: the crystal and arrows into it
    B((0.02, 0.05, 0.45), (BX + 0.07, YC - 3.2 + k * 0.08, Z + 2.9 + (k % 2) * 0.2), CH, rot=(R(30 * (k - 2)), 0, 0), bevel=0)
B((0.22, 9.0, 0.06), (BX + 0.12, YC, Z + 1.32), PANEL, bevel=0)                                    # chalk tray
for k in range(4): B((0.05, 0.12, 0.04), (BX + 0.14, YC - 2 + k * 0.9, Z + 1.37), CH, bevel=0)
_c0 = set(scn.objects); RW.sun_crest(BX + 0.1, YC, Z + 5.9, 0.9); RW.turn_since(_c0, BX + 0.1, YC, R(90))
for s in (-1, 1): RW.banner(X0 + 0.3, YC + s * 5.8, Z + 4.4, 1.1, 3.0, rot_z=R(90))
# the lectern and the teacher's desk
B((0.7, 0.9, 1.0), (-5.6, YC - 0.4, Z + 0.55), PANEL, bevel=0.02); B((0.8, 1.0, 0.06), (-5.6, YC - 0.4, Z + 1.1), GOLD(), rot=(0, R(-15), 0), bevel=0)
W.model("book_encyclopedia_set_01", (-5.6, YC - 0.4, Z + 1.13), rot_z=R(-90), height=0.12, real=True)
B((1.0, 2.4, 0.08), (-7.4, YC + 3.6, Z + 0.86), PANEL, bevel=0.02)
for s in (-1, 1):
    for t_ in (-1, 1): B((0.08, 0.08, 0.82), (-7.4 + s * 0.42, YC + 3.6 + t_ * 1.1, Z + 0.43), PANEL, bevel=0)
W.model("brass_candleholders", (-7.5, YC + 4.4, Z + 0.9), height=0.32, real=True)
W.model("mantel_clock_01", (-7.4, YC + 3.0, Z + 0.9), rot_z=R(-90), height=0.26, real=True)
W.model("vintage_microscope", (-7.3, YC + 3.7, Z + 0.9), rot_z=R(-60), height=0.3, real=True)
B((0.6, 0.6, 1.1), (-7.6, YC - 4.6, Z + 0.55), WHITE_STONE(), bevel=0.03); B((0.7, 0.7, 0.08), (-7.6, YC - 4.6, Z + 1.14), GOLD(), bevel=0)
RW.crystal((-7.6, YC - 4.6, Z + 1.62), 0.9, glow=6.0)                                               # a model of THE crystal
W.light("crystalModelL", "POINT", (-7.4, YC - 4.6, Z + 1.7), hexc("#ffe8a8"), 40, 0.2)

# ------------------------------------------------------------------ the south wall: doors, portraits of past headmasters, shelves, a clock
for x in (-6.0, 6.0):
    B((1.5, 0.12, 2.7), (x, Y0 + 0.02, Z + 1.35), P("#5e3a22", rough=0.5), bevel=0.02)
    RW.window_frame("x", x, Y0 + 0.25, Z, 1.6, 2.8, 1, frame=GOLD(), mull=False)
for k, x in enumerate((-3.4, 0.0, 3.4)): RW.frame_pic("x", x, Y0 + 0.25, Z + 3.8, 1.1, 1.5, 1, seed=k)
for x in (-1.7, 1.7):
    W.model("wooden_bookshelf_worn", (x, Y0 + 0.6, Z), rot_z=R(180), height=2.2)
    W.model("book_encyclopedia_set_01", (x, Y0 + 0.6, Z + 2.2), rot_z=R(180), height=0.25, real=True)
W.model("wall_clock", (0.0, Y0 + 0.3, Z + 6.0), rot_z=R(180), height=0.6)
W.model("potted_plant_04", (X0 + 0.6, Y0 + 0.7, Z), height=1.3); W.model("potted_plant_01", (X0 + 0.6, Y1 - 0.7, Z), height=1.1)
for x in (-8.0, 8.4): W.model("marble_bust_01", (x, Y0 + 0.7, Z + 1.3), rot_z=R(180), height=0.6, real=True); B((0.6, 0.6, 1.3), (x, Y0 + 0.7, Z + 0.65), WHITE_STONE(), bevel=0.02)
for k in range(3): RW.banner(X1 - 0.3, YC - 3.5 + k * 3.5, Z + 2.6, 0.9, 1.8, rot_z=R(-90), crest=False, col="#d9a93c", trim="#f4efe4")

# ------------------------------------------------------------------ people: Ren at the front of the gold rows, Aldric right behind him
import r6
cast = r6.load_cast(PROJ) if RW.PEOPLE else {}   # the storyboard stages its own cast
def who(k, x, y, z, yaw, pose="stand", face="neutralTalk", seat=None):
    if k in cast: return r6.avatar(k, cast[k], (x, y, z), yaw=yaw, pose=pose, face=face, seat_h=seat)
def seat(r, side, k): x, y, z = SEATS[(r, side, k)]; return x, y, z
x, y, z = seat(0, -1, 3); who("ren", x, y, Z + STEP, -90, "sit", "deadpan", seat=z - Z - STEP)
x, y, z = seat(1, -1, 3); who("aldric", x, y, Z + 2 * STEP, -90, "sit", "smug", seat=z - Z - 2 * STEP)
ppl = []
for (r, side, k, tpl, face) in ((0, 1, 0, "gold_student_a", "neutralTalk"), (0, 1, 2, "gold_student_b", "smug"), (0, -1, 1, "gold_student_a", "deadpan"),
                                (1, 1, 1, "gold_student_b", "laugh"), (1, -1, 1, "gold_student_a", "smug"), (1, 1, 3, "gold_student_a", "neutralTalk"),
                                (2, -1, 2, "gold_student_b", "neutralTalk"), (2, 1, 0, "gold_student_a", "grin"), (2, 1, 2, "gold_student_b", "deadpan"),
                                (3, -1, 0, "gold_student_a", "smug"), (3, 1, 1, "gold_student_b", "neutralTalk"),
                                (4, -1, 1, "gray_student_a", "deadpan"), (4, 1, 2, "gray_student_b", "worried")):
    x, y, z = seat(r, side, k); ppl.append((tpl, x, y, -90, "sit", face, Z + STEP * (r + 1), z - Z - STEP * (r + 1)))
RW.extras(cast, ppl, seed=12)
who("headmaster", -6.4, YC + 1.6, Z, 90, "pointSide", "stern")

if __name__ == "__main__":
    VIEWS = {"wide":   ((-7.6, YC - 5.0, Z + 2.6), (5.0, YC + 1.0, Z + 2.2), 16, 0),
             "board":  ((4.2, YC - 4.8, Z + 3.2), (X0, YC + 0.6, Z + 2.6), 20, 0),
             "close":  ((-5.0, YC - 3.6, Z + 1.3), (-1.6, YC - 1.5, Z + 1.25), 32, 2.8),
             "window": ((5.45, Y1 - 2.4, Z + 3.2), (110.0, 300.0, 70.0), 24, 0)}
    _ax, _ay, _az = seat(1, -1, 3); _rx, _ry, _rz = seat(0, -1, 3)   # Aldric's seat, and Ren's in the row in front
    VIEWS["back"] = ((_ax + 1.4, _ay + 0.8, _az + 1.7), (_rx + 0.1, _ry, _rz + 0.75), 30, 2.8)   # over Aldric's shoulder onto Ren's desk (he copies)
    VIEWS["side"] = ((_rx - 1.6, YC, _az + 1.4), (_rx + 1.1, _ry, _rz + 1.0), 26, 2.8)   # from the front of the aisle, 3/4: Ren near, Aldric in the row behind him (the mid-row aim saw only Aldric's desk)
    base = os.path.splitext(OUT)[0]
    for v in VIEW.split(","):
        p_, a_, l_, fs = VIEWS[v]
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=0.0, save_blend=False)
