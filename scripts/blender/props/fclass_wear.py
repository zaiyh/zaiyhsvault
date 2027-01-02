"""What the extra cast of F Class wears, one model per piece, origin = the middle of the limb it sits on (unscaled R6: head 1.2 wide, torso 2 x 1 x 2, feet 3 under the torso's middle), front -Y.
blender -b -P scripts/blender/props/fclass_wear.py -- <out.json> [names]   Helmet matches g_helm in old_town.py (the one left lying in the lane). Put on by extras() in projects/f-class/studio/cast.luau (gear = ...)."""
import sys; from pathlib import Path; H = Path(__file__).parent; sys.path.insert(0, str(H)); exec((H / "fclass_jokes.py").read_text(encoding="utf-8").split("\nPARTS = dict")[0])   # noqa
STL, BLU, WOO = lin(222, 222, 226), lin(56, 84, 142), lin(246, 242, 234)
def ring(r, z, t, c, tag="gold", sx=1, sy=1, n=30): put(tube([(r * sx * math.cos(a), r * sy * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, n)], t, 7), c, tag, .02)
def helm(n):                                                                     # tall, down over the eyes, mouth free
    a = np.linspace(0, 2 * math.pi, 40, endpoint=False); low = lambda t: .12 if math.sin(t) < -.62 else -.42; rr = lambda z: np.interp(z, [-.5, .1, .6, 1.0, 1.35, 1.6, 1.72], [.8, .8, .77, .7, .5, .22, .02]); rows = [[(rr(z if z > .12 else max(z, low(t))) * math.cos(t), rr(z) * math.sin(t), max(z, low(t))) for t in a] for z in (-.42, .0, .12, .3, .6, .8, 1.0, 1.2, 1.35, 1.5, 1.6, 1.72)]
    inn = [[(x * .93, y * .93, z) for x, y, z in r] for r in rows[:9]][::-1]; put(skin(rows[::-1] + inn[::-1], True, True), STL, "iron", .02)
    put(tube([(.82 * math.cos(t), .82 * math.sin(t), low(t) + .02) for t in np.linspace(0, 2 * math.pi, 60)], .05, 6), GLD, "gold"); [put(block((s * .27, -.79, .38), (.2, .06, .055), .03), (.02, .02, .03), "plaster", 0) for s in (-1, 1)]; put(block((0, -.8, .42), (.055, .07, .34), .03), GLD, "gold"); ring(.79, .72, .035, GLD)
    for i in range(15): t = -52 + i * 13; c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); put(block((0, .30 + .72 * s, .98 + .86 * c + .12), (.07, .09, .25), .04), (0, 0, 0), "cloth"); v, q, _, tg = L.pop(); m = np.array((0, .30 + .72 * s, .98 + .86 * c + .12)); L.append((rot(v - m, (-t, 0, 0)) + m, q, BLU * (1.25 if i % 2 else 1.0), tg))
    done(n)
def plate(n):                                                                    # breast and back, a blue front cloth with a gold S
    rows = []
    for z, kx, ky in ((-1.0, 1.06, .60), (-.55, 1.05, .62), (-.1, 1.06, .74), (.35, 1.07, .76), (.75, 1.05, .66), (1.03, .92, .58)): rows.append([(kx * np.sign(math.cos(t)) * abs(math.cos(t)) ** .35, ky * np.sign(math.sin(t)) * abs(math.sin(t)) ** .5, z) for t in np.linspace(0, 2 * math.pi, 44, endpoint=False)])
    put(skin(rows), STL, "iron", .02); put(block((0, 0, -.98), (1.09, .64, .08), .05), GLD, "gold"); put(lathe([(.46, .98), (.56, 1.03), (.5, 1.14), (.4, 1.1)], 22), GLD, "gold"); [put(block((s * .93, 0, 1.03), (.14, .5, .05), .04), GLD, "gold") for s in (-1, 1)]
    put(block((0, -.79, -.2), (.42, .035, .72), .03), BLU, "cloth"); [put(block((s * .43, -.8, -.2), (.035, .04, .74), .02), GLD, "gold") for s in (-1, 1)]; put(block((0, -.66, -1.36), (.42, .04, .42), .03), BLU, "cloth"); put(block((0, -.68, -1.76), (.45, .045, .05), .02), GLD, "gold")
    put(tube([(-(.17 * x), -.85, .1 + .25 * y) for x, y in ((-.9, .75), (-.3, 1), (.5, .95), (.85, .55), (.3, .1), (-.3, -.1), (-.85, -.55), (-.5, -.95), (.3, -1), (.9, -.75))], .05, 7), GLD, "gold"); done(n)
def pauldron(n):                                                                 # on the upper arm, for both sides
    for i, (z, r) in enumerate(((.98, .62), (.72, .64), (.46, .62))): put(block((0, 0, z), (r, r + .02, .17), .13), STL * (1 - .05 * i), "iron", .02); put(block((0, 0, z - .15), (r + .02, r + .04, .03), .02), GLD, "gold")
    done(n)
def keys(n):
    put(tube([(.2 * math.cos(a), 0, .2 * math.sin(a)) for a in np.linspace(0, 6.28, 18)], .03, 6), IRON * 1.8, "iron")
    for a in (-24, 0, 22): i0 = len(L); put(tube([(0, 0, -.2), (0, 0, -.72)], .035, 6), BRS, "gold"); put(tube([(.09 * math.cos(t), 0, -.14 + .09 * math.sin(t)) for t in np.linspace(0, 6.28, 10)], .026, 5), BRS, "gold"); [put(block((.08, 0, z), (.07, .025, .03), .01), BRS, "gold") for z in (-.68, -.56)]; L[i0:] = [(turn(v, 1, a), q, c, t) for v, q, c, t in L[i0:]]
    done(n)
def crown(n):                                                                    # a size too big
    a = np.linspace(0, 2 * math.pi, 48, endpoint=False); up = lambda t: .42 + .5 * max(0, math.cos(t * 8)) ** 1.5; o = [[(.92 * math.cos(t), .92 * math.sin(t), 0) for t in a], [(.96 * math.cos(t), .96 * math.sin(t), .3) for t in a], [(1.04 * math.cos(t), 1.04 * math.sin(t), up(t)) for t in a]]; inn = [[(x * .93, y * .93, z) for x, y, z in r] for r in o]; put(skin(o[::-1] + inn + [o[0]], True, False), GLD, "gold", .02)
    ring(.94, .03, .06, GLD * 1.05); ring(.97, .32, .04, GLD * 1.05)
    for i in range(8): t = i * math.pi / 4; ell((1.05 * math.cos(t), 1.05 * math.sin(t), .97), (.1, .1, .1), GLD * 1.1, "gold", 10); t += math.pi / 8; ell((.97 * math.cos(t), .97 * math.sin(t), .17), (.1, .1, .11), [lin(60, 110, 206), WOO][i % 2], "marble", 10)
    done(n)
def cloak(n):                                                                    # far too much cloak: white, gold hem, spotted fur collar
    U, T = np.linspace(-148, 148, 70), np.linspace(0, 1, 22); P, K = [], []
    for t in T:
        for u in U: a = math.radians(u); f = .5 + .5 * math.cos(u * .19); r = 1.16 + 1.25 * t ** 1.5 + .16 * t * f; P.append((r * math.sin(a) * 1.08, r * math.cos(a) * (.72 + .5 * t), 1.02 - 3.92 * t + (.05 * f if t > .95 else 0))); K.append(GLD if abs(u) > 139 or t > .93 else WOO * (.82 + .18 * f))
    w, q = shell(np.array(P), len(U), (0, -.08, 0)); c = np.r_[np.array(K), np.tile(BLU * .9, (len(P), 1))]; L.append((w, q, np.clip(c, 0, 1), "cloth"))
    for i in range(30): a = math.radians(-150 + i * 300 / 29); p = (1.12 * math.sin(a) * 1.08, 1.12 * math.cos(a) * .78, 1.04 + .03 * (i % 2)); ell(p, (.33, .33, .27), WOO, "cloth", 10); i % 2 and ell((p[0] * 1.19, p[1] * 1.22, p[2] + .1), (.06, .06, .09), (.03, .03, .035), "cloth", 7)
    [ell((s * .5, -.88, .95), (.15, .09, .15), GLD, "gold", 12) for s in (-1, 1)]; put(tube([(-.5, -.92, .92), (-.25, -.98, .76), (0, -1.0, .7), (.25, -.98, .76), (.5, -.92, .92)], .045, 6), GLD, "gold"); done(n)
def bhat(n):                                                                     # baker
    put(lathe([(.68, .42), (.7, .86), (.64, .86), (.6, .5)], 30), WOO, "cloth"); a = np.linspace(0, 2 * math.pi, 40, endpoint=False); put(skin([[(r * (1 + .05 * math.cos(t * 10)) * math.cos(t) + .1 * max(0, z - 1), r * (1 + .05 * math.cos(t * 10)) * math.sin(t), z) for t in a] for r, z in ((.02, 1.56), (.5, 1.54), (.84, 1.38), (.96, 1.16), (.86, .95), (.66, .84))]), WOO, "cloth"); done(n)
def ncap(n):                                                                     # nurse: folded white cap, two blue bands, and a veil behind
    m = skin([[(x * (1 + .12 * k), y, z + .5 * k * (1 + .25 * abs(x))) for x, y, z in ((-.68, .15, .5), (-.55, -.45, .58), (0, -.68, .62), (.55, -.45, .58), (.68, .15, .5), (.5, .3, .52), (0, .2, .56), (-.5, .3, .52))] for k in (0, 1)]); put(m, WOO, "cloth"); put(tube([(-.70, -.05, .68), (-.58, -.49, .76), (0, -.73, .80), (.58, -.49, .76), (.70, -.05, .68)], .035, 6), BLU, "cloth")
    w, q = shell(np.array([(x * (1 + .15 * t), .5 + .26 * t + .04 * math.sin(x * 9) * t, .9 - 1.7 * t) for t in np.linspace(0, 1, 10) for x in np.linspace(-.66, .66, 18)]), 18, (0, .04, 0)); put((w, q), WOO, "cloth", 0); done(n)
def robe(n):                                                                     # long skirt of a white robe, blue rope belt
    a = np.linspace(0, 2 * math.pi, 50, endpoint=False); put(skin([[(x * (1.06 + .32 * t + .05 * t * math.cos(i * 1.26)), y * (.58 + .5 * t + .05 * t * math.cos(i * 1.26)), -.72 - 2.1 * t) for i, (x, y) in enumerate((np.sign(math.cos(b)) * abs(math.cos(b)) ** .6, np.sign(math.sin(b)) * abs(math.sin(b)) ** .6) for b in a)] for t in (1, .8, .55, .3, .1, 0)]), WOO, "cloth"); put(block((0, 0, -.72), (1.09, .61, .09), .06), BLU, "cloth"); [put(tube([(s * .1 + .3, -.64, -.75), (s * .16 + .3, -.78, -1.2), (s * .12 + .3, -.88, -1.6)], .05, 6), BLU, "cloth") for s in (-1, 1)]; done(n)
def specs(n): [put(tube([(s * .27 + .2 * math.cos(t), -.68, .02 + .2 * math.sin(t)) for t in np.linspace(0, 6.28, 20)], .025, 6), BRS, "gold") for s in (-1, 1)]; put(tube([(-.08, -.68, .05), (0, -.7, .09), (.08, -.68, .05)], .022, 6), BRS, "gold"); [put(tube([(s * .47, -.66, .04), (s * .64, -.3, .06), (s * .66, .1, .06)], .022, 6), BRS, "gold") for s in (-1, 1)]; done(n)
def beret(n): m = lathe([(.02, .34), (.5, .32), (.86, .2), (.9, .1), (.66, 0), (.6, -.06)][::1], 30); put((rot(m[0], (0, 14, 0)) + np.array((.12, .02, .5)), m[1]), BLU, "cloth"); tl((.2, 0, .82), (.24, 0, .98), .035, BLU, "cloth"); done(n)
PARTS = dict(helm=helm, plate=plate, pauldron=pauldron, keys=keys, crown=crown, cloak=cloak, bhat=bhat, ncap=ncap, robe=robe, specs=specs, beret=beret)
for n in (A[1].split(",") if len(A) > 1 else PARTS): PARTS[n](n)
json.dump(OUT, open(A[0], "w"))
