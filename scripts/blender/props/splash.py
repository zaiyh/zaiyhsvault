"""Cartoon water splash: a crown of curling tongues with drops flying off the tips, about 9 wide and 6 tall, middle at the origin, water level z 0. Replaces loose balls, which read as bubbles.   blender -b -P scripts/blender/props/splash.py -- <out.blend>"""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c) / 255 + .055) / 1.055) ** 2.4; g = np.random.default_rng(5); f = S.Field((-6.5, -6, -.8), (6.5, 6, 7.5), .1)
for i in range(30): a = i / 30 * 2 * np.pi; f.ell((2.7 * np.cos(a), 2.2 * np.sin(a), .1), (.75, .75, .5 + .15 * g.random()), .3)
for i in range(19):
    a = i / 19 * 2 * np.pi + g.uniform(-.1, .1); h, out, w = g.uniform(2.2, 5.2), g.uniform(1.0, 2.2), g.uniform(.34, .52); t = np.linspace(0, 1, 8)
    r = 2.6 + out * t ** 1.5; z = h * (1 - (1 - t) ** 1.9); P = [(r[k] * np.cos(a), r[k] * .85 * np.sin(a), z[k]) for k in range(8)]; f.path(P, [max(w * (1 - .78 * k / 7), .13) for k in range(8)], .22)
    for j in range(g.integers(1, 4)): u = .5 + .45 * j; s = g.uniform(.12, .24); f.ell(((r[7] + u * .5) * np.cos(a), (r[7] + u * .5) * .85 * np.sin(a), z[7] + u * .55), (s, s, s * 1.5), .02)
v, q = f.mesh(); v = S.smooth(q, v.astype("f8"), 2); n = S.normals(v.astype("f4"), q); k = np.clip(v[:, 2] / 3.2, 0, 1)[:, None]; col = lin(126, 214, 218) + (lin(246, 254, 254) - lin(126, 214, 218)) * k ** .7
bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new("splash"); me.from_pydata(v.tolist(), [], q.tolist()); me.materials.append(bpy.data.materials.new("water")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[col, np.ones(len(col))].astype("f4").ravel()); me.shade_smooth()
bpy.context.scene.collection.objects.link(bpy.data.objects.new("splash", me)); print("[splash]", len(v), v.min(0).round(1), v.max(0).round(1)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(sys.argv[-1]).resolve()))
