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
print("ink", col)
