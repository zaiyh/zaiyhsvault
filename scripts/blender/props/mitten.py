"""Knitted mitten for an R6 arm, after zaiyh rejected one made of stacked parts (2026-12-30). Outline read off a Wikimedia photo of cream wool mittens: tall hand, round top, the thumb grows out of
the palm a third of the way up, stitches big enough to count. One skin: hand and thumb are one distance field, then stockinette Vs and cuff ribs are pushed out along the normals.
Origin = middle of the arm's end; the hand hangs to z -.78, the cuff reaches z .98. Objects mittL, mittR.   blender -b -P scripts/blender/props/mitten.py -- <out.blend>"""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
R = .026; lin = lambda c: ((np.array(c) / 255 + .055) / 1.055) ** 2.4
WOOL, DEEP, CUFF, CDEEP = (lin(c) for c in ((250, 236, 206), (188, 158, 116), (232, 206, 160), (160, 124, 84)))
f = S.Field((-1.05, -1.35, -1.0), (1.05, 1.0, 1.1), R); X, Y, Z = np.meshgrid(*f.ax, indexing="ij")
def sm(a, b, t): u = np.clip((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def wide(z):                                                                  # half width (x) and half depth (y) of the hand at each height
    tip = np.sqrt(np.clip(1 - (np.clip(-z - .02, 0, None) / .76) ** 2.3, 0, 1)); return (.60 + .05 * sm(.5, -.05, z)) * tip + 1e-3, (.70 + .05 * sm(.5, -.05, z)) * tip + 1e-3
a, b = wide(Z); q = (np.abs(X / a) ** 3.4 + np.abs(Y / b) ** 3.4) ** (1 / 3.4); hand = np.maximum((q - 1) * np.minimum(a, b) * .9, Z - .62); hand = np.maximum(hand, -(Z + .78))
A, B = np.array((.10, -.52, .30)), np.array((.20, -1.02, -.20)); ax = B - A; L = np.linalg.norm(ax); ax /= L   # thumb: out of the front of the palm, down and a little inward
P = np.stack((X, Y, Z), -1) - A; t = np.clip(P @ ax, 0, L); thumb = np.linalg.norm(P - t[..., None] * ax, axis=-1) - (.30 - .05 * t / L)
k = .16; h = np.clip(.5 + .5 * (hand - thumb) / k, 0, 1); d = hand + (thumb - hand) * h - k * h * (1 - h)
ca, cb = .735, .80; q = (np.abs(X / ca) ** 3.6 + np.abs(Y / cb) ** 3.6) ** (1 / 3.6); r = .09; w = np.stack(((q - 1) * ca + r, np.abs(Z - .72) - .27 + r)); cuff = np.minimum(w.max(0), 0) + np.linalg.norm(np.clip(w, 0, None), axis=0) - r
f.d = np.minimum(d, cuff).astype("f4"); v, q4 = f.mesh(); v = v.astype("f8"); v = S.smooth(q4, v, 3); n = S.normals(v.astype("f4"), q4); n = S.smooth(q4, n, 4); n /= np.linalg.norm(n, axis=1, keepdims=True)
x, y, z = v.T; pt = v - A; al = pt @ ax; near = np.linalg.norm(pt - np.clip(al, 0, L)[:, None] * ax, axis=1) - .29; isT = sm(.10, .0, near) * sm(-.02, .16, al - .05); isC = (np.abs(z - .72) < .30) & (np.maximum(np.abs(x) / .66, np.abs(y) / .725) > .985)
def knit(u, w, cols, row):                                                    # u around (0..1), w along: two slanted strands per column make each V
    c = (u * cols) % 1; s = np.abs(c - .5) * 2; leg = np.sin(np.pi * np.clip(s, 0, 1)) ** .8; t = (w / row + s * .85) % 1; return leg * np.sin(np.pi * t) ** .6
ang = lambda p, q: np.arctan2(p, q) / (2 * np.pi) + .5
e1 = np.cross(ax, (1, 0, 0)); e1 /= np.linalg.norm(e1); e2 = np.cross(ax, e1); kh = knit(ang(x / .65, y / .75), z, 13, .19); kt = knit(ang(pt @ e1, pt @ e2), al, 6, .17)
kn = kh * (1 - isT) + kt * isT; g = ang(x / .735, y / .80); rib = np.abs(np.sin(np.pi * g * 24)) ** .7; twist = np.sin(np.pi * ((z / .105 + (g * 24 % 1) * .5) % 1)) ** .5; rb = rib * (.72 + .28 * twist)
off = np.where(isC, rb * .062, kn * .058) - .02; v2 = v + n * off[:, None]; shade = np.where(isC, rb, kn) ** .8; shade = shade[:, None] * (.93 + .07 * S.noise(v, 9)[:, None])
col = np.where(isC[:, None], CDEEP + (CUFF - CDEEP) * np.clip(shade, 0, 1), DEEP + (WOOL - DEEP) * np.clip(shade * 1.05, 0, 1))
bpy.ops.wm.read_factory_settings(use_empty=True); mat = bpy.data.materials.new("wool")
for name, m in (("mittR", 1), ("mittL", -1)):
    me = bpy.data.meshes.new(name); fc = q4 if m > 0 else q4[:, ::-1]; me.from_pydata((v2 * (m, 1, 1)).tolist(), [], fc.tolist()); me.materials.append(mat); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[col, np.ones(len(col))].astype("f4").ravel())
    me.shade_smooth(); bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me)); print("[mitten]", name, len(v2), "verts", len(q4) * 2, "tris", "low", v2[:, 2].min().round(2), "high", v2[:, 2].max().round(2))
bpy.ops.wm.save_as_mainfile(filepath=str(Path(sys.argv[-1]).resolve()))
