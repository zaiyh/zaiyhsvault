"""Contact sheet of peek stills: sheet.py <out name> <cols> <peek name> [<peek name> ...] -> out/streetlight/peek/<out>.jpg
Each cell is labelled with its peek name. For my own checking and for approval sheets."""
import sys
from PIL import Image, ImageDraw
out, cols, names = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
ims = [Image.open(f"out/streetlight/peek/{n}.jpg") for n in names]
w = 1800 // cols; h = int(w * ims[0].height / ims[0].width)
rows = (len(ims) + cols - 1) // cols
sh = Image.new("RGB", (w * cols, h * rows), (16, 16, 20))
for i, im in enumerate(ims):
    c = im.resize((w, h)); d = ImageDraw.Draw(c); d.rectangle([0, 0, 9 * len(names[i]) + 12, 18], fill=(0, 0, 0)); d.text((6, 3), names[i], fill=(255, 255, 255))
    sh.paste(c, ((i % cols) * w, (i // cols) * h))
sh.save(f"out/streetlight/peek/{out}.jpg", quality=84); print(out, sh.size)
