"""The patchwork quilt on his bed (Scaredy-Cat s43, s49-s51). The plain boxes it replaces looked like taped cardboard.   blender -b -P scripts/blender/props/quilt.py -- <quilt_over.blend> <quilt_fold.blend> <quilt_up.blend>
quilt_over: lies on the bed over two stretched legs, 5.2 wide, 5.4 long, near edge at y 0, mattress top at z 0. quilt_fold: the same quilt pushed down into a soft roll, 4 wide, 1 deep.
quilt_up: the piece a child holds up to its eyes, 2.5 wide, 1.6 high, hanging from two hands .6 either side of the middle. In Studio: x mirrored, z up = y, y = z."""
import sys, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c) / 255 + .055) / 1.055) ** 2.4
CLOTH = [lin(66, 98, 146), lin(150, 178, 200), lin(232, 222, 198), lin(92, 132, 118), lin(156, 118, 86), lin(108, 92, 130), lin(44, 62, 104)]; SEAM, LINING = lin(244, 236, 216), lin(210, 196, 168); P = .66      # no red (the cape) and no yellow stripes (his shirt)
def grid(nu, nv): u, w = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij"); i = np.arange(nu * nv).reshape(nu, nv); return u.ravel(), w.ravel(), np.stack((i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]), -1).reshape(-1, 4)
def patch(a, b):                                                              # a, b: studs along the cloth. Colour, and how far each patch is puffed up between its seams
    i, j = np.floor(a / P).astype(int), np.floor(b / P).astype(int); fa, fb = a / P - i, b / P - j; n = (i * 3 + j * 5 + (i * j) % 3) % len(CLOTH); c = np.array(CLOTH)[n]; kind = (i * 2 + j * 3) % 4
    dot = (np.hypot((fa * 4) % 1 - .5, (fb * 4) % 1 - .5) < .24) & (kind == 0); bar = (np.sin(fa * np.pi * 8) > .45) & (kind == 2); c = np.where((dot | bar)[:, None], c * .55 + SEAM * .45, c)
    e = np.minimum(np.minimum(fa, 1 - fa), np.minimum(fb, 1 - fb)) * P; c = c * (.62 + .38 * np.clip(e / .09, 0, 1))[:, None]; st = (np.abs(e - .075) < .016) & (np.sin((a + b) * 46) > -.1); return np.where(st[:, None], SEAM, c), .085 * np.clip(np.sin(np.pi * fa) * np.sin(np.pi * fb), 0, 1) ** .45
def save(path, name, v, q, c):
    bpy.ops.wm.read_factory_settings(use_empty=True); me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], q.tolist()); me.materials.append(bpy.data.materials.new("cloth")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[np.clip(c, 0, 1), np.ones(len(c))].astype("f4").ravel()); me.shade_smooth()
    bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me)); print("[quilt]", name, len(v), v.min(0).round(2), v.max(0).round(2)); bpy.ops.wm.save_as_mainfile(filepath=str(Path(path).resolve()))
def puff(v, q, h): v = v.astype("f4"); return v + S.normals(v, q) * h[:, None]
def up(v, q): return q if S.normals(v.astype("f4"), q)[:, 2].mean() > 0 else q[:, ::-1]   # faces look up
over, fold, held = sys.argv[-3:]; bell = lambda x, m, s: np.exp(-((x - m) / s) ** 2)
# over the legs: two soft ridges that end in the feet, the far part nearly flat, the sides hanging down past the mattress, the near edge rolled under
u, w, q = grid(230, 240); a, b = (u - .5) * 6.6, w * 5.6; side = np.clip(np.abs(a) - 2.3, 0, 1); x = np.sign(a) * (np.minimum(np.abs(a), 2.3) + .28 * np.sin(side * np.pi / 2)); feet = 1 / (1 + np.exp((b - 1.5) * 5.5))
ridge = np.exp(-(x / 1.14) ** 6) * (1 - .16 * bell(x, 0, .17)); z = .14 + feet * ridge * (1.14 - .06 * b) + .2 * feet * ridge * bell(b, 1.1, .26) + .06 * np.sin(x * 2.1 + b * 1.7) * np.sin(b * 2.3) + .05 * np.sin(b * 5 + 3 * np.sin(x * 1.3)) * (1 - feet) - 1.0 * np.clip(side - .12, 0, 1) + .05 * np.sin(b * 7) * side
lip = np.clip(1 - b / .3, 0, 1); z = z - .16 * lip ** 2.2; y = b + .1 * np.sin(x * 2.2) * np.clip(1 - b, 0, 1) + .16 * lip; v = np.c_[x, y, z]; q = up(v, q); c, h = patch(a + 9.9, b + 9.9); save(over, "quilt_over", puff(v, q, h), q, c)
# pushed down: a bunched roll, round in front, its back end lying on the bed
u, w, q = grid(200, 170); a, b = (u - .5) * 4, w * 3.1; t = np.pi * (1.16 - 1.32 * w); r = 1 + .1 * np.sin(t * 5 + a * 1.9) + .07 * np.sin(a * 4.3 + t * 2) + .05 * np.sin(a * 9 + 2); x = a + .06 * np.sin(t * 3 + a * 2); v = np.c_[x, .5 - .52 * np.cos(t) * r, .1 + .72 * np.sin(t) * r + .05 * np.sin(a * 2.6)]
q = up(v, q); c, h = patch(a + 9.9, b + 9.9); save(fold, "quilt_fold", puff(v, q, h), q, c)
# held up: pulled taut between two hands, sagging in the middle, folds running down, the top edge turned over to show the lining. Seen from +y, where the lens is
u, w, q = grid(150, 110); a, b = (u - .5) * 2.7, (1 - w) * 1.7; grip = bell(a, -.62, .2) + bell(a, .62, .2); d = .09 * np.sin(a * 8 + 1.5 * b) * (.3 + .7 * (1 - w)) + .1 * grip * w ** 3 + .16 * (1 - w) ** 2
z = -((1 - w) * 1.62) - .17 * np.cos(np.clip(a / .62, -1, 1) * np.pi / 2) * w ** 2 - .34 * np.clip(np.abs(a) - .62, 0, 1) * w; roll = np.clip((w - .93) / .07, 0, 1); v = np.c_[a, d - .16 * np.sin(roll * np.pi / 2), z - .1 * roll ** 2]
q = q if S.normals(v.astype("f4"), q)[:, 1].mean() > 0 else q[:, ::-1]; c, h = patch(a + 9.9, b + 9.9); c = np.where((w > .965)[:, None], LINING, c); save(held, "quilt_up", puff(v, q, h * .8), q, c)
