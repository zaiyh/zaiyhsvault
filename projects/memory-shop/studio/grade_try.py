"""Try grades on one mood's raw stills and print the look numbers of each. usage: grade_try.py <raw folder> <moods a,b> <variants.json> [sheet.jpg]
variants.json = {"name": {"GAIN": .., ...}, ...}; each starts from that file's own values, missing keys from the shop grade."""
import glob, json, os, sys
from multiprocessing import Pool
sys.path.insert(0, "scripts/roblox"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
BASE = json.load(open("projects/memory-shop/studio/setgrade.json"))["shop"]
def one(j):
    import numpy as np, cv2, studio_rec as R
    from PIL import Image
    from look_metrics import prep, metrics
    p, name, g = j
    for k, v in {**BASE, **g}.items(): setattr(R, k, float(v))
    R.SOFT = False; o = f"out/memory-shop/try/{name}_{os.path.basename(p)}"; R.polish(Image.open(p).convert("RGB")).save(o, quality=95)
    h = cv2.cvtColor(prep(o), cv2.COLOR_BGR2HSV).astype(float); return name, {**metrics(prep(o)), "sat": h[..., 1].mean(), "contrast": h[..., 2].std(), "shadow": float(np.percentile(h[..., 2], 10))}, o
if __name__ == "__main__":
    import numpy as np, cv2
    from PIL import Image
    from look_metrics import prep, metrics, ref_frames
    raw, moods, var = sys.argv[1], sys.argv[2].split(","), json.load(open(sys.argv[3])); os.makedirs("out/memory-shop/try", exist_ok=True)
    c = [int(l.split()[1]) for l in open("out/memory-shop/all_cuts.txt") if l.strip()]; st = [l.split()[1] for l in open("out/memory-shop/all_sets.txt") if l.strip()]
    P = [p for p in sorted(glob.glob(raw + "/[0-9]*.jpg")) if st[max(k for k in range(63) if c[k] <= int(os.path.basename(p)[:4]))] in moods][1::3][:6]
    day = moods[0] in {"shop", "street", "early", "gold", "dawn"}; ref = ref_frames(True) if day else sorted(glob.glob("out/ref/deep/os_2fps/*.jpg"))[::3]
    def full(p): h = cv2.cvtColor(prep(p), cv2.COLOR_BGR2HSV).astype(float); return {**metrics(prep(p)), "sat": h[..., 1].mean(), "contrast": h[..., 2].std(), "shadow": float(np.percentile(h[..., 2], 10))}
    R0 = [full(p) for p in ref]; med = lambda L, k: float(np.median([m[k] for m in L])); K = ["sharpness", "detail", "brightness", "sat", "contrast"]
    with Pool(3) as q: res = q.map(one, [(p, n, g) for n, g in var.items() for p in P])
    print(f"{len(P)} stills"); rows = []
    for n in var:
        L = [m for a, m, _ in res if a == n]; print(f"{n:10s} " + " ".join(f"{k} {med(L, k) / med(R0, k):.2f}" for k in K) + f"  black {med(L, 'black%'):.1f}/{med(R0, 'black%'):.1f} shadow {med(L, 'shadow'):.0f}/{med(R0, 'shadow'):.0f}")
        rows.append(np.hstack([np.asarray(Image.open(o).resize((230, 409))) for a, _, o in res if a == n]))
    if len(sys.argv) > 4: Image.fromarray(np.vstack(rows)).save(sys.argv[4], quality=88)
