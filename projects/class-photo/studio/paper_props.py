"""Paints Junie's drawing (two stages) and Miss Hale's register spread -> assets/roblox/class-photo/{drawing1,drawing2,register}.png (then photos.py upload <names>)."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = np.random.default_rng(5); D = "assets/roblox/class-photo/"; F = lambda n, s: ImageFont.truetype("C:/Windows/Fonts/" + n, s)
def wax(im, pts, col, w):   # a crayon line: wobbly, thick, broken by the paper's tooth
    pts = np.array(pts, float); seg = [pts[i] + (pts[i + 1] - pts[i]) * t for i in range(len(pts) - 1) for t in np.linspace(0, 1, max(2, int(np.hypot(*(pts[i + 1] - pts[i])) / 3)))]
    m = np.zeros(im.shape[:2], np.uint8); j = np.cumsum(R.normal(0, .5, (len(seg), 2)), 0); j -= np.linspace(0, 1, len(seg))[:, None] * j[-1]; q = (np.array(seg) + j).astype(int)
    cv2.polylines(m, [q.reshape(-1, 1, 2)], False, 255, int(w), cv2.LINE_AA); a = (m / 255. * TOOTH)[..., None]; im[:] = im * (1 - a) + np.array(col) * a
def fill(im, x0, y0, x1, y1, col, w=17, inside=None):   # zigzag scribble
    n = int((x1 - x0) / (w * .62)); pts = [(x0 + (x1 - x0) * i / n, (y0 if i % 2 else y1) + R.normal(0, 5)) for i in range(n + 1)]
    if inside: cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; pts = [(x, cy + (y - cy) * max(.12, 1 - ((x - cx) / (x1 - cx)) ** 2) ** .5) for x, y in pts]
    wax(im, pts, col, w)
def ring(cx, cy, rx, ry, a=0, b=6.5): return [(cx + rx * np.cos(t), cy + ry * np.sin(t)) for t in np.linspace(a, b, 40)]
H, W = 768, 1024; t = R.random((H, W)).astype(np.float32); t = cv2.GaussianBlur(t, (0, 0), 1.3); t = (t - t.min()) / (t.max() - t.min()); TOOTH = np.clip(.62 + (t - .42) * 3.2, .3, 1)
im = np.full((H, W, 3), (250, 244, 226), np.float32); RED, YEL, HAIR, SKIN, GREY, INK = (206, 38, 36), (242, 184, 40), (104, 62, 38), (238, 190, 146), (104, 110, 126), (52, 44, 58)
fill(im, 20, 598, 1004, 646, (112, 176, 84), 22); wax(im, ring(900, 110, 56, 56), (248, 190, 50), 16); fill(im, 856, 70, 944, 150, (250, 204, 70), 18, 1)
for a in np.linspace(1.6, 4.6, 6): wax(im, [(900 + 76 * np.cos(a), 110 + 76 * np.sin(a)), (900 + 120 * np.cos(a), 110 + 120 * np.sin(a))], (248, 190, 50), 10)
for cx, top in ((370, RED), (640, YEL)):
    for o in (-34, 34): wax(im, [(cx + o, 500), (cx + o * 1.05, 632)], GREY, 30); wax(im, [(cx + o - 10, 640), (cx + o + 26 * np.sign(o), 640)], INK, 18)
    fill(im, cx - 78, 330, cx + 78, 505, top, 20); wax(im, [(cx - 80, 328), (cx + 80, 328), (cx + 82, 508), (cx - 82, 508), (cx - 80, 328)], tuple(int(c * .78) for c in top), 9)
    fill(im, cx - 70, 180, cx + 70, 318, SKIN, 20, 1); wax(im, ring(cx, 248, 72, 72), (196, 136, 100), 7)
    wax(im, [(cx - 74, 236), (cx - 58, 176), (cx - 20, 160), (cx, 182), (cx + 24, 158), (cx + 60, 178), (cx + 74, 238)], HAIR, 34)
    for o in (-26, 26): cv2.circle(im, (cx + o, 250), 8, INK, -1, cv2.LINE_AA)
    wax(im, ring(cx, 268, 28, 20, .3, 2.85), INK, 6)
wax(im, [(292, 345), (240, 450)], RED, 32); wax(im, [(716, 345), (770, 450)], YEL, 32); wax(im, [(448, 350), (498, 428)], RED, 32); wax(im, [(562, 350), (518, 428)], YEL, 32); wax(im, ring(508, 440, 14, 12), SKIN, 22)
for s in (-1, 1): wax(im, [(640 + s * 72, 240), (640 + s * 92, 300), (640 + s * 84, 350)], HAIR, 22)   # Junie's two plaits
Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(D + "drawing1.png")
m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); x = 256
for k, ch in enumerate("ME AND"): f = F("segoeprb.ttf", 104 + (k % 3) * 8); d.text((x, 606 + (k * 7) % 13 + 14), ch, 255, f, stroke_width=4, stroke_fill=255); x += d.textlength(ch, f) + 12
a = (np.asarray(m) / 255. * np.clip(TOOTH + .25, 0, 1))[..., None]; im = im * (1 - a) + np.array((38, 70, 160)) * a; Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(D + "drawing2.png")
# ---- the register: right page = Hana, Ivo, (an empty ruled line, rubbed out), JUNIE, Kit
w, h = 1400, 1000; p = Image.new("RGB", (w, h), (248, 240, 218)); d = ImageDraw.Draw(p); d.rectangle((694, 0, 706, h), fill=(206, 190, 158))
for i in range(60): d.line((700 - i, 0, 700 - i, h), fill=(248 - (60 - i) // 2, 240 - (60 - i) // 2, 218 - (60 - i) // 2)); d.line((700 + i, 0, 700 + i, h), fill=(248 - (60 - i) // 2, 240 - (60 - i) // 2, 218 - (60 - i) // 2))
def page(x0, title, names):
    d.text((x0 + 40, 26), title, (70, 60, 74), F("segoeprb.ttf", 62)); d.line((x0 + 30, 150, x0 + 640, 150), fill=(90, 80, 90), width=6); d.line((x0 + 500, 150, x0 + 500, 980), fill=(170, 150, 130), width=4); rh = 820 // len(names)
    for i, n in enumerate(names):
        y = 150 + (i + 1) * rh; d.line((x0 + 30, y, x0 + 640, y), fill=(130, 160, 196), width=5)
        if n: d.text((x0 + 48, y - rh * .92), n, (40, 50, 104), F("segoeprb.ttf", int(rh * .62))); c = (x0 + 566, y - rh * .42); d.line((c[0] - 34, c[1], c[0] - 8, c[1] + 32, c[0] + 42, c[1] - 44), fill=(40, 120, 80), width=13, joint="curve")
        else:   # rubbed out: a grey cloud, torn-up paper fibres and the ghost of strokes nobody can read
            g = Image.new("L", (w, h), 0); e = ImageDraw.Draw(g); k = y - rh * .48
            for _ in range(46): a = x0 + 70 + R.random() * 330; e.line((a, k + R.normal(0, 18), a + 80 + R.random() * 40, k + R.normal(0, 18)), fill=int(40 + R.random() * 70), width=int(8 + R.random() * 18))
            p.paste((116, 108, 116), mask=g.filter(ImageFilter.GaussianBlur(9)))
            for _ in range(70): a, b = x0 + 70 + R.random() * 390, k + R.normal(0, 22); d.line((a, b, a + 26, b + R.normal(0, 3)), fill=(255, 251, 238), width=3)
page(0, "Class Four", ["Ada", "Ben", "Cleo", "Dev", "Esme", "Finn", "Gus"]); page(700, "Monday", ["Hana", "Ivo", "", "JUNIE", "Kit"]); p.resize((1024, 731), Image.LANCZOS).save(D + "register.png")
