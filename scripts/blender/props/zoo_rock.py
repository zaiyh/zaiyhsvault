"""Warm layered sandstone ledge for an animal to lie on: 13 x 9 studs, flat top at z 2.6, steps down toward the lens (-Y).   blender -b -P scripts/blender/props/zoo_rock.py -- <out.blend>"""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c) / 255 + .055) / 1.055) ** 2.4
f = S.Field((-8, -7, -1), (8, 6.5, 4), .11); X, Y, Z = np.meshgrid(*f.ax, indexing="ij")
def slab(cx, cy, a, b, z0, z1, p=3.2, r=.22): q = (np.abs((X - cx) / a) ** p + np.abs((Y - cy) / b) ** p) ** (1 / p); w = np.stack(((q - 1) * min(a, b) * .9 + r, np.abs(Z - (z0 + z1) / 2) - (z1 - z0) / 2 + r)); return np.minimum(w.max(0), 0) + np.linalg.norm(np.clip(w, 0, None), axis=0) - r
d = slab(0, .6, 6.6, 4.4, -.9, 1.0); d = np.minimum(d, slab(.5, 1.0, 5.6, 3.6, .8, 1.9)); d = np.minimum(d, slab(-.2, 1.3, 4.9, 3.0, 1.7, 2.6)); d = np.minimum(d, slab(-4.6, -3.6, 1.7, 1.3, -.9, .7)); d = np.minimum(d, slab(4.9, -3.2, 1.2, 1.0, -.9, .5))
f.d = d.astype("f4"); v, q = f.mesh(); v = v.astype("f8"); n = S.normals(v.astype("f4"), q); v = v + n * (.20 * S.noise(v, .55) + .07 * S.noise(v, 1.7))[:, None] * np.array((1, 1, .35)); v = S.smooth(q, v, 2); n = S.normals(v.astype("f4"), q)
band = .5 + .5 * np.sin(v[:, 2] * 7 + 1.2 * S.noise(v, .4)); up = np.clip(n[:, 2], 0, 1)[:, None]; col = lin(176, 118, 74) + (lin(214, 158, 104) - lin(176, 118, 74)) * band[:, None]; col = col + (lin(236, 196, 144) - col) * up ** 2 * .85
bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new("rock"); me.from_pydata(v.tolist(), [], q.tolist()); me.materials.append(bpy.data.materials.new("stone")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[col, np.ones(len(col))].astype("f4").ravel()); me.shade_smooth()
bpy.context.scene.collection.objects.link(bpy.data.objects.new("rock", me)); print("[rock]", len(v), v.min(0).round(1), v.max(0).round(1)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(sys.argv[-1]).resolve()))
