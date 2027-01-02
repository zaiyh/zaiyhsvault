"""The rock troll's chest, arms and hands, same skin and same baking as his head (troll_head.py). Each arm piece hangs from its joint at the origin down to -Z, its back faces -Y: tb_upper 3.0, tb_fore 3.3, tb_palm 1.35, tb_finger 1.2, tb_tip .6 and then a black claw (tb_claw, painted).
blender -b -P scripts/blender/props/troll_body.py -- <out.blend> <bake folder>"""
from pathlib import Path; exec(compile((Path(__file__).parent / "troll_head.py").read_text(encoding="utf-8").split("# --- head below")[0], "troll_head.py", "exec"))
FAR = [(0, 0, 99), (1, 0, 99)]
def piece(n, fn, lo, hi, d, sc, tri, size, seed): v, q = sculpt(fn, lo, hi, d); v2, q, c = finish(v, q, FAR, seed, None, sc); K.bake(K.mesh("hi_" + n, v2, q, c), n, tri, A[1], size); print("done", n, round(time.time() - T0), "s", flush=True)
def chest(X, Y, Z):
    x = ax(X); d = cap(x, Y, Z, (0, 1.5, 2.9), (0, 2.1, .2), 1.5, 2.3); d = U(d, ell(x, Y, Z, (3.1, 2.0, 1.3), (1.75, 1.6, 1.5)), .35); d = U(d, ell(x, Y, Z, (1.35, .55, -.1), (1.6, .95, 1.25)), .2); d = U(d, cap(x, Y, Z, (1.4, 2.4, 3.0), (3.6, 2.2, 2.3), .7, .8), .2)
    for i in range(3): d = U(d, cap(x, Y, Z, (2.1 + i * .85, 2.3, 2.7 - i * .2), (2.5 + i * 1.05, 2.6, 4.3 - i * .55), .42, .03), .1)
    return np.maximum(d, -Z - 1.4)
piece("tb_chest", chest, (-5.6, -1.2, -1.7), (5.6, 4.8, 5), .06, 1.15, 11000, 1024, 31)
piece("tb_upper", lambda X, Y, Z: U(cap(X, Y, Z, (0, 0, 0), (0, .05, -2.9), .95, .6), ell(X, Y, Z, (0, -.3, -.3), (1.15, 1.05, 1.0)), .2), (-1.7, -1.8, -3.9), (1.7, 1.6, 1.4), .05, .8, 4000, 1024, 32)
piece("tb_fore", lambda X, Y, Z: U(U(cap(X, Y, Z, (0, 0, 0), (0, 0, -3.1), .55, .5), ell(X, Y, Z, (0, -.15, -1.1), (.85, .8, 1.2)), .25), cap(X, Y, Z, (0, -.3, .1), (0, -1.05, .75), .42, .03), .12), (-1.3, -1.5, -4), (1.3, 1.2, 1.2), .045, .7, 4000, 1024, 33)
piece("tb_palm", lambda X, Y, Z: U(ell(X, Y, Z, (0, 0, -.65), (.8, .4, .95)), cap(ax(X), Y, Z, (0, -.08, -1.25), (.62, -.08, -1.15), .3, .29), .12), (-1.2, -.8, -1.9), (1.2, .8, .6), .032, .5, 2500, 512, 34)
piece("tb_finger", lambda X, Y, Z: U(U(cap(X, Y, Z, (0, 0, 0), (0, 0, -1.2), .24, .2), ell(X, Y, Z, (0, -.07, 0), (.31, .31, .26)), .08), ell(X, Y, Z, (0, -.03, -1.2), (.27, .27, .2)), .08), (-.6, -.6, -1.7), (.6, .6, .5), .022, .32, 1500, 512, 35)
piece("tb_tip", lambda X, Y, Z: U(cap(X, Y, Z, (0, 0, 0), (0, 0, -.62), .2, .19), ell(X, Y, Z, (0, -.04, 0), (.26, .26, .2)), .06), (-.5, -.5, -1.1), (.5, .5, .5), .022, .3, 1200, 512, 36)
m = [[(.2 * (1 - t ** 1.6) * math.cos(a) + 0, .2 * (1 - t ** 1.6) * math.sin(a) - .02 + .32 * t * t, -.55 - 1.05 * t) for a in np.linspace(0, 2 * np.pi, 14, endpoint=False)] for t in np.linspace(0, .995, 12)]; L = []; v, q = skin(m); t = ((-v[:, 2:3] - .55) / 1.05); obj("tb_claw", [(v, q, lin(70, 58, 50) * (1 - t) + lin(16, 15, 20) * t)]); P.save(A[0])
