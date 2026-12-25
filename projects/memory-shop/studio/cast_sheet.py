"""Cast line-up sheet: three rows, front | back | above. Needs cast.luau run and REC_STUDIO. Saves out/memory-shop/peek/cast_lineup.jpg"""
import os, subprocess, sys
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
s = Image.new("RGB", (3 * 700, 3 * 330), "white")
for r, z in enumerate((-60, 0, 60)):
    for c, (n, e, crop) in enumerate((("f", f"-1000,4.2,{z-24}", 75), ("b", f"-1000,7,{z+24}", 75), ("a", f"-1000,17,{z-17}", 80))):
        subprocess.run([sys.executable, os.path.join(here, "peek.py"), f"cl_{n}{r}", "day", e, f"-1000,2.8,{z}", "37", "0"], check=True, stdout=subprocess.DEVNULL)
        i = Image.open(f"out/memory-shop/peek/cl_{n}{r}.jpg"); s.paste(i.crop((52, crop, 848, crop + 372)).resize((696, 326)), (c * 700, r * 330))
s.save("out/memory-shop/peek/cast_lineup.jpg", quality=88); print(s.size)
