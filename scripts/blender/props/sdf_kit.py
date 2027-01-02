"""Sculpting from code: shapes melt together, holes are carved, then one clean skin (OpenVDB inside Blender). Use for heads, creatures, skulls, rock. Front -Y, floor z 0.
sculpt(fn, lo, hi, d) -> (verts, quads): fn(X, Y, Z) gives the distance (minus = inside). Helpers: ell, cap, U (melt), cut (carve), nz (noise), facet (flat broken rock)"""
import numpy as np, openvdb as vdb
def ell(X, Y, Z, c, r): a, b, e = (X - c[0]) / r[0], (Y - c[1]) / r[1], (Z - c[2]) / r[2]; k0 = np.sqrt(a * a + b * b + e * e); k1 = np.sqrt((a / r[0]) ** 2 + (b / r[1]) ** 2 + (e / r[2]) ** 2) + 1e-6; return k0 * (k0 - 1) / k1
def cap(X, Y, Z, a, b, ra, rb): a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / (d @ d), 0, 1); return np.sqrt((X - a[0] - d[0] * t) ** 2 + (Y - a[1] - d[1] * t) ** 2 + (Z - a[2] - d[2] * t) ** 2) - (ra + (rb - ra) * t)
def U(a, b, k=.3): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def cut(a, b, k=.15): return -U(-a, b, k)
def nz(X, Y, Z, s, seed=0):                                                    # smooth noise about -1..1, lumps of size s
    G = np.random.RandomState(seed).uniform(-1, 1, (32, 32, 32)).astype(np.float32); p = [q / s + 1000.37 for q in (X, Y, Z)]; i = [np.floor(q).astype(int) for q in p]; f = [(q - j) for q, j in zip(p, i)]; f = [t * t * (3 - 2 * t) for t in f]; o = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): o = o + G[(i[0] + a) % 32, (i[1] + b) % 32, (i[2] + c) % 32] * (f[0] if a else 1 - f[0]) * (f[1] if b else 1 - f[1]) * (f[2] if c else 1 - f[2])
    return o
def facet(A, B, s, seed=0, tilt=.5):                                           # broken flat faces over a plane (A, B), cells of size s, about -1..1
    R = np.random.RandomState(seed); H, GA, GB, JA, JB = R.uniform(-1, 1, (5, 64, 64)); a, b = A / s + 500, B / s + 500; ia, ib = np.floor(a).astype(int), np.floor(b).astype(int); best, out = np.full(np.shape(A), 9e9), np.zeros(np.shape(A))
    for da in (-1, 0, 1):
        for db in (-1, 0, 1):
            m, n = (ia + da) % 64, (ib + db) % 64; ca, cb = ia + da + .5 + JA[m, n] * .42, ib + db + .5 + JB[m, n] * .42; d = (a - ca) ** 2 + (b - cb) ** 2; k = d < best; best = np.where(k, d, best); out = np.where(k, H[m, n] * .6 + tilt * (GA[m, n] * (a - ca) + GB[m, n] * (b - cb)), out)
    return out
def sculpt(fn, lo, hi, d):
    ax = [np.arange(l, h + d, d, dtype=np.float32) for l, h in zip(lo, hi)]; X, Y, Z = np.meshgrid(*ax, indexing="ij"); F = np.asarray(fn(X, Y, Z), np.float32) / d; F[[0, -1]] = F[:, [0, -1]] = F[:, :, [0, -1]] = 3; g = vdb.FloatGrid(3.0); g.copyFromArray(np.clip(F, -3, 3)); v, q = g.convertToQuads(0.0); return v.astype(float) * d + np.array(lo), np.asarray(q, int)
