"""Contact sheets of V2 stills with shot numbers: v2_sheet.py <still folder> <out prefix> [per sheet 15] [shots csv]"""
import os, re, sys
from PIL import Image, ImageDraw
d, out = sys.argv[1:3]; per = int(sys.argv[3]) if len(sys.argv) > 3 else 15; only = set(sys.argv[4].split(",")) if len(sys.argv) > 4 else None
src = open("projects/streetlight/studio/V2Shots.lua", encoding="utf-8").read()
cuts = [round(float(x) * 30) for x in re.search(r"local CUTS = \{ (.*?) \}", src)[1].split(",")]
fs = sorted(int(f[:-4]) for f in os.listdir(d) if re.fullmatch(r"\d+\.jpg", f))
sh = lambda f: max(k for k in range(65) if cuts[k] <= f) + 1
fs = [f for f in fs if not only or str(sh(f)) in only]
W, H = 300, 533
for p in range(0, len(fs), per):
    g = fs[p:p + per]; c = 5 if per <= 15 else 8; r = -(-len(g) // c); im = Image.new("RGB", (c * W, r * (H + 16)), "white"); dr = ImageDraw.Draw(im)
    for k, f in enumerate(g):
        x, y = k % c * W, k // c * (H + 16); im.paste(Image.open(f"{d}/{f:04d}.jpg").convert("RGB").resize((W, H)), (x, y + 16)); dr.text((x + 4, y + 2), f"s{sh(f)}  f{f}", fill="black")
    im.save(f"{out}_{p // per + 1}.jpg", quality=82); print(f"{out}_{p // per + 1}.jpg", im.size)
