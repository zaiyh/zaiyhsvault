"""Seamless detail textures for the lab kit (grey detail maps x per-MI colour in UE, plus DirectX normal maps).
python lab_textures.py <out_dir>      -> T_<name>.png and T_<name>_N.png, 2048 px, tile seamlessly.
Physical size of one tile: Panel 2 m, Metal 1 m, Floor 1 m, Slime 2 m.
"""
import sys, os, numpy as np
from PIL import Image
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
N = 2048; rng = np.random.default_rng(7)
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
    gy = (np.roll(height, -1, 0) - np.roll(height, 1, 0)) * strength      # green points up (OpenGL): import with flip_green_channel on
    n = np.dstack([-gx, gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    Image.fromarray(((n * 0.5 + 0.5) * 255).astype(np.uint8)).save(f'{OUT}/T_{name}_N.png')
    print('TEX', name, round(float(a.mean()), 3), round(float(a.min()), 3), round(float(a.max()), 3))

# Sharper set (zaiyh 2026-12-22 "the labs are just too low resolution"): 2048 px, crisp plate edges, screws, vents and wear.
def ss(a, b, v): k = np.clip((v - a) / (b - a), 0, 1); return k * k * (3 - 2 * k)
def rect(x0, y0, x1, y1, r):                                      # distance to a rounded rectangle (inside < 0), wraps round the tile
    dx = np.abs((xx - (x0 + x1) / 2 + N / 2) % N - N / 2) - (x1 - x0) / 2 + r; dy = np.abs((yy - (y0 + y1) / 2 + N / 2) % N - N / 2) - (y1 - y0) / 2 + r
    return np.hypot(np.maximum(dx, 0), np.maximum(dy, 0)) + np.minimum(np.maximum(dx, dy), 0) - r
def plate(H, A, x0, y0, x1, y1, r=18, h=1.0, tone=0.0):            # a raised plate: bevel, light worn edge, dark gap round it
    d = rect(x0, y0, x1, y1, r); on = ss(1.5, -1.5, d); H += h * ss(0, -12, d); A[:] = np.where(d < 1.5, A + on * tone, A)
    A += .10 * np.exp(-((d + 7) / 4) ** 2) * (.45 + .55 * WEAR) - .10 * np.exp(-((d + 26) / 18) ** 2) * ss(0, -8, d); return on
def screw(H, A, cx, cy, r, a):
    dx, dy = (xx - cx + N / 2) % N - N / 2, (yy - cy + N / 2) % N - N / 2; d = np.hypot(dx, dy); c, s = np.cos(a), np.sin(a); u, v = dx * c + dy * s, dy * c - dx * s
    H += 1.1 * ss(r, r - 6, d) - .9 * np.exp(-((d - r - 4) / 3) ** 2); slot = ((np.abs(u) < 3) | (np.abs(v) < 3)) & (d < r * .62)
    A += np.where(d < r, .07, 0) - .38 * np.exp(-((d - r - 3) / 3) ** 2) - .42 * slot; H -= 1.0 * slot
def scratches(n, lo, hi, soft=1.1):
    m = np.zeros((N, N))
    for _ in range(n):
        a = rng.uniform(-.5, .5) + (np.pi / 2 if rng.random() < .3 else 0); L = int(rng.uniform(lo, hi)); k = np.arange(-L, L, .7); cx, cy = rng.integers(0, N, 2); b = rng.uniform(-.0006, .0006)
        px, py = cx + k * np.cos(a) - b * k * k * np.sin(a), cy + k * np.sin(a) + b * k * k * np.cos(a); np.maximum.at(m, (py.astype(int) % N, px.astype(int) % N), rng.uniform(.3, 1) * (1 - np.abs(k) / L))
    return np.clip(blur(m, soft) * 2.6, 0, 1)

# Panel (2 m): four 1 m plates that are not alike: plain, split with a vent, hatch with a frame, two halves.
P = N // 2; WEAR = np.clip(.5 + .6 * noise(26), 0, 1); H = np.zeros((N, N)); A = np.full((N, N), .40); g = 9; tones = (.50, .455, .47, .515)
plate(H, A, g, g, P - g, P - g, tone=tones[0]); plate(H, A, P + g, g, N - g, P * .62 - g, tone=tones[1]); plate(H, A, P + g, P * .62 + g, N - g, P - g, tone=tones[3])
plate(H, A, g, P + g, P - g, N - g, tone=tones[2]); plate(H, A, P + g, P + g, P * 1.5 - g, N - g, tone=tones[3]); plate(H, A, P * 1.5 + g, P + g, N - g, N - g, tone=tones[0])
for k in range(7):                                                # the vent
    d = rect(P * 1.22, P * .70 + k * 36, P * 1.78, P * .70 + k * 36 + 17, 8); m = ss(1.5, -1.5, d); H -= 1.3 * ss(2, -7, d); A -= .42 * m; A += .10 * np.exp(-((d - 3) / 2.5) ** 2)
d = rect(P * .17, P * 1.17, P * .83, P * 1.83, 34); H += .8 * ss(0, -10, d) - 1.0 * np.exp(-((d - 5) / 4) ** 2); A += .06 * ss(1, -1, d) - .34 * np.exp(-((d - 5) / 4) ** 2) + .09 * np.exp(-((d + 7) / 4) ** 2) * WEAR
d = rect(P * .42, P * 1.70, P * .58, P * 1.76, 14); H += .9 * ss(0, -9, d); A += -.20 * ss(1, -1, d) + .12 * np.exp(-((d + 5) / 3) ** 2)
for (x0, y0, x1, y1) in ((0, 0, P, P), (P, 0, N, P * .62), (0, P, P, N), (P, P, P * 1.5, N), (P * 1.5, P, N, N)):
    for cx in (x0 + 48, x1 - 48):
        for cy in (y0 + 48, y1 - 48): screw(H, A, cx, cy, 13, rng.uniform(0, 1.57))
sc = scratches(130, 25, 150); run = np.clip(noise(5, ax=1, ay=22) - 1.1, 0, 1) * np.clip(noise(120), 0, 1)
A += .016 * noise(90) + .012 * noise(9) + .011 * noise(1.6) + .11 * sc * WEAR - .10 * run - .05 * np.clip(noise(38) - .9, 0, 1)
save('Panel', A, H + .018 * noise(3) - .12 * sc, 5.0)

# Metal (1 m): fine brushing, speckle and a few real scratches (the old one was long smeared streaks).
br = noise(1.2, ax=26, ay=1); sc = scratches(90, 60, 340); WEAR = np.clip(.5 + .6 * noise(40), 0, 1)
save('Metal', .86 + .022 * br + .02 * noise(110) + .014 * noise(1.5) + .10 * sc * WEAR - .05 * np.clip(noise(30) - 1, 0, 1), .10 * br - .5 * sc, 3.0)

# Floor (1 m): four 0.5 m plates, raised tread bars with worn tops, a screw in each corner, scuffs.
T = N // 2; H = np.zeros((N, N)); A = np.full((N, N), .40); WEAR = np.clip(.5 + .6 * noise(50), 0, 1); q = 64
for a in (0, 1):
    for b_ in (0, 1): plate(H, A, a * T + 7, b_ * T + 7, (a + 1) * T - 7, (b_ + 1) * T - 7, r=14, tone=(.45, .48, .49, .455)[a + 2 * b_])
edge = np.minimum(np.minimum(xx % T, T - xx % T), np.minimum(yy % T, T - yy % T)); field = ss(52, 60, edge)
cx, cy = xx // q, yy // q; u = (xx % q) - q / 2 + .5; v = (yy % q) - q / 2 + .5; s2 = np.where((cx + cy) % 2 == 0, 1, -1); a, b_ = (u + s2 * v) / 1.414, (u - s2 * v) / 1.414
bar = ss(1.0, .72, np.sqrt((a / 27) ** 2 + (b_ / 7.5) ** 2)) * field; H += .9 * bar; A += .11 * bar * (.3 + .7 * WEAR) - .10 * field * ss(1.55, 1.05, np.sqrt((a / 27) ** 2 + (b_ / 7.5) ** 2)) * (1 - bar)
for i in (0, 1):
    for j in (0, 1):
        for dx in (30, T - 30):
            for dy in (30, T - 30): screw(H, A, i * T + dx, j * T + dy, 10, rng.uniform(0, 1.57))
sc = scratches(110, 30, 200); A += .02 * noise(130) + .012 * noise(2) + .08 * sc * WEAR - .13 * np.clip(noise(46) - 1.1, 0, 1)
save('Floor', A, H - .15 * sc, 4.0)

# Slime: layers of ooze with crisp edges + glossy bubbles (redrawn 2026-12-23: it was soft cloud noise, a muddy blur up close).
# Same average brightness as before (0.72), so the belt and tank colours don't change.
def over(d, w): return np.clip(d / w + .5, 0, 1)   # soft step over w pixels
hs = noise(70, 1.5, 1.0) + .35 * noise(26, 1.3, 1.0); gy, gx = np.gradient(hs); gl = np.maximum(np.hypot(gx, gy), .004)
alb = np.full((N, N), .54); hgt = np.zeros((N, N))
for t in (-.75, .15, 1.0):
    d = (hs - t) / gl   # about the distance to this layer's edge, in pixels
    alb -= .13 * np.exp(-np.clip(-d, 0, None) / 12) * (d < 0); alb += .11 * over(d, 3) + .20 * np.exp(-((d - 6) / 3.5) ** 2); hgt += 14 * over(d - 8, 26)
taken = []
for r in np.concatenate([rng.integers(26, 54, 16), rng.integers(12, 24, 46), rng.integers(4, 9, 170)]):
    for _ in range(40):
        cx, cy = rng.integers(0, N, 2)
        if all(np.hypot(min(abs(cx - a), N - abs(cx - a)), min(abs(cy - b), N - abs(cy - b))) > r + q + 5 for a, b, q in taken): break
    else: continue
    taken.append((cx, cy, r)); k = r + 8; ix = np.arange(cx - k, cx + k + 1) % N; iy = np.arange(cy - k, cy + k + 1) % N; w = np.ix_(iy, ix)
    v, u = np.mgrid[-k:k + 1, -k:k + 1] / r; d = np.hypot(u, v); inside = over((1 - d) * r, 2)
    ball = .66 + .16 * np.clip(-(u + v) * .6, -1, 1) + .22 * np.exp(-((d - .84) / .09) ** 2) * (u + v > 0)   # lit from one side, light through the far rim
    ball = np.where(np.hypot((u + .38) / .24, (v + .40) / .17) < 1, 1.0, ball)                               # the shine
    alb[w] = (alb[w] - .22 * np.exp(-np.clip((d - 1) * r, 0, None) / 3) * (d > 1)) * (1 - inside) + ball * inside
    hgt[w] = np.maximum(hgt[w], hgt[w] * (1 - inside) + (hgt[cy, cx] + r * .8 * np.sqrt(np.clip(1 - d * d, 0, 1))) * inside)
alb += .72 - alb.mean()
save('Slime', alb, hgt, 1.0)

Image.new('RGB', (8, 8), (128, 128, 255)).save(f'{OUT}/T_Flat_N.png'); Image.new('RGB', (8, 8), (255, 255, 255)).save(f'{OUT}/T_White.png')
sheet = Image.new('RGB', (1024, 512))
for i, n in enumerate(('Panel', 'Metal', 'Floor', 'Slime')):
    sheet.paste(Image.open(f'{OUT}/T_{n}.png').resize((256, 256)), (i * 256, 0))
    sheet.paste(Image.open(f'{OUT}/T_{n}_N.png').resize((256, 256)), (i * 256, 256))
sheet.save(f'{OUT}/textures_sheet.jpg', quality=85); print('TEX done')
