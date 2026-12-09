"""Blocky (Roblox-style) stand-ins for the library props. wkit.model() uses these instead of the photo-scanned
models while wkit.BLOXY is on. Each builder makes the prop from parts at its real size (metres), at the origin,
standing on z=0 with its FRONT facing -y; model() then groups, rescales to the asked height, moves and turns it."""
import math
import wkit as W

_M = {}
def P(hexcol, emit=None, strength=0.0, rough=0.55):
    """smooth-plastic material, cached per colour"""
    k = (hexcol, emit, strength)
    if k not in _M: _M[k] = W.mat("plastic" + hexcol, W.hexc(hexcol), rough, emit=W.hexc(emit) if emit else None, strength=strength)
    return _M[k]
def B(size, loc, col, rot=(0, 0, 0), emit=None, strength=0.0): return W.box("part", size, loc, P(col, emit, strength), rot=rot, bevel=0.008)
def C(r, h, loc, col, rot=(0, 0, 0), emit=None, strength=0.0, verts=16): return W.cyl("part", r, h, loc, P(col, emit, strength), rot=rot, verts=verts)
FACE = (math.pi / 2, 0, 0)   # a cylinder turned to face -y

WOOD, DARKWOOD, CREAM, GOLD, METAL, BLACK = "#9a6a44", "#5e3e2a", "#efe4c8", "#d6aa48", "#8c8c88", "#2a2726"

def armchair():
    fab, patch = "#c7766a", "#e0aa48"
    B((0.9, 0.85, 0.32), (0, 0, 0.26), fab)                     # base
    B((0.66, 0.66, 0.16), (0, -0.05, 0.5), "#d68a7c")           # cushion
    B((0.9, 0.22, 0.78), (0, 0.32, 0.79), fab)                  # back
    for s in (-1, 1): B((0.16, 0.8, 0.34), (s * 0.37, -0.02, 0.58), fab)
    for sx in (-1, 1):
        for sy in (-1, 1): B((0.08, 0.08, 0.1), (sx * 0.38, sy * 0.34, 0.05), DARKWOOD)
    B((0.24, 0.012, 0.22), (0.18, 0.435, 0.92), patch)          # patches Grandma sewed on
    B((0.17, 0.012, 0.15), (-0.22, 0.435, 0.6), "#7e9a5a")
    B((0.012, 0.2, 0.16), (-0.455, -0.1, 0.6), patch)

def crt(w=0.7, d=0.55, h=0.5, body="#7a5236", ears=False):
    B((w, d, h), (0, 0, h / 2), body)
    B((w * 0.9, 0.02, h * 0.84), (0, -d / 2 - 0.005, h * 0.5), "#3a3532")
    B((w * 0.64, 0.02, h * 0.68), (-w * 0.08, -d / 2 - 0.012, h * 0.52), "#1c2428")
    for k in range(2): C(0.028, 0.03, (w * 0.34, -d / 2 - 0.02, h * (0.66 - k * 0.24)), CREAM, rot=FACE)
    for k in range(4): B((w * 0.5, 0.02, 0.025), (0, d / 2 + 0.005, h * (0.35 + k * 0.1)), "#2a2420")   # vents on the bare back
    if ears:
        for s in (-1, 1): B((0.015, 0.015, 0.42), (s * 0.12, 0.05, h + 0.18), METAL, rot=(0, s * 0.45, 0))
def television(): crt()
def television_small(): crt(0.5, 0.45, 0.42, "#6a6a62", ears=True)

def radio():
    B((0.5, 0.24, 0.32), (0, 0, 0.16), "#8a5a3a")
    B((0.5, 0.25, 0.04), (0, 0, 0.34), DARKWOOD)
    B((0.2, 0.02, 0.2), (-0.11, -0.125, 0.15), "#3a2a20")
    for k in range(4): B((0.18, 0.025, 0.012), (-0.11, -0.13, 0.08 + k * 0.045), "#6a4a34")   # grille bars
    B((0.17, 0.02, 0.07), (0.12, -0.125, 0.21), CREAM)
    for k in range(2): C(0.025, 0.03, (0.07 + k * 0.1, -0.13, 0.09), BLACK, rot=FACE)
    B((0.012, 0.012, 0.45), (0.2, 0.05, 0.58), METAL, rot=(0, 0.2, 0))

def side_table():
    B((0.6, 0.5, 0.05), (0, 0, 0.575), WOOD); B((0.52, 0.42, 0.03), (0, 0, 0.2), WOOD)
    for sx in (-1, 1):
        for sy in (-1, 1): B((0.05, 0.05, 0.55), (sx * 0.26, sy * 0.21, 0.275), DARKWOOD)

def tea_set():
    pot, cup = "#e9a0a0", CREAM
    B((0.46, 0.3, 0.02), (0, 0, 0.01), GOLD)
    C(0.08, 0.12, (-0.08, 0, 0.08), pot, verts=12); C(0.05, 0.03, (-0.08, 0, 0.155), pot, verts=12); C(0.015, 0.03, (-0.08, 0, 0.18), GOLD)
    B((0.1, 0.03, 0.03), (0.01, 0, 0.1), pot, rot=(0, -0.6, 0)); B((0.03, 0.02, 0.08), (-0.17, 0, 0.09), pot)
    for k, x in enumerate((0.1, 0.17)): C(0.035, 0.05, (x, -0.06 + k * 0.1, 0.045), cup, verts=10)

def oil_lamp():
    C(0.07, 0.04, (0, 0, 0.02), GOLD); C(0.02, 0.14, (0, 0, 0.11), GOLD)
    C(0.06, 0.14, (0, 0, 0.25), "#ffd89a", emit="#ffb85a", strength=4.0, verts=10); C(0.045, 0.04, (0, 0, 0.34), GOLD)

def vice():
    g = "#5a7a52"
    B((0.14, 0.24, 0.05), (0, 0, 0.025), g); B((0.14, 0.06, 0.12), (0, -0.06, 0.11), g); B((0.14, 0.06, 0.12), (0, 0.06, 0.11), g)
    C(0.012, 0.3, (0, 0.18, 0.11), METAL, rot=FACE); B((0.16, 0.02, 0.02), (0, 0.32, 0.11), METAL)

def desk_lamp():
    red = "#cf4a38"
    C(0.08, 0.03, (0, 0, 0.015), red); B((0.03, 0.03, 0.36), (0, 0, 0.195), METAL)
    B((0.03, 0.26, 0.03), (0, -0.115, 0.37), METAL); B((0.13, 0.13, 0.1), (0, -0.25, 0.33), red)
    B((0.1, 0.1, 0.01), (0, -0.25, 0.275), "#fff0c8", emit="#ffcf80", strength=6.0)

def screwdrivers():
    for k, c in enumerate(("#d04a3a", "#e0b23a")):
        B((0.035, 0.08, 0.035), (k * 0.06, -0.05, 0.018), c); B((0.012, 0.1, 0.012), (k * 0.06, 0.04, 0.018), METAL)

def wrench(): B((0.03, 0.18, 0.02), (0, 0, 0.01), METAL); B((0.07, 0.04, 0.02), (0, 0.1, 0.01), METAL)

def kettle():
    C(0.1, 0.17, (0, 0, 0.085), "#d8d2c6", verts=12); C(0.06, 0.03, (0, 0, 0.185), BLACK, verts=12)
    B((0.03, 0.03, 0.14), (0.0, 0.08, 0.2), BLACK, rot=(0.5, 0, 0)); B((0.03, 0.03, 0.12), (0, -0.12, 0.12), "#d8d2c6", rot=(-0.7, 0, 0))

def toolbox():
    red = "#b8402e"
    B((0.46, 0.22, 0.18), (0, 0, 0.09), red); B((0.47, 0.23, 0.03), (0, 0, 0.19), "#9a3424")
    for s in (-1, 1): B((0.02, 0.02, 0.06), (s * 0.08, 0, 0.23), METAL)
    B((0.18, 0.02, 0.02), (0, 0, 0.26), METAL)

def dresser():
    B((1.2, 0.5, 0.82), (0, 0, 0.47), WOOD); B((1.28, 0.56, 0.05), (0, 0, 0.905), DARKWOOD)
    for r in range(3):
        for c in (-1, 1):
            B((0.54, 0.02, 0.22), (c * 0.29, -0.255, 0.2 + r * 0.26), "#b07a50"); C(0.02, 0.03, (c * 0.29, -0.27, 0.2 + r * 0.26), GOLD, rot=FACE)
    for sx in (-1, 1):
        for sy in (-1, 1): B((0.07, 0.07, 0.06), (sx * 0.55, sy * 0.2, 0.03), DARKWOOD)

def mantel_clock():
    B((0.3, 0.12, 0.2), (0, 0, 0.1), DARKWOOD); B((0.2, 0.11, 0.08), (0, 0, 0.24), DARKWOOD)
    C(0.075, 0.02, (0, -0.065, 0.14), CREAM, rot=FACE, verts=16)
    B((0.008, 0.01, 0.05), (0, -0.08, 0.15), BLACK); B((0.04, 0.01, 0.008), (0.015, -0.08, 0.14), BLACK)   # six o'clock-ish hands

def frame(pic="#b89a78", w=0.4, h=0.5, stand=False):
    B((w, 0.03, h), (0, 0, h / 2 + (0.0 if not stand else 0.01)), GOLD)
    B((w * 0.74, 0.012, h * 0.76), (0, -0.018, h / 2), pic)
    B((w * 0.3, 0.012, h * 0.3), (0, -0.026, h * 0.55), "#e8c8a8")   # a blocky face in the photo
    if stand: B((0.03, 0.14, 0.03), (0, 0.06, 0.06), GOLD, rot=(0.9, 0, 0))

def wardrobe():
    paint = "#e9dcbc"
    B((1.0, 0.56, 1.8), (0, 0, 1.0), paint); B((1.08, 0.62, 0.08), (0, 0, 1.94), "#d2c19c")
    for s in (-1, 1):
        B((0.44, 0.02, 1.55), (s * 0.24, -0.285, 1.0), "#ddcda8"); C(0.022, 0.03, (s * 0.05, -0.3, 1.0), GOLD, rot=FACE)
    for sx in (-1, 1):
        for sy in (-1, 1): B((0.08, 0.08, 0.1), (sx * 0.44, sy * 0.22, 0.05), DARKWOOD)

def grandfather_clock():
    B((0.5, 0.32, 0.55), (0, 0, 0.275), DARKWOOD); B((0.4, 0.26, 0.95), (0, 0, 1.02), WOOD)
    B((0.5, 0.32, 0.5), (0, 0, 1.74), DARKWOOD); B((0.38, 0.28, 0.1), (0, 0, 2.04), WOOD)
    C(0.15, 0.02, (0, -0.165, 1.74), CREAM, rot=FACE)
    B((0.2, 0.02, 0.6), (0, -0.135, 1.05), "#2a1e18"); C(0.06, 0.02, (0, -0.15, 0.86), GOLD, rot=FACE)

def plant():
    C(0.15, 0.25, (0, 0, 0.125), "#c4673e"); C(0.17, 0.04, (0, 0, 0.25), "#b05a34")
    for (x, y, z, s) in ((0, 0, 0.42, 0.22), (0.12, 0.05, 0.55, 0.16), (-0.1, -0.04, 0.6, 0.18), (0.03, -0.1, 0.72, 0.15), (-0.05, 0.1, 0.78, 0.13)):
        B((s, s, s), (x, y, z), "#5f9a4a" if s > 0.15 else "#78b25a", rot=(0.3, 0.2, x * 5))

def street_lamp():
    g = "#2f3a30"
    B((0.3, 0.3, 0.25), (0, 0, 0.125), g); B((0.12, 0.12, 3.9), (0, 0, 2.2), g); B((0.5, 0.08, 0.08), (0, -0.2, 4.0), g, rot=(0, 0, math.pi / 2))
    B((0.34, 0.34, 0.42), (0, -0.4, 3.75), "#ffe2a8", emit="#ffc27a", strength=8.0); B((0.44, 0.44, 0.08), (0, -0.4, 4.0), g)
    B((0.14, 0.14, 0.12), (0, -0.4, 4.1), g)

def bench():
    for k in range(3): B((1.6, 0.13, 0.05), (0, -0.18 + k * 0.15, 0.45), WOOD)
    for k in range(2): B((1.6, 0.04, 0.12), (0, 0.24, 0.65 + k * 0.17), WOOD)
    for s in (-1, 1): B((0.07, 0.5, 0.45), (s * 0.7, 0, 0.225), "#2f3a30"); B((0.07, 0.06, 0.5), (s * 0.7, 0.24, 0.7), "#2f3a30")

def planter():
    B((1.0, 0.4, 0.4), (0, 0, 0.2), WOOD); B((0.94, 0.34, 0.02), (0, 0, 0.39), "#4a3426")
    for k, c in enumerate(("#d65a4a", "#e8c44a", "#e88aa8", "#d65a4a", "#e8c44a")):
        B((0.06, 0.06, 0.22), (-0.38 + k * 0.19, 0, 0.5), "#5f9a4a"); B((0.13, 0.13, 0.1), (-0.38 + k * 0.19, 0, 0.64), c)

def crate():
    B((0.5, 0.5, 0.5), (0, 0, 0.25), "#b88a58")
    for z in (0.08, 0.25, 0.42): B((0.52, 0.52, 0.06), (0, 0, z), "#9a7044")

def bookshelf():
    import random; rr = random.Random(5)
    B((0.9, 0.32, 1.7), (0, 0.02, 0.85), DARKWOOD)
    for k in range(5): B((0.84, 0.3, 0.03), (0, -0.01, 0.06 + k * 0.4), WOOD)
    for k in range(4):   # rows of chunky books, a few leaning
        x = -0.38
        while x < 0.34:
            w = rr.uniform(0.04, 0.08); h = rr.uniform(0.2, 0.32); c = rr.choice(("#c0453a", "#e0b04a", "#5f8a4a", "#8a5a9a", "#e8dcc0", "#d9774a", "#6a4a34"))
            B((w, 0.22, h), (x + w / 2, -0.03, 0.075 + k * 0.4 + h / 2), c, rot=(0, 0.15 if rr.random() < 0.12 else 0, 0)); x += w + 0.008

def floor_lamp():
    C(0.15, 0.04, (0, 0, 0.02), DARKWOOD); C(0.025, 1.3, (0, 0, 0.67), GOLD)
    B((0.36, 0.36, 0.3), (0, 0, 1.42), "#f2c27a", emit="#ffb860", strength=3.0)

def coffee_table():
    C(0.4, 0.05, (0, 0, 0.375), WOOD, verts=16); C(0.05, 0.33, (0, 0, 0.18), DARKWOOD); C(0.2, 0.03, (0, 0, 0.015), DARKWOOD)
    B((0.18, 0.12, 0.04), (0.1, 0.05, 0.42), "#c0453a"); B((0.16, 0.11, 0.03), (0.1, 0.05, 0.455), "#e0b04a")   # a stack of books

def school_desk():
    B((0.7, 0.5, 0.04), (0, 0, 0.72), "#c8945a"); B((0.66, 0.46, 0.12), (0, 0.0, 0.64), "#b07a48")   # lid and book box
    for sx in (-1, 1):
        for sy in (-1, 1): B((0.04, 0.04, 0.58), (sx * 0.31, sy * 0.21, 0.29), "#4f6a5a")

def school_chair():
    B((0.42, 0.4, 0.04), (0, 0, 0.44), "#c8945a"); B((0.42, 0.04, 0.3), (0, 0.2, 0.68), "#c8945a")
    for sx in (-1, 1):
        for sy in (-1, 1): B((0.035, 0.035, 0.44), (sx * 0.18, sy * 0.17, 0.22), "#4f6a5a")
    for sx in (-1, 1): B((0.035, 0.035, 0.32), (sx * 0.18, 0.19, 0.6), "#4f6a5a")

def wall_clock():
    C(0.2, 0.05, (0, 0, 0.2), "#f4f1ea", rot=FACE, verts=24); C(0.22, 0.04, (0, 0.01, 0.2), BLACK, rot=FACE, verts=24)
    B((0.012, 0.01, 0.12), (0, -0.03, 0.25), BLACK); B((0.09, 0.01, 0.012), (0.04, -0.03, 0.2), BLACK)

BUILD = {"SchoolDesk_01": school_desk, "SchoolChair_01": school_chair, "wall_clock": wall_clock, "coffee_table_round_01": coffee_table, "wooden_bookshelf_worn": bookshelf, "floor_lamp": floor_lamp, "ArmChair_01": armchair, "Television_01": television, "television_02": television_small,
         "vintage_radio_transceiver": radio, "side_table_01": side_table, "tea_set_01": tea_set, "vintage_oil_lamp": oil_lamp,
         "bench_vice_01": vice, "desk_lamp_arm_01": desk_lamp, "screwdrivers_02": screwdrivers, "adjustable_wrench": wrench,
         "vintage_electric_kettle": kettle, "metal_toolbox": toolbox, "vintage_cabinet_01": dresser, "mantel_clock_01": mantel_clock,
         "standing_picture_frame_01": lambda: frame("#a8b890", 0.2, 0.24, stand=True), "fancy_picture_frame_01": frame,
         "hanging_picture_frame_01": lambda: frame("#c89a8a"), "hanging_picture_frame_02": lambda: frame("#a8b890", 0.35, 0.35),
         "hanging_picture_frame_03": lambda: frame("#d8b878", 0.5, 0.35), "painted_wooden_cabinet": wardrobe,
         "vintage_grandfather_clock_01": grandfather_clock, "potted_plant_02": plant, "street_lamp_01": street_lamp,
         "painted_wooden_bench": bench, "planter_box_01": planter, "wooden_crate_01": crate}
