"""Emotion versions of a transparent Roblox face decal (round-eyed line faces like 106784400879270): the face's own
brows and mouth are cleared and redrawn in its own ink, and glaring lids cut the tops of the eyes. zaiyh, 2026-12-12:
"they're getting captured ... angry, not happy" - a face must carry the beat's emotion, not the avatar's default grin.

  python scripts/roblox/emotion_faces.py <face.png> <out_prefix> angry|scared
Writes <out_prefix>_<emo>_0/1/2.png: at rest, then talking mid / wide (talk_faces' frown shape).
"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw
import talk_faces as tf

K = 4


def parts(a):
    """Dark strokes split into brows (high up), eyes (big round components) and mouth (lowest)."""
    dark = ((a[..., :3].mean(2) < 160) & (a[..., 3] > 40)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(dark, 8)
    comps = [(i, st[i], cen[i]) for i in range(1, n) if st[i][4] > 60]
    eyes = sorted([c for c in comps if c[1][2] > a.shape[1] * 0.15 and c[1][3] > a.shape[0] * 0.15], key=lambda c: c[2][0])
    assert len(eyes) == 2, f"expected two eye rings, found {len(eyes)}"
    top = min(e[1][1] for e in eyes)
    brows = [c for c in comps if c[2][1] < top + 10 and c not in eyes]
    low = max(e[1][1] + e[1][3] for e in eyes)
    mouth = [c for c in comps if c[2][1] > low]
    return lab, eyes, brows, mouth


def clear(a, lab, comps, pad=7):
    m = np.isin(lab, [c[0] for c in comps]).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((pad, pad), np.uint8))
    a[m > 0, 3] = 0


def make(a, emo):
    """angry: glaring lids, brows down at the inner end, closed scowl. scared: wide eyes, brows up at the inner end, mouth open."""
    a = a.copy()
    lab, eyes, brows, mouth = parts(a)
    ink = (0, 0, 0)
    ring = max(8, int(min(e[1][2] for e in eyes) * 0.075))      # the eye ring's own stroke width
    clear(a, lab, brows)
    big = Image.fromarray(a).resize((a.shape[1] * K, a.shape[0] * K), Image.LANCZOS)
    alpha = np.array(big)
    lids = []
    for k, (i, s, c) in enumerate(eyes):
        x, y, w, h = s[:4]; cx, cy, r = x + w / 2, y + h / 2, max(w, h) / 2
        inner = 1 if k == 0 else -1                               # left eye's inner side is to its right
        p_out = (cx - inner * r * 1.05, cy - r * 0.62)
        p_in = (cx + inner * r * 1.05, cy - r * 0.08)
        lids.append((p_out, p_in, cx, cy, r, inner))
        if emo != "angry": continue
        # clear the ring above the lid line (inside the eye's box, a bit beyond)
        yy, xx = np.mgrid[0:alpha.shape[0], 0:alpha.shape[1]] / K
        t = (xx - p_out[0]) / (p_in[0] - p_out[0])
        ly = p_out[1] + t * (p_in[1] - p_out[1])
        box = (xx > x - 6) & (xx < x + w + 6) & (yy > y - 6) & (yy < y + h + 6)
        alpha[box & (yy < ly - ring * 0.3), 3] = 0
    im = Image.fromarray(alpha)
    d = ImageDraw.Draw(im)
    for p_out, p_in, cx, cy, r, inner in lids:
        S = lambda p: (p[0] * K, p[1] * K)
        if emo == "angry":
            d.line([S(p_out), S(p_in)], fill=(*ink, 255), width=int(ring * 1.15 * K))
            # brow: a thick stroke above the lid, steeper, inner end pulled down hard
            b_out = (cx - inner * r * 1.0, cy - r * 1.12)
            b_in = (cx + inner * r * 0.95, cy - r * 0.5)
        else:  # worried: inner end lifted high above the round, unlidded eye
            b_out = (cx - inner * r * 0.95, cy - r * 1.15)
            b_in = (cx + inner * r * 0.75, cy - r * 1.62)
        n = 24
        for j in range(n):                                        # tapered: thin outside, heavy at the inner end
            u0, u1 = j / n, (j + 1) / n
            q0 = (b_out[0] + (b_in[0] - b_out[0]) * u0, b_out[1] + (b_in[1] - b_out[1]) * u0)
            q1 = (b_out[0] + (b_in[0] - b_out[0]) * u1, b_out[1] + (b_in[1] - b_out[1]) * u1)
            wd = ring * (0.8 + 1.5 * u1)
            d.line([S(q0), S(q1)], fill=(*ink, 255), width=int(wd * K))
            d.ellipse([q1[0] * K - wd * K / 2, q1[1] * K - wd * K / 2, q1[0] * K + wd * K / 2, q1[1] * K + wd * K / 2], fill=(*ink, 255))
        for p in ((p_out, p_in) if emo == "angry" else ()):
            rr = ring * 1.15 * K / 2
            d.ellipse([p[0] * K - rr, p[1] * K - rr, p[0] * K + rr, p[1] * K + rr], fill=(*ink, 255))
    eyes_done = np.array(im.resize((a.shape[1], a.shape[0]), Image.LANCZOS))

    # mouth: clear it, then a closed scowl (an arch, corners down) and the two open talking scowls
    xs = [c[1][0] for c in mouth] + [c[1][0] + c[1][2] for c in mouth]
    ys = [c[1][1] for c in mouth] + [c[1][1] + c[1][3] for c in mouth]
    box = (min(xs), min(ys), max(xs), max(ys))
    m = np.isin(lab, [c[0] for c in mouth])
    blank = tf.erase(eyes_done.copy(), m, 9)
    W = box[2] - box[0]; cx = (box[0] + box[2]) / 2; base = box[3] - W * 0.05
    big = Image.new("RGBA", (a.shape[1] * K, a.shape[0] * K), (0, 0, 0, 0)); d = ImageDraw.Draw(big)
    arch = [(cx - W * 0.34 + W * 0.68 * u, base - W * 0.13 * (1 - (2 * u - 1) ** 2)) for u in np.linspace(0, 1, 40)]
    d.line([(x * K, y * K) for x, y in arch], fill=(*ink, 255), width=int(ring * 1.3 * K), joint="curve")
    for x, y in (arch[0], arch[-1]):
        rr = ring * 1.3 * K / 2; d.ellipse([x * K - rr, y * K - rr, x * K + rr, y * K + rr], fill=(*ink, 255))
    closed = Image.fromarray(blank.copy()); closed.alpha_composite(big.resize(closed.size, Image.LANCZOS))
    tf.ink_w = ring * 1.1
    mb = (box[0], box[1] - W * 0.12, box[2], box[3] - W * 0.12)
    opened = [tf.draw(blank.copy(), mb, lv, "frown", ink) for lv in (1, 2)]
    if emo == "scared":  # a scared face is never closed: small gasp at rest, wider when talking
        return [opened[0], opened[0], opened[1]]
    return [np.array(closed)] + opened


def dread(a):
    """Mind scrambled by something too big to understand (zaiyh: 'a higher dimensional being ... people's minds kind of
    scramble'): pinprick pupils pointing different ways, mismatched brows (one shot up, one knotted), a shaking wavy
    open mouth and a sweat drop. Same image at rest and talking: nobody says a word in this beat."""
    a = a.copy()
    lab, eyes, brows, mouth = parts(a)
    ink = (0, 0, 0)
    ring = max(8, int(min(e[1][2] for e in eyes) * 0.075))
    pupils = [c for c in (cc for cc in [(i, st, cen) for i, st, cen in _comps(a)])
              if any(e[1][0] < c[2][0] < e[1][0] + e[1][2] and e[1][1] < c[2][1] < e[1][1] + e[1][3] for e in eyes)
              and c[1][2] < a.shape[1] * 0.08]
    clear(a, lab, brows); clear(a, lab, mouth, 9)
    for _, st, _ in pupils:                               # pupils sit on the white: paint white over them
        x, y, w, h = st[:4]; a[y - 3:y + h + 3, x - 3:x + w + 3, :3] = 255
    big = Image.fromarray(a).resize((a.shape[1] * K, a.shape[0] * K), Image.LANCZOS)
    d = ImageDraw.Draw(big)
    S = lambda p: (p[0] * K, p[1] * K)
    def dot(p, rad):
        d.ellipse([(p[0] - rad) * K, (p[1] - rad) * K, (p[0] + rad) * K, (p[1] + rad) * K], fill=(*ink, 255))
    def stroke(pts, wd):
        d.line([S(p) for p in pts], fill=(*ink, 255), width=int(wd * K), joint="curve")
        for p in (pts[0], pts[-1]): dot(p, wd / 2)
    (_, s0, _), (_, s1, _) = eyes
    L = (s0[0] + s0[2] / 2, s0[1] + s0[3] / 2, max(s0[2], s0[3]) / 2)
    R = (s1[0] + s1[2] / 2, s1[1] + s1[3] / 2, max(s1[2], s1[3]) / 2)
    # scrambled gaze: tiny pupils, the left one drifting up-out, the right one down-in
    dot((L[0] - L[2] * 0.35, L[1] - L[2] * 0.28), ring * 0.55)
    dot((R[0] - R[2] * 0.22, R[1] + R[2] * 0.3), ring * 0.55)
    # brows: left shot way up and arched, right knotted low and crooked (puzzled)
    u = np.linspace(0, 1, 30)
    stroke([(L[0] - L[2] * 0.95 + L[2] * 1.8 * t, L[1] - L[2] * (1.45 + 0.35 * (1 - (2 * t - 1) ** 2))) for t in u], ring * 1.3)
    stroke([(R[0] - R[2] * 0.9, R[1] - R[2] * 1.05), (R[0] - R[2] * 0.1, R[1] - R[2] * 1.3), (R[0] + R[2] * 0.85, R[1] - R[2] * 1.12)], ring * 1.3)
    # mouth: a small shaking open mouth, its edges a zig-zag wobble
    xs = [c[1][0] for c in mouth] + [c[1][0] + c[1][2] for c in mouth]
    ys = [c[1][1] for c in mouth] + [c[1][1] + c[1][3] for c in mouth]
    W = max(xs) - min(xs); cx = (max(xs) + min(xs)) / 2; cy = (max(ys) + min(ys)) / 2
    n = 9; w = W * 0.62; hgt = W * 0.16
    top = [(cx - w / 2 + w * i / n, cy - hgt / 2 + (ring * 0.6 if i % 2 else -ring * 0.2)) for i in range(n + 1)]
    bot = [(cx + w / 2 - w * i / n, cy + hgt / 2 + (ring * 0.6 if i % 2 else -ring * 0.2)) for i in range(n + 1)]
    d.polygon([S(p) for p in top + bot], fill=(52, 10, 16, 255))
    stroke(top + bot + top[:1], ring * 1.0)
    # sweat drop at the left temple
    sx, sy, sr = L[0] - L[2] * 1.25, L[1] - L[2] * 0.2, L[2] * 0.22
    drop = [(sx + sr * np.sin(t) * (1 - np.cos(t)) * 0.9, sy - sr * 1.6 * np.cos(t)) for t in np.linspace(0, 2 * np.pi, 40)]
    d.polygon([S(p) for p in drop], fill=(180, 225, 255, 255))
    d.line([S(p) for p in drop + drop[:1]], fill=(*ink, 255), width=int(ring * 0.6 * K))
    out = np.array(big.resize((a.shape[1], a.shape[0]), Image.LANCZOS))
    return [out, out, out]


def _comps(a):
    dark = ((a[..., :3].mean(2) < 160) & (a[..., 3] > 40)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(dark, 8)
    return [(i, st[i], cen[i]) for i in range(1, n) if st[i][4] > 20]

if __name__ == "__main__":
    src, pre, emo = sys.argv[1], sys.argv[2], sys.argv[3]
    assert emo in ("angry", "scared", "dread"), "emotions: angry, scared, dread"
    a = np.array(Image.open(src).convert("RGBA"))
    for lv, im in enumerate(dread(a) if emo == "dread" else make(a, emo)):
        Image.fromarray(im).save(f"{pre}_{emo}_{lv}.png")
    print("wrote", pre, emo)
