"""Street lamp post, 12 tall: stone base, dark metal post, curled bracket, glass lantern (add a PointLight in Studio)."""
from kit import T, R


def make(k):
    k.box((1.4, 1.4, 1.0), "stone", T(0, 0, 0.5), bevel=0.12)
    k.lathe([(0.45, 1.0), (0.3, 2.0), (0.22, 10.5)], "darkmetal", T(0, 0, 0), segs=12)
    k.torus(0.3, 0.07, "darkmetal", T(0, 0, 10.5))
    k.lathe([(0.3, 0), (0.55, 0.3), (0.55, 1.5), (0.7, 1.7), (0.05, 2.3)], "darkmetal", T(0, 0, 10.5), segs=8)
    k.cyl(0.42, 1.1, "glass", T(0, 0, 11.4), segs=8, bevel=0)
    k.ball(0.15, "gold", T(0, 0, 12.9), sub=1)
