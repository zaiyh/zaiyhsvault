# Grade-by-eye preview (zaiyh 2026-12-24: "Grade by eye"): applies candidate grades to a set's RAW look stills with the
# recorder's own polish pass, offline (no Studio, no recording), and writes one sheet: a row per candidate, raw on top.
# usage: python grade_preview.py <set> <candidates.json> <out.jpg>     candidates: {"name": {"GAIN": .., ...}, ...}
import glob, json, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts", "roblox"))
import studio_rec as R   # noqa: E402  (only its polish pass is used)

st, cj, out = sys.argv[1:4]
raws = [Image.open(f).convert("RGB") for f in sorted(glob.glob(f"out/one-more-second/gate/{st}_raw/*.jpg"))]
cands = json.load(open(cj, encoding="utf-8"))
TW, TH = 216, 384
rows = [("raw", [r.resize((TW, TH)) for r in raws])]
for name, g in cands.items():
    for k, v in g.items(): setattr(R, k, v)
    rows.append((name, [R.polish(r).resize((TW, TH)) for r in raws]))
sheet = Image.new("RGB", (TW * len(raws), TH * len(rows)), "black"); d = ImageDraw.Draw(sheet)
for j, (name, ims) in enumerate(rows):
    for i, im in enumerate(ims): sheet.paste(im, (i * TW, j * TH))
    d.rectangle((0, j * TH, 8 + 7 * len(name), j * TH + 14), fill="black"); d.text((3, j * TH + 1), name, fill="white")
sheet.save(out, quality=88); print(out, sheet.size)
