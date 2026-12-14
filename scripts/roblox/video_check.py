"""Motion gate: checks a recorded frame sequence as a VIDEO against Old Souls (The Well v1 passed every still check and
was rejected as laggy, glitchy and static: 10% frozen frames, 41 pops, 3x less motion, 2.4x longer shots, 3:48 long).
usage: python scripts/roblox/video_check.py <frames_dir> --cuts <starts.txt>   (starts.txt: "CODE frame" per line, e.g. from
       the driver: for every frame, print the shot code where it changes)
       python scripts/roblox/video_check.py --ref   (measure Old Souls itself, reference videos/old-souls.mp4)
Bands (Old Souls, measured 2026-12-13 on 60 s of it): frozen frames <= 2%; no pops (a whole-frame jump inside a shot);
median motion inside shots >= 70% of Old Souls; median shot <= 1.3 s; running time <= 180 s; no frame over 8% blown white.
Prints PASS/FAIL per line and the worst shots; exit 1 on any FAIL."""
import argparse, glob, os, re, subprocess, sys
import checklog  # the check ticks its own box in projects/<video>/checks.json
import numpy as np
from PIL import Image

OS_MOTION = 5.53   # median frame-to-frame change inside shots, Old Souls, 90x160 grey
L = lambda p: np.asarray(Image.open(p).convert("L").resize((90, 160)), np.float32)

def diffs(paths):
    prev, d = None, []
    for p in paths:
        a = L(p); d.append(99.0 if prev is None else float(np.abs(a - prev).mean())); prev = a
    return np.array(d)

def ref():
    import imageio_ffmpeg, tempfile
    o = tempfile.mkdtemp()
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-ss", "20", "-t", "60", "-i", "reference videos/old-souls.mp4", "-vf", "scale=90:160", os.path.join(o, "%04d.png")], check=True)
    d = diffs(sorted(glob.glob(os.path.join(o, "*.png"))))[1:]
    print(f"Old Souls: frozen {100 * (d < 0.6).mean():.1f}%, cuts/min {(d > 25).sum()}, median motion {np.median(d[(d < 25) & (d > 0)]):.2f}")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("dir", nargs="?"); ap.add_argument("--cuts"); ap.add_argument("--ref", action="store_true")
    a = ap.parse_args()
    if a.ref: return ref()
    fs = sorted(p for p in glob.glob(os.path.join(a.dir, "*.jpg")) if re.match(r"\d+\.jpg$", os.path.basename(p)))
    assert fs, "no frames"
    starts = sorted((int(f), c) for c, f in (l.split() for l in open(a.cuts, encoding="utf-8-sig") if l.strip()))
    cut = {f for f, _ in starts}
    shot = lambda i: [c for f, c in starts if f <= i][-1]
    d = diffs(fs); n = len(d); ok = True
    inside = np.array([i not in cut and i - 1 not in cut and i + 1 not in cut for i in range(n)]); inside[0] = False
    frozen = (d < 0.6) & inside
    pops = [i for i in range(n) if inside[i] and d[i] > 25]
    mot = float(np.median(d[inside & (d < 25)]))
    lens = np.diff([f for f, _ in starts] + [n]) / 30
    hot = []
    for i in range(0, n, 10):
        im = np.asarray(Image.open(fs[i]).resize((135, 240)))
        if (im.min(2) >= 235).mean() > 0.08: hot.append(i)
    def line(name, val, good):
        nonlocal ok; ok &= good; print(f"{name:34s} {val:28s} {'PASS' if good else 'FAIL'}")
    line("frozen frames (Old Souls 1.9%)", f"{100 * frozen.mean():.1f}% ({frozen.sum()})", frozen.mean() <= 0.02)
    line("pops inside shots (Old Souls 0)", f"{len(pops)}", not pops)
    line("motion inside shots (OS 5.53)", f"{mot:.2f} ({mot / OS_MOTION:.0%} of OS)", mot >= 0.7 * OS_MOTION)
    line("median shot length (OS ~0.8 s)", f"{np.median(lens):.2f} s, longest {lens.max():.1f} s", np.median(lens) <= 1.3 and lens.max() <= 3.0)
    line("running time (OS 172 s)", f"{n / 30:.1f} s", n / 30 <= 180)
    line("frames >8% blown white (every 10th)", f"{len(hot)}", not hot)
    if pops: print("  pops:", ", ".join(f"{i} {shot(i)}" for i in pops[:30]))
    if frozen.any():
        by = {}
        for i in np.where(frozen)[0]: by[shot(i)] = by.get(shot(i), 0) + 1
        print("  frozen by shot:", sorted(by.items(), key=lambda x: -x[1])[:12])
    still = []
    for k, (f, c) in enumerate(starts):
        e = starts[k + 1][0] if k + 1 < len(starts) else n
        m = d[f + 1:e]; m = m[m < 25]
        if len(m) and np.median(m) < 0.5 * OS_MOTION: still.append(c)
    if still: print(f"  near-static shots ({len(still)}):", " ".join(still[:40]))
    print("RESULT:", "PASS" if ok else "FAIL")
    checklog.record("video_check", ok, "", " ".join(sys.argv[1:])); sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
