"""Emotion mouths for a face texture painted on skin (anime face accessories, Back Row 2026-12-14: zaiyh "focus on the
facial emotions ... don't just have still faces"). Finds the drawn mouth below the eyes, inpaints it from the skin, and
draws sad / happy / worried / shocked mouths in the face's own ink. Eyes are left as drawn.
  python scripts/roblox/cast_emotions.py <face.png> <out_prefix> [y0,y1] [dark]   -> <out_prefix>_<emo>.png
  y0,y1: fraction band holding the whole mouth (an open grin taller than 0.07 H, e.g. a fanged smile): erased in full.
  dark:  the mouth is ink darker than the skin (blush on dark skin is not darker, so it is not taken for the mouth).
"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw

K = 4
src, pre = sys.argv[1], sys.argv[2]
opts = sys.argv[3:]
BAND = next((tuple(map(float, o.split(","))) for o in opts if "," in o), None)
DARK = "dark" in opts
a = np.array(Image.open(src).convert("RGB")); H, W = a.shape[:2]
lum = a.mean(2)
skin = np.median(a[int(H * 0.85):, :], axis=(0, 1)); sl = skin.mean()
# the mouth: pixels clearly off the skin colour in the lower middle, under the eyes
diff = np.abs(a.astype(float) - skin).sum(2)
off = (lum < sl - 25) if DARK else (diff > 45)
by0, by1 = BAND or (0.6, 0.9)
band = np.zeros_like(diff, bool); band[int(H * by0):int(H * by1), int(W * 0.4):int(W * 0.6)] = True   # narrow: RyoA's scar line ran into a wider band
m = off & band
ys, xs = np.nonzero(m)
assert len(xs) > 20, "no mouth found"
if not BAND:   # the lowest cluster is the mouth (a nose may sit above it): keep rows within 0.07 H of the bottom-most mark
    y_lo = ys.max(); keep = ys > y_lo - 0.07 * H; ys, xs = ys[keep], xs[keep]
x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
# erase wider than we searched, on the mouth's rows only (a wide mouth runs past the narrow band)
ex0, ex1 = (0.25, 0.75) if BAND else (0.34, 0.66)
mm = np.zeros_like(m); mm[max(0, y0 - 6):y1 + 7, int(W * ex0):int(W * ex1)] = True; mm &= off
ys, xs = np.nonzero(mm); x0, x1 = xs.min(), xs.max()
cx, cy, mw = (x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0, W * 0.06)
if BAND: cy, mw = y0 + (y1 - y0) * 0.4, min(mw, W * 0.2)   # a closed mouth where the open one's upper lip sat
ink = tuple(int(v) for v in np.clip(a[ys, xs].min(0) * 0.7 + skin * 0.1, 0, 255))
mk = cv2.dilate(mm.astype(np.uint8) * 255, np.ones((9, 9), np.uint8))
base = cv2.inpaint(np.ascontiguousarray(a), mk, 9, cv2.INPAINT_TELEA)
lw = max(2.5, H / 700 * 3.2)


def draw(fn):
    big = Image.fromarray(base).resize((W * K, H * K), Image.LANCZOS); d = ImageDraw.Draw(big)
    fn(d, lambda x, y: (x * K, y * K))
    return big.resize((W, H), Image.LANCZOS)


def curve(x0, x1, y, bend, n=24):
    return [(x0 + (x1 - x0) * t, y - bend * (2 * t - 1) ** 2) for t in np.linspace(0, 1, n)]


def line(d, P, pts, w=lw): d.line([P(x, y) for x, y in pts], fill=ink, width=int(w * K), joint="curve")


def ellipse(d, P, x0, y0, x1, y1, fill):
    d.ellipse([*P(x0, y0), *P(x1, y1)], fill=fill, outline=ink, width=int(lw * K))


s = mw / 2
EMO = {
    "sad": lambda d, P: line(d, P, curve(cx - s * 0.8, cx + s * 0.8, cy, -s * 0.22)),
    "happy": lambda d, P: line(d, P, curve(cx - s, cx + s, cy, s * 0.3)),
    "worried": lambda d, P: line(d, P, [(cx - s * 0.7 + s * 1.4 * t, cy + s * 0.06 * np.sin(t * 3 * np.pi)) for t in np.linspace(0, 1, 30)]),
    "shocked": lambda d, P: ellipse(d, P, cx - s * 0.42, cy - s * 0.4, cx + s * 0.42, cy + s * 0.55, (70, 34, 34)),
}
for k, fn in EMO.items(): draw(fn).save(f"{pre}_{k}.png")
print(src, "mouth", int(cx), int(cy), int(mw), "ink", ink)
