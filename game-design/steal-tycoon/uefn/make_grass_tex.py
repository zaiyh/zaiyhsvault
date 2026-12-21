"""Tileable stylised grass ground texture (Fortnite-bright, soft mottling + short blade strokes), 1024 px.
.venv python make_grass_tex.py <out.png>"""
import sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N = 1024
rng = np.random.default_rng(7)

def tile_noise(cells, amp):
    # periodic value noise: random grid wrapped, upsampled with bicubic, so the edges tile
    g = rng.random((cells, cells))
    g = np.tile(g, (3, 3))
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((N * 3, N * 3), Image.BICUBIC)
    a = np.asarray(im, dtype=np.float32)[N:2 * N, N:2 * N] / 255.0
    return (a - 0.5) * amp

m = tile_noise(6, 1.0) + tile_noise(16, 0.6) + tile_noise(48, 0.35)
base = np.array([72, 126, 78], np.float32)     # calmer, cooler (2026-12-21): monsters must be the loudest thing
dark = np.array([46, 92, 62], np.float32)
light = np.array([104, 156, 98], np.float32)
t = np.clip(m * 0.9 + 0.5, 0, 1)[..., None]
img = np.where(t < 0.5, dark + (base - dark) * (t * 2), base + (light - base) * ((t - 0.5) * 2))
im = Image.fromarray(img.clip(0, 255).astype(np.uint8))

# blade strokes, drawn on a 3x3 canvas and cropped so they wrap across edges
big = Image.new('RGBA', (N * 3, N * 3), (0, 0, 0, 0))
d = ImageDraw.Draw(big)
random.seed(3)
for _ in range(5200):
    x, y = random.uniform(0, N), random.uniform(0, N)
    L = random.uniform(10, 26)
    ang = random.uniform(-0.5, 0.5)
    c = random.choice([(150, 210, 90, 150), (60, 130, 46, 140), (110, 190, 70, 130)])
    for ox in (0, N, 2 * N):
        for oy in (0, N, 2 * N):
            x0, y0 = x + ox, y + oy
            d.line([(x0, y0), (x0 + L * np.sin(ang), y0 - L * np.cos(ang))], fill=c, width=3)
blades = big.crop((N, N, 2 * N, 2 * N)).filter(ImageFilter.GaussianBlur(0.6))
im = Image.alpha_composite(im.convert('RGBA'), blades).convert('RGB')
im.save(sys.argv[1])
print('saved', sys.argv[1])
