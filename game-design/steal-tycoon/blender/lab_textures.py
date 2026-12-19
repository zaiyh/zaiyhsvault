"""Seamless detail textures for the lab kit (grey detail maps x per-MI colour in UE, plus DirectX normal maps).
python lab_textures.py <out_dir>      -> T_<name>.png and T_<name>_N.png, 1024 px, tile seamlessly.
Physical size of one tile: Panel 2 m, Metal 1 m, Floor 1 m, Slime 2 m.
"""
import sys, os, numpy as np
from PIL import Image
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
N = 1024; rng = np.random.default_rng(7)
yy, xx = np.mgrid[0:N, 0:N]

def noise(scale_px, ax=1.0, ay=1.0):
    """Periodic gaussian-filtered noise, ~unit std. ax/ay stretch the blobs along x/y."""
    f = np.fft.fft2(rng.standard_normal((N, N)))
    fy, fx = np.meshgrid(np.fft.fftfreq(N), np.fft.fftfreq(N), indexing='ij')
    g = np.exp(-((fx * scale_px * ax) ** 2 + (fy * scale_px * ay) ** 2) * 2 * np.pi ** 2)
    n = np.real(np.fft.ifft2(f * g)); return (n - n.mean()) / (n.std() + 1e-9)

def blur(a, s):
    fy, fx = np.meshgrid(np.fft.fftfreq(N), np.fft.fftfreq(N), indexing='ij')
    return np.real(np.fft.ifft2(np.fft.fft2(a) * np.exp(-(fx ** 2 + fy ** 2) * (s ** 2) * 2 * np.pi ** 2)))

def seams(period, width):
    """1 on grid lines (periodic), soft edges."""
    dx = np.minimum(xx % period, period - xx % period); dy = np.minimum(yy % period, period - yy % period)
    d = np.minimum(dx, dy); return np.clip(1 - (d - width / 2) / 1.5, 0, 1)

def rivets(period, inset, r):
    m = np.zeros((N, N))
    for cx in (inset, period - inset):
        for cy in (inset, period - inset):
            px = (xx - cx) % period; py = (yy - cy) % period
            px = np.minimum(px, period - px); py = np.minimum(py, period - py)
            d = np.hypot(px, py); m = np.maximum(m, np.clip(1 - d / r, 0, 1) ** 0.5)
    return m

def save(name, albedo, height, strength):
    a = np.clip(albedo, 0, 1); Image.fromarray((a * 255).astype(np.uint8)).convert('RGB').save(f'{OUT}/T_{name}.png')
    gx = (np.roll(height, -1, 1) - np.roll(height, 1, 1)) * strength
    gy = (np.roll(height, -1, 0) - np.roll(height, 1, 0)) * strength      # +row = down = DirectX green
    n = np.dstack([-gx, gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    Image.fromarray(((n * 0.5 + 0.5) * 255).astype(np.uint8)).save(f'{OUT}/T_{name}_N.png')
    print('TEX', name, round(float(a.mean()), 3), round(float(a.min()), 3), round(float(a.max()), 3))

# Panel: 1 m plates (512 px) with grooves, a split seam on alternate plates, corner rivets, soft grime.
P = 512
s = seams(P, 6); half = ((xx // P + yy // P) % 2 == 0) & (np.abs((yy % P) - P / 2) < 3)
groove = np.maximum(s, half.astype(float))
plate_tone = ((xx // P) * 7 + (yy // P) * 13) % 5 / 5.0 * 0.04
riv = rivets(P, 28, 9)
grime = blur(groove, 14); grime /= grime.max()
alb = 0.93 - plate_tone - 0.45 * groove - 0.10 * grime + 0.025 * noise(40) + 0.015 * noise(6) + 0.05 * riv
save('Panel', alb, -1.6 * groove + 1.0 * riv + 0.04 * noise(30), 6.0)

# Metal: brushed along x, faint scratches.
br = noise(1.5, ax=60, ay=1); sc = (noise(2, ax=1, ay=120) > 2.6).astype(float)
save('Metal', 0.86 + 0.05 * br + 0.04 * noise(80) - 0.06 * sc, 0.3 * br - 0.5 * sc, 3.0)

# Floor: 0.5 m tiles (512 px per tile pair -> 256 px per tile) with diamond tread and scuffs.
T = 256; s = seams(T, 5)
u = ((xx + yy) % 32) - 16; v = ((xx - yy) % 32) - 16
tread = np.clip(1 - (np.abs(u) / 14 + np.abs(v) / 4), 0, 1) * ((xx // 16 + yy // 16) % 2) + \
        np.clip(1 - (np.abs(u) / 4 + np.abs(v) / 14), 0, 1) * ((xx // 16 + yy // 16 + 1) % 2)
scuff = np.clip(noise(25) - 1.2, 0, 1)
save('Floor', 0.88 - 0.45 * s + 0.08 * tread - 0.15 * scuff + 0.03 * noise(60), -1.4 * s + 0.6 * tread, 5.0)

# Slime: rolling blobs + bubble rings.
b = noise(45) + 0.5 * noise(12)
bub = np.zeros((N, N))
for _ in range(60):
    cx, cy, r = rng.integers(0, N), rng.integers(0, N), rng.integers(6, 22)
    px = (xx - cx) % N; py = (yy - cy) % N; px = np.minimum(px, N - px); py = np.minimum(py, N - py)
    d = np.hypot(px, py); bub = np.maximum(bub, np.clip(1 - np.abs(d - r) / 2.5, 0, 1))
save('Slime', 0.72 + 0.12 * b + 0.25 * bub, 0.8 * b + 1.0 * bub, 2.5)

Image.new('RGB', (8, 8), (128, 128, 255)).save(f'{OUT}/T_Flat_N.png'); Image.new('RGB', (8, 8), (255, 255, 255)).save(f'{OUT}/T_White.png')
sheet = Image.new('RGB', (1024, 512))
for i, n in enumerate(('Panel', 'Metal', 'Floor', 'Slime')):
    sheet.paste(Image.open(f'{OUT}/T_{n}.png').resize((256, 256)), (i * 256, 0))
    sheet.paste(Image.open(f'{OUT}/T_{n}_N.png').resize((256, 256)), (i * 256, 256))
sheet.save(f'{OUT}/textures_sheet.jpg', quality=85); print('TEX done')
