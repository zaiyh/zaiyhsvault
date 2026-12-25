"""Streetlight: Mr. Pike's emotion faces (plan rows s30-s34, s48-s53: "Pike tired", "tired, talking", "Pike relief (new face)").
Pike is the One More Second teacher (OMS:Harlan) re-dressed; that face ("Accessory (Meshes/nladeAccessory)", texture
106061474953489) had no emotion set: stern low brows, narrow eyes, a thin straight mouth. Stage 4: an emotion face redraws
the EYES and brows, not only the mouth, and the neutral face is never the fallback.

The source is painted (soft shadow round the eyes, flame irises), so nothing is redrawn from scratch: the brow and the eye
are lifted off the flat skin as sprites (alpha from the distance to the skin colour, which rebuilds the original exactly),
then turned, moved and stretched, and the right side is the left side mirrored. Mouths are drawn (the source mouth is a
pale 12 px line that vanishes under his moustache at shot size).

  tired        brows tipped up at the nose, lids a little lower, bags under the eyes, mouth turned down
  tired_talk   the same, mouth open
  relief       brows up and tipped, eyes opened taller with a highlight, a closed smile
  relief_shut  the same brows, eyes shut in two arcs (the long breath out), the smile
  relief_talk  relief with an open smiling mouth

Source: Studio's own cache (scripts can't read a catalog texture): the RBXH file under %LOCALAPPDATA%/Roblox/rbx-storage
holding a KTX2 of the face, decoded with scripts/roblox/ktx2_png.py -> assets/roblox/talkfaces/streetlight/Pike_src.png.
usage: python projects/streetlight/studio/pike_faces.py   -> assets/roblox/talkfaces/streetlight/Pike_<emo>.png + preview.jpg
Upload like the One More Second faces (projects/one-more-second/studio/oms_faces_upload.py); ids in ids.json beside them."""
import os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets", "roblox", "talkfaces", "streetlight")
SKIN = np.array([235, 187, 150], np.float32)
INK = (57, 31, 35)            # his lash and brow ink
LIP = (126, 74, 62)           # darker than the source mouth (174, 131, 107) so it reads under the moustache
N = 1024
SPLIT = 462                   # the row between the left brow (ink ends at 454) and the lash line (starts at 470)
BROW = (110, 380, 470, SPLIT) # x0, y0, x1, y1 of the left brow's box; EYE below it
EYE = (110, SPLIT, 470, 600)
LID_Y = 562                   # the lower lid: eyes stretch and squash from this line
K = 3                         # mouths are drawn K times larger and scaled down (smooth edges)


def load():
    return np.asarray(Image.open(os.path.join(D, "Pike_src.png")).convert("RGB")).astype(np.float32)


def sprites(src):
    """-> (brow, eye): full-size RGBA float sprites of the LEFT brow and eye (colour un-mixed from the skin).
    The brow's ink ends by row 454 and the lash line starts at 470 right across the eye (the soft shadow joins them, so
    they are one dark blob): row SPLIT divides them."""
    diff = np.abs(src - SKIN).max(2)
    a = np.clip(diff / 60.0, 0, 1)
    col = SKIN + (src - SKIN) / np.maximum(a, 1e-3)[:, :, None]
    out = []
    for box in (BROW, EYE):
        m = np.zeros((N, N), np.float32); x0, y0, x1, y1 = box; m[y0:y1, x0:x1] = 1
        out.append(np.dstack([np.clip(col, 0, 255), a * m]))
    return out


def plate(src):
    """The face with brows, eyes and mouth taken off (flat skin there, feathered); the nose stays."""
    m = np.zeros((N, N), np.float32)
    for x0, y0, x1, y1 in ((100, 370, 480, 610), (N - 480, 370, N - 100, 610), (400, 780, 624, 832)):
        m[y0:y1, x0:x1] = 1
    m = cv2.GaussianBlur(m, (0, 0), 6)[:, :, None]
    return src * (1 - m) + SKIN * m


def warp(sp, M):
    pre = np.dstack([sp[:, :, :3] * sp[:, :, 3:4], sp[:, :, 3]])
    w = cv2.warpAffine(pre, M, (N, N), flags=cv2.INTER_LINEAR)
    al = w[:, :, 3]
    return np.dstack([w[:, :, :3] / np.maximum(al, 1e-4)[:, :, None], al])


def over(base, sp):
    a = sp[:, :, 3:4]
    return base * (1 - a) + sp[:, :, :3] * a


def both(base, sp):
    """Composite the left sprite and its mirror image."""
    return over(over(base, sp), sp[:, ::-1])


def turn(cx, cy, deg, dx=0.0, dy=0.0, sy=1.0, y_anchor=None):
    """Affine: stretch in y about y_anchor (sy), turn by deg about (cx, cy) (positive lifts the nose end of the LEFT brow), move."""
    M = cv2.getRotationMatrix2D((cx, cy), deg, 1.0)
    A = np.vstack([M, [0, 0, 1]])
    if sy != 1.0:
        ya = cy if y_anchor is None else y_anchor
        S = np.array([[1, 0, 0], [0, sy, ya * (1 - sy)], [0, 0, 1]], np.float64); A = A @ S
    A[0, 2] += dx; A[1, 2] += dy
    return A[:2].astype(np.float32)


def layer():
    return Image.new("RGBA", (N * K, N * K), (0, 0, 0, 0))


def put(base, img, blur=0.0):
    img = img.resize((N, N), Image.LANCZOS)
    if blur: img = img.filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(img).astype(np.float32)
    return over(base, np.dstack([a[:, :, :3], a[:, :, 3] / 255.0]))


def stroke(d, pts, w0, w1, col):
    """A line through pts whose width runs w0 at the ends to w1 in the middle (brush-like, as his lash lines are)."""
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        t = i / (n - 1); w = (w0 + (w1 - w0) * (1 - (2 * t - 1) ** 2)) * K / 2
        d.ellipse([x * K - w, y * K - w, x * K + w, y * K + w], fill=col)


def arc(x0, y0, x1, y1, bend, n=260):   # bend > 0 bows upward
    return [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - bend * (1 - (2 * t - 1) ** 2)) for t in np.linspace(0, 1, n)]


def mouth(base, kind):
    L = layer(); d = ImageDraw.Draw(L); cx = 511
    if kind == "frown":
        stroke(d, arc(cx - 84, 818, cx + 84, 818, 13), 5, 12, LIP + (255,))
    elif kind == "smile":
        stroke(d, arc(cx - 104, 796, cx + 104, 796, -26), 6, 13, LIP + (255,))
        for s in (-1, 1): stroke(d, arc(cx + s * 104, 796, cx + s * 118, 786, 2 * s, 40), 4, 7, LIP + (255,))   # the corners tuck up
    elif kind in ("talk", "smile_talk"):
        if kind == "talk":                                            # a small tired oval: no smile in it
            w, depth = 50, 30; th = np.linspace(np.pi, 0, 80)
            up = [(cx + w * np.cos(t), 822 - 22 * np.sin(t)) for t in th]; lo = [(cx + w * np.cos(t), 822 + depth * np.sin(t)) for t in th[::-1]]
        else:                                                         # a wide open smile: corners up, deep bow
            w, depth = 96, 66
            up = arc(cx - w, 778, cx + w, 778, -18, 80); lo = arc(cx + w, 778, cx - w, 778, -depth, 80)
        poly = [(x * K, y * K) for x, y in up + lo]
        d.polygon(poly, fill=(92, 38, 40, 255))
        M = Image.new("L", L.size, 0); ImageDraw.Draw(M).polygon(poly, fill=255)
        T = layer(); td = ImageDraw.Draw(T)
        ty = max(y for _, y in lo)
        td.ellipse([(cx - w * 0.62) * K, (ty - depth * 0.42) * K, (cx + w * 0.62) * K, (ty + depth * 0.5) * K], fill=(196, 96, 98, 255))   # tongue
        td.rectangle([(cx - w) * K, (min(y for _, y in up) - 4) * K, (cx + w) * K, (min(y for _, y in up) + (13 if kind == "talk" else 17)) * K], fill=(246, 238, 228, 255))  # upper teeth
        L.paste(T, (0, 0), Image.composite(T.split()[3], Image.new("L", L.size, 0), M))
        stroke(d, up + lo + up[:1], 8, 8, LIP + (255,))
    return put(base, L)


def bags(base):
    L = layer(); d = ImageDraw.Draw(L)
    for s in (0, 1):
        f = (lambda x: N - x) if s else (lambda x: x)
        stroke(d, [(f(x), y) for x, y in arc(196, 592, 402, 590, -15)], 3, 7, (176, 124, 100, 210))
        stroke(d, [(f(x), y) for x, y in arc(236, 612, 372, 611, -9)], 2, 4, (190, 140, 112, 150))
    return put(base, L, 1.6)


def shut(base):
    """Eyes shut in two arcs where the eyes were, with his soft brown shadow under them."""
    S = layer(); sd = ImageDraw.Draw(S); L = layer(); d = ImageDraw.Draw(L)
    for s in (0, 1):
        f = (lambda x: N - x) if s else (lambda x: x)
        sd.ellipse([min(f(150), f(430)) * K, 498 * K, max(f(150), f(430)) * K, 572 * K], fill=(172, 118, 92, 120))
        stroke(d, [(f(x), y) for x, y in arc(152, 548, 428, 540, 36)], 6, 22, INK + (255,))
        for k, (x, y, dx, dy) in enumerate(((160, 545, -22, 12), (182, 531, -20, 2))):                     # two lashes at the outer corner
            stroke(d, [(f(x + dx * t), y + dy * t) for t in np.linspace(0, 1, 30)], 7, 4, INK + (255,))
    base = put(base, S, 9)
    return put(base, L)


def shine(base, sy):
    """Two highlights in each iris (wet, opened eyes). Iris centre in the source: (330, 524) and its mirror."""
    L = layer(); d = ImageDraw.Draw(L); cy = LID_Y - (LID_Y - 524) * sy
    for cx in (330, N - 330):
        d.ellipse([(cx - 22) * K, (cy - 24) * K, (cx - 2) * K, (cy - 8) * K], fill=(255, 255, 255, 245))
        d.ellipse([(cx + 8) * K, (cy + 6) * K, (cx + 17) * K, (cy + 14) * K], fill=(255, 255, 255, 220))
    return put(base, L, 0.6)


def face(emo, src, brow, eye):
    f = plate(src); bcx, bcy = 283, 443
    if emo.startswith("tired"):
        f = both(f, warp(eye, turn(290, LID_Y, 0, dy=3, sy=0.84, y_anchor=LID_Y)))
        f = bags(f)
        f = both(f, warp(brow, turn(bcx, bcy, 13, dy=-12)))
        f = mouth(f, "talk" if emo.endswith("talk") else "frown")
    else:
        sy = 1.24
        if emo == "relief_shut": f = shut(f)
        else: f = shine(both(f, warp(eye, turn(290, LID_Y, 0, sy=sy, y_anchor=LID_Y))), sy)
        f = both(f, warp(brow, turn(bcx, bcy, 10, dy=-40 if emo != "relief_shut" else -26)))
        f = mouth(f, "smile_talk" if emo.endswith("talk") else "smile")
    return Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))


if __name__ == "__main__":
    src = load(); brow, eye = sprites(src)
    back = both(plate(src), eye); back = both(back, brow)        # self-check: the sprites put back must rebuild the source
    err = np.abs(back - src)[370:610].mean()
    assert err < 1.5, "sprites do not rebuild the source (mean error %.2f)" % err
    names = ["tired", "tired_talk", "relief", "relief_shut", "relief_talk"]; made = [Image.fromarray(src.astype(np.uint8))]
    for e in names:
        im = face(e, src, brow, eye); im.save(os.path.join(D, "Pike_%s.png" % e)); made.append(im)
    sheet = Image.new("RGB", (len(made) * 340, 340), (20, 20, 20))
    for i, im in enumerate(made): sheet.paste(im.resize((336, 336), Image.LANCZOS), (i * 340 + 2, 2))
    sheet.save(os.path.join(D, "preview.jpg"), quality=88)
    print("rebuild error %.2f; wrote" % err, ", ".join(names), "+ preview.jpg (source first)")
