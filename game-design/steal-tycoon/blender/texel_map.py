"""Where every texture pixel sits on a finished monster, so details Meshy lost (a crack, an eye) can be painted back in the right place.
blender.exe -b -P texel_map.py -- <model.fbx> <out.npz> [size]    -> pos (heights, feet at 0, front -Y), nrm, hit (True = used pixel); row 0 = top of the picture"""
import bpy, sys
import numpy as np
f, out, *r = sys.argv[sys.argv.index('--') + 1:]; R = int(r[0]) if r else 2048
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f)
for o in bpy.data.objects:
    if o.type == 'ARMATURE': o.data.pose_position = 'REST'
bpy.context.view_layer.update(); me = [o for o in bpy.data.objects if o.type == 'MESH'][0]; m = me.data; m.calc_loop_triangles()
V = np.array([me.matrix_world @ v.co for v in m.vertices]); H = V[:, 2].max(); V /= H
T = np.empty(len(m.loop_triangles) * 3, 'i4'); m.loop_triangles.foreach_get('loops', T); T = T.reshape(-1, 3)
lv = np.empty(len(m.loops), 'i4'); m.loops.foreach_get('vertex_index', lv); uv = np.empty(len(m.loops) * 2, 'f4'); m.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2) * R
pos = np.zeros((R, R, 3), 'f4'); nrm = np.zeros((R, R, 3), 'f4'); hit = np.zeros((R, R), bool)
for t in T:
    p = uv[t]; q = V[lv[t]]; n = np.cross(q[1] - q[0], q[2] - q[0]); L = np.linalg.norm(n)
    x0, y0 = np.floor(p.min(0) - 1).astype(int).clip(0, R - 1); x1, y1 = np.ceil(p.max(0) + 1).astype(int).clip(0, R - 1)
    X, Y = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5); a, b, c = p; d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
    if abs(d) < 1e-9 or L == 0: continue
    w1 = ((X - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (Y - a[1])) / d; w2 = ((b[0] - a[0]) * (Y - a[1]) - (X - a[0]) * (b[1] - a[1])) / d; w0 = 1 - w1 - w2
    k = (w0 > -.02) & (w1 > -.02) & (w2 > -.02); yy, xx = np.nonzero(k); yy += y0; xx += x0
    pos[yy, xx] = w0[k][:, None] * q[0] + w1[k][:, None] * q[1] + w2[k][:, None] * q[2]; nrm[yy, xx] = n / L; hit[yy, xx] = True
np.savez_compressed(out, pos=pos[::-1], nrm=nrm[::-1], hit=hit[::-1]); print('MAP', round(float(hit.mean()), 3), 'H', round(float(H), 3), 'min', V.min(0).round(2), 'max', V.max(0).round(2))
