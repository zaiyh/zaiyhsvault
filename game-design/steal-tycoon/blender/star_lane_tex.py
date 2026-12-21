"""Yellow star carpet for the Star Side lane (copy of STB's clover lane idea, own look): tileable 1024 colour + normal."""
import math, random, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
N = 1024; random.seed(7)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'starlane')
def star(cx, cy, r, rot):
    return [(cx + (r if i % 2 == 0 else r * 0.45) * math.cos(rot + i * math.pi / 5), cy + (r if i % 2 == 0 else r * 0.45) * math.sin(rot + i * math.pi / 5)) for i in range(10)]
col = Image.new('RGB', (N, N), (255, 196, 30)); h = Image.new('L', (N, N), 0)
dc, dh = ImageDraw.Draw(col), ImageDraw.Draw(h)
# soft woven noise so it reads as carpet up close
noise = (np.random.default_rng(3).normal(0, 6, (N, N, 1))).astype(np.int16)
pts = []
for _ in range(4000):  # spaced stars, tileable (capped tries)
    if len(pts) >= 18: break
    x, y = random.uniform(0, N), random.uniform(0, N)
    if all(min(abs(x - a), N - abs(x - a)) ** 2 + min(abs(y - b), N - abs(y - b)) ** 2 > 170 ** 2 for a, b in pts): pts.append((x, y))
for i, (x, y) in enumerate(pts):
    r = random.uniform(48, 82); rot = random.uniform(0, 2 * math.pi)
    fill = (255, 236, 140) if i % 3 else (242, 140, 10)
    for ox in (-N, 0, N):
        for oy in (-N, 0, N):
            p = star(x + ox, y + oy, r, rot)
            dc.polygon(star(x + ox, y + oy, r + 7, rot), fill=(214, 128, 0)); dc.polygon(p, fill=fill)
            dh.polygon(star(x + ox, y + oy, r + 7, rot), fill=160); dh.polygon(p, fill=255)
for i in range(60):  # tiny sparkles
    x, y = random.uniform(0, N), random.uniform(0, N)
    for ox in (-N, 0, N):
        for oy in (-N, 0, N):
            dc.polygon(star(x + ox, y + oy, 12, 0.3), fill=(255, 250, 215)); dh.polygon(star(x + ox, y + oy, 12, 0.3), fill=200)
a = np.clip(np.asarray(col).astype(np.int16) + noise, 0, 255).astype(np.uint8)
Image.fromarray(a).save(os.path.join(OUT, 'T_StarCarpet.png'))
hh = np.asarray(h.filter(ImageFilter.GaussianBlur(2.5))).astype(np.float32) / 255.0
gx = (np.roll(hh, -1, 1) - np.roll(hh, 1, 1)) * 3.0; gy = (np.roll(hh, -1, 0) - np.roll(hh, 1, 0)) * 3.0
n = np.dstack([-gx, -gy, np.ones_like(hh)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
Image.fromarray(((n * 0.5 + 0.5) * 255).astype(np.uint8)).save(os.path.join(OUT, 'T_StarCarpet_N.png'))
print('ok', OUT)
