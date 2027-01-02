"""Tiling surfaces with depth for the city: colour (light, so the model's own colour tints it) + bump + roughness -> out/f-class/surf/<name>_c.png _n.png _r.png. surf_paint.py [names]   Sent by surf_push.py, used by Surface.luau."""
import numpy as np, cv2, sys; from pathlib import Path
N = 1024; O = Path("out/f-class/surf"); O.mkdir(parents=True, exist_ok=True); F = np.fft.fftfreq(N); y, x = np.mgrid[0:N, 0:N] / N
def g(a, b=None, s=0): b = b or a; q = np.real(np.fft.ifft2(np.fft.fft2(np.random.RandomState(s).randn(N, N)) * np.exp(-2 * np.pi ** 2 * ((F[None] * a) ** 2 + (F[:, None] * b) ** 2)))); return q / q.std()
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
def cells(nx, ny, jit, s, p=3., shift=.5):                                      # worn stones: edge distance, id
    R = np.random.RandomState(s); P = [((i + shift * (j % 2) + R.uniform(-jit, jit)) / nx, (j + .5 + R.uniform(-jit, jit) * .7) / ny) for j in range(ny) for i in range(nx)]; a, b, k = np.full((N, N), 9.), np.full((N, N), 9.), np.zeros((N, N), int)
    wx, wy = x + .006 * g(26, s=s + 1), y + .006 * g(26, s=s + 2)
    for i, (px, py) in enumerate(P): dx, dy = np.abs(wx - px) % 1, np.abs(wy - py) % 1; dx, dy = np.minimum(dx, 1 - dx) * nx, np.minimum(dy, 1 - dy) * ny; d = (dx ** p + dy ** p) ** (1 / p); m = d < a; b = np.where(m, a, np.minimum(b, d)); k = np.where(m, i, k); a = np.where(m, d, a)
    return b - a, k, R
def save(n, h, c, r, depth):                                                     # h: height 0..1 (1 = out), c: brightness or rgb, r: roughness
    gx, gy = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * depth, (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * depth; z = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1); nm = np.stack([-gx * z, gy * z, z], 2) * .5 + .5
    c = c if c.ndim == 3 else np.repeat(c[:, :, None], 3, 2); w = lambda s, a: cv2.imwrite(str(O / f"{n}_{s}.png"), np.clip(a * 255, 0, 255).astype(np.uint8)[:, :, ::-1]); w("c", c); w("n", nm); w("r", np.repeat(np.clip(r, 0, 1)[:, :, None], 3, 2)); print(n, "mean", round(float(c.mean()), 2))
def wood():                                                                     # grain along x; long cracks, a few knots
    v = y + .012 * g(160, 30, 1); kn = 0
    for px, py, r in ((.22, .3, .05), (.7, .74, .06)): d = np.sqrt(((x - px) / 2.6) ** 2 + (y - py) ** 2); v = v + .035 * np.exp(-(d / r) ** 2) * np.sign(y - py); kn = kn + np.exp(-(d / (r * .38)) ** 4)
    f = .5 + .5 * np.sin(2 * np.pi * (v * 17 + .3 * g(200, 24, 2))); fib = g(70, 1.5, 3); cr = ss(1.75, 2.5, g(110, 2.6, 4)); h = .5 + .17 * f + .09 * fib - .75 * cr - .2 * kn
    save("wood", h, (.84 + .1 * (f - .5) * 2 + .05 * fib + .05 * g(150, 40, 5)) * (1 - .62 * cr) * (1 - .5 * kn), .78 + .06 * fib, 7)
def plaster():
    t = g(9, 5, 1); big = g(60, s=2); cr = np.exp(-(g(34, s=3) / .028) ** 2) * ss(.55, 1.3, g(90, s=4)); ch = ss(1.95, 2.15, g(30, s=5) + .25 * g(7, s=6)); h = .55 + .07 * t + .05 * big + .025 * g(2, s=7) - .4 * cr - .45 * ch
    save("plaster", h, np.stack([(.92 + .025 * t + .035 * big) * (1 - .4 * cr)] * 3, 2) * (1 - ch[:, :, None] * np.array([.26, .34, .42])), .88 - .05 * big, 8)
def slate():                                                                    # one tile: split layers, chipped edges, lichen
    st = g(60, 7, 1); lay = np.floor((st + 3) * 2.2) / 2.2 - 3; lic = ss(1.2, 1.7, g(13, s=3) + .4 * g(4, s=4)); h = .5 + .13 * lay + .04 * g(5, 2, 5) + .06 * lic
    save("slate", h, np.stack([.84 + .07 * lay + .04 * g(3, s=6)] * 3, 2) * (1 - lic[:, :, None] * .5) + lic[:, :, None] * .5 * np.array([.86, .9, .66]), .62 + .12 * lic, 8)
def stone():
    pit = ss(1.3, 2.1, g(4, s=1)); big = g(40, s=2); mid = g(12, s=3); h = .55 + .09 * big + .07 * mid + .03 * g(3, s=4) - .3 * pit
    save("stone", h, (.86 + .05 * big + .05 * mid + .03 * g(2, s=5)) * (1 - .35 * pit), .85 - .04 * mid, 8)
def ashlar():                                                                   # palace wall: big cut blocks, thin joints
    R = np.random.RandomState(4); ny = 8; r = np.floor(y * ny).astype(int); sh = R.uniform(0, 1, ny)[r]; nx = 4; u = (x * nx + sh); i = np.floor(u).astype(int) % nx; e = np.minimum(np.minimum(u % 1, 1 - u % 1) / nx, np.minimum(y * ny % 1, 1 - y * ny % 1) / ny); j = ss(.0015, .009, e + .0012 * g(6, s=1)); tone = R.uniform(.93, 1.02, (ny, nx))[r, i]
    h = .35 + .45 * j + .035 * g(14, s=2) + .02 * g(3, s=3) + .05 * R.uniform(-1, 1, (ny, nx))[r, i]; drip = ss(.6, 2, g(8, 120, 5)); save("ashlar", h, (.74 + .2 * j) * tone * (1 - .09 * drip) + .02 * g(5, s=6), .7 + .05 * g(20, s=7), 8)
def cobble():
    e, k, R = cells(10, 10, .16, 6); t = ss(.02, .34, e); dome = ss(0, .9, e); tone = R.uniform(.66, 1.02, 100)[k]; hue = R.uniform(-1, 1, 100)[k]; moss = ss(.5, 1.5, g(70, s=8)) * (1 - t); h = .15 + .5 * t + .2 * dome + .05 * g(5, s=4) + .025 * g(2, s=5)
    c = (.46 + .46 * t) * tone * (1 + .05 * g(6, s=7)); save("cobble", h, np.stack([c * (1 + .05 * hue), c, c * (1 - .06 * hue)], 2) * (1 - moss[:, :, None] * .7) + moss[:, :, None] * .7 * np.array([.3, .36, .2]), .82 - .32 * dome + .05 * g(9, s=9), 13)
def flag():                                                                     # plaza flagstones
    e, k, R = cells(5, 5, .2, 12, 5.); t = ss(.015, .07, e); tone = R.uniform(.76, 1., 25)[k]; h = .3 + .45 * t + .06 * g(22, s=4) + .03 * g(3, s=5) + .05 * R.uniform(-1, 1, 25)[k]; save("flag", h, (.42 + .5 * t) * tone * (1 + .04 * g(14, s=6)), .74 - .06 * g(22, s=4), 10)
def marble():                                                                   # pale dressed stone: calm, faint veins, rubbed edges
    ve = np.exp(-(g(60, s=3) / .05) ** 2); save("marble", .5 + .05 * g(24, s=1) + .02 * g(4, s=2) - .05 * ve, (.93 + .025 * g(50, s=4)) * (1 - .12 * ve) + .012 * g(3, s=5), .6 + .04 * g(18, s=6), 8)
def tiles():                                                                    # a whole slate roof for far houses and towers
    R = np.random.RandomState(8); ny, nx = 12, 12; r = np.floor(y * ny).astype(int); u = x * nx + .5 * (r % 2) + .006 * nx * g(20, s=1); i = np.floor(u).astype(int) % nx; v = y * ny % 1; e = np.minimum(u % 1, 1 - u % 1); tone = R.uniform(.68, 1.04, (ny, nx))[r, i]; j = ss(.01, .07, e) * (1 - ss(.9, .99, v)); h = .25 + .45 * v * (1 - ss(.93, .99, v)) + .2 * j + .03 * g(4, s=2)
    save("tiles", h, (.4 + .52 * j) * tone * (.86 + .14 * v) + .03 * g(5, s=3), .62 + .04 * g(9, s=4), 11)
def rubble():                                                                   # a whole stone wall for far houses
    e, k, R = cells(7, 11, .2, 21, 4.); t = ss(.02, .2, e); tone = R.uniform(.7, 1.04, 77)[k]; h = .2 + .55 * t + .05 * g(7, s=4) + .03 * g(2, s=5); save("rubble", h, (.42 + .5 * t) * tone * (1 + .05 * g(6, s=7)), .84 + .03 * g(9, s=8), 11)
for n in sys.argv[1:] or ("wood", "plaster", "slate", "stone", "ashlar", "cobble", "flag"): globals()[n]()
import glob; L = [np.hstack([cv2.resize(cv2.imread(str(O / f"{n}_{s}.png")), (270, 270), interpolation=cv2.INTER_AREA) for n in ("wood", "plaster", "slate", "stone", "ashlar", "cobble", "flag")]) for s in "cn"]; cv2.imwrite("out/f-class/surf.jpg", np.vstack(L))
