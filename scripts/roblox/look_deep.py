"""Measure everything about a video's look against Old Souls: colour, grade, light, depth, detail, composition,
clutter, particles and motion (camera vs acting). Numbers first, one table, a flag on every line that is off.

  python scripts/roblox/look_deep.py <our_frames_dir> [--os out/ref/deep] [--csv out/logs/look_deep.csv]

Old Souls frames come from out/ref/deep (made once from reference videos/old-souls.mp4):
  os_2fps/  2 frames a second at 540x960 (stills),  os_30/  every frame at 270x480 (motion).
Our frames: a studio_rec folder (any size, 30 fps, consecutive). Captions are masked out of both
(Old Souls burns one word in at y 0.63-0.73)."""
import argparse, glob, os, sys
import numpy as np, cv2

W, H = 540, 960
CAP = (int(0.63 * H), int(0.73 * H))   # caption band, masked


def load(f, w=W, h=H):
    a = cv2.imread(f)
    return cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA)


def nocap(a):
    return np.vstack([a[:CAP[0]], a[CAP[1]:]])


def tiles(x, n=8, m=14):
    h, w = x.shape[:2]
    return [x[i * h // m:(i + 1) * h // m, j * w // n:(j + 1) * w // n] for i in range(m) for j in range(n)]


def stills(a):
    """per-frame measures on a 540x960 BGR frame"""
    r = {}
    b = nocap(a).astype(np.float32) / 255
    B, G, R = b[..., 0], b[..., 1], b[..., 2]
    Y = 0.299 * R + 0.587 * G + 0.114 * B
    hsv = cv2.cvtColor((b * 255).astype(np.uint8), cv2.COLOR_BGR2HSV)
    S = hsv[..., 1] / 255.0; Hh = hsv[..., 0]
    # --- grade
    for p in (1, 5, 50, 95, 99): r[f"luma p{p}"] = np.percentile(Y, p)
    r["contrast (luma std)"] = Y.std()
    r["saturation mean"] = S.mean(); r["saturation p90"] = np.percentile(S, 90)
    rg, yb = R - G, 0.5 * (R + G) - B
    r["colourfulness"] = np.hypot(rg.std(), yb.std()) + 0.3 * np.hypot(rg.mean(), yb.mean())
    r["warmth R-B"] = (R - B).mean()
    r["tint G-magenta"] = (G - 0.5 * (R + B)).mean()
    sh, hi = Y < 0.25, Y > 0.7
    r["shadow warmth R-B"] = (R - B)[sh].mean() if sh.any() else 0
    r["highlight warmth R-B"] = (R - B)[hi].mean() if hi.any() else 0
    col = S > 0.25
    if col.sum() > 50:
        c = np.bincount((Hh[col] // 15).astype(int), minlength=12) / col.sum()
        r["main hue share"] = np.sort(c)[::-1][0]
        r["top-2 hue share"] = np.sort(c)[::-1][:2].sum()
        p = c[c > 0]; r["hue entropy (bits)"] = -(p * np.log2(p)).sum()
    else:
        r["main hue share"] = 1; r["top-2 hue share"] = 1; r["hue entropy (bits)"] = 0
    r["blown (minRGB>=0.92) %"] = 100 * (b.min(2) >= 0.92).mean()
    r["crushed (maxRGB<=0.05) %"] = 100 * (b.max(2) <= 0.05).mean()
    # --- light
    h, w = Y.shape; ch, cw = h // 6, w // 6
    corners = np.mean([Y[:ch, :cw].mean(), Y[:ch, -cw:].mean(), Y[-ch:, :cw].mean(), Y[-ch:, -cw:].mean()])
    r["vignette (corner/centre)"] = corners / max(Y[h // 3:2 * h // 3, w // 3:2 * w // 3].mean(), 1e-3)
    r["top vs bottom brightness"] = Y[:h // 3].mean() / max(Y[-h // 3:].mean(), 1e-3)
    lc = [t.std() for t in tiles(Y)]
    r["local contrast (tile std)"] = np.median(lc)
    hot = (Y > 0.85).astype(np.uint8)
    if hot.sum() > 20:
        ring = cv2.dilate(hot, np.ones((15, 15), np.uint8)) - cv2.dilate(hot, np.ones((5, 5), np.uint8))
        r["bloom (glow ring / frame)"] = Y[ring > 0].mean() / max(Y.mean(), 1e-3) if ring.any() else 1
    else:
        r["bloom (glow ring / frame)"] = np.nan
    r["haze (top/bottom contrast)"] = Y[:h // 3].std() / max(Y[-h // 3:].std(), 1e-3)
    # --- depth and detail
    g = (Y * 255).astype(np.uint8)
    lap = cv2.Laplacian(g, cv2.CV_64F)
    tv = np.array([t.var() for t in tiles(lap)])
    r["focus spread (tile p90/p10)"] = np.percentile(tv, 90) / max(np.percentile(tv, 10), 1e-3)
    r["sharp tiles % (>1/4 of max)"] = 100 * (tv > 0.25 * tv.max()).mean()
    r["background edges / subject edges"] = np.abs(lap[:h // 4]).mean() / max(np.abs(lap[h // 4:3 * h // 4]).mean(), 1e-3)
    r["edge density % (Canny)"] = 100 * (cv2.Canny(g, 60, 150) > 0).mean()
    gx, gy = cv2.Sobel(Y, cv2.CV_32F, 1, 0), cv2.Sobel(Y, cv2.CV_32F, 0, 1); gm = np.hypot(gx, gy)
    r["flat area %"] = 100 * (gm < 0.03).mean()
    flat = gm < 0.03
    hp = Y - cv2.GaussianBlur(Y, (0, 0), 1.0)
    r["grain in flat areas (x1000)"] = 1000 * np.median(np.abs(hp[flat])) if flat.sum() > 100 else np.nan
    F = np.abs(np.fft.fftshift(np.fft.fft2(Y - Y.mean()))) ** 2
    yy, xx = np.indices(F.shape); rr = np.hypot(yy - F.shape[0] / 2, xx - F.shape[1] / 2).astype(int)
    prof = np.bincount(rr.ravel(), F.ravel()) / np.maximum(np.bincount(rr.ravel()), 1)
    k = np.arange(4, min(F.shape) // 2)
    r["spectrum slope (detail falloff)"] = np.polyfit(np.log(k), np.log(prof[k] + 1e-9), 1)[0]
    # --- composition
    wt = np.abs(lap); wt = cv2.GaussianBlur(wt, (0, 0), 25)
    yy, xx = np.indices(wt.shape)
    r["interest centre x (0-1)"] = (wt * xx).sum() / wt.sum() / w
    r["interest centre y (0-1)"] = (wt * yy).sum() / wt.sum() / h
    lines = cv2.HoughLinesP(cv2.Canny(g, 80, 200), 1, np.pi / 180, 60, minLineLength=h // 10, maxLineGap=6)
    tilt = []
    if lines is not None:
        for x1, y1, x2, y2 in lines.reshape(-1, 4):
            ang = np.degrees(np.arctan2(x2 - x1, y2 - y1))   # 0 = vertical
            ang = (ang + 90) % 180 - 90
            if abs(ang) < 25: tilt.append(abs(ang))
    r["vertical-line tilt deg (camera roll/keystone)"] = np.median(tilt) if tilt else np.nan
    sky = (Hh > 95) & (Hh < 130) & (S > 0.2) & (Y > 0.45)
    r["sky % of frame"] = 100 * sky.mean()
    # --- clutter: colour regions (8 colours) bigger than 0.05% of the frame
    small = cv2.resize((b * 255).astype(np.uint8), (135, 220))
    Z = small.reshape(-1, 3).astype(np.float32)
    _, lab, _ = cv2.kmeans(Z, 8, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0), 1, cv2.KMEANS_PP_CENTERS)
    lab = lab.reshape(small.shape[:2]); n = 0
    for c in range(8):
        k2, cc, st, _ = cv2.connectedComponentsWithStats((lab == c).astype(np.uint8))
        n += int((st[1:, cv2.CC_STAT_AREA] > 15).sum())
    r["clutter (colour regions)"] = n
    # --- particles: small bright blobs (sparks, motes, lit windows)
    k3, cc, st, _ = cv2.connectedComponentsWithStats(((Y > 0.8) & (Y - cv2.GaussianBlur(Y, (0, 0), 6) > 0.12)).astype(np.uint8))
    a3 = st[1:, cv2.CC_STAT_AREA]; r["small bright blobs (sparks/lights)"] = int(((a3 >= 2) & (a3 <= 60)).sum())
    return r


def motion(fs, step=10):
    """camera vs acting from consecutive 270x480 frames: affine fit of optical flow = camera,
    what is left over = things moving in the frame (acting, walking, particles)"""
    out = []
    pts = np.stack(np.meshgrid(np.arange(8, 270, 12), np.arange(8, 480, 12)), -1).reshape(-1, 2).astype(np.float32)
    for i in range(0, len(fs) - 1, step):
        a = cv2.cvtColor(load(fs[i], 270, 480), cv2.COLOR_BGR2GRAY); b = cv2.cvtColor(load(fs[i + 1], 270, 480), cv2.COLOR_BGR2GRAY)
        if np.abs(a.astype(int) - b).mean() > 40: continue   # a cut
        fl = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        keep = (pts[:, 1] < CAP[0] / 2) | (pts[:, 1] > CAP[1] / 2)
        p = pts[keep]; v = fl[p[:, 1].astype(int), p[:, 0].astype(int)]
        M, inl = cv2.estimateAffinePartial2D(p, p + v, ransacReprojThreshold=1.0)
        if M is None: continue
        pred = (p @ M[:, :2].T + M[:, 2]) - p
        res = np.linalg.norm(v - pred, axis=1)
        s = np.hypot(M[0, 0], M[1, 0])
        out.append({"camera pan px/frame (270w)": np.hypot(M[0, 2], M[1, 2]) if abs(s - 1) < 0.2 else np.nan,
                    "camera zoom %/s": 100 * (s - 1) * 30,
                    "camera roll deg/s": np.degrees(np.arctan2(M[1, 0], M[0, 0])) * 30,
                    "acting motion (residual px/frame)": np.percentile(res, 90),
                    "moving area % (residual>0.5px)": 100 * (res > 0.5).mean()})
    return out


def table(rows):
    keys = list(rows[0].keys())
    return {k: np.nanmedian([r[k] for r in rows]) for k in keys}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("ours")
    # picture-quality targets from his three 1080p videos; Old Souls exists only as a 360p copy whose compression
    # crushes grain, sharpness and adds fake little lights (scripts/roblox/ref_compare.py, 2026-12-13). Camera motion still from Old Souls.
    ap.add_argument("--os", default="out/ref/deep_ghost,out/ref/deep_hexed,out/ref/deep_skins"); ap.add_argument("--osmotion", default="out/ref/deep")
    ap.add_argument("--csv", default="out/logs/look_deep.csv"); ap.add_argument("--every", type=int, default=15)
    ap.add_argument("--stills", action="store_true", help="skip the motion measures (grade tuning)")
    a = ap.parse_args()
    osS = sorted(f for d in a.os.split(",") for f in glob.glob(os.path.join(d, "os_2fps", "*.jpg")))[::max(1, len(a.os.split(",")))]
    osM = sorted(glob.glob(os.path.join(a.osmotion, "os_30", "*.jpg")))
    ours = sorted(glob.glob(os.path.join(a.ours, "*.jpg")) + glob.glob(os.path.join(a.ours, "*.png")))
    if not osS or not ours: sys.exit("no frames")
    print(f"Old Souls {len(osS)} stills, {len(osM)} motion frames | ours {len(ours)} frames from {a.ours}", file=sys.stderr)
    T1 = table([stills(load(f)) for f in osS]); T2 = table([stills(load(f)) for f in ours[::max(1, a.every)]])
    if not a.stills:
        M1 = table(motion(osM, 10)); M2 = table(motion(ours, 3))
        T1.update(M1); T2.update(M2)
    os.makedirs(os.path.dirname(a.csv), exist_ok=True)
    with open(a.csv, "w", encoding="utf-8") as f:
        f.write("measure,old_souls,ours,ratio\n")
        for k in T1: f.write(f"{k},{T1[k]:.4f},{T2[k]:.4f},{T2[k] / T1[k] if T1[k] else 0:.3f}\n")
    print(f"{'measure':46s} {'Old Souls':>10s} {'ours':>10s}  ours/OS")
    for k in T1:
        o, u = T1[k], T2[k]; rt = u / o if o else np.nan
        flag = "" if np.isnan(rt) or 0.8 <= rt <= 1.25 else "  <-- off"
        print(f"{k:46s} {o:10.3f} {u:10.3f}  {rt:6.2f}{flag}")


if __name__ == "__main__":
    main()
