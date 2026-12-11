"""Palace tower roof: slate cone 20 wide x 18 tall with a stone rim, gold finial and a red pennant. Origin at the base."""
from kit import T, R

Y = (0, 1, 0)


def make(k):
    k.lathe([(10.6, 0), (10.6, 0.8), (9.6, 1.2)], "marble", T(0, 0, 0), segs=24, bevel=0.05)
    k.lathe([(10.2, 1.0), (7.0, 6), (3.6, 12), (0.4, 18)], "roof", T(0, 0, 0), segs=24, groove=0.04)
    k.cyl(0.18, 5, "gold", T(0, 0, 20), segs=8, bevel=0)
    k.ball(0.5, "gold", T(0, 0, 18.3), sub=2)
    k.box((3.4, 0.12, 1.6), "redcloth", T(1.8, 0, 21.4), bevel=0.04, seg=2)
