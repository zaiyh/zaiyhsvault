"""Second batch for the great hall (F Class): the feast after people have been at it, coats over chair backs, and what locks the hall: padlock, giant key, torch.
blender -b -P scripts/blender/props/hall_more.py -- <out.blend> [look.jpg]   Same origins and facing as hall_kit.py."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); GOLD, WHITE, L = lin(206, 160, 66), lin(232, 228, 218), []
def put(m, c): L.append((m[0], m[1], c))
def add(m, c, s=0, k=.08): L.append((m[0], m[1], metal(m[0], c, s, k)))
def done(name, mat="paint"): obj(name, L, mat, out=True); L.clear()
# COAT over the oval chair back (back at y 1.1, top z 5.35): short in front, long behind, folds that open downward; tinted in Studio
prof = [(.86, 3.5), (.84, 4.2), (.86, 4.9), (.95, 5.35), (1.1, 5.5), (1.27, 5.35), (1.36, 4.8), (1.4, 4.0), (1.46, 3.1), (1.52, 2.2), (1.56, 1.5)]
U = np.linspace(-1, 1, 61); R = []
for i, (y, z) in enumerate(prof):
    d = abs(i - 4) / 6; w = 1.0 + .42 * d; f = .1 * d * np.sin(U * 15 + .6 * np.sin(U * 4)); R.append([(u * w, y + (f_ if i > 4 else -f_ * .6), z - .34 * u * u * (1 - .5 * d) - .05 * math.sin(u * 9) * d) for u, f_ in zip(U, f)])
B_ = [[(x, y + (.07 if y < 1.1 else -.07), z - .05) for x, y, z in r] for r in R[::-1]]; m = skin(R + B_, False, False); k = .8 + .2 * np.sin(m[0][:, 0] * 11); put(m, WHITE * k[:, None])
for s in (-1, 1): m = tube([(s * .95, 1.15, 5.1), (s * 1.28, 1.3, 4.5), (s * 1.34, 1.4, 3.7), (s * 1.28, 1.44, 2.9)], [.24, .27, .24, .22], 12); put(m, WHITE * .92); add(tube([(s * 1.29, 1.44, 2.98), (s * 1.28, 1.45, 2.82)], .27, 12), GOLD, 1)
done("coat")
R_ = np.random.RandomState(5); pts = [(u * 1.02, 1.1 - .24 * (1 - u * u), 5.5 - .36 * u * u) for u in np.linspace(-1, 1, 15)]
m = tube(pts, [.2 + .05 * (i % 2) for i in range(15)], 12); put((m[0] + .05 * R_.randn(*m[0].shape), m[1]), WHITE * 1.04); done("coat_fur")
# ROAST, half gone: one side cut flat, pale meat, ribs showing, one leg left, a clean bone on the plate
BR, MEAT, BONE = lin(178, 104, 44), lin(228, 192, 150), lin(232, 224, 202)
m = lathe([(.1, .1), (1.2, .1), (1.5, .22), (1.54, .28), (1.2, .2), (.1, .16)], 36); add((m[0] * (1, 1.2, 1), m[1]), GOLD, 2)
m = lathe([(.02, -.95), (.4, -.85), (.66, -.4), (.72, .1), (.6, .6), (.3, .9), (.02, 1.0)], 28); v = turn(m[0] * (1, .82, 1), 0, 90, (0, 0, .85)); cut = v[:, 0] < -.08; v[cut, 0] = -.08 - .05 * np.sin(v[cut, 1] * 9) * np.sin(v[cut, 2] * 8); L.append((v, m[1], np.where(cut[:, None], MEAT, BR) * (1 + .2 * S.noise(v, 4, 2))[:, None]))
for i in range(5): y = -.5 + i * .26; put(tube([(-.1, y, 1.32 - abs(i - 2) * .05), (-.4, y, 1.18), (-.55, y, .85), (-.45, y, .5)], [.045, .05, .045, .03], 7), BONE)
put(tube([(.5, -.35, .9), (.72, -.85, .95), (.6, -1.25, 1.2), (.55, -1.45, 1.32)], [.3, .27, .1, .07]), BR * 1.1)
def bone(a, b): put(tube([a, b], .06, 8), BONE); [put(lathe([(.01, -.11), (.1, -.05), (.1, .05), (.01, .11)], 9, (p[0] + o, p[1], p[2])), BONE) for p in (a, b) for o in (-.06, .06)]
bone((-.95, -.9, .36), (-.75, .1, .33)); bone((-.9, .7, .36), (-.2, 1.25, .36)); done("roast_eaten")
# CAKE with a big slice out: layers seen in the cut
add(lathe([(.1, 0), (.5, .0), (.4, .05), (1.45, .08), (1.5, .12), (.1, .13)], 36), GOLD, 3); a0, a1 = math.radians(-125), math.radians(-50)
T = np.linspace(a1, a0 + 2 * np.pi, 50)
for r, z, h in ((1.25, .12, .8), (.9, .98, .7)):
    q = [(.02, z), (r, z), (r + .03, z + .06), (r, z + h - .06), (r - .06, z + h), (.02, z + h)]; put(skin([[(x * math.cos(t), x * math.sin(t), y) for x, y in q] for t in T]), WHITE * 1.05)
    put(tube([((r + .05) * math.cos(t), (r + .05) * math.sin(t), z + h - .13 - .09 * abs(math.sin(t * 6))) for t in T], .05, 6), lin(154, 190, 220))
    for t, s in ((a0, 1), (a1, -1)):
        n = np.array([-math.sin(t), math.cos(t), 0]) * s; e = np.array([math.cos(t), math.sin(t), 0])
        for j in range(3):
            lo, hi = z + .07 + j * (h - .1) / 3, z + .02 + (j + 1) * (h - .1) / 3 - .03; c = e * r * .5; put(skin([[c + e * x + n * y + np.array([0, 0, w]) for x, y in ((-r * .47, -.02), (r * .45, -.02), (r * .45, .02), (-r * .47, .02))] for w in (lo, hi)]), lin(206, 150, 86))
done("cake_cut")
# SMALL LEFTOVERS: crumbs, a torn loaf, a dropped napkin
for i in range(16): x, y = R_.uniform(-1, 1, 2); q = .04 + .05 * R_.rand(); put(lathe([(.01, -q), (q, -q * .4), (q * .9, q * .5), (.01, q)], 7, (x, y, q)), lin(196, 142, 80) * R_.uniform(.8, 1.15))
m = lathe([(.02, -.7), (.28, -.62), (.38, -.2), (.36, .2), (.3, .32), (.02, .22)], 20); v = turn(m[0] * (1, .8, 1), 1, 90, (.1, .1, .3)); L.append((v, m[1], np.where((v[:, 0] > .28)[:, None], lin(240, 220, 180), lin(186, 120, 58)) * (1 + .2 * S.noise(v, 5, 2))[:, None])); done("leftovers")
X = np.linspace(-.6, .6, 25); R = [[(x * (1 - .2 * abs(y)), y, .06 + .16 * abs(math.sin(x * 5 + y * 3)) * math.exp(-1.5 * (x * x + y * y)) + .05 * math.sin(y * 9 + x * 2) ** 2) for x in X] for y in X]; put(skin(R + [[(x, y, z - .03) for x, y, z in r] for r in R[::-1]], False, False), WHITE); done("napkin")
# PADLOCK as big as a shield, 3 wide
IR = lin(92, 94, 100); add(block((0, 0, 1.35), (1.4, .42, 1.3), .2), IR, 5); add(tube([(-.9, 0, 2.5), (-.9, 0, 3.3), (-.62, 0, 3.95), (0, 0, 4.25), (.62, 0, 3.95), (.9, 0, 3.3), (.9, 0, 2.5)], .24, 12), STEEL, 6)
for z in (.3, 2.4): add(block((0, 0, z), (1.48, .48, .13), .05), GOLD, 7)
m = lathe([(.05, -.05), (.62, -.05), (.66, .03), (.5, .1), (.05, .1)], 30); v = turn(m[0], 0, 90, (0, -.44, 1.4)); add((v, m[1]), GOLD, 8); m = lathe([(.01, 0), (.18, 0), (.18, .05), (.01, .05)], 18); put((turn(m[0], 0, 90, (0, -.53, 1.52)), m[1]), lin(12, 12, 14)); put(block((0, -.56, 1.2), (.09, .03, .26), .01), lin(12, 12, 14))
for x in (-1.12, 1.12):
    for z in (.62, 2.08): m = lathe([(.01, .12), (.11, .08), (.15, 0), (.01, 0)], 12); add((turn(m[0], 0, 90, (x, -.42, z)), m[1]), GOLD, 9)
done("padlock", "silver")
# ONE CHAIN LINK, 1.1 long, and the KEY as long as an arm (2.6), and the TORCH (grip at z 0)
m = tube([(.28 * math.cos(t), 0, .42 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 21)], .1, 8); add(m, IR, 10); done("chain_link", "silver")
add(tube([(0, 0, 0), (0, 0, 1.75)], .1, 12), GOLD, 11); add(tube([(.42 * math.cos(t), 0, 2.15 + .42 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 27)], .1, 8), GOLD, 12)
for s in (-1, 1): add(tube([(s * .42 + .17 * math.cos(t), 0, 2.4 + .17 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 15)], .06, 6), GOLD, 13)
for z, w in ((.12, .34), (.36, .24), (.6, .34)): add(block((w, 0, z), (w, .07, .08), .02), GOLD, 14)
for z in (.85, 1.65): add(lathe([(.08, z - .08), (.19, z), (.08, z + .08)], 16), GOLD, 15)
done("hall_key", "silver")
put(tube([(0, 0, -1.0), (0, 0, .4), (0, 0, 1.3)], [.1, .13, .17], 12), DARK); add(lathe([(.17, 1.0), (.3, 1.1), (.38, 1.5), (.44, 1.75), (.36, 1.75), (.2, 1.4)], 20), IRON, 16); put(lathe([(.02, 1.4), (.33, 1.5), (.3, 1.82), (.02, 1.9)], 16), lin(44, 34, 28)); done("torch")
m = lathe([(.02, 1.7), (.26, 1.85), (.33, 2.15), (.22, 2.6), (.08, 3.0), (.005, 3.3)], 16); v = m[0]; v[:, 0] += .09 * np.sin(v[:, 2] * 4); put((v, m[1]), lin(255, 168, 70)); done("torch_flame", "glow"); P.save(A[0])
if len(A) > 1:
    keep = dict(coat=(-5.2, 0, -1.2), coat_fur=(-5.2, 0, -1.2), roast_eaten=(-2.2, -1, 0), cake_cut=(1.2, -1, 0), leftovers=(-2.2, -3.6, 0), napkin=(.2, -3.6, 0), padlock=(4.4, 1, 0), chain_link=(2.4, -3.4, .5), hall_key=(6.9, 0, 0), torch=(8.6, 0, 1), torch_flame=(8.6, 0, 1))
    for o in bpy.data.objects:
        if o.name in keep: o.location = keep[o.name]
        if o.name.startswith("coat"): o.rotation_euler = (0, 0, math.radians(150))
    look(A[1], (1.6, 0, 1.9), 21, yaw=-4, pitch=14, lens=42, size=(1500, 800), sun=.3)
