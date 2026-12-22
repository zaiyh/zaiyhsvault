"""Few, large UV pieces for a decimated mesh. smart_project leaves thousands of slivers a few pixels wide, and in game their neighbours'
colours leak into them (blue specks in Voltjaw's fur, 2026-12-21). Here every small piece is merged into its neighbour, unwrapped again,
and any piece that folds or overlaps goes back to its smart_project pieces. layout(o, gap) writes the active UV layer of o (triangles only)."""
import bpy, math
import numpy as np


def get(o): q = np.empty(len(o.data.loops) * 2, 'f4'); o.data.uv_layers.active.data.foreach_get('uv', q); return q.reshape(-1, 3, 2)
def put(o, q): o.data.uv_layers.active.data.foreach_set('uv', q.astype('f4').ravel()); o.data.update()


def edit(*ops):
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT')
    for f in ops: f()
    bpy.ops.object.mode_set(mode='OBJECT')


def root(p, a):
    while p[a] != a: p[a] = p[p[a]]; a = p[a]
    return a


def signed(t): return .5 * ((t[:, 1, 0] - t[:, 0, 0]) * (t[:, 2, 1] - t[:, 0, 1]) - (t[:, 2, 0] - t[:, 0, 0]) * (t[:, 1, 1] - t[:, 0, 1]))


def split(tri, faces, near, cell):
    """smart_project can lay a front layer over the layer behind it when they join somewhere (Valerie's wing on her hair, 2026-12-22): both then
    share texels. Grows pieces face by face; a face that would cover its own piece starts another one. Returns {face: piece number}."""
    left = set(faces); out = {}; n = 0
    def cells(f):
        t = tri[f] / cell; x0, y0 = np.floor(t.min(0)).astype(int); x1, y1 = np.ceil(t.max(0)).astype(int); gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); P = np.stack([gx.ravel(), gy.ravel()], 1) + .5
        e = np.stack([(v[0] - u[0]) * (P[:, 1] - u[1]) - (v[1] - u[1]) * (P[:, 0] - u[0]) for u, v in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))]); return [tuple(c) for c in (P[(e > 0).all(0) | (e < 0).all(0)] - .5).astype(int)]
    C = {f: cells(f) for f in faces}
    while left:
        go = [max(left, key=lambda f: len(C[f]))]; seen = set(go); used = set()
        while go:
            f = go.pop(0)
            if sum(c in used for c in C[f]) > .03 * len(C[f]): continue
            used.update(C[f]); out[f] = n; left.discard(f)
            for g in near.get(f, ()):
                if g in left and g not in seen: seen.add(g); go.append(g)
        n += 1
    return out


def covered(q, R=2048):
    """Faces that share texels with an earlier face: {face: shared texels}. The smaller face of each pair is the one named."""
    t = q * R - .5; ar = abs(signed(t)); own = np.full((R, R), -1); out = {}
    for f in np.argsort(-ar):
        a, b, c = t[f]; x0, y0 = np.maximum(np.floor(t[f].min(0)).astype(int), 0); x1, y1 = np.minimum(np.ceil(t[f].max(0)).astype(int), R - 1); X, Y = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
        e = [(v[0] - u[0]) * (Y - u[1]) - (v[1] - u[1]) * (X - u[0]) for u, v in ((a, b), (b, c), (c, a))]; k = ((e[0] > 0) & (e[1] > 0) & (e[2] > 0)) | ((e[0] < 0) & (e[1] < 0) & (e[2] < 0)); X, Y = X[k], Y[k]; w = int((own[Y, X] >= 0).sum())
        if w > 1: out[int(f)] = w
        else: own[Y, X] = f
    return out


def layout(o, gap=0.003, small=0.0008, angle=66):
    m = o.data; n = len(m.polygons); assert len(m.loops) == n * 3
    edit(lambda: bpy.ops.uv.smart_project(angle_limit=math.radians(angle), island_margin=0.0), lambda: bpy.ops.uv.average_islands_scale())
    first = get(o); V = np.empty(n * 3, int); m.loops.foreach_get('vertex_index', V); V = V.reshape(-1, 3); LE = np.empty(n * 3, int); m.loops.foreach_get('edge_index', LE); LE = LE.reshape(-1, 3)
    ar = np.empty(n); m.polygons.foreach_get('area', ar); nor = np.empty(n * 3); m.polygons.foreach_get('normal', nor); nor = nor.reshape(-1, 3)
    co = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    by = {}
    for f in range(n):
        for k in range(3): by.setdefault(LE[f, k], []).append((f, k))
    p = list(range(n)); link = []; near = {}
    for e, w in by.items():
        if len(w) != 2: continue
        (f, k), (g, j) = w; a, b = first[f, k], first[f, (k + 1) % 3]; c, d = first[g, j], first[g, (j + 1) % 3]
        if V[f, k] != V[g, j]: c, d = d, c
        if abs(a - c).max() + abs(b - d).max() < 1e-5: p[root(p, f)] = root(p, g); near.setdefault(f, []).append(g); near.setdefault(g, []).append(f)
        else: link.append((f, g, float(np.linalg.norm(co[V[f, k]] - co[V[f, (k + 1) % 3]]))))
    base = np.array([root(p, f) for f in range(n)]); A = {}; N = {}; nb = {}
    for f in range(n): r = base[f]; A[r] = A.get(r, 0) + ar[f]; N[r] = N.get(r, 0) + nor[f] * ar[f]
    for f, g, l in link:
        a, b = base[f], base[g]
        if a != b: nb.setdefault(a, {}); nb.setdefault(b, {}); nb[a][b] = nb[a].get(b, 0) + l; nb[b][a] = nb[b].get(a, 0) + l
    lim = small * ar.sum(); own = {r: r for r in A}; import heapq; h = [(v, r) for r, v in A.items()]; heapq.heapify(h)
    while h:
        v, r = heapq.heappop(h)
        if own[r] != r or v != A[r]: continue
        if v > lim: break
        c = nb.get(r)
        if not c: continue
        u = lambda x: x / (np.linalg.norm(x) + 1e-12)
        t = max(c, key=lambda q: c[q] * (1.15 + float(u(N[r]) @ u(N[q])))); own[r] = t; A[t] += A[r]; N[t] = N[t] + N[r]
        for q, l in c.items():
            nb[q].pop(r, None)
            if q != t: nb[t][q] = nb[t].get(q, 0) + l; nb[q][t] = nb[t][q]
        heapq.heappush(h, (A[t], t))
    ch = np.array([root(own, r) for r in base]); seam = np.zeros(len(m.edges), bool)
    for e, w in by.items(): seam[e] = len(w) != 2 or ch[w[0][0]] != ch[w[1][0]]
    m.edges.foreach_set('use_seam', seam); edit(lambda: bpy.ops.uv.unwrap(method='MINIMUM_STRETCH', fill_holes=True, iterations=20, margin=0.0), lambda: bpy.ops.uv.average_islands_scale())
    q = get(o); s = signed(q); ids, ix = np.unique(ch, return_inverse=True); W = np.bincount(ix, abs(s)); D = np.bincount(ix, ar)
    fold = (W - abs(np.bincount(ix, s))) / (W + 1e-12); k = np.median(W / D); st = abs(np.log(np.maximum(abs(s), 1e-12) / (ar * k + 1e-15))); worst = np.bincount(ix, ar * (st > math.log(2.5))) / D
    # a piece that lies over itself: rasterise it and compare the covered cells with its area
    lap = np.zeros(len(ids))
    for i in range(len(ids)):
        if fold[i] > .002 or worst[i] > .12: continue   # bad already; a piece the unwrap couldn't solve would need a giant grid
        t = q[ix == i]; lo = t.reshape(-1, 2).min(0); cell = math.sqrt(W[i] + 1e-12) / 60; cov = {}
        if (np.ptp(t.reshape(-1, 2), axis=0) / cell).prod() > 1e6: lap[i] = 1; continue
        for a, b, c in t:
            x0, y0 = np.floor((np.minimum(np.minimum(a, b), c) - lo) / cell).astype(int); x1, y1 = np.ceil((np.maximum(np.maximum(a, b), c) - lo) / cell).astype(int)
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); P = np.stack([gx.ravel() + .5, gy.ravel() + .5], 1) * cell + lo
            f = lambda u, v: (v[0] - u[0]) * (P[:, 1] - u[1]) - (v[1] - u[1]) * (P[:, 0] - u[0]); e0, e1, e2 = f(a, b), f(b, c), f(c, a)
            for z in np.nonzero(((e0 >= 0) & (e1 >= 0) & (e2 >= 0)) | ((e0 <= 0) & (e1 <= 0) & (e2 <= 0)))[0]: key = (gx.ravel()[z], gy.ravel()[z]); cov[key] = cov.get(key, 0) + 1
        lap[i] = sum(1 for v in cov.values() if v > 1) / max(1, len(cov))
    bad = (fold > .002) | (worst > .12) | (lap > .002); back = bad[ix]
    sc = math.sqrt(k / (abs(signed(first)).sum() / ar.sum())); q[back] = first[back] * sc + 50; cell = math.sqrt(abs(signed(first)).sum() / 2e6); cut = 0
    for r in np.unique(base[back]):
        w = split(first, np.nonzero(base == r)[0].tolist(), near, cell); cut += max(w.values())
        for f, i in w.items(): q[f] += (i * 7, 0)
    put(o, q)
    edit(lambda: bpy.ops.uv.average_islands_scale(), lambda: bpy.ops.uv.pack_islands(rotate=True, scale=True, shape_method='CONCAVE', margin_method='FRACTION', margin=gap))
    laps = []
    for _ in range(3):   # whatever still covers something else becomes its own little piece
        z = get(o); c = covered(z); laps.append((len(c), sum(c.values())))
        if len(c) < 20: break
        for i, f in enumerate(c): z[f] += (3 + i % 50 * 2, 3 + i // 50 * 2)
        put(o, z); edit(lambda: bpy.ops.uv.pack_islands(rotate=True, scale=True, shape_method='CONCAVE', margin_method='FRACTION', margin=gap * .5))
    z = get(o); return dict(laps=laps, smart=len(A), charts=len(ids), bad=int(bad.sum()), cut=cut, back=round(100 * ar[back].sum() / ar.sum(), 1), used=round(float(abs(signed(z)).sum()), 3))
