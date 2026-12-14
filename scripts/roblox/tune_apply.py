"""Apply a tune_search BEST line to full-size raw frames with studio_rec's own look pass (2026-12-13).
  python scripts/roblox/tune_apply.py <raw_dir> <out_dir> "gain=.. cool=.. LIFT=.. ..."
Then run tune_check.py on <out_dir>: that, not the half-size search, is the gate."""
import glob, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_rec as R

raw, out, line = sys.argv[1:4]
p = {k: float(v) for k, v in (x.split("=") for x in line.split())}
for k in ("LIFT", "BP", "GAMMA", "GBP", "GMID", "GWARM", "GSAT", "GSOFT"): setattr(R, k, p[k])
R.SOFT = False; R.GAIN, R.COOL = 1.0, 0.0; os.makedirs(out, exist_ok=True)   # gain/cool applied here, not twice
for f in sorted(glob.glob(os.path.join(raw, "*.jpg"))):
    x = np.asarray(Image.open(f).convert("RGB"), np.float32) / 255 * p["gain"] * np.array([1 - p["cool"], 1, 1 + p["cool"]], np.float32)
    R.polish(Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8))).save(os.path.join(out, os.path.basename(f)), quality=92)
print("applied to", len(glob.glob(os.path.join(raw, "*.jpg"))), "frames ->", out)
