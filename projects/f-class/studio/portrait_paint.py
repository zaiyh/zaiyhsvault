"""Painted pictures for the parents' house -> out/f-class/pics/{portrait,damask,rug}.png. portrait = photo.png (the real cast, portrait_photo.py) redone in brush strokes, then the boy painted over in a hurry, hair still out. Send with pics_push.py"""
import math, sys; from pathlib import Path; import cv2, numpy as np
D = Path(__file__).resolve().parents[3] / "out/f-class/pics"; rg = np.random.RandomState(3)
def strokes(src, sizes, seed=(40, 50, 46)):
    h, w = src.shape[:2]; out = np.full_like(src, seed); g = cv2.GaussianBlur(cv2.cvtColor(src, cv2.COLOR_BGR2GRAY), (0, 0), 3).astype(np.float32); gx, gy = cv2.Sobel(g, 5, 1, 0), cv2.Sobel(g, 5, 0, 1)
    for s in sizes:
        ref = cv2.GaussianBlur(src, (0, 0), s * .45); diff = cv2.blur(np.abs(ref.astype(int) - out).sum(2).astype(np.float32), (s, s)); step = max(2, int(s * .7)); P = [(x, y) for y in range(0, h, step) for x in range(0, w, step)]; rg.shuffle(P)
        for x, y in P:
            if s < sizes[0] and diff[y, x] < 26: continue
            x2, y2 = min(w - 1, max(0, x + rg.randint(-step, step + 1))), min(h - 1, max(0, y + rg.randint(-step, step + 1))); c = ref[y2, x2].astype(float) * rg.uniform(.95, 1.05) + rg.uniform(-3, 3, 3); m = math.hypot(gx[y2, x2], gy[y2, x2]); a = math.atan2(gx[y2, x2], -gy[y2, x2]) if m > 4 else .9 + rg.uniform(-.5, .5); l = s * (1.6 if s > 4 else 1.1)
            cv2.line(out, (int(x2 - l * math.cos(a)), int(y2 - l * math.sin(a))), (int(x2 + l * math.cos(a)), int(y2 + l * math.sin(a))), np.clip(c, 0, 255).tolist(), max(1, int(s * .8)), cv2.LINE_AA)
    return out
def canvas(a, k=.05):
    h, w = a.shape[:2]; n = cv2.GaussianBlur(rg.randn(h, w).astype(np.float32), (0, 0), .8) * .5 + np.sin(np.arange(w) * 1.9)[None] * .25 + np.sin(np.arange(h) * 1.9)[:, None] * .25; return np.clip(a * (1 + k * n[..., None]), 0, 255).astype(np.uint8)
def swipe(a, p, q, wd, col, bow=0):                                            # one wide brush swipe with bristle lines and a broken end
    p, q = np.array(p, float), np.array(q, float); d = q - p; L = np.hypot(*d); d /= L; n = np.array([-d[1], d[0]])
    for i in range(int(wd)):
        o = i - wd / 2; c = np.array(col) * (1 + .04 * math.sin(i * .9) + rg.uniform(-.035, .035)); s0, s1 = rg.uniform(-9, 5), L + rg.uniform(-26, 10); T = np.linspace(s0, s1, 14); pts = [p + d * t + n * (o + bow * math.sin(np.pi * t / L)) for t in T]; cv2.polylines(a, [np.int32(pts)], False, np.clip(c, 0, 255).tolist(), 3, cv2.LINE_AA)
def portrait():
    im = cv2.imread(str(D / "photo.png")); k = im.shape[1] / 1100; x0, x1, y1 = int(238 * k), int(828 * k), int(500 * k); W = x1 - x0; H = int(W * 656 / 700); up = H - y1
    im = cv2.copyMakeBorder(im[:y1, x0:x1], up, 0, 0, 0, cv2.BORDER_REPLICATE); im = cv2.resize(im, (700, 656), interpolation=cv2.INTER_AREA)
    yy, xx = np.mgrid[:656, :700]; hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); dark = cv2.GaussianBlur((hsv[..., 2] < 84).astype(np.float32), (0, 0), 1.2)[..., None]; top = (yy < 600)[..., None]; r = np.hypot((xx - 350) / 450, (yy - 260) / 430)[..., None]
    bg = np.array([104, 92, 62]) * np.clip(1.25 - .75 * r, .25, 1.2); near = cv2.dilate((hsv[..., 2] >= 84).astype(np.uint8), np.ones((3, 3), np.uint8)); im = np.where(top & (near[..., None] == 0), im * (1 - dark * .92) + bg * dark * .92, im).astype(np.uint8)
    a = strokes(im, [22, 11, 6, 3, 2]); s = 700 / 590; X = lambda x: (x - 238) * s; Y = lambda y: 656 - (500 - y) * s                                     # photo_s.jpg pixels -> painting
    col = (176, 186, 182)
    def scrub(P, wd, n, tone):                                                 # one long scrubbing stroke: bristles run along the whole zigzag, the turns stay round
        P = np.array(P, float); T = np.linspace(0, len(P) - 1, len(P) * 26); q = np.stack([np.interp(T, np.arange(len(P)), P[:, c]) for c in (0, 1)], 1); k = np.ones(15) / 15; q = np.stack([np.convolve(np.pad(q[:, c], 7, mode="edge"), k, "valid") for c in (0, 1)], 1); d = np.gradient(q, axis=0); d /= np.hypot(*d.T)[:, None] + 1e-6; nn = np.stack([-d[:, 1], d[:, 0]], 1)
        cv2.polylines(a, [np.int32(q)], False, [c * tone * .97 for c in col], int(wd), cv2.LINE_AA)
        for i in range(n): o = (i / (n - 1) - .5) * wd * .92; cv2.polylines(a, [np.int32((q + nn * o) * 8)], False, np.clip(np.array(col) * tone * rg.uniform(.9, 1.1), 0, 255).tolist(), rg.choice([1, 2, 2, 3]), cv2.LINE_AA, 3)
    body = [(505, 300), (522, 290), (549, 286), (580, 290), (597, 303), (604, 335), (630, 340), (668, 346), (680, 368), (676, 430), (682, 505), (418, 505), (426, 430), (416, 372), (428, 346), (470, 340), (498, 334)]; m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32([(X(x) + rg.uniform(-4, 4), Y(y) + rg.uniform(-4, 4)) for x, y in body])], 1.0)
    m = (cv2.GaussianBlur(m, (0, 0), 7) + cv2.GaussianBlur(rg.randn(*m.shape).astype(np.float32), (0, 0), 5) * 1.6 > .5).astype(np.uint8); n = np.zeros_like(a, np.float32); n[:] = col; tmp = a; a = n                     # the brush goes back and forth inside his outline
    for i in range(150): x, y = X(rg.uniform(410, 690)), Y(rg.uniform(282, 508)); an = 1.15 + .35 * math.sin(x * .02) + rg.uniform(-.22, .22); l = rg.uniform(26, 62); c = np.array(col) * rg.uniform(.9, 1.08); [cv2.line(a, (int(x - l * math.cos(an) + o * math.sin(an)), int(y - l * math.sin(an) - o * math.cos(an))), (int(x + l * math.cos(an) + o * math.sin(an)), int(y + l * math.sin(an) - o * math.cos(an))), (c * rg.uniform(.965, 1.035)).tolist(), 2, cv2.LINE_AA) for o in range(-9, 10, 2)]
    k = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .9)[..., None]; sh = cv2.GaussianBlur(np.roll(m, (3, 2), (0, 1)).astype(np.float32), (0, 0), 2)[..., None] * .35; a = (tmp * (1 - sh) * (1 - k) + a * k).clip(0, 255).astype(np.uint8).copy()
    for q in (((430, 352), (408, 338)), ((668, 420), (696, 404)), ((420, 470), (400, 478)), ((672, 352), (700, 346))): swipe(a, (X(q[0][0]), Y(q[0][1])), (X(q[1][0]), Y(q[1][1])), 15, col)
    for x, y, l in ((505, 400, 60), (640, 440, 40), (668, 350, 66), (432, 370, 58), (600, 300, 38)): x, y = int(X(x)), int(Y(y)); cv2.line(a, (x, y), (x + 1, int(y + l)), [c * .97 for c in col], 7, cv2.LINE_AA); cv2.circle(a, (x + 1, int(y + l)), 5, [c * 1.03 for c in col], -1, cv2.LINE_AA)
    cv2.imwrite(str(D / "portrait.png"), canvas(a))
def leaf(a, c, ang, l, w, col): T = np.linspace(0, 1, 16); up = [(l * t, w * math.sin(np.pi * t ** .8)) for t in T]; q = up + [(x, -y) for x, y in up[::-1]]; cs, sn = math.cos(ang), math.sin(ang); cv2.fillPoly(a, [np.int32([((c[0] + x * cs - y * sn) * 16, (c[1] + x * sn + y * cs) * 16) for x, y in q])], col, cv2.LINE_AA, 4)
def damask():
    n = 384; base, hi, lo = (200, 190, 172), (216, 208, 192), (186, 174, 154); a = np.full((n, n, 3), base, np.uint8)
    for cx, cy in ((n / 2, n / 2), (0, 0), (n, 0), (0, n), (n, n)):
        for s in (-1, 1):
            for dy, an, l, w in ((60, -2.5, 78, 15), (60, -2.05, 84, 14), (22, -2.7, 92, 17), (-20, -2.25, 84, 15), (90, 2.75, 58, 12), (96, 2.2, 50, 10)): ang = an if s > 0 else np.pi - an; leaf(a, (cx, cy + dy), ang, l, w, hi); leaf(a, (cx + 3 * math.cos(ang), cy + dy + 3 * math.sin(ang)), ang, l * .8, 2.2, lo)
        leaf(a, (cx, cy + 20), -np.pi / 2, 120, 22, hi); leaf(a, (cx, cy + 10), -np.pi / 2, 92, 11, lo); leaf(a, (cx, cy + 60), np.pi / 2, 74, 14, hi); cv2.circle(a, (int(cx), int(cy + 46)), 15, hi, -1, cv2.LINE_AA); cv2.circle(a, (int(cx), int(cy + 46)), 8, lo, -1, cv2.LINE_AA)
    cv2.imwrite(str(D / "damask.png"), canvas(a, .02))
def rug():
    w, h = 448, 512; NAV, CRM, BLU, GLD = (104, 74, 52), (206, 218, 224), (158, 130, 98), (96, 156, 196); a = np.full((h, w, 3), NAV, np.uint8)
    for d, c in ((0, CRM), (7, NAV), (12, GLD), (16, BLU), (58, GLD), (62, CRM), (70, NAV)): cv2.rectangle(a, (d, d), (w - 1 - d, h - 1 - d), c, -1)
    def flower(c, r, k=8):
        for i in range(k): leaf(a, c, i * 2 * np.pi / k, r, r * .3, CRM)
        cv2.circle(a, (int(c[0]), int(c[1])), max(2, int(r * .3)), GLD, -1, cv2.LINE_AA)
    for i in range(8):
        for y in (37, h - 38): flower((37 + i * (w - 75) / 7, y), 15); i < 7 and [leaf(a, (37 + (i + .5) * (w - 75) / 7, y), s * np.pi / 2, 12, 5, GLD) for s in (-1, 1)]
    for i in range(1, 9):
        for x in (37, w - 38): flower((x, 37 + i * (h - 75) / 9), 15)
    cx, cy = w / 2, h / 2
    for r, c, k in ((132, BLU, 16), (112, CRM, 16), (104, NAV, 16), (62, BLU, 8), (48, CRM, 8)): T = np.linspace(0, 2 * np.pi, 240); R = r * (1 + .07 * np.abs(np.sin(T * k / 2))); cv2.fillPoly(a, [np.int32(np.stack([cx + R * np.cos(T) * .95, cy + R * np.sin(T) * 1.12], 1))], c, cv2.LINE_AA)
    for i in range(16): t = i * np.pi / 8; leaf(a, (cx + 66 * math.cos(t), cy + 76 * math.sin(t)), t, 34, 8, GLD if i % 2 else CRM)
    flower((cx, cy), 38, 12)
    for sx in (-1, 1):
        for sy in (-1, 1): c = (cx + sx * 118, cy + sy * 150); flower(c, 26); [leaf(a, c, math.atan2(-sy, -sx) + e, 58, 9, BLU) for e in (-.9, -.45, .45, .9)]; flower((cx + sx * 60, cy + sy * 168), 13); flower((cx + sx * 134, cy + sy * 84), 13)
    n = rg.randn(h, w, 1) * 7 + (np.arange(h)[:, None, None] % 2) * 7 - 3; a = a * .66 + np.array([170, 164, 158]) * .34; cv2.imwrite(str(D / "rug.png"), np.clip(a + n, 0, 255).astype(np.uint8))
for f in (portrait, damask, rug): f()
A = [cv2.imread(str(D / f"{n}.png")) for n in ("portrait", "damask", "rug")]; cv2.imwrite(str(D / "sheet.jpg"), np.hstack([cv2.resize(a, (round(a.shape[1] * 768 / a.shape[0]), 768)) for a in A]))
