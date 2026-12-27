"""Class Photo: emotion faces drawn onto the cast's own catalog faces (stage 4: an emotion redraws the eyes and brows, not only the mouth).
Sources: Kid_src.png = texture 14226574706 (the boy and Junie), Hale_src.png = 17813805445, both read from Studio's own cache.
faces.py -> assets/roblox/talkfaces/class-photo/<Who>_<emo>.png + preview.jpg ; faces.py --upload -> ids.json (REC_STUDIO)"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); D = os.path.join(R, "assets/roblox/talkfaces/class-photo")
K = 4                                                              # drawn on a 2048 copy of the 512 source, saved at 1024
INK, SKIN = (16, 11, 18), (231, 180, 144)
# brows (inner lift, outer lift, per side), lid (how far the outer end of the upper lid drops), small = shrunken iris, mouth
KID = {"puzzled": (((4, -2), (16, 12)), 0, 0, "side"), "count_a": (((4, -2), (16, 12)), 0, 0, "o"), "count_b": (((4, -2), (16, 12)), 0, 0, "talk"),
       "worry": (((18, -4), (18, -4)), 1, 0, "frown"), "afraid": (((22, 4), (22, 4)), 0, 1, "wobble"), "shock": (((24, 14), (24, 14)), 0, 1, "gasp"),
       "urgent_a": (((18, 6), (18, 6)), 0, 0, "talk"), "urgent_b": (((18, 6), (18, 6)), 0, 0, "o"), "sadsmile": (((20, -6), (20, -6)), 1, 0, "smile"),
       "calm": (((2, 4), (2, 4)), 0, 0, "smile"), "frown": (((14, -6), (14, -6)), 1, 0, "frown")}
HALE = {"firm": (0, "flat"), "firm_a": (0, "talk"), "firm_b": (0, "o"), "sad": (1, "sad"), "stern": (0, "stern"), "stern_lid": (0, "stern")}
WHO = [("Boy", e) for e in ("puzzled", "count_a", "count_b", "worry", "afraid", "shock", "urgent_a", "urgent_b", "sadsmile")] + [("Junie", "calm"), ("Junie", "frown")] + [("Hale", e) for e in HALE]


def bez(p, n=80):
    t = np.linspace(0, 1, n)[:, None]; a, b, c, d = map(np.float64, p); return (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d
def brush(d, p, w0, w1, w2, col):
    for i, (x, y) in enumerate(p):
        t = i / (len(p) - 1); w = (w0 + (w1 - w0) * t * 2 if t < .5 else w1 + (w2 - w1) * (t - .5) * 2) * K / 2; d.ellipse([x * K - w, y * K - w, x * K + w, y * K + w], fill=col)
def poly(d, p, col): d.polygon([(x * K, y * K) for x, y in p], fill=col)
def erase(im, box, col, soft=3):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rectangle([v * K for v in box], fill=255); im.paste(col, (0, 0), m.filter(ImageFilter.GaussianBlur(soft * K)))
def mouth(im, kind, x, y, lip, k=1.0):
    d = ImageDraw.Draw(im); L = lambda w, c, a=0, b=0, th=6: brush(d, bez([(x - w * k, y + a), (x - w * .4 * k, y + c), (x + w * .4 * k, y + c), (x + w * k, y + b)]), th * .5 * k, th * k, th * .5 * k, lip)
    def hole(w, up, dn, tongue=True, teeth=False):
        t, b = bez([(x - w, y), (x - w * .6, y - up), (x + w * .6, y - up), (x + w, y)]), bez([(x - w, y), (x - w * .8, y + dn), (x + w * .8, y + dn), (x + w, y)]); m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).polygon([tuple(q * K) for q in np.vstack([t, b[::-1]])], fill=255); e = Image.new("RGB", im.size, (84, 28, 34)); ed = ImageDraw.Draw(e)
        if tongue: ed.ellipse([(x - w * .6) * K, (y + dn * .3) * K, (x + w * .6) * K, (y + dn * 1.2) * K], fill=(206, 98, 98))
        if teeth: ed.rectangle([(x - w) * K, (y - up) * K, (x + w) * K, (y - up * .3) * K], fill=(250, 248, 242))
        im.paste(e, (0, 0), m); dd = ImageDraw.Draw(im); brush(dd, t, 3, 5, 3, lip); brush(dd, b, 3, 5, 3, lip)
    {"side": lambda: L(19, -2, 5, -5), "flat": lambda: L(26, -4, 0, 0, 4), "sad": lambda: L(24, -12, 4, 4, 4), "stern": lambda: L(30, -8, 4, 4, 9), "frown": lambda: L(19, -15, 3, 3), "smile": lambda: L(20, 13, -3, -3),
     "wobble": lambda: brush(d, np.array([(x - 24 + 48 * i / 79, y + 4.5 * np.sin(i / 79 * np.pi * 4)) for i in range(80)]), 4, 6, 4, lip),
     "o": lambda: hole(11 * k, 10 * k, 17 * k, False), "talk": lambda: hole(20 * k, 9 * k, 22 * k, True, True), "gasp": lambda: hole(19, 20, 34, False)}[kind]()


def kid(e):
    brows, lid, small, mth = KID[e]; im = Image.open(os.path.join(D, "Kid_src.png")).convert("RGB").resize((512 * K,) * 2, Image.LANCZOS)
    erase(im, (150, 196, 370, 227), SKIN, 1.5); erase(im, (222, 358, 298, 382), (231, 178, 143)); d = ImageDraw.Draw(im); lift = 0
    for s, (bi, bo) in zip((-1, 1), brows):
        X = lambda x: 260.5 + s * x                                # the face is symmetric about x 260.5
        if small:                                                  # frightened: white all round a shrunken iris
            m = Image.new("L", im.size, 0); q = [(X(110), 300), (X(103), 280), (X(90), 264), (X(70), 257), (X(48), 258), (X(33), 274), (X(29), 298), (X(31), 318), (X(42), 334), (X(66), 339), (X(92), 334), (X(107), 319)]
            ImageDraw.Draw(m).polygon([(x * K, y * K) for x, y in q], fill=255); m = m.filter(ImageFilter.GaussianBlur(2 * K)); w = Image.new("RGB", im.size, (250, 248, 247)); wd = ImageDraw.Draw(w); wd.rectangle([0, 0, 512 * K, 268 * K], fill=(206, 200, 214)); w = w.filter(ImageFilter.GaussianBlur(5 * K)); im.paste(w, (0, 0), m); d = ImageDraw.Draw(im)
            cx, cy = X(67), 300
            for rx, ry, c in ((20, 25, (30, 18, 26)), (15, 19, (72, 46, 52)), (9, 12, (14, 8, 14))): d.ellipse([(cx - rx) * K, (cy - ry) * K, (cx + rx) * K, (cy + ry) * K], fill=c)
            d.ellipse([(cx - 11) * K, (cy - 15) * K, (cx - 2) * K, (cy - 5) * K], fill=(255, 255, 255))
        if lid:                                                    # sorrow / worry: the outer end of the upper lid hangs
            a, b = (X(24), 250), (X(142), 300); up = bez([a, (X(58), 246), (X(100), 262), b]); m = Image.new("L", im.size, 0)
            ImageDraw.Draw(m).polygon([(x * K, y * K) for x, y in [(X(20), 226), *map(tuple, up), (X(150), 300), (X(150), 226)]], fill=255); im.paste(SKIN, (0, 0), m.filter(ImageFilter.GaussianBlur(1.2 * K))); d = ImageDraw.Draw(im); brush(d, up, 5, 11, 7, INK)
            for t in (30, 48, 64): x, y = up[t]; poly(d, [(x - 4, y), (x + 4, y), (x + s * 7, y - 11)], INK)
        th = 9 if not small else 8
        brush(d, bez([(X(29), 216 - bi), (X(52), 209 - bi * .8 - 3), (X(82), 204 - bo * .6 - bi * .2), (X(102), 207 - bo)]), th, th - 1, 2.5, INK)
    mouth(im, mth, 260.5, 369, INK); return im.resize((1024, 1024), Image.LANCZOS)


def hale(e):
    sad, mth = HALE[e]; im = Image.open(os.path.join(D, "Hale_src.png")).convert("RGB").resize((512 * K,) * 2, Image.LANCZOS); lip = (120, 62, 60)
    erase(im, (218, 402, 294, 418), (254, 222, 209)); erase(im, (88, 200, 226, 232), (253, 220, 207), 4); erase(im, (290, 200, 434, 232), (253, 220, 207), 4); erase(im, (70, 214, 112, 247), (254, 224, 211), 4); erase(im, (404, 214, 446, 247), (254, 224, 211), 4); d = ImageDraw.Draw(im)
    for s in (-1, 1):
        X = lambda x: 258 + s * x
        bi, bo = (16, -10) if sad else (-4, 4)                      # firm: level and low at the nose; sad: the inner ends lift
        if e == "stern_lid":                                       # the upper lid comes down over the top of the iris, the brow rests on it
            up = bez([(X(36), 277), (X(70), 268), (X(118), 262), (X(170), 281)]); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([(x * K, y * K) for x, y in [(X(30), 236), *map(tuple, up), (X(182), 281), (X(182), 236)]], fill=255)
            im.paste((250, 214, 201), (0, 0), m.filter(ImageFilter.GaussianBlur(1.5 * K))); d = ImageDraw.Draw(im); brush(d, up, 5, 10, 6, (40, 32, 50)); brush(d, bez([(X(32), 265), (X(62), 255), (X(108), 245), (X(156), 241)]), 11, 12, 4, (74, 58, 68)); continue
        if e == "stern": brush(d, bez([(X(34), 266), (X(62), 253), (X(108), 241), (X(156), 236)]), 11, 13, 4, (74, 58, 68)); continue   # low and heavy at the nose, under her fringe; the eyes are untouched
        brush(d, bez([(X(42), 222 - bi), (X(70), 213 - bi * .8), (X(110), 210 - bo), (X(150), 226 - bo)]), 6, 7, 2, (74, 58, 68))
        if sad:
            up = bez([(X(46), 252), (X(80), 246), (X(124), 258), (X(166), 292)]); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([(x * K, y * K) for x, y in [(X(38), 236), *map(tuple, up), (X(176), 296), (X(176), 236)]], fill=255); im.paste((250, 214, 201), (0, 0), m.filter(ImageFilter.GaussianBlur(1.5 * K))); d = ImageDraw.Draw(im); brush(d, up, 4, 9, 5, (40, 32, 50))
    mouth(im, mth, 258, 412, lip, 1.15); return im.resize((1024, 1024), Image.LANCZOS)


if __name__ == "__main__":
    if "--upload" in sys.argv:
        import importlib.util; q = importlib.util.spec_from_file_location("raffle_faces", os.path.join(R, "projects/raffle/studio/faces.py")); m = importlib.util.module_from_spec(q); q.loader.exec_module(m)
        m.send(D, [f"{w}_{e}" for w, e in WHO]); sys.exit()
    S = Image.new("RGB", (5 * 300, 3 * 300))
    for i, (w, e) in enumerate(WHO): im = hale(e) if w == "Hale" else kid(e); im.save(os.path.join(D, f"{w}_{e}.png"), optimize=True); t = im.crop((140, 320, 900, 920) if w != "Hale" else (100, 330, 932, 990)).resize((296, 234)); S.paste(t, (i % 5 * 300, i // 5 * 300 + 20)); ImageDraw.Draw(S).text((i % 5 * 300 + 4, i // 5 * 300 + 4), f"{w} {e}", fill="yellow")
    S.save(os.path.join(D, "preview.jpg"), quality=90); print("drawn", len(WHO))
