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
import royals_world as RW
from royals_world import P, T, B, C, R, GOLD

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT, SCALE = W.args("out/blender/royals_hut.png")
VIEW = A[2] if len(A) > 2 else "wide"; PROJ = A[3] if len(A) > 3 else "projects/royals"
FIRE_V = os.environ.get("ROYALS_VARIANT") == "fire"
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
    for k in range(70):
        x = HX + rng.uniform(-W_ / 2 - 0.2, W_ / 2 + 0.2); y = HY + rng.uniform(-D_ / 2 - 0.2, D_ / 2 + 0.2); z = rng.uniform(0.2, H_ + 1.2)
        RW.cone(rng.uniform(0.2, 0.45), rng.uniform(0.7, 1.8), (x, y, z), FA if k % 3 else FB, verts=4, rot_z=rng.uniform(0, 90))
    for k in range(4): W.light("fireL", "POINT", (HX + rng.uniform(-2, 2), HY + rng.uniform(-1.5, 1.5), 1.6), hexc("#ff7a2a"), 2500, 1.0)
    sm = bpy.data.materials.new("smoke"); sm.use_nodes = True; nt = sm.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
    vol = nt.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Color"].default_value = (0.12, 0.11, 0.1, 1); vol.inputs["Density"].default_value = 0.35
    nt.links.new(vol.outputs["Volume"], nt.nodes["Material Output"].inputs["Volume"])
    for k in range(6):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(HX + k * 0.6, HY + k * 0.8, 5 + k * 3.2), segments=16, ring_count=8)
        o = bpy.context.object; o.scale = (2 + k * 0.8, 2 + k * 0.8, 2.2 + k * 0.6); o.data.materials.append(sm)
    sm2 = sm.copy(); sm2.node_tree.nodes["Principled Volume"].inputs["Color"].default_value = (0.5, 0.46, 0.42, 1)   # lighter smoke low down, lit orange by the flames
    sm2.node_tree.nodes["Principled Volume"].inputs["Density"].default_value = 0.9
    for k in range(14):                                                                                # puffs curling off the roof and out of the window
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(HX + rng.uniform(-2.0, 2.0) + k * 0.15, HY + rng.uniform(-1.0, 1.4) + k * 0.2, H_ + 1.0 + k * 0.6), segments=16, ring_count=8)
        o = bpy.context.object; s_ = 0.8 + k * 0.14; o.scale = (s_ * 1.3, s_, s_ * 0.9); o.data.materials.append(sm2)
    SMK = [P(c, rough=1.0) for c in ("#3a3430", "#4a4440", "#5a524c", "#2e2a28")]                     # blocky smoke puffs: EEVEE volumes barely read at this size
    for k in range(22):
        t = k / 21; sz = 0.45 + t * 1.3
        B((sz, sz, sz), (HX + rng.uniform(-1.6, 1.6) + t * 2.5, HY + rng.uniform(-0.8, 0.8) + t * 3.0, H_ + 0.9 + t * 9.0 + rng.uniform(-0.3, 0.3)),
          rng.choice(SMK), rot=(R(rng.uniform(0, 45)), R(rng.uniform(0, 45)), R(rng.uniform(0, 90))), bevel=0.08 * sz)
    RW.sun_crest(GATE[0], GATE[1] - 0.12, 0.7, 0.32)                                                   # the royal crest, nailed to the gate
    C(0.03, 0.08, (GATE[0], GATE[1] - 0.15, 0.7), IRON, rot=(R(90), 0, 0), verts=6)
    CK = (GATE[0] + 1.2, GATE[1] + 1.0)                                                                # the birthday cake, face down in the mud
    C(0.28, 0.22, (CK[0], CK[1], 0.12), P("#f4e8d8", rough=0.5), rot=(R(25), 0, 0), verts=24); C(0.3, 0.06, (CK[0] + 0.05, CK[1] - 0.05, 0.05), P("#f8f0e8", rough=0.4), verts=24)
    for k in range(5): C(0.012, 0.09, (CK[0] + rng.uniform(-0.2, 0.2), CK[1] - 0.3 + rng.uniform(-0.1, 0.1), 0.06), P(rng.choice(("#e86a8a", "#6a9ae8", "#e8d86a"))), rot=(R(80), 0, R(rng.uniform(0, 180))), verts=6)
    for k in range(4): bpy.ops.mesh.primitive_uv_sphere_add(radius=0.04, location=(CK[0] + rng.uniform(-0.4, 0.4), CK[1] + rng.uniform(-0.4, 0.4), 0.08), segments=8, ring_count=5); bpy.context.object.data.materials.append(P("#e83a4a"))
    GL = P("#c8ccd8", emit="#e0e4f0", strength=4)                                                      # the thin gray light rising out of the fire
    for k in range(24):
        t = k / 23; B((0.08, 0.08, 1.4), (HX + 0.6 + t * 6.0 + math.sin(t * 7) * 0.6, HY + 0.4 + t * 30, 3.0 + t * 20), GL, rot=(R(-50), 0, R(10 + math.sin(t * 5) * 20)), bevel=0)

# ------------------------------------------------------------------ people and light
import r6
cast = r6.load_cast(PROJ) if RW.PEOPLE else {}   # the storyboard stages its own cast
if not FIRE_V:
    if "mom" in cast: r6.avatar("mom", cast["mom"], (BEDX - 0.4, BEDY - 0.55, 0.05), yaw=-60, pose="sit", face="worried", seat_h=0.46)
    if "ren" in cast: r6.avatar("ren", cast["ren"], (HX + 0.2, HY + 0.3, 0.05), yaw=115, pose="stand", face="shocked")
    W.light("moonFill", "AREA", (HX, HY - 0.6, H_ + 3.0), hexc("#7a90d0"), 400, 4.0)
else:
    if "ren" in cast: r6.avatar("ren", cast["ren"], (GATE[0] + 0.6, GATE[1] - 1.6, 0.0), yaw=200, pose="stand", face="heartbroken")
RW.extras(cast, [("gray_student_b", HX - 9.5, FY - 2.6, 30, "stand", "worried"), ("gray_student_a", HX + 9.0, FY - 3.2, -30, "pointSide", "shocked")] if FIRE_V else [], seed=66)

if __name__ == "__main__":
    VIEWS = {"wide":   ((HX + 4.2, FY - 9.0, 3.2), (HX - 0.6, HY + 0.4, 1.4), 20, 0),
             "inside": ((HX + 2.3, HY - 1.7, 1.6), (HX + 0.5, HY + 0.6, 0.9), 16, 0),
             "close":  ((HX + 0.6, HY - 1.6, 1.0), (BEDX - 0.4, BEDY - 0.55, 0.95), 32, 2.8),
             "gate":   ((GATE[0] - 1.8, GATE[1] - 3.2, 1.3), (GATE[0] + 0.3, GATE[1] + 0.8, 0.7), 26, 0)}
    base = os.path.splitext(OUT)[0] + ("_fire" if FIRE_V else "")
    for v in VIEW.split(","):
        p_, a_, l_, fs = VIEWS[v]
        W.render(f"{base}_{v}.png", SCALE, W.camera(p_, a_, lens=l_, fstop=fs), samples=32, exposure=0.9 if not FIRE_V else 0.0, save_blend=False)
