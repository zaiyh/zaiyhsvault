"""First, middle and last recorded frame of every shot, one row of three per shot, two shots a line.   clip_sheet.py <frames dir> <out.jpg> [s1 s8]"""
import sys; from pathlib import Path; from PIL import Image
sys.path.insert(0, str(Path(__file__).parent)); from scenes import LEN
D, out = Path(sys.argv[1]), sys.argv[2]; ks = list(LEN); a, b = (sys.argv[3:5] + ["s1", "s10"])[:2] if len(sys.argv) > 4 else ("s1", "s10")
at, n = {}, 0
for k in ks: at[k] = n; n += LEN[k]
fs = [f for k in ks[ks.index(a):ks.index(b) + 1] for f in (at[k], at[k] + LEN[k] // 2, at[k] + LEN[k] - 1)]; W, H, C = 324, 576, 6
sheet = Image.new("RGB", (W * C, H * -(-len(fs) // C)))
for i, f in enumerate(fs): sheet.paste(Image.open(D / f"{f:04d}.jpg").resize((W, H)), (i % C * W, i // C * H))
sheet.save(out, quality=90); print(out, fs)
