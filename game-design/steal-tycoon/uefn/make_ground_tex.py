"""Sharper ground (zaiyh 2026-12-22: "I want the ground to be a higher resolution texture"). Real overlapping blades, 2048 px over 8 m
(was 1024 over 12 m = 3x the detail), a bump map so they catch the light, tileable.
.venv python make_ground_tex.py <out_dir>  -> T_GrassGround.png, T_GrassGround_N.png"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
N = 2048; rng = np.random.default_rng(11); OUT = sys.argv[1]
def tn(c):   # tileable soft noise 0..1
    g = np.tile(rng.random((c, c)), (3, 3)); a = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((N * 3, N * 3), Image.BICUBIC), np.float32)[N:2 * N, N:2 * N] / 255; return a
clump = np.clip((tn(7) * .55 + tn(19) * .45 - .5) * 1.25 + .5, 0, 1); hue = tn(5)
col = Image.new('RGB', (N, N), (24, 60, 34)); hgt = Image.new('L', (N, N), 40); dc, dh = ImageDraw.Draw(col), ImageDraw.Draw(hgt)
A = np.array([[30, 84, 42], [48, 122, 50], [84, 164, 58], [118, 190, 76]], float)
K = 52000; order = np.sort(rng.random(K))   # later blades lie on top and are lighter
for i in range(K):
    x, y = rng.random(2) * N; c = clump[int(y), int(x)]; L = rng.uniform(26, 62) * (.7 + .6 * c); an = rng.normal(0, .55) + (hue[int(y), int(x)] - .5) * 2.2; w = rng.uniform(2.2, 4.2)
    dx, dy = np.sin(an) * L, -np.cos(an) * L; bx, by = dx * .3 * rng.uniform(-1, 1) * 0 + dy * rng.uniform(-.16, .16), -dx * rng.uniform(-.16, .16); nx, ny = -dy / L * w, dx / L * w
    t = np.clip(order[i] * .62 + c * .45 + rng.normal(0, .10) - .06, 0, .999) * 3; k = int(t); f = A[k] + (A[min(k + 1, 3)] - A[k]) * (t - k); f[0] += (hue[int(y), int(x)] - .5) * 34; h = int(np.clip(50 + order[i] * 130 + c * 60, 0, 255))
    pts = [(x - nx, y - ny), (x + nx, y + ny), (x + dx * .55 + bx + nx * .75, y + dy * .55 + by + ny * .75), (x + dx + bx * 1.4, y + dy + by * 1.4), (x + dx * .55 + bx - nx * .75, y + dy * .55 + by - ny * .75)]
    lit = tuple(int(np.clip(v, 0, 255)) for v in f); dark = tuple(int(np.clip(v * .72, 0, 255)) for v in f)
    for ox in (0, N, -N):
        if not -80 < x + ox < N + 80: continue
        for oy in (0, N, -N):
            if not -80 < y + oy < N + 80: continue
            p = [(a + ox, b + oy) for a, b in pts]; dc.polygon(p, fill=lit); dc.polygon([p[0], ((p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2), p[3], p[4]], fill=dark); dh.polygon(p, fill=h)
for i in range(70):   # a few tiny flowers so the ground has something to read up close
    x, y = rng.random(2) * (N - 60) + 30; q = [(250, 240, 180), (214, 150, 255), (150, 255, 190)][i % 3]; r = rng.uniform(3.5, 5.5)
    for a in range(5): cx, cy = x + np.cos(a * 1.257) * r * 1.3, y + np.sin(a * 1.257) * r * 1.3; dc.ellipse([cx - r, cy - r, cx + r, cy + r], fill=q); dh.ellipse([cx - r, cy - r, cx + r, cy + r], fill=235)
    dc.ellipse([x - r * .8, y - r * .8, x + r * .8, y + r * .8], fill=(255, 200, 60))
c = np.asarray(col, np.float32); c *= (.92 + .16 * tn(4))[..., None]; Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(OUT + '/T_GrassGround.png')
h = np.asarray(hgt.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255; gx = np.roll(h, 1, 1) - np.roll(h, -1, 1); gy = np.roll(h, 1, 0) - np.roll(h, -1, 0)
n = np.stack([gx * 3.2, -gy * 3.2, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); n[..., 1] *= -1   # UE green points down
Image.fromarray(((n * .5 + .5) * 255).astype(np.uint8)).save(OUT + '/T_GrassGround_N.png'); print('ok', c.mean((0, 1)).round())
