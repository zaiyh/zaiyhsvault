"""The parents' salon (F Class): family portrait with the son painted out, paint pot and brush, step ladder, settee, tea table, cake stand, cup, pot, clock, curtain, vase of flowers, fan.
blender -b -P scripts/blender/props/parents_kit.py -- <out.blend> [look.jpg]   Own origins, floor z 0 (portrait: bottom edge), front -Y. Ice blue, white, gold. No red."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); GOLD, WHITE, ICE, L = lin(206, 160, 66), lin(234, 232, 226), lin(150, 190, 216), []; SK, BL, BRN = lin(236, 200, 168), lin(214, 182, 134), lin(116, 74, 50)
def put(m, c): L.append((m[0], m[1], c))
def add(m, c, s=0, k=.08): L.append((m[0], m[1], metal(m[0], c, s, k)))
def done(name, mat="paint"): obj(name, L, mat); L.clear()
def curl(c, r, turns, a0, w, y, s=1, d=1, n=26): T = np.linspace(0, 1, n); return tube([(s * (c[0] + r * (1 - .86 * t) * math.cos(a0 + d * turns * 2 * np.pi * t)), y, c[1] + r * (1 - .86 * t) * math.sin(a0 + d * turns * 2 * np.pi * t)) for t in T], w * (1 - .45 * T), 7)
def flat(pts, y, t=.05): return skin([[(x, y + d, z) for x, z in pts] for d in (-t, t)])
def oval(cx, cz, rx, rz, n=28): return [(cx + rx * math.cos(a), cz + rz * math.sin(a)) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]
def sq(cx, cz, w, h, r=.08): return [(cx + sx * (w - r) + r * math.cos(a), cz + sz * (h - r) + r * math.sin(a)) for sx, sz, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in np.radians([a0, a0 + 45, a0 + 90])]
# PORTRAIT 6.4 x 7.4, painted flat in layers; Dad left, Mom right, the boy's place a thick pale patch with drips
put(block((0, .12, 3.7), (3.0, .05, 3.5), .01), lin(64, 84, 104)); put(flat(oval(0, 4.4, 2.5, 2.7), .06, .02), lin(86, 110, 132))
for s, suit, hair in ((-1, lin(188, 206, 226), BL), (1, lin(122, 172, 196), BL * .94)):
    x = s * 1.62; put(flat(sq(x, 1.95, .72, 1.5), .0), suit); [put(flat(sq(x + e * 1.0, 1.9, .3, 1.35), .02), suit * .86) for e in (-1, 1)]; put(flat(sq(x, 3.5, .5, .2), -.03), WHITE); put(flat(sq(x, 4.35, .6, .6, .24), -.02), SK)
    put(flat(oval(x, 4.92, .78, .42), -.06), hair); [put(flat(oval(x + e * .64, 4.5, .2, .5), -.05), hair) for e in (-1, 1)]
    if s > 0: put(flat(oval(x, 5.4, .36, .3), -.07), hair * .9)
    for e in (-1, 1): put(tube([(x + e * .22 + .1 * math.cos(a), -.09, 4.38 + .06 * math.sin(a)) for a in np.linspace(np.pi, 2 * np.pi, 8)], .022, 5), lin(50, 34, 28))
    put(tube([(x + .12 * math.cos(a), -.09, 4.14 + .06 * math.sin(a)) for a in np.linspace(np.pi, 2 * np.pi, 8)], .022, 5), lin(50, 34, 28)); add(lathe([(.02, -.04), (.15, -.04), (.15, .03), (.02, .04)], 16), GOLD); v, q, c = L.pop(); v = turn(v, 0, 90, (x - s * .36, -.08, 2.85)); L.append((v, q, c))
rg = np.random.RandomState(4); T = np.linspace(0, 2 * np.pi, 60, endpoint=False); rim = lambda k: [((.86 + .09 * math.sin(a * 5 + 1) + .05 * math.sin(a * 11)) * k * math.cos(a), 2.2 + (1.75 + .12 * math.sin(a * 7)) * k * math.sin(a)) for a in T]
m = skin([[(x, y, z) for x, z in rim(k)] for k, y in ((1, .02), (.98, -.08), (.8, -.11), (.5, -.1), (.2, -.12), (.01, -.11))], caps=False); pa = lin(206, 210, 206); L.append((m[0], m[1], pa * (.9 + .14 * np.sin(m[0][:, 0] * 26 + 2 * np.sin(m[0][:, 2] * 3)))[:, None]))
for x, a, b in ((-.55, .9, -.15), (-.2, .6, .1), (.22, .65, -.35), (.52, 1.0, .25)): put(tube([(x, -.08, a), (x + .01, -.1, (a + b) / 2), (x, -.1, b)], [.07, .05, .085], 8), pa)
for i, (x, h) in enumerate(((-.34, .3), (-.14, .46), (.08, .52), (.27, .38), (.42, .22))): put(tube([(x, -.05, 3.78), (x + .05, -.07, 3.9 + h * .5), (x + .15, -.06, 3.86 + h)], [.13, .09, .02], 7), BRN * (1 + .1 * (i % 2)))
for w, h, r, y, c in ((3.0, 3.5, .2, -.02, GOLD), (3.16, 3.66, .13, -.2, GOLD * 1.2), (2.86, 3.36, .06, -.1, GOLD * 1.3)): q = sq(0, 3.7, w, h, .12); add(tube([(x, y, z) for x, z in q + q[:1]], r, 8), c, 3)
for sx in (-1, 1):
    for z in (.1, 7.3): add(curl((2.7, z), .5, 1.4, 0, .13, -.24, sx, 1 if z > 3 else -1), GOLD * 1.15, 4); add(curl((3.15, z + (-.55 if z > 3 else .55)), .38, 1.3, 1.5, .1, -.24, sx), GOLD * 1.1, 4)
    add(curl((.55, 7.5), .36, 1.3, 2.6, .1, -.26, sx, -1), GOLD * 1.15, 5)
done("portrait")
# PAINT POT with dribbles, and the wide BRUSH lying across it; LADDER 5 high
add(lathe([(.02, 0), (.5, 0), (.56, .06), (.52, .1), (.54, .9), (.6, .95), (.56, 1.0), (.5, .95), (.48, .8), (.02, .8)], 28), lin(150, 156, 166), 6); put(lathe([(.02, .84), (.49, .84), (.49, .8), (.02, .8)], 24), pa)
for a, b in ((.3, .35), (.7, .6), (1.2, .2), (3.6, .5)): put(tube([(.57 * math.cos(a), .57 * math.sin(a), .97), (.585 * math.cos(a), .585 * math.sin(a), .97 - b * .5), (.58 * math.cos(a), .58 * math.sin(a), .97 - b)], [.07, .05, .08], 7), pa)
put(tube([(-.9, -.1, 1.2), (-.2, -.1, 1.08), (.25, -.1, 1.05)], [.06, .09, .1], 9), DARK * 1.3); add(block((.42, -.1, 1.04), (.16, .24, .07), .02), lin(160, 164, 172), 6); put(block((.72, -.1, 1.02), (.18, .22, .06), .03), pa); done("paint_pot")
for s in (-1, 1): put(tube([(s * 1.0, -.9, 0), (s * .7, -.05, 5)], .1, 8), OAK); put(tube([(s * 1.0, 1.0, 0), (s * .66, .1, 4.9)], .08, 8), OAK * .85)
for i in range(4): f = (i + 1) / 4.7; put(block((0, -.9 + .85 * f, 5 * f), (1.0 - .3 * f, .24, .06), .03), PALE)
put(block((0, 0, 5), (.8, .36, .08), .04), PALE); done("ladder")
# SETTEE 6 wide: carved gold frame, buttoned ice-blue back, two bolsters
add(block((0, 0, 1.5), (3.0, 1.15, .14), .06), GOLD, 7); put(block((0, -.05, 1.86), (2.8, 1.05, .26), .2), ICE)
for x in (-2.7, -.9, .9, 2.7): add(tube([(x, -.95, 1.45), (x, -1.12, 1.0), (x, -1.02, .5), (x, -1.14, .06)], [.17, .15, .08, .11], 9), GOLD, 7)
for x in (-2.7, 2.7): add(tube([(x, .95, 1.4), (x, 1.1, .05)], [.13, .09], 8), GOLD, 7)
X = np.linspace(-1, 1, 41); top = [(x * 2.8, 4.1 + .75 * math.cos(x * np.pi / 2) ** 2 - .25 * math.cos(x * np.pi * 2)) for x in X]; m = skin([[(x, y, z) for x, z in top] + [(2.8, y, 2.0), (-2.8, y, 2.0)] for y in (.85, 1.15)]); put(m, ICE * .95); add(tube([(-2.85, .98, 2)] + [(x, .98, z + .05) for x, z in top] + [(2.85, .98, 2)], .13, 8), GOLD, 8)
for i in range(3):
    for j in range(7 - i % 2): x = (-3 + j + (i % 2) * .5) * .78; add(lathe([(.01, -.09), (.08, -.05), (.08, .03), (.01, .05)], 9), GOLD * 1.2); v, q, c = L.pop(); L.append((turn(v, 0, 90, (x, .84, 2.5 + i * .6)), q, c))
for s in (-1, 1): add(tube([(s * 2.85, .9, 3.3), (s * 2.95, 0, 3.15), (s * 2.95, -.85, 3.0)], [.13, .16, .13], 8), GOLD, 8); add(curl((0, 0), .34, 1.5, 1.57, .12, 0), GOLD * 1.1); v, q, c = L.pop(); L.append((turn(v, 2, 90, (s * 2.95, -.95, 2.68)), q, c)); m = lathe([(.02, -.85), (.3, -.8), (.36, 0), (.3, .8), (.02, .85)], 20); put((turn(m[0], 0, 90, (s * 2.4, 0, 2.42)), m[1]), WHITE)
done("settee")
# TEA TABLE round 1.7, CAKE STAND, CUP with saucer, TEAPOT
add(lathe([(.1, 0), (.9, .04), (.8, .16), (.3, .3), (.16, .7), (.26, 1.2), (.14, 1.8), (.2, 2.3), (.5, 2.5), (1.7, 2.56), (1.78, 2.64), (1.7, 2.72), (.1, 2.72)], 40), WHITE, 9, .03); add(lathe([(1.7, 2.58), (1.8, 2.64), (1.7, 2.7)], 40), GOLD, 9); done("tea_table")
for r, z in ((.85, .5), (.6, 1.2), (.36, 1.8)):
    put(lathe([(.02, z), (r, z + .02), (r + .05, z + .08), (r, z + .07), (.02, z + .04)], 30), WHITE)
    for i in range(int(r * 11)): a = i * 2 * np.pi / int(r * 11); m = lathe([(.01, 0), (.13, 0), (.15, .1), (.11, .17), (.02, .24)], 10, ((r - .2) * math.cos(a), (r - .2) * math.sin(a), z + .05)); put(m, (lin(236, 222, 180), lin(160, 196, 220), lin(198, 176, 214))[i % 3])
add(lathe([(.3, 0), (.34, .03), (.1, .08), (.04, .2), (.04, 2.2), (.12, 2.3), (.03, 2.42)], 16), GOLD, 10); done("cake_stand")
put(lathe([(.02, .02), (.2, .02), (.42, .07), (.44, .1), (.2, .05), (.02, .05)], 26), WHITE); put(lathe([(.02, .06), (.14, .06), (.24, .2), (.29, .42), (.27, .42), (.22, .2), (.02, .12)], 24), ICE * 1.1); add(lathe([(.27, .4), (.3, .42), (.27, .44)], 24), GOLD); put(tube([(.27, 0, .36), (.42, 0, .33), (.4, 0, .2), (.24, 0, .17)], .03, 6), ICE * 1.1); put(lathe([(.02, .36), (.26, .36), (.02, .35)], 20), lin(126, 84, 50)); done("tea_cup")
put(lathe([(.02, 0), (.3, .0), (.34, .06), (.5, .3), (.52, .55), (.36, .8), (.2, .86), (.22, .9), (.14, 1.0), (.05, 1.04), (.09, 1.12), (.01, 1.2)], 30), ICE * 1.1); put(tube([(.46, 0, .35), (.75, 0, .5), (.92, 0, .85)], [.12, .08, .06], 9), ICE * 1.1); put(tube([(-.44, 0, .7), (-.8, 0, .74), (-.8, 0, .36), (-.48, 0, .28)], .05, 7), GOLD * 1.1); add(lathe([(.5, .4), (.53, .43), (.5, .46)], 28), GOLD); done("teapot")
# CLOCK 8 tall, CURTAIN 3 wide 11 tall tied in, VASE of white flowers, FAN open
add(block((0, 0, .5), (1.0, .6, .5), .1), WHITE, 11, .03); add(block((0, 0, 3.4), (.72, .45, 2.5), .06), WHITE, 11, .03); add(block((0, 0, 6.6), (1.0, .6, .9), .1), WHITE, 11, .03)
for z in (1.05, 5.75, 7.5): add(block((0, 0, z), (1.1, .7, .08), .04), GOLD, 12)
put(block((0, -.46, 3.4), (.5, .03, 2.1), .02), lin(44, 58, 78)); add(tube([(0, -.52, 5.2), (0, -.52, 2.6)], .03, 6), GOLD); add(lathe([(.01, -.04), (.3, -.03), (.3, .03), (.01, .04)], 20), GOLD); v, q, c = L.pop(); L.append((turn(v, 0, 90, (0, -.54, 2.4)), q, c))
for r, y, c in ((.72, -.6, GOLD), (.62, -.66, WHITE * 1.05)): m = lathe([(.01, -.03), (r, -.03), (r, .03), (.01, .03)], 32); put((turn(m[0], 0, 90, (0, y, 6.6)), m[1]), c)
for i in range(12): a = i * np.pi / 6; put(block((.5 * math.sin(a), -.7, 6.6 + .5 * math.cos(a)), (.03, .015, .05), .005), lin(40, 44, 60))
for a, l in ((.5, .42), (2.2, .3)): put(tube([(0, -.72, 6.6), (l * math.sin(a), -.72, 6.6 + l * math.cos(a))], .025, 5), lin(40, 44, 60))
for s in (-1, 1): add(curl((.62, 7.75), .36, 1.3, 2.4, .1, 0, s, -1), GOLD * 1.1)
done("tall_clock")
R = []
for z in np.linspace(11, 0, 34): k = 1 - .58 * math.exp(-((z - 4) / 1.5) ** 2) - (.2 if z < 4 else 0) * (1 - math.exp(-((z - 4) / 1.5) ** 2)); R.append([(-1.5 + (u + 1) * 1.5 * k, .24 * (.5 + .5 * k) * math.sin(u * 17), z) for u in np.linspace(-1, 1, 81)])
m = skin(R + [[(x, y + .08, z) for x, y, z in r] for r in R[::-1]], False, False); L.append((m[0], m[1], ICE * .8 * (.8 + .25 * np.clip(-m[0][:, 1] * 4, -1, 1))[:, None])); add(tube([(-1.55, 0, 4.1), (-1.0, -.35, 4.0), (-.3, -.25, 4.15), (-.2, .1, 4.3)], .1, 8), GOLD); done("curtain_side")
add(lathe([(.02, 0), (.36, 0), (.4, .08), (.2, .2), (.3, .5), (.5, 1.0), (.46, 1.4), (.24, 1.7), (.34, 1.9), (.28, 1.88), (.02, 1.6)], 28), WHITE, 13, .03)
for i in range(17):
    a, r = i * 2.4, .16 + .05 * i ** .9; x, y, z = r * math.cos(a), r * math.sin(a), 3.15 - .9 * r * r + .1 * (i % 3); put(tube([(0, 0, 1.7), (x * .5, y * .5, 2.3), (x, y, z)], .025, 5), lin(96, 132, 86)); put(lathe([(.02, -.1), (.16, -.03), (.24, .1), (.16, .09), (.1, .17), (.02, .15)], 9, (x, y, z)), WHITE * (1.05 if i % 2 else .93)); [put(lathe([(.01, -.05), (.06, 0), (.01, .05)], 6, (x, y, z + .17)), lin(236, 206, 110))]
done("flower_vase")
n = 13; R = [[(r * math.sin(a), .05 * (-1) ** i, r * math.cos(a)) for i, a in enumerate(np.linspace(-1.25, 1.25, 2 * n + 1))] for r in (.35, .8, 1.25)]; put(skin(R + [[(x, y + .02, z) for x, y, z in r] for r in R[::-1]], False, False), WHITE)
for a in np.linspace(-1.25, 1.25, n): add(tube([(0, -.04, 0), (1.27 * math.sin(a), -.06, 1.27 * math.cos(a))], .02, 5), GOLD)
done("fan"); P.save(A[0])
if len(A) > 1:
    keep = dict(portrait=(-7, 2, .6), ladder=(-2, 1, 0), paint_pot=(-3.2, -3, 0), settee=(2.6, 1, 0), tea_table=(-.2, -3, 0), cake_stand=(-.6, -3, 2.72), tea_cup=(.7, -3.6, 2.72), teapot=(.6, -2.6, 2.72), tall_clock=(7, 1, 0), curtain_side=(9.8, 1, 0), flower_vase=(3.2, -3, 0), fan=(5.2, -3, .6))
    for o in bpy.data.objects:
        if o.name in keep: o.location = keep[o.name]
    look(A[1], (1, 0, 3.6), 30, yaw=-3, pitch=9, lens=42, size=(1500, 760), sun=.35)
