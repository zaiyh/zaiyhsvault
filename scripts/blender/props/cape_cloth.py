"""The red cape off the shoulders (Scaredy-Cat). cape_lap: heaped over a sitting child's knees, about 2.6 wide, tag at the collar. cape_tag: the close-up, a 6 x 8 patch of the collar with a sewn cream tag and WREN in wobbly wax crayon.
Both face -Y / up. After zaiyh's rule on story props: cloth is one skin with real folds, never stacked parts.   blender -b -P scripts/blender/props/cape_cloth.py -- <lap.blend> <tag.blend> <curtain.blend>
curtain_blow: a curtain 2.6 wide hung from y 0, blown 3 studs into the room by an open window."""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c) / 255 + .055) / 1.055) ** 2.4; RED, DEEP, CREAM, SHADE, STITCH = lin(206, 28, 36), lin(120, 8, 20), lin(250, 243, 224), lin(222, 208, 178), lin(226, 74, 74)
def grid(nu, nv): u, w = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij"); i = np.arange(nu * nv).reshape(nu, nv); q = np.stack((i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]), -1).reshape(-1, 4); return u.ravel(), w.ravel(), q
def save(path, name, parts):
    V, F, Cc, o = [], [], [], 0
    for v, q, c in parts: V.append(v); F.append(q + o); Cc.append(np.broadcast_to(c, (len(v), 3))); o += len(v)
    v, q, c = np.vstack(V), np.vstack(F), np.clip(np.vstack(Cc), 0, 1); bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], q.tolist()); me.materials.append(bpy.data.materials.new("cloth")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype("f4").ravel()); me.shade_smooth()
    bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me)); print("[cloth]", name, len(v), v.min(0).round(2), v.max(0).round(2)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(path).resolve()))
def two(v, q, c, t=.05): n = S.normals(v.astype("f4"), q); return [(v, q, c), (v - n * t, q[:, ::-1], np.asarray(c) * .7)]                                     # cloth has a back
lap, tag, cur = sys.argv[-3:]
# lap: from the belly (w 0) over the knees and down past the shins, folds running down, hem uneven
u, w, q = grid(90, 90); x = (u - .5) * (2.0 + .9 * w); knee = np.clip(w / .5, 0, 1); drop = np.clip((w - .5) / .5, 0, 1); f = np.sin(u * 21 + 2 * np.sin(w * 5)) * (.05 + .13 * drop) + .07 * np.sin(u * 9 + w * 7) * (1 - .4 * drop)
y = -1.75 * knee - .22 * np.sin(drop * np.pi * .5) - f * .75 * drop; z = .28 * np.exp(-((np.abs(x) - .45) / .3) ** 2) * (1 - drop) + .12 - 1.75 * drop ** 1.15 + f * (1 - drop) + .16 * np.sin(u * 13) * drop + .22 * np.clip(1 - w / .1, 0, 1)
v = np.c_[x, y, z]; n = S.normals(v.astype("f4"), q); k = np.clip(.5 + f * 4, 0, 1)[:, None]; cl = two(v, q, DEEP + (RED - DEEP) * (.35 + .65 * k))
a, b, tq = grid(12, 8); tx, ty = (a - .5) * .62, -.30 - b * .34; tz = .56 - .1 * (b - .5) ** 2; cl += two(np.c_[tx, ty, tz], tq[:, ::-1], CREAM, .03); save(lap, "cape_lap", cl)
# tag close-up: lies flat, seen from above (z up), top of the picture = +Y
u, w, q = grid(240, 320); x, y = (u - .5) * 8, (w - .5) * 10.6; h = .16 * np.sin(x * 1.1 + .5 * np.sin(y * .9)) + .22 * np.exp(-((y - 2.5 - .12 * np.sin(x * 2)) / .22) ** 2) + .12 * np.sin(y * 1.6 + x * .5); flat = np.exp(-(np.clip(np.abs(x) - 1.9, 0, 9) ** 2 + np.clip(np.abs(y + .1) - 1.1, 0, 9) ** 2) * 1.2); h = h * (1 - .8 * flat); weave = .5 + .5 * np.sin(x * 21 + .25 * np.sin(y * 1.3)) * np.sin(y * 21 + .25 * np.sin(x * 1.1)); h = h + .008 * weave   # threads .3 apart: nine points each. Finer than the points can hold, it smeared into blotches (2027-01-01)
cl = [(np.c_[x, y, h], q, DEEP + (RED - DEEP) * (np.clip(.62 + 1.1 * h, .2, 1) * (.8 + .2 * weave))[:, None])]
def top(px, py): return .10 + .05 * np.sin(px * 1.3) + .03 * np.sin(py * 2 + px) + .05 * (np.abs(px) / 1.9) ** 4
a, b, tq = grid(110, 64); tx, ty = (a - .5) * 3.8 + .03 * np.sin(b * 19), (b - .5) * 2.1 - .1 + .03 * np.sin(a * 23); edge = np.minimum(np.minimum(a, 1 - a) * 3.8, np.minimum(b, 1 - b) * 2.1); th = top(tx, ty) + .06 * np.clip(edge / .08, 0, 1) - .05 * np.exp(-((edge - .2) / .04) ** 2); lines = .97 + .03 * np.sin(ty * 90); cl.append((np.c_[tx, ty, th], tq, (SHADE + (CREAM - SHADE) * np.clip(edge / .25, 0, 1)[:, None]) * lines[:, None]))
def tube(p, r, c, m=9, wax=0.):
    p = np.array(p, float); vv = []; g = np.random.default_rng(len(p))
    for i in range(len(p)): t = p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]; t /= np.linalg.norm(t) + 1e-9; s = np.cross(t, (0, 0, 1)); s /= np.linalg.norm(s) + 1e-9; up = np.cross(s, t); rr = r * (1 + wax * g.uniform(-1, 1)) * (1 if 0 < i < len(p) - 1 else .5); vv += [p[i] + rr * (np.cos(k) * s + .45 * np.sin(k) * up) for k in np.arange(m) * 2 * np.pi / m]
    cl.append((np.array(vv), np.array([(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(len(p) - 1) for j in range(m)])[:, ::-1], c))
for s in np.arange(-1.62, 1.63, .27):
    for yy in (.75, -.95): tube([(s - .08, yy, top(s, yy) + .07), (s, yy, top(s, yy) + .1), (s + .08, yy, top(s, yy) + .07)], .035, STITCH)
for s in np.arange(-.7, .6, .27):
    for xx in (-1.72, 1.72): tube([(xx, s - .08, top(xx, s) + .07), (xx, s, top(xx, s) + .1), (xx, s + .08, top(xx, s) + .07)], .035, STITCH)
t_ = np.linspace(0, 1, 40); tube(np.c_[1.66 + .5 * t_ + .16 * np.sin(t_ * 7), -.93 - .75 * t_ + .2 * np.sin(t_ * 9 + 1) * t_, .2 + .16 * np.sin(t_ * np.pi) + .05 * t_], .032, STITCH)   # one loose thread
CR = [lin(44, 96, 190), lin(34, 140, 92), lin(226, 128, 30), lin(130, 70, 176)]      # a child's four crayons, one a letter
L = {"W": [[(0, 1), (.2, .02), (.46, .72), (.7, 0), (.98, 1.05)]], "R": [[(.08, 0), (.1, 1)], [(.0, .98), (.55, 1.0), (.72, .76), (.5, .5), (.1, .46)], [(.3, .48), (.78, -.04)]], "E": [[(.72, 1.02), (.08, .97), (.1, .02), (.76, .06)], [(.1, .5), (.6, .56)]], "N": [[(.05, -.02), (.1, 1.0), (.72, .02), (.8, 1.06)]]}
for i, (ch, px, py, sz, rot) in enumerate((("W", -1.5, -.62, .92, 4), ("R", -.5, -.5, .82, -7), ("E", .28, -.66, .8, 6), ("N", .92, -.5, .72, -4))):
    for st in L[ch]:
        st = np.array(st, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(st, axis=0), axis=1))]; t = np.linspace(0, d[-1], 26); s2 = np.c_[np.interp(t, d, st[:, 0]), np.interp(t, d, st[:, 1])]; s2 += .022 * np.c_[np.sin(t * 17 + i), np.cos(t * 13 + i * 2)]; cr, sr = np.cos(np.radians(rot)), np.sin(np.radians(rot)); xy = s2 * sz @ np.array(((cr, sr), (-sr, cr))) + (px, py)
        tube([(a_, b_, top(a_, b_) + .075) for a_, b_ in xy], .062, CR[i], wax=.22)
save(tag, "cape_tag", cl)
u, w, q = grid(110, 80); amp = .1 + .16 * w; f = amp * np.sin(u * 30 + 3 * np.sin(w * 4)); x = (u - .5) * (2.6 - .5 * np.sin(w * np.pi)) + .5 * w ** 2; y = -3.4 * w ** 1.7 - f - .35 * np.sin(w * 7 + u * 3) * w; z = -5.9 * w + 1.5 * w ** 2.2 + .2 * np.sin(u * 8 + w * 5) * w
BLUSH, ROSE = lin(224, 164, 144), lin(150, 92, 84); k = np.clip(.5 + f / amp * .5, 0, 1)[:, None]; save(cur, "curtain_blow", two(np.c_[x, y, z], q, ROSE + (BLUSH - ROSE) * k))
