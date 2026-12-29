"""Animals and small story props of "Never Eat A Pie With No Name" (2026-12-29): Biscuit the scruffy dog, the duck, the collar on its own, Dad's fork.
Animals are rigged as parts with pivots (run.py --parts). Front faces -Y, ground at z = 0, studs. Red only on the collar; no gold on the tag (gold is Dad's watch)."""
import bpy, bmesh, math, random
from mathutils import Vector
import kit
from kit import T, R
from living_kit import loop
for n, m, c in (("bifur", "SmoothPlastic", (196, 134, 76)), ("bifur2", "SmoothPlastic", (150, 94, 50)), ("bicream", "SmoothPlastic", (246, 226, 190)), ("bidark", "SmoothPlastic", (28, 22, 24)), ("biwhite", "SmoothPlastic", (252, 250, 246)),
                ("bitongue", "SmoothPlastic", (238, 140, 150)), ("bicollar", "SmoothPlastic", (212, 20, 34)), ("bitag", "Metal", (214, 220, 228)), ("biink", "SmoothPlastic", (34, 34, 42)), ("duwhite", "SmoothPlastic", (246, 246, 242)),
                ("dushade", "SmoothPlastic", (214, 218, 224)), ("dubeak", "SmoothPlastic", (240, 160, 40)), ("pifork", "Metal", (206, 212, 220))):
    kit.ROBLOX[n] = (m, c); kit.MAT_DEFS[n] = kit._flat((.3, .3, .3), (.35, .35, .35), 4)

def blob(k, balls, mat, part, voxel=.04, smooth=26):
    """Balls (x, y, z, r[, sx, sy, sz]) melted into one soft shape."""
    bm = bmesh.new()
    for b in balls:
        s = b[4:] or (1, 1, 1); r = bmesh.ops.create_icosphere(bm, subdivisions=3, radius=b[3])
        for v in r["verts"]: v.co = Vector((v.co.x * s[0] + b[0], v.co.y * s[1] + b[1], v.co.z * s[2] + b[2]))
    ob = k._obj("blob", bm); m = ob.modifiers.new("r", "REMESH"); m.mode = "VOXEL"; m.voxel_size = voxel; s = ob.modifiers.new("s", "SMOOTH"); s.factor = .5; s.iterations = smooth
    k.finish(ob, mat, T(0, 0, 0), 0, 0)["part"] = part

def path(p, q, r0, r1, n=6): return [(*(Vector(p).lerp(Vector(q), i / (n - 1))), r0 + (r1 - r0) * i / (n - 1)) for i in range(n)]
def tag(k, i0, part):
    for p in k.pieces[i0:]: p["part"] = part

def tuft(k, p, d, L, r, mat, part):
    """One pointed lock of fur."""
    p, d = Vector(p), Vector(d).normalized(); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=r, radius2=.004, depth=L); bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > L * .8], cuts=3)
    for v in bm.verts: t = v.co.z / L + .5; v.co.y += -.35 * L * t * t; v.co.x *= 1.25
    k.finish(k._obj("tuft", bm), mat, T(*(p + d * L * .35)) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4(), 0, 0)["part"] = part

def tag_disc(k, M, r, part):
    i = len(k.pieces); k.cyl(r, .05, "bitag", M @ R("X", 90), segs=40, bevel=.012); k.torus(r * .94, .02, "bitag", M @ T(0, -.026, 0) @ R("X", 90), segs=40); k.torus(.06, .018, "bitag", M @ T(0, 0, r + .045) @ R("Y", 90), segs=20)
    cu = bpy.data.curves.new("t", "FONT"); cu.body = "BISCUIT"; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.size = r * .40; cu.extrude = .012; cu.offset = 0; cu.space_character = 1.12
    t = bpy.data.objects.new("t", cu); k.sc.collection.objects.link(t); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); me.materials.clear()
    ob = bpy.data.objects.new("name", me); k.sc.collection.objects.link(ob); k.finish(ob, "biink", M @ T(0, -.036, 0) @ R("X", 90), 0, 0, smooth=False); tag(k, i, part)

def dog(k):
    k.preview_res = 640; k.views = [(-.75, -1, .3), (0, -1, .08), (1, .15, .15)]; rnd = random.Random(5)
    k.pivots = {"head": {"at": (0, -.62, 1.35), "axis": (1, 0, 0)}, "tail": {"at": (0, .82, 1.2), "axis": (0, 0, 1)}, "ear_l": {"at": (-.42, -.92, 2.12), "axis": (0, 1, 0)}, "ear_r": {"at": (.42, -.92, 2.12), "axis": (0, 1, 0)}, "jaw": {"at": (0, -1.2, 1.52), "axis": (1, 0, 0)}}
    blob(k, path((0, -.5, 1.02), (0, .62, .98), .47, .43) + [(0, -.58, 1.2, .42), (0, -.68, 1.42, .40)], "bifur", "body")
    blob(k, [(0, -.80, 1.08, .28, .95, .7, 1.15), (0, -.76, .82, .24), (0, -.4, .66, .24, 1, 1.5, .7)], "bicream", "body")
    for n, x, y in (("leg_fl", -.27, -.55), ("leg_fr", .27, -.55), ("leg_bl", -.28, .58), ("leg_br", .28, .58)):
        blob(k, path((x, y, .85), (x, y, .3), .20 if y < 0 else .26, .145), "bifur", n); blob(k, [(x, y, .2, .165), (x, y - .09, .12, .17, 1, 1.25, .7)], "bicream", n, .035); k.pivots[n] = {"at": (x, y, .85), "axis": (1, 0, 0)}
        for s in (-.055, .055): k.ball(.018, "bidark", T(x + s, y - .285, .1), squash=(.7, 1, 2))["part"] = n
    blob(k, [(0, -.98, 1.92, .54, 1.06, .95, .94), (-.26, -1.1, 1.72, .27), (.26, -1.1, 1.72, .27)], "bifur", "head")
    blob(k, [(0, -1.42, 1.72, .25, 1.1, 1.05, .8), (-.12, -1.44, 1.68, .18), (.12, -1.44, 1.68, .18), (0, -1.38, 2.0, .13, .8, .7, 1.8)], "bicream", "head", .035, 5)
    k.ball(.115, "bidark", T(0, -1.69, 1.83), sub=3, squash=(1.25, .85, .85))["part"] = "head"; k.ball(.03, "biwhite", T(-.04, -1.775, 1.875), sub=2)["part"] = "head"
    blob(k, [(0, -1.32, 1.53, .16, 1.15, 1.1, .55)], "bicream", "jaw", .03, 4); k.ball(.1, "bitongue", T(.03, -1.5, 1.545) @ R("X", 28), sub=3, squash=(.85, 1.3, .28))["part"] = "jaw"
    for s in (-1, 1):
        i = len(k.pieces); k.ball(.125, "bidark", T(s * .235, -1.42, 2.02), sub=3, squash=(.95, .6, 1.15)); k.ball(.042, "biwhite", T(s * .235 - .035, -1.492, 2.075), sub=2); k.ball(.02, "biwhite", T(s * .235 + .035, -1.492, 1.98), sub=2)
        k.ball(.075, "bifur2", T(s * .25, -1.41, 2.25) @ R("Y", s * 14), sub=2, squash=(1.35, .6, .5)); tag(k, i, "head")
        n = "ear_l" if s < 0 else "ear_r"; blob(k, [(s * .47, -.92, 2.2, .15), (s * .60, -.95, 2.06, .19, .6, 1, 1), (s * .67, -.97, 1.86, .2, .5, 1, 1.1), (s * .68, -.98, 1.66, .15, .5, 1, 1)], "bifur2", n, .035)
        for z in (1.6, 1.68, 1.76): tuft(k, (s * .69, -.98 + (z - 1.68), z), (s * .3, 0, -1), .2, .055, "bifur2", n)
        for a in range(3): tuft(k, (s * (.42 + .03 * a), -1.12, 1.72 - .1 * a), (s, -.2, -.7), .26, .07, "bifur", "head")
    for x, d, L in ((-.12, -.5, .34), (0, -.1, .42), (.12, .35, .36), (.05, .9, .28)): tuft(k, (x, -1.05, 2.36), (d, -.25, 1), L, .085, "bifur", "head")
    for _ in range(9): y = rnd.uniform(-.2, .75); s = rnd.choice((-1, 1)); tuft(k, (s * rnd.uniform(.05, .3), y, 1.36), (s * .6, 1, .35), .24, .075, "bifur", "body")
    for a in range(5): tuft(k, (-.2 + a * .1, -1.0, 1.05 - .1 * abs(a - 2) * -1), ((a - 2) * .3, -.5, -1), .28, .07, "bicream", "body")
    blob(k, path((0, .84, 1.2), (0, 1.12, 1.62), .13, .15), "bifur", "tail", .035)
    for a in range(6): tuft(k, (0, 1.12, 1.62), (math.cos(a * 1.05) * .5, math.sin(a * 1.05) * .4 + .15, 1), .32, .08, "bicream" if a % 2 else "bifur", "tail")
    C = [(.425 * math.cos(t), -.655 + .425 * math.sin(t), 1.36 + .13 * math.sin(t)) for t in [i / 40 * math.tau for i in range(40)]]; i = len(k.pieces); loop(k, C, .07, "bicollar", T(0, 0, 0), seg=10); tag(k, i, "collar"); tag_disc(k, T(0, -1.17, .98), .19, "collar")

def duck(k):
    k.preview_res = 640; k.views = [(-.8, -1, .3), (-1, 0, .1)]; k.pivots = {"wing_l": {"at": (-.4, -.1, .95), "axis": (0, 1, 0)}, "wing_r": {"at": (.4, -.1, .95), "axis": (0, 1, 0)}, "head": {"at": (0, -.5, 1.1), "axis": (1, 0, 0)}}
    blob(k, [(0, 0, .66, .46, .95, 1.35, .9), (0, -.42, .8, .33), (0, .55, .82, .22, 1, 1.3, .7), (0, .8, 1.0, .1, 1, 1.3, 1)], "duwhite", "body"); blob(k, path((0, -.5, 1.0), (0, -.58, 1.5), .22, .2) + [(0, -.64, 1.66, .32, 1, 1.05, .95)], "duwhite", "head", .035)
    i = len(k.pieces); k.ball(.2, "dubeak", T(0, -1.0, 1.60), sub=3, squash=(.95, 1.25, .33)); k.ball(.17, "dubeak", T(0, -.96, 1.52), sub=3, squash=(.9, 1.15, .25))
    for s in (-1, 1):
        k.ball(.075, "bidark", T(s * .2, -.87, 1.77), sub=3, squash=(.8, .7, 1.1)); k.ball(.024, "biwhite", T(s * .2 - .02, -.925, 1.80), sub=2); k.box((.24, .07, .075), "bidark", T(s * .19, -.9, 1.90) @ R("Y", s * -26) @ R("X", -10), bevel=.025)      # cross brows
    tag(k, i, "head"); i = len(k.pieces)
    for s in (-1, 1):
        n = "wing_l" if s < 0 else "wing_r"; blob(k, [(s * .44, .0, .78, .26, .35, 1.3, .9), (s * .46, .34, .74, .2, .35, 1.4, .7)], "dushade", n, .035)
        for j in range(3): k.ball(.13, "duwhite", T(s * .5, .28 + .12 * j, .84 - .11 * j) @ R("X", 12), sub=2, squash=(.3, 2.0, .42))["part"] = n
        j = len(k.pieces); k.rod((s * .18, .05, .3), (s * .18, -.02, .06), .04, "dubeak")
        for a in (-25, 0, 25): k.box((.07, .3, .045), "dubeak", T(s * .18, -.02, .03) @ R("Z", a) @ T(0, -.14, 0), bevel=.018)
        tag(k, j, "legs")

def collar(k):       # lying open on the road: strap on edge, buckle, tag propped facing the lens
    n = 60; w, th = .17, .035; P = [(.62 * math.cos(a) * (1 + .06 * math.sin(3 * a)), .42 + .5 * math.sin(a), 0) for a in [math.radians(-68 + 316 * i / n) for i in range(n + 1)]]; bm = bmesh.new(); rows = []
    for i, p in enumerate(P):
        d = (Vector(P[min(i + 1, n)]) - Vector(P[max(i - 1, 0)])).normalized(); s = Vector((d.y, -d.x, 0)); rows.append([bm.verts.new(Vector(p) + s * a * th + Vector((0, 0, b))) for a, b in ((-1, .01), (1, .01), (1.3, w * .5), (1, w), (-1, w), (-1.3, w * .5))])
    for a, b in zip(rows, rows[1:]):
        for j in range(6): bm.faces.new((a[j], a[(j + 1) % 6], b[(j + 1) % 6], b[j]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k.finish(k._obj("strap", bm), "bicollar", T(0, 0, 0), .012, 2)
    a, b = Vector(P[-1]), Vector(P[0]); loop(k, [tuple(a + Vector((x, -.02, z))) for x, z in ((-.13, .0), (.1, .0), (.1, .2), (-.13, .2))], .024, "bitag", T(0, 0, 0)); k.rod(tuple(a + Vector((-.02, -.02, 0))), tuple(a + Vector((-.02, -.02, .2))), .018, "bitag")
    for i in range(4): k.ball(.02, "biink", T(*(Vector(P[3 + i * 3]) + Vector((.03, -.045, w * .5)))), sub=1)
    tag_disc(k, T(.02, -.22, .27) @ R("X", -24), .27, "body")

def fork(k):         # along Y, tines at -Y, 2.1 long; big enough to frame a face behind it
    for x in (-.135, -.045, .045, .135): loop(k, [(x, y, z) for y, z in ((-.52, .10), (-.66, .03), (-.82, .0), (-.98, .03), (-1.08, .08))], .027, "pifork", T(0, 0, 0), closed=False, seg=10); k.ball(.027, "pifork", T(x, -1.08, .08), sub=2)
    us, vs = [i / 16 for i in range(17)], [i / 24 for i in range(25)]
    def body(u, v):
        y = -.56 + 1.55 * v; q = min(1, v / .30); w = .135 * (1 - q * q * (3 - 2 * q)) + .042 + .055 * max(0, (v - .45) / .55) ** 1.4; h = .028 + .012 * v; a = u * math.tau; return w * math.cos(a), y, .10 + .06 * math.sin(math.pi * v) + h * math.sin(a)
    k.surface(us, vs, body, "pifork", down=True); k.pieces[-1].data.shade_smooth(); k.ball(.095, "pifork", T(0, .99, .10), sub=3, squash=(1, .55, .42)); k.ball(.17, "pifork", T(0, -.52, .1), sub=3, squash=(1.02, .5, .2))
MAKE = {"biscuit": dog, "duck": duck, "biscuit_collar": collar, "big_fork": fork}
