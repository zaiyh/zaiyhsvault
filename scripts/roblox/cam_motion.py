"""How much the CAMERA moves in every shot (not the people): zoom %, turn, sideways and up/down travel in % of the frame.
Usage: cam_motion.py <frames folder> --cuts <cuts.txt> [--fps 30]
Same method as the in-page reader used on Gneef's Shorts (lab/reports/gneef-camera.md): small blocks tracked between frames 0.2 s apart,
one zoom+turn+slide fitted to the blocks that agree, so a walking person does not count as camera."""
import argparse, glob, os, re, sys
import numpy as np
from PIL import Image
W, H, R = 90, 160, 8
def load(p):
    a = np.asarray(Image.open(p).convert('RGB').resize((W, H), Image.BILINEAR), np.float32)
    return (a[..., 0] * 3 + a[..., 1] * 6 + a[..., 2]) / 10
def fit(P):
    c = P.mean(0); X, Y, U, V = (P - c).T; q = (X * X + Y * Y).sum() + 1e-9
    s, o = (X * U + Y * V).sum() / q, (X * V - Y * U).sum() / q
    return s, o, c[2] - s * c[0] + o * c[1], c[3] - o * c[0] - s * c[1]
def err(r, P): return np.hypot(P[:, 2] - (r[0] * P[:, 0] - r[1] * P[:, 1] + r[2]), P[:, 3] - (r[1] * P[:, 0] + r[0] * P[:, 1] + r[3]))
def est(A, B, rng=np.random.default_rng(1)):
    P = []
    for y in range(14, H - 14, 8):
        for x in range(13, W - 13, 7):
            a = A[y - 4:y + 5:2, x - 4:x + 5:2]
            if a.max() - a.min() < 24: continue
            M = np.array([[np.abs(a - B[y + dy - 4:y + dy + 5:2, x + dx - 4:x + dx + 5:2]).sum() for dx in range(-R, R + 1)] for dy in range(-R, R + 1)])
            j, i = np.unravel_index(M.argmin(), M.shape); b = M[j, i]
            if b > 25 * 13 or i in (0, 2 * R) or j in (0, 2 * R): continue
            sub = lambda l, r: (l - r) / (2 * (l + r - 2 * b)) if l + r - 2 * b > 0 else 0
            P.append((x - W / 2, y - H / 2, i - R + sub(M[j, i - 1], M[j, i + 1]), j - R + sub(M[j - 1, i], M[j + 1, i])))
    if len(P) < 10: return None
    P = np.array(P); best, n = None, 0
    for _ in range(60):
        r = fit(P[rng.integers(0, len(P), 3)])
        if abs(r[0]) < .4 and (k := (err(r, P) < 1).sum()) > n: best, n = r, k
    if n < 8: return None
    I = P[err(best, P) < 1.1]; return (*fit(I), len(I) / len(P))
def shots_of(video, fps=15):
    """frames of a finished video at 15 fps and its cuts, found the way the in-page reader finds them"""
    import subprocess
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vf', f'fps={fps},scale={W}:{H}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32); F = (f[..., 0] * 3 + f[..., 1] * 6 + f[..., 2]) / 10
    D = np.r_[0, np.abs(F[1:] - F[:-1]).mean((1, 2))]; C = [0]
    for i in range(1, len(F) - 1):
        nb = np.r_[D[max(0, i - 4):i], D[i + 1:i + 5]]
        if D[i] > 15 and D[i] > 2.3 * np.median(nb) and D[i] >= D[i - 1] and D[i] >= D[i + 1] and i - C[-1] > 3: C.append(i)
    return F, C, fps
def one(job):
    name, F, fps, step = job; idx = list(range(0, len(F), step)); idx += [len(F) - 1] if idx[-1] != len(F) - 1 else []
    z = o = x = y = tr = ok = 0; rng = np.random.default_rng(1)
    for i, j in zip(idx, idx[1:]):
        r = est(F[i], F[j], rng)
        if r and r[4] > .3: ok += 1; lz = np.log(1 + r[0]); z += lz; o += r[1]; x += r[2] / W; y += r[3] / H; tr += np.hypot(r[2] / W, r[3] / H * 1.78) + abs(lz) / 2
    d = len(F) / fps; n = max(1, len(idx) - 1); return name, d, 100 * (np.exp(z) - 1), np.degrees(o), 100 * x, 100 * y, 100 * tr / d, ok / n
def main():
    from multiprocessing import Pool
    ap = argparse.ArgumentParser(); ap.add_argument('src', help='frames folder or a finished video'); ap.add_argument('--cuts'); ap.add_argument('--fps', type=float, default=30); ap.add_argument('--json'); a = ap.parse_args()
    if os.path.isfile(a.src):
        F, C, fps = shots_of(a.src); C = [(str(i + 1), c) for i, c in enumerate(C)]
    else:
        fs = sorted(glob.glob(os.path.join(a.src, '[0-9]*.jpg'))); fps = a.fps; F = np.stack([load(f) for f in fs])
        C = [(l.split()[0], int(l.split()[-1])) for l in open(a.cuts) if l.strip()]
    jobs = [(n, F[s:e], fps, round(fps * .2)) for (n, s), e in zip(C, [c for _, c in C[1:]] + [len(F)]) if e - s > 3]
    with Pool(min(6, os.cpu_count() - 2)) as p: R = p.map(one, jobs, chunksize=1)
    st = {n: s / fps for n, s in C}; print('shot  at      sec   zoom%  turn  side%   up%  travel%/s  seen')
    for r in R: print(f'{r[0]:4} {st[r[0]]:6.1f} {r[1]:6.2f} {r[2]:7.1f} {r[3]:5.1f} {r[4]:6.1f} {r[5]:5.1f} {r[6]:8.1f}   {r[7]:.2f}')
    g = [r for r in R if r[7] >= .6]; pc = lambda f: round(100 * sum(map(f, g)) / max(1, len(g)))
    print(f'{len(R)} shots, {len(g)} readable: still {pc(lambda r: r[6] < 2)}%, plain zoom {pc(lambda r: abs(r[2]) > 5 and abs(r[4]) <= 3 and abs(r[5]) <= 3)}%, slides sideways {pc(lambda r: abs(r[4]) > 3)}%, rises or drops {pc(lambda r: abs(r[5]) > 3)}%, median travel {np.median([r[6] for r in g]):.1f}%/s')
    if a.json:
        import json; json.dump([[st[r[0]], *map(float, r[1:])] for r in R], open(a.json, 'w'))
if __name__ == '__main__': sys.exit(main())
