"""Tuning gate for a set's still frames: every picture target at once, from his three 1080p videos (2026-12-13).
  python scripts/roblox/tune_check.py <frames_dir> [--day]    -> one line per target, PASS/FAIL, exit 1 on any FAIL
Ranges = the spread of ghost/hexed/skins (scripts/roblox/ref_compare.py), warmth for a warm mood (hexed/skins).
No full recording until this passes on the set's test frames.
--day: ranges and ratios from his daytime frames only (zaiyh 2026-12-19), each range = the three videos' spread, widened."""
import glob, os, sys
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from look_deep import stills, load, table
from look_metrics import prep, metrics, ref_frames
import checklog  # the check ticks its own box in projects/<video>/checks.json

# measure: (low, high)  -- the 1080p videos' own range, a little widened
T = {"crushed (maxRGB<=0.05) %": (5.5, 8.5), "warmth R-B": (0.08, 0.15), "luma p50": (0.25, 0.48),
     "luma p95": (0.69, 0.87), "luma p99": (0.84, 0.96), "contrast (luma std)": (0.21, 0.26),
     "saturation mean": (0.49, 0.62), "small bright blobs (sparks/lights)": (40, 70),
     "grain in flat areas (x1000)": (0.5, 0.95), "edge density % (Canny)": (3.5, 6.0), "flat area %": (40, 58),
     "local contrast (tile std)": (0.075, 0.115)}
DAY = "--day" in sys.argv
REF = ref_frames(DAY)


def day_targets():
    # same method as T: each video's own table, range = min..max of the three, widened outward by 10% of the value
    per = [table([stills(load(f)) for f in REF if f"deep_{v}" in f.replace("\\", "/")]) for v in ("ghost", "hexed", "skins")]
    lo = {k: float(min(p[k] for p in per)) for k in T}; hi = {k: float(max(p[k] for p in per)) for k in T}
    return {k: (round(lo[k] - 0.1 * abs(lo[k]), 3), round(hi[k] + 0.1 * abs(hi[k]), 3)) for k in T}

if DAY:
    T = day_targets()   # at import, so tune_search searches toward the same targets

if __name__ == "__main__":
    fs = sorted(glob.glob(os.path.join(sys.argv[1], "*.jpg")))
    assert fs and REF, "no frames"
    t = table([stills(load(f)) for f in fs]); bad = 0
    for k, (lo, hi) in T.items():
        ok = lo <= t[k] <= hi; bad += not ok
        print(f"{k:40s} {t[k]:8.3f}   target {lo}-{hi}   {'PASS' if ok else 'FAIL'}")
    R = [metrics(prep(p)) for p in REF]; F = [metrics(prep(p)) for p in fs]
    for k in ("sharpness", "detail"):
        r = np.median([x[k] for x in F]) / np.median([x[k] for x in R]); ok = 0.85 <= r <= 1.15; bad += not ok
        print(f"{k:40s} {r:8.2f}x  target 0.85-1.15x   {'PASS' if ok else 'FAIL'}")
    print("RESULT:", "PASS" if not bad else f"FAIL ({bad})")
    checklog.record("tune_check", not bad, f"{bad} targets failed", " ".join(sys.argv[1:])); sys.exit(1 if bad else 0)
