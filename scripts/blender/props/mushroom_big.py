"""Giant glowing farm mushroom, about 10 tall, cap 11 wide, glowing gills and spots (add a teal PointLight in Studio)."""
import math, random
from kit import T, R


def make(k):
    k.lathe([(1.7, 0), (1.25, 0.6), (1.0, 4), (0.95, 7.5), (1.15, 8.6)], "stem", T(0, 0, 0), segs=20, bevel=0.05)
    k.lathe([(5.6, 0), (5.4, 0.9), (4.6, 1.9), (3.2, 2.8), (1.6, 3.3), (0.01, 3.45)], "mushcap", T(0, 0, 8.2), segs=28, bevel=0.06)
    k.cyl(5.2, 0.25, "mushglow", T(0, 0, 8.15), segs=28, bevel=0)                       # gills underneath
    for i in range(9):
        a = i * 2.39; rr = random.uniform(1.8, 4.3)
        z = 8.2 + 3.3 * (1 - (rr / 5.6) ** 2) ** 0.8
        k.ball(random.uniform(0.35, 0.6), "mushglow", T(rr * math.cos(a), rr * math.sin(a), z), sub=1, squash=(1, 1, 0.5))
    k.ball(2.2, "ground", T(0, 0, -0.6), sub=2, squash=(1.3, 1.3, 0.45), bumps=0.15)    # earth mound
