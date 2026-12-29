"""Pie: the finish on recorded frames. A black point on brightness only (hue kept), mids lifted back. Measured against Old Souls with look_check (2026-12-29).
  .venv\\Scripts\\python.exe projects/pie/studio/grade_clip.py <raw frames> <out frames>"""
import glob, os, sys; from concurrent.futures import ThreadPoolExecutor; import cv2, numpy as np
BP, G = .218, .81
def one(f):
    a = cv2.imread(f).astype(np.float32) / 255; l = a.max(2, keepdims=True); n = np.clip((l - BP) / (1 - BP), 0, 1) ** G
    cv2.imwrite(os.path.join(sys.argv[2], os.path.basename(f)), (np.clip(a * n / np.maximum(l, 1e-3), 0, 1) * 255 + .5).astype(np.uint8), [1, 97])
os.makedirs(sys.argv[2], exist_ok=True); F = sorted(glob.glob(os.path.join(sys.argv[1], "[0-9]*.jpg")))
with ThreadPoolExecutor(4) as x: list(x.map(one, F))
print("graded", len(F))
