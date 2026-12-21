"""SLAP bar icon in the style of T_Bar_Shop/Speed: red tile, the real paw render on it, white label.
python make_slap_icon.py <paw_render.png from blender/prop_closeups.py>  -> hotbar/T_Bar_Slap.png"""
import os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hotbar'); INK = (27, 16, 53, 255)
a = Image.open(f'{H}/T_Bar_Speed.png').convert('RGBA').resize((256, 256)).getchannel('A'); N = 256; K = 4; b = 21
g = Image.new('RGBA', (1, N))
for y in range(N): t = y / (N - 1); g.putpixel((0, y), (int(255 - 30 * t), int(125 - 85 * t), int(100 - 25 * t), 255))
inner = Image.new('L', (N * K, N * K)); ImageDraw.Draw(inner).rounded_rectangle((b * K, b * K, (N - b) * K, (N - b) * K), 38 * K, fill=255); inner = inner.resize((N, N), Image.LANCZOS)
tile = Image.new('RGBA', (N, N), INK); tile.putalpha(a); tile.paste(g.resize((N, N)), (0, 0), inner)
paw = Image.open(sys.argv[1]); paw = paw.crop(paw.getbbox()); w = 182; paw = paw.resize((w, paw.height * w // paw.width), Image.LANCZOS)
lay = Image.new('RGBA', (N, N)); lay.paste(paw, ((N - w) // 2, 30))
ink = Image.new('RGBA', (N, N), INK); ink.putalpha(lay.getchannel('A').filter(ImageFilter.MaxFilter(9)))
tile = Image.alpha_composite(Image.alpha_composite(tile, ink), lay)
ImageDraw.Draw(tile).text((N // 2, 198), 'SLAP', font=ImageFont.truetype('impact.ttf', 54), anchor='mm', fill='white', stroke_width=9, stroke_fill=INK)
tile.putalpha(ImageChops.multiply(tile.getchannel('A'), a)); tile.save(f'{H}/T_Bar_Slap.png')
