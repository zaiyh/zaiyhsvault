"""A planted window box, 4.8 wide (Scaredy-Cat s57, s60: her window from outside).   blender -b -P scripts/blender/props/window_box.py -- <out.blend>
Origin: middle of the box's back, at its rim. The box goes .75 down and .85 out (+y), plants reach .5 up, ivy hangs .9 over the front. In Studio y up, +y = +z, x mirrored."""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c, float) / 255 + .055) / 1.055) ** 2.4; rng = np.random.default_rng(4); V, F, K, n0 = [], [], [], 0
def add(v, q, c):
    global n0
    v = np.asarray(v, float); V.append(v); F.append(np.asarray(q) + n0); K.append(np.broadcast_to(c, (len(v), 3))); n0 += len(v)
def grid(nu, nv): u, w = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij"); i = np.arange(nu * nv).reshape(nu, nv); return u.ravel(), w.ravel(), np.stack((i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]), -1).reshape(-1, 4)
def both(v, q, c): add(v, q, c); add(v, q[:, ::-1], c)                                              # leaves are seen from both sides
def ball(p, r, c, sq=1.): u, w, q = grid(9, 7); a, b = u * 2 * np.pi, (w - .5) * np.pi; v = np.c_[np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b) * sq] * r + p; add(v, q, c)
def plank(x0, x1, y, z0, z1, base, face):                                                           # one board with grain and a worn lower edge; face = +1 front, 0 end
    u, w, q = grid(90 if face else 20, 9); e = np.minimum(w, 1 - w); g = .88 + .12 * np.sin(w * 31 + 2 * np.sin(u * 7) + rng.uniform(0, 6)) - .25 * np.clip(1 - e / .12, 0, 1); d = -.03 * np.clip(1 - e / .12, 0, 1) ** 2
    v = np.c_[x0 + (x1 - x0) * u, y + d, z0 + (z1 - z0) * w] if face else np.c_[x0 * np.ones_like(u) + np.sign(x0) * d, y * u, z0 + (z1 - z0) * w]; n = S.normals(v.astype("f4"), q).mean(0); want = np.array((0, 1, 0) if face else (np.sign(x0), 0, 0)); add(v, q if n @ want > 0 else q[:, ::-1], base * g[:, None])
WOOD = lin(226, 220, 206); W = 2.4
for z0, z1 in ((-.75, -.5), (-.49, -.25), (-.24, .02)): t = WOOD * rng.uniform(.86, 1.04); plank(-W, W, .85, z0, z1, t, 1); plank(-W, -W, .85, z0, z1, t, 0); plank(W, W, .85, z0, z1, t, 0)
u, w, q = grid(60, 10); v = np.c_[(u - .5) * 2 * W, w * .85, -.06 + .05 * np.sin(u * 40) * np.sin(w * 9) + .04 * np.sin(u * 13)]; add(v, q if S.normals(v.astype("f4"), q)[:, 2].mean() > 0 else q[:, ::-1], lin(70, 50, 38))
def leaf(p, yaw, tilt, L, B, c):                                                                     # a curved blade: up, over and down, a paler rib
    u, w, q = grid(7, 5); s = u * L; a = np.radians(tilt) - 1.5 * u ** 1.5; x = np.cumsum(np.r_[0, np.cos(np.radians(tilt) - 1.5 * np.linspace(0, 1, 7)[1:] ** 1.5)]) * L / 6; z = np.cumsum(np.r_[0, np.sin(np.radians(tilt) - 1.5 * np.linspace(0, 1, 7)[1:] ** 1.5)]) * L / 6
    i = np.round(u * 6).astype(int); k = (w - .5) * B * np.sin(np.pi * np.clip(u * .92 + .08, 0, 1)) ** .7; cy, sy = np.cos(yaw), np.sin(yaw); both(np.c_[p[0] + x[i] * cy - k * sy, p[1] + x[i] * sy + k * cy, p[2] + z[i] + .25 * np.abs(k)], q, c * (.72 + .4 * u - .35 * np.abs(w - .5))[:, None])
GREEN = [lin(74, 128, 62), lin(98, 152, 74), lin(58, 104, 66)]; BLOOM = [lin(244, 240, 232), lin(176, 156, 222), lin(150, 190, 236), lin(244, 190, 206)]
for i in range(150): leaf((rng.uniform(-W + .1, W - .1), rng.uniform(.12, .74), -.04), rng.uniform(0, 2 * np.pi), rng.uniform(50, 86), rng.uniform(.24, .46), rng.uniform(.07, .13), GREEN[i % 3])
for i in range(30):                                                                                  # open flowers leaning out to the light
    x = -W + .15 + (2 * W - .3) * (i + rng.uniform(.1, .9)) / 30; y, z = rng.uniform(.25, .8), rng.uniform(.2, .44); c = BLOOM[int(rng.integers(4))]; r = rng.uniform(.09, .14); n = np.array((rng.uniform(-.3, .3), .75, .6)); n /= np.linalg.norm(n); a = np.cross(n, (1, 0, 0)); a /= np.linalg.norm(a); b = np.cross(n, a); p = np.array((x, y, z))
    for k in range(6): t = k * np.pi / 3 + rng.uniform(0, .2); d = a * np.cos(t) + b * np.sin(t); e = np.cross(n, d); uu, ww, q = grid(5, 5); wid = np.sin(np.pi * np.clip(uu * .8 + .15, 0, 1)) * r * .42; both(p + np.outer(uu * r, d) + np.outer((ww - .5) * 2 * wid, e) + np.outer(.03 * np.sin(uu * np.pi), n), q, c * (.72 + .28 * uu)[:, None])
    ball(p + n * .015, r * .27, lin(236, 190, 84), .8); leaf((x, y - .05, -.03), np.pi / 2, 84, z + .05, .03, GREEN[2])
for i in range(9):                                                                                   # ivy over the rim
    x0 = -W + .3 + i * .52 + rng.uniform(-.12, .12); L = rng.uniform(.45, .95)
    for k in range(int(L / .085)): s = k * .085; leaf((x0 + .09 * np.sin(s * 7 + i) + (.05 if k % 2 else -.05), .9 + .02 * np.sin(s * 9), .04 - s), np.pi / 2 + (.9 if k % 2 else -.9), 5, .15, .13, GREEN[(i + k) % 3])
v, q, c = np.vstack(V), np.vstack(F), np.clip(np.vstack(K), 0, 1); bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new("window_box"); me.from_pydata(v.tolist(), [], q.tolist()); me.materials.append(bpy.data.materials.new("plant")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype("f4").ravel()); me.shade_smooth()
bpy.context.scene.collection.objects.link(bpy.data.objects.new("window_box", me)); print("[box]", len(v), len(q) * 2, v.min(0).round(2), v.max(0).round(2)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(sys.argv[-1]).resolve()))
