"""The mirror chapel (F Class): cradle, gold cradle, swaddled baby, letter ribbon, lectern with ledger, quill, badge tray, bell, candle stand, queue post and rope, ceiling rib, letter board.
blender -b -P scripts/blender/props/chapel_kit.py -- <out.blend> [look.jpg]   Each on its own origin, floor z 0, front -Y. Nothing red, nothing orange."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); GOLD, WHITE, L = lin(206, 160, 66), lin(226, 230, 238), []; SIL, NAVY, ASH, STONE = lin(176, 184, 198), lin(58, 74, 112), lin(104, 92, 92), lin(128, 138, 162)
def put(m, c): L.append((m[0], m[1], c))
def add(m, c, s=0, k=.08): L.append((m[0], m[1], metal(m[0], c, s, k)))
def done(name, mat="paint"): obj(name, L, mat, out=True); L.clear()
def curl(c, r, turns, a0, w, y, s=1, d=1, n=26): T = np.linspace(0, 1, n); return tube([(s * (c[0] + r * (1 - .86 * t) * math.cos(a0 + d * turns * 2 * np.pi * t)), y, c[1] + r * (1 - .86 * t) * math.sin(a0 + d * turns * 2 * np.pi * t)) for t in T], w * (1 - .45 * T), 7)
# CRADLE, 3.2 long (along y), 2 wide, on rockers; head end at +y with a hood. Slats, turned corner posts, carved ends
def cradle(name, wood, trim, cloth, mat, hood=True):
    for y in (-1.25, 1.25):
        add(tube([(1.25 * math.sin(a), y, 1.55 - 1.45 * math.cos(a)) for a in np.linspace(-.95, .95, 17)], .1, 8), wood, 1)
        for s in (-1, 1): add(curl((1.22, .86), .2, 1.2, -1.2, .07, y, s), trim, 2)
        for s in (-1, 1): add(lathe([(.02, .35), (.11, .4), (.08, .6), (.13, .8), (.08, 1.0), (.1, 1.7), (.15, 1.8), (.09, 1.9), (.14, 2.05), (.1, 2.2), (.02, 2.26)], 14, (s * .92, y, 0)), trim, 3)
        add(block((0, y, 1.15), (.86, .06, .34), .04), wood, 4); add(block((0, y, 1.56), (.92, .09, .07), .03), trim, 5)
    for s in (-1, 1):
        for z in (.78, 1.56): add(block((s * .92, 0, z), (.07, 1.22, .07), .03), trim, 6)
        for i in range(9): add(tube([(s * .92, -1.0 + i * .25, .8), (s * .92, -1.0 + i * .25, 1.54)], .04, 7), wood, 7)
    add(block((0, 0, .76), (.88, 1.2, .05), .02), wood, 8)
    m = block((0, 0, 1.0), (.8, 1.14, .2), .14); put(m, cloth)
    A_ = np.linspace(0, np.pi, 19)
    if hood: m = skin([[(.95 * math.cos(a) * k, y, 1.6 + 1.05 * math.sin(a) * k) for a in A_] + [(.88 * math.cos(a) * k, y, 1.6 + .98 * math.sin(a) * k) for a in A_[::-1]] for y, k in ((.2, 1), (.6, 1.02), (1.0, 1.0), (1.3, .9))]); put(m, cloth * .9); add(tube([(.97 * math.cos(a), .2, 1.6 + 1.07 * math.sin(a)) for a in A_], .07, 8), trim, 9)
    U = np.linspace(0, 2 * np.pi, 73); m = skin([[((1.05 + .05 * math.sin(u * 18) * z_) * np.sign(math.cos(u)) * abs(math.cos(u)) ** .35, (1.4 + .05 * math.sin(u * 18) * z_) * np.sign(math.sin(u)) * abs(math.sin(u)) ** .35, 1.52 - .42 * z_) for u in U[:-1]] for z_ in (0, .5, 1)], caps=False); put(m, cloth)
    done(name, mat)
cradle("cradle", ASH, SIL * .8, WHITE * .95, "paint"); cradle("cradle_gold", GOLD * .8, GOLD * 1.15, lin(120, 148, 196), "silver"); cradle("cradle_open", ASH, SIL * .8, WHITE * .95, "paint", False)
# BABY: big Roblox head, sleeping, in a wrapped blanket with a knot; lies with its head toward +y, face up (z)
SK = lin(238, 196, 160); m = lathe([(.02, -.44), (.36, -.44), (.48, -.3), (.5, 0), (.48, .3), (.36, .44), (.02, .44)], 32); L.append((m[0] + np.array([0, .52, .5]), m[1], SK))
m = tube([(0, .2, .42), (0, -.1, .44), (0, -.6, .4), (0, -1.0, .32), (0, -1.16, .28)], [.5, .56, .48, .3, .1], 20); v = m[0]; v += (.03 * np.sin(v[:, 1] * 16 + v[:, 0] * 5))[:, None] * np.array([1, 0, 1]); L.append((v, m[1], WHITE * (.86 + .14 * np.sin(v[:, 1] * 16 + v[:, 0] * 5))[:, None]))
m = tube([(.56 * math.cos(t), .52 + .5 * math.sin(t) * .96, .36) for t in np.linspace(-.5, np.pi + .5, 24)], .13, 9); put(m, WHITE)
for s in (-1, 1): m = lathe([(.01, .03), (.06, .025), (.075, 0), (.01, -.01)], 16); put((m[0] * (1, 1.35, 1) + np.array([s * .17, .6, .945]), m[1]), lin(40, 28, 26)); put(tube([(s * .0, -.35, .98), (s * .18, -.42, 1.06), (s * .28, -.36, .98), (s * .12, -.3, .96)], .05, 7), lin(150, 176, 214))
put(tube([(.13 * math.cos(t), .42 + .1 * math.sin(t), .955) for t in np.linspace(np.pi * 1.05, np.pi * 1.95, 13)], .024, 6), lin(40, 28, 26)); put(tube([(0, .86, .84), (.08, .95, .96), (0, .98, 1.02), (-.05, .92, 1.0)], [.05, .04, .03, .01], 7), lin(112, 72, 44)); done("baby")
# RIBBON: 1 wide, 6 long, twisting, forked end, gold rod; hangs from z 0. A badge goes on it in Studio
Z = np.linspace(0, 1, 40); R = []
for z in Z: a = .28 * math.sin(z * 5) * z; w = .5; R.append([(x * math.cos(a), .18 * math.sin(z * 6) * z + x * math.sin(a), -6 * z - (.5 * abs(x) / .5 if z > .985 else 0)) for x in (-w, -w * .84, 0, w * .84, w)])
m = skin(R + [[(x, y + .03, z) for x, y, z in r] for r in R[::-1]], False, False); k = np.arange(len(m[0])) % 5; L.append((m[0], m[1], np.where(((k == 0) | (k == 4))[:, None], SIL, NAVY * 1.25))); add(tube([(-.7, 0, .03), (.7, 0, .03)], .06, 8), SIL, 11); done("ribbon")
# LECTERN with an open ledger and a quill, 4.4 high, reader stands behind (+y)
add(lathe([(.1, 0), (1.0, .02), (1.05, .2), (.8, .3), (.5, .42), (.3, .7), (.38, 1.1), (.26, 1.5), (.22, 2.6), (.34, 2.9), (.26, 3.1), (.5, 3.4), (.1, 3.45)], 26), ASH * 1.1, 12)
def tilt(m): return turn(m[0], 0, 22, (0, 0, 3.75)), m[1]
add(tilt(block((0, 0, 0), (1.25, .95, .08), .04)), ASH * 1.1, 13); add(tilt(block((0, .92, .1), (1.25, .07, .14), .04)), SIL, 14)
X = np.linspace(-1, 1, 41); H_ = lambda x: .16 + .17 * abs(x) ** .4 * (1 - .35 * abs(x)); m = tilt(skin([[(x * 1.05, y, H_(x)) for x in X] + [(x * 1.05, y, .1) for x in X[::-1]] for y in (-.72, .72)])); put(m, lin(232, 224, 204)); put(tilt(block((0, 0, .1), (1.12, .78, .035), .02)), NAVY)
for s in (-1, 1):
    for i in range(7): w = (.34 if i % 3 else .24); x0 = s * .52; put(tilt(tube([(x0 - w, .52 - i * .17, H_(.5) + .03), (x0 + w, .52 - i * .17, H_(.5) + .03)], .014, 4)), lin(60, 60, 84))
q = [(.5, -.1, 4.2), (.75, .05, 4.7), (.98, .1, 5.3), (1.05, .08, 5.9)]; put(tube(q, [.02, .03, .025, .01], 6), WHITE)
m = skin([[(p[0] - w * .6, p[1], p[2] - w * .5), (p[0], p[1] - .02, p[2]), (p[0] + w, p[1], p[2] - w * .25), (p[0], p[1] + .02, p[2])] for p, w in zip([(.66, 0, 4.5), (.78, .06, 4.8), (.95, .1, 5.2), (1.03, .09, 5.6), (1.06, .08, 6.0)], (.02, .2, .26, .2, .02))]); put(m, WHITE); done("lectern")
# TRAY for spare badges on a slim leg; BELL on a wall bracket (wall at y 0); CANDLE STAND 6 high, flame apart; QUEUE POST and 4-long ROPE
add(lathe([(.1, 0), (.7, .02), (.6, .12), (.14, .3), (.1, 1.4), (.16, 1.6), (.1, 1.8), (.1, 2.7), (1.0, 2.8), (1.1, 2.95), (1.02, 2.95), (.9, 2.87), (.1, 2.87)], 30), SIL, 15); done("tray", "silver")
add(block((0, -.06, 0), (.3, .07, .6), .05), IRON, 16); add(tube([(0, 0, .35), (0, -.8, .55), (0, -1.5, .4)], .08, 8), IRON, 17); add(curl((-.0, 0), .01, 1, 0, .01, 0), IRON, 17); add(lathe([(.03, .3), (.1, .25), (.2, .1), (.3, -.1), (.36, -.5), (.55, -.85), (.62, -.95), (.55, -.95), (.3, -.5), (.05, -.1)], 30, (0, -1.5, 0)), SIL, 18); put(lathe([(.02, -.7), (.12, -.95), (.1, -1.08), (.02, -1.12)], 12, (0, -1.5, 0)), IRON); done("chapel_bell", "silver")
add(lathe([(.1, 0), (.85, .02), (.8, .15), (.3, .3), (.14, .6), (.2, .9), (.1, 1.2), (.1, 3), (.2, 3.15), (.1, 3.3), (.1, 4.6), (.45, 4.8), (.5, 4.9), (.1, 4.92)], 24), SIL, 19); put(lathe([(.05, 4.9), (.2, 4.9), (.2, 5.9), (.16, 5.98), (.05, 5.94)], 14), lin(226, 226, 236)); put(tube([(.19, 0, 5.9), (.23, .02, 5.5), (.22, .03, 5.2)], [.05, .05, .07], 7), lin(226, 226, 236)); done("candle_stand", "silver")
put(lathe([(.02, 5.98), (.1, 6.12), (.08, 6.3), (.005, 6.6)], 10), lin(214, 226, 255)); done("candle_stand_flame", "glow")
add(lathe([(.1, 0), (.55, .02), (.5, .14), (.14, .24), (.09, .5), (.09, 2.5), (.2, 2.6), (.24, 2.8), (.14, 3.0), (.02, 3.04)], 22), SIL, 20); done("queue_post", "silver")
T = np.linspace(-2, 2, 50); c = [(x, 0, 2.55 - .62 * (1 - (x / 2) ** 2)) for x in T]
for j in range(3): m = tube([(x, y + .06 * math.sin(i * .8 + j * 2.1), z + .06 * math.cos(i * .8 + j * 2.1)) for i, (x, y, z) in enumerate(c)], .065, 6); put(m, NAVY * (1.2 + .15 * j))
done("queue_rope")
# RIB: half of a pointed arch, from the wall foot (x 9) to the middle (x 0), 22 high, with a shaft cluster and a carved stop
h0, W_ = 11, 9; arc_ = [(9, 0, z) for z in (0, 3, 6, 9)] + [(-3.1 + 12.1 * math.cos(a), 0, h0 + 11.0 * math.sin(a) / math.sin(1.31)) for a in np.linspace(0, 1.31, 18)]
for dx, dy, r in ((-.45, 0, .32), (-.15, -.34, .24), (-.15, .34, .24)): put(tube([(x + dx, dy, z) for x, _, z in arc_], r, 10), STONE * (1.1 if r > .3 else .92))
for z in (1.1, 10.4): add(lathe([(.1, z - .3), (.85, z - .25), (.95, z), (.85, z + .25), (.1, z + .3)], 20, (8.7, 0, 0)), SIL, 21)
put(block((8.7, 0, .5), (.95, .95, .5), .12), STONE); done("rib")
# LETTER BOARD on an easel, 3 wide 8 high, slate; letters are put on in Studio
for x in (-1.3, 1.3): add(tube([(x, .1, 0), (x * .9, .3, 8.6)], .12, 8), ASH * 1.2, 22)
add(tube([(0, 2.2, 0), (0, .45, 7.6)], .11, 8), ASH * 1.1, 23); put(block((0, .05, 4.9), (1.45, .1, 3.5), .05), lin(44, 56, 76))
for z in (1.35, 8.45): add(block((0, .02, z), (1.6, .16, .11), .04), ASH * 1.2, 24)
for x in (-1.5, 1.5): add(block((x, .02, 4.9), (.1, .16, 3.55), .04), ASH * 1.2, 24)
done("letter_board"); P.save(A[0])
if len(A) > 1:
    keep = dict(cradle=(-7, 0, 0), cradle_gold=(-4, 0, 0), baby=(-1.6, -2.6, 0), ribbon=(-1.6, 2, 7.5), lectern=(.6, 0, 0), tray=(2.8, -1, 0), chapel_bell=(3.2, 1, 5.5), candle_stand=(4.8, 0, 0), candle_stand_flame=(4.8, 0, 0), queue_post=(6, -2, 0), queue_rope=(8, -2, 0), letter_board=(8.3, 1, 0), rib=(3, 7, 0))
    for o in bpy.data.objects:
        if o.name in keep: o.location = keep[o.name]
        if o.name.startswith("cradle"): o.rotation_euler = (0, 0, math.radians(35))
        if o.name == "baby": o.rotation_euler = (math.radians(50), 0, math.radians(20))
    look(A[1], (.6, 0, 3.4), 27, yaw=-4, pitch=12, lens=42, size=(1500, 820), sun=.3)
