"""Paint the space behind the Anti-Spiral after zaiyh's reference (projects/sky-drill/ref_sky_watcher.webp): near-black
navy, teal-green nebula wisps, a soft crimson-pink band running low-left to high-right, sparkling stars, a small orange
planet and a big teal one. 1024x1024, centre = the face (it covers the middle ~40%), so the detail sits around it.
usage: python space_backdrop.py out.png"""
import sys, numpy as np, cv2

N = 1024
rng = np.random.default_rng(7)
y, x = np.mgrid[0:N, 0:N].astype(np.float32) / N - 0.5

def noise(scale, stretch=1.0, ang=0.45):
    # smooth fractal noise, stretched along the band's direction so the wisps streak like the painting
    out = np.zeros((N, N), np.float32)
    for o in range(5):
        k = int(scale * 2 ** o) + 2
        g = cv2.resize(rng.standard_normal((k, max(2, int(k / stretch)))).astype(np.float32), (N, N), interpolation=cv2.INTER_CUBIC)
        out += g / 2 ** o
    M = cv2.getRotationMatrix2D((N / 2, N / 2), np.degrees(ang), 1.0)
    out = cv2.warpAffine(out, M, (N, N), borderMode=cv2.BORDER_REFLECT)
    return (out - out.min()) / (out.max() - out.min())

img = np.zeros((N, N, 3), np.float32)
img[:] = (0.022, 0.026, 0.045)                       # BGR-free: RGB order, converted at save
# teal / green nebula haze in broad diagonal streaks
neb = noise(3, stretch=3.0) ** 2.2
img += neb[..., None] * np.array([0.05, 0.20, 0.19]) * 0.9
neb2 = noise(4, stretch=2.5, ang=0.55) ** 3
img += neb2[..., None] * np.array([0.07, 0.17, 0.10]) * 0.8
# the crimson-pink band: low-left to high-right, soft edges, streaky inside
ang = np.radians(24)
d = (x * np.sin(ang) + y * np.cos(ang)) + 0.04           # distance across the band
streak = noise(6, stretch=6.0, ang=-ang)
band = np.exp(-(d / 0.10) ** 2) * (0.25 + 1.0 * streak ** 1.5)
core = np.exp(-(d / 0.03) ** 2) * (0.1 + 0.9 * streak ** 2)
img += band[..., None] * np.array([0.36, 0.03, 0.10]) + core[..., None] * np.array([0.62, 0.16, 0.30])
# stars: dust, then bright ones, a few with four-point sparkles
for n, r, b in ((5000, 0.6, 0.5), (500, 1.0, 0.9), (60, 1.6, 1.0)):
    layer = np.zeros((N, N), np.float32)
    px, py = rng.integers(0, N, n), rng.integers(0, N, n)
    layer[py, px] = rng.uniform(0.3, 1.0, n) * b
    layer = cv2.GaussianBlur(layer, (0, 0), r) * (6 * r * r)
    img += np.clip(layer, 0, 1.4)[..., None]
for _ in range(14):
    cx, cy, L = rng.integers(40, N - 40), rng.integers(40, N - 40), rng.integers(10, 26)
    s = np.zeros((N, N), np.float32)
    cv2.line(s, (cx - L, cy), (cx + L, cy), 1.0, 1); cv2.line(s, (cx, cy - L), (cx, cy + L), 1.0, 1)
    img += cv2.GaussianBlur(s, (0, 0), 0.8)[..., None] * 0.9
# planets: lit from the upper left, soft terminator
def planet(cx, cy, r, base, light):
    dx, dy = (np.arange(N)[None, :] - cx) / r, (np.arange(N)[:, None] - cy) / r
    rr = dx * dx + dy * dy; m = rr < 1
    z = np.sqrt(np.clip(1 - rr, 0, 1))
    lam = np.clip(-0.55 * dx - 0.45 * dy + 0.7 * z, 0, 1) ** 0.8
    band_ = 0.85 + 0.15 * np.sin(dy * 9 + dx * 2)
    col = (np.array(base)[None, None] * (0.15 + 0.85 * lam[..., None]) + np.array(light)[None, None] * lam[..., None] ** 6) * band_[..., None]
    a = np.clip((1 - rr) * r / 1.5, 0, 1)[..., None]
    return col, a
for cx, cy, r, base, light in ((300, 330, 20, (0.75, 0.38, 0.22), (0.4, 0.3, 0.2)), (760, 830, 70, (0.30, 0.66, 0.72), (0.5, 0.6, 0.6))):
    col, a = planet(cx, cy, r, base, light); img = img * (1 - a) + col * a
img = np.clip(img, 0, 1)
cv2.imwrite(sys.argv[1], (img[..., ::-1] * 255).astype(np.uint8))
print("wrote", sys.argv[1])
