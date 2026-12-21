# Monster Lab thumbnail: in-editor capture (thumb_raw.png) + grade + title -> thumbnail_1920x1080.jpg (<5 MB, Epic rule)
import os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
im = Image.open(os.path.join(D, 'thumb_raw.png')).convert('RGB')
im = ImageEnhance.Color(im).enhance(1.18)
im = ImageEnhance.Contrast(im).enhance(1.10)
W, H = im.size
# vignette + dark top band so the title reads over the grey wall
sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
for i in range(0, 300):
    d.line([(0, i), (W, i)], fill=int(170 * (1 - i / 300) ** 1.6))
v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).ellipse([-W * .25, -H * .35, W * 1.25, H * 1.35], fill=255)
v = v.filter(ImageFilter.GaussianBlur(160))
sh = Image.composite(sh, Image.new('L', (W, H), 150), v)
im = Image.composite(Image.new('RGB', (W, H), (8, 4, 20)), im, sh)

def text(img, xy, s, size, fill_top, fill_bot, stroke, font='impact.ttf'):
    f = ImageFont.truetype('C:/Windows/Fonts/' + font, size)
    tmp = ImageDraw.Draw(img); x0, y0, x1, y1 = tmp.textbbox((0, 0), s, font=f, stroke_width=stroke)
    w, h = x1 - x0, y1 - y0; x = xy[0] - w // 2; y = xy[1]
    # drop shadow
    shd = Image.new('L', img.size, 0); ImageDraw.Draw(shd).text((x - x0 + 10, y - y0 + 14), s, font=f, fill=200, stroke_width=stroke, stroke_fill=200)
    img.paste((0, 0, 0), mask=shd.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(img).text((x - x0, y - y0), s, font=f, fill=(0, 0, 0), stroke_width=stroke, stroke_fill=(10, 6, 24))
    # vertical gradient fill
    m = Image.new('L', img.size, 0); ImageDraw.Draw(m).text((x - x0, y - y0), s, font=f, fill=255)
    g = Image.new('RGB', img.size)
    gd = ImageDraw.Draw(g)
    for yy in range(y, y + h + 1):
        t = (yy - y) / max(1, h)
        gd.line([(0, yy), (W, yy)], fill=tuple(int(a + (b - a) * t) for a, b in zip(fill_top, fill_bot)))
    img.paste(g, mask=m)

text(im, (W // 2, 34), 'MONSTER LAB', 250, (236, 255, 120), (60, 210, 40), 16)
text(im, (W // 2, 318), 'STEAL  •  MUTATE  •  REBIRTH', 74, (255, 255, 255), (255, 214, 90), 9)
out = os.path.join(D, 'thumbnail_1920x1080.jpg'); im.save(out, quality=92)
print(out, os.path.getsize(out) // 1024, 'KB')
