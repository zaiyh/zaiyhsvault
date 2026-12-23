import sys, glob, os
from PIL import Image
d, out, step = sys.argv[1], sys.argv[2], int(sys.argv[3])
fs = sorted(glob.glob(os.path.join(d, "*.jpg")))[::step]
cols = 10; rows = (len(fs) + cols - 1) // cols; w, h = 162, 288
sh = Image.new("RGB", (cols * w, rows * h))
for i, f in enumerate(fs): sh.paste(Image.open(f).convert("RGB").resize((w, h)), ((i % cols) * w, (i // cols) * h))
sh.save(out, quality=80); print(len(fs), sh.size)
