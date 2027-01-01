"""The BRAVE badge for the red cape: a sewn felt patch, 1.7 studs wide, read at phone size in every waist shot (test for Scaredy-Cat's s11, 2027-01-01).
Blender x, z = the person's left-right (as the viewer reads it) and up; the front looks toward -y.   blender -b -P scripts/blender/props/cape_badge.py -- <out.blend> [WORD]"""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S; from animal_kit import *
a = sys.argv[sys.argv.index("--") + 1:]; OUT, WORD = a[0], (a[1] if len(a) > 1 else "BRAVE"); R = np.random.default_rng(3); B = Build()
CREAM, RED, DEEP, THREAD = lin(250, 238, 208), lin(196, 24, 30), lin(132, 10, 18), lin(255, 250, 236); W, H, N = .86, .47, 160
th = np.arange(N) * 2 * np.pi / N; p = 2 / 3.2; edge = np.c_[np.sign(np.cos(th)) * np.abs(np.cos(th)) ** p * W, np.sign(np.sin(th)) * np.abs(np.sin(th)) ** p * H]
def quads(k, m): i, j = np.meshgrid(np.arange(k - 1), np.arange(m), indexing="ij"); i, j = i.ravel(), j.ravel(); return np.c_[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j]
def out(v, q, c0):                                                                  # faces turned away from a point inside
    n = np.cross(v[q[:, 2]] - v[q[:, 0]], v[q[:, 3]] - v[q[:, 1]]); return q if (n * (v[q].mean(1) - c0)).sum() > 0 else q[:, ::-1]
# the felt: a pillow, thick in the middle, with a nap
r = np.linspace(.02, 1, 26); puff = .05 + .085 * (1 - r ** 4); v = np.concatenate([np.c_[edge[:, 0] * k, np.full(N, -h), edge[:, 1] * k] for k, h in zip(r, puff)]); nap = S.noise(v, 24, 2) * .5 + S.noise(v, 9, 4) * .5; v[:, 1] -= .006 * nap
B.add(v, out(v, quads(26, N), np.array((0, .5, 0))), np.clip(CREAM * (1 + .07 * nap)[:, None], 0, 1))
# the rim: a fat rolled red edge, lighter where it bulges
m = 14; u = np.arange(m) * 2 * np.pi / m; d = np.roll(edge, -1, 0) - np.roll(edge, 1, 0); d /= np.linalg.norm(d, axis=1)[:, None]; nx = np.c_[d[:, 1], -d[:, 0]]; tw = 1 + .05 * np.sin(np.arange(N) * 2 * np.pi * 40 / N)
v = np.stack([np.c_[edge[:, 0] + nx[:, 0] * .085 * np.cos(x) * tw, -.055 - .075 * np.sin(x) * tw, edge[:, 1] + nx[:, 1] * .085 * np.cos(x) * tw] for x in u], 1).reshape(-1, 3)
i, j = np.meshgrid(np.arange(N), np.arange(m), indexing="ij"); i, j = i.ravel(), j.ravel(); q = np.c_[i * m + j, ((i + 1) % N) * m + j, ((i + 1) % N) * m + (j + 1) % m, i * m + (j + 1) % m]; c = np.c_[edge, edge[:, 0] * 0][:, [0, 2, 1]]; c[:, 1] = -.055
n = np.cross(v[q[:, 2]] - v[q[:, 0]], v[q[:, 3]] - v[q[:, 1]]); q = q if (n * (v[q].mean(1) - c[i])).sum() > 0 else q[:, ::-1]; B.add(v, q, np.tile(np.array([DEEP + (RED - DEEP) * (.35 + .65 * max(0, np.sin(x))) for x in u]), (N, 1)))
def stitch(x, z, dx, dz, y, l, rad, col): t = np.linspace(-1, 1, 7); B.tube(np.c_[x + dx * l * t, -y - .016 * (1 - t ** 2), z + dz * l * t], rad * np.sqrt(np.clip(1 - t ** 2, .15, 1)), col, 7)
for k in range(0, N, 5): e, t = edge[k] * .865, d[k]; stitch(e[0], e[1], t[0], t[1], .093, .024, .011, RED * .9)
# the letters: thick red felt, each sewn on by hand, so none is quite straight
x = -.70; G = []
for ch in WORD:
    cu = bpy.data.curves.new("t", "FONT"); cu.body = ch; cu.font = bpy.data.fonts.load("C:/Windows/Fonts/ariblk.ttf", check_existing=True); cu.size = .60; cu.extrude = .030; cu.bevel_depth = .012; cu.bevel_resolution = 2; cu.resolution_u = 8; o = bpy.data.objects.new("t", cu); bpy.context.scene.collection.objects.link(o)
    me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles(); V = np.array([w.co[:] for w in me.vertices]); T = np.array([t.vertices[:] for t in me.loop_triangles]); G.append((V, T))
wid = [g[0][:, 0].max() - g[0][:, 0].min() for g in G]; gap = .018; k = min(1.0, 1.40 / (sum(wid) + gap * (len(G) - 1))); x = -(sum(wid) + gap * (len(G) - 1)) * k / 2
for (V, T), w in zip(G, wid):
    hgt = V[:, 1].max() - V[:, 1].min(); q2 = (V[:, :2] - (V[:, :2].max(0) + V[:, :2].min(0)) / 2) * k; an = np.radians(R.uniform(-4, 4)); cx, cz = x + w * k / 2, R.uniform(-.018, .018); x += (w + gap) * k; X = q2[:, 0] * np.cos(an) - q2[:, 1] * np.sin(an) + cx; Z = (q2[:, 0] * np.sin(an) + q2[:, 1] * np.cos(an)) * 1.12 + cz
    P = np.c_[X, -.145 - V[:, 2], Z]; f = P[T]; nn = unit(np.cross(f[:, 1] - f[:, 0], f[:, 2] - f[:, 0])); front = V[T][:, :, 2].mean(1)
    if (nn[front > .03][:, 1] > 0).mean() > .5: f = f[:, ::-1]; nn = -nn
    col = np.where((nn[:, 1] < -.6)[:, None], lin(158, 8, 16), lin(96, 4, 10)); B.add(f.reshape(-1, 3), np.arange(len(f) * 3).reshape(-1, 3), np.repeat(col, 3, 0), np.repeat(nn, 3, 0))
B.save(OUT, "cape_badge")
