"""Eyes Down sun textures: square-crop the AI grin sun and make its faceless twin for the crossfade.
The plain sun keeps the grin's own flame rim and black background; the inner disc (where the face is) becomes fractal
plasma mapped through the grin's own plasma colours, blended in at the rim. Writes sun_grin.png + sun_plain.png (1024).
Usage: python make_sun_faces.py <sun_grin_raw.png> <out_dir>
"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter

src, out = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32) / 255
H, W = im.shape[:2]; cy = H // 2                      # the AI sun is centred, wider than the 16:9 frame is tall
row = np.nonzero(im[cy].mean(1) > 0.35)[0]            # disc extent along the centre row (flame tips excluded below)
cx, R = int((row.min() + row.max()) / 2), int((row.max() - row.min()) / 2 * 0.97)
# square canvas holding the whole disc; rows above/below the frame are mirrored back in (rim caps), then resized
v = np.arange(cy - R, cy + R); v = np.abs(v); v = np.where(v > H - 1, 2 * (H - 1) - v, v)
u = np.clip(np.arange(cx - R, cx + R), 0, W - 1)
sq = (im[v][:, u] * 255).astype(np.uint8)
grin = Image.fromarray(sq).resize((1024, 1024), Image.LANCZOS)
g = np.asarray(grin).astype(np.float32) / 255
n = 1024; c = n / 2; r_disc = c                       # the disc fills the square
yy, xx = np.mgrid[0:n, 0:n]; rr = np.hypot(yy - c, xx - c) / r_disc

# colour ramp from the grin's plasma (bright, inside the disc, not the dark face holes or the teeth shadows)
L = g.mean(2); sel = (rr < 0.95) & (L > 0.45)
pl = g[sel]; order = np.argsort(pl.mean(1)); ramp = pl[order][np.linspace(0, len(order) - 1, 256).astype(int)]

rng = np.random.default_rng(1215)                     # fractal noise, a few octaves, swirly via a warp
def octave(s):
    a = rng.random((s, s)).astype(np.float32)
    return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC)).astype(np.float32) / 255
f = sum(octave(s) * w for s, w in [(8, 0.3), (16, 0.25), (32, 0.2), (64, 0.15), (128, 0.1)])
wx, wy = (octave(10) - 0.5) * 110, (octave(10) - 0.5) * 110
f = f[np.clip((yy + wy).astype(int), 0, n - 1), np.clip((xx + wx).astype(int), 0, n - 1)]
f = (f - f.min()) / (f.max() - f.min())
f = np.clip((f - 0.5) * 1.7 + 0.55 - np.clip(rr - 0.6, 0, 1) * 0.6, 0, 1)   # grin-like contrast, darker toward the rim
plasma = ramp[(f * 255).astype(int)]

w = np.clip((0.97 - rr) / 0.05, 0, 1)[..., None]      # 1 inside r 0.92 (mouth corners reach 0.88), original rim beyond 0.97
plain = plasma * w + g * (1 - w)
plain = Image.fromarray((plain * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))

os.makedirs(out, exist_ok=True)
grin.save(os.path.join(out, "sun_grin.png")); plain.save(os.path.join(out, "sun_plain.png"))
# self-check: same rim (outside r 0.9 the two match), different face (inside r 0.5 they differ)
P = np.asarray(plain).astype(np.float32) / 255
assert np.abs(P - g)[rr > 0.98].mean() < 0.03, "rim changed"
assert np.abs(P - g)[rr < 0.5].mean() > 0.05, "face not replaced"
print(f"disc centre ({cx},{cy}) R {R}px (frame half-height {H // 2}); wrote sun_grin.png + sun_plain.png")
