"""Grade frames that were recorded RAW (REC_POLISH=0), with the recorder's own look pass, on several processor cores.
Streetlight 2026-12-24: a scene was being recorded twice (raw for video_check, graded for look_check), and the graded
recording runs at 6.5 s a frame with REC_SOFT=1. The recorder saves raw frames at quality 98 4:4:4 and its graded frame
is polish(raw) with the set's grade, so grading the raw frames afterwards gives the same picture without a second pass.

  python scripts/roblox/grade_frames.py <raw_dir> <out_dir> --set wick [--jobs 6]
  env, the same as for a graded recording: REC_SETGRADE=<json>  REC_SOFT=1  REC_GRAIN=0.003 ...
  --cuts <file> ("<shot> <first frame>" lines, as for video_check) with --sets s1=wick,s5=hall grades per shot.
  --only 64-147,252-290 grades just those frames (after re-recording only those shots); the rest of <out_dir> stays."""
import argparse, glob, os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def one(job):
    src, dst, setname = job
    import numpy as np                      # each worker imports the recorder once
    from PIL import Image
    import studio_rec as R
    R.setgrade("set=" + setname)
    np.random.seed(int(os.path.splitext(os.path.basename(src))[0]) if os.path.basename(src)[:4].isdigit() else 0)   # the grain differs frame to frame, the same on every run
    R.polish(Image.open(src).convert("RGB")).save(dst, quality=98, subsampling=0)
    return dst

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("raw"); ap.add_argument("out"); ap.add_argument("--set", default=None)
    ap.add_argument("--cuts"); ap.add_argument("--sets"); ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 4) - 2)); ap.add_argument("--only")
    a = ap.parse_args()
    assert os.environ.get("REC_SETGRADE"), "REC_SETGRADE is not set: the frames would get the default grade"
    fs = sorted(glob.glob(os.path.join(a.raw, "[0-9]*.jpg"))); assert fs, "no frames in " + a.raw
    os.makedirs(a.out, exist_ok=True)
    per = {}
    if a.cuts and a.sets:
        m = dict(x.split("=") for x in a.sets.split(","))
        starts = sorted((int(f), c) for c, f in (l.split() for l in open(a.cuts, encoding="utf-8-sig") if l.strip()))
        num = lambda f: int(os.path.splitext(os.path.basename(f))[0])   # by frame NUMBER, so scattered stills get their own shot's grade too
        per = {i: next(m.get(c, a.set) for f, c in reversed(starts) if f <= num(p)) for i, p in enumerate(fs)}
    jobs = [(f, os.path.join(a.out, os.path.basename(f)), per.get(i, a.set)) for i, f in enumerate(fs)]
    assert all(j[2] for j in jobs), "give --set (or --cuts with --sets) so every frame has a grade"
    if a.only:   # frame NUMBERS (the file names), so a folder with frames missing still grades the right ones
        keep = set()
        for r in a.only.split(","): lo, hi = (r.split("-") + [r])[:2]; keep.update(range(int(lo), int(hi) + 1))
        jobs = [j for j in jobs if int(os.path.splitext(os.path.basename(j[0]))[0]) in keep]
    with Pool(a.jobs) as p:
        for k, _ in enumerate(p.imap_unordered(one, jobs, chunksize=4)):
            if (k + 1) % 60 == 0: print(k + 1, "frames", flush=True)
    print("graded", len(jobs), "frames ->", a.out)
