"""Chunky low-poly tree, about 18 tall: tapered trunk with two branches, clustered faceted leaf blobs."""
import math, random
from kit import T, R


def make(k):
    k.lathe([(1.5, 0), (1.0, 1.2), (0.8, 6), (0.6, 11)], "bark", T(0, 0, 0), segs=10)
    k.rod((0, 0, 6.5), (2.6, 0.5, 9.5), 0.35, "bark", bevel=0)
    k.rod((0, 0, 7.5), (-2.2, -0.6, 10.5), 0.3, "bark", bevel=0)
    for x, y, z, r in ((0, 0, 13.5, 4.2), (2.8, 0.6, 11, 3.0), (-2.6, -0.5, 11.8, 3.0), (0.6, 2.2, 12.2, 2.6), (-0.8, -2.2, 12.6, 2.6), (0.2, 0.2, 16.3, 2.6)):
        k.rock(r, T(x, y, z) @ R("Z", random.uniform(0, 360)), mat="leaf", squash=(1, 1, 0.85))
