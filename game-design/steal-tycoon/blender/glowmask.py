# Glow texture = the colour texture, kept only where the hue matches the monster's glowing parts.
import sys, numpy as np
from PIL import Image, ImageFilter
G = sys.argv[1]
RULES = {  # name: list of (hue_lo, hue_hi, sat_min, val_min) in 0..360 / 0..1
    'Voltjaw': [(185, 235, .45, .5)], 'Mothrax': [(18, 55, .5, .55)], 'Hexhound': [(5, 40, .55, .45)],
    'Kraklaw': [(65, 115, .45, .45), (45, 64, .55, .6)], 'Brainstalker': [(290, 359, .2, .5), (0, 12, .2, .5)]}
tiles = []
for n, rules in RULES.items():
    src = f'{G}/meshy/game/{n.lower()}/{n}_Meshy_color.png'
    im = Image.open(src).convert('RGB'); hsv = np.asarray(im.convert('HSV')).astype(float) / 255
    h, s, v = hsv[..., 0] * 360, hsv[..., 1], hsv[..., 2]
    m = np.zeros(h.shape, bool)
    for lo, hi, smin, vmin in rules: m |= (h >= lo) & (h <= hi) & (s >= smin) & (v >= vmin)
    mi = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3))
    em = Image.composite(im, Image.new('RGB', im.size), mi)
    em.save(f'{G}/meshy/game/{n.lower()}/{n}_Meshy_emissive.png')
    print(n, 'glow pixels %.1f%%' % (100 * m.mean()))
    t = Image.new('RGB', (512, 256)); t.paste(im.resize((256, 256)), (0, 0)); t.paste(em.resize((256, 256)), (256, 0)); tiles.append(t)
o = Image.new('RGB', (1024, 768))
for i, t in enumerate(tiles): o.paste(t, ((i % 2) * 512, (i // 2) * 256))
o.save('glowmask_sheet.jpg', quality=85)
