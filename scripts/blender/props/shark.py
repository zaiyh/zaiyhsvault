"""A big grinning shark to ride on (Scaredy-Cat s12): great white proportions pushed fat and friendly. Nose faces -Y, 15 studs long, belly at z -1.6. The saddle place for an R6 child is (0, -.6, 2.15), just ahead of the back fin.
Store sharks tried 2026-12-30 and turned down: 11090487, 12208521433, 7099452736.   blender -b -P scripts/blender/props/shark.py -- <out.blend>"""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c) / 255 + .055) / 1.055) ** 2.4
f = S.Field((-5.6, -7.6, -3.4), (5.6, 9.4, 5.4), .1)
# body: fat in front, thin at the tail
P = [(0, -5.6, .35), (0, -4.2, .35), (0, -2.2, .3), (0, .2, .25), (0, 2.6, .3), (0, 4.8, .5), (0, 6.6, .8)]; Rr = [.95, 1.65, 2.1, 2.0, 1.45, .85, .42]
f.path(P, Rr, .35); f.ell((0, -5.9, .75), (1.05, 1.25, .75), .5); f.ell((0, -3.6, -.55), (1.75, 2.0, 1.0), .5)
def fin(a, b, w0, w1, th, k=.22):                                             # a flat blade: a row of thin ellipsoids from root to tip
    a, b = np.array(a, float), np.array(b, float)
    for t in np.linspace(0, 1, 9): c = a + (b - a) * t; w = w0 + (w1 - w0) * t; f.ell(tuple(c), (max(th * (1 - .5 * t), .13) if abs(b[0] - a[0]) < .1 else .55, w, max(th * (1 - .5 * t), .13) if abs(b[0] - a[0]) > .1 else .55), k)
fin((0, 1.5, 1.9), (0, 3.0, 4.5), 1.35, .3, .26); fin((1.5, -1.4, -.5), (4.6, 1.0, -1.5), 1.15, .32, .24); fin((0, 6.7, .9), (0, 8.6, 3.9), .75, .28, .22); fin((0, 6.7, .8), (0, 8.0, -1.5), .65, .26, .22); fin((.7, 3.7, -.4), (1.7, 4.7, -1.1), .5, .2, .16)
f.ell((0, -5.35, -.55), (1.5, 1.35, .52), .12, cut=True); f.ell((1.05, -4.7, -.28), (.55, .9, .42), .15, cut=True)   # the grin, corners turned up
for i in range(3): f.ell((2.02, -2.5 + i * .5, .35), (.3, .07, .85), .06, cut=True)                                   # gills
v, q = f.mesh(); v = S.smooth(q, v.astype("f8"), 3); n = S.normals(v.astype("f4"), q); x, y, z = v.T
GREY, DARK, BELLY, PINK = lin(92, 132, 160), lin(58, 92, 120), lin(238, 242, 240), lin(196, 92, 104)
line = -.05 + .22 * np.sin(y * 1.1) + .1 * S.noise(v, 1.6); u = np.clip((z - line) / .22 + .5, 0, 1)[:, None]; back = GREY + (DARK - GREY) * np.clip((z - .9) / 1.7, 0, 1)[:, None]; col = BELLY + (back - BELLY) * u
m = (((x / 1.62) ** 2 + ((y + 5.35) / 1.47) ** 2 + ((z + .55) / .62) ** 2) < 1) | ((((np.abs(x) - 1.05) / .63) ** 2 + ((y + 4.7) / .98) ** 2 + ((z + .28) / .5) ** 2) < 1); col[m] = PINK
g = (np.abs(np.abs(x) - 1.95) < .35) & (np.abs(z - .35) < .9) & (np.min([np.abs(y + 2.5 - i * .5) for i in range(3)], 0) < .1); col[g] = DARK * .7
bpy.ops.wm.read_factory_settings(use_empty=True); mat = bpy.data.materials.new("skin"); V, F, Cc = [v], [q], [col]; o = len(v)
def add(vv, ff, c): global o; V.append(np.array(vv, float)); F.append(np.array(ff) + o); Cc.append(np.tile(c, (len(vv), 1))); o += len(vv)
def ball(c, r, colr, nu=14, nv=9):
    vv = [(c[0] + r[0] * np.sin(a) * np.cos(b), c[1] + r[1] * np.sin(a) * np.sin(b), c[2] + r[2] * np.cos(a)) for a in np.linspace(.02, np.pi - .02, nv) for b in np.arange(nu) * 2 * np.pi / nu]
    add(vv, [(i * nu + j, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu, i * nu + (j + 1) % nu) for i in range(nv - 1) for j in range(nu)], colr)
for s in (1, -1):
    ball((s * 1.32, -5.35, 1.02), (.3, .34, .38), lin(250, 250, 248)); ball((s * 1.46, -5.52, 1.02), (.2, .22, .26), lin(22, 24, 30)); ball((s * 1.55, -5.72, 1.14), (.07, .07, .08), lin(255, 255, 255))
W = lin(252, 250, 240)                                                         # teeth: two rows of wedges round the jaw
for row, zz, d in ((0, -.16, -1), (1, -.98, 1)):
    for k in range(13):
        a = np.pi * (.06 + .88 * k / 12); cx, cy = (1.3 if row == 0 else 1.2) * np.cos(a), (-5.15 - .98 * np.sin(a)) if row == 0 else (-4.6 - .5 * np.sin(a)); t = np.array((-np.sin(a), np.cos(a) * -.9, 0)); nrm = np.array((np.cos(a), -np.sin(a), 0)); h = .4 if row == 0 else .32
        c = np.array((cx, cy, zz)); tip = c + (0, 0, d * h) - nrm * .05; b = [c + t * .15 + nrm * .06, c - t * .15 + nrm * .06, c - t * .15 - nrm * .08, c + t * .15 - nrm * .08]; ff = [(0, 1, 4, 4), (1, 2, 4, 4), (2, 3, 4, 4), (3, 0, 4, 4)]
        add(b + [tip], ff if d < 0 else [x_[::-1] for x_ in ff], W)
v, col = np.vstack(V), np.vstack(Cc); me = bpy.data.meshes.new("shark"); me.from_pydata(v.tolist(), [], [tuple(dict.fromkeys(t)) for t in np.vstack(F).tolist()]); me.materials.append(mat); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[np.clip(col, 0, 1), np.ones(len(col))].astype("f4").ravel()); me.shade_smooth()
bpy.context.scene.collection.objects.link(bpy.data.objects.new("shark", me)); print("[shark]", len(v), "verts", v.min(0).round(1), v.max(0).round(1)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(sys.argv[-1]).resolve()))
