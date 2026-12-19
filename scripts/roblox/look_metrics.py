"""Look gate (MASTER-PROMPT stage 2): compare stills against Old Souls frames on sharpness, detail, brightness, black share.
usage: python scripts/roblox/look_metrics.py <still.png|jpg> [...]   (Old Souls refs: out/ref/q/os_*.png)
Every image is centre-cropped to 9:16 and scaled to 360x640 (Old Souls' upload size) so the numbers compare.
Each metric must be within ~15% of the Old Souls mean (master prompt); out-of-band ones print WARN."""
import glob, sys
import cv2, numpy as np

def ref_frames(day=False, every=3):
    """His three 1080p videos' 2 fps frames. day=True keeps only daylight-lit frames (median luma 0.38-0.9, no white
    flashes): the targets for a sunny video, never his night grade (zaiyh 2026-12-19, Eyes Down: "Daytime, judged by eye")."""
    fs = sorted(f for d in ("ghost", "hexed", "skins") for f in glob.glob(f"out/ref/deep_{d}/os_2fps/*.jpg"))
    if day:
        fs = [f for f in fs if 0.38 < np.median(cv2.imread(f, 0)) / 255 < 0.9]
    return fs[::every]


def prep(path):
    im = cv2.imread(path)
    h, w = im.shape[:2]
    if w / h > 9 / 16:                      # landscape still: crop the middle 9:16
        cw = int(h * 9 / 16); x = (w - cw) // 2; im = im[:, x:x + cw]
    return cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA)

def metrics(im):
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    return {
        "sharpness": float(cv2.Laplacian(g, cv2.CV_32F).var() * 1000),
        "detail": float((cv2.Canny((g * 255).astype(np.uint8), 60, 140) > 0).mean() * 100),
        "brightness": float(g.mean() * 100),
        "black%": float((g < 0.08).mean() * 100),
    }

if __name__ == "__main__":   # importable by look_check.py without running
    refs = [metrics(prep(p)) for p in sorted(glob.glob("out/ref/q/os_*.png"))]
    assert refs, "no Old Souls refs in out/ref/q"
    ref = {k: float(np.mean([r[k] for r in refs])) for k in refs[0]}
    print("Old Souls mean  " + "  ".join(f"{k} {v:.2f}" for k, v in ref.items()))
    bad = 0
    for p in sys.argv[1:]:
        m = metrics(prep(p))
        parts = []
        for k, v in m.items():
            # black share is near zero in Old Souls: judge it in absolute points (within 3), the rest in % of the mean
            ok = abs(v - ref[k]) <= 3 if k == "black%" else abs(v - ref[k]) <= 0.15 * ref[k]
            bad += not ok
            parts.append(f"{k} {v:.2f}{'' if ok else ' WARN'}")
        print(f"{p.split(chr(92))[-1].split('/')[-1]:<40} " + "  ".join(parts))
    print("RESULT:", "all within band" if not bad else f"{bad} out of band")
