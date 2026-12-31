"""A child's school satchel hanging by its strap (Scaredy-Cat s35, s73, s98). The top of the strap is at the origin, so it swings from a hook or from teeth; 2.75 tall, 1.8 wide, front faces -Y.   blender -b -P scripts/blender/props/school_bag.py -- <out.blend>"""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c) / 255 + .055) / 1.055) ** 2.4; P = []; MUST, FLAP, HIDE, BUCK = lin(226, 166, 58), lin(204, 140, 44), lin(112, 68, 42), lin(214, 210, 196)
def rbox(f, c, h, r=.12, k=.03):
    x, y, z = (np.abs(a - q) for a, q in zip(np.meshgrid(*f.ax, indexing="ij"), c)); q = [np.maximum(a - (b - r), 0) for a, b in zip((x, y, z), h)]; i = np.maximum(np.maximum(x - (h[0] - r), y - (h[1] - r)), z - (h[2] - r))
    f._put((slice(None),) * 3, (np.sqrt(sum(a * a for a in q)) + np.minimum(i, 0) - r).astype("f4"), k, False)
def skin(f, col, n=1, weave=0): v, q = f.mesh(); v = S.smooth(np.asarray(q), v.astype("f8"), n); c = np.broadcast_to(col, (len(v), 3)) * (1 + .05 * S.noise(v, 5) + weave * np.sin(v[:, 0] * 70) * np.sin(v[:, 2] * 70))[:, None]; P.append((v, np.asarray(q), c))
f = S.Field((-1.1, -.6, -2.95), (1.1, .6, -.9), .035); rbox(f, (0, .02, -2.0), (.88, .3, .72), .17); f.ell((0, -.02, -2.2), (.84, .4, .5), .15); skin(f, MUST, 2, .05)
f = S.Field((-1.1, -.65, -2.5), (1.1, .5, -1.0), .03); rbox(f, (0, -.36, -1.68), (.92, .07, .5), .06); rbox(f, (0, 0, -1.24), (.92, .4, .07), .06, .08); skin(f, FLAP, 1, .05)
f = S.Field((-.8, -.75, -2.95), (.8, -.2, -2.05), .03); rbox(f, (0, -.42, -2.46), (.52, .1, .24), .07); skin(f, MUST * .86, 1, .05)
for s in (1, -1):
    f = S.Field((s * .52 - .2, -.65, -2.6), (s * .52 + .2, -.3, -1.15), .02); rbox(f, (s * .52, -.46, -1.86), (.1, .035, .62), .03); skin(f, HIDE)
    f = S.Field((s * .52 - .25, -.7, -2.45), (s * .52 + .25, -.35, -1.95), .02); rbox(f, (s * .52, -.51, -2.2), (.17, .04, .13), .03); skin(f, BUCK)
f = S.Field((-1.1, -.25, -1.75), (1.1, .25, .12), .025); pts = [(s * x, 0, z) for s, L in ((-1, ((.9, -1.6), (.86, -1.15), (.55, -.55), (.2, -.1))), (1, ((0, -.03), (.2, -.1), (.55, -.55), (.86, -1.15), (.9, -1.6)))) for x, z in L]
for dy in (-.09, -.03, .03, .09): f.path([(x, dy, z) for x, y, z in pts], [.045] * len(pts), .03, mirror=False)
skin(f, HIDE)
V, Q, Cc, o = [], [], [], 0
for v, q, c in P: V.append(v); Q.append(q + o); Cc.append(c); o += len(v)
v, c = np.vstack(V), np.clip(np.vstack(Cc), 0, 1); bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new("school_bag"); me.from_pydata(v.tolist(), [], np.vstack(Q).tolist()); me.materials.append(bpy.data.materials.new("cloth")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype("f4").ravel()); me.shade_smooth()
bpy.context.scene.collection.objects.link(bpy.data.objects.new("school_bag", me)); print("[bag]", len(v), v.min(0).round(2), v.max(0).round(2)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(sys.argv[-1]).resolve()))
