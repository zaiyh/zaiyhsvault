"""Do two parts of a model share the same texture spot? blender.exe -b -P uv_overlap.py -- <model.fbx> [more.fbx ...]
Prints OVERLAP <file> <% of used texels covered by 2+ faces> and the height (0-1) of the faces involved. Healthy = under 0.5%."""
import bpy, os, sys
import numpy as np
R = 2048
for f in sys.argv[sys.argv.index('--') + 1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f); o = [o for o in bpy.data.objects if o.type == 'MESH'][0]
    q = np.empty(len(o.data.loops) * 2, 'f4'); o.data.uv_layers.active.data.foreach_get('uv', q); q = q.reshape(-1, 3, 2) * R - .5
    v = np.array([o.matrix_world @ p.co for p in o.data.vertices]); z = (v[:, 2] - v[:, 2].min()) / np.ptp(v[:, 2]); fz = np.array([z[list(p.vertices)].mean() for p in o.data.polygons]); fx = np.array([v[list(p.vertices), 0].mean() for p in o.data.polygons]) / np.ptp(v[:, 2])
    own = np.full((R, R), -1); cnt = np.zeros((R, R), 'i2'); hit = {}
    for i, (a, b, d) in enumerate(q):
        x0, y0 = np.maximum(np.floor(np.minimum(np.minimum(a, b), d)).astype(int), 0); x1, y1 = np.minimum(np.ceil(np.maximum(np.maximum(a, b), d)).astype(int), R - 1); X, Y = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
        den = (b[1] - d[1]) * (a[0] - d[0]) + (d[0] - b[0]) * (a[1] - d[1])
        if abs(den) < 1e-9: continue
        u = ((b[1] - d[1]) * (X - d[0]) + (d[0] - b[0]) * (Y - d[1])) / den; w = ((d[1] - a[1]) * (X - d[0]) + (a[0] - d[0]) * (Y - d[1])) / den; k = (u > 1e-3) & (w > 1e-3) & (u + w < 1 - 1e-3); X, Y = X[k], Y[k]
        for j in own[Y, X][own[Y, X] >= 0]: hit[(j, i)] = hit.get((j, i), 0) + 1
        own[Y, X] = i; cnt[Y, X] += 1
    top = sorted(hit.items(), key=lambda t: -t[1])[:6]
    print('OVERLAP', os.path.basename(f), '%.2f%%' % (100 * (cnt > 1).sum() / (cnt > 0).sum()), 'texels', int((cnt > 1).sum()), 'pairs', len(hit), [(round(float(fx[a]), 2), round(float(fz[a]), 2), round(float(fx[b]), 2), round(float(fz[b]), 2), n) for (a, b), n in top], flush=True)
