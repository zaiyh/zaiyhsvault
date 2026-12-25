"""Search the recorder's look settings offline against every tune_check target at once (2026-12-13).
  python scripts/roblox/tune_search.py <raw_frames_dir> [--n 160] [--day]
raw frames = studio_rec with REC_POLISH=0. Each try runs studio_rec's own polish() + grade_os() on half-size copies,
scores how far every measure sits outside its target, and prints the best settings as env lines plus their table.
gain/cool are a pre-polish exposure and white balance: put them back into Studio (exposure, light colours) once found."""
import argparse, glob, os, sys
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_rec as R
from look_deep import stills, table, nocap
from look_metrics import metrics
from tune_check import T, REF

ap = argparse.ArgumentParser(); ap.add_argument("raw"); ap.add_argument("--n", type=int, default=160)
ap.add_argument("--start", default="", help="refine around these settings: the BEST line of an earlier run")
ap.add_argument("--day", action="store_true", help="daytime targets (tune_check --day)")
ap.add_argument("--half", action="store_true", help="half-size frames: 4x faster but lights/sharpness do not hold at full size (2026-12-13)"); a = ap.parse_args()
SZ = (540, 960) if a.half else (1080, 1920)
raws = [cv2.resize(np.asarray(Image.open(f).convert("RGB"), np.float32) / 255, SZ, interpolation=cv2.INTER_AREA)
        for f in sorted(glob.glob(os.path.join(a.raw, "*.jpg")))]
from look_metrics import prep
def prep_arr(o): return cv2.resize(o, (360, 640), interpolation=cv2.INTER_AREA)   # exactly what tune_check measures (look_metrics.prep)
ref = [metrics(prep(p)) for p in REF[::2]]
refm = {k: np.median([x[k] for x in ref]) for k in ("sharpness", "detail")}
SPACE = {"gain": (0.6, 1.2), "cool": (0.0, 0.12), "LIFT": (0.0, 0.5), "BP": (0.0, 0.08), "GAMMA": (0.0, 0.5),
         "GBP": (0.0, 0.1), "GMID": (0.95, 1.25), "GWARM": (0.0, 0.06), "GSAT": (-0.1, 0.25), "GSOFT": (0.0, 1.0)}

def run(p):
    for k in ("LIFT", "BP", "GAMMA", "GBP", "GMID", "GWARM", "GSAT", "GSOFT"): setattr(R, k, p[k])
    R.SOFT = os.environ.get("REC_SOFT", "0") == "1"; R.GAIN, R.COOL = 1.0, 0.0; outs = []   # the search applies gain/cool itself; REC_SOFT=1 searches with the texture soften on (Streetlight 2026-12-24: brick and cobbles read 1.7x his detail without it)
    for x in raws:
        y = x * p["gain"] * np.array([1 - p["cool"], 1, 1 + p["cool"]], np.float32)
        outs.append(cv2.cvtColor(np.asarray(R.polish(Image.fromarray((np.clip(y, 0, 1) * 255).astype(np.uint8)))), cv2.COLOR_RGB2BGR))
    t = table([stills(cv2.resize(o, (540, 960), interpolation=cv2.INTER_AREA)) for o in outs]); m = [metrics(prep_arr(o)) for o in outs]
    for k in refm: t[k] = np.median([x[k] for x in m]) / refm[k]
    return t

def score(t):
    s = 0.0
    for k, (lo, hi) in {**T, "sharpness": (0.85, 1.15), "detail": (0.85, 1.15)}.items():
        span = hi - lo; v = t[k]; s += (max(0, lo - v) + max(0, v - hi)) / span
    return s

rng = np.random.default_rng(7); best = None
if a.start:
    p0 = {k: float(v) for k, v in (x.split("=") for x in a.start.split())}; t0 = run(p0); best = (score(t0), p0, t0); print(f"start: score {best[0]:.2f}", flush=True)
for i in range(a.n):
    if best is None or (not a.start and i < a.n // 2): p = {k: rng.uniform(*r) for k, r in SPACE.items()}
    else:   # refine: nudge 1-3 settings at a time, smaller steps when started from a known good point
        sig = 0.05 if a.start else 0.12; p = dict(best[1])
        for k in rng.choice(list(SPACE), rng.integers(1, 4), replace=False): r = SPACE[k]; p[k] = float(np.clip(p[k] + rng.normal(0, sig) * (r[1] - r[0]), *r))   # refine around the best
    t = run(p); sc = score(t)
    if best is None or sc < best[0]: best = (sc, p, t); print(f"try {i}: score {sc:.2f}", flush=True)
sc, p, t = best
print("BEST score", round(sc, 2)); print(" ".join(f"{k}={v:.3f}" for k, v in p.items()))
for k, (lo, hi) in {**T, "sharpness": (0.85, 1.15), "detail": (0.85, 1.15)}.items():
    print(f"{k:40s} {t[k]:8.3f}  target {lo}-{hi}  {'PASS' if lo <= t[k] <= hi else 'FAIL'}")
