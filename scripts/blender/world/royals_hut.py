"""royals set 6: Ren's family hut with half a roof, at the bottom edge of the gray streets (royals_world.HUT).
"We live in a hut with half a roof. We've never had anything. Not even shoes that fit." / "That night, Mom's hands were
gray again." / "Our hut was burning. A royal crest was nailed to the gate. The cake hit the mud."
Outside: a muddy yard behind a crooked fence and gate, a woodpile and chopping block, a hand pump, a dead vegetable
patch, a broken cart wheel, the gray houses close on both sides; the academy and the palace's crystal on the skyline.
Inside: Mom's straw bed under a patched quilt, one candle, a bucket catching drips, a tiny iron stove, too-small shoes by
the door, chalk height marks on the door frame, a drawing of Dad. The front half of the roof is gone: bare rafters, sky.
Variants (ROYALS_VARIANT): night (default: Mom's reveal, candle and cold moon), fire (dusk, the hut burning, the royal
crest nailed to the gate, smoke over the streets, the birthday cake in the mud, Mom's gray light rising).
Run:  blender -b -P scripts/blender/world/royals_hut.py -- <out.png> [scale%] [views] [project dir]
Views: wide (the yard and hut from the lane), inside (through the missing roof onto Mom's bed), close (Mom on the bed),
gate (the gate; in the fire variant the crest and the cake)."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wkit as W
from wkit import hexc
from mathutils import Vector
import royals_world as RW
from royals_world import P, T, B, C, R, GOLD

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/royals_hut.png")
VIEW = A[2] if len(A) > 2 else "wide"; PROJ = A[3] if len(A) > 3 else "projects/royals"
VAR_ = os.environ.get("ROYALS_VARIANT", "")
FIRE_V = VAR_ in ("fire", "rage"); RAGE_V = VAR_ == "rage"                                    # rage: the same evening, the ring splits, the fire goes out
scn = W.scene(); rng = random.Random(66)
RW.build(look="dusk" if FIRE_V else "night", academy_d="far", gray="full", city="far", road="far", snow=False)

HX, HY = RW.HUT; W_, D_, H_ = 5.4, 4.2, 2.6                     # the hut: front faces -y (towards the lane)
PL = T("distressed_painted_planks", 1.0, "#7a7468", 0.8)
OLDW = T("rough_wood", 0.9, "#5a4a3a", 0.85); MUD = P("#4a3c2e", rough=0.95, noise=0.35); IRON = P("#2a2624", rough=0.5)
PUDDLE = P("#3a4250", rough=0.05)

# ------------------------------------------------------------------ the yard: mud, puddles, a crooked fence and gate onto the lane
B((16, 14, 0.06), (HX, HY + 1.0, 0.03), MUD, bevel=0)
for k in range(7): C(rng.uniform(0.4, 1.0), 0.02, (HX + rng.uniform(-6, 6), HY + rng.uniform(-5, -2.5), 0.07), PUDDLE, verts=16).scale = (1, rng.uniform(0.5, 0.8), 1)
FY = HY - 5.6                                                                                # fence line along the lane
for k in range(15):
    x = HX - 7.5 + k * 1.07
    if abs(x - HX) < 0.9: continue                                                           # the gate gap
    B((0.12, 0.12, rng.uniform(1.1, 1.35)), (x, FY, 0.6), OLDW, rot=(R(rng.uniform(-6, 6)), R(rng.uniform(-6, 6)), 0), bevel=0.01)
for z in (0.45, 0.95):
    B((6.4, 0.06, 0.12), (HX - 4.2, FY - 0.05, z), OLDW, rot=(0, R(rng.uniform(-2, 2)), 0), bevel=0)
    B((6.4, 0.06, 0.12), (HX + 4.2, FY - 0.05, z), OLDW, rot=(0, R(rng.uniform(-2, 2)), 0), bevel=0)
GATE = (HX, FY - 0.08)
RENP = (GATE[0] + 0.3, GATE[1] - 1.7); CAKE = (GATE[0] + 1.15, GATE[1] - 1.0)                 # fire variant: where Ren kneels, where the cake fell
for k in range(5): B((0.14, 0.05, 1.2), (GATE[0] - 0.62 + k * 0.31, GATE[1], 0.65), OLDW, bevel=0.005)
for z in (0.35, 1.0): B((1.4, 0.05, 0.12), (GATE[0], GATE[1] - 0.05, z), OLDW, bevel=0)
B((1.5, 0.05, 0.12), (GATE[0], GATE[1] - 0.06, 0.68), OLDW, rot=(0, R(-24), 0), bevel=0)
for s in (-1, 1): B((0.16, 0.16, 1.5), (GATE[0] + s * 0.85, FY, 0.75), OLDW, bevel=0.01)
# woodpile, chopping block, pump, dead patch, wheel
for k in range(12): C(0.09, 0.9, (HX - 5.2 + (k % 4) * 0.2, HY + 0.6 + (k // 4) * 0.02, 0.12 + (k // 4) * 0.17), OLDW, rot=(R(90), 0, 0), verts=8)
C(0.3, 0.5, (HX - 4.2, HY - 1.6, 0.25), OLDW, verts=12); B((0.05, 0.05, 0.6), (HX - 4.15, HY - 1.6, 0.68), P("#6a4a2a"), rot=(R(25), 0, 0), bevel=0)
B((0.25, 0.08, 0.14), (HX - 4.15, HY - 1.75, 0.95), P("#8a8e94", rough=0.3), bevel=0)                  # the axe head
C(0.1, 1.1, (HX + 4.6, HY - 1.8, 0.55), IRON, verts=10); B((0.5, 0.08, 0.08), (HX + 4.8, HY - 1.8, 1.0), IRON, rot=(0, R(-20), 0), bevel=0)
B((0.4, 0.3, 0.3), (HX + 4.6, HY - 2.1, 0.15), OLDW, bevel=0.02)                                         # a bucket under the spout
for k in range(4):
    B((3.0, 0.3, 0.1), (HX + 3.2, HY - 3.6 + k * 0.6, 0.1), P("#3a2e22", rough=1.0), bevel=0)
    for j in range(5): B((0.04, 0.04, 0.22), (HX + 2.0 + j * 0.6, HY - 3.6 + k * 0.6, 0.2), P("#6a6040"), rot=(R(rng.uniform(-40, 40)), 0, 0), bevel=0)
C(0.55, 0.08, (HX - 6.0, HY - 3.8, 0.5), OLDW, rot=(R(75), 0, R(20)), verts=16)                        # broken cart wheel against the fence
W.model("wooden_crate_01", (HX + 2.2, HY + 2.6, 0), rot_z=R(30), height=0.6, real=True)

# ------------------------------------------------------------------ the hut: plank walls, a door hanging off, half a roof (the back half only)
hx0, hx1, hy0, hy1 = HX - W_ / 2, HX + W_ / 2, HY - D_ / 2, HY + D_ / 2
RW.wall("x", hx0, hx1, hy0, 0, H_, 0.14, PL, [(HX - 1.1, 0, 0.9, 1.9), (HX + 1.3, 1.0, 0.8, 0.7)])      # front: door and a small window
RW.wall("x", hx0, hx1, hy1, 0, H_, 0.14, PL)
RW.wall("y", hy0, hy1, hx0, 0, H_, 0.14, PL); RW.wall("y", hy0, hy1, hx1, 0, H_, 0.14, PL, [(HY + 0.6, 1.0, 0.7, 0.6)])
B((0.9, 0.06, 1.85), (HX - 1.5, hy0 - 0.35, 0.95), OLDW, rot=(0, 0, R(-55)), bevel=0.005)               # the door, hanging open on one hinge
B((W_ + 0.6, 0.1, 0.12), (HX, hy0 - 0.1, H_ + 0.06), OLDW, bevel=0)                                      # wall plate
# the back half of the roof: boards on a slope from the ridge down to the back wall; tarp patches
RZ = H_ + 1.2
for k in range(12):
    x = hx0 - 0.2 + k * (W_ + 0.4) / 11
    B((0.48, D_ / 2 + 0.5, 0.05), (x, HY + D_ / 4 + 0.15, (RZ + H_) / 2), P(rng.choice(("#5a5048", "#6a5e50", "#4a443e")), rough=0.95, noise=0.3), rot=(R(-29), 0, 0), bevel=0)
B((2.0, 1.4, 0.03), (HX + 0.8, HY + 1.0, (RZ + H_) / 2 + 0.06), P("#4a5a6a", rough=0.9), rot=(R(-29), 0, R(4)), bevel=0)   # a tarp
B((W_ + 0.6, 0.14, 0.14), (HX, HY, RZ), OLDW, bevel=0)                                                  # the ridge beam
for k in range(6):   # bare rafters over the front half, two broken off short
    x = hx0 + 0.2 + k * (W_ - 0.4) / 5; L = D_ / 2 + 0.3 if k not in (2, 4) else 0.8
    B((0.1, L, 0.12), (x, HY - L / 2 * 0.87, RZ - L / 2 * 0.48), OLDW, rot=(R(29), 0, 0), bevel=0)
# the hut's skin, up close: planks with dark seams and odd tones, nailed patches, corner posts, a sill beam on stones,
# door and window frames, a cracked pane with a rag behind it, stones and moss on the roof, the stove pipe through it
SEAM = P("#2a2420", rough=1.0); TONES = ("#6a6458", "#7e776a", "#5e5a52", "#8a8070")
def seams(axis, a0, a1, fixed, out, holes):
    a = a0 + 0.27
    while a < a1 - 0.1:
        segs = [(0.12, H_)]
        for (c, b, w_, hh) in holes:
            if abs(a - c) < w_ / 2 + 0.05: segs = [(0.12, b), (b + hh, H_)] if b > 0.2 else [(b + hh, H_)]
        for (z0, z1) in segs:
            if z1 - z0 > 0.1:
                loc = (a, fixed + out * 0.08, (z0 + z1) / 2) if axis == "x" else (fixed + out * 0.08, a, (z0 + z1) / 2)
                B((0.035, 0.02, z1 - z0) if axis == "x" else (0.02, 0.035, z1 - z0), loc, SEAM, bevel=0)
        a += rng.uniform(0.24, 0.32)
    for k in range(3):                                                                        # boards in another tone, a nailed patch
        c = rng.uniform(a0 + 0.4, a1 - 0.4); z = rng.uniform(0.4, H_ - 0.6)
        if any(abs(c - hc) < hw / 2 + 0.3 for (hc, hb, hw, hh) in holes): continue
        sz = (rng.uniform(0.5, 1.1), 0.03, rng.uniform(0.25, 0.6)) if axis == "x" else (0.03, rng.uniform(0.5, 1.1), rng.uniform(0.25, 0.6))
        loc = (c, fixed + out * 0.1, z) if axis == "x" else (fixed + out * 0.1, c, z)
        B(sz, loc, P(rng.choice(TONES), rough=0.95, noise=0.3), rot=(0, R(rng.uniform(-4, 4)), 0) if axis == "x" else (R(rng.uniform(-4, 4)), 0, 0), bevel=0.005)
seams("x", hx0, hx1, hy0, -1, [(HX - 1.1, 0, 0.9, 1.9), (HX + 1.3, 1.0, 0.8, 0.7)])
seams("y", hy0, hy1, hx0, -1, []); seams("y", hy0, hy1, hx1, 1, [(HY + 0.6, 1.0, 0.7, 0.6)])
for sx in (-1, 1):
    for sy in (-1, 1):
        B((0.2, 0.2, H_ + 0.1), (HX + sx * (W_ / 2 + 0.02), HY + sy * (D_ / 2 + 0.02), H_ / 2 + 0.05), OLDW, bevel=0.01)   # corner posts
        B((0.4, 0.4, 0.16), (HX + sx * (W_ / 2), HY + sy * (D_ / 2), 0.06), P("#6a6862", noise=0.3), bevel=0.04)          # stone pads
for s in (-1, 1): B((W_ + 0.3, 0.16, 0.16), (HX, HY + s * (D_ / 2 + 0.04), 0.14), OLDW, bevel=0.01)                       # sill beams
for s in (-1, 1): B((0.12, 0.18, 2.0), (HX - 1.1 + s * 0.52, hy0 - 0.06, 1.0), OLDW, bevel=0.01)                         # door frame
B((1.25, 0.2, 0.14), (HX - 1.1, hy0 - 0.06, 1.98), OLDW, bevel=0.01)
for s in (-1, 1): B((0.08, 0.14, 0.8), (HX + 1.3 + s * 0.44, hy0 - 0.06, 1.35), OLDW, bevel=0)                           # window frame
for zz in (0.97, 1.73): B((0.98, 0.18, 0.08), (HX + 1.3, hy0 - 0.06, zz), OLDW, bevel=0)
B((0.76, 0.02, 0.66), (HX + 1.3, hy0 - 0.01, 1.35), P("#9aa6b0", rough=0.05), bevel=0)                                   # the one pane
for k in range(3): B((0.012, 0.025, rng.uniform(0.15, 0.3)), (HX + 1.2 + k * 0.06, hy0 - 0.03, 1.4 + k * 0.03), P("#e8ecf0"), rot=(0, R(rng.uniform(-50, 50)), 0), bevel=0)   # the crack
B((0.7, 0.02, 0.55), (HX + 1.3, hy0 + 0.05, 1.32), P("#8a6a6a", rough=1.0), bevel=0)                                     # a rag for a curtain
B((0.4, 0.06, 0.75), (HX + 1.3 + 0.65, hy0 - 0.1, 1.3), OLDW, rot=(0, R(-8), R(-20)), bevel=0.005)                         # a shutter, one hinge
for k in range(5):                                                                        # stones holding the roof boards down
    C(rng.uniform(0.12, 0.2), 0.12, (HX + rng.uniform(-2.3, 2.3), HY + 1.0 + rng.uniform(-0.3, 0.3), (RZ + H_) / 2 + 0.12), P("#6a6a66", noise=0.3), rot=(R(-29), 0, 0), verts=7)
for k in range(8): B((rng.uniform(0.2, 0.5), rng.uniform(0.2, 0.5), 0.03), (HX + rng.uniform(-2.5, 2.5), HY + rng.uniform(0.5, 2.0), (RZ + H_) / 2 + 0.04 - (rng.random() - 0.5) * 0.3), P("#4a5a32", rough=1.0, noise=0.4), rot=(R(-29), 0, 0), bevel=0)   # moss
C(0.07, 1.6, (HX - 2.1, HY + 1.5, RZ + 0.2), IRON, verts=8); C(0.12, 0.08, (HX - 2.1, HY + 1.5, RZ + 1.0), IRON, verts=8)   # stove pipe through the roof, its cap
B((0.35, 0.2, 0.06), (HX - 2.1, HY + 1.5, RZ + 1.12), IRON, bevel=0)
# the yard, lived in: rain barrel, laundry line, bench by the door, boots, stepping stones, straw, a lantern hook, chickens
C(0.32, 0.8, (hx1 + 0.4, hy0 - 0.3, 0.4), OLDW, verts=14); C(0.33, 0.05, (hx1 + 0.4, hy0 - 0.3, 0.2), IRON, verts=14); C(0.33, 0.05, (hx1 + 0.4, hy0 - 0.3, 0.65), IRON, verts=14)
C(0.29, 0.02, (hx1 + 0.4, hy0 - 0.3, 0.79), PUDDLE, verts=14)
B((0.12, 1.2, 0.08), (hx1 + 0.3, hy0 + 0.2, H_ + 0.02), OLDW, rot=(R(-8), 0, 0), bevel=0)                                 # a broken gutter
B((0.1, 0.1, 2.0), (HX + 6.2, HY - 1.0, 1.0), OLDW, bevel=0.01)                                                         # laundry line pole
B((0.02, 1.0, 0.02), (HX + 5.8, HY - 1.0, 1.9), P("#c8c0b0"), bevel=0)
a_, b_ = (hx1, hy0 + 0.4, 2.0), (HX + 6.2, HY - 1.0, 1.9)
mx, my = (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2; L = math.hypot(b_[0] - a_[0], b_[1] - a_[1])
B((L, 0.015, 0.015), (mx, my, 1.95), P("#c8c0b0"), rot=(0, 0, math.atan2(b_[1] - a_[1], b_[0] - a_[0])), bevel=0)
for k, (c, w_, h_) in enumerate((("#7a7a80", 0.4, 0.5), ("#8a7a6a", 0.3, 0.6), ("#6a6a70", 0.5, 0.35), ("#9a9088", 0.25, 0.3))):
    t = 0.2 + k * 0.2; B((w_, 0.02, h_), (a_[0] + (b_[0] - a_[0]) * t, a_[1] + (b_[1] - a_[1]) * t, 1.93 - h_ / 2), P(c, rough=1.0), rot=(0, 0, math.atan2(b_[1] - a_[1], b_[0] - a_[0])), bevel=0)
for s in (-1, 1): C(0.15, 0.38, (HX - 2.0 + s * 0.45, hy0 - 0.45, 0.19), OLDW, verts=10)                                 # the bench
B((1.4, 0.3, 0.06), (HX - 2.0, hy0 - 0.45, 0.41), OLDW, bevel=0.01)
for s in (-1, 1): B((0.12, 0.26, 0.14), (HX - 2.0 + s * 0.09, hy0 - 0.45, 0.51), P("#3a2a1e"), bevel=0.02)                 # Mom's work boots on it
B((0.04, 0.22, 0.04), (HX - 0.35, hy0 - 0.15, 2.0), IRON, bevel=0)                                                       # the lantern hook, empty
for k in range(7): C(rng.uniform(0.2, 0.28), 0.06, (HX - 1.1 + 1.1 * k / 6 + rng.uniform(-0.15, 0.15), hy0 - 0.6 - k * (hy0 - 1.0 - FY) / 6, 0.07), P("#7a7670", noise=0.3), verts=7)   # stepping stones
for k in range(30): B((rng.uniform(0.1, 0.3), 0.02, 0.01), (HX + rng.uniform(-6, 6), HY + rng.uniform(-5, 2.5), 0.065), P("#b8a060", rough=1.0), rot=(0, 0, rng.uniform(0, 3)), bevel=0)   # straw
for k in range(14): RW.cone(0.06, rng.uniform(0.15, 0.3), (HX + rng.uniform(-7, 7), FY + rng.uniform(0.1, 0.5), 0.1), P("#6a6a40"), verts=3, rot_z=rng.uniform(0, 90))   # dead grass by the fence
def chicken(x, y, yaw, sleeping=False):
    root = bpy.data.objects.new("chicken", None); scn.collection.objects.link(root); wh = P("#e8e0d0", rough=0.9)
    ps = [B((0.2, 0.3, 0.2), (0, 0, 0.2), wh), B((0.12, 0.12, 0.14), (0, -0.16, 0.34 if not sleeping else 0.27), wh), B((0.04, 0.06, 0.03), (0, -0.25, 0.33 if not sleeping else 0.26), P("#e8a030"), bevel=0),
          B((0.04, 0.05, 0.06), (0, -0.17, 0.43 if not sleeping else 0.36), P("#c8202a"), bevel=0), B((0.14, 0.08, 0.14), (0, 0.16, 0.3), wh)]
    if not sleeping: ps += [B((0.025, 0.025, 0.1), (s * 0.05, 0, 0.05), P("#e8a030"), bevel=0) for s in (-1, 1)]
    for p_ in ps: p_.parent = root
    root.location = (x, y, 0.06); root.rotation_euler = (0, 0, R(yaw))
if not FIRE_V: chicken(HX - 3.0, HY - 2.8, 30, sleeping=True); chicken(HX - 3.3, HY - 2.6, -20, sleeping=True)
# across the lane: waste ground, a crumbling stone wall, a dead tree, weeds, an old cart, a trough
LY_ = FY - 4.0                                                                                # the lane's far edge
STONES = [P(c, noise=0.35) for c in ("#7a766e", "#6a665e", "#86827a", "#73705f")]
x_ = HX - 8.0                                                                                 # a low dry-stone wall: knee-high courses of small stones,
while x_ < HX + 8.0:                                                                          # crumbled in places, broken open across from the gate
    L_ = rng.uniform(0.28, 0.46); cx_ = x_ + L_ / 2; x_ += L_ + 0.015
    if abs(cx_ - HX) < 1.8: continue
    n_ = 4 if math.sin(cx_ * 0.9) > -0.3 else rng.choice((1, 2))
    for c_ in range(n_):
        if c_ == n_ - 1 and rng.random() < 0.3: continue
        h_ = rng.uniform(0.13, 0.17); B((L_ * rng.uniform(0.9, 1.0), rng.uniform(0.3, 0.38), h_), (cx_ + (c_ % 2) * 0.1, LY_ - 1.0 + rng.uniform(-0.03, 0.03), c_ * 0.16 + h_ / 2),
                                         rng.choice(STONES), rot=(0, R(rng.uniform(-3, 3)), R(rng.uniform(-4, 4))), bevel=0.035)
for k in range(14): B((rng.uniform(0.15, 0.3),) * 2 + (0.13,), (HX - 8 + rng.uniform(0, 16), LY_ - 0.5 + rng.uniform(-0.3, 0.3), 0.06), rng.choice(STONES), rot=(R(rng.uniform(-20, 20)), 0, R(rng.uniform(0, 90))), bevel=0.03)   # fallen stones
C(0.22, 3.2, (HX + 5.5, LY_ - 3.0, 1.6), P("#4a3a2e", noise=0.3), verts=8)                                                # the dead tree
for k in range(6):
    a = k * 1.05; L = rng.uniform(1.0, 1.8)
    B((0.1, 0.1, L), (HX + 5.5 + math.cos(a) * L * 0.35, LY_ - 3.0 + math.sin(a) * L * 0.35, 2.6 + k * 0.15), P("#4a3a2e"), rot=(math.sin(a) * R(50), math.cos(a) * R(-50), 0), bevel=0)
RW.tufts(HX - 9, HX + 9, LY_ - 6, LY_ + 0.4, 0.0, 160, rng, cols=("#5a6a3a", "#6a7a40", "#4a5a32", "#7a7a4a"))
RW.carriage(HX - 6.0, LY_ - 3.2, 0, 70, royal=False, horses=1, rng=rng) if not FIRE_V else None
B((1.6, 0.6, 0.5), (HX - 5.2, LY_ - 2.8, 0.25), P("#6a6862", noise=0.3), rot=(0, 0, R(70)), bevel=0.04); B((1.4, 0.45, 0.05), (HX - 5.2, LY_ - 2.8, 0.48), PUDDLE, rot=(0, 0, R(70)), bevel=0)   # trough
# gray house walls close on both sides (the neighbours)
for s in (-1, 1): RW.house(HX + s * 7.6, HY + 0.5, 6.0, 6.0, 4.5, RW.GRAY_WALL(), P("#5a5550", noise=0.3), rot_z=R(s * 3), lit=0.3, poor=True)

# ------------------------------------------------------------------ inside: bed, quilt, candle, stove, bucket, shoes, height marks, a drawing of Dad
FL = T("old_wood_floor", 0.9, "#5a4a3a", 0.85)
B((W_ - 0.2, D_ - 0.2, 0.06), (HX, HY, 0.05), FL, bevel=0)
BEDX, BEDY = HX + 1.3, HY + 1.2
B((1.0, 2.0, 0.3), (BEDX, BEDY, 0.18), OLDW, rot=(0, 0, R(90)), bevel=0.02)                              # bed frame on crates
B((0.95, 1.9, 0.16), (BEDX, BEDY, 0.4), P("#c8b48a", rough=1.0, noise=0.3), rot=(0, 0, R(90)), bevel=0.06)   # straw mattress
QUILT = ["#7a5a5a", "#5a6a7a", "#8a7a5a", "#6a6a6a", "#7a6a8a", "#5a7a6a"]
for i in range(4):
    for j in range(3): B((0.48, 0.3, 0.05), (BEDX - 0.65 + i * 0.44, BEDY - 0.32 + j * 0.3, 0.5), P(rng.choice(QUILT), rough=1.0), bevel=0.01)
B((0.4, 0.3, 0.12), (BEDX + 0.75, BEDY, 0.52), P("#d8d0c0", rough=1.0), bevel=0.04)                     # pillow
B((0.6, 0.6, 0.06), (HX - 0.6, HY + 1.2, 0.66), OLDW, bevel=0.01)                                      # the little table
for sx in (-1, 1):
    for sy in (-1, 1): B((0.05, 0.05, 0.62), (HX - 0.6 + sx * 0.25, HY + 1.2 + sy * 0.25, 0.33), OLDW, bevel=0)
CANDLE = (HX - 0.55, HY + 1.25, 0.7)
C(0.04, 0.12, (CANDLE[0], CANDLE[1], CANDLE[2] + 0.06), P("#efe4c8"), verts=10)
RW.cone(0.02, 0.06, (CANDLE[0], CANDLE[1], CANDLE[2] + 0.16), P("#ffd070", emit="#ffc050", strength=30), verts=6, rot_z=0)
W.light("candle", "POINT", (CANDLE[0], CANDLE[1], CANDLE[2] + 0.3), hexc("#ffb050"), 120, 0.05)
W.light("hutFill", "AREA", (HX, HY, H_ - 0.2), hexc("#ffb878"), 60, 3.0)                                   # warm bounce under the roof
for k in range(2): C(0.08, 0.05, (HX - 0.75 + k * 0.25, HY + 1.05, 0.72), P("#b8b0a0"), verts=10)       # two chipped bowls
B((0.5, 0.4, 0.5), (HX - 2.1, HY + 1.4, 0.3), IRON, bevel=0.02); C(0.06, 1.8, (HX - 2.1, HY + 1.5, 1.4), IRON, verts=8)   # tiny stove and pipe
C(0.16, 0.25, (HX - 0.2, HY - 0.1, 0.18), P("#6a6a68", rough=0.4), verts=12); C(0.15, 0.02, (HX - 0.2, HY - 0.1, 0.29), PUDDLE, verts=12)   # bucket catching drips
for s in (-1, 1): B((0.1, 0.22, 0.08), (HX - 1.6 + s * 0.07, hy0 + 0.35, 0.09), P("#5a3a2a"), bevel=0.02)   # too-small shoes by the door
for k in range(5):                                                                                       # chalk height marks on the door frame
    zz = 0.7 + k * 0.17; B((0.18, 0.01, 0.015), (HX - 1.62, hy0 + 0.09, zz), P("#f0ece0"), bevel=0)
B((1.2, 0.3, 0.04), (HX - 1.9, hy1 - 0.25, 1.3), OLDW, bevel=0.01)                                      # a shelf: a cup, a comb, a folded cloth
C(0.05, 0.1, (HX - 2.3, hy1 - 0.25, 1.37), P("#a07a5a"), verts=8); B((0.25, 0.18, 0.06), (HX - 1.7, hy1 - 0.25, 1.35), P("#8a8a9a"), bevel=0.01)
RW.frame_pic("x", HX - 0.2, hy1 - 0.08, 1.6, 0.35, 0.45, -1, pic="#6a6a6a", seed=4)                       # a drawing of Dad, in a plain frame
for k in range(3): B((0.32, 0.01, 0.3), (HX + 0.4 + k * 0.38, hy1 - 0.08, 1.15 + (k % 2) * 0.08), P("#e8e0cc"), rot=(0, R(rng.uniform(-6, 6)), 0), bevel=0)   # Ren's old school papers pinned up

# ------------------------------------------------------------------ the fire variant: flames, smoke, the crest on the gate, the cake in the mud, Mom's light rising
if FIRE_V:
    FA = P("#ff6a1a", emit="#ff8a20", strength=6); FB = P("#ffc040", emit="#ffd060", strength=9)
    import royals_rage   # its frame handler swaps drawings (VARS) and flickers lights (PULSE): the fire burns, not frozen (zaiyh 2026-12-11)
    spots = [(HX + rng.uniform(-W_ / 2 - 0.2, W_ / 2 + 0.2), HY + rng.uniform(-D_ / 2 - 0.2, D_ / 2 + 0.2), rng.uniform(0.2, H_ + 1.2), rng.uniform(0.2, 0.45), rng.uniform(0.7, 1.8), rng.uniform(0, 90)) for k in range(0 if RAGE_V else 70)]   # same rng draws as before: the rest of the set stays put
    sets_ = []; F_RIM = P("#d81e08", emit="#e8240a", strength=0.9); F_BODY = P("#ff6a10", emit="#ff7014", strength=1.4); F_CORE = P("#ffc030", emit="#ffc840", strength=2.6)   # low: brighter washed the sheets to cream
    for d in range(3 if spots else 0):   # three drawings of the same fire: each flame licks taller or shorter and leans
        fr = random.Random(900 + d); before = set(bpy.data.objects)
        for k, (x, y, z, r_, h_, rz_) in enumerate(spots):
            if k % 3: continue   # a few spikes left in the windows; the connected sheets below carry the fire
            RW.cone(r_ * fr.uniform(0.85, 1.15), h_ * fr.uniform(0.7, 1.35), (x + fr.uniform(-0.08, 0.08), y + fr.uniform(-0.08, 0.08), z), FA if k % 3 else FB, verts=4, rot_z=rz_ + fr.uniform(-15, 15))
        # the fire wraps the hut (zaiyh: "envelop the house... a connecting fire, not just spiky"): one cel flame sheet per
        # wall and two crossed over the roof, each a red rim, an orange body and a yellow core nested on the same outline
        o_ = W_ / 2 + 0.12; p_ = D_ / 2 + 0.12
        for i, (cx, cy, rz, nx, ny, w, z0, h) in enumerate((
                (HX, HY - p_, 0, 0, -1, W_ + 0.6, 0.0, H_ + 3.2), (HX, HY + p_, 180, 0, 1, W_ + 0.6, 0.0, H_ + 3.2),
                (HX + o_, HY, 90, 1, 0, D_ + 0.6, 0.0, H_ + 3.0), (HX - o_, HY, -90, -1, 0, D_ + 0.6, 0.0, H_ + 3.0),
                (HX, HY, 0, 0, -1, W_ * 0.95, H_ * 0.8, H_ * 1.6 + 2.0), (HX, HY, 90, 1, 0, D_ * 0.95, H_ * 0.8, H_ * 1.5 + 2.0))):   # zaiyh's house-fire reference: flames climb one to one and a half houses above the roof
            for (m, sc, out) in ((F_RIM, 1.0, 0.0), (F_BODY, 0.86, 0.03), (F_CORE, 0.62, 0.06)):
                c = royals_rage.flame_card(w * sc, h * (0.6 + 0.4 * sc), max(5, int(w * 2.2)), m, 5000 + d * 100 + i)
                c.location = (cx + nx * out, cy + ny * out, z0); c.rotation_euler = (0, 0, R(rz))
        sets_.append(royals_rage.group([o for o in bpy.data.objects if o not in before], f"fireDraw{d}"))
    if sets_: royals_rage.VARS.append(sets_)
    for k in range(0 if RAGE_V else 4):
        royals_rage.PULSE.append(W.light("fireL", "POINT", (HX + rng.uniform(-2, 2), HY + rng.uniform(-1.5, 1.5), 1.6), hexc("#ff7a2a"), 2500, 1.0))
    sm = bpy.data.materials.new("smoke"); sm.use_nodes = True; nt = sm.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
    vol = nt.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Color"].default_value = (0.12, 0.11, 0.1, 1); vol.inputs["Density"].default_value = 0.35
    nt.links.new(vol.outputs["Volume"], nt.nodes["Material Output"].inputs["Volume"])
    for k in range(0 if RAGE_V else 6):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(HX + k * 0.6, HY + k * 0.8, 5 + k * 3.2), segments=16, ring_count=8)
        o = bpy.context.object; o.scale = (2 + k * 0.8, 2 + k * 0.8, 2.2 + k * 0.6); o.data.materials.append(sm); royals_rage.drift(o, royals_rage.billow, ph=k * 1.7)
    sm2 = sm.copy(); sm2.node_tree.nodes["Principled Volume"].inputs["Color"].default_value = (0.5, 0.46, 0.42, 1)   # lighter smoke low down, lit orange by the flames
    sm2.node_tree.nodes["Principled Volume"].inputs["Density"].default_value = 0.9
    for k in range(0 if RAGE_V else 14):                                                               # puffs curling off the roof and out of the window
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(HX + rng.uniform(-2.0, 2.0) + k * 0.15, HY + rng.uniform(-1.0, 1.4) + k * 0.2, H_ + 1.0 + k * 0.6), segments=16, ring_count=8)
        o = bpy.context.object; s_ = 0.8 + k * 0.14; o.scale = (s_ * 1.3, s_, s_ * 0.9); o.data.materials.append(sm2); royals_rage.drift(o, royals_rage.billow, ph=k * 2.3)
    SMK = [P(c, rough=1.0) for c in (("#8a8884", "#a09c96", "#b8b4ae", "#6a6662") if RAGE_V else ("#3a3430", "#4a4440", "#5a524c", "#2e2a28"))]   # rage: pale snuffed smoke                     # blocky smoke puffs: EEVEE volumes barely read at this size
    import royals_rage
    def rise(o, f):   # the puff climbs the column on a 12 s loop, growing as it goes, shrinking away at the top (zaiyh 2026-12-11)
        t = (o["t0"] + f / 360) % 1; s = (0.45 + t * 1.3) / o["sz0"] * min(1.0, (1 - t) * 8)
        o.location = (HX + o["ox"] + t * 2.5, HY + o["oy"] + t * 3.0, H_ + 0.9 + t * 9.0 + o["oz"]); o.scale = (s, s, s); o.rotation_euler.z = o["rz0"] + f * 0.012
    for k in range(22):
        t = k / 21; sz = 0.45 + t * 1.3; ox, oy, oz = rng.uniform(-1.6, 1.6), rng.uniform(-0.8, 0.8), rng.uniform(-0.3, 0.3)
        o = B((sz, sz, sz), (HX + ox + t * 2.5, HY + oy + t * 3.0, H_ + 0.9 + t * 9.0 + oz),
              rng.choice(SMK), rot=(R(rng.uniform(0, 45)), R(rng.uniform(0, 45)), R(rng.uniform(0, 90))), bevel=0.08 * sz)
        o["t0"], o["sz0"], o["ox"], o["oy"], o["oz"], o["rz0"], o["nocull"] = t, sz, ox, oy, oz, o.rotation_euler.z, 1
        royals_rage.DRIFT.append((o, rise))
    sr = random.Random(4242)   # more smoke (zaiyh 2026-12-11, "not overboard"): two big columns off the tops of the taller flames
    for k in range(0 if RAGE_V else 36):
        t = (k % 18) / 18; side = -1 if k < 18 else 1; sz = 0.9 + t * 1.7
        a = (HX + side * sr.uniform(0.6, 1.8), HY + sr.uniform(-0.8, 0.8), H_ + 4.5 + sr.uniform(-0.4, 0.4)); d = (2.0 + side * 1.2, 3.5, 13.0)
        o = B((sz, sz, sz), tuple(a[i] + d[i] * t for i in range(3)), sr.choice(SMK), rot=(R(sr.uniform(0, 45)), R(sr.uniform(0, 45)), R(sr.uniform(0, 90))), bevel=0.08 * sz)
        royals_rage.drift(o, royals_rage.wisp, a=a, d=d, t0=t, loop=420, s0=0.9, s1=2.6, sz0=sz, rz0=o.rotation_euler.z)
    RW.sun_crest(GATE[0], GATE[1] - 0.12, 0.7, 0.32)                                                   # the royal crest, nailed to the gate
    C(0.03, 0.08, (GATE[0], GATE[1] - 0.15, 0.7), IRON, rot=(R(90), 0, 0), verts=6)
    RW.cake(CAKE[0], CAKE[1], 0.0, ruined=True, seed=12)                                                # the birthday cake, face down in the mud beside him
    GL = P("#c8ccd8", emit="#e0e4f0", strength=4)                                                      # the thin gray light rising out of the fire
    pt = lambda t: (HX + 0.6 + t * 6.0 + math.sin(t * 7) * 0.6, HY + 0.4 + t * 30, 3.0 + t * 20)
    GL2 = P("#a8b0c8", emit="#c8d0e8", strength=1.2)
    for k in range(0 if RAGE_V else 90):                                                         # one unbroken ribbon of light: each piece reaches the next
        a, b = pt(k / 90), pt((k + 1) / 90); d = [b[i] - a[i] for i in range(3)]; L = math.sqrt(sum(v * v for v in d))
        mid = tuple((a[i] + b[i]) / 2 for i in range(3)); th = 0.09 * (1 - 0.5 * k / 90)
        o = B((th, th, L * 1.15), mid, GL, bevel=0); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector(d))
        if k % 3 == 0:
            o = B((th * 3, th * 3, L * 3.2), mid, GL2, bevel=0); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector(d))   # soft glow round it
    for k in range(0 if RAGE_V else 30):                                                         # motes drifting off it
        c = pt(rng.uniform(0, 1)); s_ = rng.uniform(0.05, 0.12); B((s_, s_, s_), (c[0] + rng.uniform(-0.8, 0.8), c[1] + rng.uniform(-0.8, 0.8), c[2] + rng.uniform(-0.6, 0.6)), GL, bevel=0)

# ------------------------------------------------------------------ people and light
import r6
cast = r6.load_cast(PROJ) if RW.PEOPLE else {}   # the storyboard stages its own cast
if not FIRE_V:
    if "mom" in cast: r6.avatar("mom", cast["mom"], (BEDX - 0.4, BEDY - 0.55, 0.05), yaw=-35, pose="sit", face="sick", seat_h=0.46)
    _mx, _my = BEDX - 0.4, BEDY - 0.55; _rx, _ry = HX + 0.2, HY + 0.3; _d = math.hypot(_rx - _mx, _ry - _my) or 1.0
    _rx, _ry = _mx + (_rx - _mx) / _d * max(_d, 1.15), _my + (_ry - _my) / _d * max(_d, 1.15)   # Ren stood 0.78 m from Mom, pressed into her (zaiyh)
    if "ren" in cast: r6.avatar("ren", cast["ren"], (_rx, _ry, 0.05), yaw=115, pose="stand", face="shocked")
    W.light("moonFill", "AREA", (HX, HY - 0.6, H_ + 3.0), hexc("#7a90d0"), 400, 4.0)
else:
    if RAGE_V:
        ren_ = r6.avatar("ren", cast["ren"], (RENP[0], RENP[1], 0.0), yaw=0, pose="powerUp", face="rage") if "ren" in cast else None
        import royals_rage; royals_rage.build(RENP, (HX, HY, W_, D_, H_), ren_, rng)               # the white power, the fire snuffed
    elif "ren" in cast: r6.avatar("ren", cast["ren"], (RENP[0], RENP[1], 0.0), yaw=182, pose="kneelReach", face="crying")   # on his knees at the gate, reaching for the fire
RW.extras(cast, [("gray_student_b", HX - 9.5, FY - 2.6, 30, "stand", "worried"), ("gray_student_a", HX + 9.0, FY - 3.2, -30, "pointSide", "shocked")] if FIRE_V else [], seed=66)

RW.populate(cast, RW.HUT, radius=30, seed=67, limit=8)

if __name__ == "__main__":
    if RAGE_V:   # the ring splits, everything goes white, the fire goes out
        VIEWS = {"burst": ((RENP[0] + 1.9, RENP[1] - 3.0, 0.5), (RENP[0], RENP[1] + 0.6, 1.7), 18, 0),
                 "ren":   ((RENP[0] + 0.45, RENP[1] - 1.7, 0.7), (RENP[0], RENP[1], 1.3), 32, 0),
                 "ring":  ((RENP[0] + 0.6, RENP[1] - 0.95, 0.38), (RENP[0] + 0.2, RENP[1] - 0.45, 0.03), 45, 5.6),
                 "after": ((HX + 3.6, FY - 10.5, 1.3), (HX - 0.4, HY, 2.0), 22, 0)}
        import royals_rage; hc, ey = royals_rage.HEAD.get("c"), royals_rage.HEAD.get("eye")
        if hc is not None:   # the reference's close beats: the scream lit red and blue, the white eye with its tiny red pupil
            VIEWS["scream"] = ((hc.x + 0.25, hc.y - 1.0, hc.z - 0.15), (hc.x, hc.y, hc.z - 0.05), 60, 2.0)
            VIEWS["eye"] = ((ey.x - 0.02, ey.y - 0.32, ey.z + 0.01), (ey.x, ey.y, ey.z), 85, 2.8)
    elif FIRE_V:   # the fire, shot as a sequence: establish, over his shoulder, his face, the cake, the crest
        VIEWS = {"wide":  ((HX + 3.6, FY - 10.5, 1.3), (HX - 0.4, HY, 2.6), 22, 0),
                 "back":  ((RENP[0] + 0.55, RENP[1] - 2.6, 1.05), (HX - 0.1, HY - 0.5, 1.6), 30, 0),
                 "ren":   ((RENP[0] + 0.85, RENP[1] + 1.25, 1.12), (RENP[0], RENP[1] - 0.05, 1.06), 55, 2.4),
                 "cake":  ((CAKE[0] + 0.85, CAKE[1] - 0.8, 0.8), (CAKE[0] + 0.02, CAKE[1] + 0.02, 0.03), 32, 1.3),
                 "gate":  ((GATE[0] - 2.6, GATE[1] - 1.3, 1.2), (GATE[0] + 0.6, GATE[1] + 1.0, 0.9), 26, 0),
                 "far":   ((HX + 6.5, FY - 18.0, 5.0), (HX - 0.4, HY, 2.2), 26, 0),     # well back and up: the whole hut burning (moved angles landed inside the flame cards)
                 "side":  ((HX - 10.0, FY - 6.0, 1.8), (HX, HY, 2.2), 24, 0)}           # from the lane at the side
    else:
        VIEWS = {"wide":   ((HX + 4.2, FY - 9.0, 3.2), (HX - 0.6, HY + 0.4, 1.4), 20, 0),
                 "inside": ((HX + 2.3, HY - 1.7, 1.6), (HX + 0.5, HY + 0.6, 0.9), 16, 0),
                 "close":  ((HX + 0.73, HY - 1.24, 1.1), (BEDX - 0.4, BEDY - 0.55, 1.12), 38, 2.8),
                 "gate":   ((GATE[0] - 1.8, GATE[1] - 3.2, 1.3), (GATE[0] + 0.3, GATE[1] + 0.8, 0.7), 26, 0)}
    base = os.path.splitext(OUT)[0] + ("_rage" if RAGE_V else "_fire" if FIRE_V else "")
    for v in VIEW.split(","):
        p_, a_, l_, fs = VIEWS[v]
        if RAGE_V:
            close = v in ("scream", "eye", "ren", "ring")
            for o in royals_rage.WASH + royals_rage.BLAST: o.hide_render = close   # cut from the blast to the face, as an edit does
            for o in royals_rage.AURA: o.hide_render = False      # flame and lightning in every rage shot, the face close-ups too (zaiyh 2026-12-11)
            royals_rage.face_aura(p_)                                               # the flame cards turn to this shot's camera
            for o in royals_rage.EYEHALO: o.hide_render = v == "eye"
            for o in bpy.data.objects:
                if o.type == "LIGHT" and o.name.startswith("rage"):
                    if "e0" not in o: o["e0"] = o.data.energy                            # its full strength, set once
                    o.data.energy = o["e0"] * (0.3 if close else 1.0)                    # close-ups: the face lit, not burnt out
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=0.9 if not FIRE_V else 0.0, save_blend=False)
