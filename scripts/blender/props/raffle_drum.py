"""Raffle: the drum on the stage (s1). A slatted barrel of white numbered balls on a wooden frame; `drum` turns on X."""
import math, random
from kit import T, R
from raffle_mats import tag
def make(k):
    for s in (-1, 1):
        k.beam((s * 1.75, -1.0, 0), (s * 1.75, -0.08, 2.75), 0.26, 0.3, "rfwood"); k.beam((s * 1.75, 1.0, 0), (s * 1.75, 0.08, 2.75), 0.26, 0.3, "rfwood")
        k.beam((s * 1.75, -0.66, 0.9), (s * 1.75, 0.66, 0.9), 0.2, 0.2, "rfwooddark"); k.cyl(0.3, 0.34, "rfbrass", T(s * 1.75, 0, 2.72) @ R("Y", 90))
        for y in (-1, 1): k.box((0.42, 0.6, 0.16), "rfwooddark", T(s * 1.75, y, 0.08))
    k.beam((-1.75, 0, 0.9), (1.75, 0, 0.9), 0.2, 0.24, "rfwooddark")
    n = len(k.pieces)
    k.rod((-2.0, 0, 2.72), (2.35, 0, 2.72), 0.09, "ironlight")
    for s in (-1, 0, 1): k.torus(1.36 if s else 1.42, 0.09, "rfbrass", T(s * 1.3, 0, 2.72) @ R("Y", 90), segs=36)
    for s in (-1, 1): k.cyl(1.32, 0.12, "rfwood", T(s * 1.36, 0, 2.72) @ R("Y", 90), segs=36)
    for i in range(16):
        a = 2 * math.pi * i / 16; k.beam((-1.36, 1.3 * math.cos(a), 2.72 + 1.3 * math.sin(a)), (1.36, 1.3 * math.cos(a), 2.72 + 1.3 * math.sin(a)), 0.2, 0.09, "rfwooddark" if i % 4 == 0 else "rfwood", bevel=0.02)
    k.beam((2.35, 0, 2.72), (2.35, 0, 1.95), 0.12, 0.2, "ironlight"); k.cyl(0.13, 0.6, "rfwooddark", T(2.62, 0, 1.95) @ R("Y", 90))
    rng = random.Random(4)
    for i in range(16): k.ball(0.23, "rfwhite", T(rng.uniform(-1.0, 1.0), rng.uniform(-0.7, 0.7), 1.72 + rng.uniform(0, 0.35)), sub=2)
    tag(k, "drum", n); k.pivots = {"drum": {"at": (0, 0, 2.72), "axis": (1, 0, 0)}}
