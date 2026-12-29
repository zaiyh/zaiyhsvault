"""Town hall clock and tower roof (first used in Monster Dad). Fronts face -Y, studs."""
import bmesh, math, random
from mathutils import Matrix
import kit
from kit import T, R
COL = {"tcstone": ("Concrete", (206, 194, 170)), "tcbrass": ("Metal", (184, 142, 66)), "tcface": ("SmoothPlastic", (214, 200, 168)), "tcring": ("SmoothPlastic", (196, 178, 142)), "tcink": ("SmoothPlastic", (44, 40, 52)), "tcgap": ("SmoothPlastic", (84, 70, 58)),
       "tsslate1": ("Slate", (112, 72, 64)), "tsslate2": ("Slate", (98, 64, 60)), "tsslate3": ("Slate", (126, 84, 72)), "tslead": ("Metal", (84, 88, 98)), "tsgold": ("Metal", (214, 168, 70))}
for n, v in COL.items(): kit.ROBLOX[n] = v; kit.MAT_DEFS[n] = kit._flat((.3, .3, .3), (.35, .35, .35), 4)

def turned(k, prof, mat, segs=72):
    """a ring or dish facing -Y from [(radius, how far it stands out)]; closed loop when first and last radius match"""
    bm = bmesh.new(); rows = [[bm.verts.new((r * math.sin(a * 2 * math.pi / segs), -h, r * math.cos(a * 2 * math.pi / segs))) for r, h in prof] for a in range(segs)]
    for a in range(segs):
        for i in range(len(prof)):
            j = (i + 1) % len(prof); bm.faces.new((rows[a][i], rows[a][j], rows[(a + 1) % segs][j], rows[(a + 1) % segs][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k.finish(k._obj("turned", bm), mat, Matrix(), .03, 2, "X")

def plate(k, pts, thick, mat, M, bevel=.02):
    """a flat cut-out shape in the X-Z plane, standing out toward -Y"""
    bm = bmesh.new(); f = [bm.verts.new((x, 0, z)) for x, z in pts]; b = [bm.verts.new((x, -thick, z)) for x, z in pts]; n = len(pts)
    bm.faces.new(f); bm.faces.new(b)
    for i in range(n): bm.faces.new((f[i], f[(i + 1) % n], b[(i + 1) % n], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k.finish(k._obj("plate", bm), mat, M, bevel, 2, "X")

ROM = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
def numeral(k, s, M):
    """serif strokes, .62 high"""
    W = {"I": .15, "V": .36, "X": .36}; x = -sum(W[c] for c in s) / 2
    for c in s:
        w = W[c]; m = x + w / 2; x += w
        def bar(x0, x1, t):
            a = math.degrees(math.atan2(x1 - x0, .62)); k.box((t, .07, .62 / math.cos(math.radians(a))), "tcink", M @ T(m + (x0 + x1) / 2, 0, 0) @ R("Y", a), bevel=.012, seg=1)
        if c == "I": bar(0, 0, .085)
        elif c == "V": bar(0, -.12, .1); bar(0, .12, .055)
        else: bar(.12, -.12, .1); bar(-.12, .12, .055)
        for z in (-.31, .31):
            if c == "V" and z < 0: continue
            k.box((w * .92, .07, .045), "tcink", M @ T(m, 0, z), bevel=.01, seg=1)

def hand(k, L, w, ang, y):
    """a pierced spade hand: tail, slim stem, round eye, leaf point"""
    M = R("Y", ang) @ T(0, -y, 0)
    plate(k, [(-.09, -.62), (.09, -.62), (.055, 0), (w * .5, L * .55), (w * 1.5, L * .72), (w * .9, L * .84), (0, L), (-w * .9, L * .84), (-w * 1.5, L * .72), (-w * .5, L * .55), (-.055, 0)], .09, "tcink", M)
    k.cyl(.15, .1, "tcink", M @ T(0, -.05, -.62) @ R("X", 90), segs=20, bevel=.02); k.cyl(.17, .12, "tcink", M @ T(0, -.05, L * .46) @ R("X", 90), segs=20, bevel=.02); k.cyl(.075, .14, "tcbrass", M @ T(0, -.05, L * .46) @ R("X", 90), segs=16, bevel=.01)

def clock(k):
    turned(k, [(2.62, 0), (3.02, 0), (3.02, .34), (2.94, .46), (2.8, .5), (2.62, .42)], "tcstone")                    # carved stone hoop
    for a in range(0, 360, 90): k.box((.62, .62, .74), "tcstone", R("Y", a) @ T(0, -.31, 2.86), bevel=.07, seg=2)       # four keystones
    turned(k, [(2.3, .1), (2.64, .1), (2.64, .56), (2.56, .62), (2.5, .5), (2.42, .5), (2.38, .36), (2.3, .3)], "tcbrass")  # stepped brass rim
    k.cyl(2.4, .2, "tcface", T(0, -.1, 0) @ R("X", 90), segs=72, bevel=.0)
    turned(k, [(1.42, .15), (2.12, .15), (2.12, .235), (1.42, .235)], "tcring"); turned(k, [(1.36, .15), (1.43, .15), (1.43, .27), (1.36, .27)], "tcbrass"); turned(k, [(2.11, .15), (2.15, .15), (2.15, .26), (2.11, .26)], "tcink")
    for i in range(60): five = i % 5 == 0; k.box((.085 if five else .035, .07, .15 if five else .1), "tcbrass" if five else "tcink", R("Y", i * 6) @ T(0, -.22, 2.23), bevel=.008, seg=1)
    for i, s in enumerate(ROM): numeral(k, s, R("Y", i * 30) @ T(0, -.26, 1.77))
    for i in range(12): plate(k, [(0, .3), (.13, .62), (0, 1.12), (-.13, .62)], .05, "tcring", R("Y", i * 30) @ T(0, -.2, 0))   # rosette
    hand(k, 1.36, .15, 57.5, .32); hand(k, 2.06, .1, 330, .44)
    k.cyl(.26, .3, "tcbrass", T(0, -.48, 0) @ R("X", 90), segs=28, bevel=.06); k.ball(.15, "tcbrass", T(0, -.62, 0), sub=3)

def spire(k):
    """bell-cast slate roof 8 wide, 7.6 high: lapped slates, lead hips, gilt ball and weathervane"""
    rnd = random.Random(7); H, N = 7.2, 19; half = lambda z: 3.95 * (1 - z / H) ** .96 + .5 * max(0, 1 - z / 1.5) ** 2
    k.box((8.7, 8.7, .3), "tcstone", T(0, 0, -.12), bevel=.08, seg=2)
    for s in range(4):
        S = R("Z", s * 90)
        for r in range(N):
            z0, z1 = r * H / N, (r + 1) * H / N; a, b = half(z0), half(min(z1, H)); sl = math.hypot(a - b, z1 - z0); tilt = math.degrees(math.atan2(a - b, z1 - z0)); n = max(1, round(2 * a / .62)); w = 2 * a / n; keep = b if b > .1 else a
            for i in range(n):
                x = -a + (i + .5) * w + (w * .5 if r % 2 else 0)
                if x > a: x -= 2 * a
                e = max(0, abs(x) + w * .48 - (a - .02)); ww = w * .96 - e; xx = x - math.copysign(e / 2, x)
                if ww < .08: continue
                k.box((ww, .1, sl * 1.35), rnd.choice(("tsslate1", "tsslate1", "tsslate2", "tsslate3")), S @ T(xx, -(a + b) / 2 - .05 - rnd.random() * .025, (z0 + z1) / 2) @ R("X", -tilt - 4), bevel=0, seg=1)
        for r in range(N):                                                                                               # lead roll on each corner
            z0, z1 = r * H / N, (r + 1) * H / N; a, b = half(z0), half(min(z1, H)); L = math.hypot((a - b) * math.sqrt(2), z1 - z0); t = math.degrees(math.atan2((a - b) * math.sqrt(2), z1 - z0))
            k.cyl(.13, L * 1.06, "tslead", S @ T((a + b) / 2 + .03, -(a + b) / 2 - .03, (z0 + z1) / 2) @ R("Z", 45) @ R("X", -t), segs=10, bevel=0)
    for z, r, m in ((H + .05, .42, "tslead"), (H + .55, .46, "tsgold")): k.ball(r, m, T(0, 0, z), sub=3)
    k.cyl(.06, 2.4, "tslead", T(0, 0, H + 2), segs=10, bevel=0); k.box((1.7, .07, .07), "tslead", T(0, 0, H + 2.2), bevel=.01, seg=1); k.ball(.14, "tsgold", T(0, 0, H + 3.2), sub=2)
    plate(k, [(.45, -.2), (1.1, 0), (.45, .2)], .07, "tsgold", T(0, 0, H + 2.2)); plate(k, [(-1.05, -.24), (-.6, -.1), (-.6, .1), (-1.05, .24)], .07, "tsgold", T(0, 0, H + 2.2))
