"""Hale's Bakery at night (snow-footprints): the golden shop front on Market Row with its sign and loaves in the window,
the back lane where the glowing trail ends at the back door, and the bakery inside (built off to the side at x = 40,
no front wall): brick ovens glowing, racks of loaves, the counter and the till with the notes under it.
The warmest place in the film, where the most unsettling discovery happens.
Run:  blender -b -P scripts/blender/world/snow_bakery.py -- <out.png> [scale%] [view: front | back | inside | till]"""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/snow_bakery.png")
scn = scene(); rng = random.Random(41)
from snowkit import *
VIEW = os.environ.get("SET_VIEW") or (sys.argv[sys.argv.index("--") + 3] if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 3 else "front")

GOLD = mat("gold_win", hexc("#3a2010"), 0.3, emit=hexc("#ffb048"), strength=4.0)
BRICK = tmat("brick", "white_sandstone_bricks", 1.2, tint=hexc("#b86a48"), tint_amt=0.7)
WOOD = mat("bwood", hexc("#6a3e24"), 0.6); CREAM = mat("cream", hexc("#f2e6c8"), 0.6)

# ------------------------------------------------------------------ the shop (front at y = -3, back at y = +3)
snow_ground(0, 0, 90, 60)
box("bakery", (9, 6, 5.0), (0, 0, 2.5), BRICK, bevel=0)
prism("b_roof", 9.6, 6.6, 2.0, (0, 0, 5.0), tmat("b_roof_t", "clay_roof_tiles_02", 2.0), rot_z=math.radians(90))
prism("b_roof_snow", 9.7, 6.7, 2.05, (0, 0, 5.12), SNOW, rot_z=math.radians(90))
box("b_chim", (0.8, 0.8, 2.6), (2.5, 1.0, 6.2), BRICK); box("b_chim_snow", (0.9, 0.9, 0.1), (2.5, 1.0, 7.55), SNOW)
for k in range(10):   # warm smoke from the oven chimney: soft blocks drifting up
    box("smoke", (0.5 + 0.08 * k,) * 3, (2.5 + 0.25 * k, 1.0 + 0.1 * k, 7.9 + 0.5 * k), mat(f"smoke{k}", hexc("#c8c0d0"), 0.9), rot=(0, 0, rng.uniform(0, 1)), bevel=0.15)
box("front_panel", (8.6, 0.1, 1.0), (0, -3.05, 0.5), WOOD, bevel=0)
for x in (-2.6, 2.6):   # the two display windows full of loaves
    box("display", (3.2, 0.08, 2.0), (x, -3.05, 2.0), GOLD, bevel=0)
    box("display_frame", (3.4, 0.12, 2.2), (x, -3.0, 2.0), WOOD, bevel=0)
    box("display_shelf", (3.0, 0.5, 0.06), (x, -3.3, 1.15), WOOD, bevel=0)
    for k in range(5): loaf(x - 1.2 + k * 0.6, -3.35, 1.18, rot=rng.uniform(-0.2, 0.2))
    box("sill_snow", (3.4, 0.4, 0.08), (x, -3.3, 0.96), SNOW, bevel=0.02)
box("front_door", (1.2, 0.12, 2.3), (0, -3.06, 1.15), mat("bdoor", hexc("#2a4a3a"), 0.5), bevel=0.02)
box("front_door_win", (0.7, 0.14, 0.9), (0, -3.08, 1.7), GOLD, bevel=0)
for k in range(9):   # striped awning, cream and red
    box("awning", (0.95, 1.6, 0.06), (-4.0 + k * 1.0, -3.8, 3.3), mat(f"aw{k % 2}", hexc(("#c83a32", "#f2e6c8")[k % 2]), 0.7), rot=(math.radians(-14), 0, 0), bevel=0)
box("awning_snow", (9.0, 1.4, 0.06), (0, -3.75, 3.42), SNOW, rot=(math.radians(-14), 0, 0), bevel=0.02)
sign("HALE'S BAKERY", (0, -3.12, 4.2), 6.0, 0.9, board="#2a1a10", ink="#ffd890", lit=2.0)
sign("OPEN 6AM", (0, -3.14, 2.55), 1.0, 0.22, board="#f2e6c8", ink="#7a2a20", size=0.12)
light("shop_glow", "AREA", (0, -4.5, 2.0), hexc("#ffb050"), 260, 6.0, (math.radians(-90), 0, 0))
for (x, y) in ((-7, -5.0), (7, -5.0)): model("street_lamp_01", (x, y, 0), height=4.2); light("lamp", "POINT", (x, y - 0.3, 3.9), hexc("#ffc880"), 90, 0.3)
house(-13, 0.5, 7, 6, 6.5, "#9aa8c0", rng, lit=0.1, name="row_w")   # Market Row asleep on either side
house(13, 0.5, 7, 6, 5.5, "#c8a8a0", rng, lit=0.15, name="row_e")
box("road", (90, 5.0, 0.03), (0, -7.5, 0.0), SNOW, bevel=0)
for (x, w) in ((-5, 2.0), (5.5, 2.6), (-10, 1.6)): bank(x, -4.9, w, 0.8, 0.6, rng)

# ------------------------------------------------------------------ the back lane (y > 3): back door, bins, crates, the trail's end
BACK = (1.8, 3.0)
box("back_door", (1.0, 0.12, 2.1), (BACK[0], BACK[1] + 0.06, 1.05), mat("bkdoor", hexc("#5a4a3a"), 0.6), bevel=0.02)
box("back_door_win", (0.4, 0.14, 0.5), (BACK[0], BACK[1] + 0.08, 1.65), GOLD, bevel=0)
box("back_step", (1.6, 0.6, 0.2), (BACK[0], BACK[1] + 0.35, 0.1), SNOW_SH)
light("back_lamp", "POINT", (BACK[0] + 0.9, BACK[1] + 0.5, 2.5), hexc("#ffc070"), 40, 0.2)
box("back_lamp_box", (0.18, 0.18, 0.25), (BACK[0] + 0.9, BACK[1] + 0.12, 2.5), mat("blamp", hexc("#fff0c0"), 0.3, emit=hexc("#ffd890"), strength=8))
box("lane_wall", (30, 0.4, 2.2), (0, 9.0, 1.1), tmat("lane_wall_t", "old_stone_wall", 1.5), bevel=0)
box("lane_wall_snow", (30, 0.5, 0.12), (0, 9.0, 2.26), SNOW, bevel=0.02)
for k, (x, c) in enumerate(((-1.2, "#3a5a3a"), (-0.4, "#4a4a52"))):   # bins with snow lids
    box("bin", (0.6, 0.6, 1.0), (x, 4.0, 0.5), mat(f"bin{k}", hexc(c), 0.5)); box("bin_snow", (0.65, 0.65, 0.08), (x, 4.0, 1.04), SNOW)
for (x, y, z) in ((4.0, 3.6, 0.3), (4.0, 3.6, 0.9), (4.7, 3.7, 0.3)):
    model("wooden_crate_01", (x, y, z - 0.3), height=0.6); box("crate_snow", (0.62, 0.62, 0.05), (x, y, z + 0.32), SNOW)
for k in range(3): box("flour_sack", (0.5, 0.35, 0.6), (3.0 + k * 0.1, 4.6 + k * 0.4, 0.3), CREAM, rot=(0, 0, rng.uniform(-0.3, 0.3)), bevel=0.12)
# the fresh trail arriving from Frost Lane and leaving again: blue, bright, a metre apart (Mum's leap-length steps)
prints([(-14, 7.5), (-4, 6.0), (BACK[0] - 0.1, BACK[1] + 0.8)], stride=1.0, glow=1.0, light_every=3)
prints([(BACK[0] + 0.25, BACK[1] + 0.8), (-4, 6.4), (-14, 8.0)], stride=1.0, glow=0.9, light_every=4)
flakes(0, 4, 20, 14, 6, 250, rng)
for bx in range(-40, 41, 6):   # ploughed berms along both kerbs
    for by in (-5.1, -9.9): bank(bx + rng.uniform(-1, 1), by, rng.uniform(3.5, 5.5), 0.7, rng.uniform(0.35, 0.6), rng)
prints([(-20, -9.0), (20, -8.6)], stride=0.5, glow=0.15, star=False); prints([(18, -6.2), (-2, -5.6), (-20, -6.0)], stride=0.45, glow=0.3, star=False)   # the town's old trails on Market Row

# ------------------------------------------------------------------ inside (x = 40; no front wall, cameras look toward +y)
IX = 40.0
box("i_floor", (7.2, 9, 0.1), (IX, -1.5, -0.04), tmat("i_floor_t", "wood_floor_worn", 1.2, tint=hexc("#7a4a2e"), tint_amt=0.65), bevel=0)
box("i_back", (7, 0.2, 3.2), (IX, 2.6, 1.6), BRICK, bevel=0)
box("i_left", (0.2, 6, 3.2), (IX - 3.5, 0, 1.6), mat("i_wall", hexc("#e8d0a8"), 0.8), bevel=0)
box("i_right", (0.2, 6, 3.2), (IX + 3.5, 0, 1.6), mat("i_wall", hexc("#e8d0a8"), 0.8), bevel=0)
box("i_ceil", (7, 6, 0.1), (IX, 0, 3.25), mat("i_ceil", hexc("#3a2a20"), 0.9), bevel=0)
for k in range(4): box("beam", (7, 0.2, 0.2), (IX, -2 + k * 1.4, 3.1), WOOD, bevel=0)
for x in (IX - 1.6, IX + 0.2):   # two brick ovens, mouths glowing orange
    box("oven", (1.5, 1.0, 1.8), (x, 2.0, 0.9), BRICK); box("oven_top", (1.6, 1.1, 0.1), (x, 2.0, 1.85), mat("oven_top", hexc("#5a3020"), 0.7))
    box("oven_mouth", (0.8, 0.06, 0.5), (x, 1.48, 0.95), mat("fire", hexc("#a02a08"), 0.5, emit=hexc("#ff4a10"), strength=3.5), bevel=0.05)
    light("oven_light", "POINT", (x, 1.1, 0.95), hexc("#ff8a38"), 120, 0.3)
RACK = (IX + 2.4, 1.6)
for k in range(4):   # a tall rack of loaves
    box("rack_shelf", (1.4, 0.5, 0.04), (RACK[0], RACK[1], 0.4 + k * 0.5), mat("rack", hexc("#8a8a90"), 0.4), bevel=0)
    for j in range(3): loaf(RACK[0] - 0.45 + j * 0.45, RACK[1], 0.42 + k * 0.5, rot=rng.uniform(-0.15, 0.15))
for sx in (-0.68, 0.68): box("rack_post", (0.04, 0.5, 2.1), (RACK[0] + sx, RACK[1], 1.05), mat("rack", hexc("#8a8a90"), 0.4), bevel=0)
COUNTER = (IX - 0.5, -0.4)
box("counter", (3.0, 0.8, 1.0), (COUNTER[0], COUNTER[1], 0.5), WOOD)
box("counter_top", (3.1, 0.9, 0.06), (COUNTER[0], COUNTER[1], 1.03), mat("ctop", hexc("#d8cdb8"), 0.4), bevel=0)
TILL = (COUNTER[0] - 0.8, COUNTER[1])
box("till", (0.55, 0.45, 0.3), (TILL[0], TILL[1], 1.21), mat("till", hexc("#7a8a5a"), 0.35))
box("till_keys", (0.45, 0.2, 0.1), (TILL[0], TILL[1] - 0.14, 1.4), mat("keys", hexc("#2a2a2a"), 0.4), rot=(math.radians(25), 0, 0))
box("till_flag", (0.3, 0.05, 0.15), (TILL[0], TILL[1] + 0.15, 1.47), mat("tflag", hexc("#f2e6c8"), 0.6))
NOTES = []
for k in range(14):   # the notes tucked under the till, one for every loaf; a paper corner shows from outside
    nx, ny = TILL[0] + rng.uniform(-0.3, 0.3), TILL[1] + rng.uniform(-0.25, 0.1)
    box("note", (0.16, 0.11, 0.004), (nx, ny, 1.065 + k * 0.002), mat("note", hexc("#f4ecd8"), 0.8), rot=(0, 0, rng.uniform(-0.6, 0.6)), bevel=0); NOTES.append((nx, ny))
NOTE_TOP = (TILL[0] + 0.05, TILL[1] - 0.35, 1.07)   # the one readable note, sticking out in front
box("note_top", (0.24, 0.16, 0.004), NOTE_TOP, mat("note", hexc("#f4ecd8"), 0.8), rot=(0, 0, 0.12), bevel=0)
tx = text("I'll pay you back", (NOTE_TOP[0], NOTE_TOP[1], NOTE_TOP[2] + 0.004), 0.022, mat("pencil", hexc("#3a3a4a"), 0.6), extrude=0.0005)
tx.rotation_euler = (0, 0, 0.12)   # lying flat on the note
for k in range(3): loaf(COUNTER[0] + 0.3 + k * 0.38, COUNTER[1] + 0.1, 1.06, rot=0.1)
model("wicker_basket_01", (COUNTER[0] + 1.1, COUNTER[1] - 0.1, 1.06), height=0.25)
for k in range(5): box("i_sack", (0.5, 0.35, 0.6), (IX - 3.0, -1.6 + k * 0.45, 0.3), CREAM, rot=(0, 0, rng.uniform(-0.2, 0.2)), bevel=0.12)
box("flour_dust", (1.2, 0.8, 0.005), (IX - 2.5, -0.6, 0.003), mat("flourd", hexc("#f4f0e8"), 0.9), bevel=0)
light("i_warm", "AREA", (IX, -2.0, 2.9), hexc("#ffc070"), 150, 3.0, (math.radians(30), 0, 0))

# ------------------------------------------------------------------ night
sky("#080e26", "#2a3a6a", 0.5, mid="#3a3466")
light("moon", "SUN", (0, 0, 30), hexc("#9ab4ff"), 0.8, rot=(math.radians(50), 0, math.radians(150)))   # moon from behind: cold rims on roofs and snow
backdrop("#26345e", rng, centre=(0, 0), r0=38, lit=0.35, skip=[(0, 18), (342, 360)])   # leave the inside set (x = 40) clear
fog("#3a4a80", 0.005, centre=(0, 0, 10), size=(90, 60, 25))

SPOTS = {"front_door": (0, -3.9), "back_step": (BACK[0], BACK[1] + 0.9), "till": TILL, "counter": COUNTER, "rack": RACK}
if __name__ == "__main__":
    VIEWS = {"front": ((-4.0, -14.0, 2.6), (0, -2.5, 2.8), 22, 8.0),                      # Market Row: the golden shop in the dark
             "back": ((-3.5, 7.8, 1.7), (BACK[0], BACK[1] + 0.4, 0.9), 22, 4.0),           # the lane: trail to the back door
             "inside": ((IX + 0.6, -3.6, 1.7), (IX - 0.2, 1.4, 1.0), 20, 4.0),             # ovens, rack, counter, till
             "till": ((NOTE_TOP[0] + 0.05, NOTE_TOP[1] - 0.45, 1.45), NOTE_TOP, 40, 2.8)}   # payoff: the notes under the till
    p_, a_, l_, fs = VIEWS[VIEW]
    render(OUT, SCALE, camera(p_, a_, lens=l_, fstop=fs), exposure=0.0, save_blend=False)
