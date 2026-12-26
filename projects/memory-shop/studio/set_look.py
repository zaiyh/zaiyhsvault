"""Look numbers per set against Old Souls (sunny sets against his daytime frames). Numbers only; look_check stays the gate.
usage: set_look.py <graded stills folder>"""
import glob, os, sys
import numpy as np
sys.path.insert(0, "scripts/roblox")
from look_metrics import prep, metrics, ref_frames
import cv2
DAY = {"shop", "street", "early", "gold", "dawn"}
def main():
    d = sys.argv[1]; c = [int(l.split()[1]) for l in open("out/memory-shop/all_cuts.txt") if l.strip()]; st = [l.split()[1] for l in open("out/memory-shop/all_sets.txt") if l.strip()]
    def extra(p): h = cv2.cvtColor(prep(p), cv2.COLOR_BGR2HSV).astype(float); return {"sat": h[..., 1].mean(), "shadow": np.percentile(h[..., 2], 10), "contrast": h[..., 2].std()}
    full = lambda p: {**metrics(prep(p)), **extra(p)}
    R = {True: [full(p) for p in ref_frames(True)], False: [full(p) for p in sorted(glob.glob("out/ref/deep/os_2fps/*.jpg"))[::3]]}
    K = ["sharpness", "detail", "brightness", "sat", "contrast"]; G = {}
    for p in sorted(glob.glob(d + "/[0-9]*.jpg")):
        n = int(os.path.basename(p)[:4]);
        if n < 2050: G.setdefault(st[max(k for k in range(63) if c[k] <= n)], []).append(full(p))
    med = lambda L, k: float(np.median([m[k] for m in L]))
    print(f"{'set':9s} {'n':>3s} " + " ".join(f"{k:>10s}" for k in K) + f" {'black%':>12s} {'shadow':>9s}")
    for s, L in G.items():
        r = R[s in DAY]; print(f"{s:9s} {len(L):3d} " + " ".join(f"{med(L, k) / med(r, k):9.2f}x" for k in K) + f" {med(L, 'black%'):5.1f} vs {med(r, 'black%'):4.1f} {med(L, 'shadow'):4.0f}/{med(r, 'shadow'):3.0f}")
if __name__ == "__main__": main()
