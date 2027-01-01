"""A child's sandcastle (Scaredy-Cat s63, s89): four bucket towers and a taller one on a patted mound, fluted like the bucket, a few shells, a paper flag.   blender -b -P scripts/blender/props/sandcastle.py -- <out.blend>
About 2.6 across, 1.5 high, stands on z = 0, its door looks to +y. In Studio y up, +y = +z, x mirrored."""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c, float) / 255 + .055) / 1.055) ** 2.4; R = np.random.default_rng(4); P = R.uniform(0, 6.3, (9, 2)); K = R.uniform(4, 17, (9, 2)) * R.choice([-1, 1], (9, 2))
def grit(x, y): return sum(np.sin(K[i, 0] * x + P[i, 0]) * np.sin(K[i, 1] * y + P[i, 1]) for i in range(9)) / 9
def grid(nu, nv): u, w = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij"); i = np.arange(nu * nv).reshape(nu, nv); return u.ravel(), w.ravel(), np.stack((i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]), -1).reshape(-1, 4)
DRY, WET, DARK = lin(232, 200, 142), lin(190, 150, 98), lin(92, 66, 42); parts = []
def add(v, q, c, mid): n = S.normals(v.astype("f4"), q); parts.append((v, q if ((v - mid) * n).sum(1).mean() > 0 else q[:, ::-1], c))
ground = lambda x, y: .2 * np.clip(1 - (np.hypot(x, y) / 1.32) ** 4, 0, 1) ** .6
u, w, q = grid(110, 110); x, y = (u - .5) * 2.8, (w - .5) * 2.8; z = ground(x, y) + .025 * grit(x * 1.6, y * 1.6) * (ground(x, y) > .01) - .03; moat = np.exp(-((np.hypot(x, y) - 1.2) / .07) ** 2); add(np.c_[x, y, z - .03 * moat], q, DRY * (.9 + .1 * grit(x * 4, y * 4))[:, None] * (1 - .25 * moat)[:, None], np.array((0, 0, -3.)))
def tower(cx, cy, r, h, door=False):                                       # up the outside, over the battlements, down inside, to the middle
    u, w, q = grid(97, 60); a = u * 2 * np.pi; n = 6; cr = np.clip(4 * np.sin(a * n), -1, 1) * .5 + .5; up = np.clip(w / .62, 0, 1); top = np.clip((w - .62) / .1, 0, 1); dn = np.clip((w - .72) / .1, 0, 1); mid = np.clip((w - .82) / .18, 0, 1)
    rr = r * (1.14 - .2 * up) * (1 + .035 * np.sin(a * 12) * (up > .08) * (up < .8)) + .03 * (np.abs(up - .86) < .05) - .07 * top; rr = np.where(w > .82, rr * (1 - mid), rr); z = h * up + (.11 * cr) * np.clip((up - .9) / .1, 0, 1) - (.02 + .11 * cr) * dn
    x, y = np.sin(a) * rr, np.cos(a) * rr; g = .012 * grit(x * 7 + cx * 3, z * 9 + cy * 5); x, y = x * (1 + g / r), y * (1 + g / r); c = (WET + (DRY - WET) * np.clip(up * 1.3, 0, 1)[:, None]) * (.88 + .12 * np.sin(a * 12) + .12 * grit(x * 9, z * 11))[:, None]; c = np.where((w > .74)[:, None], c * .72, c)
    f = np.abs(((a + np.pi) % (2 * np.pi)) - np.pi) * r; hole = (f < .075) & (z > h * .62) & (z < h * .78) & (w < .6)
    if door: hole |= (f < .13 - .1 * np.clip((z - .3) / .12, 0, 1)) & (z < .42) & (w < .6)
    add(np.c_[x + cx, y + cy, z + .12], q, np.where(hole[:, None], DARK, c), np.c_[0 * x + cx, 0 * x + cy, np.minimum(z, h * .9)])
T = [(-.66, .55, .24, .56), (.66, .55, .24, .5), (-.6, -.6, .24, .54), (.62, -.58, .24, .58)]
for t in T: tower(*t)
tower(0, .05, .4, .98, True)
for (ax, ay, *_), (bx, by, *_) in ((T[0], T[1]), (T[1], T[3]), (T[3], T[2]), (T[2], T[0])):        # low walls, patted, notched on top
    u, w, q = grid(60, 24); s = (w - .5) * 2; d = np.array((bx - ax, by - ay)); L = np.hypot(*d); d = d / L; n = np.array((-d[1], d[0])); hh = .3 + .07 * np.clip(4 * np.sin(u * L * 15), -1, 1); z = hh * np.clip((1 - np.abs(s)) * 2.6, 0, 1) ** .7; off = s * .13; x, y = ax + d[0] * u * L + n[0] * off, ay + d[1] * u * L + n[1] * off; z = z + .012 * grit(x * 8, y * 8); add(np.c_[x, y, z + .1], q, (WET * .4 + DRY * .6) * (.9 + .14 * grit(x * 9, y * 9))[:, None], np.c_[x - n[0] * off, y - n[1] * off, 0 * x - .2])
for i in range(9):                                                         # shells pressed in: little fans, cream and pink
    u, w, q = grid(25, 9); a = (u - .5) * 2.5; an = R.uniform(-1.3, 1.3) if i else .5; rad = 1.02 + .1 * R.uniform(-1, 1); cx, cy = np.sin(an) * rad, np.cos(an) * rad; k = R.uniform(.09, .14); x, y = np.sin(a) * w * k, np.cos(a) * w * k; z = .035 * np.sin(w * np.pi * .8) + .008 * np.cos(a * 14) * w; t = R.uniform(0, 6.3); add(np.c_[cx + x * np.cos(t) - y * np.sin(t), cy + x * np.sin(t) + y * np.cos(t), z + ground(cx, cy) - .01], q, (lin(250, 236, 220) if i % 2 else lin(240, 186, 176)) * (.84 + .16 * np.cos(a * 14))[:, None], np.array((cx, cy, -2.)))
u, w, q = grid(9, 14); a = u * 2 * np.pi; add(np.c_[.014 * np.sin(a), .05 + .014 * np.cos(a), .95 + w * .62], q, np.broadcast_to(lin(214, 180, 130), (len(u), 3)), np.c_[0 * u, 0 * u + .05, .95 + w * .62])
u, w, q = grid(26, 14); x = .012 + u * .36; fl = np.c_[x, .05 + .035 * np.sin(u * 7), 1.43 + (w - .5) * .25 * (1 - u) + .02 * np.sin(u * 5)]; c = np.broadcast_to(lin(96, 168, 214), (len(u), 3)); parts += [(fl, q, c), (fl - (0, .004, 0), q[:, ::-1], c)]
V, F, C, o = [], [], [], 0
for v, q, c in parts: V.append(v); F.append(q + o); C.append(c); o += len(v)
v, q, c = np.vstack(V), np.vstack(F), np.clip(np.vstack(C), 0, 1); assert np.isfinite(v).all(); bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new("sandcastle"); me.from_pydata(v.tolist(), [], q.tolist()); me.materials.append(bpy.data.materials.new("sand")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype("f4").ravel()); me.shade_smooth()
bpy.context.scene.collection.objects.link(bpy.data.objects.new("sandcastle", me)); print("[sandcastle]", len(v), "verts", v.min(0).round(2), v.max(0).round(2)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(sys.argv[-1]).resolve()))
