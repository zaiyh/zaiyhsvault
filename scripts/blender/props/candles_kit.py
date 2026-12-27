"""Candles (2026-12-26): colours and shapes shared by the ca_* props. Not a prop.
Every cake has straight iced sides and a domed top under a dripping glaze, so its candles and holes still face a level camera (rebuilt 2026-12-27: the half ball looked like an igloo). Yellow is Mum's, blue is the one candle: use neither elsewhere."""
import math
from kit import MAT_DEFS, ROBLOX, _flat, T, R
for n, m, c in (("icing", "SmoothPlastic", (246, 240, 228)), ("icingshade", "SmoothPlastic", (226, 214, 196)), ("glaze", "SmoothPlastic", (240, 150, 160)), ("glazedark", "SmoothPlastic", (212, 108, 122)), ("holedark", "SmoothPlastic", (74, 44, 30)), ("crumb", "SmoothPlastic", (150, 98, 58)),
                ("cayellow", "SmoothPlastic", (250, 200, 44)), ("cayellowdark", "SmoothPlastic", (222, 160, 26)), ("cablue", "SmoothPlastic", (38, 104, 226)), ("cabluelight", "SmoothPlastic", (150, 196, 255)),
                ("cawhite", "SmoothPlastic", (238, 236, 230)), ("wick", "SmoothPlastic", (44, 34, 30)), ("wickburnt", "SmoothPlastic", (18, 16, 16)), ("caflame", "Neon", (255, 190, 84)), ("caflamecore", "Neon", (255, 244, 200)),
                ("plate", "SmoothPlastic", (206, 214, 222)), ("platerim", "SmoothPlastic", (150, 164, 180)), ("cardbox", "SmoothPlastic", (240, 238, 232)), ("cardedge", "SmoothPlastic", (212, 206, 196)),
                ("ribbon", "Fabric", (250, 200, 44)), ("ribbondark", "Fabric", (214, 156, 28)), ("tissue", "Fabric", (232, 236, 244)), ("cainside", "SmoothPlastic", (232, 186, 112)), ("cajam", "SmoothPlastic", (178, 40, 52))):
    MAT_DEFS[n] = _flat(tuple((v / 255) ** 2.2 * 0.94 for v in c), tuple((v / 255) ** 2.2 for v in c), 5); ROBLOX[n] = (m, c)

RAD, BOARD = 1.1, 0.08                               # the top of the glaze is BOARD + RAD, the board 0.08 thick
RINGS = ((20, 0.93), (14, 0.66), (7, 0.36))          # 41 spots: how many, how far from the middle
WALL, GLZ, FRONT = 1.15, 0.024, -math.pi / 2         # radius of the side, thickness of the glaze, the side toward the lens (-Y)
DROP, POW = 0.42, 2.2                                # the top falls DROP * r ** POW from the middle to its rim at r = 1


def _path():
    """the icing's outline from the middle of the top out and down to the board: [(r, z)]"""
    top = BOARD + RAD - GLZ; q = [(i / 24, top - DROP * (i / 24) ** POW) for i in range(25)]; (x0, z0), (x1, z1), (x2, z2) = q[-1], (1.13, 0.655), (WALL, 0.54)
    q += [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * x1 + t * t * x2, (1 - t) ** 2 * z0 + 2 * t * (1 - t) * z1 + t * t * z2) for t in (i / 8 for i in range(1, 9))]
    return q + [(WALL + 0.010 * math.cos((0.54 - z) * 2 * math.pi / 0.07) - 0.010, z) for z in (0.54 - 0.46 * i / 36 for i in range(1, 37))]     # combed side


PATH = _path(); _L = [0.0]
for _a, _b in zip(PATH, PATH[1:]): _L.append(_L[-1] + math.dist(_a, _b))
EDGE = _L[27]                                        # the glaze ends here, just over the shoulder, and drips on


def along(s, off=0.0):
    """(r, z) at length s along the outline, off studs out of the icing"""
    s = max(0.0, min(s, _L[-1])); i = max(1, next((n for n, v in enumerate(_L) if v >= s), len(_L) - 1)); (r0, z0), (r1, z1) = PATH[i - 1], PATH[i]; d = _L[i] - _L[i - 1]; t = (s - _L[i - 1]) / d
    return r0 + (r1 - r0) * t - (z1 - z0) / d * off, z0 + (z1 - z0) * t + (r1 - r0) / d * off


def spots():
    """[(x, y, z)] of the 41 candle spots on the glaze, from the outer ring up; z above the prop's floor"""
    out = []
    for k, (n, r) in enumerate(RINGS):
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * (k % 2)) / n - math.pi / 2
            out.append((r * math.cos(a), r * math.sin(a), BOARD + RAD - DROP * r ** POW))
    return out


def lean(p):
    """frame on the glaze at p, its Z pointing out of the cake"""
    from mathutils import Vector
    r = math.hypot(p[0], p[1]); m = DROP * POW * r ** (POW - 1) / max(r, 1e-6)
    return T(*p) @ Vector((p[0] * m, p[1] * m, 1)).to_track_quat("Z", "Y").to_matrix().to_4x4()


def smooth(ob): ob.data.shade_smooth(); return ob


def _gap(a): return abs((a - FRONT + math.pi) % (2 * math.pi) - math.pi)          # how far an angle is from the front


def _drips(front):
    """[(angle, length, half width)]: uneven, never over the letters on the front"""
    import random
    rnd = random.Random(11); out = []
    for i in range(19):
        a = FRONT + 2 * math.pi * (i + 0.5 + rnd.uniform(-.22, .22)) / 19; n = rnd.choice((.08, .13, .18, .25))
        out.append((a, min(n, .03) if front and _gap(a) < 0.62 else n, rnd.uniform(.060, .085)))
    return out


def swirl(k, M, r, h, mat="icing"):
    """one piped star swirl"""
    n, m = 30, 9
    def fn(u, v): w = (1 - v) ** .75; a = 2 * math.pi * u; q = r * w * (1 + .17 * math.cos(6 * a)); b = a + v * 1.9; return (q * math.cos(b), q * math.sin(b), h * v)
    ob = smooth(k.surface([i / n for i in range(n + 1)], [j / m for j in range(m)] + [.995], fn, mat)); ob.matrix_world = M; return ob


def dome(k, cut=0.0, letters=False):
    """The whole cake on its board: combed cream sides, strawberry glaze with drips, piped swirls, sprinkles. cut = half the angle of a slice missing at the front."""
    import random
    from mathutils import Vector
    k.cyl(1.42, 0.06, "plate", T(0, 0, 0.03), segs=56); k.torus(1.40, 0.032, "platerim", T(0, 0, 0.06), segs=56)
    k.lathe([(1.30, .06), (1.335, .075), (1.30, .082)], "cawhite", R("Z", 0), segs=64, groove=.03)                                            # paper doily
    lo, hi = FRONT + cut, FRONT + 2 * math.pi - cut; at = lambda a, rz: (rz[0] * math.cos(a), rz[0] * math.sin(a), rz[1])
    us = [lo + (hi - lo) * i / 72 for i in range(73)]; low = [_L[25] + (_L[-1] - _L[25]) * j / 44 for j in range(45)]
    smooth(k.surface(us, [0.0, .3, .6, .9] + low, lambda a, s: at(a, along(s, -.004)), "icing", down=True))
    dr = _drips(letters); vs = [j / 26 for j in range(27)]
    def glaze(a, v):
        n = .035 + sum(l * math.exp(-(((a - q + math.pi) % (2 * math.pi) - math.pi) / w) ** 4) for q, l, w in dr); end = EDGE + n
        s = v * EDGE * .94 if v < .5 else EDGE * .47 + (end - EDGE * .47) * (v - .5) * 2; tip = max(0.0, (s - EDGE) / max(n, .001))
        return at(a, along(s, (GLZ + .022 * tip * min(1, n / .12)) * min(1, max(0.0, (end - s) / .035)) ** .5 - (.004 if end - s < .001 else 0)))
    smooth(k.surface([lo + (hi - lo) * i / 300 for i in range(301)], vs, glaze, "glaze", down=True))
    for i in range(24):
        a = FRONT + 2 * math.pi * (i + .5) / 24
        if _gap(a) > cut + .10: swirl(k, T(1.255 * math.cos(a), 1.255 * math.sin(a), .075) @ R("Z", i * 37), .148, .185, "icing" if i % 2 else "icingshade")
    rnd = random.Random(5); sp = spots(); n = 0; done = []
    while n < (0 if letters else 74):                                     # none on Mum's: her holes are the clue
        r, a = 1.02 * math.sqrt(rnd.random()), rnd.uniform(lo + .06, hi - .06); p = (r * math.cos(a), r * math.sin(a), BOARD + RAD - DROP * r ** POW)
        if r < .16 or min(math.dist(p, q) for q in sp) < .14 or min((math.dist(p, q) for q in done), default=1) < .085: continue
        done.append(p)
        M = lean(p) @ T(0, 0, .010) @ R("Z", rnd.uniform(0, 180)); k.rod(tuple(M @ Vector((-.03, 0, 0))), tuple(M @ Vector((.03, 0, 0))), .0125, ("cawhite", "cajam", "cawhite")[n % 3], bevel=0); n += 1


def candle(k, col, stripe, h=0.45, burnt=False):
    r = 0.055
    k.cyl(r, h, col, T(0, 0, h / 2), segs=16, bevel=0.012)
    for i in range(5 if h > 0.3 else 2):
        z = h * (i + 0.6) / (5 if h > 0.3 else 2); k.torus(r + 0.001, 0.011, stripe, T(0, 0, min(z, h - 0.03)) @ R("X", 22), segs=16)
    k.rod((0, 0, h - 0.01), (0.012 if burnt else 0, 0, h + 0.07), 0.012, "wickburnt" if burnt else "wick", bevel=0)
    if burnt: k.ball(0.05, col, T(0.035, -0.02, h - 0.02), sub=1, squash=(0.8, 0.8, 0.9))
