"""Big forest oak, about 46 tall with a 40-wide canopy: thick flared trunk with roots, four heavy limbs,
a crown of chunky faceted leaf clumps in two greens (lighter on top, darker underneath)."""
import math, random
from kit import T, R


def make(k):
    random.seed(3)
    k.lathe([(4.6, 0), (3.4, 1.5), (2.7, 6), (2.3, 16), (2.0, 22)], "bark", T(0, 0, 0), segs=12)
    for i in range(6):                                   # roots
        a = i * 60 + random.uniform(-15, 15); ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        k.rod((ca * 1.5, sa * 1.5, 2.2), (ca * 6.5, sa * 6.5, 0.2), 1.0, "bark", bevel=0, segs=8)
    tips = []
    for i in range(4):                                   # limbs
        a = math.radians(i * 90 + 30 + random.uniform(-20, 20))
        tip = (math.cos(a) * 11, math.sin(a) * 11, 27 + random.uniform(-2, 3))
        k.rod((0, 0, 17 + i), tip, 1.3, "bark", bevel=0, segs=8); tips.append(tip)
    k.rod((0, 0, 20), (0, 0, 32), 1.6, "bark", bevel=0, segs=8)
    clumps = [(0, 0, 38, 10)] + [(x, y, z + 5, 8.5) for x, y, z in tips]
    for i in range(10):
        a = random.uniform(0, 2 * math.pi); rr = random.uniform(6, 15)
        clumps.append((math.cos(a) * rr, math.sin(a) * rr, random.uniform(28, 41), random.uniform(5.5, 8)))
    for x, y, z, r in clumps:
        mat = "leaf" if z > 33 else "leaf2"
        k.rock(r, T(x, y, z) @ R("Z", random.uniform(0, 360)), mat=mat, squash=(1, 1, 0.8))
