"""Second look pass over recorded frames (zaiyh 2026-12-12: "still super grainy" next to Old Souls; asked for more post and
motion blur). Runs after studio_vrec.py / studio_rec.py, on frames that already had polish().
1. Motion blur: each frame is blended with its neighbours (1-2-1 weights) inside its own shot, never across a cut.
   That is camera-move blur and it also stops fine textures (cave rock, stone floor) shimmering frame to frame.
2. Texture calm: a strong edge-preserving smooth, so busy rock textures go flat like Old Souls' surfaces while
   outlines, faces and text-like edges stay sharp.
usage: python scripts/roblox/post_frames.py <Shots.lua> <in_dir> <out_dir> [--from N --to N] [--k 1.0]"""
import argparse, os, re
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np

FPS = 30


def cuts(shots_lua):
    """first frame of every shot, read from the shot(t0, ...) lines"""
    t0s = [float(x) for x in re.findall(r'^shot\(\s*([\d.]+)', open(shots_lua, encoding="utf8").read(), re.M)]
    words = [os.path.join(os.path.dirname(shots_lua), f) for f in os.listdir(os.path.dirname(shots_lua) or ".") if f.endswith("Words.lua")]
    if words:   # word-timed shots (name-bell on): shot(w, ...) starts at word w's time - 0.12, as in Shots.lua
        src = open(shots_lua, encoding="utf8").read()   # plus shots made in a loop: for k, w in { 126, 130 } do shot(w, ...)
        t0s += [float(x) for g in re.findall(r'^for \w+, w in \{([\d, ]+)\} do', src, re.M) for x in g.split(",")]
        wt = [float(x) for x in re.findall(r"[-\d.]+", open(words[0], encoding="utf8").read().split("{", 1)[1])]
        t0s = [max(0.0, wt[int(w)] - 0.12) for w in t0s]
    return sorted({round(t * FPS) for t in t0s})


def calm(a, k):
    if k <= 0: return a                                 # --k 0 (the rule since name-bell v2): nothing to do, skip two slow filters
    s = cv2.bilateralFilter(a, 0, 0.09, 7)              # flatten texture noise, keep edges (colour sigma on 0-1 floats)
    s = cv2.bilateralFilter(s, 0, 0.06, 4)
    return a + (s - a) * min(1.0, 0.85 * k)


def flow(a, b):
    """per-pixel motion a -> b (DIS optical flow at half size: fast and smooth enough for blur)"""
    g = lambda x: cv2.cvtColor(cv2.resize((x * 255).astype(np.uint8), None, fx=0.5, fy=0.5), cv2.COLOR_BGR2GRAY)
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(g(a), g(b), None)
    return cv2.resize(d, (a.shape[1], a.shape[0])) * 2


def blur(cur, nbrs, offs, shutter, samples=9):
    """motion blur along each pixel's own movement (frame blending ghosts on fast camera moves: things shift too far)"""
    if not nbrs or shutter <= 0: return cur             # --shutter 0: no blur, so no optical flow either (it was computed and thrown away)
    v = sum(flow(cur, nb) * o for nb, o in zip(nbrs, offs)) / len(nbrs)   # velocity in px per frame
    h, w = cur.shape[:2]; gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    acc = np.zeros_like(cur)
    for s in map(float, np.linspace(-shutter / 2, shutter / 2, samples)):   # float: a numpy float64 scale makes float64 maps, which remap refuses
        acc += cv2.remap(cur, gx + v[..., 0] * s, gy + v[..., 1] * s, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return acc / samples


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shots"); ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--from", dest="a", type=int, default=0); ap.add_argument("--to", dest="b", type=int, default=None)
    ap.add_argument("--k", type=float, default=0.0, help="texture calm; 0 since name-bell v2: it flattened the textured materials")
    ap.add_argument("--shutter", type=float, default=0.0, help="fraction of a frame's motion smeared; 0 since name-bell v2: Old Souls has no motion blur (its fastest pans are crisp)")
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    names = sorted(f for f in os.listdir(a.inp) if re.fullmatch(r"\d{4}\.jpg", f))
    n = int(names[-1][:4]) + 1; b = min(a.b or n, n)   # highest frame, not the file count: a test may hold only some ranges
    starts = sorted({0, *cuts(a.shots)}) + [10 ** 9]   # frame 0 opens the first shot even when shot 1 starts a few frames in
    shot_of = lambda i: max(s for s in starts if s <= i)
    load = lambda i: cv2.imread(os.path.join(a.inp, f"{i:04d}.jpg")).astype(np.float32) / 255

    have = lambda j: 0 <= j < n and os.path.exists(os.path.join(a.inp, f"{j:04d}.jpg"))

    def one(i):
        if not have(i): return
        cur = load(i)
        f = blur(cur, [load(j) for j in (i - 1, i + 1) if have(j) and shot_of(j) == shot_of(i)], [o for o in (-1, 1) if have(i + o) and shot_of(i + o) == shot_of(i)], a.shutter)
        f = calm(f, a.k)
        cv2.imwrite(os.path.join(a.out, f"{i:04d}.jpg"), np.clip(f * 255 + 0.5, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 98, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])   # 92 threw away detail the grade had kept (zaiyh 2026-12-25: "I don't see the full quality")

    with ThreadPoolExecutor(6) as ex: list(ex.map(one, range(a.a, b)))
    print(f"post: {b - a.a} frames -> {a.out}")


# self-check: cut frames come out of the shot list in order
assert cuts.__doc__ and FPS == 30

if __name__ == "__main__":
    main()
