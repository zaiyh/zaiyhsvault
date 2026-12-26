"""Grade search on several cores, scoring tune_check's 14 targets AND look_check's brightness and black share at once.
Streetlight 2026-12-24: tune_search runs on one core (about 27 s a try at full size) and does not see look_check, so a
grade it liked failed look_check by 7 points of black. This one grades the six raw stills in parallel (about 8 s a try)
with the recorder's own polish(), measures them the way both checks do, and aims a little INSIDE every target.

  REC_SOFT=1 python scripts/roblox/tune_fast.py <raw_stills_dir> --start "GAIN=.. COOL=.. LIFT=.. ..." [--n 60] [--jobs 6]
  --start takes setgrade.json's keys (GAIN COOL LIFT BP GAMMA GBP GMID GWARM GSAT GSOFT SHARP GRAIN); GRAIN is kept as given.
  --look <dir of raw frames from the scene itself, one or two a shot>: look_check's four numbers on THOSE frames join the
  score, so the grade that passes on the six stills also passes on the clip (the clip's shots are closer and darker).
Prints BEST as a setgrade.json entry. The gate is still the recorded graded stills: tune_check.py + look_check.py."""
import argparse, glob, json, os, sys
import numpy as np, cv2
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
KEYS = ("GAIN", "COOL", "LIFT", "BP", "GAMMA", "GBP", "GMID", "GWARM", "GSAT", "GSOFT", "SHARP", "GRAIN", "NEUT")   # NEUT is kept as given, like GRAIN
SPACE = {"GAIN": (0.6, 1.2), "COOL": (0.0, 0.12), "LIFT": (0.0, 0.6), "BP": (0.0, 0.08), "GAMMA": (0.0, 0.5), "GBP": (0.0, 0.1),
         "GMID": (0.85, 1.25), "GWARM": (0.0, 0.1), "GSAT": (-0.15, 0.25), "GSOFT": (0.0, 1.0), "SHARP": (0.0, 0.4)}
W = {}

def init(raw, look):
    import studio_rec as R; from look_deep import stills; from look_metrics import metrics; from PIL import Image
    rd = lambda d: [np.asarray(Image.open(f).convert("RGB")) for f in sorted(glob.glob(os.path.join(d, "[0-9]*.jpg")))] if d else []
    W.update(R=R, stills=stills, metrics=metrics, Image=Image, raw=rd(raw) + rd(look), n=len(rd(raw)))

def one(job):
    i, p = job; R = W["R"]
    for k in KEYS: setattr(R, k, p[k])
    np.random.seed(i)
    import io; buf = io.BytesIO(); R.polish(W["Image"].fromarray(W["raw"][i])).save(buf, "JPEG", quality=98, subsampling=0)   # the checks read the recorder's JPEG: its grain in flat areas is ~0.25 higher than the picture in memory
    o = cv2.imdecode(np.frombuffer(buf.getvalue(), np.uint8), cv2.IMREAD_COLOR)
    return (W["stills"](cv2.resize(o, (540, 960), interpolation=cv2.INTER_AREA)) if i < W["n"] else None,   # the clip's frames: look_check's numbers only
            W["metrics"](cv2.resize(o, (360, 640), interpolation=cv2.INTER_AREA)), 100 * float((o.min(2) >= 235).mean()))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("raw"); ap.add_argument("--start", required=True); ap.add_argument("--n", type=int, default=60)
    ap.add_argument("--jobs", type=int, default=6); ap.add_argument("--margin", type=float, default=0.06, help="aim this share of each target's width inside it")
    ap.add_argument("--seed", type=int, default=7); ap.add_argument("--look", default=""); ap.add_argument("--day", action="store_true", help="tune_check --day targets (tune_check reads the flag itself)"); a = ap.parse_args()
    from look_deep import table; from look_metrics import prep, metrics, ref_frames; from tune_check import T, REF
    n = len(glob.glob(os.path.join(a.raw, "[0-9]*.jpg"))); assert n, "no raw stills in " + a.raw
    nl = len(glob.glob(os.path.join(a.look, "[0-9]*.jpg"))) if a.look else 0
    med = lambda L, k: float(np.median([m[k] for m in L]))
    RT = [metrics(prep(p)) for p in REF]                                                    # tune_check's sharpness / detail reference
    RL = [metrics(prep(p)) for p in (ref_frames(a.day) or sorted(glob.glob("out/ref/deep/os_2fps/*.jpg")))]   # look_check's reference
    BANDS = {**T, "sharpness": (0.85, 1.15), "detail": (0.85, 1.15), "look sharpness": (0.85, 1.15), "look detail": (0.85, 1.62),
             "look brightness": (0.85, 1.15), "look black pts": (-3.0, 3.0), "blown white median %": (-1.0, 1.0)}
    if nl: BANDS.update({"clip sharpness": (0.85, 1.15), "clip detail": (0.85, 1.62), "clip brightness": (0.85, 1.15), "clip black pts": (-3.0, 3.0)})
    p = {k: float(v) for k, v in (x.split("=") for x in a.start.split())}; p.setdefault("SHARP", 0.2); p.setdefault("NEUT", 0.3); p.setdefault("GRAIN", float(os.environ.get("REC_GRAIN", "0")))
    with Pool(a.jobs, initializer=init, initargs=(a.raw, a.look)) as pool:
        def run(p):
            every = pool.map(one, [(i, p) for i in range(n + nl)]); out, C = every[:n], [o[1] for o in every[n:]]
            t = table([o[0] for o in out]); F = [o[1] for o in out]
            if nl:
                for k in ("sharpness", "detail", "brightness"): t["clip " + k] = med(C, k) / med(RL, k)
                t["clip black pts"] = med(C, "black%") - med(RL, "black%")
            for k in ("sharpness", "detail"): t[k] = med(F, k) / med(RT, k); t["look " + k] = med(F, k) / med(RL, k)
            t["look brightness"] = med(F, "brightness") / med(RL, "brightness"); t["look black pts"] = med(F, "black%") - med(RL, "black%")
            t["blown white median %"] = float(np.median([o[2] for o in out])); return t
        def score(t, m=a.margin):
            s = 0.0
            for k, (lo, hi) in BANDS.items():
                span = hi - lo; s += (max(0, lo + m * span - t[k]) + max(0, t[k] - (hi - m * span))) / span
            return s
        fails = lambda t: [k for k, (lo, hi) in BANDS.items() if not lo <= t[k] <= hi]
        rng = np.random.default_rng(a.seed); t = run(p); best = (score(t), p, t); print(f"start: score {best[0]:.3f}  misses {len(fails(t))}", flush=True)
        for i in range(a.n):
            if best[0] == 0: break
            q = dict(best[1])
            for k in rng.choice(list(SPACE), rng.integers(1, 4), replace=False): r = SPACE[k]; q[k] = float(np.clip(q[k] + rng.normal(0, 0.04) * (r[1] - r[0]), *r))
            t = run(q); sc = score(t)
            if sc < best[0]: best = (sc, q, t); print(f"try {i}: score {sc:.3f}  misses {len(fails(t))}", flush=True)
    sc, p, t = best
    print("BEST score", round(sc, 3)); print(json.dumps({k: round(p[k], 4) for k in KEYS})); print(" ".join(f"{k}={p[k]:.4f}" for k in KEYS))
    for k, (lo, hi) in BANDS.items(): print(f"{k:40s} {t[k]:8.3f}  target {lo}-{hi}  {'PASS' if lo <= t[k] <= hi else 'FAIL'}")
    print("MISSES:", len(fails(t)))
