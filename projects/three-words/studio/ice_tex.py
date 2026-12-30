"""Paints the lake's ice: one seamless picture, 48 studs across, 2048 px. Grey = how white the ice is; the colour ramp is applied in Studio (ice_push.py).
Layers: cloudy depth, clear dark windows, white fractures in plates with side cracks, trapped bubbles, wind-swept snow.   ice_tex.py [out dir]"""
import cv2, numpy as np, os, sys
N, rng = 2048, np.random.default_rng(11); OUT = sys.argv[1] if len(sys.argv) > 1 else 'out/three-words/ice'; os.makedirs(OUT, exist_ok=True)
def noise(f, sx=1, sy=1):                                     # seamless soft noise with features about N/f px
    g = np.fft.fft2(rng.standard_normal((N, N))); u = np.fft.fftfreq(N) * N; X, Y = np.meshgrid(u * sx, u * sy); g *= np.exp(-(X * X + Y * Y) / (2 * f * f)); a = np.fft.ifft2(g).real; return (a - a.mean()) / a.std()
def blur(a, s): p = int(4 * s) + 1; return cv2.GaussianBlur(np.pad(a.astype(np.float32), p, mode='wrap'), (0, 0), s)[p:-p, p:-p]
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
cloud = .5 * noise(4) + .33 * noise(10) + .2 * noise(26); a = .47 + .062 * cloud
clear = ss(.75, 1.7, noise(6) + .35 * noise(18)); a -= .125 * clear                                         # clear windows: you see down into the dark
def line(img, p, q, w, v):
    for dx in (-N, 0, N):
        for dy in (-N, 0, N): cv2.line(img, (int((p[0] + dx) * 16), int((p[1] + dy) * 16)), (int((q[0] + dx) * 16), int((q[1] + dy) * 16)), float(v), int(w), cv2.LINE_AA, 4)
def walk(img, p, ang, n, w, v, side=.0):
    for i in range(n):
        k = 1 - .75 * i / n; ang += rng.normal(0, .17); l = rng.uniform(16, 42); q = (p[0] + np.cos(ang) * l, p[1] + np.sin(ang) * l); line(img, p, q, max(1, round(w * k)), v * (.55 + .45 * k))
        if rng.random() < side: walk(img, q, ang + rng.choice([-1, 1]) * rng.uniform(.45, 1.2), int(n * .3) + 2, 1, v * .6)
        p = q
big = np.zeros((N, N), np.float32); fine = np.zeros((N, N), np.float32)
pts = rng.uniform(0, N, (13, 2)); P = np.concatenate([pts + (x, y) for x in (-N, 0, N) for y in (-N, 0, N)])  # plates: edges between neighbouring points
sub = cv2.Subdiv2D((-N - 9, -N - 9, 3 * N + 18, 3 * N + 18)); [sub.insert((float(x), float(y))) for x, y in P]; seen = set()
for f, c in zip(*sub.getVoronoiFacetList([])):
    if not (-200 < c[0] < N + 200 and -200 < c[1] < N + 200): continue
    for u, v in zip(f, np.roll(f, -1, 0)):
        key = tuple(sorted([(round(float(u[0]) % N), round(float(u[1]) % N)), (round(float(v[0]) % N), round(float(v[1]) % N))]))
        if key in seen: continue
        seen.add(key); d = np.array(v) - u; L = np.hypot(*d)
        if L < 60 or rng.random() < .22: continue
        n = max(2, int(L / 34)); nn = np.array([-d[1], d[0]]) / L; off = np.cumsum(rng.normal(0, 7, n + 1)); off -= np.linspace(0, off[-1], n + 1); Q = [u + d * i / n + nn * off[i] for i in range(n + 1)]; w = rng.choice([2, 3, 5])
        for i in range(n):
            line(big, Q[i], Q[i + 1], w, 1)
            if rng.random() < .3: walk(fine, Q[i], np.arctan2(d[1], d[0]) + rng.choice([-1, 1]) * rng.uniform(.4, 1.3), rng.integers(3, 9), 2, .8, .12)
for _ in range(26): walk(fine, rng.uniform(0, N, 2), rng.uniform(0, 6.28), rng.integers(8, 20), 2, .75, .16)
veil = blur(big, 16) * 3.2 * (.6 + .4 * noise(30).clip(-1, 1))                                              # frost standing in the crack under the surface
a += .30 * np.clip(blur(big, .8), 0, 1) + .19 * np.clip(blur(fine, .7), 0, 1) + .12 * np.clip(veil, 0, 1); a -= .10 * np.clip(np.roll(blur(big, 1.6), (4, 3), (0, 1)), 0, 1)   # a thin shadow gives the crack depth
bub = np.zeros((N, N), np.float32)                                                                         # bubbles, in clusters, in the clear windows
for _ in range(34):
    c = rng.uniform(0, N, 2)
    for _ in range(rng.integers(8, 34)):
        p = (c + rng.normal(0, 46, 2)) % N; r = rng.uniform(1.6, 8); o = (int(p[0] * 16), int(p[1] * 16)); v = float(rng.uniform(.35, .9)); cv2.circle(bub, o, int(r * 16), v * .55, -1, cv2.LINE_AA, 4); cv2.circle(bub, o, int(r * 16), v, 1, cv2.LINE_AA, 4)
a += .20 * bub * (.35 + .65 * clear)
sn = noise(5, .45, 1.5) + .4 * noise(16, .5, 1.6) + .22 * noise(70, .4, 1.4); snow = ss(1.0, 2.1, sn); a = a * (1 - .8 * snow) + (.84 + .02 * noise(60)) * .8 * snow   # snow in long wind streaks
a += .005 * noise(220); a = np.clip(a, 0, 1); im = (a * 255).astype(np.uint8); cv2.imwrite(OUT + '/ice.png', im)
far = cv2.resize(blur(a, 5) * .4 + a.mean() * .6, (512, 512), interpolation=cv2.INTER_AREA); cv2.imwrite(OUT + '/far.png', (np.clip(far, 0, 1) * 255).astype(np.uint8))
x = im / 255.; R = np.stack([np.interp(x, [0, .28, .5, .8, 1], c) for c in ([198, 158, 124, 92, 40][::-1][:0] or [70, 118, 198, 240, 252], [48, 92, 172, 232, 246], [26, 58, 140, 220, 240])], -1).astype(np.uint8)
cv2.imwrite('out/three-words/look/ice.jpg', np.hstack([cv2.resize(R, (900, 900), interpolation=cv2.INTER_AREA), R[300:1200, 300:1200]]), [1, 88]); print('mean %.2f' % a.mean())
