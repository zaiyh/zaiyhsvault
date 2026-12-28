"""Candles thumbnail: frame 36 of the final with his scared face from frame 884. No text (zaiyh 2026-12-28)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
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
im = src.crop((125, 440, 957, 1919)).resize((1080, 1920), Image.LANCZOS)
a = np.asarray(im, float) / 255
y, x = np.mgrid[0:1920, 0:1080]
# light on the boy, the room falls back; warm glow at the flame
d = np.hypot((x - 540) / 600, (y - 1000) / 900)
a = a ** 0.8 * (0.42 + 0.78 * np.clip(1.35 - d, 0, 1))[..., None]
g = np.exp(-(np.hypot(x - 545, y - 1249) / 210) ** 2)[..., None]
a = 1 - (1 - np.clip(a, 0, 1)) * (1 - g * np.array([.55, .30, .08]))
im = Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).filter(ImageFilter.UnsharpMask(2, 60, 2))
im.save('out/candles/final/Candles thumbnail no text.jpg', quality=95)
