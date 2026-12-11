"""Palace column, 24 tall: square plinth, fluted round shaft, gold-banded capital."""
from kit import T, R


def make(k):
    k.box((4.4, 4.4, 1.2), "marble", T(0, 0, 0.6), bevel=0.12)
    k.lathe([(1.9, 1.2), (1.9, 1.7), (1.6, 2.2)], "marble", T(0, 0, 0), segs=28, bevel=0.03)
    k.lathe([(1.55, 2.2), (1.45, 12), (1.35, 21.5)], "marble", T(0, 0, 0), segs=32, groove=0.06)
    k.torus(1.42, 0.18, "gold", T(0, 0, 21.6))
    k.lathe([(1.4, 21.7), (2.0, 22.6), (2.1, 22.8)], "marble", T(0, 0, 0), segs=28, bevel=0.03)
    k.box((4.6, 4.6, 1.2), "marble", T(0, 0, 23.4), bevel=0.12)
