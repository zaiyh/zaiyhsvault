"""Recorded frames of the first clip as sheets, n frames a shot evenly spread, one row a shot.   clip_sheet.py <frames dir> <out stem> [per sheet=4] [n=8] [s1 s8 ...]"""
import sys; from pathlib import Path; from PIL import Image, ImageDraw
L = [37, 25, 25, 35, 25, 40, 29, 42, 27, 19, 41, 42, 41, 39]; D, out = Path(sys.argv[1]), sys.argv[2]; per, n = (list(map(int, sys.argv[3:5])) + [4, 8])[:2] if len(sys.argv) > 4 else (4, 8)
ks = sys.argv[5:] or [f"s{i + 1}" for i in range(14)]; total = len(list(D.glob("[0-9][0-9][0-9][0-9].jpg"))); W, H = 270, 480
for p in range(0, len(ks), per):
    row = ks[p:p + per]; im = Image.new("RGB", (W * n, H * len(row)))
    for r, k in enumerate(row):
        i = int(k[1:]) - 1; a = sum(L[:i]); m = (total - a if i == 13 else L[i])
        for c in range(n): f = min(total - 1, a + round(c * (m - 1) / (n - 1))); q = Image.open(D / f"{f:04d}.jpg").resize((W, H)); ImageDraw.Draw(q).text((4, 4), f"{k} f{f}", fill=(255, 60, 60)); im.paste(q, (c * W, r * H))
    im.save(f"{out}_{p // per + 1}.jpg", quality=88); print(f"{out}_{p // per + 1}.jpg", row)
