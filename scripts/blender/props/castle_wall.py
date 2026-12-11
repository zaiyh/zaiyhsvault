"""Town curtain wall segment, 20 long x 16 tall x 5 thick, battlements on top, a walkway ledge; front (outside) faces -Y."""
from kit import T, R


def make(k):
    k.box((20, 5, 14), "stone", T(0, 0, 7), bevel=0.15)
    k.box((20.4, 5.6, 1.2), "stone", T(0, 0, 0.6), bevel=0.12)
    k.box((20.2, 5.4, 0.8), "stone", T(0, 0, 14.2), bevel=0.1)
    for i in range(5):
        for sy in (-1, 1):
            k.box((2.6, 1.0, 2.2), "stone", T(-8 + i * 4, sy * 2.2, 15.7), bevel=0.1)
    for x in (-6, 6):
        k.box((0.6, 0.3, 2.2), "window", T(x, -2.55, 9), bevel=0.03)
