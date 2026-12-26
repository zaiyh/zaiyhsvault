"""Candles: Mum's cake (s23-s36): 41 empty holes in the same three rings as his candles, a crumb of yellow wax by each, MUM piped low on the front (-Y)."""
import math, candles_kit as c
from kit import T
def make(k):
    c.dome(k)
    for i, p in enumerate(c.spots()):
        M = c.lean(p)
        k.torus(0.088, 0.024, "icingshade", M @ T(0, 0, 0.004), segs=20); k.cyl(0.082, 0.02, "holedark", M @ T(0, 0, 0.004), segs=18, bevel=0)
        a = i * 2.4; k.ball(0.028, "cayellow", M @ T(0.125 * math.cos(a), 0.125 * math.sin(a), 0.012), sub=1)
    def on(x, z):
        """a point on the front of the half ball at width x and height z"""
        z0 = z - c.BOARD; return (x, -math.sqrt(max(c.RAD ** 2 - x * x - z0 * z0, 0)) - 0.012, z)
    def line(*pts):
        for a, b in zip(pts, pts[1:]): k.rod(on(*a), on(*b), 0.034, "cayellow", bevel=0)
        for q in pts: k.ball(0.036, "cayellow", T(*on(*q)), sub=2)
    lo, hi = 0.27, 0.55
    for x in (-0.42, 0.42): line((x - 0.15, lo), (x - 0.13, hi), (x, lo + 0.1), (x + 0.13, hi), (x + 0.15, lo))
    line((-0.13, hi), (-0.13, lo + 0.09), (-0.07, lo + 0.01), (0.07, lo + 0.01), (0.13, lo + 0.09), (0.13, hi))
