"""Brass counter scales (Memory Shop counter): two pans on a beam, a wood foot, three weights. 2.1 wide, 1.5 tall."""
import math
from kit import T, R


def make(k):
    k.box((1.5, 0.7, 0.16), "darkwood", T(0, 0, 0.08), bevel=0.04); k.box((1.2, 0.5, 0.06), "darkwood", T(0, 0, 0.19), bevel=0.02)
    k.lathe([(0.17, 0.2), (0.16, 0.27), (0.07, 0.34), (0.055, 0.8), (0.09, 0.86), (0.05, 0.93), (0.05, 1.28), (0.09, 1.33), (0.03, 1.46)], "brass", T(0, 0, 0), segs=24)
    k.beam((-0.82, 0, 1.22), (0.82, 0, 1.22), 0.05, 0.09, "brass", bevel=0.015)
    for s in (-1, 1):
        for a in (90, 210, 330):
            k.rod((s * 0.80, 0, 1.20), (s * 0.80 + 0.33 * math.cos(math.radians(a)), 0.33 * math.sin(math.radians(a)), 0.56), 0.012, "brass", bevel=0)
        k.lathe([(0.06, 0.46), (0.25, 0.48), (0.35, 0.56), (0.37, 0.57), (0.35, 0.585), (0.24, 0.51), (0.05, 0.495)], "brass", T(s * 0.80, 0, 0), segs=28)
    for x, r in ((-0.22, 0.10), (0.02, 0.08), (0.22, 0.06)):
        k.cyl(r, r * 1.7, "brass", T(x, -0.18, 0.22 + r * 0.85), segs=18, bevel=0.012); k.ball(r * 0.45, "brass", T(x, -0.18, 0.22 + r * 1.95), sub=2)
