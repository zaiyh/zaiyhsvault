"""Burn marks in the shape of the real Toby (scorch_photo.png) and the real dog model -> out/f-class/pics/scorch_1..4.png, scorch_dog.png, soot on clear. Send: pics_push.py; hung by burn() in yard_ref.luau"""
import sys; from pathlib import Path; import cv2, numpy as np
V = Path(__file__).resolve().parents[3]; D = V / "out/f-class/pics"; rg = np.random.RandomState(9)
def noise(h, w, s): n = cv2.GaussianBlur(rg.randn(h, w).astype(np.float32), (0, 0), s); return n / (n.std() + 1e-6)
def burn(m, name, k=1.0):                                                      # m = shape 0/1 with room around it
    h, w = m.shape; m = m.astype(np.float32); core = cv2.GaussianBlur(m, (0, 0), 1.6 * k); halo = cv2.GaussianBlur(m, (0, 0), 13 * k); far = cv2.GaussianBlur(m, (0, 0), 34 * k); n1, n2, n3 = noise(h, w, 2), noise(h, w, 9), noise(h, w, 1)
    up = sum(np.roll(halo, -int(i * 13 * k), 0) * (1 - i / 7) for i in range(7)) / 4                                                # the smoke went up the wall
    edge = np.clip((core + n1 * .07 - .42) * 6, 0, 1); a = np.maximum(edge * np.clip(.9 + n2 * .05, .7, .97), np.clip(halo * .85 * (1 + n2 * .25), 0, .7)); a = np.maximum(a, np.clip((far * .5 + up * .3) * (1 + n2 * .3), 0, .5))
    warm = np.clip(halo * 1.4 - edge * 1.6, 0, 1)[..., None]; col = np.array([20, 20, 22]) * (1 + n3[..., None] * .12) * (1 - warm) + np.array([38, 62, 92]) * warm + (edge * np.clip(n2, 0, 2) * 9)[..., None]
    for _ in range(int(46 * k)): x, y = rg.randint(w), rg.randint(h); r = rg.randint(1, 4); (.06 < far[y, x] < .5) and cv2.circle(a, (x, y), r, float(rg.uniform(.4, .8)), -1, cv2.LINE_AA)
    bd = np.minimum.reduce(np.meshgrid(np.minimum(np.arange(w), np.arange(w)[::-1]), np.minimum(np.arange(h), np.arange(h)[::-1]))); a = a * np.clip(bd / 22, 0, 1); cv2.imwrite(str(D / f"{name}.png"), np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)); return a, col
im = cv2.imread(str(D / "scorch_photo.png")).astype(int); ok = ~((im[..., 1] > 1.5 * im[..., 2] + 20) & (im[..., 1] > 1.5 * im[..., 0] + 20)) & (im.sum(2) > 24); ok[-40:] = 0; n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(ok.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)))
big = sorted([i for i in range(1, n) if st[i, 4] > 9000], key=lambda i: st[i, 0]); print("figures", [tuple(st[i]) for i in big]); out = []
for j, i in enumerate(big[:4]):
    x, y, w, h, _ = st[i]; c = (x + w // 2, y + h // 2); S = 300; m = np.zeros((2 * S, 2 * S), np.uint8); sub = lab[max(0, c[1] - S):c[1] + S, max(0, c[0] - S):c[0] + S] == i; oy, ox = max(0, S - c[1]), max(0, S - c[0]); m[oy:oy + sub.shape[0], ox:ox + sub.shape[1]] = sub; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))); out.append(burn(cv2.resize(m, (448, 448), interpolation=cv2.INTER_AREA), f"scorch_{j + 1}"))
Z = np.load(next((V / "library/props/biscuit_fur").glob("*_vc.npz"))); P = [(Z[k[:-2] + "_v"], Z[k]) for k in Z if k.endswith("_f") and "collar" not in k]; A = np.concatenate([v for v, _ in P]); lo, hi = A.min(0), A.max(0); print("dog box", lo.round(2), hi.round(2)); ax = 2 if hi[2] - lo[2] > hi[0] - lo[0] else 0; s = 300 / (hi[ax] - lo[ax]); m = np.zeros((384, 448), np.uint8)
for v, f in P: q = np.stack([(v[:, ax] - (lo[ax] + hi[ax]) / 2) * s + 224, 192 - (v[:, 1] - (lo[1] + hi[1]) / 2) * s], 1); [cv2.fillPoly(m, [t], 1) for t in np.int32(q[f.reshape(-1, 3)])]
out.append(burn(m, "scorch_dog")); B = []
for a, col in out: a = a[..., None]; w = np.array([196, 216, 226]) * (1 - a) + np.clip(col, 0, 255) * a; B.append(cv2.resize(w.astype(np.uint8), (360, round(360 * w.shape[0] / w.shape[1])))[:308])
cv2.imwrite(str(D / "sc_s.jpg"), np.hstack(B))
