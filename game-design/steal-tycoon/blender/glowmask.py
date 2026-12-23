# Glow texture = the colour texture, kept only where the hue matches the monster's glowing parts.
import sys, numpy as np
from PIL import Image, ImageFilter
G = sys.argv[1]
RULES = {  # name: list of (hue_lo, hue_hi, sat_min, val_min) in 0..360 / 0..1
    'Voltjaw': [(185, 235, .45, .5)], 'Mothrax': [(18, 55, .5, .55)], 'Hexhound': [(5, 40, .55, .45)],
    'Kraklaw': [(65, 115, .45, .45), (45, 64, .55, .6)], 'Brainstalker': [(290, 359, .2, .5), (0, 12, .2, .5)]}
# batch 3 (2026-12-22): made straight from the finished sharp texture. python glowmask.py <steal-tycoon dir> new9
NEW9 = {
    'Chompvine': [(36, 52, .6, .72)], 'Shockfin': [(44, 66, .4, .6)], 'Scalpede': [(20, 45, .55, .75)], 'Vialwidow': [(70, 110, .5, .5), (295, 340, .3, .75)],
    'Shardhulk': [(14, 48, .7, .7)], 'Dreadlure': [(150, 195, .15, .6)], 'Plaguebeak': [(75, 135, .5, .5)], 'Rustreaper': [(22, 55, .7, .85)], 'Cryotitan': [(168, 196, .4, .75)], 'Yetling': [(170, 196, .35, .72)]}   # Valerie's glow: valerie_fix.py
SUB = 'game'
if len(sys.argv) > 2: RULES, SUB = {k: v for k, v in NEW9.items() if __import__('os').path.exists(f'{G}/meshy/sharp/{k.lower()}/{k}_Meshy_color.png')}, 'sharp'
tiles = []
for n, rules in RULES.items():
    src = f'{G}/meshy/{SUB}/{n.lower()}/{n}_Meshy_color.png'
    im = Image.open(src).convert('RGB'); hsv = np.asarray(im.convert('HSV')).astype(float) / 255
    h, s, v = hsv[..., 0] * 360, hsv[..., 1], hsv[..., 2]
    m = np.zeros(h.shape, bool)
    for lo, hi, smin, vmin in rules: m |= (h >= lo) & (h <= hi) & (s >= smin) & (v >= vmin)
    mi = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3))
    em = Image.composite(im, Image.new('RGB', im.size), mi)
    em.save(f'{G}/meshy/{SUB}/{n.lower()}/{n}_Meshy_emissive.png')
    print(n, 'glow pixels %.1f%%' % (100 * m.mean()))
    t = Image.new('RGB', (512, 256)); t.paste(im.resize((256, 256)), (0, 0)); t.paste(em.resize((256, 256)), (256, 0)); tiles.append(t)
o = Image.new('RGB', (1024, 256 * ((len(tiles) + 1) // 2)))
for i, t in enumerate(tiles): o.paste(t, ((i % 2) * 512, (i // 2) * 256))
o.save('glowmask_sheet.jpg', quality=85)
