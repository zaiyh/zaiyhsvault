"""Did an approved scene change? Compares new frames with the clip zaiyh said yes to (2026-12-26: a leftover bike hung across
Memory Shop's approved shot 1, and by eye, on small previews, I had called V1 unchanged).
usage: approved_check.py <graded frames folder> <approved clip.mp4> [--sheet out.jpg] [--offset 0]
Frame N.jpg is compared with frame N of the clip (at least one frame in every 30 is needed). Overall brightness is lined up first,
so only things that moved, appeared or vanished count. FAIL when one patch covers 1.5% of the picture or more: LOOK at the sheet; either put the
scene back, or tell zaiyh and get his yes (he types: waive approved_check: why)."""
import glob, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W, H, TH, LIMIT = 270, 480, 34, 1.5


def biggest(a, b):
    """largest changed patch, % of the picture, and the mask"""
    a, b = (cv2.GaussianBlur(cv2.resize(x, (W, H), interpolation=cv2.INTER_AREA), (0, 0), 1.5).astype(np.float32) for x in (a, b))
    b = b * (np.median(a, (0, 1)) + 8) / (np.median(b, (0, 1)) + 8)
    m = (np.abs(a - b).max(2) > TH).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, _, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((5, 5), np.uint8)), 8)
    return (100 * max((st[i][4] for i in range(1, n)), default=0) / (W * H)), m


def main():
    import checklog
    d, clip = sys.argv[1:3]; opt = lambda k, x: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else x
    off, cap, F = int(opt("--offset", 0)), cv2.VideoCapture(clip), []
    while True:
        ok, x = cap.read()
        if not ok: break
        F.append(cv2.resize(x, (540, 960), interpolation=cv2.INTER_AREA))
    fs = sorted((int(os.path.basename(p)[:-4]) - off, p) for p in glob.glob(os.path.join(d, "[0-9]*.jpg"))); fs = [(n, p) for n, p in fs if 0 <= n < len(F)]
    assert F and len(fs) >= max(1, len(F) // 30 - 1), f"only {len(fs)} frames to compare with a clip of {len(F)}"
    rows, bad = [], []
    for n, p in fs:
        b = cv2.resize(cv2.imread(p), (540, 960), interpolation=cv2.INTER_AREA); s, m = biggest(F[n], b); rows.append((s, n, b, m))
        if s >= LIMIT: bad.append(n)
    for s, n, _, _ in sorted(rows, key=lambda r: -r[0])[:8]: print(f"  frame {n}: largest changed patch {s:.1f}% of the picture")
    if "--sheet" in sys.argv:
        t = [np.vstack([cv2.resize(F[n], (W, H)), cv2.resize(b, (W, H)), cv2.cvtColor(m * 255, cv2.COLOR_GRAY2BGR)]) for s, n, b, m in sorted(rows, key=lambda r: -r[0])[:7]]
        cv2.imwrite(opt("--sheet", ""), np.hstack(t))
    print(f"approved_check: {len(fs)} frames, {len(bad)} changed\nRESULT: {'FAIL' if bad else 'PASS'}")
    checklog.record("approved_check", not bad, f"{len(fs)} frames, changed: {bad[:8]}", d); sys.exit(1 if bad else 0)


if __name__ == "__main__": main()
