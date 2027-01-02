"""The city below the palace (F Class s23 s73 s74 s78 s79 s104). Front -Y, floor z 0. People are 5 high, doors 6.
house_a..e and crooked (Poppy's grandma's) each with a second object <name>_pane = the window glass, so day, dawn and night are a colour; tower_a (round, wide), tower_b (thin), keep, hall_wing, wall_seg, gatehouse, gold_s, rock, mountain, lamp, flag, stall, people stand_a..d and kneel_a..d.
blender -b -P scripts/blender/props/city_kit.py -- <out.blend> [look.jpg object]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *; from sdf_kit import *   # noqa
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); L, G = [], []; rg = np.random.RandomState(4)
def put(m, c, k=.08): L.append((m[0], m[1], np.clip(np.array(c) * (1 + rg.uniform(-k, k)), 0, 1)))
def done(n):
    obj(n, L, keep=True, out=True); L.clear()
    if G: obj(n + "_pane", G, keep=True); G.clear()
BQ = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
def bx(c, h, rot=(0, 0, 0), taper=1.):                                         # plain box, 12 triangles
    x, y, z = h; v = np.array([(a * x * t, b * y * t, s * z) for s, t in ((-1, 1), (1, taper)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], float)
    for i, r in enumerate(rot): v = turn(v, i, r) if r else v
    v = np.array([v[j] for f in BQ for j in f]); return v + np.array(c, float), np.arange(24).reshape(-1, 4)
STONE, PLAST, TIMB, SLATE, WHITE, GOLD, PANE = lin(150, 150, 156), lin(232, 222, 202), lin(92, 64, 46), lin(84, 108, 138), lin(216, 217, 224), lin(226, 176, 70), lin(255, 214, 140)
def plate(x0, x1, z0, z1, y, c, seed, n=9):                                    # plaster with soft stains, darker at the foot
    u, w = np.linspace(x0, x1, n), np.linspace(z0, z1, n); v = np.array([(a, y, b) for b in w for a in u]); q = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]; k = 1 + .09 * nz(v[:, 0], v[:, 1], v[:, 2], 2.1, seed) + .05 * nz(v[:, 0], v[:, 1], v[:, 2], .8, seed + 1); return v, q, c * k[:, None]
def walls(w, d, z0, z1, c, seed, dx=0, dy=0):
    for s, (a, b) in enumerate(((w, d), (d, w), (w, d), (d, w))): v, q, k = plate(-a, a, z0, z1, -b, c, seed + s); L.append((turn(v, 2, 90 * s) + np.array([dx, dy, 0]), q, k))
def window(x, z, w, h, y, turn_=0, shut=None, box=True, arch=False):           # glass, frame, cross bars, sill, shutters, flower box
    T = []; f = lambda m, c: T.append((m[0], m[1], c)); f(bx((x, y - .1, z), (w + .16, .14, h + .16)), TIMB); g = bx((x, y - .2, z), (w, .1, h)); f(bx((x, y - .28, z), (.06, .06, h)), TIMB * 1.2); f(bx((x, y - .28, z + h * .15), (w, .06, .06)), TIMB * 1.2); f(bx((x, y - .32, z - h - .2), (w + .35, .3, .1)), STONE)
    if arch: f(lathe([(.01, -.1), (w + .22, -.1), (w + .22, .1), (.01, .1)], 16), TIMB); v = turn(T[-1][0], 0, 90) + np.array([x, y - .08, z + h]); T[-1] = (v, T[-1][1], TIMB)
    if shut is not None: [[f(bx((x + s * (w + .55), y - .16, z), (.42, .07, h)), shut), f(bx((x + s * (w + .55), y - .24, z + h * .5), (.4, .04, .08)), shut * .7), f(bx((x + s * (w + .55), y - .24, z - h * .5), (.4, .04, .08)), shut * .7)] for s in (-1, 1)]
    if box:
        f(bx((x, y - .62, z - h - .08), (w + .15, .26, .2)), TIMB * 1.3)
        for i in range(9): r = rg.uniform(.13, .24); m = lathe([(.01, -r), (r * .8, -r * .5), (r, .1 * r), (r * .6, r * .8), (.01, r)], 6, (x + rg.uniform(-w, w), y - .62 + rg.uniform(-.2, .2), z - h + .22 + rg.uniform(0, .14))); f(m, lin(84, 128, 66) if i % 3 else (lin(240, 240, 250), lin(240, 206, 90), lin(130, 150, 226))[i // 3 % 3])
    for v, q, c in T: L.append((turn(v, 2, turn_), q, c))
    G.append((turn(g[0], 2, turn_), g[1], PANE))
def roof(w, d, z, rise, over, c, seed, rows=10, gab=PLAST):                    # ridge along x; every tile a piece, no two rows the same
    R = np.random.RandomState(seed); D = d + over; sl = math.degrees(math.atan2(rise, D)); ln = math.hypot(D, rise); n = int((w + .7) * 2 / .95)
    for s in (-1, 1):
        for r in range(rows):
            t = (r + .5) / rows
            for i in range(n + 1): x = -w - .7 + (i + .5 * (r % 2)) * .95 + R.uniform(-.04, .04); k = R.uniform(.72, 1.22); put(bx((x, s * (D * (1 - t)), z + rise * t + .12 + R.uniform(0, .05)), (.46, ln / rows * .62, .07), (-s * (sl - 5), R.uniform(-1.5, 1.5), 0)), c * k if R.rand() > .05 else c * .6 + lin(84, 104, 78) * .4, 0)
    for s in (-1, 1): put(bx((0, s * D / 2, z + rise / 2 + .02), (w + .62, ln / 2, .05), (-s * sl, 0, 0)), c * .5, 0)   # boards under the tiles, or the sky shows through
    for i in range(int(w * 2 / 1.1) + 2): put(bx((-w - .6 + i * 1.1, 0, z + rise + .2), (.52, .32, .2), (0, 0, 0), .6), c * .8)
    for s in (-1, 1):
        x = s * w; L.append((np.array([(x, -d - .1, z - .1), (x, d + .1, z - .1), (x, 0, z + rise * .98), (x, 0, z + rise * .98)]), [(0, 1, 2, 3)] if s > 0 else [(1, 0, 2, 2)], gab))
        for e in (-1, 1): put(bx((s * (w + .55), e * D / 2, z + rise / 2 - .1), (.14, ln / 2, .22), (-e * sl, 0, 0)), TIMB)
        put(bx((x + s * .1, 0, z + rise * .45), (.14, .2, rise * .5)), TIMB); put(bx((x + s * .1, 0, z + rise * .34), (.14, d * .62, .18)), TIMB)
    put(bx((0, 0, z - .15), (w + .5, d + .05, .14)), TIMB * .6)
def chimney(x, y, z, h):
    for i in range(int(h / .55)): put(bx((x, y, z + i * .55), (.75 - (i % 2) * .05, .62 - (i % 2) * .04, .26), (0, 0, rg.uniform(-2, 2))), STONE * rg.uniform(.75, 1.1))
    put(bx((x, y, z + h), (.95, .8, .16)), STONE * .8); [put(lathe([(.24, 0), (.2, .7), (.26, .75), (.15, .75)], 8, (x + s * .35, y, z + h + .1)), lin(176, 112, 80)) for s in (-1, 1)]
def foot(w, d, h, seed):                                                       # field stones along the base and up the corners
    R = np.random.RandomState(seed)
    for s, (a, b) in enumerate(((w, d), (d, w), (w, d), (d, w))):
        z = 0; r = 0
        while z < h:
            hh = R.uniform(.5, .8); x = -a + (r % 2) * .5
            while x < a: l = R.uniform(.8, 1.7); m = block((min(x + l / 2, a), -b, z + hh / 2), (l / 2 - .03, R.uniform(.12, .24), hh / 2 - .03), .07); L.append((turn(m[0], 2, 90 * s), m[1], STONE * R.uniform(.68, 1.18))); x += l
            z += hh; r += 1
def timber(w, d, z0, z1, seed, posts=4, c=TIMB):
    for s, (a, b) in enumerate(((w, d), (d, w), (w, d), (d, w))):
        T = [bx((0, -b - .08, z0 + .2), (a + .2, .2, .24)), bx((0, -b - .08, z1 - .2), (a + .2, .2, .22))] + [bx((-a + 2 * a * i / posts, -b - .06, (z0 + z1) / 2), (.2, .17, (z1 - z0) / 2)) for i in range(posts + 1)]; W = 2 * a / posts; h = z1 - z0
        for i, e in ((0, 1), (posts - 1, -1)): T.append(bx((-a + W * (i + .5), -b - .04, (z0 + z1) / 2), (.15, .14, math.hypot(W, h) * .46), (0, e * math.degrees(math.atan2(W, h)), 0)))
        for m in T: L.append((turn(m[0], 2, 90 * s), m[1], c * rg.uniform(.85, 1.15)))
def door(x, y, c, h=3.0, w=1.3):
    put(bx((x, y - .1, h), (w + .3, .2, h + .3)), TIMB); [put(bx((x - w + (i + .5) * w / 2.5, y - .26, h), (w / 5 - .03, .1, h)), c) for i in range(5)]; [put(bx((x, y - .38, z), (w, .04, .12)), lin(50, 50, 56)) for z in (h * .5, h * 1.5)]; put(bx((x, y - .7, .16), (w + .5, .6, .16)), STONE); put(bx((x, y - .9, h * 2 + .9), (w + .7, .8, .1), (-20, 0, 0)), SLATE)
def sign(x, y, z, c): put(bx((x, y - 1.1, z + 1.1), (.07, 1.1, .07)), lin(46, 46, 52)); put(bx((x, y - 1.3, z), (.1, .8, .62)), TIMB * 1.5); put(bx((x, y - 1.3, z), (.14, .55, .38)), c)
def house(n, w, d, h1, h2, rise, wall, shut, roofc, seed, out=.55, kind="timber", dr=-.45, post=4):
    walls(w, d, 0, h1, wall * .96, seed); foot(w, d, 1.9 if kind == "timber" else h1, seed); door(w * dr, -d - .12, shut * .9)
    for x in np.linspace(-w * .62, w * .7, 3): abs(x - w * dr) > 2.4 and window(x, h1 * .56, .85, 1.25, -d - .1, 0, shut, True)
    o = out; walls(w + o, d + o, h1, h1 + h2, wall, seed + 7); [put(bx((-w + 2 * w * i / 7, -d - o * .5, h1 - .22), (.16, o + .1, .2)), TIMB) for i in range(8)]; timber(w + o, d + o, h1, h1 + h2, seed, post)
    W = 2 * (w + o) / post
    for i in range(post): (i in (0, post - 1) and post > 3) or window(-w - o + W * (i + .5), h1 + h2 * .52, min(.8, W * .28), h2 * .25, -d - o - .1, 0, shut if W > 3.4 else None, i % 2 == 1)
    for t in (90, 180, 270): b = (w if t != 180 else d) + o; window(0, h1 + h2 * .52, .75, h2 * .24, -b - .1, t, None, False); window(0, h1 * .58, .75, 1.1, -(w if t != 180 else d) - .1, t, None, False)
    roof(w + o, d + o, h1 + h2, rise, 1.0, roofc, seed, int(math.hypot(d + o + 1, rise) / 1.02), wall); chimney(w * .5, d * .35, h1 + h2 + rise * .35, rise * .85)
CRM, BLU, PNK, SAG, GRY = lin(236, 226, 204), lin(196, 212, 226), lin(232, 212, 196), lin(206, 214, 190), lin(222, 222, 226)
house("a", 6.5, 5.5, 8, 7, 8, CRM, lin(74, 112, 140), SLATE, 11); sign(3.4, -5.6, 7.2, GOLD); done("house_a")
house("b", 5, 6, 8.4, 6.6, 9.5, BLU, lin(96, 76, 60), lin(98, 104, 122), 23, .7, post=3); done("house_b")
house("c", 7.5, 5.5, 7.6, 6.4, 7, PNK, lin(92, 124, 96), lin(74, 100, 128), 37, .5, post=5, dr=.1); done("house_c")
house("d", 5.5, 5.5, 9, 9, 8.5, GRY, lin(70, 84, 120), SLATE * .9, 41, .6, "stone", .4, 4); done("house_d")
house("e", 6, 5, 7.4, 5.4, 6.5, SAG, lin(150, 116, 70), lin(112, 118, 130), 53, .45, post=4); done("house_e")
house("z", 4.6, 4.4, 7, 5, 8.5, lin(214, 196, 168), lin(120, 84, 56), lin(108, 92, 84), 67, .8, post=3)                  # crooked: leans, a bent chimney, patched roof
f = lambda v: np.c_[v[:, 0] + .012 * np.clip(v[:, 2], 0, 99) ** 1.9 * .5, v[:, 1], v[:, 2] - .035 * v[:, 0] * np.clip(v[:, 2] / 8, 0, 1.5)]; L[:] = [(f(v), q, c) for v, q, c in L]; G[:] = [(f(v), q, c) for v, q, c in G]; done("crooked")
# PALACE, white with slate-blue cones and gold edges; pieces to be repeated
def ring(r, z, n, h, c, gap=.5): [put((turn(m[0], 2, 360 * i / n), m[1]), c, .04) for i in range(n) for m in (bx((0, -r, z), (math.pi * r / n * gap, .45, h)),)]
def shaft(r0, r1, z0, z1, n=22, c=WHITE):                                      # laid stones, every row turned half a stone
    m = lathe([(r0 - .12, z0), (r1 - .12, z1)], n); L.append((m[0], m[1], c * .62)); k = max(1, round((z1 - z0) / 1.5)); h = (z1 - z0) / k
    for i in range(k):
        r = r0 + (r1 - r0) * (i + .5) / k
        for a in range(n): m = bx((0, -r + .1, z0 + (i + .5) * h), (math.pi * r / n - .035, .2, h / 2 - .035)); L.append((turn(m[0], 2, 360 * (a + .5 * (i % 2)) / n), m[1], c * rg.uniform(.86, 1.06)))
def slits(r, z, n, off=0, h=1.5, w=.5):
    for i in range(n):
        a = 360 * i / n + off; m = bx((0, -r - .03, z), (w + .22, .16, h + .2)); L.append((turn(m[0], 2, a), m[1], WHITE * 1.05)); g = bx((0, -r - .12, z), (w, .14, h)); G.append((turn(g[0], 2, a), g[1], PANE)); m = lathe([(.01, -.16), (w + .22, -.16), (w + .22, .16), (.01, .16)], 12); v = turn(turn(m[0], 0, 90) + np.array([0, -r - .03, z + h + .1]), 2, a); L.append((v, m[1], WHITE * 1.05)); m = lathe([(.01, -.14), (w, -.14), (w, .14), (.01, .14)], 12); G.append((turn(turn(m[0], 0, 90) + np.array([0, -r - .14, z + h + .05]), 2, a), m[1], PANE))
def cone(r, z, h, rows, n):                                                    # pointed roof of single slates, gold tip
    f = lambda t: r * (1 - t) ** 1.12 + .12; m = lathe([(f(t_) - .12, z + h * t_) for t_ in np.linspace(0, 1, 9)], 24); L.append((m[0], m[1], SLATE * .5))
    for i in range(rows):
        t0, t1 = i / rows, (i + 1) / rows; a, b = f(t0), f(t1); q = max(7, int(2 * math.pi * a / 1.05)); g = math.degrees(math.atan2(a - b, h / rows))
        for s in range(q): v, e = bx((0, 0, 0), (math.pi * a / q * .97, .07, math.hypot(a - b, h / rows) * .6), (-g - 4, 0, 0)); L.append((turn(v + np.array([0, -(a + b) / 2 - .06, z + h * (t0 + t1) / 2]), 2, 360 * (s + .5 * (i % 2)) / q), e, SLATE * rg.uniform(.72, 1.2)))
    put(lathe([(.28, 0), (.5, .4), (.2, .8), (.34, 1.2), (.1, 1.6), (.02, 3.2)], 10, (0, 0, z + h - .3)), GOLD)
def tower(n, r, h, roofh, k):
    shaft(r * 1.06, r * .94, 0, h); [put(lathe([(r * .9, z), (r + .5, z + .1), (r + .6, z + .5), (r * .9, z + .7)], 28), c) for z, c in ((h * .34, WHITE * .95), (h * .67, GOLD), (0, STONE))]
    slits(r * 1.045, h * .2, k); slits(r * 1.01, h * .5, k, 180 / k, 1.8); slits(r * .97, h * .82, k, 0, 1.6)
    put(lathe([(r * .9, h - 1.4), (r + 1.3, h), (r + 1.3, h + .8), (r * .8, h + .8)], 28), WHITE); ring(r + 1, h + 1.4, int(r * 4), .75, WHITE); shaft(r * .78, r * .76, h + .6, h + 4.4, 24); slits(r * .78, h + 2.3, k, 0, .9, .4); cone(r * 1.02, h + 4.3, roofh, int(roofh / 1.1), 28); done(n)
tower("tower_a", 5, 34, 17, 6); tower("tower_b", 2.7, 30, 13, 4)
def face(w, h, y, t, rows, cols):                                              # one side of a big wall: stone courses, pillars, tall windows
    T = []; v, q, c = plate(-w, w, 0, h, y, WHITE, t, 14); L.append((turn(v, 2, t), q, c)); f = lambda m, c: L.append((turn(m[0], 2, t), m[1], c * rg.uniform(.95, 1.04)))
    for i in range(cols + 1): x = -w + 2 * w * i / cols; f(bx((x, y - .35, h / 2), (.55, .5, h / 2)), WHITE); f(bx((x, y - .45, h * .97), (.75, .7, .4)), GOLD); f(bx((x, y - .5, .8), (.8, .8, .8)), STONE * 1.1)
    for z in [h * j / rows for j in range(1, rows + 1)]: f(bx((0, y - .3, z), (w + .3, .5, .24)), WHITE * 1.04)
    for j in range(rows):
        for i in range(cols):
            x = -w + 2 * w * (i + .5) / cols; z = h * (j + .46) / rows; a, b = w / cols * .42, h / rows * .26; f(bx((x, y - .1, z), (a + .25, .2, b + .25)), WHITE * 1.06); m = lathe([(.01, -.2), (a + .25, -.2), (a + .25, .2), (.01, .2)], 16); f((turn(m[0], 0, 90) + np.array([x, y - .1, z + b]), m[1]), WHITE * 1.06)
            g = bx((x, y - .22, z), (a, .16, b)); G.append((turn(g[0], 2, t), g[1], PANE)); m = lathe([(.01, -.16), (a, -.16), (a, .16), (.01, .16)], 16); G.append((turn(turn(m[0], 0, 90) + np.array([x, y - .18, z + b]), 2, t), m[1], PANE)); f(bx((x, y - .36, z + b * .3), (.07, .08, b * 1.3)), GOLD); f(bx((x, y - .36, z), (a, .08, .07)), GOLD)
def battl(w, d, z): [[put((turn(m[0], 2, s * 90), m[1]), WHITE, .04) for i in range(int(a / 1.1)) for m in (bx((-a + 1.1 + i * 2.2, -b, z + .7), (.7, .45, .8)),)] for s, (a, b) in enumerate(((w, d), (d, w), (w, d), (d, w)))]
def bigroof(w, d, z, rise):
    global TIMB; o = TIMB; TIMB = WHITE * .9; roof(w, d, z, rise, .8, SLATE, 71, 12, WHITE); TIMB = o; [put(lathe([(.3, 0), (.5, .4), (.1, 1), (.02, 2.6)], 8, (s * w, 0, z + rise + .2)), GOLD) for s in (-1, 1)]
[face(11, 26, -9, 0, 3, 5), face(9, 26, -11, 90, 3, 4), face(11, 26, -9, 180, 2, 3), face(9, 26, -11, 270, 3, 4)]; put(bx((0, 0, 26.2), (11.6, 9.6, .3)), WHITE); battl(11.3, 9.3, 26.4); bigroof(9, 7, 27, 11); done("keep")
[face(9, 14, -6, 0, 2, 5), face(6, 14, -9, 90, 2, 3), face(9, 14, -6, 180, 1, 2), face(6, 14, -9, 270, 2, 3)]; bigroof(9.4, 6.4, 14.2, 7.5); done("hall_wing")
face(9, 9, -1.2, 0, 1, 6); face(9, 9, -1.2, 180, 1, 3); put(bx((0, 0, 9.2), (9.2, 1.6, .25)), WHITE); [put(bx((-8.4 + i * 1.68, s * 1.4, 10), (.5, .25, .7)), WHITE, .04) for i in range(11) for s in (-1, 1)]; done("wall_seg")
[face(6, 15, -3, 180, 1, 2), face(3, 15, -6, 90, 2, 1), face(3, 15, -6, 270, 2, 1)]
for s in (-1, 1): put(bx((s * 4.6, 0, 7.5), (1.5, 3, 7.5)), WHITE); put(bx((s * 4.6, -3.2, 7.5), (1.7, .4, .3)), GOLD)
put(bx((0, 0, 12.6), (5.9, 2.9, 2.3)), WHITE); m = [[(3.1 * math.cos(a) * k, -3.2 * o, 7 + 3.1 * math.sin(a) * k) for k, o in ((1, 1), (1.3, 1), (1.3, .6), (1, .6))] for a in np.linspace(0, np.pi, 17)]; put(skin(m), GOLD); put(bx((0, 2.2, 5.5), (3.1, .3, 5.5)), lin(66, 70, 92)); battl(6, 3, 15); done("gatehouse")
def s_path(r, th):                                                             # the S: two arcs, a fat bevelled bar swept along
    pts = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)) + r) for a in np.linspace(20, 270, 26)] + [(r * 1.08 * math.cos(math.radians(a)), r * 1.08 * math.sin(math.radians(a)) - r * 1.08) for a in np.linspace(90, -160, 26)][1:]; p = np.array(pts); d = np.gradient(p, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; nn = np.c_[-d[:, 1], d[:, 0]]; u = np.linspace(-1, 1, len(p)); wd = th * (1.05 - .35 * np.abs(u) ** 4); return [[(p[i, 0] + nn[i, 0] * a * wd[i], y * th * .8, p[i, 1] + nn[i, 1] * a * wd[i]) for a, y in ((-1, -.55), (-.7, -1), (.7, -1), (1, -.55), (1, .55), (.7, 1), (-.7, 1), (-1, .55))] for i in range(len(p))]
m = skin(s_path(3.4, 1.15)); m = (m[0] + np.array([0, 0, 7.2 + 1.2]), m[1]); L.append((m[0], m[1], GOLD * (1.0 + .12 * nz(*m[0].T, 1.2, 3))[:, None])); put(bx((0, 0, .55), (2.4, 1.5, .55)), WHITE); put(bx((0, 0, 1.2), (1.5, .9, .3)), GOLD); done("gold_s")
# ROCK and far MOUNTAINS: cut slabs, like the cave
def rocky(n, fn, lo, hi, d, pl, a, c0, c1, top, seed):
    def g(X, Y, Z): return fn(X, Y, Z) + a * facet(X + .4 * Y, Z + .3 * Y, pl, seed, 1.0) + a * .3 * facet(X - .5 * Y, Z, pl * .4, seed + 1, .9)
    v, q = sculpt(g, lo, hi, d); c, N = crease(v, q, 3)[:, None], S.normals(v, q)[:, 2:3]; t = facet(v[:, 0] + .4 * v[:, 1], v[:, 2] + .3 * v[:, 1], pl, seed, 0)[:, None]; k = c0 * (1 + .35 * t); k = k + (c1 - k) * np.clip(c, 0, 1) * .8; k = k * (1 - .55 * np.clip(-c, 0, 1)); m = np.clip((N - .6) * 5, 0, 1); L.append((v, q, k * (1 - m) + top * (1 + .12 * nz(*v.T, 3, 5))[:, None] * m)); done(n)
rocky("rock", lambda X, Y, Z: np.maximum((np.sqrt((X / 1.25) ** 2 + Y ** 2) - (41 - .36 * Z)) * .8, Z - 34), (-62, -50, -3), (62, 50, 40), 1.15, 11, 2.2, lin(150, 156, 172), lin(226, 230, 238), lin(112, 142, 84), 3)
rocky("mountain", lambda X, Y, Z: np.maximum((np.sqrt((X / 1.5) ** 2 + Y ** 2) - 78 * np.clip(1 - Z / 92, 0, 1) ** .9) * .6, Z - 90), (-130, -84, -4), (130, 84, 96), 3.4, 26, 6, lin(150, 176, 212), lin(232, 240, 250), lin(240, 246, 252), 9)
# STREET things
put(lathe([(.55, 0), (.5, .4), (.22, .7), (.16, 1.2), (.14, 7), (.3, 7.2), (.12, 7.5)], 10), lin(54, 60, 76)); put(bx((0, 0, 7.55), (.42, .42, .1)), lin(54, 60, 76)); [put(bx((a * .42, b * .42, 8.3), (.06, .06, .7)), lin(54, 60, 76)) for a in (-1, 1) for b in (-1, 1)]; put(bx((0, 0, 9.25), (.62, .62, .3), (0, 0, 0), .2), lin(54, 60, 76)); g = bx((0, 0, 8.3), (.34, .34, .62)); G.append((*g, PANE)); done("lamp")
put(lathe([(.16, 0), (.12, 15), (.3, 15.2), (.02, 16)], 8), GOLD)
fl = [[(.15 + 5.2 * u, .5 * math.sin(u * 7 + w * 1.4) * u, 14.6 - 7.5 * w - .8 * u * u + (.9 * abs(math.sin(3 * u)) if w == 1 else 0)) for u in np.linspace(0, 1, 18)] for w in np.linspace(0, 1, 9)]
for o in (-.03, .03): v, q = skin(fl, False, False); v[:, 1] += o; z = v[:, 2:3]; x = v[:, 0:1]; L.append((v, [f[::-1] for f in q] if o > 0 else q, np.where(np.abs(x - 2.6) < .9, GOLD, np.where(x > 4.6, GOLD, lin(236, 240, 250)))))
done("flag")
for x in (-2.6, 2.6): [put(bx((x, y, h / 2), (.14, .14, h / 2)), TIMB * 1.5) for y, h in ((-1.6, 6.2), (1.6, 7.2))]
for i in range(8): put(bx((-2.75 + i * .786, -.1, 6.85), (.38, 2.1, .06), (17, 0, 0)), (lin(240, 240, 244), lin(96, 146, 190))[i % 2], .03); put(bx((-2.75 + i * .786, -2.12, 6.0), (.38, .04, .3)), (lin(240, 240, 244), lin(96, 146, 190))[i % 2], .03)
put(bx((0, -.6, 2.7), (2.9, 1.3, .12)), TIMB * 1.9); put(bx((0, -1.7, 1.4), (2.8, .08, 1.3)), TIMB * 1.5)
for i in range(4): put(bx((-2.1 + i * 1.4, -.7, 3.0), (.6, .9, .2)), TIMB * 1.2); [put(lathe([(.01, -.2), (.17, -.12), (.2, .02), (.12, .17), (.01, .18)], 8, (-2.1 + i * 1.4 + rg.uniform(-.42, .42), -.7 + rg.uniform(-.65, .65), 3.3 + rg.uniform(0, .15))), (lin(238, 190, 70), lin(150, 186, 84), lin(222, 160, 96), lin(232, 220, 170))[i]) for _ in range(16)]
done("stall")
# PEOPLE, blocky like Roblox: 5 high. Standing ones look at the lens side, kneeling ones bow. Hair, hats, badges
def person(n, kneel, skin_, shirt, legs, hair, hat):
    T = []; f = lambda m, c: T.append((m[0], m[1], c)); R = np.random.RandomState(len(n) + ord(n[-1])); b = .07
    f(block((0, 0, 3), (1, .5, 1), b), shirt); f(block((0, 0, 2.08), (1.03, .53, .12), .03), legs * .6); f(block((0, -.46, 3.35), (.3, .1, .3), .05), lin(196, 204, 216))
    for s in (-1, 1): f(block((s * 1.5, 0, 3.3), (.5, .5, .7), b), shirt * .94); f(block((s * 1.5, 0, 2.3), (.48, .48, .32), b), skin_)
    head = lathe([(.01, -.6), (.48, -.6), (.6, -.48), (.62, .4), (.5, .58), (.01, .6)], 20, (0, 0, 4.6)); f(head, skin_)
    for s in (-1, 1): m = lathe([(.01, -.04), (.085, -.04), (.085, .04), (.01, .04)], 10); f((turn(m[0], 0, 90) * (1, 1, 1.35) + np.array([s * .2, -.61, 4.68]), m[1]), lin(24, 20, 24))
    f(bx((0, -.62, 4.38), (.14, .03, .035)), lin(40, 26, 28))
    def shell(r, front, back, y0, top):                                        # hair or hood: a clear step outside the head, high over the brow, low at the back
        n = 28; an = np.linspace(0, 2 * math.pi, n, endpoint=False); k = np.clip((np.sin(an) + .62) / .5, 0, 1); lo = front + (back - front) * k * k * (3 - 2 * k); rings = []
        for u, rr in ((0, r), (.35, r * 1.02), (.75, r), (1, r * .93)): rings.append([(rr * math.cos(q), rr * math.sin(q) + y0, l + (5.1 - l) * u) for q, l in zip(an, lo)])
        for rr, z in ((r * .72, top - .07), (r * .38, top), (.01, top + .02)): rings.append([(rr * math.cos(q), rr * math.sin(q) + y0, z) for q in an])
        return skin(rings, True, False)
    if hat != "hood":
        f(shell(.7, 5.0, 4.25, .03, 5.3), hair * .85)
        for i in range(46): a, e = R.uniform(-.35, 3.49), R.uniform(-.25, 1.2); f(bx((.71 * math.cos(a) * math.cos(e), .71 * math.sin(a) * math.cos(e) + .03, 4.72 + .58 * math.sin(e)), (.17, .17, .24), (R.uniform(-25, 25), R.uniform(-25, 25), R.uniform(0, 90)), .45), hair * R.uniform(.8, 1.2))
        for i in range(8): x = -.56 + i * .16; f(bx((x, -math.sqrt(.5 - x * x) - .01, 5.03 + R.uniform(-.03, .05)), (.11, .07, .17), (R.uniform(-8, 8), R.uniform(-16, 16), -x * 60), .6), hair * R.uniform(.85, 1.2))
    if hat == "hat": f(lathe([(.01, 0), (1.05, 0), (1.1, .1), (.7, .16), (.62, .7), (.01, .78)], 18, (0, 0, 5.05)), lin(178, 150, 98))
    if hat == "hood": f(shell(.76, 5.02, 3.98, .03, 5.42), shirt * .8); f(shell(.69, 4.96, 4.3, .02, 5.28), hair)
    up = list(T); T.clear()
    if kneel: [f(block((s * .5, -.1 if s > 0 else .1, .5), (.49, .5, .5), b), legs) for s in (-1, 1)]; [f(block((s * .5, 1.0, .42), (.48, .95, .42), b), legs * .9) for s in (-1, 1)]; [L.append((turn(v - np.array([0, 0, 2]), 0, 24) + np.array([0, .1, 1.05]), q, c)) for v, q, c in up]
    else: [f(block((s * .5, 0, 1), (.49, .5, 1), b), legs) for s in (-1, 1)]; [f(block((s * .5, -.06, .2), (.5, .58, .2), b), lin(70, 52, 42)) for s in (-1, 1)]; L.extend(up)
    L.extend(T); done(n)
SK = lin(246, 214, 176), lin(232, 190, 150), lin(176, 124, 88), lin(250, 224, 196)
for i, (sh, lg, hr, ht) in enumerate(((lin(120, 142, 172), lin(70, 74, 92), lin(70, 48, 36), "cap"), (lin(206, 190, 158), lin(110, 88, 68), lin(206, 170, 104), "hat"), (lin(112, 134, 108), lin(84, 78, 70), lin(38, 32, 34), "cap"), (lin(150, 134, 160), lin(76, 70, 90), lin(170, 168, 168), "hood"))): person("stand_" + "abcd"[i], False, SK[i], sh, lg, hr, ht); person("kneel_" + "abcd"[i], True, SK[i], sh, lg, hr, ht)
P.save(A[0])
if len(A) > 2:
    want = A[2].split(","); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split("_pane")[0] not in want]; x = 0
    for n in want:
        o = bpy.data.objects[n]; w = o.dimensions.x / 2 + .8; x += w
        for q in (o, bpy.data.objects.get(n + "_pane")): q and setattr(q, "location", (x, 0, 0))
        x += w
    h = max(bpy.data.objects[n].dimensions.z for n in want); look(A[1], (x / 2, 0, h * .46), max(x * 1.35, h * 2.1), yaw=-24, pitch=9, lens=52, size=(1400, 900), sun=2.0, back=(.3, .36, .46))
