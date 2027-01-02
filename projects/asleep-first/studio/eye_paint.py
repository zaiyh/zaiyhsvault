"""The neighbour's eye in s7, painted one picture per video frame (zaiyh 2027-01-02: "make the eyes more detailed").
Lids are see-through with shade on top, so his own lit skin is the lid. push_eye.py sends the pictures; `eye_paint.py <folder>` only writes them as png on skin to look at."""
import sys, math; import numpy as np, cv2; from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
N, FPS, SIZE = 29, 30, 1024; S = SIZE * 2; CX, CY, R = 980, 1010, 590          # worked at double size
INK, WHITE = (34, 18, 24), (255, 255, 255)
xs = np.linspace(-1, 1.17, 420); H = np.where(xs < .8, np.sqrt(np.clip(1 - xs ** 2, 0, 1)), 0); q = np.clip((xs - .8) / .37, 0, 1); H = np.where(xs >= .8, .6 * (1 - q) ** 2 * (1 + .9 * q), H)   # the round eye with a pointed inner corner
YY, XX = np.mgrid[0:S, 0:S].astype(np.float32)
def sm(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def over(im, col, a): a = a[..., None].astype(np.float32); im[..., :3] = np.asarray(col, np.float32) * a + im[..., :3] * (1 - a); im[..., 3:] = a + im[..., 3:] * (1 - a)   # premultiplied
def stroke(P, w):
    """a tapering line: points, width at each -> coverage 0..1"""
    m = np.zeros((S, S), np.uint8)
    for a, b, u in zip(P, P[1:], w): cv2.line(m, tuple(int(v * 16) for v in a), tuple(int(v * 16) for v in b), 255, max(1, int(round(u))), cv2.LINE_AA, 4)
    return m / 255.
def poly(P): m = np.zeros((S, S), np.uint8); cv2.fillPoly(m, [np.int32(np.asarray(P) * 16)], 255, cv2.LINE_AA, 4); return m / 255.
def soft(m, s): k = cv2.resize(m.astype(np.float32), (S // 8, S // 8), interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(k, (0, 0), s / 8), (S, S), interpolation=cv2.INTER_LINEAR)
def curve(p0, p1, p2, n=26): t = np.linspace(0, 1, n)[:, None]; return (1 - t) ** 2 * np.array(p0) + 2 * t * (1 - t) * np.array(p1) + t ** 2 * np.array(p2)
def noise(t, k): return math.sin(t * 71 + k) * .6 + math.sin(t * 113 + 2.1 * k) * .4
def keys(t, L):
    for (a, x), (b, y) in zip(L, L[1:]):
        if t <= b: return x + (y - x) * float(sm(a, b, t))
    return L[-1][1]
def act(f):
    """-> lid 0 open .. 1 shut, pupil, grow, iris dx dy, tear 0..1, shiver"""
    t = f / FPS; lid = keys(t, [(0, .3), (.2, .74), (.3, .42), (.52, 1), (.55, 1), (.66, -.06), (.74, .04), (.82, .02), (.87, .8), (.94, .06), (1, .02)]) + (.035 * noise(t, 0) if t < .5 else 0)
    pop = keys(t, [(0, 0), (.55, 0), (.65, 1), (.73, .8), (1, .72)]); k = .5 + .9 * math.exp(-5 * (t - .55)) if t > .55 else .5
    return dict(lid=lid, pup=.25 - .15 * pop, grow=1 + .07 * pop, dx=(7 * noise(t, 1) * k), dy=(5 * noise(t, 2) * k) + 62 * max(0, lid) * (t < .55), tear=keys(t, [(0, .25), (.55, .3), (.7, .7), (1, 1)]), sh=noise(t, 3) * k)
def veins():
    r = np.random.default_rng(5); m = np.zeros((S, S), np.float32)
    def grow(x, y, a, w, n, d):
        P, W = [(x, y)], []; bend = 0
        for i in range(n):
            bend = bend * .72 + r.normal(0, .17); home = math.atan2(-y, -x); a += bend + .22 * math.sin(home - a); x += math.cos(a) * .026; y += math.sin(a) * .026; P.append((x, y)); W.append(w * (1 - (i + 1) / n) ** .8 + 1.5)
            if math.hypot(x, y) < .53: break
            if d and i > 1 and r.random() < .3: grow(x, y, a + r.choice([-1, 1]) * r.uniform(.5, .95), W[-1] * .68, int(n * .55), d - 1)
        np.maximum(m, stroke([(CX + R * p, CY + R * s) for p, s in P], W), out=m)
    for i in range(19):
        a = i / 19 * 2 * math.pi + r.uniform(-.1, .1); grow(math.cos(a) * 1.01, math.sin(a) * 1.01, a + math.pi + r.uniform(-.25, .25), r.choice([13, 18, 24]), int(r.integers(9, 21)), 2)
    d = np.hypot(XX - CX, YY - CY) / R; return m * (.35 + .65 * sm(.5, .78, d))
def iris():
    """colour and cover of the iris at the middle of the picture, without its pupil"""
    r = np.random.default_rng(8); c = S / 2; d, an = np.hypot(XX - c, YY - c) / (R * .47), np.arctan2(YY - c, XX - c); im = np.zeros((S, S, 4), np.float32); low = sm(-.5, .9, (YY - c) / (R * .47))[..., None]
    col = np.array((20, 138, 158)) * (1 - low) + np.array((98, 224, 204)) * low; t = (an + math.pi) / (2 * math.pi)
    for k, (n, lo, hi, amp) in enumerate([(64, .3, .95, .34), (110, .45, .9, .26), (38, .25, .7, .3)]):       # fibres: each its own length, width and brightness
        u = t * n; i = np.floor(u).astype(int) % n; v, e0, e1, wob = r.uniform(-1, 1, n)[i], r.uniform(0, .18, n)[i], r.uniform(0, .25, n)[i], r.uniform(-.25, .25, n)[i]; g = np.clip(1 - np.abs(u - np.floor(u) - .5 + wob * (d - .6)) * 2.3, 0, 1) * sm(lo + e0 - .06, lo + e0 + .06, d) * (1 - sm(hi - e1 - .1, hi - e1 + .02, d))
        col = col * (1 + (amp * v * g)[..., None]) + (np.clip(v, 0, 1) * g)[..., None] * 34
    gold = np.exp(-((d - .5 - .05 * np.sin(an * 17) - .03 * np.sin(an * 31 + 1)) / .09) ** 2)[..., None]; col = col * (1 - .62 * gold) + np.array((244, 196, 92)) * .62 * gold     # a warm crown round the pupil
    edge = sm(.76, .95, d)[..., None]; col = col * (1 - edge) + np.array((8, 46, 74)) * edge; over(im, np.clip(col, 0, 255), 1 - sm(.985, 1.005, d)); return im
def tap(n, w, a=.15, b=.15): t = np.linspace(0, 1, n); return w * (a + (1 - a) * sm(0, .3, t)) * (b + (1 - b) * (1 - sm(.65, 1, t)))
_C = {}
def paint(f):
    if not _C: _C.update(v=veins(), i=iris())
    A = act(f); G = R * A["grow"]; lid = A["lid"]; X = CX + xs * G; im = np.zeros((S, S, 4), np.float32); edge = lambda k: np.c_[X, CY + H * G * k]; ap = lambda ku, kl: poly(np.r_[edge(ku), edge(kl)[::-1]])
    ku, kl = -1 + 1.64 * lid, 1 - .30 * max(lid, 0); ku = min(ku, kl - .004); full, hole = ap(-1, 1), ap(ku, kl)
    # --- bag and shade on the skin round the eye (his skin shows through)
    ring = soft(poly(np.c_[CX + xs * G * 1.02, CY + H * G * 1.06].tolist() + np.c_[CX + xs * G * 1.02, CY - H * G * 1.1][::-1].tolist()), 46); over(im, (120, 42, 92), ring * .34)
    bag = poly(np.r_[edge(.9), np.c_[CX + xs * G * .98, CY + H * G * 1.34][::-1]]); over(im, (96, 40, 104), soft(bag, 26) * .40); over(im, (255, 214, 214), soft(stroke(np.c_[CX + xs * G * .8, CY + H * G * 1.17][60:340], [26] * 280), 14) * .5)
    for k, a, b, w in ((1.34, 46, 350, 17), (1.52, 110, 290, 10)): P = np.c_[CX + xs * G * .98, CY + H * G * k][a:b]; over(im, (70, 26, 62), stroke(P, tap(b - a, w, .1, .1)) * .85)
    # --- the lids where they cover the ball: a dark fold, a round light middle, a wet pink edge
    if lid > .02:
        up = ap(-1, ku); yu = CY + H * G * ku; fx = np.interp(XX[0], X, yu)[None]; f0 = np.interp(XX[0], X, CY - H * G)[None]; u = np.clip((YY - f0) / np.maximum(fx - f0, 30), 0, 1)
        over(im, (104, 36, 84), up * (.5 * (1 - sm(0, .42, u)) + .26 * sm(.7, 1, u))); over(im, (255, 226, 220), up * .42 * np.exp(-((u - .52) / .2) ** 2) * np.exp(-((XX - CX + 90) / (G * .52)) ** 2)); yl = np.interp(XX[0], X, CY + H * G * kl)[None]; over(im, (104, 36, 84), ((YY > yl) & (np.abs(XX - CX) < G)) * .34 * np.exp(-np.clip(YY - yl, 0, None) / 60) )
        for j, (k, w) in enumerate(((-.62, 8), (-.28, 7), (.08, 6))):
            if ku > k + .3: P = edge(k)[90 + 30 * j:330 - 26 * j]; over(im, (92, 34, 70), stroke(P, tap(len(P), w, .05, .05)) * .6)
    # --- the ball
    ball = np.zeros((S, S, 4), np.float32); d = np.hypot((XX - CX) / G, (YY - CY) / G); c = np.array((252, 250, 252)) * (1 - sm(.62, 1.02, d)[..., None]) + np.array((244, 168, 178)) * sm(.62, 1.02, d)[..., None]; over(ball, c, np.ones((S, S)))
    M = cv2.warpAffine(_C["v"], np.float32([[A["grow"], 0, CX - CX * A["grow"]], [0, A["grow"], CY - CY * A["grow"]]]), (S, S)); over(ball, (196, 22, 44), M * .95)
    pink = np.exp(-(((XX - CX - 1.02 * G) / (.17 * G)) ** 2 + ((YY - CY - .03 * G) / (.3 * G)) ** 2)); over(ball, (236, 92, 118), np.clip(pink * 1.5, 0, 1)); over(ball, (255, 206, 214), soft(stroke([(CX + 1.0 * G, CY - 22), (CX + 1.06 * G, CY + 6)], [22]), 6) * .9)
    ix, iy = CX + A["dx"], CY + 14 + A["dy"]; over(ball, (120, 44, 84), soft((np.hypot(XX - ix, YY - iy - 14) < R * .5).astype(np.float32), 16) * .4)
    I = cv2.warpAffine(_C["i"], np.float32([[1, 0, ix - S / 2], [0, 1, iy - S / 2]]), (S, S)); ball[..., :3] = I[..., :3] + ball[..., :3] * (1 - I[..., 3:])
    di = np.hypot(XX - ix, YY - iy) / R; over(ball, (8, 46, 74), .5 * (1 - sm(A["pup"] + .005, A["pup"] + .07, di))); over(ball, (18, 10, 20), 1 - sm(A["pup"] - .004, A["pup"] + .004, di))
    yu = np.interp(XX[0], X, CY + H * G * ku)[None]; over(ball, (84, 48, 112), .62 * np.exp(-np.clip(YY - yu, 0, None) / (70 + 40 * (1 - max(lid, 0)))))        # the lid throws its shade on the ball
    yl = np.interp(XX[0], X, CY + H * G * kl)[None]; w = np.clip(yl - YY, 0, None); over(ball, (238, 128, 146), .9 * (1 - sm(20, 34, w))); over(ball, WHITE, .85 * np.exp(-((w - 40 - 5 * np.sin(XX / 46 + 3 * A["sh"])) / 7) ** 2) * (.35 + .65 * np.clip(np.sin(XX / 97 + A["sh"] * .9 + 1), 0, 1)))    # wet rim
    sx, sy = CX - .2 * R + 3 * A["sh"], CY - .24 * R                                                                                  # two shines that stay put while the iris moves
    big = np.zeros((S, S), np.uint8); cv2.ellipse(big, (int(sx), int(sy)), (int(.165 * R), int(.125 * R)), -32, 0, 360, 255, -1, cv2.LINE_AA); over(ball, (190, 240, 255), soft(big / 255., 22) * .5); over(ball, WHITE, big / 255.)
    sec = np.zeros((S, S), np.uint8); cv2.circle(sec, (int(CX + .23 * R - 3 * A["sh"]), int(CY + .27 * R)), int(.055 * R), 255, -1, cv2.LINE_AA); over(ball, WHITE, sec / 255. * .95); arc = np.zeros((S, S), np.uint8); cv2.ellipse(arc, (int(ix), int(iy)), (int(.385 * R),) * 2, 0, 52, 112, 255, 15, cv2.LINE_AA); over(ball, (214, 255, 240), arc / 255. * .55)
    im = ball * hole[..., None] + im * (1 - hole[..., None])
    # --- lids: thick edge, crease, lashes with frost
    lo = edge(kl); over(im, (246, 176, 182), stroke(lo + [0, 22], tap(420, 20, .1, .2)) * .9); over(im, INK, stroke(lo, tap(420, 26, .7, .5)))
    cre = np.c_[CX + xs * G * 1.02, CY - H * G * (1.17 - .12 * max(lid, 0)) - 6][34:372]; over(im, INK, stroke(cre, tap(338, 21, .05, .05)) * .92); over(im, (255, 222, 216), soft(stroke(cre + [0, 26], tap(338, 20, .05, .05)), 6) * .5)
    for a, b, w in (((-1.13, .06), (-1.36, .2), 12), ((-1.12, -.12), (-1.38, -.1), 14), ((-1.08, .24), (-1.27, .44), 10)): P = curve((CX + a[0] * G, CY + a[1] * G), (CX + (a[0] + b[0]) / 2 * G, CY + ((a[1] + b[1]) / 2 - .03) * G), (CX + b[0] * G, CY + b[1] * G)); over(im, (70, 26, 62), stroke(P, tap(26, w, .6, .05)) * .8)
    e = (ku + 1) / 1.64; v = -math.cos(e * 2.35); hi = edge(ku); rn = np.random.default_rng(3); frost = np.zeros((S, S), np.float32)
    def lash(x, y, dx, dy, L, w, i):
        p2 = (x + dx * L, y + dy * L); p1 = (x + dx * L * .35 + .0, y + dy * L * .75); P = curve((x, y), p1, p2); over(im, INK, stroke(P, np.linspace(w, 5, 26))); k = P[13:] + [-.16 * w, -.1 * w]; np.maximum(frost, stroke(k, np.linspace(5, 11, 13)), out=frost)
        for j in range(7): z = P[rn.integers(13, 26)] + rn.normal(0, 9, 2); cv2.circle(frost, tuple(int(a) for a in z), int(rn.integers(4, 11)), 1., -1, cv2.LINE_AA)
    for i, x in enumerate((-.97, -.74, -.46, -.15, .17, .47)):
        y = math.sqrt(1 - x * x); L = (190 + 40 * math.sin(i * 2.1)) * math.sqrt(v * v + .45); hx = x * (.95 if v < 0 else .7); n = math.hypot(hx, v); lash(CX + x * G, CY + y * G * ku, hx / max(n, .3), v / max(n, .3), L, 40, i)
    for i, x in enumerate((-.92, -.52, .5)): y = math.sqrt(1 - x * x); lash(CX + x * G, CY + y * G * kl + 8, x * .6, .8, 74, 20, i)
    over(im, INK, stroke(hi, tap(420, 50, .55, .35))); over(im, (255, 214, 214), stroke(hi[70:330] - [0, 30], tap(260, 11, .05, .05)) * (.75 if lid > .1 else 0))
    over(im, (206, 236, 255), np.clip(frost, 0, 1)); over(im, WHITE, np.clip(soft(frost, 5) * 1.6 - .75, 0, 1))
    # --- the tear: hangs on the low rim at the outer side, where the moustache does not cover it, swells, shivers
    r = 86 * A["tear"]; tx = CX - .77 * G + 3 * A["sh"]; ty = CY + math.sqrt(1 - .77 ** 2) * G * kl + .55 * r; T = [(tx + r * .74 * math.sin(a) * (1 - .45 * max(0, math.cos(a)) ** 1.5), ty - r * 1.12 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 60)]; m = poly(T)
    if A["tear"] > .2: over(im, INK, stroke(T, [9] * 60)); over(im, (176, 226, 255), m * .92); over(im, (96, 150, 232), m * .6 * sm(ty + r, ty - r, YY)); over(im, WHITE, poly([(tx - r * .3 + r * .17 * math.cos(a), ty + r * .25 + r * .26 * math.sin(a)) for a in np.linspace(0, 6.28, 30)]))
    im = cv2.resize(im, (SIZE, SIZE), interpolation=cv2.INTER_AREA); a = im[..., 3:]; o = np.zeros((SIZE, SIZE, 4), np.uint8); o[..., :3] = np.clip(im[..., :3] / np.maximum(a, 1e-4), 0, 255) * (a > .004); o[..., 3:] = np.clip(a * 255, 0, 255) * (a > .004); return o
def _one(a):
    f, d = a; o = paint(f); al = o[..., 3:] / 255.; cv2.imwrite(f"{d}/{f:02d}.jpg", cv2.cvtColor((o[..., :3] * al + np.array((206, 178, 190)) * (1 - al)).astype(np.uint8), cv2.COLOR_RGB2BGR), [1, 94]); return f
if __name__ == "__main__":
    d = Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True); L = [int(x) for x in sys.argv[2:]] or range(N)
    with ProcessPoolExecutor(8) as P: print(len(list(P.map(_one, [(f, d) for f in L]))), "painted")
