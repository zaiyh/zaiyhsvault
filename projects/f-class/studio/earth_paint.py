"""Packed yard earth, one tile that repeats without a seam -> out/f-class/pics/earth.png (512 px = 13 studs). Send: pics_push.py earth"""
from pathlib import Path; import cv2, numpy as np
D = Path(__file__).resolve().parents[3] / "out/f-class/pics"; N = 512; rg = np.random.RandomState(21); fx = np.fft.fftfreq(N)[None]; fy = np.fft.fftfreq(N)[:, None]
def noise(s, sx=None): n = np.real(np.fft.ifft2(np.fft.fft2(rg.randn(N, N)) * np.exp(-2 * np.pi ** 2 * ((fx * (sx or s)) ** 2 + (fy * s) ** 2)))); return n / n.std()
h = noise(26) * .5 + noise(9) * .3 + noise(3) * .16 + noise(1) * .08; lit = (np.roll(h, 1, 0) - np.roll(h, -1, 0)) + (np.roll(h, 1, 1) - np.roll(h, -1, 1)); v = 1 + .035 * noise(40) + .03 * noise(12) + .22 * np.clip(lit, -.5, .5) + .018 * noise(.8)
a = np.array([112, 154, 186])[None, None] * v[..., None]; damp = np.clip(noise(30) - .9, 0, 1)[..., None] * .22; a = a * (1 - damp) + np.array([74, 108, 138]) * damp
def dot(x, y, r, c, ang):                                                       # drawn over the edges too, so the tile has no seam
    for dx in (-N, 0, N):
        for dy in (-N, 0, N):
            if -12 < x + dx < N + 12 and -12 < y + dy < N + 12: p = (int((x + dx) * 8), int((y + dy) * 8)); cv2.ellipse(a, (p[0] + 8, p[1] + 10), (int(r * 8), int(r * 6)), ang, 0, 360, (62, 88, 112), -1, cv2.LINE_AA, 3); cv2.ellipse(a, p, (int(r * 8), int(r * 6)), ang, 0, 360, c, -1, cv2.LINE_AA, 3); cv2.ellipse(a, (p[0] - 5, p[1] - 6), (int(r * 4), int(r * 2.5)), ang, 0, 360, tuple(min(255, q * 1.1) for q in c), -1, cv2.LINE_AA, 3)
for _ in range(150): g = rg.uniform(.85, 1.12); dot(rg.randint(N), rg.randint(N), rg.choice([1.2, 1.6, 2.2, 3, 4.2], p=[.35, .3, .2, .1, .05]), tuple(float(q * g) for q in ((136, 158, 174), (118, 148, 176), (150, 160, 166))[rg.randint(3)]), rg.randint(180))
cv2.imwrite(str(D / "earth.png"), np.clip(a, 0, 255).astype(np.uint8))
