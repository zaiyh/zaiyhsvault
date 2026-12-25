# Contact sheet of one set's six gate stills, small.  usage: gate_sheet.py <set dir name under out/streetlight/gate> [...]
import sys, glob
from PIL import Image
for d in sys.argv[1:]:
    fs = sorted(glob.glob(f"out/streetlight/gate/{d}/0*.jpg"))[:6]
    sh = Image.new("RGB", (300 * len(fs), 533))
    for i, f in enumerate(fs): sh.paste(Image.open(f).resize((300, 533)), (i * 300, 0))
    sh.save(f"out/streetlight/peek/G_{d}.jpg", quality=80); print(f"G_{d}")
