"""Compare the Old Souls creator's videos with each other on every look_deep measure, to split his real style from
what a low-quality copy does to the picture (2026-12-13).

  python scripts/roblox/ref_compare.py            -> table + out/logs/ref_compare.csv

Each reference folder is out/ref/deep* with os_2fps/ (540x960 stills) and os_30/ (270x480 at 30 fps), made by
extract_refs (see lab/old-souls-deep-look.md). STYLE = median of the 1080p copies; a measure is a compression artefact
when the 360p copies sit outside 0.8-1.25x of it."""
import glob, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from look_deep import stills, motion, table, load

REFS = {"oldsouls360": "out/ref/deep", "stitched360": "out/ref/deep_stitched",
        "ghost1080": "out/ref/deep_ghost", "hexed1080": "out/ref/deep_hexed", "skins1080": "out/ref/deep_skins"}
HI = ["ghost1080", "hexed1080", "skins1080"]; LO = ["oldsouls360", "stitched360"]

T = {}
for n, d in REFS.items():
    S = sorted(glob.glob(os.path.join(d, "os_2fps", "*.jpg"))); M = sorted(glob.glob(os.path.join(d, "os_30", "*.jpg")))
    if not S: print("missing", n, file=sys.stderr); continue
    t = table([stills(load(f)) for f in S]); t.update(table(motion(M, 10))); T[n] = t
    print(n, len(S), "stills", len(M), "motion frames", file=sys.stderr, flush=True)
keys = list(next(iter(T.values())).keys())
hi = [n for n in HI if n in T]; lo = [n for n in LO if n in T]
with open("out/logs/ref_compare.csv", "w", encoding="utf-8") as f:
    f.write("measure," + ",".join(T) + ",style_1080,spread_1080,verdict\n")
    print(f"{'measure':44s}" + "".join(f"{n:>12s}" for n in T) + f"{'STYLE':>9s} {'spread':>7s}  verdict")
    for k in keys:
        v = {n: T[n][k] for n in T}; h = [v[n] for n in hi]; st = float(np.median(h))
        spread = (max(h) - min(h)) / abs(st) if st else np.nan
        lo_off = [n for n in lo if st and not (0.8 <= v[n] / st <= 1.25)]
        verdict = ("COMPRESSION" if lo_off and len(lo_off) == len(lo) else "") + ("" if spread <= 0.5 else " varies-by-video")
        verdict = verdict.strip() or "style"
        f.write(k + "," + ",".join(f"{v[n]:.4f}" for n in T) + f",{st:.4f},{spread:.2f},{verdict}\n")
        print(f"{k:44s}" + "".join(f"{v[n]:12.3f}" for n in T) + f"{st:9.3f} {spread:7.2f}  {verdict}")
