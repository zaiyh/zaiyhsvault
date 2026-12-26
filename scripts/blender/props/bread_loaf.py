"""A farmhouse loaf: golden crust, flat bottom, three pale floury cuts (Memory Shop: the lady's bread). 1.5 long, lies along X."""
import math
from mathutils import Matrix
from kit import T, R


def make(k):
    k.box((1.46, 0.74, 0.40), "crust", T(0, 0, 0.22), bevel=0.17, seg=5)
    k.ball(1.0, "crust", T(0, 0, 0.34) @ Matrix.Diagonal((0.74, 0.43, 0.42, 1)), sub=4)      # the risen top
    for x in (-0.36, 0.0, 0.36):
        h = 0.34 + 0.42 * math.sqrt(1 - (x / 0.74) ** 2)
        k.ball(1.0, "flour", T(x, 0, h - 0.045) @ R("Z", 62) @ Matrix.Diagonal((0.27, 0.055, 0.065, 1)), sub=3)
