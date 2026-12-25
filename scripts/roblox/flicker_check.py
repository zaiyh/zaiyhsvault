"""Flicker check on recorded frames: finds patches that change from frame to frame while nothing there moves (z-fighting:
two faces in one plane, the renderer picks a different one every frame; zaiyh 2026-12-25: "make sure that some of the
walls are not glitching"). zfight_scan.luau finds the cause in the set; this looks at the picture, so it also catches
what the scan cannot see (wedges, meshes, unions).

usage: .venv\\Scripts\\python.exe scripts/roblox/flicker_check.py <frames dir> [--cuts starts.txt] [--sheet out.jpg] [--top 12] [--th 12] [--frac 0.25]
  starts.txt: one "s<k> <first frame>" per line (v2_cuts.txt). Without it the whole folder is one shot.
How: for each pair of neighbouring frames inside a shot, the difference that survives a search of +-2 px (so a slow lens
move and slow people cancel out), measured on the fine detail only (each frame minus its own blur, so a lamp that
flickers over a wall does not count); a pixel counts when it changed like that in a quarter of the shot's pairs (at least 3);
patches of 150 px or more at half size are listed, largest first, and their crops go on the sheet. Lamps that stutter,
fire, smoke and mouths also show up: LOOK at the sheet before calling a patch a fault. Prints RESULT: PASS when there is none."""
import os, re, sys
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np

TH, MINA, R, FRAC = 12, 150, 2, 0.25


def gray(p):
    # only the fine detail (the picture minus its own blur): a lamp that flickers changes the light on a whole wall evenly and
    # cancels out; two faces fighting for one plane swap their PATTERN (brick joints, plank lines, an edge) and do not
    g = cv2.imread(p, cv2.IMREAD_REDUCED_GRAYSCALE_2).astype(np.int16)
    return np.clip(g - cv2.GaussianBlur(g, (0, 0), 5) + 128, 0, 255).astype(np.uint8)


def resid(a, b):
    h, w = a.shape; best = np.full((h - 2 * R, w - 2 * R), 255, np.uint8); core = a[R:h - R, R:w - R]
    for dy in range(-R, R + 1):
        for dx in range(-R, R + 1):
            best = np.minimum(best, cv2.absdiff(core, b[R + dy:h - R + dy, R + dx:w - R + dx]))
    return best


def one_shot(args):
    name, files, th, frac = args
    if len(files) < 2: return name, [], 0
    num = lambda f: int(os.path.basename(f)[:-4])
    prev = gray(files[0]); hits = None; k3, k5 = np.ones((3, 3), np.uint8), np.ones((5, 5), np.uint8); n = 0
    for j, f in enumerate(files[1:]):
        cur = gray(f)
        if num(f) != num(files[j]) + 1: prev = cur; continue          # a gap in a stills folder: not a pair
        n += 1
        # both ways: what is new in this frame and what was lost from the last one
        m = (np.minimum(resid(prev, cur), resid(cur, prev)) > th).astype(np.float32)
        # how much of each 15 px neighbourhood changed: a brick wall swapping its joints is many thin lines, a moving outline is one
        m = (cv2.blur(m, (15, 15)) > 0.22).astype(np.uint8)
        hits = m.astype(np.uint16) if hits is None else hits + m
        prev = cur
    if hits is None: return name, [], 0
    need = max(3, int(round(frac * n)))
    per = (hits >= need).astype(np.uint8); cnt, _, st, _ = cv2.connectedComponentsWithStats(per, 8)
    out = []
    for i in range(1, cnt):
        x, y, w, h, a = st[i]
        if a >= MINA: out.append((int(a), int(x + R), int(y + R), int(w), int(h), float(hits[y:y + h, x:x + w].max()) / n))
    return name, sorted(out, reverse=True), n


def main():
    a = sys.argv[1:]; d = a[0]; cuts = a[a.index("--cuts") + 1] if "--cuts" in a else None
    sheet = a[a.index("--sheet") + 1] if "--sheet" in a else None; top = int(a[a.index("--top") + 1]) if "--top" in a else 12
    global TH
    if "--th" in a: TH = int(a[a.index("--th") + 1])
    frac = float(a[a.index("--frac") + 1]) if "--frac" in a else FRAC
    fr = sorted(int(f[:-4]) for f in os.listdir(d) if re.fullmatch(r"\d+\.jpg", f)); have = set(fr)
    shots = []
    if cuts:
        st = [(l.split()[0], int(l.split()[1])) for l in open(cuts) if l.strip()]
        for i, (nm, s) in enumerate(st):
            e = st[i + 1][1] if i + 1 < len(st) else fr[-1] + 1
            fs = [k for k in range(s, e) if k in have]
            # only runs of neighbouring frames count (a stills folder has gaps)
            run = [k for j, k in enumerate(fs) if (j > 0 and fs[j - 1] == k - 1) or (j + 1 < len(fs) and fs[j + 1] == k + 1)]
            if len(run) >= 2: shots.append((nm, run))
    else: shots = [("all", fr)]
    jobs = [(nm, [os.path.join(d, f"{k:04d}.jpg") for k in fs], TH, frac) for nm, fs in shots]
    with ProcessPoolExecutor(6) as ex: res = list(ex.map(one_shot, jobs))
    found = []
    for (nm, fs), (_, blobs, n) in zip(shots, res):
        for b in blobs: found.append((b[0], nm, fs[len(fs) // 2], b))
    found.sort(reverse=True)
    print(f"flicker_check: {len(shots)} shots, {sum(r[2] for r in res)} frame pairs, threshold {TH}, {len(found)} patches that keep changing")
    for a_, nm, mid, b in found[:40]:
        print(f"  {nm} about f{mid}: {b[0] * 4} px at x {b[1] * 2}..{(b[1] + b[3]) * 2} y {b[2] * 2}..{(b[2] + b[4]) * 2} (changed in {b[5] * 100:.0f}% of pairs)")
    if sheet and found:
        cells = []
        for a_, nm, mid, b in found[:top]:
            im = cv2.imread(os.path.join(d, f"{mid:04d}.jpg")); H, W = im.shape[:2]
            cx, cy = (b[1] + b[3] / 2) * 2, (b[2] + b[4] / 2) * 2; s = int(max(260, max(b[3], b[4]) * 2 * 1.6)); x0 = int(min(max(cx - s / 2, 0), W - s)); y0 = int(min(max(cy - s / 2, 0), H - s))
            c = cv2.resize(im[y0:y0 + s, x0:x0 + s], (300, 300), interpolation=cv2.INTER_AREA)
            k = 300 / s; cv2.rectangle(c, (int((b[1] * 2 - x0) * k), int((b[2] * 2 - y0) * k)), (int(((b[1] + b[3]) * 2 - x0) * k), int(((b[2] + b[4]) * 2 - y0) * k)), (0, 255, 255), 1)
            cv2.rectangle(c, (0, 0), (118, 16), (0, 0, 0), -1); cv2.putText(c, f"{nm} f{mid}", (3, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
            cells.append(c)
        cols = min(6, len(cells)); rows = -(-len(cells) // cols); out = np.zeros((rows * 300, cols * 300, 3), np.uint8)
        for i, c in enumerate(cells): out[(i // cols) * 300:(i // cols) * 300 + 300, (i % cols) * 300:(i % cols) * 300 + 300] = c
        cv2.imwrite(sheet, out, [cv2.IMWRITE_JPEG_QUALITY, 82]); print("sheet:", sheet)
    print("RESULT:", "PASS" if not found else "LOOK")


if __name__ == "__main__":
    main()
