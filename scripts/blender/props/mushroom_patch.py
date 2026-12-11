"""Farm bed of small glowing mushrooms in a dug earth row, 8 x 3."""
import math, random
from kit import T, R


def make(k):
    k.box((8.4, 3.2, 0.6), "ground", T(0, 0, 0.3), bevel=0.25)
    for side in (-1, 1):
        k.box((8.6, 0.35, 0.8), "darkwood", T(0, side * 1.7, 0.4), bevel=0.06)
    for i in range(11):
        x, y = -3.6 + i * 0.72 + random.uniform(-0.2, 0.2), random.uniform(-1.0, 1.0)
        h, r = random.uniform(0.6, 1.4), random.uniform(0.35, 0.7)
        k.cyl(0.12 + r * 0.15, h, "stem", T(x, y, 0.6 + h / 2), segs=8, bevel=0)
        k.lathe([(r, 0), (r * 0.8, r * 0.35), (0.01, r * 0.55)], "mushcap", T(x, y, 0.6 + h), segs=12)
        k.cyl(r * 0.9, 0.06, "mushglow", T(x, y, 0.58 + h), segs=12, bevel=0)
