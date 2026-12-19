"""Lightning-arc mask for the Mythic/Secret aura: jagged near-vertical bolts with a soft glow, black elsewhere,
tileable left-right (it wraps around the aura cylinder). 512 px.  .venv python make_bolt_tex.py <out.png>"""
import sys, random
from PIL import Image, ImageDraw, ImageFilter

N = 512
random.seed(5)
big = Image.new('L', (N * 3, N), 0)
d = ImageDraw.Draw(big)

def bolt(x, y0, y1, w, depth):
    pts, y = [(x, y0)], y0
    while y < y1:
        y += random.uniform(18, 40); x += random.uniform(-26, 26)
        pts.append((x, min(y, y1)))
    for ox in (0, N, 2 * N):
        d.line([(px + ox, py) for px, py in pts], fill=255, width=w)
    if depth:   # forks
        for px, py in random.sample(pts[1:-1], min(2, len(pts) - 2)):
            bolt(px, py, py + random.uniform(60, 140), max(1, w - 2), depth - 1)

for i in range(5):
    bolt(N * (i + random.uniform(0.2, 0.8)) / 5, random.uniform(0, 60), N - random.uniform(0, 80), 4, 1)
sharp = big.crop((N, 0, 2 * N, N))
glow = sharp.filter(ImageFilter.GaussianBlur(7)).point(lambda v: min(255, v * 2))
out = Image.composite(sharp, glow, sharp)        # crisp core over soft halo
out.save(sys.argv[1])
print('saved', sys.argv[1])
