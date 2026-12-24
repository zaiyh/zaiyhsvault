"""Rarity frames for the Monster Book cards: a coloured edge plus a name tab, one PNG per rarity (same order as Rarities in jar_roll.verse).
python uefn/make_book_frames.py  ->  uefn/tex/T_BookRar_0..8.png, 252 x 380 = twice the 126 x 190 the card shows. Colours = the rarity pills on MonsterCard."""
import os
from PIL import Image, ImageColor, ImageDraw, ImageFont
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex')
RAR = (('COMMON', '#9DA0AB'), ('UNCOMMON', '#2EC24A'), ('RARE', '#3D8BFF'), ('EPIC', '#B558FF'), ('LEGENDARY', '#F5B800'), ('MYTHIC', '#F03A4C'),
       ('SECRET', '#F2F0FA'), ('EXTRAORDINARY', '#FF7A14'), ('???', '#7A3CFF'))
K = 4   # drawn at 4x, shrunk at the end = smooth edges
for i, (name, col) in enumerate(RAR):
    im = Image.new('RGBA', (252 * K, 380 * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((3 * K, 7 * K, 249 * K - 1, 357 * K - 1), 22 * K, outline='#120A24', width=10 * K)
    d.rounded_rectangle((5 * K, 9 * K, 247 * K - 1, 355 * K - 1), 20 * K, outline=col, width=6 * K)
    f = ImageFont.truetype('C:/Windows/Fonts/impact.ttf', 30 * K); w = d.textlength(name, font=f)
    f = f if w <= 200 * K else ImageFont.truetype('C:/Windows/Fonts/impact.ttf', int(30 * K * 200 * K / w)); w = max(d.textlength(name, font=f), 60 * K)
    box = (126 * K - w / 2 - 12 * K, 334 * K, 126 * K + w / 2 + 12 * K, 378 * K)
    d.rounded_rectangle(box, 14 * K, fill=col, outline='#120A24', width=4 * K)
    d.text((126 * K, 356 * K), name, font=f, anchor='mm', fill='#1B1030' if name == 'SECRET' else '#FFFFFF', stroke_width=0 if name == 'SECRET' else 3 * K, stroke_fill='#120A24')
    if name == '???':   # its purple would vanish on the purple card: pink to blue instead
        px = im.load(); own = ImageColor.getrgb(col)
        for y in range(im.height):
            t = y / im.height; mix = tuple(int(a + (b - a) * t) for a, b in zip((255, 84, 214), (64, 190, 255)))
            for x in range(im.width):
                if px[x, y][:3] == own: px[x, y] = mix + (px[x, y][3],)
    im.resize((252, 380), Image.LANCZOS).save(f'{OUT}/T_BookRar_{i}.png')
