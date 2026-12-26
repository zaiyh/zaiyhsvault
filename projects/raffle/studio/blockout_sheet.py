"""Raffle: contact sheets of blockout.py's frames, start, middle and end of each shot with its line. blockout_sheet.py <frames> <out.jpg> [s1 ...]"""
import os, re, sys, glob
from PIL import Image, ImageDraw, ImageFont
here = os.path.dirname(os.path.abspath(__file__)); fr, dst = sys.argv[1:3]; pick = sys.argv[3:]; W, H = 180, 320
txt = {m[1]: m[2].strip() for m in (re.match(r"\| (s\d+) \| (.*?) \|", l) for l in open(os.path.join(here, "..", "shots.md"), encoding="utf-8")) if m}
F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 14); L = [k for k in txt if (not pick or k in pick) and glob.glob(f"{fr}/s{int(k[1:]):02d}_*.png")]
cols = min(3, len(L)); sh = Image.new("RGB", (cols * (3 * W + 16), -(-len(L) // cols) * (H + 28)), "white"); d = ImageDraw.Draw(sh)
for i, k in enumerate(L):
    x, y = i % cols * (3 * W + 16), i // cols * (H + 28); d.text((x + 4, y + 5), f"{k}  {txt[k]}", fill=(20, 20, 20), font=F); f = sorted(glob.glob(f"{fr}/s{int(k[1:]):02d}_*.png"))
    for j, q in enumerate(f[:3]): sh.paste(Image.open(q).convert("RGB").resize((W, H)), (x + j * (W + 2), y + 26))
sh.save(dst, quality=86); print(dst, sh.size)
