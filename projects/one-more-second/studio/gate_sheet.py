import sys, glob, os
from PIL import Image
d = sys.argv[1]; fs = sorted(glob.glob(os.path.join(d, "[0-9]*.jpg")))[:6]
W, H = 400, 711
s = Image.new("RGB", (W * 3, H * 2))
for i, f in enumerate(fs):
    s.paste(Image.open(f).convert("RGB").resize((W, H), Image.LANCZOS), ((i % 3) * W, (i // 3) * H))
o = d.rstrip("\\/") + "_sheet.jpg"; s.save(o, quality=82); print(o)
