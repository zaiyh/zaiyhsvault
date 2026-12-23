"""Frame-to-frame change as video_check measures it (90x160 grey, mean abs difference; a pop is > 25 inside a shot).
usage: python projects/one-more-second/studio/diffs.py <frames_dir> [from] [to]   prints frame:diff for the range"""
import glob, os, re, sys
import numpy as np
from PIL import Image
L = lambda p: np.asarray(Image.open(p).convert("L").resize((90, 160)), np.float32)
fs = sorted(p for p in glob.glob(os.path.join(sys.argv[1], "*.jpg")) if re.match(r"\d+\.jpg$", os.path.basename(p)))
a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, len(fs))
prev = None; out = []
for i, p in enumerate(fs):
    x = L(p)
    if prev is not None and a <= i <= b: out.append(f"{i}:{np.abs(x - prev).mean():.0f}")
    prev = x
print(" ".join(out))
