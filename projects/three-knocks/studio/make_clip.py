"""Recorded frames -> the folder Remotion reads, softened a little.   make_clip.py <rec folder> [<re-recorded folder>:<first frame> ...]
Later folders replace frames of the first (a re-recorded range; its files start at 0000). Softening: Gaussian .7 px. Raw frames measured 1.38x as sharp as Old Souls, with .7 it is 1.05x, no loss seen at full size (2026-12-31)."""
import sys, re, cv2; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
R = Path(__file__).resolve().parents[3]; O = R / "public/blender/three-knocks"; O.mkdir(parents=True, exist_ok=True); src = {}
for a in sys.argv[1:]:
    d, _, at = a.partition(":"); fs = sorted(p for p in Path(d).glob("*.jpg") if re.fullmatch(r"\d{4}\.jpg", p.name)); lo = int(at) - int(fs[0].stem) if at else 0
    src.update({int(p.stem) + lo: p for p in fs})
assert sorted(src) == list(range(len(src))), "frames missing"
for p in O.glob("*.jpg"):
    if re.fullmatch(r"\d{4}\.jpg", p.name) and int(p.stem) >= len(src): p.unlink()      # only its own numbered frames, left from a longer cut
def one(i): cv2.imwrite(str(O / f"{i:04d}.jpg"), cv2.GaussianBlur(cv2.imread(str(src[i])), (0, 0), .7), [cv2.IMWRITE_JPEG_QUALITY, 98, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
with ThreadPoolExecutor(4) as e: list(e.map(one, src))
print(len(src), "frames ->", O)
