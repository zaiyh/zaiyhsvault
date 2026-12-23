"""Padlock picture for the lock at the back wall, same style as stand_screens.py (dark lab screen, glow, scanlines).
python lock_screen.py <out_dir>"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
K = 4; W, H = 800 * K, 512 * K; RED = (255, 60, 50)
bg = Image.new('RGBA', (W, H), (12, 18, 30, 255)); halo = Image.new('L', (W, H), 0)
ImageDraw.Draw(halo).ellipse([230 * K, 86 * K, 570 * K, 426 * K], fill=200); halo = halo.filter(ImageFilter.GaussianBlur(70 * K))
bg = Image.composite(Image.new('RGBA', (W, H), RED + (255,)), bg, halo.point(lambda v: v * 0.55)); d = ImageDraw.Draw(bg)
for y in range(0, H, 6 * K): d.line([(0, y), (W, y)], fill=(255, 255, 255, 10), width=K)
d.rounded_rectangle([8 * K, 8 * K, W - 9 * K, H - 9 * K], 40 * K, outline=RED + (255,), width=10 * K)
R = lambda *b: [v * K for v in b]; INK = (28, 16, 20, 255)
def grad(box, top, bot, r):   # rounded box with a vertical gradient
    x0, y0, x1, y1 = R(*box); m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([x0, y0, x1, y1], r * K, fill=255)
    g = Image.new('RGBA', (1, H)); [g.putpixel((0, y), tuple(int(a + (b - a) * min(1, max(0, (y - y0) / (y1 - y0)))) for a, b in zip(top, bot)) + (255,)) for y in range(H)]
    bg.paste(g.resize((W, H)), (0, 0), m)
for w, c in ((66, INK), (46, (150, 160, 176, 255)), (16, (232, 238, 246, 255))):      # shackle: outline, steel, shine
    off = 0 if w > 20 else 8; hw = w / 2
    d.arc(R(400 - 84 - hw + off, 70 + 33 - hw, 400 + 84 + hw - off, 70 + 33 + 168 + hw), 180, 360, fill=c, width=w * K)
    for sx in (-84, 84): d.rectangle(R(400 + sx - hw + (off if sx < 0 else -off) * 0, 184, 400 + sx + hw, 270), fill=c)
d.rounded_rectangle(R(268, 222, 532, 440), 40 * K, fill=INK); grad((280, 234, 520, 428), (255, 214, 80), (214, 128, 20), 30)
d.rounded_rectangle(R(294, 246, 506, 268), 11 * K, fill=(255, 240, 170, 255))
d.ellipse(R(372, 288, 428, 344), fill=INK); d.polygon(R(388, 330, 412, 330, 426, 396, 374, 396), fill=INK)
bg.resize((800, 512), Image.LANCZOS).convert('RGB').save(os.path.join(sys.argv[1], 'T_Screen_Lock.png'))
