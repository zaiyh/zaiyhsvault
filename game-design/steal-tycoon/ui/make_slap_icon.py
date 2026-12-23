"""SLAP bar icon in the style of T_Bar_Shop/Speed: red tile, the real paw render on it, white label.
python make_slap_icon.py <paw_render.png from blender/prop_closeups.py>  -> hotbar/T_Bar_Slap.png
Turret: python make_slap_icon.py <blender/out/stun_turret/view_three.png> Turret TURRET 120,250,215 5,140,125 142"""
import os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hotbar'); INK = (27, 16, 53, 255)
a = Image.open(f'{H}/T_Bar_Speed.png').convert('RGBA').resize((256, 256)).getchannel('A'); N = 256; K = 4; b = 21
NAME, LABEL = sys.argv[2:4] if len(sys.argv) > 3 else ('Slap', 'SLAP')
TOP, BOT = ([int(v) for v in s.split(',')] for s in (sys.argv[4:6] if len(sys.argv) > 5 else ('255,125,100', '225,40,75'))); w = int(sys.argv[6]) if len(sys.argv) > 6 else 182
g = Image.new('RGBA', (1, N))
for y in range(N): t = y / (N - 1); g.putpixel((0, y), (*(int(p + (q - p) * t) for p, q in zip(TOP, BOT)), 255))
inner = Image.new('L', (N * K, N * K)); ImageDraw.Draw(inner).rounded_rectangle((b * K, b * K, (N - b) * K, (N - b) * K), 38 * K, fill=255); inner = inner.resize((N, N), Image.LANCZOS)
tile = Image.new('RGBA', (N, N), INK); tile.putalpha(a); tile.paste(g.resize((N, N)), (0, 0), inner)
paw = Image.open(sys.argv[1]); paw = paw.crop(paw.getbbox()); paw = paw.resize((w, paw.height * w // paw.width), Image.LANCZOS)
lay = Image.new('RGBA', (N, N)); lay.paste(paw, ((N - w) // 2, 30 if LABEL else (N - paw.height) // 2))   # no label = Item Shop picture, centred
ink = Image.new('RGBA', (N, N), INK); ink.putalpha(lay.getchannel('A').filter(ImageFilter.MaxFilter(9)))
tile = Image.alpha_composite(Image.alpha_composite(tile, ink), lay)
if LABEL: ImageDraw.Draw(tile).text((N // 2, 198), LABEL, font=ImageFont.truetype('impact.ttf', 54), anchor='mm', fill='white', stroke_width=9, stroke_fill=INK)
tile.putalpha(ImageChops.multiply(tile.getchannel('A'), a)); tile.save(f'{H}/T_Bar_{NAME}.png' if LABEL else f'{H}/../item_shop/T_Item_{NAME}.png')
