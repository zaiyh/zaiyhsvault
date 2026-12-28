"""Sculpting with distance fields for creatures (2026-12-28, after zaiyh: "too goofy ... super undetailed"). Runs in Blender's Python (numpy + openvdb).
Field(lo, hi, res): add() smooth-joins forms, cut() carves them out, mesh() gives vertices, quads and normals. Every form is mirrored in x unless side is given.
Then noise(), cells() and ridged() give vertex-level detail (wrinkles, pebbled hide, veins) that is pushed along the normals."""
import numpy as np, openvdb
F = np.float32
class Field:
    def __init__(s, lo, hi, res):
        s.lo, s.res = np.array(lo, F), res; n = np.ceil((np.array(hi) - s.lo) / res).astype(int) + 1
        s.ax = [s.lo[i] + res * np.arange(n[i], dtype=F) for i in range(3)]; s.d = np.full(n, 9, F); s.w = 9
    def _box(s, lo, hi):
        sl = tuple(slice(max(0, int((lo[i] - s.lo[i]) / s.res)), max(0, int((hi[i] - s.lo[i]) / s.res) + 2)) for i in range(3))
        return sl, [a[q] for a, q in zip(s.ax, sl)]
    def _put(s, sl, d, k, cut):
        a = s.d[sl]
        if cut: h = np.clip(.5 - .5 * (a + d) / k, 0, 1); s.d[sl] = a + (-d - a) * h + k * h * (1 - h)
        else: h = np.clip(.5 + .5 * (a - d) / k, 0, 1); s.d[sl] = a + (d - a) * h - k * h * (1 - h)
    def ell(s, c, r, k=.15, cut=False, mirror=True, rot=None):
        for m in ((1, -1) if mirror and abs(c[0]) > 1e-6 else (1,)):
            C = np.array(c, F) * (m, 1, 1); r_ = np.array(r, F); R = max(r) + 2.5 * k
            sl, (x, y, z) = s._box(C - R, C + R)
            if min(len(x), len(y), len(z)) == 0: continue
            p = np.stack(np.meshgrid(x - C[0], y - C[1], z - C[2], indexing="ij"), -1)
            if rot is not None: Q = np.array(rot, F); Q = Q if m == 1 else np.diag([-1, 1, 1]).astype(F) @ Q @ np.diag([-1, 1, 1]).astype(F); p = p @ Q
            a = np.sqrt(((p / r_) ** 2).sum(-1)); b = np.sqrt(((p / (r_ * r_)) ** 2).sum(-1)) + 1e-6
            s._put(sl, np.where(a < .05, -min(r), a * (a - 1) / b).astype(F), k, cut)
    def cap(s, p0, p1, r0, r1=None, k=.15, cut=False, mirror=True):
        r1 = r0 if r1 is None else r1
        for m in ((1, -1) if mirror and (abs(p0[0]) > 1e-6 or abs(p1[0]) > 1e-6) else (1,)):
            a, b = np.array(p0, F) * (m, 1, 1), np.array(p1, F) * (m, 1, 1); R = max(r0, r1) + 2.5 * k
            sl, (x, y, z) = s._box(np.minimum(a, b) - R, np.maximum(a, b) + R)
            if min(len(x), len(y), len(z)) == 0: continue
            v = b - a; px, py, pz = x[:, None, None] - a[0], y[None, :, None] - a[1], z[None, None, :] - a[2]
            t = np.clip((px * v[0] + py * v[1] + pz * v[2]) / (v @ v + 1e-9), 0, 1)
            s._put(sl, (np.sqrt((px - t * v[0]) ** 2 + (py - t * v[1]) ** 2 + (pz - t * v[2]) ** 2) - (r0 + (r1 - r0) * t)).astype(F), k, cut)
    def path(s, pts, rs, k=.12, **o):
        for i in range(len(pts) - 1): s.cap(pts[i], pts[i + 1], rs[i], rs[i + 1], k, **o)
    def mesh(s):
        g = openvdb.FloatGrid(); g.background = 9.0; g.copyFromArray(np.clip(s.d, -3 * s.res, 3 * s.res), tolerance=0)
        g.background = 3 * s.res; v, q = g.convertToQuads(isovalue=0); v = v.astype(F) * s.res + s.lo; q = q.astype(np.int32)
        a, b, c, e = (v[q[:, i]].astype(float) for i in range(4)); vol = (np.einsum("ij,ij->i", a, np.cross(b, c)) + np.einsum("ij,ij->i", a, np.cross(c, e))).sum()
        return v, (q if vol > 0 else q[:, ::-1].copy())                       # faces point OUT: Roblox hides the back of a face, Blender does not
def normals(v, q):
    a = np.cross(v[q[:, 2]] - v[q[:, 0]], v[q[:, 3]] - v[q[:, 1]]); n = np.zeros_like(v)
    for i in range(4): n += np.stack([np.bincount(q[:, i], a[:, j], len(v)) for j in range(3)], 1)
    return (n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)).astype(F)
def smooth(q, f, n=1):
    e0 = np.concatenate([q[:, i] for i in range(4)]); e1 = np.concatenate([q[:, (i + 1) % 4] for i in range(4)]); N = len(f)
    c = (np.bincount(e0, minlength=N) + np.bincount(e1, minlength=N)).clip(1)
    f = f if f.ndim == 2 else f[:, None]
    for _ in range(n): f = np.stack([(np.bincount(e0, f[e1, j], N) + np.bincount(e1, f[e0, j], N)) / c for j in range(f.shape[1])], 1)
    return f.squeeze()
def _h(i, s): i = i.astype(np.int64); n = (i[..., 0] * 73856093) ^ (i[..., 1] * 19349663) ^ (i[..., 2] * 83492791) ^ (s * 2654435761); n = ((n ^ (n >> 13)) * 1274126177) & 0x7fffffff; return ((n ^ (n >> 16)) & 0xffff) / 65535.0
def noise(p, f=1, s=0):                                                       # smooth value noise, -1..1
    p = p * f; i = np.floor(p).astype(np.int64); t = p - i; t = t * t * (3 - 2 * t); o = 0
    for c in range(8): b = np.array([c & 1, c >> 1 & 1, c >> 2 & 1]); o = o + _h(i + b, s) * np.prod(np.where(b, t, 1 - t), -1)
    return o * 2 - 1
def fbm(p, f=1, n=4, s=0): return sum(noise(p, f * 2 ** i, s + i) * .5 ** i for i in range(n))
def ridged(p, f=1, n=3, s=0): return sum((1 - np.abs(noise(p, f * 2 ** i, s + i)) * 2) * .5 ** i for i in range(n))
def cells(p, f=1, s=0):                                                       # distance to nearest and second cell centre: F2-F1 is 0 in the creases between scales
    p = p * f; i = np.floor(p).astype(np.int64); a = np.full(len(p), 9.); b = a.copy()
    for x in (-1, 0, 1):
        for y in (-1, 0, 1):
            for z in (-1, 0, 1):
                j = i + (x, y, z); d = np.sqrt((((j + np.stack([_h(j, s + q) for q in (1, 2, 3)], -1)) - p) ** 2).sum(-1)); b = np.where(d < a, a, np.minimum(b, d)); a = np.minimum(a, d)
    return a, b
