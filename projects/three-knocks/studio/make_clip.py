"""Recorded frames -> the folder Remotion reads, graded a little.   make_clip.py [--every N --out DIR] <rec folder> [<re-recorded folder>[:<first frame>] ...]
Later folders replace frames of the first. A folder whose files start at 0000 needs :<first frame>; record_all.py's folders carry the film's own numbers.
Softening: Gaussian .7 px on s1-s10 (approved like that; raw measured 1.38x as sharp as Old Souls), SOFT px on the rest (the whole film with .7 was 0.81x, 2027-01-01).
Dark shots: a shot from s11 on whose mean brightness m is under 90 is lifted to min(1.5 m, .5 m + 46), blacks stay black (whole film was 0.78x Old Souls). s25: the photo flash is held under burnt white.
s20: two lightning flashes that fade, no flicker after them (it had four changes of light in one second: a risk for light-sensitive viewers). --only A-B writes just those frames."""
import sys, re, cv2, argparse, numpy as np; from pathlib import Path; from concurrent.futures import ThreadPoolExecutor
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(Path(__file__).resolve().parent)); from scenes import LEN; cv2.setNumThreads(1)
ap = argparse.ArgumentParser(); ap.add_argument("recs", nargs="+"); ap.add_argument("--every", type=int, default=1); ap.add_argument("--out", default=str(R / "public/blender/three-knocks")); ap.add_argument("--soft", type=float, default=.4); ap.add_argument("--only"); a = ap.parse_args()
O = Path(a.out); O.mkdir(parents=True, exist_ok=True); src = {}
for r in a.recs:
    d, _, at = r.rpartition(":") if re.search(r":\d+$", r) else (r, "", ""); fs = sorted(p for p in Path(d).glob("*.jpg") if re.fullmatch(r"\d{4}\.jpg", p.name)); lo = int(at) - int(fs[0].stem) if at else 0
    src.update({int(p.stem) + lo: p for p in fs})
assert sorted(src) == list(range(len(src))), "frames missing"
if a.every == 1:
    for p in O.glob("*.jpg"):
        if re.fullmatch(r"\d{4}\.jpg", p.name) and int(p.stem) >= len(src): p.unlink()      # only its own numbered frames, left from a longer cut
SHOT, n = [], 0
for k, v in LEN.items(): SHOT += [(k, n, v)] * v; n += v
small = lambda i: cv2.resize(cv2.imread(str(src[i])), (270, 480), interpolation=cv2.INTER_AREA)
def lift(y, g): return 255 * (y / 255) ** g
def gamma(job):
    k, n, v = job; S = np.stack([cv2.cvtColor(small(n + int(v * q)), cv2.COLOR_BGR2GRAY) for q in (.15, .5, .85)]).astype(np.float32); m = S.mean()
    if int(re.match(r"s(\d+)", k)[1]) < 11 or m >= 90: return k, 1.0, m, m
    want = min(1.5 * m, .5 * m + 46); g = next((x for x in np.arange(1, .55, -.01) if lift(S, x).mean() >= want), .55); return k, float(g), m, lift(S, g).mean()
with ThreadPoolExecutor(6) as e: G = {r[0]: r for r in e.map(gamma, [j for j in dict.fromkeys(SHOT) if j[1] + j[2] <= len(src)])}
print("lifted:", " ".join(f"{k} {m:.0f}>{w:.0f}" for k, g, m, w in G.values() if g < 1))
BOLT, n20 = {}, next((n for k, n, v in SHOT if k == "s20"), None)
if n20 is not None:
    M = [small(n20 + j).mean() for j in range(33)]
    for p, q in ((1, 15), (15, 33)):                      # flash frame, end: at most 48 brighter than the frame before, then fading
        for j in range(p, q): BOLT[n20 + j] = min(M[j], M[p - 1] + 48 * np.exp(-(j - p) / 4) + 2 * max(0, j - p - 7))
def one(i):
    k = SHOT[i][0]; im = cv2.imread(str(src[i])); g = G[k][1]
    if i in BOLT and im.mean() > BOLT[i] + 1:             # darker by a curve, so the bolt itself stays white
        t = cv2.resize(im, (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32); h = next((x for x in np.arange(1, 4, .02) if lift(t, x).mean() <= BOLT[i]), 4); im = lift(im.astype(np.float32), h).astype(np.uint8)
    if g < 1:                                             # half per channel, half on brightness alone: keeps the colour without clipping the orange
        f = im.astype(np.float32); y = np.maximum(f @ np.float32([.114, .587, .299]), 1)[..., None]; im = np.clip(.5 * lift(f, g) + .5 * f * np.minimum(lift(y, g) / y, 2.5), 0, 255).astype(np.uint8)
    if k == "s25": x = np.arange(256, dtype=np.float32); im = cv2.LUT(im, np.where(x > 190, 190 + (x - 190) * 40 / 65, x).astype(np.uint8)) if 975 <= i <= 984 else im
    cv2.imwrite(str(O / f"{i:04d}.jpg"), cv2.GaussianBlur(im, (0, 0), .7 if i < 386 else a.soft), [cv2.IMWRITE_JPEG_QUALITY, 98, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
W = sorted(src)[::a.every]
if a.only: lo, hi = map(int, a.only.split("-")); W = range(lo, hi + 1)
with ThreadPoolExecutor(6) as e: list(e.map(one, W))
print(len(W), "frames ->", O)
