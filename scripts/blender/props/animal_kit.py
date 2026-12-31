"""What the animals share (Scaredy-Cat detail pass, 2026-12-31): skins out of sculpt.Field, tapered locks of hair or feathers, tubes, balls, and one painted mesh at the end. Runs in Blender's Python.
The mesh keeps its own soft normals in "Nrm" (hair leans on the skin under it, so a coat shades as one shape); to_studio.py and animal_view.py read them."""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c) / 255 + .055) / 1.055) ** 2.4
unit = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)
mix = lambda a, b, t: a + (b - a) * np.clip(np.asarray(t), 0, 1)[..., None]
near = lambda v, c, r: np.clip(1 - np.linalg.norm((v - np.array(c, float)) / np.array(r, float), axis=-1), 0, 1)          # 1 in the middle of an ellipsoid, 0 at its edge
step = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def arc(P, m):                                                               # a smooth line of m points through P
    P = np.array(P, float); t = np.linspace(0, len(P) - 1, m); i = np.clip(t.astype(int), 0, len(P) - 2); u = (t - i)[:, None]; g = lambda j: P[np.clip(j, 0, len(P) - 1)]; a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
    return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3)
def dist_line(v, L): return np.min(np.stack([np.linalg.norm(v - (a + np.clip((v - a) @ (b - a) / ((b - a) @ (b - a) + 1e-9), 0, 1)[:, None] * (b - a)), axis=1) for a, b in zip(L[:-1], L[1:])]), 0)
class Build:
    def __init__(s): s.V, s.F, s.N, s.C, s.M, s.o, s.mat = [], [], [], [], [], 0, 0                    # mat: which material the next pieces get
    def add(s, v, q, c, n=None):
        q = np.asarray(q); q = np.c_[q, q[:, -1:]] if q.shape[1] == 3 else q; v = np.asarray(v, "f8"); n = S.normals(v.astype("f4"), q) if n is None else n
        s.V.append(v); s.F.append(q + s.o); s.N.append(n); s.C.append(np.broadcast_to(c, (len(v), 3))); s.M.append(np.full(len(q), s.mat, 'i4')); s.o += len(v)
    def skin(s, f, col, k=2, push=None):                                     # push(v) -> how far the surface comes out: folds, pores, short fur
        v, q = f.mesh(); q = np.asarray(q); q = np.c_[q, q[:, -1:]] if q.shape[1] == 3 else q; v = S.smooth(q, v.astype("f8"), k); n = S.normals(v.astype("f4"), q)
        if push is not None: v = v + n * push(v)[:, None]; n = S.normals(v.astype("f4"), q)
        s.add(v, q, col(v) if callable(col) else col, n); return v, n
    def tube(s, p, r, c, m=8):
        p = np.array(p, float); r = np.broadcast_to(r, len(p)); t = unit(np.gradient(p, axis=0)); u = unit(np.cross(t, (.13, .97, .21))); w = np.cross(t, u); a = np.arange(m) * 2 * np.pi / m; n = np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * w[:, None]
        v = (p[:, None] + r[:, None, None] * n).reshape(-1, 3); k = len(p); q = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(k - 1) for j in range(m)] + [(0, (m - j) % m, (m - j - 1) % m) + ((m - j - 1) % m,) for j in range(1, m - 1)] + [((k - 1) * m, (k - 1) * m + j, (k - 1) * m + j + 1, (k - 1) * m + j + 1) for j in range(1, m - 1)]
        s.add(v, q, c, n.reshape(-1, 3))
    def ball(s, c, r, col, nu=16, nv=10):
        a, b = np.meshgrid(np.linspace(.02, np.pi - .02, nv), np.arange(nu) * 2 * np.pi / nu, indexing="ij"); d = np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)], -1).reshape(-1, 3)
        s.add(np.array(c) + d * r, [(i * nu + j, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu, i * nu + (j + 1) % nu) for i in range(nv - 1) for j in range(nu)], col, unit(d / np.array(r)))
    def locks(s, L, base, wide, thick, root, tip, seg=7, m=6, lean=.55, shape=None, ridge=0):
        """N tapered locks. L: N x k x 3 lines; base: N x 3 normals of the skin under them; wide, thick: N; root, tip: N x 3 colours; shape(t): width along the lock."""
        L, base = np.asarray(L, float), unit(np.asarray(base, float)); N = len(L); P = np.stack([arc(l, seg + 1) for l in L]); t = np.linspace(0, 1, seg + 1); g = unit(np.gradient(P, axis=1)); side = unit(np.cross(g, base[:, None])); up = unit(np.cross(side, g))
        w = (shape(t) if shape else np.interp(t, (0, .25, .6, .85, 1), (.6, 1, .85, .45, .03)))[None, :, None, None]; a = np.arange(m) * 2 * np.pi / m; ca, sa = np.cos(a)[None, None, :, None], np.sin(a)[None, None, :, None]
        W, H = np.broadcast_to(wide, N)[:, None, None, None] / 2, np.broadcast_to(thick, N)[:, None, None, None] / 2; v = P[:, :, None] + side[:, :, None] * ca * W * w + up[:, :, None] * sa * H * np.sqrt(w)
        n = unit(unit(side[:, :, None] * ca * H + up[:, :, None] * sa * W) * (1 - lean) + base[:, None, None] * lean); u = np.broadcast_to(t[None, :, None], v.shape[:3]); c = mix(np.asarray(root)[:, None, None], np.asarray(tip)[:, None, None], u) * (1 - ridge * (np.abs(ca[..., 0]) > .9))[..., None]
        i, j = np.meshgrid(np.arange(seg), np.arange(m), indexing="ij"); q = np.stack([i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m], -1).reshape(-1, 4); k = (seg + 1) * m
        v = v.reshape(-1, 3); f0 = q; d = np.cross(v[f0[:, 2]] - v[f0[:, 0]], v[f0[:, 3]] - v[f0[:, 1]]); mid = P[0][f0[:, 0] // m]; q = q if ((v[f0].mean(1) - mid) * d).sum() > 0 else q[:, ::-1]
        s.add(v, (q[None] + (np.arange(N) * k)[:, None, None]).reshape(-1, 4), c.reshape(-1, 3), n.reshape(-1, 3))
    def save(s, path, name, *mats):
        v, c, n, F = np.vstack(s.V), np.clip(np.vstack(s.C), 0, 1), unit(np.vstack(s.N).astype("f8")), np.vstack(s.F); bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], [tuple(dict.fromkeys(t)) for t in F.tolist()]); [me.materials.append(bpy.data.materials.new(m)) for m in mats or ('skin',)]; me.polygons.foreach_set('material_index', np.concatenate(s.M))
        me.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[c, np.ones(len(c))].astype("f4").ravel()); me.attributes.new("Nrm", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", n.astype("f4").ravel()); me.shade_smooth()
        bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me)); tri = int((F[:, 2] != F[:, 3]).sum() + len(F)); print("[animal]", name, len(v), "verts", tri, "tris", v.min(0).round(2), v.max(0).round(2)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(path).resolve()))
        s.__init__()
