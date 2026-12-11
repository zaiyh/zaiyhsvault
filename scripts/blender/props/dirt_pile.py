"""Dug-dirt pile with a shovel stuck in it and a basket for carrying (kids carry the dirt away)."""
import random
from kit import T, R

X, Y = (1, 0, 0), (0, 1, 0)


def make(k):
    k.ball(2.4, "dirt", T(0, 0, 0), sub=3, squash=(1.3, 1.1, 0.55), bumps=0.22)
    for _ in range(5):
        k.ball(random.uniform(0.5, 0.9), "dirt", T(random.uniform(-2.6, 2.6), random.uniform(-2, 2), 0.1), sub=2, squash=(1, 1, 0.6), bumps=0.2)
    k.cyl(0.09, 4.2, "wood", T(0.6, 0.2, 2.2) @ R(Y, 18), segs=10, bevel=0)             # shovel handle
    k.box((0.9, 0.12, 1.2), "metal", T(0.0, 0.2, 0.4) @ R(Y, 18), bevel=0.04, seg=2)     # blade
    k.box((0.7, 0.18, 0.12), "wood", T(1.25, 0.2, 4.2) @ R(Y, 18), bevel=0.03, seg=2)    # grip
    k.lathe([(0.75, 0), (0.95, 0.9), (1.0, 1.0)], "wood", T(-2.7, 1.4, 0), segs=16, groove=0.12)  # basket
    k.ball(0.85, "dirt", T(-2.7, 1.4, 0.9), sub=2, squash=(1, 1, 0.4), bumps=0.15)
