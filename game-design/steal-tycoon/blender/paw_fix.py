"""Slap paw: Meshy gave the thumb a second claw behind the real one. Smooths that claw into the thumb (thin-plate fill
from the surrounding skin) and repaints its texels with the skin colour around it; its normal-map texels go flat.
blender.exe -b -P paw_fix.py -- <SM_SlapPaw.fbx> <raw_dir>   (reads *_orig.png, writes slap_paw.png, slap_paw_normal.png, the FBX)"""
import bpy, sys, numpy as np
from mathutils import Vector
FBX, RAW = sys.argv[sys.argv.index('--') + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=FBX)
o = [x for x in bpy.data.objects if x.type == 'MESH'][0]; bpy.context.view_layer.objects.active = o; o.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); me = o.data
def load(p, raw):
    im = bpy.data.images.load(p)
    if raw: im.colorspace_settings.name = 'Non-Color'
    W, H = im.size; a = np.empty(W * H * 4, np.float32); im.pixels.foreach_get(a); return im, a.reshape(H, W, 4)
ci, C = load(RAW + '/slap_paw_orig.png', False); ni, N = load(RAW + '/slap_paw_normal_orig.png', True); H, W = C.shape[:2]
uv = np.array([l.uv[:] for l in me.uv_layers.active.data]); F = [list(p.vertices) for p in me.polygons]; L = [list(p.loop_indices) for p in me.polygons]
V = np.array([v.co[:] for v in me.vertices]); cen = np.array([V[f].mean(0) for f in F])
# vertices split along seams share a position: weld them logically
key = {}; W_ = np.array([key.setdefault(tuple(np.round(p, 5)), len(key)) for p in V]); FW = [[W_[v] for v in f] for f in F]
P = np.zeros((len(key), 3)); P[W_] = V
def samp(u): return C[int(u[1] * H) % H, int(u[0] * W) % W, :3]
ivory = [i for i in range(len(F)) if cen[i][2] > .44 and (lambda c: c[0] > .45 and c[2] > .35 and c[0] > c[2])(samp(uv[L[i]].mean(0)))]
vf = {}
for i in range(len(F)):
    for v in FW[i]: vf.setdefault(v, []).append(i)
iv = set(ivory); comps = []; seen = set()
for i in ivory:
    if i in seen: continue
    st, g = [i], []; seen.add(i)
    while st:
        a = st.pop(); g.append(a)
        for v in FW[a]:
            for b in vf[v]:
                if b in iv and b not in seen: seen.add(b); st.append(b)
    comps.append(g)
top = [g for g in comps if len(g) > 100]; top.sort(key=lambda g: cen[g][:, 0].mean())
bad, good = set(top[0]), set(top[-1]); assert bad != good
print('BAD', len(bad), cen[list(bad)].mean(0).round(3), 'GOOD', len(good), cen[list(good)].mean(0).round(3))
for _ in range(3):   # include the greenish rim, never the real claw
    vs = {v for i in bad for v in FW[i]}; bad |= {j for v in vs for j in vf[v]} - good
goodv = {v for i in good for v in FW[i]}
nb = {}
for f in FW:
    for a in f:
        for b in f:
            if a != b: nb.setdefault(a, set()).add(b)
free = [v for v in {v for i in bad for v in FW[i]} if v not in goodv and all(j in bad for j in vf[v])]
ring = set(free)
for _ in range(2): ring |= {b for v in ring for b in nb[v]}
allv = free + [v for v in ring if v not in set(free)]; ix = {v: k for k, v in enumerate(allv)}; n = len(free)
rows = [v for v in allv if all(b in ix for b in nb[v])]
Lp = np.zeros((len(rows), len(allv)))
for r, v in enumerate(rows):
    Lp[r, ix[v]] = 1
    for b in nb[v]: Lp[r, ix[b]] -= 1 / len(nb[v])
A, Bc = Lp[:, :n], Lp[:, n:]; known = np.array([P[v] for v in allv[n:]])
P[free] = np.linalg.lstsq(A, -Bc @ known, rcond=None)[0]
for v in me.vertices: v.co = P[W_[v.index]]
# colour: harmonic fill from the green skin around it
vc = {}
for i in range(len(F)):
    if i not in bad:
        for v, l in zip(FW[i], L[i]): vc.setdefault(v, []).append(samp(uv[l]))
G = np.zeros((n, n)); rhs = np.zeros((n, 3)); fi = {v: k for k, v in enumerate(free)}
for v in free:
    k = fi[v]; G[k, k] = len(nb[v])
    for b in nb[v]:
        if b in fi: G[k, fi[b]] -= 1
        elif b in vc and b not in goodv: rhs[k] += np.mean(vc[b], 0)
        else: G[k, k] -= 1
fc = np.linalg.solve(G, rhs)
def col(v): return fc[fi[v]] if v in fi else np.mean(vc[v], 0) if v in vc and v not in goodv else fc.mean(0)
for i, bleed in [(i, True) for i in bad] + [(i, False) for i in bad]:   # edge bleed first, then the exact triangles over it
    t = uv[L[i]] * [W, H]; x0, y0 = np.floor(t.min(0) - 3).astype(int); x1, y1 = np.ceil(t.max(0) + 3).astype(int)
    X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); a, b, c = t
    d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
    if abs(d) < 1e-9: continue
    w0 = ((b[1] - c[1]) * (X - c[0]) + (c[0] - b[0]) * (Y - c[1])) / d; w1 = ((c[1] - a[1]) * (X - c[0]) + (a[0] - c[0]) * (Y - c[1])) / d; w2 = 1 - w0 - w1
    tol = 2.0 * max(np.ptp(t[:, 0]), np.ptp(t[:, 1]), 1) / abs(d); tol = min(tol, .5) if bleed else 1e-6   # ~2 px bleed over the edge
    m = (w0 > -tol) & (w1 > -tol) & (w2 > -tol); yy, xx = (Y[m] - .5).astype(int) % H, (X[m] - .5).astype(int) % W
    q = np.stack([col(v) for v in FW[i]]); w = np.clip(np.stack([w0[m], w1[m], w2[m]], 1), 0, 1); C[yy, xx, :3] = w / w.sum(1, keepdims=True) @ q; N[yy, xx, :3] = (.5, .5, 1)
for im, a, p in ((ci, C, 'slap_paw.png'), (ni, N, 'slap_paw_normal.png')):
    im.pixels.foreach_set(a.ravel()); im.filepath_raw = f'{RAW}/{p}'; im.file_format = 'PNG'; im.save()
me.update(); bpy.ops.object.shade_smooth()
bpy.ops.export_scene.fbx(filepath=FBX, use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP')
print('FIXED faces', len(bad), 'moved verts', n)
