"""Old Souls look gate: compare a folder of recorded frames with the Old Souls reference frames (out/ref/q/os_*.png).
usage: python scripts/roblox/look_check.py <frames_dir> [--glob "[0-9]*.jpg"] [--day]  (--day: daytime Old Souls frames only)
Bands (lab/MASTER-PROMPT.md, measured on The Well 2026-12-13): sharpness, brightness within 15% of Old Souls, detail 0.85-1.62x
(median ratio), black% within 3 points, blown whites (pixels with min RGB >= 235) median <= 1% and no frame over 8%.
Prints one line per measure and PASS/FAIL; exit code 1 on any FAIL. Look at images only for what fails."""
import argparse, glob, os, sys
import checklog  # the check ticks its own box in projects/<video>/checks.json
import numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from look_metrics import prep, metrics, ref_frames

def hot(p):
    return 100 * float((cv2.imread(p).min(2) >= 235).mean())

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("dir"); ap.add_argument("--glob", default="[0-9]*.jpg"); ap.add_argument("--day", action="store_true")
    a = ap.parse_args()
    # the whole video (344 frames, out/ref/deep) by default: the 30 picked stills in out/ref/q are 58% sharper and less
    # black than Old Souls as a whole, which pushed us to over-sharpen (lab/old-souls-deep-look.md, 2026-12-13)
    # picture quality from his three 1080p videos (Old Souls is only a compressed 360p copy; ref_compare.py, 2026-12-13)
    ref = ref_frames(a.day) or sorted(glob.glob("out/ref/deep/os_2fps/*.jpg")); fs = sorted(glob.glob(os.path.join(a.dir, a.glob)))
    assert ref, "no Old Souls reference frames in out/ref/q/"
    assert fs, f"no frames in {a.dir}: check the folder is the CURRENT sheet (a stale folder fooled us on The Well)"
    X = ThreadPoolExecutor(6); M = lambda p: metrics(prep(p)); R = list(X.map(M, ref)); F = list(X.map(M, fs))
    med = lambda L, k: float(np.median([m[k] for m in L]))
    ok = True
    print(f"{len(fs)} frames vs {len(ref)} Old Souls frames{' (daytime only)' if a.day else ''}")
    for k in ("sharpness", "detail", "brightness"):
        # detail may reach Old Souls' own upper quartile (1.62x his median): a ceiling of 1.15x punished the detailed
        # sets zaiyh asks for (Shield Summon V1, 2026-12-16: "Dress the s4 clip only and head on the next step")
        r = med(F, k) / med(R, k); good = 0.85 <= r <= (1.62 if k == "detail" else 1.15); ok &= good
        print(f"{k:11s} {r:5.2f}x Old Souls   {'PASS' if good else 'FAIL'}")
    d = med(F, "black%") - med(R, "black%"); good = abs(d) <= 3; ok &= good
    print(f"black%      {med(F, 'black%'):5.1f} vs {med(R, 'black%'):.1f} ({d:+.1f} pts)   {'PASS' if good else 'FAIL'}")
    h = list(zip(X.map(hot, fs), [os.path.basename(p) for p in fs])); hm = float(np.median([x for x, _ in h])); worst = [f"{n} {x:.1f}%" for x, n in h if x > 8]
    good = hm <= 1 and not worst; ok &= good
    print(f"blown white median {hm:.2f}% (Old Souls 0.1-0.5%)  over 8%: {worst or 'none'}   {'PASS' if good else 'FAIL'}")
    print("RESULT:", "PASS" if ok else "FAIL")
    checklog.record("look_check", ok, f"blown {hm:.2f}%", " ".join(sys.argv[1:]))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
