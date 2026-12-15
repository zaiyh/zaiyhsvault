"""Eye-led emotions for a face texture painted on skin (Back Row 2026-12-14, zaiyh: "I want the emotion ... expressed on
their face when they're being shown"). A mouth-only change is a few pixels at shot size, so the eyes carry it:
  sad      heavy upper lids over the iris + a wet line on the lower lid   (on <pre>_sad.png)
  worried  half-heavy lids                                                (on <pre>_worried.png)
  shocked  small irises in wide whites                                    (on <pre>_shocked.png)
Each eye = convex hull of its white + iris pixels in the upper half of the texture (left / right half each).
  python scripts/roblox/eye_emotions.py <neutral.png> <out_prefix>    -> <out_prefix>_<emo>2.png
"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw

K = 4


def load(p): return np.array(Image.open(p).convert("RGB")).astype(int)


def eyes(a):
    """[(hull mask, (x0, y0, x1, y1), iris colour)] for the left and right eye of a neutral face."""
    H, W = a.shape[:2]
    skin = np.median(a[int(H * 0.85):, :], axis=(0, 1))
    mn, mx = a.min(2), a.max(2)
    off = np.abs(a - skin).sum(2) > 90
    white = (mn > 150) & (mx - mn < 50) & off
    band = np.zeros((H, W), bool); band[int(H * 0.2):int(H * 0.62), :] = True
    out = []
    for xa, xb in ((0, W // 2), (W // 2, W)):
        sel = np.zeros_like(band); sel[:, xa:xb] = True
        ys, xs = np.nonzero(white & band & sel)
        assert len(xs) > 30, "no eye white found"
        # the iris can run past the whites (RyoA's dips below them): add saturated off-skin pixels around the whites' box
        bx0, bx1, by0, by1 = xs.min(), xs.max(), ys.min(), ys.max(); pad = int((by1 - by0) * 0.3)
        near = np.zeros_like(band); near[by1 - pad:by1 + pad, bx0 + pad:bx1 - pad + 1] = True   # below the whites only
        ys2, xs2 = np.nonzero(near & off & (mx - mn > 60) & (mx > 110))   # iris colour, not lash ink
        ys, xs = np.concatenate([ys, ys2]), np.concatenate([xs, xs2])
        m = np.zeros((H, W), np.uint8)
        cv2.fillPoly(m, [cv2.convexHull(np.stack([xs, ys], 1).astype(np.int32))], 1)
        m = m.astype(bool)
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        iris = m & ~white & (mx - mn > 40)
        ic = np.median(a[iris], 0) if iris.sum() > 10 else np.array([90, 60, 40])
        out.append((m, (x0, y0, x1, y1), tuple(int(v) for v in ic)))
    return out, skin


def lidline(box, frac, droop):
    x0, y0, x1, y1 = box; h = y1 - y0
    return lambda x: y0 + h * frac + droop * h * abs((x - (x0 + x1) / 2) / max(1, (x1 - x0) / 2)) ** 2


def paint(img, ev, skin, emo):
    img = img.copy(); H, W = img.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
    lidc = np.clip(skin * 0.9, 0, 255); ink = (36, 24, 22)
    strokes = []
    for m, (x0, y0, x1, y1), ic in ev:
        h = y1 - y0
        if emo in ("sad", "worried"):
            f = lidline((x0, y0, x1, y1), 0.45 if emo == "sad" else 0.3, 0.12)
            cover = m & (yy < f(xx))
            g = np.clip((yy - y0) / max(1, h * 0.45), 0, 1)[cover][:, None]
            img[cover] = (lidc * (1 - 0.12 * g)).astype(int)
            strokes.append(("line", [(x, f(x)) for x in np.linspace(x0 + h * 0.05, x1 - h * 0.05, 24)], ink, max(2.5, h * 0.07)))
            if emo == "sad":
                strokes.append(("line", [(x, y1 - h * 0.12 - h * 0.1 * np.sin(np.pi * (x - x0) / (x1 - x0))) for x in np.linspace(x0 + (x1 - x0) * 0.2, x1 - (x1 - x0) * 0.2, 16)], (236, 244, 252), max(1.5, h * 0.035)))
        elif emo == "happy":
            f = lambda x: y1 - h * 0.32 + h * 0.18 * ((x - (x0 + x1) / 2) / max(1, (x1 - x0) / 2)) ** 2
            cover = m & (yy > f(xx))
            img[cover] = lidc.astype(int)
            strokes.append(("line", [(x, f(x)) for x in np.linspace(x0 + h * 0.05, x1 - h * 0.05, 24)], ink, max(2, h * 0.05)))
        elif emo == "shocked":
            wht = np.array([236, 238, 240])
            g = np.clip((yy - y0) / max(1, h), 0, 1)[m][:, None]
            img[m] = (wht - 30 * (1 - g)).astype(int)
            cx, cy, r = (x0 + x1) / 2, (y0 + y1) / 2 + h * 0.05, h * 0.22
            strokes += [("disc", (cx, cy, r), ic, 0), ("disc", (cx, cy, r * 0.45), (16, 12, 12), 0), ("disc", (cx + r * 0.35, cy - r * 0.35, r * 0.22), (255, 255, 255), 0)]
    big = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W * K, H * K), Image.LANCZOS); d = ImageDraw.Draw(big)
    for kind, p, c, w in strokes:
        if kind == "line": d.line([(x * K, y * K) for x, y in p], fill=tuple(int(v) for v in c), width=int(w * K), joint="curve")
        else: x, y, r = p; d.ellipse([((x - r) * K, (y - r) * K), ((x + r) * K, (y + r) * K)], fill=tuple(int(v) for v in c))
    return np.array(big.resize((W, H), Image.LANCZOS))


if __name__ == "__main__":
    neutral, pre = sys.argv[1], sys.argv[2]
    ev, skin = eyes(load(neutral))
    for emo in ("sad", "worried", "shocked"):   # happy: the smile faces stay (smiling-eye lids read as a stripe)
        Image.fromarray(paint(load(f"{pre}_{emo}.png"), ev, skin, emo)).save(f"{pre}_{emo}2.png")
    print("eyes", [b for _, b, _ in ev])
