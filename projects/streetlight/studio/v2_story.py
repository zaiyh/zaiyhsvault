"""Storyboard of the whole video for zaiyh's phone: v2_story.py <graded stills folder> <out prefix>. The middle frame of every shot, in order,
with its number and the words spoken over it; 5 across, 15 a sheet."""
import os, re, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1:3]
c = [int(l.split()[1]) for l in open("out/streetlight/v2_cuts.txt")] + [int(open("out/streetlight/v2_end.txt").read())]
line = dict(re.findall(r"^\| (s\d+) \| (.*?) \|", open("projects/streetlight/shots.md", encoding="utf-8").read(), re.M))
W, H, T = 400, 711, 84; F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 25)
for p in range(0, 65, 15):
    g = range(p, min(65, p + 15)); im = Image.new("RGB", (5 * W, -(-len(g) // 5) * (H + T)), (18, 18, 22)); dr = ImageDraw.Draw(im)
    for i, k in enumerate(g):
        x, y = i % 5 * W, i // 5 * (H + T); f = (c[k] + c[k + 1] - 1) // 2
        f = min((int(n[:4]) for n in os.listdir(d) if n[:4].isdigit()), key=lambda n: abs(n - f))   # the still nearest the middle
        im.paste(Image.open(f"{d}/{f:04d}.jpg").convert("RGB").resize((W - 6, H - 6), Image.LANCZOS), (x + 3, y + 3))
        for j, t in enumerate(textwrap.wrap(f"{k + 1}. {line[f's{k + 1}']}", 27)[:3]): dr.text((x + 10, y + H + 1 + j * 27), t, font=F, fill="white")
    im.save(f"{out} {p // 15 + 1}.jpg", quality=86); print(f"{out} {p // 15 + 1}.jpg", im.size)
