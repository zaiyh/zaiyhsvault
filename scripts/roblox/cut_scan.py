"""Cut scan: frames f0-2..f0+9 around every shot start (studio_rec --frames, no polish), checked for the faults
video_check can't see because it masks +-1 frame at cuts (Star Gap 2026-12-14: 6 one-frame flashes from splices,
lighting popping in 1-4 frames after a cut).
usage: python scripts/roblox/cut_scan.py <starts.txt> <frames_dir>
  late cut   frame f0 still looks like the shot before (the cut is really at f0+1)
  early cut  frame f0-1 already looks like the new shot
  settle     a brightness step > 4 grey levels inside f0..f0+9 (mood/lighting arriving late)
Exit 1 on any fault."""
import os, sys
import numpy as np
from PIL import Image

def load(d, i):
    p = os.path.join(d, f"{i:04d}.jpg")
    return np.asarray(Image.open(p).convert("L").resize((90, 160)), np.float32) if os.path.exists(p) else None

def scan(starts, d):
    bad = []
    for name, f0 in starts[1:]:
        fr = {i: load(d, i) for i in range(f0 - 2, f0 + 10)}
        if any(fr[i] is None for i in (f0 - 2, f0 - 1, f0, f0 + 1)): bad.append(f"{name}@{f0} missing frames"); continue
        D = lambda a, b: float(np.abs(fr[a] - fr[b]).mean())
        cut, after, before = D(f0 - 1, f0), D(f0, f0 + 1), D(f0 - 2, f0 - 1)
        if after > cut: bad.append(f"{name}@{f0} late cut (f0->f0+1 {after:.0f} > cut {cut:.0f})")
        elif before > cut: bad.append(f"{name}@{f0} early cut (f0-2->f0-1 {before:.0f} > cut {cut:.0f})")
        m = [fr[i].mean() for i in range(f0, f0 + 10) if fr.get(i) is not None]
        st = np.abs(np.diff(m))
        if len(st) and st.max() > 4: bad.append(f"{name}@{f0} settle step {st.max():.1f} at +{int(st.argmax()) + 1}")
    return bad

def _selftest():
    import tempfile
    d = tempfile.mkdtemp()
    for i in range(0, 24):   # cut at 12, but frame 12 still shows the old shot: a late cut
        v = 40 if i <= 12 else 200
        Image.fromarray(np.full((160, 90), v, np.uint8)).save(os.path.join(d, f"{i:04d}.jpg"))
    assert any("late" in b for b in scan([("A", 0), ("B", 12)], d)), "late cut not caught"
_selftest()

if __name__ == "__main__":
    starts = [(l.split()[0], int(l.split()[1])) for l in open(sys.argv[1]) if l.strip()]
    bad = scan(starts, sys.argv[2])
    print(f"{len(starts) - 1} cuts checked, {len(bad)} faults"); [print("  ", b) for b in bad]
    sys.exit(1 if bad else 0)
