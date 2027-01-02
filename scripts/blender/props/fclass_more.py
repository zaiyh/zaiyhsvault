"""F Class: the torn dungeon gate (s72), the palace window (s102), the palace wall with a boy-shaped hole (s106). Same textured surfaces as old_town.py, whose helpers it loads.
blender -b -P scripts/blender/props/fclass_more.py -- <out.json> [names]   Front -Y, floor z 0."""
import sys; from pathlib import Path; H = Path(__file__).parent; sys.path.insert(0, str(H)); exec((H / "old_town.py").read_text(encoding="utf-8").split("\nOUTS = dict")[0])   # noqa: every helper of the town
SCH = lin(74, 72, 76); DST = lin(150, 142, 134); IRN = lin(58, 62, 72)
def chunk(x, y, z, s, c, r=None): m = block((0, 0, 0), (s * R.uniform(.7, 1.3), s * R.uniform(.55, 1), s * R.uniform(.45, .8)), s * .16); v = m[0] + s * .07 * np.sin(m[0] * 5 / s + R.uniform(0, 6, 3)); put((rot(v, r or R.uniform(-50, 50, 3)) + np.array((x, y, z)), m[1]), c * R.uniform(.75, 1.1), "stone")
# ---- the gate after him: one pier whole, one snapped, a stump of the arch, doors torn off their hinges
def torn_gate(n):
    for s, k in ((-1, 10), (1, 6)):
        z = 0
        for i in range(k):
            h = 3.4; c = DST * R.uniform(.72, 1.05) * (1 if i else .8); w = 3.1 + R.uniform(-.25, .3)
            for a, b in ((-1, .44), (.5, .5)) if i % 2 else ((-.5, .5), (1, .44)): put(block((s * 15.2 + a * w * .5, 0, z + h / 2), (w * b, 2.5 + R.uniform(-.15, .25), h / 2 - .05), .2), c * R.uniform(.88, 1.1), "stone")
            z += h
        put(block((s * 15.2, -.2, .9), (3.9, 3.2, .9), .25), DST * .7, "stone"); s < 0 and put(block((s * 15.2, -.2, 34.2), (3.8, 3.1, .6), .2), DST * 1.1, "stone")
        if s > 0: [chunk(15.2 + R.uniform(-2.4, 2.4), R.uniform(-1.4, 1.4), z + R.uniform(0, 1.3), R.uniform(.7, 1.3), DST) for _ in range(9)]
    for i in range(10, 15):
        a0, a1 = [math.pi * (i + d) / 15 for d in (.02, .98)]; T = np.linspace(a0, a1, 4); r1 = 17.6 + .5 * (i % 2) - (2.2 if i == 10 else 0); q = [(11.9 * math.cos(a), 34.6 + 11.9 * math.sin(a)) for a in T] + [(r1 * math.cos(a), 34.6 + r1 * math.sin(a)) for a in T[::-1]]; put(skin([[(x, y, z) for x, z in q] for y in (-2.9, 2.6)]), DST * R.uniform(.75, 1.08), "stone")
    for s, top in ((-1, 15), (1, 9)):                                           # what is left of each door: a ragged strip, bent toward us
        P = [(0, .2), (3.4, .2), (2.6, 2.2), (4.6, 3.6), (2.4, 5.2), (3.6, 7), (1.9, 8.4)] + ([(3.0, 10.4), (1.5, 12), (2.2, 13.6)] if top > 9 else []) + [(.5, top), (0, top)]
        bend = lambda x: -.09 * x * x; put(skin([[(s * (11.9 - x), bend(x) + d, z) for x, z in P] for d in (-.45, .15)]), IRN, "iron", .02)
        for z in (2.2, 7.0, 11.6)[:3 if top > 9 else 2]: put(tube([(s * (11.9 - x), bend(x) - .62, z + .05 * x) for x in np.linspace(-.6, 2.0, 7)], .36, 8), IRN * 1.5, "iron", .03); put(lathe([(.01, .5), (.5, .42), (.75, 0), (.01, 0)], 12, (s * 12.5, -2.9, z)), IRN * 1.7, "iron")
    for x, l in ((-9.6, 5), (-8.0, 3.2)): t = 34.6 + math.sqrt(11.5 ** 2 - x * x); put(tube([(x, -3, t), (x + .3, -3.3, t - l * .6), (x + 1.4, -4, t - l)], [.42, .36, .06], 8), IRN * 1.2, "iron")
    done(n)
def torn_rubble(n):                                                             # lies where it fell: heaps at the piers, a few big ones thrown out, the middle free for him
    for s, k in ((-1, 16), (1, 34)):
        for i in range(k): r = abs(R.normal(0, 1)); z = max(.25, 2.6 - 1.2 * r) * R.uniform(.2, 1) if s > 0 else .35; chunk(s * (10.8 + R.normal(0, 1.9)), -3.6 - abs(R.normal(0, 2.6)), z, R.uniform(.35, 1.25), DST)
    for x, y, s in ((-7.4, -15, 1.7), (8.6, -17, 1.3), (-10.5, -24, 1.0), (6.6, -9.5, .8), (-5.6, -7.4, .6), (10, -27, .8)): chunk(x, y, s * .55, s, DST)
    for i in range(70): x = R.uniform(-13, 13); abs(x) > 2.6 and chunk(x, R.uniform(-30, -1), .08, R.uniform(.08, .22), DST)
    for x, y, a, l in ((-8.6, -11, 30, 5), (7.8, -12.6, 115, 6), (4.9, -20, 64, 3.4)): d = np.array((math.cos(math.radians(a)), math.sin(math.radians(a)), 0)); p = np.array((x, y, .4)); put(tube([p - d * l / 2, p + (0, 0, .5), p + d * l / 2 + (0, 0, 1.1)], .34, 8), IRN * 1.3, "iron")
    v = [(0, 0), (3.8, .4), (4.6, 2.2), (3.0, 2.8), (3.6, 4.6), (1.4, 4.0), (.2, 5)]; m = skin([[(x, y, z) for x, y in v] for z in (0, .5)]); put((rot(m[0], (9, -6, 24)) + np.array((-11.6, -19, .5)), m[1]), IRN, "iron"); done(n)
# ---- the palace
def pal_window(n):                                                              # seen from inside: room side is -Y. Deep stone frame, one shutter closed, one ajar, heavy curtains
    w, z0, z1 = 2.5, 3.1, 9.4; top = z1 + w * 1.25; A2 = [(w * math.cos(a), z1 + w * 1.25 * math.sin(a)) for a in np.linspace(0, math.pi, 15)]; hole = [(w, z0), *A2, (-w, z0)]
    for x0, x1, a, b in ((-12, -w, -1, 20), (w, 12, -1, 20), (-w, w, -1, z0), (-w, w, top, 20)): put(bx(((x0 + x1) / 2, .5, (a + b) / 2), ((x1 - x0) / 2, .5, (b - a) / 2)), lin(132, 138, 178), "plaster", .01)
    for s in (-1, 1): q = [(s * w, z1)] + [(s * abs(x), z) for x, z in A2[:8]] + [(0, top), (s * w, top)]; put(skin([[(x, y, z) for x, z in q] for y in (0, 1)]), lin(132, 138, 178), "plaster", .01)
    for x0, x1 in ((-12, -3.2), (3.2, 12)): put(block(((x0 + x1) / 2, -.12, 3.0), ((x1 - x0) / 2, .14, .16), .05), GLD * .7, "gold"); [put(block((x0 + 1.1 + 2.2 * i, -.08, 1.5), (.95, .1, 1.1), .06), lin(112, 118, 160), "plaster") for i in range(4)]
    for k, y, c in ((1.0, 1.0, 1), (1.13, -.12, 1.1)): put(skin([[(x * k, y0, z0 + (z - z0) * (1 + (k - 1) * .5)) for x, z in hole] for y0 in (y - .1, y + .1)], True, False), WHI * .8 * c, "marble", 0)
    put(skin([[(x * a, y, z0 - .0 + (z - z0) * (1 + (a - 1) * .5)) for x, z in hole] for a, y in ((1.0, -.2), (1.22, -.2), (1.22, .05))], True, False), WHI * .86, "marble", 0); put(block((0, -.5, z0 - .2), (w + .8, .75, .2), .08), WHI * .95, "marble")
    for s, ang in ((-1, 24), (1, 84)):                                           # shutters hang on the outside edges, planks with a gold band and a heart cut
        i0 = len(L)
        for i in range(4): x = .31 + i * .62; h = (z1 - z0) + w * 1.1 * math.sqrt(max(0, 1 - ((2.5 - x) / 2.5) ** 2)); put(bx((x, 0, z0 + .05 + h / 2), (.29, .09, h / 2)), lin(70, 92, 140) * R.uniform(.9, 1.1), "wood")
        for z in (z0 + 1, z0 + 5.4): put(bx((1.2, -.14, z), (1.15, .06, .16)), GLD * .6, "gold", 0)
        P = L[i0:]; del L[i0:]; [L.append((turn(np.c_[v[:, 0], v[:, 1], v[:, 2]], 2, ang) * (1, 1, 1) * np.array((1, 1, 1)) if s < 0 else turn(v, 2, ang) * (-1, 1, 1), q if s < 0 else [f[::-1] for f in q], c, t)) for v, q, c, t in P]
        for j in range(i0, len(L)): v, q, c, t = L[j]; L[j] = (v + np.array((s * w, .75, 0)), q, c, t)
    for s in (-1, 1):                                                          # curtains: deep folds, tied back
        U, Z = np.linspace(0, 1, 46), np.linspace(.2, 14.6, 30); wd = lambda z: 1.6 + 1.5 * (abs(z - 5.2) / 9) ** 1.1 + .2; v = np.array([(s * (3.2 + (wd(z) * u) + .5 * (1 - min(1, abs(z - 5.2) / 4))), -.85 - .34 * math.sin(u * 30 + z * .12) - .12 * math.sin(u * 11), z) for z in Z for u in U]); put(shell(v, 46, (0, .05, 0)), lin(96, 84, 150), "cloth", 0); put(tube([(s * (3.4 + .5 * t), -1.35 + .3 * t * t, 5.2 - .2 * t) for t in np.linspace(-1, 4, 12)], .17, 8), GLD, "gold")
    put(tube([(-8, -.9, 14.8), (8, -.9, 14.8)], .2, 10), GLD, "gold"); [put(lathe([(.01, -.5), (.4, -.3), (.5, 0), (.4, .3), (.01, .6)], 12, (x, -.9, 14.8)), GLD, "gold") for x in (-8.2, 8.2)]
    put(lathe([(.5, 0), (.55, .1), (.16, .2), (.14, .9), (.34, 1.0), (.3, 1.1), (.2, 1.1), (.19, 2.0), (.01, 2.05)], 16, (1.75, -.7, z0)), GLD, "gold"); done(n)
def pal_hole(n):                                                                # outside wall, 34 wide, 46 high. The hole is his own shape with the arms out, 1.25 times life
    k, zb = 1.25, 30.; cut = lambda z: ([] if z < 0 or z > 6.0 else [(-1.75, -.45), (.45, 1.75)] if z < 1.7 else [(-1.45, 1.45)] if z < 2.3 else [(-1.05, 1.05)] if z < 3.3 else [(-3.1, 3.1)] if z < 4.3 else [(-x, x) for x in [.78 * math.sqrt(max(.05, 1 - ((z - 5.05) / .95) ** 2))]]); H2 = .625; W = 17.; T = []
    def brick(u0, u1, z, h, near, ed=False):
        c = WHI * (R.uniform(.72, .88) if ed else R.uniform(.88, 1.0)); d = R.uniform(-.06, .06) + (R.uniform(-.34, .1) if ed else 0); put(block(((u0 + u1) / 2, .55 + d * .5, z + h / 2), ((u1 - u0) / 2 - .03, .55, h / 2 - .03), .07), c, "marble", .01)
    BOX = (-6., 6., 27.5, 40.)                                                  # big courses everywhere, small broken bricks only round the hole
    for r in range(38):
        z = r * 1.25; x = -W - (r % 2) * 1.5
        if z > 45.5: break
        while x < W - .02:
            l = R.uniform(2.6, 3.8); u0, u1 = max(x, -W), min(x + l, W); x += l
            if z + .1 < BOX[3] and z + 1.15 > BOX[2] and u1 > BOX[0] and u0 < BOX[1]:
                if u0 < BOX[0] - .3: brick(u0, BOX[0], z, 1.25, False)
                if u1 > BOX[1] + .3: brick(BOX[1], u1, z, 1.25, False)
                continue
            if u1 - u0 > .2: brick(u0, u1, z, 1.25, False)
    for r in range(int((40 - 27.5) / H2)):
        z = 27.5 + r * H2; C = [(a * k, b * k) for a, b in cut((z + H2 / 2 - zb) / k)]; E = [-6.] + [e for c in C for e in c] + [6.]
        for a, b in zip(E[::2], E[1::2]):
            x = a - (r % 2) * .7 * (a == -6.)
            while x < b - .02:
                l = R.uniform(1.5, 2.4); u0, u1 = max(x, a), min(x + l, b); x += l
                if u1 - u0 > .08: brick(u0, u1, z, H2, True, (u0 == a and a != -6.) or (u1 == b and b != 6.))
    for z, h in ((21, .5), (45.6, .7)): put(block((0, -.25, z), (W + .4, .6, h), .12), WHI, "marble")
    for x in (-15.2, -8.6, 8.6, 15.2): put(bx((x, -.7, 23), (.9, .8, 23), (0, 0, 0), .86), WHI * .96, "marble", .01)
    for x in (-11.9, 11.9): arch(x, 0, 28, 1.4, 6)
    crest(-W, W, 0, 46); [put(tube([(sx * k * a, -.02, zb + k * za), (sx * k * (a + .9), -.04, zb + k * (za + .5)), (sx * k * (a + 1.3), -.02, zb + k * (za + 1.5))], [.07, .05, .01], 5), SCH * .6, "stone") for sx in (-1, 1) for a, za in ((3.1, 4.2), (1.1, 2.6), (.8, 5.6), (1.8, .6))]; done(n)
def pal_bits(n):                                                                # bricks in the air, still turning
    for i in range(38): t = R.uniform(0, 1); p = np.array((R.normal(0, 1.6 + 2 * t), -1.5 - 13 * t, 33.5 - 9 * t * t + R.normal(0, 1.5))); v, q = block((0, 0, 0), (R.uniform(.25, .7), R.uniform(.2, .45), R.uniform(.15, .25)), .05); put((rot(v, R.uniform(-90, 90, 3)) + p, q), WHI * R.uniform(.75, 1), "marble")
    done(n)
MORE = dict(torn_gate=torn_gate, torn_rubble=torn_rubble, pal_window=pal_window, pal_hole=pal_hole, pal_bits=pal_bits)
for n in (A[1].split(",") if len(A) > 1 else MORE): MORE[n](n); panes(n) if G else None
json.dump(OUT, open(A[0], "w"))
