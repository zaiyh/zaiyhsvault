import sys, glob, os
from PIL import Image
d = sys.argv[1]; fs = sorted(glob.glob(os.path.join(d, "*.jpg")))
n = len(fs); cols = 6; rows = (n + cols - 1) // cols; w, h = 270, 480
sh = Image.new("RGB", (cols * w, rows * h))
for i, f in enumerate(fs):
    sh.paste(Image.open(f).convert("RGB").resize((w, h)), ((i % cols) * w, (i // cols) * h))
sh.save(sys.argv[2], quality=80); print(n, sh.size)
