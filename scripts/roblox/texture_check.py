"""Is the picture grainy? Texture strength at three sizes and crawl (what still changes between neighbour frames once the
motion is lined up), each shot beside the Old Souls clip it copies. Made after zaiyh's "super grainy effect" on Memory
Shop V1 (2026-12-26): look_check passed it because the grade had blurred the finest texture away.
usage: texture_check.py <clip.mp4> <first frames, comma list> <Old Souls clip numbers, comma list>
Coarse texture over 1.5x his is flagged: look at that shot full size (a busy set can be over and still be clean)."""
import cv2, glob, os, sys
import numpy as np


def rd(p):
    c = cv2.VideoCapture(p); o = []
    while True:
        ok, f = c.read()
        if not ok: return o
        o.append(cv2.cvtColor(cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY))


def stats(fr, ids):
    B, C = [], []; h, w = fr[0].shape; gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    for i in ids:
        x = fr[i].astype(np.float32); g = [x] + [cv2.GaussianBlur(x, (0, 0), s) for s in (1, 2, 4)]
        B.append([np.median(cv2.blur(np.abs(g[k] - g[k + 1]), (15, 15))) for k in range(3)])
        fl = cv2.calcOpticalFlowFarneback(fr[i], fr[i + 1], None, .5, 4, 21, 4, 7, 1.5, 0)
        d = cv2.remap(fr[i + 1], gx + fl[..., 0], gy + fl[..., 1], cv2.INTER_CUBIC).astype(np.float32) - x
        C.append(np.median(cv2.blur(np.abs(d - cv2.GaussianBlur(d, (0, 0), 4)), (15, 15))))
    return [*np.mean(B, 0), float(np.mean(C))]


if __name__ == "__main__":
    v = rd(sys.argv[1]); cuts = [int(x) for x in sys.argv[2].split(",")] + [len(v)]
    refs = {os.path.basename(f)[:3]: f for f in glob.glob("out/ref/os_clips/*")}
    print("shot   ours fine/mid/coarse/crawl     Old Souls                    coarse")
    for k, r in enumerate(sys.argv[3].split(",")):
        a, b = cuts[k], cuts[k + 1]; o = rd(refs[r])
        x = stats(v, range(a + 4, b - 3, 4)); y = stats(o, range(2, len(o) - 2, max(1, len(o) // 6)))
        f = lambda q: " ".join(f"{n:5.2f}" for n in q)
        print(f"s{k + 1}     {f(x)}        {f(y)}     {x[2] / y[2]:.2f}x{'  LOOK' if x[2] / y[2] > 1.5 else ''}")
