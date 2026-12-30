"""Three Words: the finish on recorded frames. A black point on brightness only (hue kept), mids lifted back; same method as Pie.
  grade_clip.py <raw frames> <out frames> [--bp .195] [--g .78]
Dad's dark coat goes black in the street at that level: frames 0-100 (s1-s3) get .13 (2026-12-29)."""
import glob, os, sys; from concurrent.futures import ThreadPoolExecutor; import cv2, numpy as np
arg = lambda k, d: float(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
BP, G = arg("--bp", .195), arg("--g", .78); SOFT = [(0, 100, .13, .84), (377, 500, .16, .81), (501, 765, .17, .80), (766, 980, .145, .835), (981, 1252, .195, .78), (1253, 1548, .145, .835)]   # school, birthday, then lake and hospital: Dad's coat stays readable
def one(f):
    a = cv2.imread(f).astype(np.float32) / 255; l = a.max(2, keepdims=True); i = int(os.path.basename(f)[:4]); bp, g = next(((b, m) for x, y, b, m in SOFT if x <= i <= y), (BP, G)); n = np.clip((l - bp) / (1 - bp), 0, 1) ** g
    cv2.imwrite(os.path.join(sys.argv[2], os.path.basename(f)), (np.clip(a * n / np.maximum(l, 1e-3), 0, 1) * 255 + .5).astype(np.uint8), [1, 97])
os.makedirs(sys.argv[2], exist_ok=True); F = sorted(glob.glob(os.path.join(sys.argv[1], "[0-9]*.jpg")))
with ThreadPoolExecutor(4) as x: list(x.map(one, F))
print("graded", len(F))
