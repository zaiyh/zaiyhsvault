"""Talking versions of a Roblox face texture: the drawn mouth is erased in the image itself and an open mouth drawn in
its place, in the face's own ink style. The face is then swapped per frame (closed / mid / wide), the way Old Souls
swaps face decals - no overlay card, so no patch or ring around the mouth (zaiyh, 2026-12-12).

  python scripts/roblox/talk_faces.py <face.png> <out_prefix> <y0> <y1> <style: grin|frown>
optional 6th arg: darkness cut-off for faint mouths (default 90 painted / 160 decal).
y0, y1: fraction of the image height that holds the mouth (and nothing else dark). Writes <out_prefix>_0/1/2.png.
Transparent faces (decals) get the old mouth cleared to alpha 0 so the head shows through; opaque textures
(a face painted on a head mesh) get it inpainted from the skin around it.
"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw

K = 4  # supersample for smooth ink edges


def mouth_box(a, y0, y1, thr=None):
    h = a.shape[0]
    lum = a[..., :3].mean(2)
    # decals: loose enough to catch a line's faint tapered tips; painted skin is darker than 160, so stay strict there
    m = (lum < (thr or (90 if a[..., 3].min() > 200 else 160))) & (a[..., 3] > 40)   # thr: faint painted mouths (Shield Summon maids, ~150)
    m[: int(y0 * h)] = False; m[int(y1 * h):] = False
    ys, xs = np.nonzero(m)
    assert len(xs) > 20, "no mouth found in that band"   # Maid1 draws a 32-px dot mouth
    return xs.min(), ys.min(), xs.max(), ys.max(), m


def erase(a, m, pad):
    m = cv2.dilate(m.astype(np.uint8) * 255, np.ones((pad, pad), np.uint8))
    if a[..., 3].min() < 200:          # decal: clear, the head colour shows through
        # the white teeth inside a grin are not dark: clear the whole hull of the old mouth
        cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cv2.drawContours(m, [cv2.convexHull(np.vstack(cnts))], -1, 255, -1)
        a[m > 0, 3] = 0
    else:                               # painted texture: fill from the skin around it
        a[..., :3] = cv2.inpaint(np.ascontiguousarray(a[..., :3]), m, 9, cv2.INPAINT_TELEA)
    return a


def shape(cx, top, w, depth, bend, n=48):
    """Closed polygon: top edge bends by `bend` (+ = lower in the middle, a smile), bottom is a round bowl."""
    pts = []
    for i in range(n + 1):
        u = i / n; x = cx - w / 2 + w * u; c = 1 - (2 * u - 1) ** 2
        pts.append((x, top + bend * c))
    for i in range(n, -1, -1):
        u = i / n; x = cx - w / 2 + w * u; c = 1 - (2 * u - 1) ** 2
        pts.append((x, top + bend * c + depth * c ** 0.6))
    return pts


def draw(a, box, lv, style, ink):
    x0, y0, x1, y1 = box
    W = (x1 - x0)
    cx = (x0 + x1) / 2
    if style == "grin":
        w = W * (0.78 if lv == 1 else 0.82); top = y0 + (y1 - y0) * 0.15; bend = W * 0.06
        depth = W * (0.22 if lv == 1 else 0.42)
    else:                               # scowl: corners pulled down, the whole mouth arches up like his frown line
        w = W * (0.6 if lv == 1 else 0.66); top = y1 + W * 0.02; bend = -W * (0.17 if lv == 1 else 0.22)
        depth = W * (0.09 if lv == 1 else 0.17)
    big = Image.new("RGBA", (a.shape[1] * K, a.shape[0] * K), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    S = lambda p: [(x * K, y * K) for x, y in p]
    out = shape(cx, top, w, depth, bend)
    d.polygon(S(out), fill=(52, 10, 16, 255))
    # tongue: lower part of the bowl
    tw, th = w * 0.5, depth * 0.45
    tb = top + bend + depth * 0.98
    if style == "grin": d.ellipse([(cx - tw / 2) * K, (tb - th) * K, (cx + tw / 2) * K, (tb + th * 0.4) * K], fill=(196, 72, 82, 255))
    # teeth: upper row for the grin, lower row for the frown
    if style == "grin":
        d.polygon(S(shape(cx, top, w * 0.86, depth * 0.26, bend)), fill=(250, 250, 250, 255))
    else:  # upper teeth hugging the arched top edge
        d.polygon(S(shape(cx, top, w * 0.7, depth * 0.22, bend)), fill=(236, 230, 214, 255))
    # keep everything inside the mouth, then ink the outline
    mask = Image.new("L", big.size, 0); ImageDraw.Draw(mask).polygon(S(out), fill=255)
    big.putalpha(Image.fromarray(np.minimum(np.array(big)[..., 3], np.array(mask))))
    d = ImageDraw.Draw(big)
    d.line(S(out + out[:1]), fill=(*ink, 255), width=int(ink_w * K), joint="curve")
    r = ink_w * K / 2
    for x, y in (out[0], out[len(out) // 2 - 1]):  # round the corners
        d.ellipse([x * K - r, y * K - r, x * K + r, y * K + r], fill=(*ink, 255))
    small = big.resize((a.shape[1], a.shape[0]), Image.LANCZOS)
    base = Image.fromarray(a)
    base.alpha_composite(small)
    return np.array(base)


if __name__ == "__main__":
    src, pre, fy0, fy1, style = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
    a = np.array(Image.open(src).convert("RGBA"))
    x0, y0, x1, y1, m = mouth_box(a, fy0, fy1, float(sys.argv[6]) if len(sys.argv) > 6 else None)
    ink = tuple(int(v) for v in np.median(a[m][:, :3], 0))   # the face's own ink colour
    # match the face's own stroke
    ink_w = max(4, min((y1 - y0) * 0.18, (x1 - x0) * 0.07) if style == "grin" else (x1 - x0) * 0.025)
    Image.fromarray(a).save(f"{pre}_0.png")
    blank = erase(a.copy(), m, max(5, int(ink_w)))
    for lv in (1, 2):
        Image.fromarray(draw(blank.copy(), (x0, y0, x1, y1), lv, style, ink)).save(f"{pre}_{lv}.png")
    print(pre, "mouth box", (x0, y0, x1, y1), "ink", ink)
