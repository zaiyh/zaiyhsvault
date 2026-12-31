"""A big sleeping lion lying with its chin on its paws (Scaredy-Cat s13, s64). Faces -Y, belly at z 0, about 11 long without the tail. A child lies along its back: back line z 3.5 from y .4 to 3.4.
Three skins laid into each other (body, mane, head) so the edges between them stay crisp. The store lion 252870772 was tried and turned down: grainy, wide awake.   blender -b -P scripts/blender/props/lion.py -- <out.blend>"""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c) / 255 + .055) / 1.055) ** 2.4; GOLD, LIGHT, DARK, M1, M2 = lin(206, 154, 92), lin(236, 208, 160), lin(172, 118, 62), lin(160, 92, 46), lin(98, 52, 28); V, F, Cc, o = [], [], [], 0
def add(v, q, c):
    global o; q = np.asarray(q); q = np.c_[q, q[:, -1:]] if q.shape[1] == 3 else q; V.append(v); F.append(q + o); Cc.append(np.broadcast_to(c, (len(v), 3))); o += len(v)
def skin(f, k=2, fur=.0):
    v, q = f.mesh(); v = S.smooth(q, v.astype("f8"), k); n = S.normals(v.astype("f4"), q)
    if fur: v = v + n * (fur * clump(v))[:, None]; n = S.normals(v.astype("f4"), q)
    return v, q, n
def clump(v): return S.noise(v * np.array((1, .38, 1)), 4.2) + .6 * S.noise(v * np.array((1, .45, 1)), 8.5)
def furry(c, v, k=.16): return np.asarray(c) * (1 + k * np.clip(clump(v), -1.4, 1.4))[:, None]
f = S.Field((-4.6, -6, -.3), (4.6, 7.2, 4.6), .1); f.path([(0, -1.2, 1.9), (0, 1.2, 1.85), (0, 3.4, 1.7), (0, 4.6, 1.4)], [1.6, 1.65, 1.6, 1.1], .4)
for s in (1, -1): f.ell((s * 1.45, 3.7, 1.15), (.95, 1.65, 1.2), .3); f.ell((s * 1.75, 1.9, .4), (.55, 1.1, .42), .2); f.path([(s * 1.15, -.8, .9), (s * 1.3, -2.6, .55), (s * 1.2, -4.3, .5)], [.8, .6, .55], .25); f.ell((s * 1.2, -4.75, .48), (.72, .72, .48), .18)
f.path([(.4, 5.3, 1.0), (1.9, 5.9, .45), (3.2, 5.0, .35), (3.6, 3.5, .35)], [.34, .26, .22, .22], .2); v, q, n = skin(f, 2, .045); t = np.clip(.5 - v[:, 2] / 2.4, 0, 1)[:, None] * .55; paw = np.clip((-v[:, 1] - 4.2) / .5, 0, 1)[:, None]; add(v, q, furry(GOLD + (LIGHT - GOLD) * np.maximum(t, paw * .8), v))
f = S.Field((2.6, 1.8, -.2), (4.6, 4.2, 1.4), .07); f.path([(3.6, 3.7, .36), (3.6, 2.9, .4), (3.5, 2.2, .36)], [.26, .42, .12], .1); v, q, n = skin(f); add(v, q, M1)
f = S.Field((-4.6, -4.2, -.4), (4.6, 1.2, 6.8), .09); f.ell((0, -1.7, 2.3), (2.25, 1.15, 2.15), .2)    # mane: a ruff of thick locks in two rows
for ring, (rr, yy, L, nn) in enumerate(((1.9, -1.25, 1.75, 23), (1.75, -1.9, 1.45, 21), (1.45, -2.45, 1.1, 18))):
    for i in range(nn):
        a = (i + ring * .5) / nn * 2 * np.pi; d = np.array((np.cos(a), 0, np.sin(a))); b = np.array((0, yy, 2.35)) + d * rr * np.array((1.0, 1, .93)); e = b + d * L * (1 - .62 * max(0, np.sin(a)) ** 3) * (1 + .2 * np.sin(i * 2.4 + ring)) + np.array((.25 * np.sin(i * 1.7), .55, -.35)); e[2] = max(e[2], .12)
        f.path([tuple(b), tuple(b * .55 + e * .45 + d * .12), tuple(b * .2 + e * .8 + d * .05), tuple(e)], [.42, .34, .2, .06], .05)
v, q, n = skin(f); r = np.hypot(v[:, 0], v[:, 2] - 2.35); ang = np.arctan2(v[:, 2] - 2.35, v[:, 0]); strand = .5 + .5 * np.sin(ang * 90 + 2.5 * S.noise(v, 1.5)); add(v, q, (M1 + (M2 - M1) * np.clip((r - 1.5) / 2.4, 0, 1)[:, None]) * (.72 + .5 * strand)[:, None])
H = np.array((0, -3.1, 2.15)); f = S.Field((-2.4, -5.4, .2), (2.4, -1.2, 4.6), .07); f.ell(tuple(H), (1.5, 1.2, 1.4), .2); f.ell((0, -4.15, 1.72), (.95, .62, .62), .28); f.ell((0, -4.0, 1.25), (.7, .55, .32), .15); f.path([(0, -3.9, 2.9), (0, -4.35, 2.2)], [.36, .4], .3)
for s in (1, -1): f.ell((s * 1.22, -2.75, 3.5), (.46, .26, .5), .15); f.ell((s * 1.22, -3.02, 3.5), (.26, .16, .3), .08, cut=True)
v, q, n = skin(f); mz = np.clip(1.6 - np.linalg.norm((v - (0, -4.35, 1.55)) / (1.0, .9, .72), axis=1), 0, 1)[:, None]; c = GOLD + (LIGHT - GOLD) * mz; ear = (np.abs(np.abs(v[:, 0]) - 1.22) < .3) & (v[:, 2] > 3.2) & (v[:, 1] < -2.86); c = np.where(ear[:, None], lin(226, 140, 110), c); add(v, q, furry(c, v, .1))
hv, hn = v, n
def surf(x, z): i = np.argmin((hv[:, 0] - x) ** 2 + (hv[:, 2] - z) ** 2 + np.where(hn[:, 1] < -.1, 0, 9)); return hv[i] + hn[i] * .02      # a point on the face seen from the front
def tube(p, r, c, m=8):
    p = np.array(p)
    for _ in range(6): p[1:-1] = (p[:-2] + 2 * p[1:-1] + p[2:]) / 4
    vv = []
    for i in range(len(p)): t = p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]; t /= np.linalg.norm(t); u = np.cross(t, (0, 1, .01)); u /= np.linalg.norm(u); w = np.cross(t, u); rr = r * (1 if 0 < i < len(p) - 1 else .5); vv += [p[i] + rr * (np.cos(b) * u + np.sin(b) * w) for b in np.arange(m) * 2 * np.pi / m]
    add(np.array(vv), [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(len(p) - 1) for j in range(m)], c)
INK = lin(62, 32, 22)
for s in (1, -1): tube([surf(s * (.72 + .36 * u), 2.42 - .17 * (1 - u * u)) for u in np.linspace(-1, 1, 13)], .065, INK); tube([surf(s * .42 * u, 1.62 - .26 * np.sin(u * np.pi * .9)) for u in np.linspace(.02, 1, 11)], .045, INK)
f = S.Field((-.7, -5.2, 1.6), (.7, -4.2, 2.6), .05); f.ell((0, -4.72, 2.1), (.36, .2, .22), .05); f.ell((0, -4.76, 1.96), (.2, .15, .16), .08); v, q, n = skin(f, 1); add(v, q, lin(196, 96, 92))
v, col = np.vstack(V), np.vstack(Cc); bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new("lion"); me.from_pydata(v.tolist(), [], [tuple(dict.fromkeys(t)) for t in np.vstack(F).tolist()]); me.materials.append(bpy.data.materials.new("fur")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[np.clip(col, 0, 1), np.ones(len(col))].astype("f4").ravel()); me.shade_smooth()
bpy.context.scene.collection.objects.link(bpy.data.objects.new("lion", me)); print("[lion]", len(v), v.min(0).round(1), v.max(0).round(1)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(sys.argv[-1]).resolve()))
