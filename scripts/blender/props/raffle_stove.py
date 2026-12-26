"""Raffle: the camping stove and kettle on the roof (s31, s33). `lid` lifts a touch as it boils."""
import math
from kit import T, R
from raffle_mats import tag
def make(k):
    k.cyl(0.55, 0.5, "gasblue", T(0, 0, 0.25)); k.lathe([(0.55, 0.5), (0.4, 0.62), (0.18, 0.7), (0.18, 0.86)], "gasblue", R("Z", 0)); k.torus(0.55, 0.04, "tin", T(0, 0, 0.06))
    k.cyl(0.26, 0.14, "tin", T(0, 0, 0.92)); k.cyl(0.2, 0.1, "flame", T(0, 0, 1.02), r2=0.28); k.rod((0.2, 0, 0.78), (0.62, 0, 0.78), 0.05, "tin"); k.cyl(0.12, 0.1, "rubberblack", T(0.66, 0, 0.78) @ R("Y", 90))
    for i in range(4):
        a = math.radians(45 + i * 90); c, s = math.cos(a), math.sin(a); k.rod((0.2 * c, 0.2 * s, 0.86), (0.62 * c, 0.62 * s, 1.12), 0.045, "tin"); k.rod((0.2 * c, 0.2 * s, 1.12), (0.68 * c, 0.68 * s, 1.12), 0.045, "tin")
    k.lathe([(0.62, 1.16), (0.72, 1.24), (0.74, 1.5), (0.62, 1.86), (0.4, 2.04), (0.36, 2.06)], "enamel", R("Z", 0), segs=32); k.torus(0.73, 0.035, "tin", T(0, 0, 1.24))
    k.rod((0.62, 0, 1.5), (0.98, 0, 1.86), 0.13, "enamel"); k.rod((0.94, 0, 1.8), (1.1, 0, 2.06), 0.09, "enamel"); k.torus(0.095, 0.03, "tin", T(1.11, 0, 2.08) @ R("Y", 30), segs=16)
    P = [(0.62 * math.cos(math.radians(a)), 0, 1.86 + 0.78 * math.sin(math.radians(a))) for a in range(15, 166, 15)]
    for a, b in zip(P, P[1:]): k.rod(a, b, 0.05, "tin", segs=12)
    k.cyl(0.09, 0.62, "rfwooddark", T(0, 0, 2.64) @ R("Y", 90))
    n = len(k.pieces); k.lathe([(0.4, 2.04), (0.36, 2.12), (0.1, 2.2)], "enamel", R("Z", 0)); k.ball(0.09, "rubberblack", T(0, 0, 2.25)); tag(k, "lid", n); k.pivots = {"lid": {"at": (0, 0, 2.05), "axis": (0, 0, 1)}}
