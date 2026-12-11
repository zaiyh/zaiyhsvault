"""Sky-drill ("Nobody Goes Above Ground") props, blocky like bloxy.py: each builder makes the prop from parts at its real
size (metres; an R6 character is about 2 m), at the origin, standing on z=0 with its FRONT facing -y.
Brand-new for this video (lab/lessons: new sets every video). Four places: the underground village, the buried metal
face, the surface, the stone palace.
  import skydrill_props as SP; SP.BUILD["mine_cart"]()          # in a set script, then group / move the new objects
Parts that animate get their own names (giant_face: "lidL", "lidR", "keyhole"; mine_cart: "wheel").
Check them without Blender: python scripts/blender/world/props_preview.py out/blender/sky-drill_props.png"""
import math
import wkit as W
from bloxy import P

R = math.radians
# --- the four primitives every builder uses (props_preview.py swaps these out to draw without Blender) ----------
def box(size, loc, col, rot=(0, 0, 0), name="part", emit=None, strength=0.0, bevel=0.01):
    return W.box(name, size, loc, P(col, emit, strength), rot=rot, bevel=bevel)
def cyl(r, h, loc, col, rot=(0, 0, 0), name="part", emit=None, strength=0.0, verts=16):
    return W.cyl(name, r, h, loc, P(col, emit, strength), rot=rot, verts=verts)
def cone(r1, r2, h, loc, col, rot=(0, 0, 0), name="part", emit=None, strength=0.0, verts=12):
    import bpy
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=h, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(P(col, emit, strength)); return o
def ball(r, loc, col, scale=(1, 1, 1), name="part", emit=None, strength=0.0, seg=12):
    import bpy
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.name = name; o.scale = scale; o.data.materials.append(P(col, emit, strength)); return o
FACE = (R(90), 0, 0)   # a cylinder turned to face -y
SIDE = (0, R(90), 0)   # a cylinder lying along x

# --- palette -----------------------------------------------------------------------------------------------------
WOOD, DARKWOOD, PALEWOOD = "#8a5a36", "#5a3a24", "#b48a5a"
DIRT, DIRT_D, ROCK, ROCK_D = "#7a5232", "#5a3a22", "#7c746c", "#5a544e"
IRON, STEEL, RUST, ROPE = "#4a4a4e", "#9aa0a8", "#9a5a32", "#c8a870"
LAMP, LAMP_E = "#ffd890", "#ffb050"                     # warm lantern glass and its light
GLOW, GLOW_E = "#7ae8e0", "#40d8d0"                     # glowing mushroom caps (cyan against the warm lamps)
CAP, CAP_D, STEM = "#c84a3a", "#9a3428", "#efe2c8"      # farmed mushrooms
GRASS, GRASS_D = "#6ab84a", "#4a9a36"
STONE, STONE_D, STONE_L = "#a8a29a", "#7e7870", "#c8c2b8"
PURPLE, GOLD, RED = "#3e2456", "#d0a030", "#8a2a2a"     # the king's purple and gold, the palace's red carpet
METAL, METAL_D, EYE_E = "#6e7480", "#454a54", "#ffd040"

# ================================================= underground village =================================================
def pickaxe():   # standing on its head, handle up, leaning on nothing (props lean via the set's rotation)
    box((0.06, 0.06, 1.0), (0, 0, 0.56), WOOD)
    box((0.7, 0.08, 0.08), (0, 0, 0.08), IRON); box((0.08, 0.1, 0.12), (0, 0, 0.1), IRON)
    for s in (-1, 1): cone(0.05, 0.0, 0.14, (s * 0.41, 0, 0.08), STEEL, rot=(0, s * R(90), 0), verts=4)

def shovel():
    box((0.05, 0.05, 1.1), (0, 0, 0.75), WOOD); box((0.22, 0.05, 0.06), (0, 0, 1.33), DARKWOOD)
    box((0.3, 0.04, 0.34), (0, 0, 0.17), STEEL); box((0.06, 0.05, 0.1), (0, 0, 0.36), IRON)

def mine_cart(load=True):
    box((1.2, 0.8, 0.6), (0, 0, 0.62), RUST); box((1.26, 0.86, 0.08), (0, 0, 0.94), IRON)        # tub and rim
    for s in (-1, 1): box((0.06, 0.84, 0.56), (s * 0.45, 0, 0.62), IRON, bevel=0)                  # straps
    box((1.0, 0.6, 0.1), (0, 0, 0.3), IRON)                                                         # chassis
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(0.16, 0.08, (sx * 0.4, sy * 0.36, 0.16), IRON, rot=FACE, name="wheel")   # axle along y: it rolls along x
    if load:
        ball(0.5, (0, 0, 0.98), DIRT, scale=(1.1, 0.75, 0.45)); ball(0.22, (0.28, 0.1, 1.12), DIRT_D)
        box((0.24, 0.2, 0.18), (-0.3, -0.12, 1.1), ROCK, rot=(0.2, 0.3, 0.4))

def rails(length=4.0):
    for s in (-1, 1): box((0.06, length, 0.08), (s * 0.36, 0, 0.12), STEEL, bevel=0)
    n = int(length / 0.6)
    for k in range(n): box((1.0, 0.16, 0.08), (0, -length / 2 + 0.3 + k * 0.6, 0.04), DARKWOOD)

def dirt_basket():   # what the kids carry the dirt away in
    cyl(0.28, 0.36, (0, 0, 0.18), PALEWOOD, verts=10)
    for k in range(3): cyl(0.29, 0.04, (0, 0, 0.06 + k * 0.12), WOOD, verts=10)                     # woven bands
    ball(0.26, (0, 0, 0.36), DIRT, scale=(1, 1, 0.5))
    for s in (-1, 1): box((0.04, 0.04, 0.3), (s * 0.24, 0, 0.5), ROPE, rot=(0, s * R(-20), 0), bevel=0)
    box((0.32, 0.04, 0.04), (0, 0, 0.64), ROPE, bevel=0)

def wheelbarrow():
    box((0.6, 0.9, 0.3), (0, -0.05, 0.5), "#5a6a72"); box((0.64, 0.94, 0.05), (0, -0.05, 0.66), IRON)
    cyl(0.2, 0.08, (0, -0.55, 0.2), IRON, rot=SIDE)
    for s in (-1, 1):
        box((0.05, 1.3, 0.05), (s * 0.24, 0.55, 0.5), WOOD, rot=(R(-12), 0, 0))   # handles reach out the back
        box((0.05, 0.05, 0.36), (s * 0.2, 0.25, 0.18), WOOD)
    ball(0.3, (0, -0.05, 0.66), DIRT, scale=(1, 1.4, 0.5))

def support_frame(w=3.2, h=3.0):   # the timber that holds a tunnel up: two posts and a beam
    for s in (-1, 1): box((0.26, 0.26, h), (s * w / 2, 0, h / 2), WOOD)
    box((w + 0.5, 0.3, 0.3), (0, 0, h + 0.1), DARKWOOD)
    for s in (-1, 1): box((0.14, 0.2, 0.8), (s * (w / 2 - 0.3), 0, h - 0.3), WOOD, rot=(0, s * R(-45), 0))   # braces

def lantern(glow=True):   # hangs from a hook (z=0 is the top of its ring)
    box((0.03, 0.03, 0.12), (0, 0, -0.06), IRON, bevel=0)
    box((0.28, 0.28, 0.04), (0, 0, -0.14), IRON); box((0.3, 0.3, 0.04), (0, 0, -0.52), IRON)
    box((0.22, 0.22, 0.34), (0, 0, -0.33), LAMP, emit=LAMP_E if glow else None, strength=6.0 if glow else 0.0)
    for sx in (-1, 1):
        for sy in (-1, 1): box((0.03, 0.03, 0.38), (sx * 0.12, sy * 0.12, -0.33), IRON, bevel=0)

def lamp_post():
    box((0.18, 0.18, 2.6), (0, 0, 1.3), WOOD); box((0.7, 0.12, 0.12), (0.26, 0, 2.5), DARKWOOD)
    _shift(lantern, (0.52, 0, 2.44))

def mushroom_giant(h=2.6, glow=True):   # the cave's own light: tall, cyan-glowing caps
    cyl(0.16, h, (0, 0, h / 2), STEM, verts=10)
    ball(0.9, (0, 0, h), GLOW, scale=(1, 1, 0.45), emit=GLOW_E if glow else None, strength=3.0 if glow else 0.0)
    for k in range(6):
        a = k * math.pi / 3; ball(0.09, (math.cos(a) * 0.55, math.sin(a) * 0.55, h + 0.28), "#e8fffc", emit="#a0fff8", strength=4.0)

def mushroom_cluster():
    for (x, y, r, hh) in ((0, 0, 0.22, 0.42), (0.3, 0.12, 0.15, 0.3), (-0.26, 0.18, 0.13, 0.26), (0.1, -0.28, 0.1, 0.2)):
        cyl(r * 0.35, hh, (x, y, hh / 2), STEM, verts=8); ball(r, (x, y, hh), CAP, scale=(1, 1, 0.55))
        ball(r * 0.22, (x + r * 0.4, y - r * 0.3, hh + r * 0.35), "#f4ece0")

def mushroom_bed(length=2.4):   # a farm row: a dirt bed in a timber edge, red mushrooms growing in it
    box((length, 0.9, 0.26), (0, 0, 0.13), DARKWOOD); box((length - 0.16, 0.74, 0.06), (0, 0, 0.27), DIRT)
    for k in range(int(length / 0.4)):
        x = -length / 2 + 0.3 + k * 0.4; y = 0.18 if k % 2 else -0.16; hh = 0.22 + 0.06 * (k % 3)
        cyl(0.04, hh, (x, y, 0.3 + hh / 2), STEM, verts=8); ball(0.12, (x, y, 0.3 + hh), CAP if k % 3 else CAP_D, scale=(1, 1, 0.55))

def mushroom_crate():
    box((0.7, 0.5, 0.36), (0, 0, 0.18), PALEWOOD)
    for k in range(2): box((0.72, 0.52, 0.05), (0, 0, 0.08 + k * 0.2), WOOD)
    for (x, y) in ((-0.2, -0.08), (0.05, 0.1), (0.22, -0.1), (-0.05, -0.12)): ball(0.12, (x, y, 0.38), CAP, scale=(1, 1, 0.6))

def ladder(h=3.0):
    for s in (-1, 1): box((0.08, 0.08, h), (s * 0.24, 0, h / 2), WOOD)
    for k in range(int(h / 0.35)): box((0.5, 0.06, 0.06), (0, 0, 0.3 + k * 0.35), PALEWOOD, bevel=0)

def rope_coil():
    for k in range(3): cyl(0.26 - k * 0.02, 0.06, (0, 0, 0.03 + k * 0.06), ROPE, verts=14)
    cyl(0.14, 0.2, (0, 0, 0.1), DIRT_D, verts=10)   # the dark hole in the middle

def water_barrel():
    cyl(0.32, 0.8, (0, 0, 0.4), WOOD, verts=14)
    for z in (0.12, 0.68): cyl(0.33, 0.05, (0, 0, z), IRON, verts=14)
    cyl(0.29, 0.02, (0, 0, 0.8), "#4a7a9a", verts=14)

def burrow_hut(w=3.0, h=2.6, door="#6a4428", trim=WOOD):   # a dirt house dug into the cave: a round front with a door
    box((w, 2.4, h), (0, 0.9, h / 2), DIRT_D)
    cyl(w / 2, 0.3, (0, -0.35, h * 0.62), DIRT, rot=FACE, verts=20)            # the round face
    box((w, 0.3, h * 0.62), (0, -0.35, h * 0.31), DIRT)
    box((0.9, 0.08, 1.6), (0, -0.52, 0.8), door); cyl(0.45, 0.08, (0, -0.52, 1.6), door, rot=FACE, verts=14)   # round-topped door
    ball(0.05, (0.3, -0.58, 0.85), GOLD)
    cyl(0.32, 0.1, (-w * 0.3, -0.52, h * 0.66), LAMP, rot=FACE, emit=LAMP_E, strength=3.0, verts=12)            # round window
    cyl(0.36, 0.06, (-w * 0.3, -0.5, h * 0.66), trim, rot=FACE, verts=12)
    for s in (-1, 1): box((0.18, 0.2, h * 0.7), (s * (w / 2 - 0.1), -0.55, h * 0.35), trim)

def chief_hut(): burrow_hut(4.2, 3.4, door=RED, trim=DARKWOOD); box((0.06, 0.06, 1.6), (1.6, -0.9, 0.8), WOOD); box((0.6, 0.04, 0.5), (1.9, -0.9, 1.35), RED)   # bigger, red door and a flag

def boulder(s=1.0):
    box((1.2 * s, 1.0 * s, 0.8 * s), (0, 0, 0.4 * s), ROCK, rot=(0.1, 0.05, 0.3))
    box((0.7 * s, 0.6 * s, 0.6 * s), (0.4 * s, -0.2 * s, 0.6 * s), ROCK_D, rot=(0.3, 0.2, -0.2))
    box((0.5 * s, 0.5 * s, 0.4 * s), (-0.45 * s, 0.2 * s, 0.2 * s), ROCK, rot=(-0.2, 0.1, 0.6))

def rubble(n=9, spread=1.2):   # falling-rock debris (the quake; drilling up)
    for k in range(n):
        a = k * 2.399; r = spread * math.sqrt((k + 0.5) / n); s = 0.12 + 0.18 * ((k * 37) % 5) / 4
        box((s, s * 0.9, s * 0.8), (math.cos(a) * r, math.sin(a) * r, s * 0.4), ROCK if k % 2 else ROCK_D, rot=(k * 0.7, k * 1.1, k * 0.5))

def stalactite(h=1.4):   # hangs from the ceiling: z=0 is its root
    cone(0.3, 0.0, h, (0, 0, -h / 2), ROCK_D, rot=(R(180), 0, 0), verts=6)
    cone(0.16, 0.0, h * 0.6, (0.28, 0.1, -h * 0.3), ROCK, rot=(R(180), 0, 0), verts=6)

# ================================================= the buried metal face ================================================
def giant_face(w=6.0):   # the machine that falls through the ceiling. lidL/lidR slide up to open its eyes; "keyhole" takes the drill
    d, h = w * 0.7, w * 0.8
    box((w, d, h), (0, 0, h / 2), METAL)
    box((w * 1.04, d * 0.9, h * 0.12), (0, 0, h * 0.96), METAL_D)                         # brow plate
    for s in (-1, 1):
        cx = s * w * 0.24; ez = h * 0.6
        box((w * 0.3, 0.1, h * 0.2), (cx, -d / 2 - 0.02, ez), "#1a1c22")                   # eye socket
        box((w * 0.18, 0.08, h * 0.12), (cx, -d / 2 - 0.05, ez), EYE_E, emit=EYE_E, strength=8.0, name="eye")
        box((w * 0.31, 0.14, h * 0.21), (cx, -d / 2 - 0.1, ez), METAL_D, name="lidL" if s < 0 else "lidR")   # shut lid
        box((w * 0.34, 0.18, 0.1), (cx, -d / 2 - 0.08, ez + h * 0.13), METAL_D, rot=(0, s * R(8), 0))    # angry brow
    box((w * 0.14, 0.4, h * 0.16), (0, -d / 2 - 0.2, h * 0.42), METAL_D)                   # nose block
    box((w * 0.5, 0.12, h * 0.08), (0, -d / 2 - 0.02, h * 0.2), "#1a1c22")                 # mouth grille
    for k in range(7): box((0.06, 0.14, h * 0.07), (-w * 0.21 + k * w * 0.07, -d / 2 - 0.04, h * 0.2), METAL, bevel=0)
    cyl(0.16, 0.1, (0, -d / 2 - 0.04, h * 0.84), "#0c0d10", rot=FACE, verts=10, name="keyhole")   # the hole the drill fits
    cyl(0.26, 0.06, (0, -d / 2 - 0.02, h * 0.84), GOLD, rot=FACE, verts=10)
    for s in (-1, 1):
        for k in range(3): cyl(0.08, 0.06, (s * w * 0.44, -d / 2 - 0.02, h * (0.2 + k * 0.3)), METAL_D, rot=FACE, verts=8)   # rivets
        box((0.4, d * 0.6, h * 0.5), (s * (w / 2 + 0.2), 0, h * 0.5), METAL_D)               # side plates (ears)

# ================================================= the surface =========================================================
def grass_tuft():
    for k in range(5):
        a = k * 1.3; box((0.05, 0.02, 0.3 + 0.08 * (k % 3)), (math.cos(a) * 0.06, math.sin(a) * 0.06, 0.16), GRASS if k % 2 else GRASS_D,
                         rot=(math.sin(a) * 0.35, math.cos(a) * 0.35, a), bevel=0)

def flower_patch():
    for k, c in enumerate(("#f4d84a", "#f0f0f0", "#e87aa0", "#f4d84a", "#8ab0f0")):
        a = k * 2.4; x, y = math.cos(a) * 0.3 * (k % 3) / 2, math.sin(a) * 0.3 * (k % 3) / 2
        box((0.02, 0.02, 0.26), (x, y, 0.13), GRASS_D, bevel=0); box((0.1, 0.1, 0.04), (x, y, 0.28), c, rot=(0, 0, R(45)))
        box((0.04, 0.04, 0.05), (x, y, 0.3), GOLD, bevel=0)

def tree_round(h=4.5):
    box((0.4, 0.4, h * 0.55), (0, 0, h * 0.275), WOOD)
    ball(1.3, (0, 0, h * 0.7), GRASS, scale=(1, 1, 0.85), seg=10); ball(0.9, (0.6, 0.3, h * 0.88), GRASS_D, seg=10)
    ball(0.8, (-0.6, -0.2, h * 0.82), "#5aaa40", seg=10)

def drill_hole(r=1.4):   # where they broke through: a rim of earth and rock round a dark hole
    cyl(r, 0.06, (0, 0, 0.03), "#1a120c", verts=16)
    for k in range(12):
        a = k * math.pi / 6; box((0.5, 0.36, 0.3 + 0.1 * (k % 3)), (math.cos(a) * (r + 0.1), math.sin(a) * (r + 0.1), 0.16), DIRT if k % 2 else ROCK,
                                 rot=(0.2 * math.sin(k), 0.2 * math.cos(k), a))

# ================================================= the stone palace ====================================================
def throne():   # the king's: stone, purple cushions, gold trim. A tall back so he can sit small and tired in it
    box((1.6, 1.0, 0.5), (0, 0.1, 0.25), STONE_D)                                          # step
    box((1.2, 0.9, 0.5), (0, 0.15, 0.75), STONE)                                           # seat block
    box((1.0, 0.7, 0.14), (0, 0.1, 1.07), PURPLE)                                          # cushion
    box((1.3, 0.3, 2.4), (0, 0.55, 1.7), STONE)                                            # back
    box((0.9, 0.06, 1.6), (0, 0.39, 1.75), PURPLE)                                         # back cushion
    for s in (-1, 1):
        box((0.22, 0.9, 0.5), (s * 0.62, 0.15, 1.15), STONE_L)                             # arms
        ball(0.12, (s * 0.62, -0.25, 1.45), GOLD)
    box((1.34, 0.34, 0.12), (0, 0.55, 2.95), GOLD)
    for k in range(3): cone(0.1, 0.0, 0.34, (-0.4 + k * 0.4, 0.55, 3.18), GOLD, verts=4)  # crown points on the back

def stone_pillar(h=6.0):
    box((1.0, 1.0, 0.4), (0, 0, 0.2), STONE_D); cyl(0.4, h - 0.8, (0, 0, h / 2), STONE, verts=12)
    box((1.0, 1.0, 0.4), (0, 0, h - 0.2), STONE_D)
    for k in range(3): cyl(0.42, 0.06, (0, 0, 1.2 + k * (h - 2.2) / 2), STONE_L, verts=12)

def banner(h=3.0):   # hangs on a wall: z=0 is its rod. Purple with a gold crown over a gold diamond (the king's mark)
    cyl(0.04, 1.4, (0, -0.06, 0), GOLD, rot=SIDE, verts=8)
    box((1.1, 0.04, h), (0, -0.04, -h / 2), PURPLE, bevel=0)
    box((0.36, 0.03, 0.36), (0, -0.08, -h * 0.55), GOLD, rot=(0, R(45), 0), bevel=0)      # the diamond
    for k in range(3): cone(0.06, 0.0, 0.18, (-0.15 + k * 0.15, -0.08, -h * 0.32), GOLD, verts=4)   # the crown
    box((0.42, 0.04, 0.08), (0, -0.08, -h * 0.38), GOLD, bevel=0)
    for s in (-1, 1): cone(0.28, 0.0, 0.4, (s * 0.28, -0.04, -h - 0.15), PURPLE, rot=(R(180), 0, 0), verts=3)   # swallow-tail end

def standing_torch():   # stone bowl on a post, flames as cel cones (new design for this palace)
    box((0.5, 0.5, 0.2), (0, 0, 0.1), STONE_D); box((0.22, 0.22, 1.4), (0, 0, 0.8), STONE)
    cone(0.36, 0.22, 0.3, (0, 0, 1.65), STONE_D, rot=(R(180), 0, 0), verts=8)
    for k in range(4):
        a = k * math.pi / 2; cone(0.12, 0.0, 0.42, (math.cos(a) * 0.14, math.sin(a) * 0.14, 1.98), "#ffa030", emit="#ff8a20", strength=8.0, verts=4)
    cone(0.16, 0.0, 0.64, (0, 0, 2.1), "#ffd060", emit="#ffc040", strength=10.0, verts=4)

def carpet(length=10.0):
    box((2.0, length, 0.03), (0, 0, 0.015), RED, bevel=0)
    for s in (-1, 1): box((0.12, length, 0.035), (s * 0.9, 0, 0.018), GOLD, bevel=0)

def spear():   # a palace soldier's: upright, z=0 at the butt
    box((0.05, 0.05, 2.2), (0, 0, 1.1), DARKWOOD); cone(0.07, 0.0, 0.34, (0, 0, 2.37), STEEL, verts=4)
    box((0.22, 0.04, 0.04), (0, 0, 2.2), STEEL, bevel=0)

def shield():   # steel grey with the king's purple and gold; front -y
    box((0.7, 0.08, 0.9), (0, 0, 0.45), "#6a7280"); box((0.5, 0.1, 0.7), (0, -0.01, 0.45), PURPLE)
    cyl(0.1, 0.06, (0, -0.07, 0.48), GOLD, rot=FACE, verts=8)

def palace_doors(w=4.0, h=5.0):   # a stone arch with two heavy wooden doors (doorL/doorR swing)
    for s in (-1, 1): box((0.8, 1.0, h), (s * (w / 2 + 0.4), 0, h / 2), STONE)
    box((w + 1.6, 1.0, 0.9), (0, 0, h + 0.45), STONE_D)
    for s in (-1, 1):
        box((w / 2 - 0.05, 0.2, h - 0.1), (s * w / 4, 0, h / 2), DARKWOOD, name="doorL" if s < 0 else "doorR")
        for k in range(3): box((w / 2 - 0.1, 0.24, 0.12), (s * w / 4, 0, 0.8 + k * 1.6), IRON, bevel=0)
        ball(0.12, (s * 0.3, -0.14, h * 0.45), GOLD)

def place(name, loc, rz=0.0, s=1.0, rot=None, **kw):
    """build prop `name` and move it to loc, turned rz degrees about z (or by a full rot=(x, y, z) in degrees), scaled s.
    kw goes to the builder (e.g. place("mine_cart", ..., load=False)). Returns its objects; named parts keep their names.
    An R6 character is about 1.5 m: hand props were drawn for a 2 m man, so sets pass s=0.75 for tools."""
    import bpy
    from mathutils import Euler, Matrix
    before = set(bpy.data.objects); BUILD[name](**kw); new = [o for o in bpy.data.objects if o not in before]
    r = Euler([math.radians(a) for a in (rot or (0, 0, rz))]).to_matrix().to_4x4()
    M = Matrix.Translation(loc) @ r @ Matrix.Scale(s, 4)
    for o in new:
        if o.parent is None: o.matrix_world = M @ o.matrix_world
    return new

def _shift(fn, at):   # build fn's parts, then move them by `at` (for props made from other props)
    import bpy
    before = set(bpy.data.objects); fn()
    for o in set(bpy.data.objects) - before: o.location = (o.location[0] + at[0], o.location[1] + at[1], o.location[2] + at[2])

BUILD = {
    # underground village
    "pickaxe": pickaxe, "shovel": shovel, "mine_cart": mine_cart, "mine_cart_empty": lambda: mine_cart(False), "rails": rails,
    "dirt_basket": dirt_basket, "wheelbarrow": wheelbarrow, "support_frame": support_frame, "lantern": lantern, "lamp_post": lamp_post,
    "mushroom_giant": mushroom_giant, "mushroom_cluster": mushroom_cluster, "mushroom_bed": mushroom_bed, "mushroom_crate": mushroom_crate,
    "ladder": ladder, "rope_coil": rope_coil, "water_barrel": water_barrel, "burrow_hut": burrow_hut, "chief_hut": chief_hut,
    "boulder": boulder, "rubble": rubble, "stalactite": stalactite,
    # the buried metal face
    "giant_face": giant_face,
    # the surface
    "grass_tuft": grass_tuft, "flower_patch": flower_patch, "tree_round": tree_round, "drill_hole": drill_hole,
    # the stone palace
    "throne": throne, "stone_pillar": stone_pillar, "banner": banner, "standing_torch": standing_torch, "carpet": carpet,
    "spear": spear, "shield": shield, "palace_doors": palace_doors,
}
