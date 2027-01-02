"""Paving for the city: small worn stones in rows of arcs, no seam at the edges -> out/f-class/pics/cobble.png. One tile = 8 studs, a stone about .8."""
import numpy as np, cv2; from pathlib import Path
N = 768; rg = np.random.RandomState(6); n = 10; P = np.array([((i + .5 * (j % 2) + rg.uniform(-.16, .16)) / n, (j + .5 + rg.uniform(-.13, .13)) / n) for j in range(n) for i in range(n)]); y, x = np.mgrid[0:N, 0:N] / N; a, b, k = np.full((N, N), 9.), np.full((N, N), 9.), np.zeros((N, N), int)
for i, (px, py) in enumerate(P):
    dx, dy = np.abs(x - px % 1), np.abs(y - py); dx, dy = np.minimum(dx, 1 - dx), np.minimum(dy, 1 - dy); d = (dx ** 3 + (dy * 1.06) ** 3) ** (1 / 3); m = d < a; b = np.where(m, a, np.minimum(b, d)); k = np.where(m, i, k); a = np.where(m, d, a)
f = np.fft.fftfreq(N); g = lambda s: (lambda q: q / q.std())(np.real(np.fft.ifft2(np.fft.fft2(rg.randn(N, N)) * np.exp(-2 * np.pi ** 2 * s * s * (f[:, None] ** 2 + f[None] ** 2)))))
e = (b - a) * n; t = np.clip(e / .32, 0, 1); t = t * t * (3 - 2 * t); tone = rg.uniform(.82, 1.1, len(P))[k]; hue = rg.uniform(-1, 1, len(P))[k]; L = (.66 + .34 * t) * tone * (1 + .035 * g(3) + .03 * g(18)); gy = np.gradient(cv2.GaussianBlur(t, (0, 0), 5), axis=0) * 9; L = L * (1 + np.clip(gy, -.16, .16))
c = np.stack([L * (150 + 6 * hue), L * (150 + 1 * hue), L * (158 - 7 * hue)], 2); o = Path("out/f-class/pics"); o.mkdir(parents=True, exist_ok=True); cv2.imwrite(str(o / "cobble.png"), np.clip(c, 0, 255).astype(np.uint8)[:, :, ::-1]); print("cobble", c.mean().round())
