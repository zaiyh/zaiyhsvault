"""Small animals for jokes (Scaredy-Cat s7, s8). bird: a plump brown and yellow songbird, 1.3 tall, faces -Y, feet at z 0. fish: 2.8 long along X, flopped on its side for a head, eye up front (-Y). No red, no frost blue.   blender -b -P scripts/blender/props/critters.py -- <bird.blend> <fish.blend>"""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c) / 255 + .055) / 1.055) ** 2.4; P = []
def skin(f, col, k=2): v, q = f.mesh(); q = np.asarray(q); q = np.c_[q, q[:, -1:]] if q.shape[1] == 3 else q; v = S.smooth(q, v.astype("f8"), k); P.append((v, q, np.broadcast_to(col(v) if callable(col) else col, (len(v), 3))))
def save(path, name):
    V, F, Cc, o = [], [], [], 0
    for v, q, c in P: V.append(v); F.append(q + o); Cc.append(c); o += len(v)
    v, c = np.vstack(V), np.clip(np.vstack(Cc), 0, 1); P.clear(); bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], [tuple(dict.fromkeys(t)) for t in np.vstack(F).tolist()]); me.materials.append(bpy.data.materials.new("skin")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype("f4").ravel()); me.shade_smooth()
    bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me)); print("[critter]", name, len(v), v.min(0).round(2), v.max(0).round(2)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(path).resolve()))
BROWN, SUN, CREAM, INK, GOLD, SILVER, SEA, WHITE = lin(126, 92, 62), lin(248, 200, 78), lin(250, 236, 200), lin(34, 26, 24), lin(232, 150, 50), lin(214, 222, 214), lin(92, 138, 122), lin(252, 252, 248)
mix = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[:, None]
f = S.Field((-.6, -1.0, 0), (.6, .75, 1.45), .035); f.ell((0, .02, .55), (.38, .47, .38), .1); f.ell((0, -.3, .98), (.3, .29, .28), .14)
skin(f, lambda v: mix(BROWN, mix(SUN, CREAM, .8 - v[:, 2] * 1.4), (-v[:, 1] * .9 - v[:, 2] * .45 + .55) * 5) * (1 + .1 * S.noise(v * (1, .5, 1), 9))[:, None])
for s in (1, -1):
    f = S.Field((min(0, s * .7), -.6, .1), (max(0, s * .7), 1.0, 1.0), .035); f.ell((s * .36, .1, .6), (.1, .38, .24), .05); f.path([(s * .36, .3, .55), (s * .22, .72, .5)], [.1, .03], .08); skin(f, lambda v: BROWN * (.72 + .3 * np.sin(v[:, 1] * 26 + v[:, 2] * 16))[:, None], 1)
    f = S.Field((min(0, s * .4), -.75, .8), (max(0, s * .4), -.3, 1.25), .02); f.ell((s * .17, -.53, 1.04), (.055, .045, .075), .01); skin(f, INK, 1)
    f = S.Field((s * .14 - .15, -.4, -.02), (s * .14 + .15, .15, .4), .02); f.path([(s * .14, -.05, .3), (s * .14, -.05, .04), (s * .14, -.22, .03)], [.03, .03, .025], .02); skin(f, GOLD, 1)
f = S.Field((-.2, -.95, .75), (.2, -.45, 1.1), .02); f.path([(0, -.55, .95), (0, -.8, .92)], [.085, .015], .02); skin(f, GOLD, 1); f = S.Field((-.35, .25, .3), (.35, 1.2, .9), .03); f.path([(0, .4, .55), (0, .75, .68), (0, 1.05, .76)], [.13, .1, .07], .05); skin(f, BROWN * .7, 1); save(sys.argv[-2], "bird")
f = S.Field((-1.9, -.6, -.7), (1.9, .6, .7), .04); f.path([(-1.1, 0, .0), (-.4, 0, .04), (.4, 0, .02), (1.05, 0, 0)], [.26, .46, .34, .13], .12); f.path([(1.0, 0, 0), (1.55, 0, .5)], [.12, .05], .06); f.path([(1.0, 0, 0), (1.5, 0, -.5)], [.12, .05], .06); f.path([(-.3, 0, .4), (.3, 0, .62), (.5, 0, .3)], [.07, .05, .04], .05); f.ell((-1.42, 0, -.02), (.16, .1, .11), .04, cut=True)
def fishcol(v): sc = np.cos(v[:, 0] * 20) * np.cos(v[:, 2] * 20); return mix(mix(SILVER, SEA, (v[:, 2] + .08) * 4), CREAM, (-v[:, 2] - .16) * 6) * (.9 + .13 * sc)[:, None]
skin(f, fishcol, 1)
for s in (1, -1): f = S.Field((-1.15, min(0, s * .7), -.1), (-.6, max(0, s * .7), .4), .02); f.ell((-.88, s * .33, .13), (.14, .09, .14), .01); skin(f, WHITE, 1); f = S.Field((-1.05, min(0, s * .7), 0), (-.7, max(0, s * .7), .3), .015); f.ell((-.9, s * .41, .13), (.065, .04, .075), .01); skin(f, INK, 1)
save(sys.argv[-1], "fish")
