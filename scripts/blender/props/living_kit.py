"""Living room furniture kit (first used in Monster Dad): soft cushions, pleated curtains, turned legs. Fronts face -Y, floor at z = 0, studs.
One stub module per prop (lr_sofa.py ...) so run.py can build them by name."""
import bmesh, math, random
from mathutils import Vector, noise
import kit
from kit import T, R
COL = {"lrgreen": ("SmoothPlastic", (92, 128, 88)), "lrgreen2": ("SmoothPlastic", (70, 100, 70)), "lrmustard": ("SmoothPlastic", (218, 162, 62)), "lrcream": ("SmoothPlastic", (232, 214, 180)), "lrrust": ("SmoothPlastic", (186, 88, 58)),
       "lrwood": ("Wood", (142, 92, 58)), "lrwood2": ("Wood", (104, 66, 44)), "lrwhite": ("SmoothPlastic", (238, 228, 208)), "lrbrass": ("SmoothPlastic", (206, 160, 78)), "lrshade": ("SmoothPlastic", (255, 226, 170)),
       "lrdark": ("SmoothPlastic", (44, 40, 44)), "lrscreen": ("SmoothPlastic", (150, 196, 214)), "lrtelly": ("SmoothPlastic", (176, 84, 62))}
for n, v in COL.items(): kit.ROBLOX[n] = v; kit.MAT_DEFS[n] = kit._flat((.3, .3, .3), (.35, .35, .35), 4)

def cushion(k, size, mat, M, n=12, power=5, sag=0.0, wrinkle=.035, piping=None):
    """A stuffed cushion: rounded box, middle fuller than the edges, shallow creases, an optional corded seam."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2.0); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=n, use_grid_fill=True); o = Vector((random.random() * 40, 0, 0))
    for v in bm.verts:
        p = v.co.copy(); q = (abs(p.x) ** power + abs(p.y) ** power + abs(p.z) ** power) ** (1 / power); c = p / q; f = 1 + .10 * (1 - c.x ** 2) * (1 - c.y ** 2) * (1 - abs(c.z) ** 6)
        c = Vector((c.x * size[0] / 2, c.y * size[1] / 2, c.z * size[2] / 2 * f)); c += p.normalized() * wrinkle * (noise.noise(c * 1.6 + o) + .5 * noise.noise(c * 4 + o))
        if sag and c.z > 0: c.z -= sag * math.exp(-((c.x / (size[0] * .28)) ** 2 + (c.y / (size[1] * .3)) ** 2))
        v.co = c
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k.finish(k._obj("cushion", bm), mat, M, 0, 0, "X")
    if piping: loop(k, [(math.copysign(abs(math.cos(a)) ** (2 / power), math.cos(a)) * size[0] / 2 * 1.005, math.copysign(abs(math.sin(a)) ** (2 / power), math.sin(a)) * size[1] / 2 * 1.005, 0) for a in [i / 48 * math.tau for i in range(48)]], .035, piping, M)

def loop(k, pts, r, mat, M, closed=True, seg=6):
    """A cord along a list of points."""
    bm = bmesh.new(); n = len(pts); P = [Vector(p) for p in pts]; rings = []
    for i, p in enumerate(P):
        d = (P[(i + 1) % n] - P[i - 1]) if closed else (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]); d.normalize(); up = Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((0, 1, 0)); a = d.cross(up).normalized(); b = a.cross(d)
        rings.append([bm.verts.new(p + (a * math.cos(t) + b * math.sin(t)) * r) for t in [j / seg * math.tau for j in range(seg)]])
    for i in range(n if closed else n - 1):
        for j in range(seg): bm.faces.new((rings[i][j], rings[i][(j + 1) % seg], rings[(i + 1) % n][(j + 1) % seg], rings[(i + 1) % n][j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k.finish(k._obj("cord", bm), mat, M, 0, 0, "X")

def leg(k, x, y, h, mat="lrwood2", r=.17): k.lathe([(r * .55, 0), (r * .7, h * .2), (r * .6, h * .25), (r, h * .55), (r * 1.15, h * .85), (r * .9, h * .9), (r * 1.2, h)], mat, T(x, y, 0), segs=20)

def sofa(k):      # 7.4 wide, seat top 2.05, two seats
    k.box((7.0, 2.7, .55), "lrgreen2", T(0, 0, .85), bevel=.14, seg=4)
    for s in (-1, 1):
        for y in (-1.1, 1.1): leg(k, s * 3.1, y, .6)
        cushion(k, (3.05, 2.6, .95), "lrgreen", T(s * 1.53, -.18, 1.58), sag=.12, piping="lrgreen2"); cushion(k, (3.0, .95, 2.3), "lrgreen", T(s * 1.52, .98, 3.0) @ R("X", -9), piping=None)
        cushion(k, (.95, 2.95, 1.75), "lrgreen", T(s * 3.45, -.05, 1.75), power=4); k.lathe([(.38, -1.46), (.44, -1.4), (.47, 0), (.44, 1.4), (.38, 1.46)], "lrgreen", T(s * 3.47, -.05, 2.66) @ R("X", 90), segs=24)
        loop(k, [(.33 * math.cos(a), .33 * math.sin(a), 0) for a in [i / 24 * math.tau for i in range(24)]], .035, "lrgreen2", T(s * 3.47, -1.53, 2.66) @ R("X", 90)); k.ball(.09, "lrgreen2", T(s * 3.47, -1.53, 2.66))
        for x in (-.7, .7): k.ball(.08, "lrgreen2", T(s * 1.52 + x, .44, 3.2), squash=(1, .6, 1))
    k.box((7.2, .5, 2.9), "lrgreen2", T(0, 1.45, 2.3) @ R("X", -6), bevel=.2, seg=4)
    cushion(k, (1.55, .6, 1.5), "lrmustard", T(-2.35, .28, 2.75) @ R("X", -20) @ R("Y", 12), power=3, piping=None); cushion(k, (1.45, .55, 1.4), "lrrust", T(2.4, .3, 2.7) @ R("X", -20) @ R("Y", -14), power=3, piping=None)

def curtain(k):   # one drawn-back panel: 1.9 wide at the top, 7 tall, gathered at a tie; hangs from z = 7
    us, vs = [i / 72 for i in range(73)], [i / 30 for i in range(31)]
    def f(u, v):
        z = 7 * (1 - v); tie = math.exp(-((v - .62) / .13) ** 2); w = 1.9 * (1 - .52 * tie) * (1 + .1 * max(0, v - .7)); x = (u - .5) * w - .30 * tie; d = .17 * (1 - .45 * tie) * (.8 + .4 * v)
        return x + .03 * noise.noise(Vector((u * 5, v * 3, 0))), d * math.sin(u * math.tau * 7 + .7 * noise.noise(Vector((u * 3, v * 2, 5)))) - .05, z
    k.surface(us, vs, f, "lrmustard"); k.pieces[-1].data.shade_smooth(); k.surface(us, vs, lambda u, v: (lambda p: (p[0], p[1] + .02, p[2]))(f(u, v)), "lrmustard", down=True); k.pieces[-1].data.shade_smooth()
    loop(k, [(-.30 + .56 * math.cos(a), .2 * math.sin(a) - .05, 2.66 + .07 * math.sin(a * 2)) for a in [i / 32 * math.tau for i in range(32)]], .085, "lrcream", T(0, 0, 0))
    for i in range(7): loop(k, [(-.84 + i * .28 + .0, .13 * math.cos(a), 7.12 + .15 * math.sin(a)) for a in [j / 16 * math.tau for j in range(16)]], .03, "lrbrass", T(0, 0, 0))

def window(w, h, nx, ny):   # frame only, sill at the front; inner opening w x h, bottom at z = 0
    def make(k):
        for s in (-1, 1): k.box((.42, .7, h + .8), "lrwhite", T(s * (w / 2 + .2), 0, h / 2), bevel=.08); k.box((.16, .82, h + .5), "lrwhite", T(s * (w / 2 + .3), 0, h / 2), bevel=.05)
        k.box((w + 1.1, .78, .45), "lrwhite", T(0, 0, h + .2), bevel=.1); k.box((w + 1.4, .95, .16), "lrwhite", T(0, -.03, h + .48), bevel=.06); k.box((w + 1.4, 1.25, .24), "lrwhite", T(0, -.28, -.14), bevel=.1, seg=4); k.box((w + .9, .7, .3), "lrwhite", T(0, 0, -.38), bevel=.06)
        for i in range(1, nx): k.box((.17, .22, h), "lrwhite", T(-w / 2 + w * i / nx, 0, h / 2), bevel=.05)
        for i in range(1, ny): k.box((w, .2, .15), "lrwhite", T(0, 0, h * i / ny), bevel=.05)
    return make

def telly(k):     # an old set with a rounded face, on a low cabinet; screen faces -Y
    k.box((4.2, 1.7, 1.5), "lrwood", T(0, 0, 1.15), bevel=.1); k.box((4.4, 1.85, .18), "lrwood2", T(0, 0, 1.96), bevel=.07)
    for s in (-1, 1):
        k.box((1.85, .1, 1.1), "lrwood2", T(s * 1.0, -.84, 1.15), bevel=.05); k.ball(.1, "lrbrass", T(s * .22, -.95, 1.15))
        for y in (-.6, .6): leg(k, s * 1.8, y, .45, r=.13)
    k.box((3.1, 1.5, 2.3), "lrtelly", T(0, .05, 3.35), bevel=.3, seg=6); k.box((2.25, .2, 1.8), "lrdark", T(-.3, -.68, 3.35), bevel=.09, seg=4); cushion(k, (2.05, .3, 1.6), "lrscreen", T(-.3, -.72, 3.35), power=5, wrinkle=0)
    for z in (3.95, 3.4): k.cyl(.19, .16, "lrcream", T(1.17, -.76, z) @ R("X", 90), bevel=.05); k.box((.06, .06, .28), "lrdark", T(1.17, -.86, z), bevel=.015)
    for i in range(4): k.box((.5, .06, .05), "lrdark", T(1.17, -.72, 2.95 - i * .12), bevel=.015)
    for s in (-1, 1): k.rod((0, .1, 4.45), (s * .75, .1, 5.7), .035, "lrbrass", segs=10); k.ball(.08, "lrbrass", T(s * .75, .1, 5.7))
    k.ball(.28, "lrdark", T(0, .1, 4.48), sub=3, squash=(1, 1, .6))

def table(k):     # round breakfast table, top at 2.7
    k.lathe([(1.75, 2.48), (1.86, 2.54), (1.86, 2.64), (1.8, 2.7), (0.01, 2.7)], "lrwood", T(0, 0, 0), segs=48); k.lathe([(.2, .3), (.26, .6), (.17, .9), (.3, 1.35), (.34, 1.6), (.18, 2.0), (.32, 2.48)], "lrwhite", T(0, 0, 0), segs=28)
    for i in range(4): a = i * math.pi / 2 + .78; k.beam((0, 0, .55), (1.25 * math.cos(a), 1.25 * math.sin(a), .16), .26, .24, "lrwhite", bevel=.08); k.ball(.17, "lrwhite", T(1.25 * math.cos(a), 1.25 * math.sin(a), .15))
    k.lathe([(.3, 2.7), (.44, 2.74), (.62, 3.0), (.6, 3.02), (.42, 2.8), (.01, 2.78)], "lrcream", T(-.1, -.75, 0), segs=32); k.lathe([(.2, 2.7), (.25, 2.75), (.25, 3.2), (.21, 3.2), (.2, 2.8), (.01, 2.8)], "lrrust", T(.95, -.35, 0), segs=28)
    loop(k, [(1.2 + .16 * math.cos(a), -.35, 2.97 + .16 * math.sin(a)) for a in [j / 16 * math.tau for j in range(16)]], .04, "lrrust", T(0, 0, 0))

def chair(k):     # seat top 1.7, back at +Y
    cushion(k, (1.7, 1.6, .28), "lrrust", T(0, 0, 1.6), power=6, wrinkle=.015); k.box((1.8, 1.7, .18), "lrwhite", T(0, 0, 1.42), bevel=.07)
    for s in (-1, 1): k.rod((s * .8, -.72, 0), (s * .7, -.65, 1.4), .11, "lrwhite", segs=16); k.rod((s * .82, .84, 0), (s * .72, .72, 1.4), .11, "lrwhite", segs=16); k.rod((s * .72, .72, 1.4), (s * .8, 1.0, 3.7), .11, "lrwhite", segs=16); k.ball(.15, "lrwhite", T(s * .8, 1.0, 3.75))
    for z, y in ((3.45, .97), (2.6, .87)): k.box((1.6, .14, .34), "lrwhite", T(0, y, z) @ R("X", -7), bevel=.06)

def lamp(k):      # floor lamp, shade 6.2-7.6; put the light at z = 6.8
    k.lathe([(.85, 0), (.85, .1), (.6, .2), (.16, .3), (.1, .5)], "lrwood2", T(0, 0, 0), segs=36); k.lathe([(.085, .4), (.085, 2.2), (.15, 2.3), (.085, 2.4), (.085, 6.3)], "lrbrass", T(0, 0, 0), segs=20)
    us, vs = [i / 96 for i in range(97)], [i / 8 for i in range(9)]
    for d in (False, True): k.surface(us, vs, lambda u, v: ((1.2 - .5 * v + .03 * math.cos(u * math.tau * 24)) * math.cos(u * math.tau), (1.2 - .5 * v + .03 * math.cos(u * math.tau * 24)) * math.sin(u * math.tau), 6.1 + 1.5 * v), "lrshade", down=d); k.pieces[-1].data.shade_smooth()
    for z, r in ((6.1, 1.22), (7.6, .72)): loop(k, [(r * math.cos(a), r * math.sin(a), z) for a in [i / 40 * math.tau for i in range(40)]], .05, "lrrust", T(0, 0, 0))

def rail(k):      # coat rail: 4.6 wide board with four hooks; the pegs' tips are at y = -.75, z = 0
    k.box((4.6, .22, .75), "lrwood", T(0, 0, 0), bevel=.09); k.box((4.8, .5, .16), "lrwood2", T(0, -.1, .45), bevel=.06)
    for i in range(4): x = -1.65 + i * 1.1; k.cyl(.2, .1, "lrbrass", T(x, -.13, 0) @ R("X", 90), bevel=.03); loop(k, [(x, -.13, 0), (x, -.35, -.06), (x, -.58, -.04), (x, -.72, .08), (x, -.76, .24)], .06, "lrbrass", T(0, 0, 0), closed=False, seg=10); k.ball(.11, "lrbrass", T(x, -.76, .27))
MAKE = {"lr_sofa": sofa, "lr_curtain": curtain, "lr_window": window(8, 5.4, 4, 2), "lr_window_small": window(4.6, 3.3, 2, 1), "lr_telly": telly, "lr_table": table, "lr_chair": chair, "lr_lamp": lamp, "lr_rail": rail}

kit.ROBLOX["lrnavy"] = ("SmoothPlastic", (70, 104, 148)); kit.ROBLOX["lrsheet"] = ("SmoothPlastic", (240, 234, 222))
for n in ("lrnavy", "lrsheet"): kit.MAT_DEFS[n] = kit._flat((.3, .3, .3), (.35, .35, .35), 4)
def bed(k):       # a child's bed, 4.4 wide, 8 long, head at +Y; mattress top 2.05, blanket top 2.3 (Scaredy-Cat, 2026-12-30)
    for s in (-1, 1): leg(k, s * 1.95, -3.75, .75); k.box((.22, 7.6, .62), "lrwood", T(s * 2.1, 0, 1.0), bevel=.08); k.lathe([(.2, 0), (.2, 4.0), (.27, 4.1), (.3, 4.32), (.2, 4.55), (.04, 4.62)], "lrwood", T(s * 2.1, 3.9, 0), segs=20); k.lathe([(.2, 0), (.2, 2.5), (.27, 2.6), (.3, 2.8), (.2, 3.0), (.04, 3.06)], "lrwood", T(s * 2.1, -3.9, 0), segs=20)
    k.box((4.1, .2, 1.9), "lrwood", T(0, 3.92, 2.75), bevel=.09); k.box((4.3, .34, .28), "lrwood2", T(0, 3.92, 3.75), bevel=.1); k.box((4.1, .2, .95), "lrwood", T(0, -3.92, 1.7), bevel=.09); k.box((4.3, .34, .26), "lrwood2", T(0, -3.92, 2.25), bevel=.1)
    cushion(k, (4.0, 7.5, .95), "lrsheet", T(0, 0, 1.55), power=9, piping="lrcream"); cushion(k, (2.7, 1.5, .7), "lrsheet", T(0, 2.9, 2.35) @ R("X", 8), power=3, sag=.1)
    cushion(k, (4.45, 5.3, .7), "lrnavy", T(0, -1.0, 1.98), n=22, power=8, wrinkle=.11); cushion(k, (4.5, .75, .5), "lrcream", T(0, 1.6, 2.16), power=4, wrinkle=.06)
MAKE["lr_bed"] = bed
