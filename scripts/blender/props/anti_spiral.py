"""Sky Drill ending: the higher-dimensional being behind the sky, in the style zaiyh asked for (2026-12-11): an
Anti-Spiral-like void figure. A pitch-black head and shoulders with a glowing white sketch outline, round white eyes,
a jagged mouth, and one arm reaching out whose fist pinches a sheet of starry space and pulls it forward into a
pocket. About 60 wide x 40 tall at build scale (scale up in Studio). Faces -Y."""
import math, random
import bmesh
from kit import T, R
from townlib import prism

X, Y = (1, 0, 0), (0, 1, 0)
SQ = (1.0, 0.7, 1.25)


def rimmed_ball(k, r, M, squash, push=1.2, grow=1.0):
    k.ball(r, "void", M, sub=4, squash=squash)
    k.ball(r + grow, "inkwhite", T(0, push, 0) @ M, sub=4, squash=squash)


def make(k):
    random.seed(11)
    # shoulders/upper body behind and below the head, then the head
    rimmed_ball(k, 13.0, T(4, 5, 2), (1.5, 0.7, 0.75), push=1.6, grow=1.2)
    rimmed_ball(k, 12.0, T(0, 0, 16), SQ)
    for x in (-5.2, 5.4):
        k.ball(3.1, "inkwhite", T(x, -7.6, 19.0), sub=3, squash=(1.0, 0.35, 1.0))
    prism(k, [(-4.6, 9.6), (4.2, 10.5), (0.4, 8.7)], 0.5, "inkwhite", T(0, -7.9, 0))
    prism(k, [(-0.4, 9.1), (1.4, 9.1), (0.6, 7.6)], 0.5, "inkwhite", T(0, -7.8, 0))

    # arm: shoulder -> elbow -> fist, reaching to the viewer's left and forward
    sh, el, fi = (-12.0, 2.0, 6.0), (-20.0, -4.0, 2.0), (-26.0, -12.0, 8.0)
    for a, b, r in ((sh, el, 3.2), (el, fi, 2.7)):
        k.rod(a, b, r, "void", bevel=0)
        k.rod((a[0], a[1] + 1.2, a[2]), (b[0], b[1] + 1.2, b[2]), r + 0.45, "inkwhite", bevel=0)
    k.ball(3.3, "void", T(*el), sub=3); k.ball(3.75, "inkwhite", T(el[0], el[1] + 1.2, el[2]), sub=3)
    fx, fy, fz = fi
    k.box((6.0, 5.0, 5.5), "void", T(fx, fy, fz) @ R(Y, -15), bevel=1.6, seg=4)
    k.box((6.8, 5.0, 6.3), "inkwhite", T(fx + 0.1, fy + 0.8, fz) @ R(Y, -15), bevel=1.8, seg=4)
    for i in range(4):                                   # knuckles curled over the pinched cloth
        x = fx - 2.6 + i * 1.75
        k.box((1.7, 3.0, 2.5), "void", T(x, fy - 2.2, fz + 2.6 - i * 0.4) @ R(X, 30), bevel=0.8, seg=3)
        k.box((2.2, 3.0, 3.0), "inkwhite", T(x, fy - 1.8, fz + 2.6 - i * 0.4) @ R(X, 30), bevel=0.95, seg=3)

    # the pocket of space: a ragged, torn patch of starry sky around the fist, pinched and pulled toward it
    ys = -3.0
    def pull(x, z):
        d2 = (x - fx) ** 2 + (z - fz) ** 2
        return ys + (fy + 1.0 - ys) * math.exp(-d2 / 70.0)
    NA, NR = 72, 14
    edge = []
    for i in range(NA):                                  # torn rim: a radius that wobbles, with sharp tears
        a = 2 * math.pi * i / NA
        rr = 22 + 4 * math.sin(3 * a + 1) + 2.5 * math.sin(7 * a) + random.uniform(-2.5, 2.5)
        if random.random() < 0.15: rr -= random.uniform(3, 6)
        edge.append(rr)
    def pt(i, j, off=0.0):
        a = 2 * math.pi * (i % NA) / NA; rr = edge[i % NA] * j / NR
        x, z = fx + rr * math.cos(a), fz + rr * math.sin(a)
        return (x, pull(x, z) + off, z)
    for off, flip in ((0.0, False), (0.25, True)):
        bm = bmesh.new()
        c = bm.verts.new(pt(0, 0, off))
        rings = [[bm.verts.new(pt(i, j, off)) for i in range(NA)] for j in range(1, NR + 1)]
        for i in range(NA):
            f = (c, rings[0][i], rings[0][(i + 1) % NA]); bm.faces.new(f[::-1] if flip else f)
        for j in range(NR - 1):
            for i in range(NA):
                f = (rings[j][i], rings[j + 1][i], rings[j + 1][(i + 1) % NA], rings[j][(i + 1) % NA])
                bm.faces.new(f[::-1] if flip else f)
        k.finish(k._obj("pocket", bm), "spacecloth", T(0, 0, 0), 0, 0, "X")
    for i in range(NA):                                  # glowing white torn edge
        k.rod(pt(i, NR, -0.1), pt(i + 1, NR, -0.1), 0.22, "inkwhite", bevel=0, segs=6)
    for _ in range(170):                                 # stars on the patch
        a, t = random.uniform(0, 2 * math.pi), math.sqrt(random.random()) * 0.92
        i = int(a / (2 * math.pi) * NA)
        rr = edge[i] * t; x, z = fx + rr * math.cos(a), fz + rr * math.sin(a)
        k.ball(random.choice((0.12, 0.16, 0.22, 0.35)), "inkwhite", T(x, pull(x, z) - 0.2, z), sub=1)
    # folds radiating from the fist (creases in the cloth), drawn as thin white sketch lines
    for a in range(0, 360, 45):
        ang = math.radians(a + 10)
        pts = []
        for t in range(1, 9):
            rr = 2.5 + t * 2.2
            x, z = fx + rr * math.cos(ang), fz + rr * math.sin(ang)
            pts.append((x, pull(x, z) - 0.25, z))
        for p, q in zip(pts, pts[1:]):
            k.rod(p, q, 0.12, "inkwhite", bevel=0, segs=6)
