"""Candles (2026-12-26): colours and shapes shared by the ca_* props. Not a prop.
Every cake is a half ball, radius 1.1, so its candles and holes face a level camera. Yellow is Mum's, blue is the one candle: use neither elsewhere."""
import math
from kit import MAT_DEFS, ROBLOX, _flat, T, R
for n, m, c in (("icing", "SmoothPlastic", (246, 240, 228)), ("icingshade", "SmoothPlastic", (226, 214, 196)), ("holedark", "SmoothPlastic", (74, 44, 30)), ("crumb", "SmoothPlastic", (150, 98, 58)),
                ("cayellow", "SmoothPlastic", (250, 200, 44)), ("cayellowdark", "SmoothPlastic", (222, 160, 26)), ("cablue", "SmoothPlastic", (38, 104, 226)), ("cabluelight", "SmoothPlastic", (150, 196, 255)),
                ("cawhite", "SmoothPlastic", (238, 236, 230)), ("wick", "SmoothPlastic", (44, 34, 30)), ("wickburnt", "SmoothPlastic", (18, 16, 16)), ("caflame", "Neon", (255, 190, 84)), ("caflamecore", "Neon", (255, 244, 200)),
                ("plate", "SmoothPlastic", (206, 214, 222)), ("platerim", "SmoothPlastic", (150, 164, 180)), ("cardbox", "SmoothPlastic", (240, 238, 232)), ("cardedge", "SmoothPlastic", (212, 206, 196)),
                ("ribbon", "Fabric", (250, 200, 44)), ("ribbondark", "Fabric", (214, 156, 28)), ("tissue", "Fabric", (232, 236, 244)), ("cainside", "SmoothPlastic", (232, 186, 112)), ("cajam", "SmoothPlastic", (178, 40, 52))):
    MAT_DEFS[n] = _flat(tuple((v / 255) ** 2.2 * 0.94 for v in c), tuple((v / 255) ** 2.2 for v in c), 5); ROBLOX[n] = (m, c)

RAD, BOARD = 1.1, 0.08                               # half ball on a board
RINGS = ((20, 0.93), (14, 0.66), (7, 0.36))          # 41 spots: how many, how far from the middle


def spots():
    """[(x, y, z)] of the 41 candle spots, from the outer ring up; z above the prop's floor"""
    out = []
    for k, (n, r) in enumerate(RINGS):
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * (k % 2)) / n - math.pi / 2
            out.append((r * math.cos(a), r * math.sin(a), BOARD + math.sqrt(RAD * RAD - r * r)))
    return out


def lean(p):
    """frame on the icing at p, its Z pointing out of the cake"""
    from mathutils import Vector
    v = Vector((p[0], p[1], p[2] - BOARD)).normalized()
    return T(*p) @ v.to_track_quat("Z", "Y").to_matrix().to_4x4()


def dome(k, cut=None):
    """board, half ball, piping round the foot"""
    k.cyl(1.42, 0.08, "plate", T(0, 0, 0.04), segs=48); k.torus(1.40, 0.035, "platerim", T(0, 0, 0.07), segs=48)
    prof = [(RAD * math.cos(math.radians(a)), BOARD + RAD * math.sin(math.radians(a))) for a in range(0, 90, 6)] + [(0.02, BOARD + RAD)]
    k.lathe(prof, "icing", R("Z", 0), segs=56)
    for i in range(26):
        a = 2 * math.pi * i / 26; k.ball(0.115, "icingshade" if i % 2 else "icing", T(1.12 * math.cos(a), 1.12 * math.sin(a), 0.15), sub=2, squash=(1, 1, 0.85))


def candle(k, col, stripe, h=0.45, burnt=False):
    r = 0.055
    k.cyl(r, h, col, T(0, 0, h / 2), segs=16, bevel=0.012)
    for i in range(5 if h > 0.3 else 2):
        z = h * (i + 0.6) / (5 if h > 0.3 else 2); k.torus(r + 0.001, 0.011, stripe, T(0, 0, min(z, h - 0.03)) @ R("X", 22), segs=16)
    k.rod((0, 0, h - 0.01), (0.012 if burnt else 0, 0, h + 0.07), 0.012, "wickburnt" if burnt else "wick", bevel=0)
    if burnt: k.ball(0.05, col, T(0.035, -0.02, h - 0.02), sub=1, squash=(0.8, 0.8, 0.9))
