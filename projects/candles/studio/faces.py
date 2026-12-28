"""Candles: every face in the video with a mouth a phone can read (zaiyh 2026-12-27: "their mouths are so small you can't even see them").
Same source faces as before; the mouth is redrawn 2-3x bigger, the children's brows move further, the two friends get their own eye colours.
faces.py -> assets/roblox/talkfaces/candles/*.png + preview.jpg ; faces.py --upload -> ids.json (REC_STUDIO). All coordinates on a 512 face."""
import importlib.util, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
def mod(n, p): q = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(q); q.loader.exec_module(m); return m
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); T = os.path.join(R, "assets/roblox/talkfaces"); D = os.path.join(T, "candles"); os.makedirs(D, exist_ok=True)
F = mod("cp_faces", os.path.join(R, "projects/class-photo/studio/faces.py")); K = F.K
def line(im, x, y, w, c, lip, tilt=0, th=11):                       # a thick line mouth: c > 0 smiles, c < 0 frowns
    F.brush(ImageDraw.Draw(im), F.bez([(x - w, y + tilt), (x - w * .45, y + c), (x + w * .45, y + c), (x + w, y - tilt)]), th * .6, th, th * .6, lip)
def hole(im, x, y, w, up, dn, lip, teeth):                          # an open mouth: dark inside, tongue, a band of teeth
    t, b = F.bez([(x - w, y), (x - w * .55, y - up), (x + w * .55, y - up), (x + w, y)]), F.bez([(x - w, y), (x - w * .85, y + dn), (x + w * .85, y + dn), (x + w, y)])
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([(p[0] * K, p[1] * K) for p in np.vstack([t, b[::-1]])], fill=255); e = Image.new("RGB", im.size, (92, 26, 34)); d = ImageDraw.Draw(e)
    d.ellipse([(x - w * .6) * K, (y + dn * .38) * K, (x + w * .6) * K, (y + dn * 1.2) * K], fill=(222, 104, 106))
    if teeth: d.rectangle([(x - w) * K, (y - 60) * K, (x + w) * K, (y + dn * .16) * K], fill=(252, 250, 245))
    im.paste(e, (0, 0), m); d = ImageDraw.Draw(im); F.brush(d, t, 5, 8, 5, lip); F.brush(d, b, 5, 8, 5, lip)
def mouth(im, kind, x, y, lip, k=1.0):
    {"grin": lambda: hole(im, x, y - 2, 60 * k, -8, 74 * k, lip, True), "talk": lambda: hole(im, x, y + 2, 46 * k, 4, 46 * k, lip, True), "talk2": lambda: hole(im, x, y, 52 * k, -4, 66 * k, lip, True),
     "blow": lambda: hole(im, x, y + 12, 17 * k, 16 * k, 24 * k, lip, False), "flat": lambda: line(im, x, y + 14, 30 * k, -7 * k, lip), "smirk": lambda: line(im, x + 8, y + 4, 46 * k, 20 * k, lip, 12), "gasp": lambda: hole(im, x, y + 18, 32 * k, 34 * k, 42 * k, lip, False), "o": lambda: hole(im, x, y + 14, 22 * k, 22 * k, 30 * k, lip, False),
     "smile": lambda: line(im, x, y + 2, 50 * k, 30 * k, lip), "huh": lambda: hole(im, x, y + 12, 42 * k, 20 * k, 42 * k, lip, False), "side": lambda: line(im, x + 6, y + 14, 42 * k, -6, lip, 10), "frown": lambda: line(im, x, y + 26, 48 * k, -32 * k, lip),
     "wobble": lambda: F.brush(ImageDraw.Draw(im), np.array([(x - 48 * k + 96 * k * i / 79, y + 14 + 9 * np.sin(i / 79 * np.pi * 3)) for i in range(80)]), 6, 11, 6, lip)}[kind]()
F.mouth = mouth
# brows (inner lift, outer lift, per side), hanging lid, shrunken iris, mouth
F.KID.update({"grin": (((26, 8), (26, 8)), 0, 0, "grin"), "unsure": (((20, 0), (20, 0)), 0, 0, "smile"), "puzzled": (((-8, -4), (34, 30)), 0, 0, "huh"), "worry": (((32, -14), (32, -14)), 1, 0, "frown"), "shock": (((34, 24), (34, 24)), 0, 1, "gasp")})
F.KID.update({"sneak": (((-6, 10), (-6, 10)), 0, 0, "smirk"), "count_a": (((-12, 4), (-12, 4)), 0, 0, "talk"), "count_b": (((-12, 4), (-12, 4)), 0, 0, "o"), "still": (((34, 18), (34, 18)), 0, 1, "flat"), "lost": (((34, -8), (34, -8)), 0, 0, "flat"), "sing": (((26, 0), (26, 0)), 0, 0, "talk2"), "blow": (((-6, 0), (-6, 0)), 0, 0, "blow"), "try": (((26, 0), (26, 0)), 0, 0, "smile")})
EYES = {"Boy": None, "Pal": (70, 132, 78), "Kit": (150, 92, 40)}    # Pal = F1 in the green jumper, Kit = F2 in peach
def kid(who, e):
    im = F.kid(e); c = EYES[who]
    if c and e != "shock":                                          # colour the lower half of the big dark iris, keep its shine
        a = np.asarray(im).astype(float); h = a.shape[0]; yy, xx = np.mgrid[0:h, 0:h] * (512 / h); w = np.zeros((h, h))
        for s in (-1, 1): w = np.maximum(w, np.clip(1.25 - (((xx - 260.5 - s * 67) / 27) ** 2 + ((yy - 306) / 36) ** 2), 0, 1))
        w = np.clip(w * 2.2, 0, 1) * np.clip((yy - 278) / 34, 0, 1) * (a.max(2) < 135); a += w[..., None] * (np.array(c) * 1.0 - a) * .85; im = Image.fromarray(a.clip(0, 255).astype("uint8"))
    return im
def arcs(d, X, y, w, h, t, ink):                                    # laughing eyes: two arches
    for s in (-1, 1): F.brush(d, F.bez([(X(s) - w, y), (X(s) - w * .5, y - h), (X(s) + w * .5, y - h), (X(s) + w, y)]), t * .5, t, t * .5, ink)
def adult(src, box, kind, y, lip, k=1.0, x=256, brow=None):         # box = the old mouth; brow = (box, how far it lifts)
    im = Image.open(os.path.join(T, src + ".png")).convert("RGB").resize((512 * K,) * 2, Image.LANCZOS); F.erase(im, box, im.getpixel((int((box[0] - 6) * K), int(box[3] * K))), 3)
    if brow:
        (a, b, c, d), up = brow; q = im.crop((a * K, b * K, c * K, d * K)); F.erase(im, (a, b, c, d), im.getpixel((a * K, (b - 6) * K)), 4)
        m = Image.new("L", q.size, 0); ImageDraw.Draw(m).rectangle([5 * K, 5 * K, q.size[0] - 5 * K, q.size[1] - 5 * K], fill=255); im.paste(q, (a * K, (b - up) * K), m.filter(ImageFilter.GaussianBlur(2 * K)))
    mouth(im, kind, x, y, lip, k)
    if "Kemp" in src: im = Image.fromarray((np.asarray(im) * (np.array([250, 208, 172]) / np.array([255, 227, 213]))).clip(0, 255).astype("uint8"))   # her painted skin came out chalk white beside the others
    return im
MOM, KEMP, MAN = (96, 38, 40), (110, 46, 58), (84, 42, 36); ML, KL, HL = (196, 356, 318, 430), (218, 392, 296, 434), (200, 384, 316, 424)
ADULT = {"Mom_happy": ("eyesdown/Mom_happy", ML, "smile", 372, MOM), "Mom_happy_talk_1": ("eyesdown/Mom_happy", ML, "talk", 372, MOM), "Mom_happy_talk_2": ("eyesdown/Mom_happy", ML, "talk2", 368, MOM), "Mom_uneasy": ("memory-shop/Mom_uneasy", ML, "wobble", 372, MOM),
         "Mom_low": ("memory-shop/Mom_low", ML, "frown", 368, MOM), "Kemp_happy": ("eyesdown/Kemp_happy", KL, "smile", 398, KEMP), "Kemp_shocked": ("eyesdown/Kemp_shocked", KL, "gasp", 392, KEMP, .95, 257, ((76, 204, 440, 240), 22)),
         "Kemp_sad": ("eyesdown/Kemp_happy", KL, "frown", 394, KEMP), "Husband_sad": ("memory-shop/Husband_lost", HL, "frown", 388, MAN),
         "F3_pity": ("memory-shop/F3_pity", HL, "frown", 388, MAN), "Husband_lost": ("memory-shop/Husband_lost", HL, "o", 392, MAN), "Husband_glad": ("memory-shop/Husband_glad", (190, 384, 326, 430), "grin", 388, MAN), "QOldMan_calm": ("memory-shop/QOldMan_calm", HL, "smile", 392, MAN)}
def shut(im, mid, dx, y0, w, box, col, up=0, sk=False):            # closed eyes: the painted ones are filled in from the skin around them, then one lash line each
    import cv2
    n = im.size[0]; f = 512 / n; a = cv2.resize(np.asarray(im), (512, 512), interpolation=cv2.INTER_AREA); m = np.zeros((512, 512), np.uint8)
    for s in (-1, 1): x0, x1 = sorted((mid + s * box[0], mid + s * box[1])); m[box[2]:box[3], int(x0):int(x1)] = 255
    a = cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA); b = cv2.GaussianBlur(a, (0, 0), 9); q = (cv2.GaussianBlur(m, (0, 0), 3) / 255.)[..., None]; a = (a * (1 - q) + b * q).astype("uint8")
    im = Image.fromarray(cv2.resize(a, (n, n), interpolation=cv2.INTER_CUBIC)); d = ImageDraw.Draw(im)
    for s in (-1, 1): F.brush(d, F.bez([(mid + s * dx - w, y0), (mid + s * dx - w * .5, y0 + 22 - up), (mid + s * dx + w * .5, y0 + 22 - up), (mid + s * dx + w, y0)]) * (K / F.K), 7, 12, 7, col)
    return im
def big(im): return im.resize((512 * K,) * 2, Image.LANCZOS)
def puff():                                                         # cheeks blown out, eyes squeezed shut
    im = shut(big(kid("Boy", "blow")), 260.5, 67, 306, 40, (12, 160, 226, 366), F.INK); c = Image.new("L", im.size, 0); d = ImageDraw.Draw(c)
    for s in (-1, 1): d.ellipse([(260 + s * 84 - 46) * K, 336 * K, (260 + s * 84 + 46) * K, 424 * K], fill=150)
    im.paste((238, 128, 118), (0, 0), c.filter(ImageFilter.GaussianBlur(9 * K))); d = ImageDraw.Draw(im)
    for s in (-1, 1): F.brush(d, F.bez([(260 + s * 122, 350), (260 + s * 138, 372), (260 + s * 134, 404), (260 + s * 104, 420)]), 3, 7, 3, (150, 84, 70))
    return im
def blowing(): return shut(big(kid("Boy", "blow")), 260.5, 67, 306, 40, (12, 160, 226, 366), F.INK)
def wish(): return shut(adult("eyesdown/Mom_happy", ML, "blow", 366, MOM), 256, 92, 232, 50, (18, 186, 160, 302), (74, 44, 36))
def tears(im, dx, y):
    d = ImageDraw.Draw(im)
    for s in (-1, 1):
        x = 256 + s * dx; d.ellipse([(x - 13) * K, y * K, (x + 13) * K, (y + 32) * K], fill=(206, 232, 244)); d.polygon([((x - 11) * K, (y + 9) * K), (x * K, (y - 18) * K), ((x + 11) * K, (y + 9) * K)], fill=(206, 232, 244)); d.ellipse([(x - 7) * K, (y + 8) * K, (x - 1) * K, (y + 18) * K], fill=(255, 255, 255))
    return im
def baker_sing():
    im = baker_no(); F.erase(im, (194, 366, 318, 440), im.getpixel((256 * K, 450 * K)), 3); mouth(im, "talk2", 256, 414, MAN, 1.0); return tears(im, 104, 338)
def laugh(): im = adult("memory-shop/QOldMan_calm", HL, "grin", 386, MAN, 1.05); sk = im.getpixel((256 * K, 200 * K)); d = ImageDraw.Draw(im); [d.rectangle([a * K, 226 * K, b * K, 322 * K], fill=sk) for a, b in ((98, 222), (290, 414))]; arcs(d, lambda s: 256 + s * 96, 284, 46, 46, 13, (42, 30, 32)); return im
def baby():                                                         # drawn clean: rubbing the boy's eyes out left lines that read as wrinkles
    im = Image.new("RGB", (512 * K,) * 2, F.SKIN); b = Image.new("L", im.size, 0); d = ImageDraw.Draw(b)
    for s in (-1, 1): d.ellipse([(256 + s * 112 - 38) * K, 338 * K, (256 + s * 112 + 38) * K, 390 * K], fill=120)
    im.paste((236, 130, 124), (0, 0), b.filter(ImageFilter.GaussianBlur(12 * K))); d = ImageDraw.Draw(im)
    for s in (-1, 1):
        x = 256 + s * 72; d.ellipse([(x - 31) * K, 262 * K, (x + 31) * K, 340 * K], fill=F.INK); d.ellipse([(x - 18) * K, 272 * K, (x + 6) * K, 298 * K], fill=(255, 255, 255)); d.ellipse([(x + 4) * K, 312 * K, (x + 16) * K, 325 * K], fill=(255, 255, 255))
        F.brush(d, F.bez([(x - 20, 238), (x - 8, 228), (x + 8, 228), (x + 20, 238)]), 4, 7, 4, (120, 78, 56))
    mouth(im, "grin", 256, 366, (96, 38, 40), .72); return im
def baker_no():                                                     # his fringe hides brows drawn at the usual height and his moustache hides the mouth: eyes lower, heavy sad brows right above them
    im = adult("memory-shop/F3_pity", HL, "frown", 388, MAN); sk = im.getpixel((256 * K, 200 * K)); eyes = im.crop((92 * K, 224 * K, 422 * K, 322 * K)); d = ImageDraw.Draw(im); d.rectangle([90 * K, 176 * K, 424 * K, 322 * K], fill=sk)
    m = Image.new("L", eyes.size, 0); ImageDraw.Draw(m).rectangle([8 * K, 8 * K, eyes.size[0] - 8 * K, eyes.size[1] - 8 * K], fill=255); im.paste(eyes, (92 * K, 250 * K), m.filter(ImageFilter.GaussianBlur(3 * K)))
    for s in (-1, 1): F.brush(d, F.bez([(256 + s * 44, 226), (256 + s * 78, 226), (256 + s * 122, 246), (256 + s * 160, 278)]), 15, 19, 8, (118, 110, 106))
    return im
def smear():                                                        # not a face: yellow icing wiped across a white cuff, see-through round it. Solid blobs read as bananas
    n = 512; m = Image.new("L", (n, n), 0); d = ImageDraw.Draw(m)
    for x, y, a, b in ((120, 150, 78, 44), (200, 172, 92, 50), (300, 150, 100, 38), (396, 168, 66, 26), (452, 160, 34, 12), (150, 214, 40, 40), (322, 196, 30, 30)): d.ellipse([x - a, y - b, x + a, y + b], fill=255)
    for x, y0, y1, w in ((146, 200, 356, 17), (320, 180, 286, 12), (222, 190, 256, 11)): d.rectangle([x - w, y0, x + w, y1], fill=255); d.ellipse([x - w * 1.4, y1 - w * 1.6, x + w * 1.4, y1 + w * 1.5], fill=255)
    for x, y, a in ((420, 236, 13), (86, 262, 10), (452, 214, 7)): d.ellipse([x - a, y - a, x + a, y + a], fill=255)
    a = np.asarray(m.filter(ImageFilter.GaussianBlur(9))).astype(float); a = np.clip((a - 118) / 20, 0, 1)
    h = np.asarray(Image.fromarray((a * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(10))).astype(float) / 255; yy, xx = np.mgrid[0:n, 0:n]; h = h + 0.035 * np.sin(yy / 5.5 + 2.2 * np.sin(xx / 70)); gy, gx = np.gradient(h)
    s = np.clip(1 - 7 * (-gy * 0.9 - gx * 0.4), 0.74, 1.12)[..., None]; c = np.clip(np.array([250, 206, 84]) * s, 0, 255)
    return Image.fromarray(np.dstack([c, a * 255]).astype("uint8"), "RGBA")
ALL = {**{f"{w}_{e}": (lambda w=w, e=e: kid(w, e)) for w in EYES for e in ("grin", "unsure", "puzzled", "worry", "shock")}, **{n: (lambda a=a: adult(*a)) for n, a in ADULT.items()}, "Old_laugh": laugh, "Baby_new": baby, "Baker_no": baker_no, "Icing_smear": smear,
       **{f"Boy_{e}": (lambda e=e: kid("Boy", e)) for e in ("sneak", "count_a", "count_b", "still", "lost", "try")}, "Pal_sing": lambda: kid("Pal", "sing"), "Kit_sing": lambda: kid("Kit", "sing"), "Boy_puffed": puff, "Boy_blow": blowing, "Mom_wish": wish,
       "Mom_soft": lambda: adult("memory-shop/Mom_uneasy", ML, "smile", 372, MOM, .9), "Kemp_sing": lambda: tears(adult("eyesdown/Kemp_happy", KL, "talk2", 392, KEMP), 118, 330), "Husband_sing": lambda: adult("memory-shop/Husband_lost", HL, "talk2", 386, MAN), "Baker_sing": baker_sing}
if __name__ == "__main__":
    if "--upload" in sys.argv: mod("raffle_faces", os.path.join(R, "projects/raffle/studio/faces.py")).send(D, [n for n in ALL if len(sys.argv) < 3 or n in sys.argv[2:]] if sys.argv[1] == '--upload' else list(ALL)); sys.exit()
    S = Image.new("RGB", (7 * 230, 7 * 230))
    for i, (n, f) in enumerate(ALL.items()): im = f().resize((1024, 1024), Image.LANCZOS); im.save(os.path.join(D, n + ".png"), optimize=True); S.paste(im.resize((228, 228)), (i % 7 * 230, i // 7 * 230)); ImageDraw.Draw(S).text((i % 7 * 230 + 4, i // 7 * 230 + 4), n, fill=(160, 0, 0))
    S.save(os.path.join(D, "preview.jpg"), quality=90); print("drawn", len(ALL))
