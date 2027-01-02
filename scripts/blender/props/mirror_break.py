"""The class mirror breaking (F Class s10 to s12). The glass of class_mirror.py cut into pointed pieces round the three marks; the cracks are the same edges, so they fit the pieces exactly.
blender -b -P scripts/blender/props/mirror_break.py -- <out.blend> <data.luau> [look.jpg]
Objects: shard_01.. (each round its own middle, front -Y, already in Studio size), mirror_back (the board behind the glass), baby_arm (sleeve and fist, root at 0, points up), ray (a flat spike of light, 1 long).
data.luau: where each piece sits in the frame, which ones stay stuck in it, and every crack with the moment it opens."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); rng = np.random.default_rng(11); CZ, W, H, K = 8.1, 3.55, 5.9, .92 * 1.02
def rim(a): x, z = np.sin(a), np.cos(a); return np.array([x * W * (1 - .13 * max(z, 0) ** 2), CZ + H * z])
RIM = [rim(a) for a in np.linspace(0, 2 * np.pi, 56, endpoint=False)]; MARK = np.array([(-1.9, 8.0), (0, 8.0), (1.9, 8.0)])
def cut(poly, p, n):                                                            # the part of a polygon on the side n points away from
    o = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        da, db = (a - p) @ n, (b - p) @ n
        if da <= 0: o.append(a)
        if da * db < 0: o.append(a + (b - a) * da / (da - db))
    return o
area = lambda p: abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1]))) / 2
seeds = [m + r * np.array([math.cos(a), math.sin(a)]) for m in MARK for r, k in ((.55, 4), (1.35, 5)) for a in np.linspace(0, 2 * np.pi, k, endpoint=False) + rng.uniform(0, 2)]
while len(seeds) < 46:
    q = np.array([rng.uniform(-W, W), rng.uniform(CZ - H, CZ + H)])
    if min(np.linalg.norm(q - s) for s in seeds) > 1.15: seeds.append(q)
CELL = []
for i, s in enumerate(seeds):
    p = list(RIM)
    for j, t in enumerate(seeds):
        if i != j and p: p = cut(p, (s + t) / 2, t - s)
    if len(p) < 3 or area(p) < .03: continue
    c = np.mean(p, 0); d = c - MARK[np.argmin(np.linalg.norm(MARK - c, axis=1))]; d = d / (np.linalg.norm(d) + 1e-9); d = turn(np.array([[d[0], d[1], 0]]), 2, rng.uniform(-24, 24))[0, :2]; n = np.array([-d[1], d[0]])
    CELL += [q for q in ((cut(p, c, n), cut(p, c, -n)) if area(p) > .55 else (p,)) if len(q) > 2 and area(q) > .02]
SIL, INK = lin(206, 218, 244), lin(14, 16, 40)
def tone(x, z): v = np.array([[x, -.02, z]]); u = np.linalg.norm((v - (0, 0, CZ)) / (W, 1, H)); s = S.fbm(v * (.55, 1, .3) + 1.4 * np.c_[S.noise(v, .35), v[:, 1] * 0, S.noise(v, .35, 5)], 1.1, 3)[0]; m = np.clip(.3 + .5 * np.clip(s, 0, 1) ** 1.1 + .25 * u ** 5, 0, 1); return lin(40, 44, 104) * (1 - m) + lin(168, 182, 236) * m
info, cracks = [], {}
for i, p in enumerate(CELL, 1):
    c = np.mean(p, 0); L = [(q - c) * K for q in p]; n = len(L); k = .035 / max(.12, min(np.linalg.norm(q) for q in L)); k = min(k * 1.6, .34)
    ring = lambda y, s: [(q[0] * s, y, q[1] * s) for q in L]; col = [tone(*q) for q in p]; mid = tone(*c) * rng.uniform(.85, 1.5)
    v = ring(-.05, 1 - k) + [(0, -.05, 0)]; f = [(j, (j + 1) % n, n, n) for j in range(n)]; back = ring(.05, 1 - k) + [(0, .05, 0)]
    obj(f"shard_{i:02d}", [(np.array(v), f, np.array(col + [mid])), (np.array(back), [(b, a, c_, d) for a, b, c_, d in f], np.array(col + [mid]) * .55)], "glass", keep=True)
    r = ring(-.05, 1 - k) + ring(0, 1) + ring(.05, 1 - k); e = bpy.data.objects[f"shard_{i:02d}"]; me = bpy.data.meshes.new("e"); me.from_pydata(r, [], [(a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j) for a in (0, 1) for j in range(n)])
    me.materials.append(bpy.data.materials.get("edge") or bpy.data.materials.new("edge")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.tile([*lin(226, 220, 255), 1], len(r)).astype("f4")); q = bpy.data.objects.new("e", me); bpy.context.scene.collection.objects.link(q)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); bpy.ops.object.select_all(action="DESELECT"); q.select_set(True); e.select_set(True); bpy.context.view_layer.objects.active = e; bpy.ops.object.join()
    on = sum(min(np.linalg.norm(q - t) for t in RIM) < .12 or abs(((q[0] / W) ** 2 + ((q[1] - CZ) / H) ** 2) ** .5 - 1) < .05 for q in p); info.append((c[0] * K, 1.5 + K * (c[1] + 1.95), area(p) * K * K, on >= 2 and rng.random() < .62))
    for a, b in zip(p, p[1:] + p[:1]):
        key = tuple(sorted((tuple(a.round(3)), tuple(b.round(3))))); m = (a + b) / 2
        if min(np.linalg.norm(m - t) for t in RIM) > .2: cracks[key] = min(np.linalg.norm(MARK - m, axis=1))
R_ = [(*(rim(a) - (0, CZ)),) for a in np.linspace(0, 2 * np.pi, 72, endpoint=False)]; B_ = []
for u in np.linspace(0, 1.03, 14): B_ += [(x * u * K, .0, z * u * K) for x, z in R_]
B_ = np.array(B_); q = [(a * 72 + j, a * 72 + (j + 1) % 72, (a + 1) * 72 + (j + 1) % 72, (a + 1) * 72 + j) for a in range(13) for j in range(72)]
pl = np.floor((B_[:, 0] + 9) / .9); obj("mirror_back", [(B_, q, lin(34, 30, 52) * (.8 + .25 * np.sin(pl * 2.3))[:, None] * np.where(abs((B_[:, 0] + 9) / .9 - pl - .5) > .44, .35, 1)[:, None])], "paint", keep=True)
SK, WH = lin(238, 196, 160), lin(226, 230, 238); z = np.linspace(0, .72, 9); m = tube([(0, 0, a) for a in z], .17 + .03 * np.cos(z * 21), 16); m2 = tube([(0, 0, .68), (0, 0, .78)], [.2, .19], 16); arm = [(m[0], m[1], WH), (m2[0], m2[1], WH * .9)]
m = lathe([(.02, .74), (.12, .76), (.175, .86), (.18, .98), (.13, 1.09), (.02, 1.13)], 18); arm.append((m[0] * (1, .86, 1), m[1], SK)); m = tube([(.12, -.05, .88), (.2, -.08, .97), (.2, -.08, 1.04)], [.055, .06, .035], 9); arm.append((m[0], m[1], SK)); obj("baby_arm", arm)
m = skin([[(w * x, d_ * y, h) for x, y in ((-1, 0), (0, -1), (1, 0), (0, 1))] for h, w, d_ in ((0, .012, .012), (.35, .05, .02), (1, .11, .02))]); obj("ray", [(m[0], m[1], lin(236, 226, 255))])
fl = lambda x: f"{x:.3f}".rstrip("0").rstrip("."); nm = max(cracks.values())
Path(A[1]).write_text("-- made by scripts/blender/props/mirror_break.py. SHARD: x, y in the chapel, size, stays in the frame. CRACK: x1, y1, x2, y2, when it opens (0..1 away from its mark)\nlocal SHARD = { " + ", ".join(f"{{ {fl(x)}, {fl(y)}, {fl(a)}, {str(bool(s)).lower()} }}" for x, y, a, s in info) + " }\nlocal CRACK = { " + ", ".join("{ " + ", ".join(fl(t) for t in (a[0] * K, 1.5 + K * (a[1] + 1.95), b[0] * K, 1.5 + K * (b[1] + 1.95), d / nm)) + " }" for (a, b), d in cracks.items()) + " }\n", encoding="utf8")
print("PIECES", len(info), "stay", sum(s for *_, s in info), "cracks", len(cracks)); P.save(A[0])
if len(A) > 2:
    for o, (x, y, a, s) in zip([bpy.data.objects[f"shard_{i:02d}"] for i in range(1, len(info) + 1)], info): o.location = (x * 1.06, 0, y - 4)
    bpy.data.objects["mirror_back"].location = (9, 0, 6.5); bpy.data.objects["baby_arm"].location = (5, -2, 2); bpy.data.objects["baby_arm"].scale = (3, 3, 3); bpy.data.objects["ray"].location = (-5, 0, 2); bpy.data.objects["ray"].scale = (4, 4, 6); look(A[2], (1.5, 0, 6.5), 26, yaw=-8, pitch=4, lens=45, size=(1100, 800), sun=.5)
