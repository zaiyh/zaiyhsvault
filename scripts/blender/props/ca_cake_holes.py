"""Candles: Mum's cake (s23-s36): 41 empty holes in the same three rings as his candles, a crumb of yellow wax by each, MUM piped on the front (-Y)."""
import math, candles_kit as c
from kit import T
from mathutils import Vector
def make(k):
    c.dome(k, letters=True); k.views, k.preview_res = [(0, -1.0, .30), (.75, -1.0, .62)], 700
    for i, p in enumerate(c.spots()):
        M = c.lean(p)
        k.torus(0.080, 0.011, "glazedark", M @ T(0, 0, 0.002), segs=20); k.cyl(0.078, 0.02, "holedark", M, segs=20, bevel=0).data.shade_flat()
        a = i * 2.4; k.ball(0.024, "cayellow", M @ T(0.112 * math.cos(a), 0.112 * math.sin(a), 0.010), sub=1)
    def on(x, z): r = c.WALL + .012; return (x, -math.sqrt(r * r - x * x), z)          # a point on the side, at width x and height z
    def line(*pts):                                                                     # one piped stroke: a tube that follows the side, round at both ends
        q = [(a[0] + (b[0] - a[0]) * t / 10, a[1] + (b[1] - a[1]) * t / 10) for a, b in zip(pts, pts[1:]) for t in range(10)] + [pts[-1]]
        q = [tuple(sum(q[min(max(i + d, 0), len(q) - 1)][c_] for d in (-2, -1, 0, 1, 2)) / 5 for c_ in (0, 1)) for i in range(len(q))]
        P = [Vector(on(*u)) for u in q]; n = len(P)
        def fn(u, j):
            t = (P[min(j + 1, n - 1)] - P[max(j - 1, 0)]).normalized(); o = Vector((P[j].x, P[j].y, 0)).normalized(); e = 2 * math.pi * u
            return tuple(P[j] + (o * math.cos(e) + t.cross(o) * math.sin(e)) * 0.034)
        c.smooth(k.surface([i / 14 for i in range(15)], range(n), fn, "cayellow"))
        for u in (P[0], P[-1]): k.ball(0.034, "cayellow", T(*u), sub=3)
    lo, hi = 0.295, 0.56
    for x in (-0.42, 0.42): line((x - 0.15, lo), (x - 0.13, hi), (x, lo + 0.1), (x + 0.13, hi), (x + 0.15, lo))
    line((-0.13, hi), (-0.13, lo + 0.09), (-0.07, lo + 0.01), (0.07, lo + 0.01), (0.13, lo + 0.09), (0.13, hi))
