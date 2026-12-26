"""Raffle: every set as a list of parts, in plan studs (x east, y north, z up; River Street's ground is z 0).
One source for two readers: blockout.py (plain-block test frames in Blender) and export_luau.py (the Studio build scripts).
Heights and places are the ones checked in layout.py. A part: shape, group, size, matrix, colour, material, text."""
import math
import numpy as np

GUTTER, RIDGE, SQUARE_Z, HOUSE_Z = 14.0, 21.0, 16.0, 28.0
GATE, HOUSE, BALC = (-70, 40), (0, 60), (0, 44, 39)
KIT = (200.0, 0.0)                 # the kitchen stands on its own, east of town: room x 190-210, y -8..8, floor 0
DEPTH = 9.0                        # half depth of a River Street house


def T(x, y, z): m = np.eye(4); m[:3, 3] = (x, y, z); return m
def R(ax, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); m = np.eye(4); i, j = {"X": (1, 2), "Y": (2, 0), "Z": (0, 1)}[ax]
    m[i, i] = m[j, j] = c; m[j, i] = s; m[i, j] = -s; return m


def smooth(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)


def ground(x, y):
    """Height of the land. Street flat at 0, the hill rises north to the road and the big house, the square is a shelf at 16."""
    if y <= 22 and x <= 26:
        h = 0.0
        if y < -15: h = -7.0 * smooth((-15 - y) / 4)
        return h
    if x > 26 and y < 22: return -7.0 * smooth((x - 26) / 6)
    target = 14 + 14 * min(1, max(0, (x + 70) / 70))
    h = target * smooth((y - 22) / 18)
    if x > 26: h *= 1 - 0.75 * smooth((x - 26) / 26)
    dx = max(-98 - x, 0, x + 34); dy = max(60 - y, 0, y - 114); d = math.hypot(dx, dy)      # the square's shelf
    k = smooth(1 - d / 9); h = h * (1 - k) + SQUARE_Z * k
    d = math.hypot(max(abs(x) - 12, 0), max(abs(y - 60) - 11, 0)); k = smooth(1 - d / 7)     # the big house stands level
    return h * (1 - k) + HOUSE_Z * k


STONE, SLATE, IRON, CREAM = (138, 136, 132), (62, 68, 80), (44, 46, 52), (228, 220, 200)
PAINT = [(176, 172, 164), (150, 158, 160), (186, 178, 160), (140, 146, 142), (168, 164, 170), (158, 150, 140), (190, 184, 172)]
GRASS, WET, TIDE, WOOD, WOODD, PANE, WARM = (82, 142, 62), (112, 114, 118), (62, 78, 58), (138, 114, 90), (86, 68, 54), (52, 66, 86), (255, 206, 128)


class Set:
    def __init__(s): s.parts = []; s.g = "?"
    def add(s, shape, size, M, col, mat="SmoothPlastic", name="Part", tr=0.0, text=None): s.parts.append(dict(shape=shape, group=s.g, size=tuple(size), M=M, col=col, mat=mat, name=name, tr=tr, text=text))
    def box(s, size, M, col, mat="SmoothPlastic", name="Part", **k): s.add("box", size, M, col, mat, name, **k)
    def cyl(s, d, h, M, col, mat="SmoothPlastic", name="Part", **k): s.add("cyl", (d, d, h), M, col, mat, name, **k)
    def wedge(s, size, M, col, mat="SmoothPlastic", name="Part", **k): s.add("wedge", size, M, col, mat, name, **k)     # full height at +y, nothing at -y
    def ball(s, d, M, col, mat="SmoothPlastic", name="Part", **k): s.add("ball", (d, d, d), M, col, mat, name, **k)
    def sign(s, text, w, h, M, col, ink, name, mat="SmoothPlastic"): s.box((w, 0.12, h), M, col, mat, name, text=(text, ink))   # read from its -y side

    def beam(s, a, b, t, col, mat, name="Beam"):
        a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); f = d / L; r = np.cross(f, (0, 0, 1)); r = r / np.linalg.norm(r) if np.linalg.norm(r) > 1e-3 else np.array((1, 0, 0.0)); u = np.cross(r, f)
        M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = r, f, u, (a + b) / 2; s.box((t, L, t), M, col, mat, name)

    def window(s, M, w=2.2, h=2.8, lit=False, name="Win"):                          # M: middle of the pane on the wall, out = -y
        s.box((w, 0.12, h), M @ T(0, -0.06, 0), WARM if lit else PANE, "Neon" if lit else "Glass", name + "Pane")
        for x in (-1, 1): s.box((0.24, 0.3, h + 0.3), M @ T(x * (w / 2 + 0.06), -0.1, 0), CREAM, "Wood", name + "Frame")
        for z in (-1, 1): s.box((w + 0.36, 0.3, 0.24), M @ T(0, -0.1, z * (h / 2 + 0.06)), CREAM, "Wood", name + "Frame")
        s.box((0.14, 0.2, h), M @ T(0, -0.12, 0), CREAM, "Wood", name + "Bar"); s.box((w, 0.2, 0.14), M @ T(0, -0.12, 0.2), CREAM, "Wood", name + "Bar")
        s.box((w + 0.8, 0.6, 0.22), M @ T(0, -0.3, -h / 2 - 0.28), STONE, "Slate", name + "Sill")

    def door(s, M, w=2.8, h=5.4, col=(64, 84, 92), steps=2):                        # M: foot of the door on the wall, out = -y
        s.box((w, 0.24, h), M @ T(0, -0.1, h / 2), col, "Wood", "Door"); s.box((w + 0.8, 0.4, 0.4), M @ T(0, -0.14, h + 0.2), CREAM, "Wood", "DoorHead")
        for x in (-1, 1): s.box((0.4, 0.4, h), M @ T(x * (w / 2 + 0.2), -0.14, h / 2), CREAM, "Wood", "DoorPost")
        for z in (0.3, 0.7): s.box((w - 0.9, 0.1, h * 0.28), M @ T(0, -0.24, h * z), tuple(int(c * 0.82) for c in col), "Wood", "DoorPanel")
        s.ball(0.26, M @ T(w / 2 - 0.4, -0.34, h * 0.47), (196, 156, 72), "Metal", "Knob")
        for i in range(steps): s.box((w + 1.4, 0.9 * (steps - i), 0.32), M @ T(0, -0.45 * (steps - i), 0.16 + 0.32 * i - 0.32 * steps), STONE, "Slate", "Step")


def house(s, x, w, i, ours=False):
    """One River Street house: front to the north (street), back to the river, ridge along the row."""
    g = GUTTER + (0 if ours else [0.5, -0.3, 0.8, 0.0, -0.5, 0.4][i % 6]); r = RIDGE + (0 if ours else [1.0, -0.4, 1.6, 0.3, -0.8, 0.8][i % 6]); col = PAINT[i % 7]; D = DEPTH
    B = T(x, 0, 0) @ (R("Y", 0.8) if ours else np.eye(4))                             # ours leans a touch: crooked
    s.box((w, 2 * D, g), B @ T(0, 0, g / 2), col, "SmoothPlastic", "Wall")
    s.box((w + 0.12, 2 * D + 0.12, 2.1), B @ T(0, 0, 1.05), TIDE, "SmoothPlastic", "TideLine"); s.box((w + 0.2, 2 * D + 0.2, 0.16), B @ T(0, 0, 2.12), (84, 98, 74), "SmoothPlastic", "TideEdge")
    s.box((w + 0.16, 2 * D + 0.16, 0.3), B @ T(0, 0, 7.4), tuple(int(c * 0.86) for c in col), "SmoothPlastic", "Band")
    for e in (-1, 1):                                                                  # the roof: two slopes and the gable ends
        a = math.degrees(math.atan2(r - g, D)); L = math.hypot(r - g, D) + 0.9; Rm = R("X", -a * e)
        s.box((w + 0.9, L, 0.36), B @ T(0, 0, r) @ Rm @ T(0, e * L / 2, 0.0), SLATE, "Slate", "Roof")
        for q in range(1, 9): s.box((w + 0.94, 0.12, 0.1), B @ T(0, 0, r) @ Rm @ T(0, e * q * L / 9, 0.2), tuple(int(c * 0.78) for c in SLATE), "Slate", "Course")
        s.wedge((w, D, r - g), B @ T(0, e * D / 2, (r + g) / 2) @ R("Z", 180 if e > 0 else 0), col, "SmoothPlastic", "Gable")
        s.box((w + 0.6, 0.4, 0.4), B @ T(0, e * (D + 0.25), g - 0.1), (70, 74, 80), "Metal", "Gutter")
    s.box((w + 1.0, 0.5, 0.34), B @ T(0, 0, r + 0.12), (92, 74, 66), "Slate", "RidgeTiles")
    for c in ((-1, 1) if ours else ([1], [-1], [1, -1])[i % 3]):
        M = B @ T(c * (w / 2 - 0.9), -0.6 if ours else 0, r); s.box((1.5, 1.7, 5.2), M @ T(0, 0, 0.9), (122, 92, 80), "Brick", "Chimney"); s.box((1.8, 2.0, 0.4), M @ T(0, 0, 3.5), STONE, "Slate", "ChimneyCap")
        for y in (-0.42, 0.42): s.cyl(0.62, 1.1, M @ T(0, y, 4.1), (150, 88, 66), "Slate", "Pot")
    F, K = B @ T(0, D, 0) @ R("Z", 180), B @ T(0, -D, 0)                                # front wall, back wall: -y is outward
    dx = -w / 4 if i % 2 else w / 4
    s.door(F @ T(dx, 0, 0.64), col=[(64, 84, 92), (104, 58, 54), (70, 92, 70), (88, 74, 98)][i % 4]); s.window(F @ T(-dx, 0, 4.2)); s.window(F @ T(-w / 4, 0, 10.4)); s.window(F @ T(w / 4, 0, 10.4), lit=(i % 3 == 0 and not ours))
    for q in (-w / 4, w / 4): s.window(K @ T(q, 0, 4.4)); s.window(K @ T(q, 0, 10.4))
    return B


def river_street(s):
    s.g = "street"
    for i in range(6): house(s, -96 + 16 * i, 13, i)
    B = house(s, 0, 12, 6, ours=True)
    s.sign("RIVER STREET", 4.6, 1.0, B @ T(6.1, -3.5, GUTTER + 0.95) @ R("Z", 90), (38, 74, 58), (244, 242, 234), "StreetPlate"); s.box((4.9, 0.1, 1.3), B @ T(6.02, -3.5, GUTTER + 0.95) @ R("Z", 90), (244, 242, 234), "SmoothPlastic", "PlateEdge")
    s.window(B @ T(6, -4.5, 9.8) @ R("Z", 90)); s.window(B @ T(6, 4, 4.4) @ R("Z", 90))
    M = B @ T(0, 0, RIDGE) @ R("X", -math.degrees(math.atan2(7, 9))) @ T(0, 3.1, 0.2)   # skylight on the street slope
    s.box((2.9, 2.9, 0.34), M, CREAM, "Wood", "SkylightFrame"); s.box((2.3, 2.3, 0.4), M, (24, 28, 36), "SmoothPlastic", "SkylightHole"); s.box((2.5, 2.5, 0.12), M @ T(0, -1.25, 0.2) @ R("X", 62) @ T(0, 1.25, 0), (120, 150, 170), "Glass", "SkylightLid", tr=0.4)
    # the lane: wet setts, kerbs, low front walls with gaps, lamps, washing
    s.box((130, 11, 0.3), T(-38, 17, 0.0), WET, "Cobblestone", "Lane"); s.box((130, 0.5, 0.45), T(-38, 11.6, 0.1), STONE, "Slate", "Kerb"); s.box((130, 0.5, 0.45), T(-38, 22.4, 0.1), STONE, "Slate", "Kerb")
    for x in range(-102, 6, 16):
        for a, w in ((x - 0.6, 5.5), (x + 9.4, 5.5)): s.box((w, 0.6, 1.7), T(a, 11.0, 0.85), STONE, "Slate", "FrontWall"); s.box((w + 0.2, 0.8, 0.2), T(a, 11.0, 1.8), (160, 158, 152), "Slate", "Coping")
    for x in (-86, -54, -22, 12):
        s.cyl(0.9, 0.8, T(x, 22.9, 0.5), IRON, "Metal", "LampFoot"); s.cyl(0.3, 9, T(x, 22.9, 5), IRON, "Metal", "LampPost"); s.box((1.1, 1.1, 1.5), T(x, 22.9, 10.2), (236, 226, 196), "Glass", "LampGlass"); s.box((1.5, 1.5, 0.3), T(x, 22.9, 11.1), IRON, "Metal", "LampCap")
    # behind our house: the back fence with the river just under the bank, the side passage
    for i in range(48):
        x = -58 + i * 1.6; h = (3.3 if x < -16 else 1.9) + 0.2 * (i % 3 == 0); s.box((1.4, 0.16, h), T(x, -14, h / 2) @ R("Y", (i * 37 % 5) - 2), (118, 110, 98) if i % 4 else (100, 94, 84), "Wood", "FencePale")
    for z, x0, x1 in ((0.9, -58.8, 18), (2.5, -58.8, -16), (1.5, -16, 18)): s.box((x1 - x0, 0.22, 0.24), T((x0 + x1) / 2, -13.85, z), WOODD, "Wood", "FenceRail")
    for y in range(-13, 10, 2): s.box((0.16, 1.8, 1.9), T(14.6, y, 0.95), (118, 110, 98), "Wood", "SideFence")
    s.box((8.6, 24, 0.24), T(10.2, -2, 0.02), (128, 126, 120), "Slate", "SidePath"); s.box((3.6, 1.6, 0.7), T(4.0, -10.0, 0.35), STONE, "Slate", "SideStep"); s.box((70, 4.6, 0.2), T(-28, -11.6, 0.02), (108, 116, 92), "LeafyGrass", "BackYards")
    s.box((0.4, 0.4, 3.9), T(9.6, -13.6, 1.95), WOODD, "Wood", "SideGatePost"); s.cyl(0.14, 3.0, T(7.0, 12.2, 1.4), (92, 82, 66), "Wood", "RoseStem")
    for x in (-40, -24):
        for y in (-10.4,): s.cyl(0.24, 6, T(x, y, 3), WOODD, "Wood", "LinePost")
    s.box((16, 0.05, 0.05), T(-32, -10.4, 5.8), CREAM, "Fabric", "Line")
    for i, c in enumerate(((196, 200, 204), (152, 170, 180), (206, 196, 176), (170, 160, 168))): s.box((2.4, 0.1, 2.9), T(-37 + i * 3.4, -10.4, 4.3), c, "Fabric", "Washing")


def hill(s):
    s.g = "hill"
    a, b = np.array((-70, 40, 14.0)), np.array((-9.5, 57.3, 28.0)); n = 16
    for i in range(n):                                                                  # the road, in flags that climb with the land
        p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; s.beam(p + (0, 0, 0.0), q + (0, 0, 0.0), 0.1, WET, "Slate", "RoadCore")
        f = (q - p) / np.linalg.norm(q - p); r = np.cross(f, (0, 0, 1)); r /= np.linalg.norm(r); u = np.cross(r, f); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = r, f, u, (p + q) / 2
        s.box((8, np.linalg.norm(q - p) + 0.2, 0.4), M @ T(0, 0, 0.1), (150, 146, 138) if i % 2 else (142, 138, 130), "Cobblestone", "Road")
        for e in (-1, 1): s.box((0.6, 3.0, 0.9), M @ T(e * 4.5, 0, 0.3), STONE, "Slate", "RoadStone")
    L = T(-70, 40, 14) @ R("Z", gate_yaw())                                             # walls either side of the gate (the gate itself is the Blender prop)
    for e in (-1, 1):
        for i in range(4): s.box((5.0, 1.2, 4.6), L @ T(e * (7.9 + i * 5.0), 0, 1.7 - 0.2 * i), STONE, "Slate", "HillWall"); s.box((5.2, 1.6, 0.35), L @ T(e * (7.9 + i * 5.0), 0, 4.15 - 0.2 * i), (160, 158, 152), "Slate", "HillCoping")
    # the big house: door 8.6 high (1.6 times a person and a hat), front to the west where the road ends, balcony to the south
    c = (236, 214, 150); H = T(0, 60, 28)
    s.box((18, 16, 15), H @ T(0, 0, 7.5), c, "SmoothPlastic", "BigWall"); s.box((18.6, 16.6, 1.2), H @ T(0, 0, 0.6), STONE, "Slate", "Plinth"); s.box((18.8, 16.8, 0.6), H @ T(0, 0, 10.6), CREAM, "SmoothPlastic", "Cornice"); s.box((19.6, 17.6, 0.8), H @ T(0, 0, 15.2), CREAM, "SmoothPlastic", "Eaves")
    for e in (-1, 1): s.wedge((19.4, 8.7, 5.0), H @ T(0, e * 4.35, 18.0) @ R("Z", 180 if e > 0 else 0), (150, 74, 58), "Slate", "BigRoof")
    for x, y in ((-6, -2.5), (6, -2.5), (5, 3.5)): s.box((1.8, 1.8, 6), H @ T(x, y, 19.6), (150, 100, 84), "Brick", "BigChimney"); s.box((2.2, 2.2, 0.5), H @ T(x, y, 22.8), CREAM, "Slate", "BigChimneyCap")
    W = H @ T(-9, 0, 0) @ R("Z", -90); s.door(W @ T(1.4, 0, 1.2), 5.0, 8.6, (92, 40, 44), steps=3)
    for x in (-5.2, 6.6): s.window(W @ T(x, 0, 4.8), 2.4, 4.2, lit=True)
    for x in (-5.2, 0.6, 6.0): s.window(W @ T(x, 0, 13.0), 2.2, 2.8, lit=True)
    S = H @ T(0, -8, 0)
    for x in (-6, 6): s.window(S @ T(x, 0, 5), 2.6, 4.4, lit=True); s.window(S @ T(x, 0, 13.2), 2.2, 2.6, lit=True)
    s.box((4.0, 0.2, 6.6), S @ T(0, 0.0, 14.3 - 0.0 - 0.0), WARM, "Neon", "BalcDoor"); s.box((11, 8.4, 0.8), T(0, 48, 38.6), CREAM, "SmoothPlastic", "BalcFloor")
    for x in (-4.6, 4.6): s.cyl(0.9, 11, T(x, 44.8, 33), CREAM, "SmoothPlastic", "BalcColumn")
    for i in range(12): s.cyl(0.26, 2.2, T(-5.2 + i * 0.945, 44.1, 40.1), CREAM, "SmoothPlastic", "Baluster")
    s.box((11, 0.5, 0.36), T(0, 44.1, 41.3), CREAM, "SmoothPlastic", "BalcRail")
    for e in (-1, 1):
        for i in range(4): s.cyl(0.26, 2.2, T(e * 5.3, 45 + i * 2, 40.1), CREAM, "SmoothPlastic", "Baluster")
        s.box((0.5, 8.2, 0.36), T(e * 5.3, 48.1, 41.3), CREAM, "SmoothPlastic", "BalcRail")
    s.cyl(1.1, 0.8, T(-3.6, 44.2, 41.9), (164, 96, 76), "Slate", "FlowerPot")
    for i in range(6): s.ball(0.5, T(-3.6 + 0.42 * math.cos(i), 44.2 + 0.42 * math.sin(i), 42.5 + 0.12 * (i % 2)), (222, 206, 236) if i % 2 else (250, 246, 236), "SmoothPlastic", "Flower")
    for x in (-24, -14): s.cyl(0.26, 6, T(x, 44, ground(x, 44) + 3), WOODD, "Wood", "LawnPost")
    for i, c2 in enumerate(((250, 246, 236), (244, 224, 120), (250, 246, 236))): s.box((2.4, 0.1, 3.0), T(-22 + i * 3, 44, ground(-19, 44) + 4.4), c2, "Fabric", "LawnWashing")
    for x, y, k in ((18, 66, 1.2), (24, 58, 1.0), (16, 78, 1.4), (-14, 76, 1.2), (4, 82, 1.5), (-6, 86, 1.2), (28, 72, 1.1), (-26, 72, 1.0), (22, 48, .8), (12, 90, 1.3), (-20, 88, 1.3)): tree(s, x, y, k)


def gate_yaw(): return math.degrees(math.atan2(17.3, 60.5)) - 90            # the gate's -y side looks back down at the town


def tree(s, x, y, k):
    z = ground(x, y); s.cyl(1.1 * k, 7 * k, T(x, y, z + 3 * k), (92, 72, 56), "Wood", "Trunk")
    for i, (d, h) in enumerate(((8, 6), (6.4, 9), (4.4, 12), (2.4, 14.4))): s.ball(d * k, T(x + 0.3 * i, y, z + h * k), (52 + 5 * i, 92 + 6 * i, 58), "Grass", "Leaves")


def town_front(s, x, y, w, h, yaw, col, name, sign=None, roof=5):
    """A building round the square: its front is the -y side, turned by yaw."""
    B = T(x, y, SQUARE_Z) @ R("Z", yaw); s.box((w, 10, h), B @ T(0, 5, h / 2), col, "SmoothPlastic", name)
    s.box((w + 0.2, 10.2, 1.4), B @ T(0, 5, 0.7), STONE, "Slate", "Plinth"); s.box((w + 0.8, 0.8, 0.5), B @ T(0, -0.1, h - 0.2), CREAM, "SmoothPlastic", "Cornice")
    for e in (-1, 1): s.wedge((w + 0.6, 5.4, roof), B @ T(0, 5 + e * 2.7, h + roof / 2) @ R("Z", 180 if e > 0 else 0), SLATE, "Slate", "Roof")
    s.door(B @ T(-w / 4, 0, 0.6), 3.0, 6.0); n = max(2, int(w // 5))
    for i in range(n): s.window(B @ T(-w / 2 + (i + 0.5) * w / n, 0, 11), lit=i % 3 == 1)
    s.window(B @ T(w / 5, 0, 4.4), 4.6, 4.0, lit=True)
    if sign: s.sign(sign, w * 0.7, 1.7, B @ T(0, -0.3, 8.2), (38, 74, 58), (244, 236, 210), "ShopSign")
    for q in range(4): s.ball(1.5, B @ T(-w / 4 - 1.1 + q * 0.75, -1.0, 0.45), (166, 150, 118), "Fabric", "Sandbag")
    for q in range(3): s.ball(1.5, B @ T(-w / 4 - 0.7 + q * 0.75, -1.0, 1.15), (156, 140, 110), "Fabric", "Sandbag")


STAGE = T(-50, 82.2, SQUARE_Z) @ R("Z", 246)                                    # its -y side faces the crowd and the boy


def square(s):
    s.g = "square"
    s.box((62, 50, 0.4), T(-65, 87, SQUARE_Z - 0.1), WET, "Cobblestone", "Paving")
    for i in range(8): s.box((62, 0.16, 0.06), T(-65, 65 + i * 6.2, SQUARE_Z + 0.12), (92, 94, 98), "Slate", "PavingLine")
    for i in range(10): s.box((0.16, 50, 0.06), T(-93 + i * 6.2, 87, SQUARE_Z + 0.12), (92, 94, 98), "Slate", "PavingLine")
    town_front(s, -80, 112, 20, 15, 0, (172, 166, 156), "Hall", "TOWN HALL", 6); town_front(s, -60, 112, 14, 13, 0, (150, 158, 160), "Bakery", "BAKERY"); town_front(s, -44, 112, 13, 14, 0, (178, 170, 158), "Boots", "RAIN BOOTS")
    town_front(s, -96, 100, 14, 13.5, 90, (160, 152, 144), "Rope", "ROPE & SAND"); town_front(s, -96, 84, 14, 14.5, 90, (146, 154, 150), "Tea", "TEA ROOM"); town_front(s, -96, 68, 13, 13, 90, (176, 172, 164), "Post", "POST OFFICE")
    s.g = "stage"; Sg = STAGE
    s.box((16, 8, 2.6), Sg @ T(0, 2, 1.3), WOODD, "Wood", "StageSkirt"); s.box((16.6, 8.6, 0.3), Sg @ T(0, 2, 2.7), WOOD, "Wood", "StageTop")
    for i in range(8): s.box((0.08, 0.1, 2.4), Sg @ T(-7 + 2 * i, -2.03, 1.3), (60, 48, 40), "Wood", "SkirtLine")
    for x in (-7.6, 7.6):
        for y in (-1.6, 5.6): s.cyl(0.4, 8.0, Sg @ T(x, y, 6.6), CREAM, "Wood", "StagePole")
    for q in range(8): s.box((2.12, 9.4, 0.2), Sg @ T(-7.4 + q * 2.12, 2, 10.5) @ R("X", 3), (150, 156, 164) if q % 2 else (206, 206, 200), "Fabric", "StageRoof")
    s.sign("TOWN RAFFLE", 8.8, 1.7, Sg @ T(0, -2.7, 9.5), (38, 74, 58), (250, 244, 222), "Banner"); s.box((16.6, 0.1, 7.4), Sg @ T(0, 5.9, 6.4), (92, 98, 110), "Fabric", "StageBack")
    for i in range(3): s.box((3.0, 1.0, 0.85 * (3 - i)), Sg @ T(-6, -2.8 - i, 0.42 * (3 - i)), WOOD, "Wood", "StageStep")
    for q in range(3): s.ball(1.6, Sg @ T(-3.4 + q * 0.9, -3.0, 0.5), (166, 150, 118), "Fabric", "StageSandbag")
    s.g = "bunting"                                                                      # strings of small flags across the square, one low across s12's view
    for a, b, sag in (((-92, 78, 27), (-56, 88, 26.5), 2.4), ((-90, 98, 27), (-52, 76, 26.5), 2.6), ((-57, 76, 26), (-36, 66, 25), 1.6), ((-50.5, 64.6, 18.4), (-36.5, 67.8, 18.4), 0.5)):
        a, b = np.array(a, float), np.array(b, float); n = int(np.linalg.norm(b - a) / 1.5); yaw = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        for i in range(n):
            u = (i + 0.5) / n; p = a + (b - a) * u; p[2] -= sag * 4 * u * (1 - u); c = ((176, 60, 64), (232, 226, 206), (70, 104, 128))[i % 3]
            s.wedge((0.08, 0.5, 1.0), T(*p) @ R("Z", yaw + 90) @ T(0, -0.25, -0.5) @ R("X", 180), c, "Fabric", "Flag"); s.wedge((0.08, 0.5, 1.0), T(*p) @ R("Z", yaw - 90) @ T(0, -0.25, -0.5) @ R("X", 180), c, "Fabric", "Flag")
    s.g = "square"
    for x, y in ((-88, 72), (-88, 100), (-40, 94)): s.cyl(0.9, 0.8, T(x, y, 16.4), IRON, "Metal", "LampFoot"); s.cyl(0.3, 9, T(x, y, 21), IRON, "Metal", "LampPost"); s.box((1.1, 1.1, 1.5), T(x, y, 26.2), (236, 226, 196), "Glass", "LampGlass"); s.box((1.5, 1.5, 0.3), T(x, y, 27.1), IRON, "Metal", "LampCap")


def kitchen(s):
    """Room 20 x 16 x 10. Back wall (south, y -8) has the window and the door side by side; hall doorway opposite. The river is outside."""
    s.g = "kitchen"; kx, ky = KIT; K = T(kx, ky, 0); W = (168, 178, 170); Wd = (112, 126, 122)
    for i in range(10):
        for j in range(8): s.box((1.96, 1.96, 0.3), K @ T(-9 + 2 * i, -7 + 2 * j, -0.15), (198, 192, 178) if (i + j) % 2 else (96, 110, 112), "SmoothPlastic", "Tile")
    s.box((20, 16, 0.3), K @ T(0, 0, -0.35), (80, 80, 80), "Slate", "Grout"); s.box((20.6, 16.6, 0.4), K @ T(0, 0, 10.2), (206, 200, 186), "SmoothPlastic", "Ceiling")
    for y in (-5, 0, 5): s.box((20, 0.7, 0.6), K @ T(0, y, 9.8), WOODD, "Wood", "CeilingBeam")
    # south wall: window x -3.7..-0.5 (sill 1.4, 5.6 tall), door x 0.55..3.35 (6.8 tall): side by side, so one upright picture holds both
    for x, w, z, h in ((-6.95, 6.5, 5, 10), (-2.1, 3.2, 0.7, 1.4), (-2.1, 3.2, 8.5, 3.0), (0.025, 1.05, 5, 10), (1.95, 2.8, 8.4, 3.2), (6.675, 6.65, 5, 10)): s.box((w, 0.5, h), K @ T(x, -8.25, z), W, "SmoothPlastic", "WallS")
    s.box((3.2, 0.08, 5.6), K @ T(-2.1, -8.3, 4.2), (120, 150, 170), "Glass", "KWinGlass", tr=0.8)
    for x in (-3.7, -2.1, -0.5): s.box((0.3, 0.6, 5.9), K @ T(x, -8.15, 4.2), CREAM, "Wood", "KWinFrame")
    for z in (1.4, 4.6, 7.0): s.box((3.5, 0.6, 0.3), K @ T(-2.1, -8.15, z), CREAM, "Wood", "KWinFrame")
    s.box((3.9, 1.0, 0.26), K @ T(-2.1, -7.8, 1.25), CREAM, "Wood", "KSill")
    s.box((2.7, 0.26, 6.6), K @ T(1.95, -8.2, 3.45), (64, 84, 92), "Wood", "BackDoor"); s.ball(0.28, K @ T(2.95, -7.95, 3.2), (196, 156, 72), "Metal", "BackKnob")
    for z, h in ((4.9, 1.6), (2.0, 1.9)): s.box((1.9, 0.1, h), K @ T(1.95, -8.02, z), (54, 72, 80), "Wood", "BackPanel")
    for x in (0.5, 3.4): s.box((0.32, 0.6, 7.0), K @ T(x, -8.1, 3.5), CREAM, "Wood", "BackPost")
    s.box((3.4, 0.6, 0.4), K @ T(1.95, -8.1, 7.0), CREAM, "Wood", "BackHead")
    # north wall with the hall doorway x 1.8..5.0 and the foot of the stairs through it
    for x, w, z, h in ((-4.2, 12.0, 5, 10), (7.6, 5.2, 5, 10), (3.4, 3.2, 8.7, 2.6)): s.box((w, 0.5, h), K @ T(x, 8.25, z), W, "SmoothPlastic", "WallN")
    for x in (1.65, 5.15): s.box((0.36, 0.7, 7.5), K @ T(x, 8.1, 3.75), CREAM, "Wood", "HallPost")
    s.box((3.9, 0.7, 0.4), K @ T(3.4, 8.1, 7.55), CREAM, "Wood", "HallHead"); s.box((8, 8, 0.3), K @ T(3.4, 12.4, -0.15), WOOD, "Wood", "HallFloor"); s.box((8, 0.4, 10), K @ T(3.4, 16.4, 5), Wd, "SmoothPlastic", "HallWall"); s.box((0.4, 8, 10), K @ T(-0.7, 12.4, 5), Wd, "SmoothPlastic", "HallWall"); s.box((0.4, 8, 10), K @ T(7.5, 12.4, 5), Wd, "SmoothPlastic", "HallWall"); s.box((8, 8, 0.3), K @ T(3.4, 12.4, 10.1), W, "SmoothPlastic", "HallCeiling")
    for i in range(6): s.box((3.0, 1.1, 0.8 * (i + 1)), K @ T(5.6, 11.0 + i * 1.0, 0.4 * (i + 1)), WOODD, "Wood", "Stair")
    for x in (-10.25, 10.25): s.box((0.5, 17, 10), K @ T(x, 0, 5), W, "SmoothPlastic", "WallE")
    for x in (-9.98, 9.98): s.box((0.16, 16, 0.2), K @ T(x, 0, 3.4), CREAM, "Wood", "Dado")
    # dressing: dresser, sink, shelves, calendar, clock, coats
    s.box((1.8, 6.0, 3.2), K @ T(-9.0, 0.5, 1.6), (108, 142, 132), "Wood", "Counter"); s.box((2.0, 6.3, 0.26), K @ T(-8.95, 0.5, 3.3), WOOD, "Wood", "CounterTop"); s.box((1.0, 6.0, 0.2), K @ T(-9.4, 0.5, 6.0), WOOD, "Wood", "Shelf")
    for i in range(5): s.cyl(0.7, 0.8, K @ T(-9.4, -1.8 + i * 1.15, 6.5), ((206, 196, 176), (108, 132, 150), (176, 96, 92))[i % 3], "SmoothPlastic", "Jar")
    for i in range(3): s.box((0.08, 1.5, 2.2), K @ T(-8.06, -1.4 + i * 1.9, 1.6), (92, 124, 116), "Wood", "CounterDoor")
    s.box((1.6, 3.4, 6.8), K @ T(9.1, -3.5, 3.4), (200, 204, 200), "SmoothPlastic", "Fridge"); s.box((0.1, 0.16, 1.6), K @ T(8.22, -2.2, 4.2), (150, 156, 160), "Metal", "FridgeHandle"); s.box((0.1, 1.6, 2.1), K @ T(9.95, 3.2, 6.0), (236, 230, 212), "SmoothPlastic", "Calendar"); s.box((0.12, 1.6, 0.7), K @ T(9.93, 3.2, 6.8), (120, 60, 64), "SmoothPlastic", "CalendarTop")
    s.box((3.4, 0.1, 0.24), K @ T(-6.4, 7.95, 6.2), WOODD, "Wood", "CoatRail"); s.box((1.3, 0.5, 3.0), K @ T(-7.0, 7.7, 4.6), (110, 116, 126), "Fabric", "Coat"); s.cyl(1.5, 0.16, K @ T(7.8, 7.95, 7.4) @ R("X", 90), CREAM, "SmoothPlastic", "Clock")
    s.g = "table"; t = K @ T(-1.2, 1.6, 0)                                              # its own group: a shot may shift it (shots.py, table=)
    s.box((5.4, 3.2, 0.3), t @ T(0, 0, 2.95), WOOD, "Wood", "Table"); s.box((5.0, 2.8, 0.4), t @ T(0, 0, 2.62), (108, 142, 132), "Wood", "TableApron")
    for x in (-2.3, 2.3):
        for y in (-1.2, 1.2): s.box((0.34, 0.34, 2.6), t @ T(x, y, 1.3), (108, 142, 132), "Wood", "TableLeg")
    s.cyl(0.8, 0.2, t @ T(-1.7, -0.6, 3.2), (196, 156, 72), "Metal", "LampBase"); s.cyl(0.2, 1.1, t @ T(-1.7, -0.6, 3.8), (196, 156, 72), "Metal", "LampStem"); s.cyl(1.5, 1.1, t @ T(-1.7, -0.6, 4.8), WARM, "Neon", "LampShade")
    s.g = "kitchenout"                                                                   # what the window shows: yard, fence, river
    s.box((40, 5, 0.3), K @ T(0, -11, -0.6), (84, 96, 70), "LeafyGrass", "KYard"); s.box((90, 40, 0.4), K @ T(0, -36, -0.9), (58, 74, 84), "Glass", "KRiver")
    for i in range(24): s.box((1.4, 0.16, 3.3), K @ T(-18 + i * 1.6, -14, 1.0), (118, 110, 98), "Wood", "KFence")


def older_streets(s):
    """Two rows of bare, leaning chimney stacks in the river: the streets that went before. Only in the flood shots."""
    s.g = "older"
    for r in range(2):
        for i in range(7):
            x, y = -70 + i * 11 + r * 5, -34 - r * 15; M = T(x, y, 9) @ R("Y", (i * 53 % 17) - 8) @ R("X", (i * 31 % 13) - 6); h = 14 + (i * 7 % 4) - r
            s.box((1.7, 1.9, h), M @ T(0, 0, 2), (104, 84, 76), "Brick", "OldStack"); s.box((2.0, 2.2, 0.4), M @ T(0, 0, 2 + h / 2), (120, 118, 112), "Slate", "OldCap"); s.cyl(0.6, 1.0, M @ T(0, 0.3, 2.6 + h / 2), (128, 84, 68), "Slate", "OldPot")


def roof_life(s):
    s.g = "rooflife"                                                                     # s31 to s33: they live up here now
    s.cyl(0.14, 0.14, T(-4.6, -0.6, 25), CREAM, "Fabric", "Peg"); s.beam((-5.0, -0.6, 24.8), (5.0, -0.6, 24.8), 0.05, CREAM, "Fabric", "RoofLine")
    for i, c in enumerate(((206, 196, 176), (142, 156, 168), (196, 200, 204))): s.box((1.5, 0.08, 1.7), T(-3.0 + i * 2.9, -0.6, 23.9), c, "Fabric", "RoofWashing")


def build():
    s = Set(); river_street(s); hill(s); square(s); kitchen(s); older_streets(s); roof_life(s); return s


if __name__ == "__main__":
    from collections import Counter
    p = build().parts; print(len(p), "parts", dict(Counter(q["group"] for q in p)))
    for n, v in (("gate", ground(*GATE)), ("house", ground(*HOUSE)), ("square", ground(-65, 87)), ("street", ground(-30, 15)), ("road half way", ground(-35, 50))): print(n, round(v, 1))
