"""Picture for the Saturday board (LAB MELTDOWN): uefn/tex/T_SaturdayBoard.png, 2048 x 1024. The dark strip at the bottom stays
empty: the live countdown (BoardSign in monster_lab_game.verse) floats in front of it.
Monster pictures: blender/out/board (blender/book_pics.py rendered at 1024 px). python make_saturday_board.py"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); W, T, STRIP = 2048, 1024, 200
f = lambda s: ImageFont.truetype('C:/Windows/Fonts/impact.ttf', s)

# background: hot pink centre to deep purple, soft rays
y, x = np.mgrid[0:T, 0:W].astype(float); cx, cy = W / 2, 520
d = np.clip(np.hypot((x - cx) / 1150, (y - cy) / 700), 0, 1)[..., None]
rays = (0.5 + 0.5 * np.sign(np.sin(np.arctan2(y - cy, x - cx) * 14)))[..., None] * (1 - d) * 26
bg = np.array([236, 40, 150]) * (1 - d) ** 1.3 + np.array([44, 10, 84]) * (1 - (1 - d) ** 1.3) + rays
im = Image.fromarray(np.clip(bg, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)).convert('RGBA')

def text(s, size, xy, fill, edge='#1B0833', w=12, anchor='mm'):
    dr = ImageDraw.Draw(im); X, Y = xy
    dr.text((X, Y + w * .7), s, font=f(size), anchor=anchor, fill=edge, stroke_width=w, stroke_fill=edge)
    dr.text((X, Y), s, font=f(size), anchor=anchor, fill=fill, stroke_width=w, stroke_fill=edge)

def monster(n, mid, foot, high, glow):
    p = Image.open(f'{H}/../blender/out/board/T_Book_{n}_Normal.png').convert('RGBA'); p = p.crop(p.getbbox())
    p = p.resize((round(p.width * high / p.height), high), Image.LANCZOS); at = (round(mid - p.width / 2), foot - high)
    a = Image.new('L', im.size, 0); a.paste(p.getchannel('A'), at)
    for r, k in ((46, 1.0), (14, .9)):
        g = a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(r)).point(lambda v: min(255, int(v * k)))
        im.paste(Image.new('RGBA', im.size, glow), (0, 0), g)
    im.alpha_composite(p, at)

monster('Hydragoo', 420, 806, 440, (150, 255, 60, 255))
monster('Voidling', 1640, 790, 430, (90, 200, 255, 255))
monster('Spiralord', 1024, 822, 500, (255, 225, 140, 255))
text('LAB MELTDOWN', 196, (cx, 122), '#FFE14A', w=16)
text('EVERY SATURDAY', 74, (cx, 262), 'white', w=9)
for s, X, c in (('x2 MONEY', 300, '#7CFF3A'), ('GUARANTEED ???', 1700, '#FF9BF0')): text(s, 84, (X, 296), c, w=10)
ImageDraw.Draw(im).rectangle([0, T - STRIP, W, T], fill='#0D0620')
ImageDraw.Draw(im).rectangle([0, T - STRIP, W, T - STRIP + 10], fill='#FFD23C')
im = im.convert('RGB'); im.save(f'{H}/tex/T_SaturdayBoard.png'); print(im.size)
