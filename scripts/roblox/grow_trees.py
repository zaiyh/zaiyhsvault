"""Grows near-realistic trees: a trunk that splits into limbs and twigs, and thousands of separate modelled leaves (no textures). numpy only, about 10 s.
  .venv\\Scripts\\python.exe scripts/roblox/grow_trees.py            writes library/nature/real_<name>/real_<name>_rbx.glb + .json
Into Studio: library/mesh/push_props.py <place> TownKit library/nature/real_street_a ...
Names: real_street_a, real_street_b (13-15 studs, near the lens), real_oak (22), real_pine (24), real_bush (4), and _far versions with fewer, larger leaves.
Leaf normals lean outward from the crown, so light rolls over the whole tree and does not sparkle leaf by leaf."""
import json, struct; import numpy as np; from pathlib import Path
OUT = Path(__file__).resolve().parents[2] / "library/nature"
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
MATS = dict(bark=("Wood", (92, 74, 58)), leafA=("SmoothPlastic", (52, 78, 38)), leafB=("SmoothPlastic", (72, 100, 46)), leafC=("SmoothPlastic", (100, 126, 60)), pineA=("SmoothPlastic", (34, 56, 40)), pineB=("SmoothPlastic", (50, 76, 48)))

def tube(pts, rad, seg):
    pts = np.array(pts); n = len(pts); d = unit(np.gradient(pts, axis=0)); up = np.where(np.abs(d[:, 1:2]) < .9, [[0, 1., 0]], [[1., 0, 0]]); a = unit(np.cross(d, up)); b = np.cross(a, d)
    t = np.arange(seg) / seg * 2 * np.pi; nr = a[:, None] * np.cos(t)[None, :, None] + b[:, None] * np.sin(t)[None, :, None]; v = pts[:, None] + nr * np.array(rad)[:, None, None]
    i, j = np.meshgrid(np.arange(n - 1), np.arange(seg), indexing="ij"); k = (j + 1) % seg; q = lambda x, y: (x * seg + y).ravel(); A, B, C, D = q(i, j), q(i, k), q(i + 1, k), q(i + 1, j)
    f = np.concatenate([np.stack([A, B, C], 1), np.stack([A, C, D], 1)]); fn = np.cross(v.reshape(-1, 3)[f[:, 1]] - v.reshape(-1, 3)[f[:, 0]], v.reshape(-1, 3)[f[:, 2]] - v.reshape(-1, 3)[f[:, 0]])
    if (fn * nr.reshape(-1, 3)[f[:, 0]]).sum() < 0: f = f[:, ::-1]
    return v.reshape(-1, 3), nr.reshape(-1, 3), f

def leaves(rng, at, along, size, wide, mid, out=.72, droop=.25):
    """one bent leaf of four points, both sides, at each place; along = the way its tip points"""
    n = len(at); d = unit(along + rng.normal(0, .45, (n, 3)) - [0, droop, 0]); s = unit(np.cross(d, rng.normal(0, 1, (n, 3)))); fn = np.cross(s, d); L = size * rng.uniform(.7, 1.25, (n, 1)); W = L * wide
    p = np.stack([at, at + d * L * .4 + s * W / 2 + fn * W * .2, at + d * L - fn * L * .12, at + d * L * .4 - s * W / 2 + fn * W * .2], 1); o = unit(at - mid); o[:, 1] += .25
    flip = np.sign((fn * o).sum(1, keepdims=True) + 1e-6); nr = unit(out * unit(o) + (1 - out) * fn * flip); nr = np.repeat(nr[:, None], 4, 1); V = np.concatenate([p, p], 1).reshape(-1, 3); N = np.concatenate([nr, nr], 1).reshape(-1, 3)
    b = np.arange(n)[:, None, None] * 8; f = (np.array([[0, 1, 2], [0, 2, 3], [6, 5, 4], [7, 6, 4]])[None] + b).reshape(-1, 3); return V, N, f

def merge(L):
    v, n, f, o = [], [], [], 0
    for a, b, c in L: v.append(a); n.append(b); f.append(c + o); o += len(a)
    return np.concatenate(v), np.concatenate(n), np.concatenate(f)

def broad(seed, H, trunk, spread, nleaf, size, r0, far=False, clear=.32, sets=1):
    """sets: how many meshes of nleaf leaves per green (a mesh holds 20,000 triangles, so 5,000 leaves)"""
    rng = np.random.default_rng(seed); wood, tips = [], []; lv = 4
    def grow(p, d, L, r, k):
        n = 5 if k < 2 else 4; pts = [p]; dd = d
        for _ in range(n): dd = unit(dd + rng.normal(0, .13 + .05 * k, 3) + np.array([0, .10 if k else .02, 0])); pts.append(pts[-1] + dd * L / n)
        R = np.linspace(r, r * (.62 if k < lv else .3), n + 1)
        if k == 0: R[0] *= 1.55; R[1] *= 1.08
        if not far or k < 3: wood.append(tube(pts, R, [10, 7, 5, 4, 3][k]))
        if k >= lv - 1: tips.append((np.array(pts), dd))
        if k == lv: return
        m = [6, 4, 4, 4][k]; a0 = rng.uniform(0, 6.28)
        for i in range(m):
            u = 1 if i == 0 else rng.uniform(.55 if k == 0 else .3, 1); q = u * n; j = min(int(q), n - 1); at = pts[j] + (pts[j + 1] - pts[j]) * (q - j); a = a0 + i * 2.4; e1 = unit(np.cross(dd, [.31, .2, .93])); e2 = np.cross(dd, e1); th = np.radians(rng.uniform(34, 62) if i else rng.uniform(5, 18))
            grow(at, unit(dd * np.cos(th) + (e1 * np.cos(a) + e2 * np.sin(a)) * np.sin(th) * spread), L * rng.uniform(.58, .76) if k else H * (1 - clear) * rng.uniform(.36, .46), r * (.62 if i else .72) * (.6 if k == 0 and i else 1), k + 1)
    grow(np.zeros(3), np.array([0, 1., 0]), H * (clear + .16), r0, 0); T = np.stack([t[0][-1] for t in tips]); mid = T.mean(0) - [0, H * .08, 0]; res = {"bark": merge(wood)}; seg = np.concatenate([np.stack([t[0][:-1], t[0][1:]], 1) for t in tips])
    ext = np.abs(T - mid).max(0) + .3; big = nleaf * sets; tot = big * 3; i = rng.integers(0, len(seg), tot); at = seg[i, 0] + (seg[i, 1] - seg[i, 0]) * rng.uniform(0, 1, (tot, 1)); at = at + rng.normal(0, size * .55, at.shape); al = unit(seg[i, 1] - seg[i, 0]) + unit(at - mid) * .6
    light = unit(at - mid)[:, 1] * .5 + np.linalg.norm((at - mid) / ext, axis=1) * .8 + rng.normal(0, .28, tot); o = np.argsort(light)                # deep and low leaves darker, top and outer ones lighter
    for c, nm in enumerate(("leafA", "leafB", "leafC")): 
        x = rng.permutation(o[c * big:(c + 1) * big])
        for k in range(sets): y = x[k * nleaf:(k + 1) * nleaf]; res[nm + "_2" * k] = leaves(rng, at[y], al[y], size, .62, mid)
    return res

def pine(seed, H, n, blades, size, far=False):
    rng = np.random.default_rng(seed); t = np.linspace(0, 1, 9); wood = [tube(np.stack([.12 * np.sin(t * 5), t * H, .1 * np.cos(t * 4)], 1), .42 * H / 24 * (1 - t) ** .8 * 1.2 + .03, 8)]; A, D = [], []
    for i in range(n):
        u = .1 + .9 * (i / n) ** .92; a = i * 2.4 + rng.normal(0, .25); L = H * .25 * (1 - u) ** .82 * rng.uniform(.75, 1.15) + .3; d = np.array([np.cos(a), 0, np.sin(a)]); s = np.linspace(0, 1, 6); up = .25 - .5 * (1 - u)
        q = np.array([0, u * H, 0]) + d * (s * L)[:, None] + np.stack([0 * s, L * (up * s + .22 * s ** 3 - .1 * s), 0 * s], 1); wood.append(tube(q, np.linspace(.085, .015, 6) * H / 24 * 1.4, 3)); m = max(6, int(blades * (L / (H * .25)) ** 1.1)); w = rng.uniform(.08, 1, m) ** .8; x = w * 5; j = np.minimum(x.astype(int), 4); p = q[j] + (q[j + 1] - q[j]) * (x - j)[:, None]
        side = np.cross(d, [0, 1., 0]) * np.where(rng.random(m) < .5, 1, -1)[:, None]; f = L * .34 * (1.05 - w) + size * .3; off = rng.uniform(0, 1, m) * f; A.append(p + side * off[:, None] + d * (off * .5)[:, None] - [0, 1, 0] * (off * .22)[:, None]); D.append(side * .8 + d * .7 - np.array([0, .25, 0]))
    A, D = np.concatenate(A), np.concatenate(D); axis = A * [0, 1, 0] - [0, H * .12, 0]; o = np.argsort(np.linalg.norm(A * [1, 0, 1], axis=1) / (H * .27 * (1.05 - A[:, 1] / H)) + rng.normal(0, .3, len(A))); h = len(o) // 2; res = {"bark": merge(wood)}
    for nm, x in (("pineA", o[:h]), ("pineB", o[h:])): x = x[:4900]; res[nm] = leaves(rng, A[x], D[x], size, .3, axis[x], .6, .15)
    return res

def bush(seed, r, h, n, size):
    rng = np.random.default_rng(seed); d = unit(rng.normal(0, 1, (n * 3, 3))); d[:, 1] = np.abs(d[:, 1]); lump = 1 + .16 * np.sin(d[:, 0] * 7 + 1) * np.cos(d[:, 2] * 6) + .1 * np.sin(d[:, 1] * 9); at = d * [r, h, r] * (rng.uniform(.35, 1, (n * 3, 1)) ** .35) * lump[:, None]; mid = np.array([0, h * .25, 0]); o = np.argsort(d[:, 1] * .5 + np.linalg.norm(at / [r, h, r], axis=1) + rng.normal(0, .22, n * 3)); wood = [tube([[0, 0, 0], x * .4, x * .8], [.09, .06, .03], 4) for x in at[:14]]
    return {"bark": merge(wood), **{nm: leaves(rng, at[o[c * n:(c + 1) * n]], d[o[c * n:(c + 1) * n]], size, .56, mid) for c, nm in enumerate(("leafA", "leafB", "leafC"))}}

def save(name, R):
    d = OUT / name; d.mkdir(parents=True, exist_ok=True); buf = b""; g = dict(asset=dict(version="2.0"), scene=0, scenes=[dict(nodes=list(range(len(R))))], nodes=[], meshes=[], accessors=[], bufferViews=[], buffers=[]); tr = 0
    for i, (m, (v, n, f)) in enumerate(R.items()):
        assert len(f) <= 20000 and len(v) < 65536, (name, m, len(f)); tr += len(f)
        for a, ty, ct in ((v.astype("<f4"), "VEC3", 5126), (n.astype("<f4"), "VEC3", 5126), (f.astype("<u4").reshape(-1, 1), "SCALAR", 5125)): g["bufferViews"].append(dict(buffer=0, byteOffset=len(buf), byteLength=a.nbytes)); ac = dict(bufferView=len(g["bufferViews"]) - 1, componentType=ct, count=len(a), type=ty); ac.update(dict(min=a.min(0).tolist(), max=a.max(0).tolist()) if ty == "VEC3" else {}); g["accessors"].append(ac); buf += a.tobytes()
        g["nodes"].append(dict(name=m, mesh=i)); g["meshes"].append(dict(name=m, primitives=[dict(attributes=dict(POSITION=i * 3, NORMAL=i * 3 + 1), indices=i * 3 + 2)]))
    g["buffers"].append(dict(byteLength=len(buf))); js = json.dumps(g).encode(); js += b" " * (-len(js) % 4); (d / f"{name}_rbx.glb").write_bytes(struct.pack("<4sII", b"glTF", 2, 28 + len(js) + len(buf)) + struct.pack("<I4s", len(js), b"JSON") + js + struct.pack("<I4s", len(buf), b"BIN\0") + buf)
    (d / f"{name}_rbx.json").write_text(json.dumps({m: MATS[m.split("_")[0]] for m in R})); a = np.concatenate([x[0] for x in R.values()]); print(name, tr, "tris, size", np.round(a.max(0) - a.min(0), 1), flush=True)

if __name__ == "__main__":
    save("real_street_a", broad(3, 13, 0, 1, 4900, .33, .34, sets=3)); save("real_street_b", broad(8, 15, 0, .9, 4900, .35, .38, sets=3)); save("real_oak", broad(5, 22, 0, 1.15, 4800, 1.0, .75, clear=.24)); save("real_oak_far", broad(5, 22, 0, 1.15, 1100, 2.0, .75, True, clear=.24))
    save("real_pine", pine(2, 24, 120, 120, 1.0)); save("real_pine_far", pine(2, 24, 60, 45, 2.0, True)); save("real_bush", bush(4, 2.3, 2.4, 2600, .5))
