"""Candles thumbnail: frame 36 of the final, his scared face from frame 884, "1 YEAR LEFT". Usage: thumb.py <font.ttf>"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src = Image.open('out/candles/final/graded/0036.jpg').convert('RGB')
# scared face: both heads look straight at the lens; numbers measured on both frames
kx, ky = 700 / 584, 1 / .82
fx, fy = 340 + (48 - 118 * kx) / 2, 840 + (183 - 145 * ky) / 2   # frame 36 point (340, 960) in frame 884
face = Image.open('out/candles/final/graded/0884.jpg').convert('RGB').transform(
    src.size, Image.AFFINE, (kx, 0, fx - 340 * kx, 0, ky, fy - 960 * ky), Image.BICUBIC)
f, s = np.asarray(face, float), np.asarray(src, float)
skin = (slice(1000, 1040), slice(530, 560))   # between the eyes
f = np.clip(f * (s[skin].mean((0, 1)) / f[skin].mean((0, 1))), 0, 255)
m = Image.new('L', src.size)
ImageDraw.Draw(m).polygon([(340 + X / 2, 960 + Y / 2) for X, Y in
    [(135, 140), (215, 140), (285, 88), (360, 78), (385, 110), (470, 115), (560, 120), (640, 150), (685, 165), (685, 330), (640, 400),
     (505, 440), (495, 460), (330, 460), (318, 440), (180, 400), (135, 330)]], fill=255)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(3)), float)[..., None] / 255
src = Image.fromarray((s * (1 - m) + f * m).astype('uint8'))
im = src.crop((65, 230, 1015, 1919)).resize((1080, 1920), Image.LANCZOS)
a = np.asarray(im, float) / 255
y, x = np.mgrid[0:1920, 0:1080]
# light on the boy, the room falls back; warm glow at the flame
d = np.hypot((x - 540) / 520, (y - 1080) / 800)
a = a ** 0.8 * (0.42 + 0.78 * np.clip(1.35 - d, 0, 1))[..., None]
g = np.exp(-(np.hypot(x - 545, y - 1335) / 190) ** 2)[..., None]
a = 1 - (1 - np.clip(a, 0, 1)) * (1 - g * np.array([.55, .30, .08]))
im = Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).filter(ImageFilter.UnsharpMask(2, 60, 2))
def line(txt, top, width, fill):
    f = ImageFont.truetype(sys.argv[1], 300)
    f = ImageFont.truetype(sys.argv[1], int(300 * width / f.getlength(txt)))
    b = f.getbbox(txt); pos = (540 - (b[0] + b[2]) / 2, top - b[1])
    sh = Image.new('RGBA', im.size); ImageDraw.Draw(sh).text((pos[0], pos[1] + 14), txt, font=f, fill=(0, 0, 0, 230), stroke_width=20, stroke_fill=(0, 0, 0, 230))
    im.paste(sh, (0, 0), sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(im).text(pos, txt, font=f, fill=fill, stroke_width=14, stroke_fill='black')
    return top + b[3] - b[1]
end = line('1 YEAR', 100, 740, '#FFD91A')
line('LEFT', end + 26, 480, 'white')
im.save('out/candles/final/Candles thumbnail 1 YEAR LEFT.jpg', quality=95)
