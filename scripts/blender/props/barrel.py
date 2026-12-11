"""Bulged stave barrel with three iron hoops and a plank lid. 3.4 studs tall."""
import math
from kit import T, R


def make(k):
    H, r0, r1 = 3.4, 1.05, 1.25                # height, end radius, belly radius
    def rad(z): return r0 + (r1 - r0) * math.sin(math.pi * z / H)
    prof = [(rad(H * i / 10), H * i / 10) for i in range(11)]
    prof += [(r0 - 0.1, H), (r0 - 0.1, H - 0.15)]                                          # stave rim, lid sunk inside
    k.lathe(prof, "wood", T(0, 0, 0), segs=32, groove=0.025, bevel=0.02)
    k.cyl(r0 - 0.1, 0.06, "wood", T(0, 0, H - 0.18), segs=32, bevel=0.0, grain="X")
    for z in (0.35, H / 2, H - 0.35):
        k.torus(rad(z) + 0.01, 0.055, "metal", T(0, 0, z), segs=48)
    for i in range(3):                          # lid board seams as thin dark strips
        k.box((2 * (r0 - 0.12) * math.cos(math.asin((i - 1) * 0.6 / r0)), 0.03, 0.02), "darkwood", T(0, (i - 1) * 0.6 + 0.3, H - 0.14), bevel=0)
