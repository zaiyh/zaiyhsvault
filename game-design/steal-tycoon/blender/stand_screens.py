"""Kiosk screen textures: each stand icon (3-in-a-row sheet, white bg) on a glowing dark lab screen, 512^2.
python stand_screens.py <sheet.png> <out_dir>"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageChops
SHEET, OUT = sys.argv[1], sys.argv[2]
NAMES = [('Rebirth', (255, 110, 50)), ('Collect', (200, 90, 255)), ('Settings', (60, 230, 200))]
sh = Image.open(SHEET).convert('RGB'); w, h = sh.size
for k, (n, glow) in enumerate(NAMES):
    cell = sh.crop((k * w // 3, 0, (k + 1) * w // 3, h))
    mask = Image.new('L', cell.size, 0)
    for seed in [(0, 0), (cell.width - 1, 0), (0, cell.height - 1), (cell.width - 1, cell.height - 1)]:
        t = cell.copy(); ImageDraw.floodfill(t, seed, (255, 0, 255), thresh=40)
        m = ImageChops.difference(t, Image.new('RGB', cell.size, (255, 0, 255))).convert('L').point(lambda v: 255 if v < 8 else 0)
        mask = ImageChops.lighter(mask, m)
    icon = cell.convert('RGBA'); icon.putalpha(ImageChops.invert(mask).filter(ImageFilter.GaussianBlur(1)))
    icon = icon.crop(icon.getbbox()); icon.thumbnail((420, 420), Image.LANCZOS)
    S = 512; SW = 800; bg = Image.new('RGBA', (SW, S), (12, 18, 30, 255))
    halo = Image.new('L', (SW, S), 0); ImageDraw.Draw(halo).ellipse([230, 86, 570, 426], fill=200)
    halo = halo.filter(ImageFilter.GaussianBlur(70))
    bg = Image.composite(Image.new('RGBA', (SW, S), glow + (255,)), bg, halo.point(lambda v: v * 0.55))
    d = ImageDraw.Draw(bg)
    for y in range(0, S, 6): d.line([(0, y), (SW, y)], fill=(255, 255, 255, 10))   # faint scanlines
    d.rounded_rectangle([8, 8, SW - 9, S - 9], 40, outline=glow + (255,), width=10)
    bg.alpha_composite(icon, ((SW - icon.width) // 2, (S - icon.height) // 2))
    bg.convert('RGB').save(os.path.join(OUT, f'T_Screen_{n}.png'))
print('SCREENS OK')
