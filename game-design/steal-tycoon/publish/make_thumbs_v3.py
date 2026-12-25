"""Thumbnail options with Spiral Lord as the star (zaiyh 2026-12-24). Cut-outs from thumb_render.py, lab photo from the level, both in publish/v3.
python publish/make_thumbs_v3.py  -> publish/v3/option_<A|B|C>.jpg, 1920x1080. Words and faces stay out of the top and bottom 200 px (Epic's safe area)."""
import os
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v3'); W, H = 1920, 1080
INK = (24, 6, 48)
def cut(n):
    m = Image.open(os.path.join(D, n + '.png')).convert('RGBA'); return m.crop(m.getchannel('A').point(lambda v: 255 * (v > 8)).getbbox())
def rays(cx, cy, dark, mid, hot, n=22, r=1100):
    y, x = np.mgrid[0:H, 0:W].astype(float); d = np.hypot(x - cx, y - cy) / r; a = np.arctan2(y - cy, x - cx)
    k = np.clip(1 - d, 0, 1)[..., None] ** 1.1; im = np.array(dark) * (1 - k) + np.array(mid) * k
    s = 1 / (1 + np.exp(-np.sin(a * n) * 14)); im += (np.array(mid) - np.array(dark)) * (.42 * s * np.clip(d * 2, 0, 1))[..., None]
    c = np.clip(1 - d * 2.1, 0, 1)[..., None] ** 1.6; im = im * (1 - c) + np.array(hot) * c
    return Image.fromarray(np.clip(im, 0, 255).astype('uint8'))
def grow(a, r):                                                # soft-edged outline: blur and cut, round corners at any size
    return a.filter(ImageFilter.GaussianBlur(r / 1.6)).point(lambda v: min(255, max(0, (v - 14) * 9)))
def put(im, m, x, y, h, ink=9, edge=0, edge_col=(255, 255, 255), glow=None, rot=0, bright=1.0, eye=False):
    if rot: m = m.rotate(rot, Image.BICUBIC, expand=True); m = m.crop(m.getbbox())
    m = m.resize((round(m.width * h / m.height), h), Image.LANCZOS); L = Image.new('RGBA', (W, H)); L.paste(m, (round(x - m.width / 2), round(y)), m); a = L.getchannel('A')
    if glow:
        for r, k in ((70, .95), (28, .8)): im = ImageChops.screen(im, Image.composite(Image.new('RGB', (W, H), glow), Image.new('RGB', (W, H)), a.filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(min(255, v * 1.5) * k))))
    if edge: im.paste(edge_col, mask=grow(a, ink + edge))
    im.paste(INK, mask=grow(a, ink))
    c = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(L.convert('RGB')).enhance(1.18)).enhance(1.06)).enhance(bright); im.paste(c, mask=a)
    if eye:                                                    # his moon face and stars glow
        hot = ImageChops.multiply(L.convert('L').point(lambda v: 255 * (v > 222)), a)
        for r, k in ((34, 1.0), (9, .8)): im = ImageChops.screen(im, Image.composite(Image.new('RGB', (W, H), (255, 214, 150)), Image.new('RGB', (W, H)), hot.filter(ImageFilter.GaussianBlur(r)).point(lambda v: min(255, int(v * 1.6 * k)))))
    return im
def word(im, s, cx, cy, size, top, bot, ink=16, edge=8, edge_col=(255, 255, 255), rot=0, font='impact.ttf', slant=.10, track=0):
    f = ImageFont.truetype('C:/Windows/Fonts/' + font, size); k = Image.new('L', (W * 2, H)); d = ImageDraw.Draw(k); x = 300
    for ch in s: d.text((x, 200), ch, font=f, fill=255); x += d.textlength(ch, font=f) + track
    b = k.getbbox(); k = k.crop(b); P = 90; t = Image.new('L', (k.width + 2 * P, k.height + 2 * P)); t.paste(k, (P, P)); t = t.transform(t.size, Image.AFFINE, (1, slant, -slant * t.height / 2, 0, 1, 0), Image.BICUBIC)
    g = np.clip((np.arange(t.height) - P) / max(1, k.height), 0, 1)[:, None, None]; col = Image.fromarray(np.broadcast_to(np.array(top) * (1 - g) + np.array(bot) * g, (t.height, t.width, 3)).astype('uint8'))
    e = grow(t, ink); deep = e
    for i in range(1, 15): deep = ImageChops.lighter(deep, ImageChops.offset(e, 0, i))                # thick block letters
    out = Image.new('RGBA', t.size); out.paste(edge_col + (255,), mask=grow(deep, edge)) if edge else None; out.paste(INK + (255,), mask=deep); out.paste(col, mask=t)
    shine = Image.new('L', t.size); shine.paste(t, (0, 0)); half = Image.new('L', t.size); ImageDraw.Draw(half).rectangle([0, 0, t.width, P + int(k.height * .42)], fill=60); out.paste((255, 255, 255), mask=ImageChops.multiply(shine, half))
    if rot: out = out.rotate(rot, Image.BICUBIC, expand=True)
    sh = Image.new('L', (W, H)); px, py = round(cx - out.width / 2), round(cy - out.height / 2); sh.paste(out.getchannel('A').point(lambda v: int(v * .55)), (px + 6, py + 16)); im.paste((10, 0, 24), mask=sh.filter(ImageFilter.GaussianBlur(9))); im.paste(out, (px, py), out); return im
def stars(im, pts, col=(255, 255, 255)):
    L = Image.new('L', (W * 2, H * 2)); d = ImageDraw.Draw(L)
    for x, y, r in pts: d.polygon([(2 * (x + dx * r), 2 * (y + dy * r)) for dx, dy in ((0, -1), (.16, -.16), (1, 0), (.16, .16), (0, 1), (-.16, .16), (-1, 0), (-.16, -.16))], fill=255)
    L = L.resize((W, H), Image.LANCZOS); im = ImageChops.screen(im, Image.merge('RGB', [L.filter(ImageFilter.GaussianBlur(9))] * 3)); im.paste(col, mask=L); return im
def vignette(im, k=.45):
    y, x = np.mgrid[0:H, 0:W]; v = np.clip(1 - k * np.clip(np.hypot((x - W / 2) / (W * .62), (y - H / 2) / (H * .72)) - .55, 0, 1), 0, 1)[..., None]; return Image.fromarray((np.asarray(im) * v).astype('uint8'))
LIME = ((44, 150, 10), (150, 235, 30), (250, 255, 170)); VIOLET = ((60, 14, 120), (150, 50, 230), (240, 170, 255)); HOT = ((190, 20, 70), (255, 90, 60), (255, 230, 120))
def A():                                                       # Common -> ???: both are real rarities, Gloop is a Common and Spiral Lord a ???
    l = vignette(rays(400, 520, *VIOLET)); l = put(l, cut('gloop'), 385, 250, 700, edge=9); r = vignette(rays(1300, 400, *LIME)); r = put(r, cut('A'), 1300, 90, 1260, edge=10, glow=(255, 220, 90), eye=True)
    r = stars(r, ((1850, 740, 44), (1010, 150, 30), (1690, 130, 26))); m = Image.new('L', (W * 2, H * 2)); ImageDraw.Draw(m).polygon([(2 * 850, 0), (2 * W, 0), (2 * W, 2 * H), (2 * 690, 2 * H)], fill=255); im = Image.composite(r, l, m.resize((W, H), Image.LANCZOS))
    b = Image.new('L', (W * 2, H * 2)); ImageDraw.Draw(b).polygon([(2 * 838, 0), (2 * 862, 0), (2 * 702, 2 * H), (2 * 678, 2 * H)], fill=255); im.paste((255, 255, 255), mask=b.resize((W, H), Image.LANCZOS))
    im = word(im, 'COMMON', 372, 762, 172, (255, 255, 255), (196, 204, 220), rot=3); return word(im, '???', 1300, 745, 290, (255, 250, 150), (255, 150, 10), ink=20, edge=10, rot=-3, track=26)
def B():                                                       # the steal: the Spiral hand from the Item Shop (zaiyh's pick) goes for him in a real lab, lit cyan so purple and gold stand out
    bg = Image.open(os.path.join(D, 'bg_lab.png')).convert('RGB').resize((W, H), Image.LANCZOS); bg = bg.crop((420, 120, 1380, 660)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5)); g = np.asarray(ImageEnhance.Contrast(bg.convert('L')).enhance(1.5)).astype(float)[..., None] / 255; bg = Image.fromarray(np.clip(np.array((0, 60, 110)) * (1 - g) + np.array((90, 235, 255)) * g, 0, 255).astype('uint8'))
    im = ImageChops.screen(bg, rays(1365, 420, (0, 0, 0), (10, 120, 130), (170, 240, 200), n=18)); im = vignette(im, .55)
    im = put(im, cut('B'), 1375, 90, 1200, edge=10, glow=(190, 255, 240), eye=True); im = put(im, cut('spiralhand'), 470, 430, 640, ink=11, edge=12, glow=(255, 240, 150), rot=14)
    im = stars(im, ((1810, 660, 40), (1700, 170, 28))); return word(im, 'STEAL HIM!', 450, 290, 188, (255, 255, 255), (255, 214, 40), ink=18, edge=9, edge_col=(255, 40, 90), rot=5)
def logo(im, cx, cy, k=1.0):
    return word(im, 'MONSTER LAB', cx, cy, int(230 * k), (255, 250, 150), (255, 160, 10), ink=int(20 * k), edge=int(10 * k), rot=2, track=4)
def C(words=True):                                             # one star: his face and hands fill the picture
    im = vignette(rays(1010, 380, *LIME)); im = put(im, cut('C'), 985, 60, 1500, ink=11, edge=12, glow=(255, 230, 100), eye=True); im = stars(im, ((110, 640, 44), (1760, 330, 54), (1800, 860, 34)))
    return logo(im, 985, 760, 1.0) if words else im
if __name__ == '__main__':
    for n, f in (('A', A), ('B', B), ('C', C)): f().save(os.path.join(D, f'option_{n}.jpg'), quality=93)
