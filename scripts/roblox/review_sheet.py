"""Pictures a reviewer needs to judge what our numbers cannot (2026-12-26). Two kinds of page:
  *_motion_N.jpg  one row per shot: 8 frames, 3 apart, so a bad walk, a slide, a snap or a dead shot shows (a single still never does)
  *_detail_N.jpg  per shot two crops at 100% (upper = heads and hair, lower = clothes, props, floor), so grain, bald hair, plain
                  props and blocky faces show (on a small sheet they vanish: Memory Shop V1's grain, the cast sheet's hair)
usage: review_sheet.py <clip.mp4 | frames folder> <cuts.txt or comma list of first frames> <out prefix> [--shots 5-12]
A stills folder gives detail pages only. Read EVERY page at full size; report a shot you could not judge as unverified."""
import os, sys
import cv2, numpy as np


def frames(src):
    if os.path.isdir(src):
        ids = sorted(int(f[:-4]) for f in os.listdir(src) if f[:-4].isdigit() and f.endswith(".jpg"))
        return ids, lambda n: cv2.imread(os.path.join(src, f"{n:04d}.jpg"))
    c = cv2.VideoCapture(src); F = []
    while True:
        ok, f = c.read()
        if not ok: return list(range(len(F))), lambda n: F[n]
        F.append(f)


def cuts_of(a):
    if os.path.exists(a): return [(l.split()[0], int(l.split()[1])) for l in open(a) if l.strip()]
    return [(f"s{i + 1}", int(x)) for i, x in enumerate(a.split(","))]


def label(im, t):
    cv2.rectangle(im, (0, 0), (9 * len(t) + 8, 18), (0, 0, 0), -1); cv2.putText(im, t, (4, 13), cv2.FONT_HERSHEY_SIMPLEX, .45, (0, 255, 255), 1); return im


def pages(cells, cols, per, name):
    for i in range(0, len(cells), per):
        c = cells[i:i + per]; c += [np.zeros_like(c[0])] * (-len(c) % cols)
        p = f"{name}_{i // per + 1}.jpg"; cv2.imwrite(p, np.vstack([np.hstack(c[k:k + cols]) for k in range(0, len(c), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 90]); print(p)


def main():
    src, cu, out = sys.argv[1:4]; ids, get = frames(src); cuts = cuts_of(cu); have = set(ids)
    lo, hi = (map(int, sys.argv[sys.argv.index("--shots") + 1].split("-")) if "--shots" in sys.argv else (1, len(cuts)))
    motion, detail = [], []; os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    for i, (nm, a) in enumerate(cuts[lo - 1:hi], lo):
        b = cuts[i][1] if i < len(cuts) else ids[-1] + 1; own = [n for n in range(a, b) if n in have]
        if not own: print(nm, "NO FRAMES: unverified"); continue
        m = own[len(own) // 2]; im = get(m); h, w = im.shape[:2]; x0 = (w - 720) // 2
        for y in (int(h * .16), int(h * .52)): detail.append(label(im[y:y + 640, x0:x0 + 720].copy(), f"{nm} f{m} 100%"))
        if len(own) == b - a and len(own) >= 8:
            st = max(1, min(3, (len(own) - 1) // 7)); s = max(0, len(own) // 2 - st * 4)
            motion.append(np.hstack([label(cv2.resize(get(own[min(s + k * st, len(own) - 1)]), (225, 400), interpolation=cv2.INTER_AREA), f"{nm} f{own[min(s + k * st, len(own) - 1)]}") for k in range(8)]))
    if motion: pages(motion, 1, 4, out + "_motion")
    else: print("no motion pages: these are stills, movement is UNVERIFIED")
    pages(detail, 4, 8, out + "_detail")


if __name__ == "__main__": main()
