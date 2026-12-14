"""What makes his frames read 'cleaner': subject vs background separation and how the actors are tied to the set
(2026-12-13, zaiyh: "ours look kind of out of place").
  python scripts/roblox/clean_measure.py <our_frames_dir>
Subject = centre box (x 30-70%, y 20-62%: his shots centre the subject, interest centre 0.50/0.50), background = the
frame outside a wider box, captions masked. Same numbers for his three 1080p videos."""
import glob, os, sys
import numpy as np, cv2

def regions(a):
    h, w = a.shape[:2]; m = np.zeros((h, w), np.uint8)
    sub = m.copy(); sub[int(.20 * h):int(.62 * h), int(.30 * w):int(.70 * w)] = 1
    bg = np.ones((h, w), np.uint8); bg[int(.12 * h):int(.75 * h), int(.18 * w):int(.82 * w)] = 0
    bg[int(.63 * h):int(.73 * h)] = 0; return sub.astype(bool), bg.astype(bool)

def measure(f):
    a = cv2.resize(cv2.imread(f), (540, 960), interpolation=cv2.INTER_AREA); s, b = regions(a)
    lab = cv2.cvtColor(a, cv2.COLOR_BGR2LAB).astype(np.float32); L = lab[..., 0] / 255
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); e = cv2.Canny(g, 60, 160) > 0
    lap = np.abs(cv2.Laplacian(g.astype(np.float32), cv2.CV_32F))
    hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); S = hsv[..., 1] / 255.0
    ab_s = lab[s][:, 1:].mean(0); ab_b = lab[b][:, 1:].mean(0)
    return {"subject/background brightness": L[s].mean() / max(L[b].mean(), 1e-3),
            "subject/background contrast": L[s].std() / max(L[b].std(), 1e-3),
            "background edge density %": 100 * e[b].mean(),
            "subject/background edges": e[s].mean() / max(e[b].mean(), 1e-4),
            "background fine detail (laplacian)": lap[b].mean(),
            "subject/background saturation": S[s].mean() / max(S[b].mean(), 1e-3),
            "colour tie: subject-background chroma distance": float(np.linalg.norm(ab_s - ab_b)),
            "background colour spread (ab std)": float(lab[b][:, 1:].std(0).mean())}

def table(fs): r = [measure(f) for f in fs]; return {k: float(np.median([x[k] for x in r])) for k in r[0]}

his = {n: table(sorted(glob.glob(f"out/ref/deep_{n}/os_2fps/*.jpg"))[::4]) for n in ("ghost", "hexed", "skins")}
ours = table(sorted(glob.glob(os.path.join(sys.argv[1], "*.jpg"))))
print(f"{'measure':50s}{'ghost':>8s}{'hexed':>8s}{'skins':>8s}{'HIS':>8s}{'ours':>8s}  ours/his")
for k in ours:
    m = float(np.median([his[n][k] for n in his]))
    print(f"{k:50s}" + "".join(f"{his[n][k]:8.3f}" for n in his) + f"{m:8.3f}{ours[k]:8.3f}  {ours[k] / m if m else 0:6.2f}")
