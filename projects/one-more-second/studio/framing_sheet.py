# Framing sheet / storyboard from recorded passes: first, middle and last frame of every shot (stage 7.2).
# usage: python framing_sheet.py <out dir> <scene>=<frames dir> ...      e.g.  2=s2_g 3=s3_g   (dirs under out/one-more-second)
# Writes <out dir>/frames/<shot>_{a,b,c}.jpg at full size (for look_check) and <out dir>/scene<n>.jpg (the sheet).
import glob, os, shutil, sys
from PIL import Image, ImageDraw
ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "..", "out", "one-more-second")
out = sys.argv[1]; fr = os.path.join(out, "frames"); os.makedirs(fr, exist_ok=True)
TW, TH, PER = 160, 284, 3
for arg in sys.argv[2:]:
    n, d = arg.split("="); files = sorted(glob.glob(os.path.join(ROOT, d, "*.jpg")))
    t = open(os.path.join(ROOT, f"{'v1' if n == '1' else 's' + n}_cuts.txt")).read().split()
    cuts = [(t[i], int(t[i + 1])) for i in range(0, len(t), 2)]
    rows = -(-len(cuts) // PER); sheet = Image.new("RGB", (TW * 3 * PER + 8 * (PER - 1), (TH + 16) * rows), "black")
    dr = ImageDraw.Draw(sheet)
    for j, (name, a) in enumerate(cuts):
        b = (cuts[j + 1][1] if j + 1 < len(cuts) else len(files)) - 1
        x0, y0 = (j % PER) * (TW * 3 + 8), (j // PER) * (TH + 16)
        dr.text((x0 + 3, y0 + 2), f"{name}  {a}-{b}  {(b - a + 1) / 30:.2f} s", fill="white")
        for k, f in enumerate((a, (a + b) // 2, b)):
            shutil.copyfile(files[f], os.path.join(fr, f"{name[1:].zfill(2)}_{'abc'[k]}.jpg"))
            sheet.paste(Image.open(files[f]).convert("RGB").resize((TW, TH)), (x0 + k * TW, y0 + 16))
    p = os.path.join(out, f"scene{n}.jpg"); sheet.save(p, quality=88); print(p, sheet.size, len(cuts), "shots", len(files), "frames")
