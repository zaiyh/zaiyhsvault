"""Pie: the finish on recorded frames. .venv\\Scripts\\python.exe projects/pie/studio/grade_clip.py <raw frames> <out frames> [--soft a-b,a-b]
Three rules, by what the shot is (zaiyh, 2026-12-29: "analyze and figure out what's causing it"):
  s1-s12, approved: brightness cut at .218, mids lifted. Never change.
  day (s13, s14, s19, s30-s35): the same curve in the lights and mids, but the shadows fade out instead of being cut. The cut turned Dad's green jumper and the green panels black.
  night (s15-s18, s20-s29b): Studio's own light, no cut at all. These are lit dark already; a second darkening wiped out hair, doorway and floor.
--soft names the night frames when the numbers are not the video's own (the storyboard)."""
import glob, os, sys; from concurrent.futures import ThreadPoolExecutor; import cv2, numpy as np
BP, G, W = .218, .81, .07; own = "--soft" not in sys.argv
NIGHT = [tuple(map(int, x.split("-"))) for x in ("468-639,693-1115" if own else sys.argv[sys.argv.index("--soft") + 1]).split(",")]
def toe(x): return W * np.log1p(np.exp((x - BP) / W))
def one(f):
    i = int(os.path.basename(f)[:4]); a = cv2.imread(f).astype(np.float32) / 255
    if not any(p <= i <= q for p, q in NIGHT):
        l = a.max(2, keepdims=True); n = np.clip((l - BP) / (1 - BP), 0, 1) if own and i < 386 else np.clip((toe(l) - toe(0.)) / (toe(1.) - toe(0.)), 0, 1)
        a = np.clip(a * n ** G / np.maximum(l, 1e-3), 0, 1)
    else: a = np.clip(a + .2 * (a - cv2.GaussianBlur(a, (0, 0), 1.2)), 0, 1)   # the day curve makes those shots 1.14x crisper; this gives night the same 1.14x (measured). The old blur on s24-s29b was for a glittering road that is gone
    cv2.imwrite(os.path.join(sys.argv[2], os.path.basename(f)), (a * 255 + .5).astype(np.uint8), [1, 97])
os.makedirs(sys.argv[2], exist_ok=True); F = sorted(glob.glob(os.path.join(sys.argv[1], "[0-9]*.jpg")))
with ThreadPoolExecutor(4) as x: list(x.map(one, F))
print("graded", len(F))
