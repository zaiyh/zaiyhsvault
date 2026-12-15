"""Light (MC) face variants painted into his head texture (zaiyh 2026-12-14: "a sad, straight type of face. And like a
happy face when he's talking to Hana ... just start it"). Face sits in the texture's bottom-left square.
  python scripts/roblox/light_faces.py <head.png> <out_dir>   -> sad.png, happy.png
"""
import sys, os
import cv2
import numpy as np
from PIL import Image, ImageDraw

K = 4
src, out = sys.argv[1], sys.argv[2]
a = np.array(Image.open(src).convert("RGB")); H, W = a.shape[:2]
s = W / 700  # boxes below measured on the 700 px thumbnail


def box(x0, y0, x1, y1, thr):
    m = np.zeros(a.shape[:2], bool)
    sub = a[int(y0 * s):int(y1 * s), int(x0 * s):int(x1 * s)].mean(2) < thr
    m[int(y0 * s):int(y1 * s), int(x0 * s):int(x1 * s)] = sub
    return m


def inpaint(img, m, pad=7):
    m = cv2.dilate(m.astype(np.uint8) * 255, np.ones((pad, pad), np.uint8))
    return cv2.inpaint(np.ascontiguousarray(img), m, 9, cv2.INPAINT_TELEA)


def ink(img, polys, col, wid):
    big = Image.fromarray(img).resize((W * K, H * K), Image.LANCZOS)
    d = ImageDraw.Draw(big)
    for p in polys: d.line([(x * s * K, y * s * K) for x, y in p], fill=col, width=int(wid * s * K), joint="curve")
    return np.array(big.resize((W, H), Image.LANCZOS))


mouth = box(140, 615, 275, 668, 150)
ys, xs = np.nonzero(mouth); col = tuple(int(v) for v in a[ys, xs].min(0) * 0.6 + a[ys, xs].mean(0) * 0.4)
base = inpaint(a, mouth)


def curve(x0, x1, y, bend, n=24):   # bend > 0: corners up (smile); < 0: corners down
    return [(x0 + (x1 - x0) * t, y - bend * (2 * t - 1) ** 2) for t in np.linspace(0, 1, n)]


# sad: flat mouth, corners a touch down; brows lifted at the inner ends
brows = box(35, 436, 375, 471, 165) & ~box(35, 466, 375, 471, 999)
sad = inpaint(base, brows, 9)


def taper(img, pts, w0, w1, c):   # brush stroke, thick end w0 -> thin end w1
    big = Image.fromarray(img).resize((W * K, H * K), Image.LANCZOS); d = ImageDraw.Draw(big)
    n = len(pts)
    for i in range(n - 1):
        w = w0 + (w1 - w0) * i / (n - 2)
        d.line([(pts[i][0] * s * K, pts[i][1] * s * K), (pts[i + 1][0] * s * K, pts[i + 1][1] * s * K)], fill=c, width=int(w * s * K))
        r = w * s * K / 2; d.ellipse([pts[i + 1][0] * s * K - r, pts[i + 1][1] * s * K - r, pts[i + 1][0] * s * K + r, pts[i + 1][1] * s * K + r], fill=c)
    return np.array(big.resize((W, H), Image.LANCZOS))


def arc(x0, y0, x1, y1, sag, n=16):
    return [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, n)]


bc = (40, 26, 20)   # inner ends thick and raised: worried, not angry
sad = taper(sad, arc(170, 451, 50, 474, 6), 6, 1, bc)
sad = taper(sad, arc(242, 451, 362, 474, 6), 6, 1, bc)
nomouth = sad   # worried brows, no mouth: base for sad / worried / shocked
sad = ink(nomouth, [curve(165, 245, 640, -2.5)], col, 3.2)
happy = ink(base, [curve(160, 252, 640, 7)], col, 3.2)
os.makedirs(out, exist_ok=True)
worried = ink(nomouth, [[(170 + 70 * t, 641 + 2.2 * np.sin(t * 3 * np.pi)) for t in np.linspace(0, 1, 30)]], col, 3.0)
big = Image.fromarray(nomouth).resize((W * K, H * K), Image.LANCZOS); dd = ImageDraw.Draw(big)
dd.ellipse([(193 * s * K, 628 * s * K), (219 * s * K, 662 * s * K)], fill=(70, 34, 34), outline=col, width=int(3 * s * K))
shocked = np.array(big.resize((W, H), Image.LANCZOS))
Image.fromarray(worried).save(os.path.join(out, "worried.png")); Image.fromarray(shocked).save(os.path.join(out, "shocked.png"))
Image.fromarray(sad).save(os.path.join(out, "sad.png")); Image.fromarray(happy).save(os.path.join(out, "happy.png"))

# --- v2 (zaiyh 2026-12-14: "I want the emotion ... expressed on their face when they're being shown"): at shot size the
# mouth is a few pixels and his hair hides the brows, so the eyes carry it. sad = heavy lids drooping at the outer
# corners + a wet line on the lower lid; shocked = small irises in wide whites.
skin = tuple(int(v) for v in a[int(560 * s), int(200 * s)])
lid = (30, 20, 18)
EYES = [  # (outer corner, inner corner, iris centre) on the 700 px face
    ((58, 489), (170, 497), (120, 496)),
    ((354, 489), (240, 497), (290, 496)),
]


def opening(img, ox, ix):
    # the open eye as one mask: the convex hull of the eye-white pixels in this eye's box (an almond, iris included)
    x0, x1, y0, y1 = int(min(ox, ix) * s), int(max(ox, ix) * s), int(474 * s), int(516 * s)
    sub = img[y0:y1, x0:x1].astype(int); mn, mx = sub.min(2), sub.max(2)
    ys, xs = np.nonzero((mn > 120) & (mx - mn < 40))
    m = np.zeros(img.shape[:2], np.uint8)
    hull = cv2.convexHull(np.stack([xs + x0, ys + y0], 1).astype(np.int32))
    cv2.fillPoly(m, [hull], 1)
    return m.astype(bool)


def droop(img, k):
    # heavy lids: the open eye above a new, lower lid line turns lid-coloured; ink the lid on top
    img = img.copy().astype(int); lines = []; yy, xx = np.mgrid[0:H, 0:W]
    for (ox, oy), (ix, iy), (cx, cy) in EYES:
        f = lambda t: oy + (iy - oy) * t + 3 * k - 1.5 * np.sin(np.pi * t)
        t = np.clip((xx / s - ox) / (ix - ox), 0, 1); ly = f(t) * s
        m = opening(img, ox, ix) & (yy < ly)
        g = np.clip((yy - (ly - 12 * s)) / (12 * s), 0, 1)[m]
        img[m] = np.stack([214 - 22 * g, 160 - 20 * g, 130 - 18 * g], 1).astype(int)
        lines.append(([(ox + (ix - ox) * u, f(u)) for u in np.linspace(0.03, 0.97, 20)], ox, ix, iy))
    big = Image.fromarray(img.astype(np.uint8)).resize((W * K, H * K), Image.LANCZOS); d = ImageDraw.Draw(big)
    S = lambda p: (p[0] * s * K, p[1] * s * K)
    for new, ox, ix, iy in lines:
        d.line([S(p) for p in new], fill=lid, width=int(3.6 * s * K), joint="curve")
        wet = [(ix + (ox - ix) * t, iy + 9 * np.sin(np.pi * t)) for t in np.linspace(0.1, 0.45, 8)]
        d.line([S(p) for p in wet], fill=(236, 244, 252), width=int(1.3 * s * K), joint="curve")   # wet lower lid
    return np.array(big.resize((W, H), Image.LANCZOS))


def wide(img):
    # small irises: the open eye is repainted eye-white (shadow under the lid kept), then a smaller iris + pupil + light
    img = img.copy().astype(int); yy = np.mgrid[0:H, 0:W][0]
    for (ox, oy), (ix, iy), (cx, cy) in EYES:
        m = opening(img, ox, ix)
        g = np.clip((yy[m] / s - (cy - 14)) / 20, 0, 1)
        img[m] = np.stack([196 + 36 * g, 204 + 32 * g, 208 + 30 * g], 1).astype(int)
    big = Image.fromarray(img.astype(np.uint8)).resize((W * K, H * K), Image.LANCZOS); d = ImageDraw.Draw(big)
    for _, _, (cx, cy) in EYES:
        R = lambda r, dx=0, dy=0: [((cx + dx - r) * s * K, (cy + dy - r) * s * K), ((cx + dx + r) * s * K, (cy + dy + r) * s * K)]
        d.ellipse(R(9.5), fill=(118, 72, 40)); d.ellipse(R(3.8), fill=(20, 14, 12)); d.ellipse(R(2.1, 3, -4), fill=(255, 255, 255))
    return np.array(big.resize((W, H), Image.LANCZOS))


sad2 = droop(sad, 1.0)
worried2 = droop(worried, 0.5)
shocked2 = wide(shocked)
for n, im in (("sad2", sad2), ("worried2", worried2), ("shocked2", shocked2)): Image.fromarray(im).save(os.path.join(out, n + ".png"))
print("ink", col)
