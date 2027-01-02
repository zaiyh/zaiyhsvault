"""The stable yard and the dungeon gate (F Class). gate_frame (stone arch with iron teeth, 36 wide, 52 high), gate_door_L / gate_door_R (own hinge side at x -12 / 12, closed they meet at x 0), gate_cliff (rock wall with a tunnel behind the gate),
gate_chain, warning_post, hay_bale, bucket, hen, trough, pitchfork, cart_wheel, helmet, old_collar, old_shoe, old_lamp, stick (BARON'S STICK), name_list, wash_sheet, wash_shirt, wash_trousers, straw.
blender -b -P scripts/blender/props/yard_kit.py -- <out.blend> [look.jpg]   Floor z 0, front -Y. No violet, no orange, no red."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); L = []; rg = np.random.RandomState(7)
BLK, EDGE, STN, STRAW, WD, SOOT = lin(44, 48, 56), lin(92, 98, 110), lin(112, 116, 124), lin(214, 176, 96), lin(132, 92, 60), lin(24, 22, 22)
def put(m, c): L.append((m[0], m[1], c))
def add(m, c, s=0, k=.08): L.append((m[0], m[1], metal(m[0], c, s, k)))
def front(m, at): return turn(m[0], 0, 90, at), m[1]
def done(name, mat="paint"): obj(name, L, mat); L.clear()
def flat(pts, y, t=.05): return skin([[(x, y + d, z) for x, z in pts] for d in (-t, t)])
# FRAME: two piers of uneven blocks, an arch of wedge stones, iron teeth hanging in the opening, lamps' hooks
for s in (-1, 1):
    z = 0
    for i in range(10):
        h = 3.4 + rg.uniform(-.3, .3); w = 3.1 + rg.uniform(-.25, .3); j = rg.uniform(-.2, .2); put(block((s * (15.2 + j), 0, z + h / 2), (w, 2.5 + rg.uniform(-.2, .25), h / 2 - .06), .22), STN * rg.uniform(.78, 1.12)); z += h
    put(block((s * 15.2, -.2, .9), (3.9, 3.2, .9), .25), STN * .8); put(block((s * 15.2, -.2, 34.2), (3.8, 3.1, .6), .2), STN * 1.15)
N = 15
for i in range(N):
    a0, a1 = [np.pi * (i + d) / N for d in (.02, .98)]; r0, r1 = 11.9, 17.6 + (1.8 if i == N // 2 else .5 * (i % 2)); T = np.linspace(a0, a1, 4); q = [(r0 * math.cos(a), 34.6 + r0 * math.sin(a)) for a in T] + [(r1 * math.cos(a), 34.6 + r1 * math.sin(a)) for a in T[::-1]]
    m = skin([[(x * k, y, 34.6 + (z - 34.6) * k) for x, z in q] for y, k in ((-2.9, 1), (2.6, 1))]); put(m, STN * rg.uniform(.8, 1.12))
done("gate_frame")
add(tube([(11.6 * math.cos(a), -3.0, 34.6 + 11.6 * math.sin(a)) for a in np.linspace(.02, np.pi - .02, 30)], .5, 8), EDGE, 3)
for i in range(13):
    x = -10.2 + i * 1.7; top = 34.6 + math.sqrt(max(0, 11.5 ** 2 - x * x)); l = 4.6 if i % 2 else 6.2; put(tube([(x, -3.0, top), (x, -3.0, top - l * .6), (x, -3.05, top - l)], [.42, .36, .04], 7), BLK * 1.25)
done("gate_teeth", "metal")
# DOORS: iron plates, riveted bands, ribs, ring, rust runs
for nm, s in (("gate_door_L", -1), ("gate_door_R", 1)):
    out = [(s * .08, .2), (s * 11.8, .2), (s * 11.8, 34.6)] + [(s * 11.8 * math.cos(a), 34.6 + 11.8 * math.sin(a)) for a in np.linspace(.08, np.pi / 2 - .01, 14)]
    m = flat(out, 0, .6); put(m, BLK)
    for z in (2.2, 9.4, 16.6, 23.8, 31, 38.2):
        w = 11.7 if z <= 34.6 else math.sqrt(11.7 ** 2 - (z - 34.6) ** 2); add(block((s * w / 2, -.78, z), (w / 2 - .1, .24, .75), .1), EDGE * .8, int(z))
        for k in range(int(w // 1.9)): put(front(lathe([(.01, .3), (.2, .24), (.34, 0), (.01, 0)], 9), (s * (1.3 + k * 1.95), -1.0, z)), EDGE * 1.15)
    for x in (.55, 4.4, 8.2, 11.3): h = (34.6 + math.sqrt(max(0, 11.7 ** 2 - x * x))); add(block((s * x, -.7, h / 2), (.34, .18, h / 2 - .4), .08), EDGE * .62, int(x))
    add(tube([(s * 2.6 + 1.15 * math.cos(a), -1.5 + .2 * math.sin(a), 15.2 + 1.15 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 22)], .2, 8), EDGE * 1.3, 2); put(front(lathe([(.01, .5), (.4, .45), (.7, 0), (.01, 0)], 14), (s * 2.6, -1.0, 16.6)), EDGE)
    for i in range(9): x, z, l = s * rg.uniform(.9, 11), rg.choice([8.6, 15.8, 23, 30.2]), rg.uniform(1.2, 4); put(flat([(x - .16, z), (x + .16, z), (x + .05, z - l), (x - .05, z - l)], -.62, .02), lin(86, 70, 62))
    done(nm, "metal")
# CLIFF: one rock skin with a tunnel where the gate is
X, Z = np.linspace(-92, 92, 62), np.linspace(-2, 92, 34); ring = []
for z in Z:
    row = []
    for x in X:
        hole = abs(x) < 13 and z < 47; e = math.sin(x * .21 + z * .13) * 2.2 + math.sin(x * .47 - z * .31) * 1.4 + rg.uniform(-1.5, 1.5); row.append((x + rg.uniform(-.9, .9) * (not hole), 46 if hole else 2.4 + abs(e) * .9 - 3.5 * max(0, abs(x) - 30) / 30 + z * .1, z + rg.uniform(-.8, .8) * (not hole)))
    ring.append(row)
m = skin(ring + [[(x, y + 5, z) for x, y, z in r] for r in ring[::-1]], False, False); k = (STN * .72)[None, :] * (.86 + .1 * np.sin(m[0][:, 0] * .5 + m[0][:, 2] * .9) + rg.uniform(-.1, .14, len(m[0])))[:, None]; L.append((m[0], m[1], k)); done("gate_cliff")
# CHAIN swag 11 long, WARNING POST with a boot-sized skull plate, no letters
for i in range(20): t = i / 19; x = -5.5 + 11 * t; z = -2.4 * (1 - (2 * t - 1) ** 2); th = np.linspace(0, 2 * np.pi, 12); f = i % 2; put(tube([(x + .42 * math.cos(a), (.26 * math.sin(a)) * f, z + (.26 * math.sin(a)) * (1 - f)) for a in th], .1, 6), EDGE)
done("gate_chain", "metal")
for i in range(24): z = -.3 - i * .62; th = np.linspace(0, 2 * np.pi, 12); f = i % 2; put(tube([(.27 * math.cos(a) * f, .27 * math.cos(a) * (1 - f), z + .42 * math.sin(a)) for a in th], .105, 6), EDGE)
put(lathe([(.02, -16.6), (.3, -16.4), (.42, -15.9), (.3, -15.3), (.08, -15.1)], 12), EDGE * .8); done("chain_v", "metal")
put(tube([(0, 0, 0), (.06, 0, 2.5), (0, 0, 5.4)], [.3, .24, .2], 9), WD * .8); put(block((0, -.3, 4.3), (1.5, .12, .95), .06), WD * 1.15); put(block((.1, -.3, 2.95), (1.2, .1, .35), .05), WD)
put(flat([(.55 * math.cos(a), 4.45 + .5 * math.sin(a)) for a in np.linspace(-.5, np.pi + .5, 16)] + [(-.32, 3.85), (.32, 3.85)], -.46, .04), lin(226, 220, 204)); [put(flat([(s * .22 + .14 * math.cos(a), 4.42 + .16 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 10)], -.53, .02), SOOT) for s in (-1, 1)]; [put(block((x, -.52, 3.95), (.03, .02, .12), .005), SOOT) for x in (-.15, 0, .15)]
done("warning_post")
# YARD THINGS
put(block((0, 0, .95), (1.6, .95, .93), .16), STRAW)
for i in range(150): f = rg.randint(3); x, y, z = rg.uniform(-1.55, 1.55), rg.uniform(-.9, .9), rg.uniform(.08, 1.85); p = ((x, -.97, z), (x, y, 1.9), (1.62 * rg.choice([-1, 1]), y, z))[f]; d = rg.uniform(-.3, .3, 3); put(tube([p, tuple(np.array(p) + d * (.9, .25, .5))], .025, 4), STRAW * rg.uniform(.75, 1.25))
for x in (-.75, .75): put(tube([(x, -1.0, .05), (x, -1.0, 1.9), (x, 1.0, 1.9), (x, 1.0, .05)], .05, 6), WD * .7)
done("hay_bale")
put(lathe([(.02, .05), (.5, .05), (.52, 0), (.72, 1.25), (.76, 1.28), (.7, 1.3), (.66, 1.2), (.48, .15), (.02, .15)], 20), WD * 1.1); [add(lathe([(r, z - .06), (r + .05, z), (r, z + .06)], 20), EDGE, 2) for r, z in ((.58, .3), (.69, .95))]; put(tube([(.72 * math.cos(a), 0, 1.25 + .75 * math.sin(a)) for a in np.linspace(0, np.pi, 12)], .045, 6), EDGE); done("bucket")
m = lathe([(.01, -.62), (.3, -.5), (.46, -.1), (.42, .25), (.2, .5), (.01, .56)], 16); v = turn(m[0], 0, 78, (0, 0, .85)); put((v, m[1]), lin(238, 228, 206)); put(tube([(0, -.35, 1.0), (0, -.55, 1.4), (0, -.6, 1.65)], [.26, .17, .16], 9), lin(238, 228, 206)); put(tube([(0, -.72, 1.62), (0, -.95, 1.55)], [.08, .01], 6), STRAW); [put(lathe([(.01, -.1), (.08, 0), (.01, .1)], 7, (0, -.66 + i * .09, 1.84 - abs(i - 1) * .04)), lin(196, 120, 96)) for i in range(3)]
[put(lathe([(.01, -.03), (.035, 0), (.01, .03)], 6, (s * .15, -.66, 1.68)), SOOT) for s in (-1, 1)]; [put(tube([(0, .4, .95), (x, .8, 1.35), (x * 1.6, .85, 1.65)], [.16, .12, .03], 6), lin(214, 196, 164)) for x in (-.14, 0, .14)]; [put(tube([(s * .16, 0, .5), (s * .16, .02, .05), (s * .16, -.25, .03)], .035, 5), STRAW * .9) for s in (-1, 1)]; done("hen")
put(block((0, 0, .7), (2.4, .8, .12), .05), WD); [put(block((0, s * .8, 1.1), (2.5, .1, .5), .05), WD * 1.1) for s in (-1, 1)]; [put(block((s * 2.4, 0, 1.0), (.12, .85, .62), .05), WD * .9) for s in (-1, 1)]; [put(block((s * 1.9, 0, .32), (.16, .7, .32), .05), WD * .75) for s in (-1, 1)]; put(block((0, 0, 1.3), (2.28, .7, .03), .01), lin(120, 160, 176)); done("trough")
put(tube([(0, 0, 0), (0, 0, 4.4)], .08, 7), PALE); add(tube([(-.5, 0, 4.7), (-.4, 0, 4.45), (.4, 0, 4.45), (.5, 0, 4.7)], .06, 6), EDGE); [add(tube([(x, 0, 4.5), (x, -.1, 5.1), (x, 0, 5.75)], [.055, .05, .015], 6), EDGE) for x in (-.5, 0, .5)]; done("pitchfork")
T = np.linspace(0, 2 * np.pi, 33); put(tube([(1.6 * math.cos(a), 0, 1.75 + 1.6 * math.sin(a)) for a in T], .17, 8), WD); add(tube([(1.75 * math.cos(a), 0, 1.75 + 1.75 * math.sin(a)) for a in T], .07, 6), EDGE); [put(tube([(.2 * math.cos(a), 0, 1.75 + .2 * math.sin(a)), (1.55 * math.cos(a), 0, 1.75 + 1.55 * math.sin(a))], .08, 6), WD * 1.15) for a in np.arange(8) * np.pi / 4]; put(front(lathe([(.01, .3), (.2, .28), (.3, .1), (.3, -.25), (.01, -.3)], 14), (0, 0, 1.75)), WD * .8); done("cart_wheel")
add(lathe([(.72, 0), (.8, .05), (.76, .5), (.66, .95), (.4, 1.25), (.02, 1.36), (.02, 1.3), (.38, 1.18), (.6, .9), (.7, .5), (.7, .05)], 22), STEEL * .8, 4, .12); add(block((0, -.76, .5), (.09, .06, .5), .03), STEEL * .6); add(lathe([(.79, .28), (.84, .34), (.79, .4)], 22), STEEL * .55); done("helmet", "metal")
put(tube([(.55 * math.cos(a), .5 * math.sin(a), 0) for a in np.linspace(0, 2 * np.pi, 24)], .11, 7), lin(120, 78, 58)); add(front(lathe([(.01, .04), (.2, .03), (.2, -.03), (.01, -.04)], 14), (0, -.56, -.24)), BRASS); done("old_collar")
put(skin([[(w * math.cos(a), y + d * math.sin(a), z) for a in np.linspace(0, 2 * np.pi, 14, endpoint=False)] for z, w, y, d in ((0, .3, -.15, .62), (.1, .32, -.15, .64), (.28, .28, -.08, .55), (.42, .24, .12, .33), (.75, .25, .16, .3))]), lin(150, 112, 84)); put(block((0, -.15, .03), (.3, .6, .05), .03), SOOT * 2); done("old_shoe")
add(lathe([(.35, 0), (.42, .05), (.36, .14), (.3, .16)], 8), EDGE); put(lathe([(.02, .16), (.28, .18), (.33, .5), (.26, .85), (.02, .87)], 12), lin(176, 196, 206)); [add(tube([(.36 * math.cos(a), .36 * math.sin(a), .1), (.38 * math.cos(a), .38 * math.sin(a), .5), (.3 * math.cos(a), .3 * math.sin(a), .92)], .035, 5), EDGE) for a in np.arange(4) * np.pi / 2 + .78]; add(lathe([(.02, 1.25), (.1, 1.15), (.4, .92), (.34, .88), (.02, .9)], 8), EDGE); add(tube([(.16 * math.cos(a), 0, 1.36 + .16 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 12)], .03, 5), EDGE); done("old_lamp")
put(tube([(-1.7, 0, .16), (-.9, .05, .24), (0, 0, .17), (.9, -.06, .26), (1.75, 0, .2)], [.1, .15, .14, .15, .09], 9), WD * 1.25); put(tube([(.5, -.02, .22), (.85, -.1, .55), (1.0, -.12, .85)], [.09, .06, .035], 7), WD * 1.15); [put(lathe([(.14, -.03), (.165, 0), (.14, .03)], 9, (0, 0, 0)), PALE * 1.1) for _ in ()]; [put(block((x, -.13, .22), (.05, .03, .07), .015), PALE * 1.15) for x in (-.75, -.55, -.3)]; done("stick")
put(block((0, 0, 1.3), (1.0, .05, 1.3), .03), lin(236, 222, 186)); [put(tube([(-.66, -.07, z), (-.2, -.075, z + .04), (.1, -.07, z - .02), (w, -.07, z + .02)], .035, 5), lin(46, 40, 44)) for z, w in ((2.2, .6), (1.78, .45), (1.36, .68))]; put(flat([(.0 + (.5 + .09 * math.sin(a * 5)) * math.cos(a), .84 + (.24 + .05 * math.sin(a * 4)) * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 30, endpoint=False)], -.06, .015), lin(112, 78, 52)); [put(tube([(s, -.02, 2.62), (s, -.1, 2.5)], .06, 6), WD) for s in (-.8, .8)]; done("name_list")
# WASHING on the line (hangs from z 0, pegs on top) and a STRAW patch. The burn marks are pictures of the real Toby (scorch_photo.py), not models
def cloth(edge, H, c, seed, n=26, m=18, x0=0):
    F = []
    for i in range(m + 1):
        z = -H * i / m; l, r_ = edge(-z); F.append([(x0 + l + (r_ - l) * u + .05 * math.sin(z * 2 + seed), (.05 + .09 * i / m) * math.sin((l + (r_ - l) * u) * 6.5 + seed + z * .5) + .05 * math.sin(z * 2.3 + seed), z - .13 * math.sin(np.pi * u) * (1 - i / m) + .05 * math.sin(u * 9 + seed) * i / m) for u in np.linspace(0, 1, n)])
    k = skin(F + [[(x, y + .035, z) for x, y, z in f] for f in F[::-1]], False, False); put(k, c)
def peg(x): put(block((x, 0, .02), (.05, .07, .17), .02), PALE)
cloth(lambda d: (-1.25, 1.25), 2.9, lin(232, 228, 214), 1); peg(-1.15); peg(1.15); [put(block((x, -.0, -2.72), (.02, .17, .1), .01), lin(150, 168, 186)) for x in ()]; done("wash_sheet")
cloth(lambda d: (-1.75 + .25 * d, 1.75 - .25 * d) if d < .8 else (-.95, .95), 2.3, lin(150, 170, 186), 2.3, 34, 24); peg(-.8); peg(.8); [put(lathe([(.01, -.05), (.05, 0), (.01, .05)], 7, (0, -.13, z)), PALE * 1.1) for z in (-.5, -.95, -1.4, -1.85)]; done("wash_shirt")
cloth(lambda d: (-.85, .85), .75, lin(150, 124, 92), 4, 24, 6); [cloth(lambda d, s=s: (-.4 - .0 * d, .4), 1.75, lin(150, 124, 92), 4 + s, 14, 12, s * .46) for s in ()]
for s in (-1, 1):
    k0 = len(L); cloth(lambda d: (-.41, .41), 1.7, lin(150, 124, 92), 4 + s, 14, 12, s * .45); v, q, c = L.pop(); L.append((v + np.array([0, 0, -.68]), q, c))
put(block((.45, -.14, -1.7), (.22, .02, .24), .02), lin(196, 170, 124)); peg(-.7); peg(.7); done("wash_trousers")
for i in range(210): r, a, y = 1.7 * rg.uniform(0, 1) ** .7, rg.uniform(0, 6.3), rg.uniform(0, 3.2); l = rg.uniform(.15, .42); x, w, z = r * math.cos(a), r * math.sin(a), .03 + .16 * max(0, 1 - r / 1.2) * rg.uniform(.2, 1); put(tube([(x - l * math.cos(y), w - l * math.sin(y), z), (x + l * .1, w, z + .03), (x + l * math.cos(y), w + l * math.sin(y), z)], .016, 3), STRAW * rg.uniform(.75, 1.25))
done("straw")
P.save(A[0])
if len(A) > 1:
    keep = dict(gate_frame=(0, 60, 0), gate_teeth=(0, 60, 0), gate_door_L=(0, 60, 0), gate_door_R=(0, 60, 0), gate_cliff=(0, 62, 0), gate_chain=(-12, 30, 9), warning_post=(-7.5, 2, 0), hay_bale=(-4.3, 0, 0), hen=(-1.9, -1, 0), bucket=(-.4, 0, 0), trough=(2.9, 1, 0), pitchfork=(-6, 1, 0), cart_wheel=(6.8, 1, 0), helmet=(-3.5, -3.5, 0), old_collar=(-1.6, -3.5, .4), old_shoe=(0, -3.5, 0), old_lamp=(1.3, -3.5, 0), stick=(3.8, -3.5, 0), name_list=(6.6, -3, 0), wash_sheet=(-13, 6, 6), wash_shirt=(-9, 6, 6), wash_trousers=(10, 6, 6), straw=(0, -6, 0))
    for o in bpy.data.objects:
        if o.name in keep: o.location = keep[o.name]
    look(A[1], (0, 0, 9), 46, yaw=0, pitch=7, lens=38, size=(1400, 1000), sun=2.2)
