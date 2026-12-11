"""Tall forest pine, about 58 tall: straight trunk and six stacked faceted cones that shrink toward the top."""
import random
from kit import T, R


def make(k):
    random.seed(5)
    k.lathe([(2.4, 0), (1.8, 2), (1.3, 30), (0.7, 54)], "bark", T(0, 0, 0), segs=10)
    tiers = [(10, 13.5, 11), (17, 11.5, 10), (24, 9.5, 9), (31, 7.5, 8.5), (38, 5.5, 8), (45, 3.5, 9)]
    for z, r, h in tiers:
        k.lathe([(r, 0), (r * 0.82, h * 0.25), (0.3, h)], "pine", T(0, 0, z) @ R("Z", random.uniform(0, 60)), segs=9)
