"""Town-square fountain, 16 wide: octagonal stone basin with water, two-tier centre bowl, gold sun finial."""
from kit import T, R


def make(k):
    k.lathe([(8.0, 0), (8.0, 1.8), (7.2, 1.8), (7.2, 0.6)], "stone", T(0, 0, 0), segs=8, bevel=0.06)
    k.cyl(7.3, 0.2, "water", T(0, 0, 1.45), segs=8, bevel=0)
    k.lathe([(1.6, 0.4), (1.1, 1.5), (0.8, 4.5), (3.4, 5.2), (3.6, 5.8), (0.6, 5.8)], "marble", T(0, 0, 0), segs=20, bevel=0.03)
    k.cyl(3.1, 0.15, "water", T(0, 0, 5.75), segs=20, bevel=0)
    k.lathe([(0.6, 5.8), (0.45, 7.8), (1.8, 8.3), (1.9, 8.7), (0.4, 8.7)], "marble", T(0, 0, 0), segs=16, bevel=0.03)
    k.cyl(1.6, 0.1, "water", T(0, 0, 8.65), segs=16, bevel=0)
    k.ball(0.55, "gold", T(0, 0, 9.4), sub=2)
    k.torus(0.9, 0.12, "gold", T(0, 0, 9.4) @ R((1, 0, 0), 90))
