# Monster Lab thumbnail -> thumbnail_1920x1080.jpg (Epic: >= 1920x1080, 16:9, < 5 MB)
# Inputs (editor captures, same camera 3200 -900 1450 pitch -6 yaw 90 fov 72):
#   thumb_A.png = with the THUMB_ monsters (thumb_place.py).
#   thumb_A2.png, thumb_Crimson.png, thumb_Frozen.png = same view, belt hidden (belt_hide.py), the monsters in three looks
#   (VAR in thumb_place.py): what changes between them is monster, so it is the cut-out. Each monster gets a
#   rarity-coloured glow behind it.
# Take the captures with uefn/full_res_pictures.py on (FULL = True), else the monsters come out blurry; off again after.
import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
D = os.path.dirname(os.path.abspath(__file__))
A = Image.open(os.path.join(D, 'thumb_A.png')).convert('RGB')
W, H = A.size
a = np.asarray(Image.open(os.path.join(D, 'thumb_A2.png'))).astype(float)
c, f = (np.asarray(Image.open(os.path.join(D, f'thumb_{v}.png'))).astype(float) for v in ('Crimson', 'Frozen'))
# the same monsters in three looks: a monster changes between them, its shadow and the background don't
# (reflections on the wet floor change a little, hence the high cut-off of 400)
diff = sum(np.abs(p - q).sum(-1) for p, q in ((a, c), (a, f), (c, f)))
# screen boxes around each monster: the belt's moving water also differs between the two captures, so only count
# differences inside a monster's box, and drop small specks
BOX = [(760, 290, 1180, 775), (1460, 460, 1920, 840), (0, 540, 380, 750), (1180, 500, 1380, 680), (520, 450, 770, 690)]   # bottoms at the feet: below is light spill on the floor
inbox = np.zeros((H, W), bool)
for x0, y0, x1, y1 in BOX: inbox[y0:y1, x0:x1] = True
raw = Image.fromarray((((diff > 400) & inbox) * 255).astype('uint8'))
mask = raw.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MedianFilter(5))
n, lab, st, _ = cv2.connectedComponentsWithStats((np.asarray(mask) > 127).astype('uint8'))
m = np.isin(lab, [k for k in range(1, n) if st[k, cv2.CC_STAT_AREA] > 250])   # drop specks
mask = Image.fromarray((m * 255).astype('uint8'))

# screen x of each monster (from thumb_place.py positions) and its rarity glow colour
MON = [(960, (200, 120, 255)),   # Spiralord, Secret: violet-white
       (1782, (255, 200, 40)),   # Pyrowyrm, Extraordinary: gold
       (119, (255, 60, 140)),    # Plasmaray, Mythic: hot pink
       (1270, (255, 150, 30)),   # ReactorRex, Legendary: orange
       (630, (255, 60, 140))]    # Gloop, Mythic: hot pink

base = A

glow = np.zeros((H, W, 3))
for i, (x, c) in enumerate(MON):
    x0, y0, x1, y1 = BOX[i]; only = np.zeros((H, W), bool); only[y0:y1, x0:x1] = True
    mi = Image.fromarray(((m & only) * 255).astype('uint8'))
    big = mi.filter(ImageFilter.MaxFilter(15))
    fade = np.clip((y0 + .8 * (y1 - y0) - np.arange(H)) / (.25 * (y1 - y0)), 0, 1)[:, None, None]   # no glow on the floor
    for r, k in ((55, 0.8), (16, 0.6)):
        g = np.asarray(big.filter(ImageFilter.GaussianBlur(r))).astype(float) / 255 * k
        glow += g[..., None] * np.array(c)[None, None, :] * fade
glow = np.clip(glow * 1.1, 0, 255)
lit = ImageChops.screen(base, Image.fromarray(glow.astype('uint8')))
im = Image.composite(A, lit, mask.filter(ImageFilter.GaussianBlur(1)))                       # monsters stay sharp on top of their glow
im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.12)).enhance(1.08)

# vignette + dark top for the title
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for i in range(300):
    d.line([(0, i), (W, i)], fill=int(170 * (1 - i / 300) ** 1.6))
v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse([-W * .25, -H * .35, W * 1.25, H * 1.35], fill=255)
v = v.filter(ImageFilter.GaussianBlur(160))
sh = Image.composite(sh, Image.new('L', (W, H), 150), v)
im = Image.composite(Image.new('RGB', (W, H), (8, 4, 20)), im, sh)

def text(img, xy, s, size, top, bot, stroke):
    f = ImageFont.truetype('C:/Windows/Fonts/impact.ttf', size)
    x0, y0, x1, y1 = ImageDraw.Draw(img).textbbox((0, 0), s, font=f, stroke_width=stroke)
    w, h = x1 - x0, y1 - y0; x = xy[0] - w // 2; y = xy[1]
    shd = Image.new('L', img.size, 0); ImageDraw.Draw(shd).text((x - x0 + 10, y - y0 + 14), s, font=f, fill=200, stroke_width=stroke, stroke_fill=200)
    img.paste((0, 0, 0), mask=shd.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(img).text((x - x0, y - y0), s, font=f, fill=(0, 0, 0), stroke_width=stroke, stroke_fill=(10, 6, 24))
    mk = Image.new('L', img.size, 0); ImageDraw.Draw(mk).text((x - x0, y - y0), s, font=f, fill=255)
    gr = Image.new('RGB', img.size); gd = ImageDraw.Draw(gr)
    for yy in range(y, y + h + 1):
        t = (yy - y) / max(1, h); gd.line([(0, yy), (W, yy)], fill=tuple(int(p + (q - p) * t) for p, q in zip(top, bot)))
    img.paste(gr, mask=mk)

text(im, (W // 2, 34), 'MONSTER LAB', 250, (236, 255, 120), (60, 210, 40), 16)
text(im, (W // 2, 868), 'STEAL  •  MUTATE  •  REBIRTH', 74, (255, 255, 255), (255, 214, 90), 9)
out = os.path.join(D, 'thumbnail_1920x1080.jpg'); im.save(out, quality=92)
print(out, os.path.getsize(out) // 1024, 'KB', 'mask px', int(m.sum()))
