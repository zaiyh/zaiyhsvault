"""Raised stone flower bed, 8 x 3, packed with flowers in four colours."""
import random
from kit import T, R


def make(k):
    k.box((8, 3, 1.2), "stone", T(0, 0, 0.6), bevel=0.12)
    k.box((7.4, 2.4, 0.3), "dirt", T(0, 0, 1.15), bevel=0.05)
    for i in range(26):
        x, y = random.uniform(-3.4, 3.4), random.uniform(-0.9, 0.9)
        k.ball(random.uniform(0.3, 0.45), "leaf", T(x, y, 1.5), sub=1)
        k.ball(0.2, random.choice(("pink", "eyeglow", "white", "redcloth")), T(x, y, 1.9), sub=1)
