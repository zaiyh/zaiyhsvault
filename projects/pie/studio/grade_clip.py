"""Pie: the finish on recorded frames. A black point on brightness only (hue kept), mids lifted back. Measured against Old Souls with look_check (2026-12-29).
  .venv\\Scripts\\python.exe projects/pie/studio/grade_clip.py <raw frames> <out frames> [--soft a-b,a-b]
Night shots get a softer black point: at .218 their faces went black (storyboard, 2026-12-29). Default frames: s15-s18, s20-s21, s23-s29b. The approved s1-s12 keep theirs."""
import glob, os, sys; from concurrent.futures import ThreadPoolExecutor; import cv2, numpy as np
BP, G = .218, .81; NIGHT = .10; R = sys.argv[sys.argv.index("--soft") + 1] if "--soft" in sys.argv else "468-639,693-761,795-1115"; SOFT = [tuple(map(int, x.split("-"))) for x in R.split(",")]
def one(f):
    a = cv2.imread(f).astype(np.float32) / 255; l = a.max(2, keepdims=True); i = int(os.path.basename(f)[:4]); bp = NIGHT if any(a0 <= i <= b0 for a0, b0 in SOFT) else BP; n = np.clip((l - bp) / (1 - bp), 0, 1) ** G
    cv2.imwrite(os.path.join(sys.argv[2], os.path.basename(f)), (np.clip(a * n / np.maximum(l, 1e-3), 0, 1) * 255 + .5).astype(np.uint8), [1, 97])
os.makedirs(sys.argv[2], exist_ok=True); F = sorted(glob.glob(os.path.join(sys.argv[1], "[0-9]*.jpg")))
with ThreadPoolExecutor(4) as x: list(x.map(one, F))
print("graded", len(F))
