"""Raffle: the number board on the stage (s1, s2, s7, s13). Two flip cards read 42 (SurfaceGuis). `cards` rock after the flip."""
from kit import T, R
from raffle_mats import tag
def make(k):
    for s in (-1, 1): k.box((0.34, 0.34, 6.6), "rfwooddark", T(s * 2.15, 0, 3.3)); k.box((0.5, 1.7, 0.24), "rfwooddark", T(s * 2.15, 0, 0.12)); k.ball(0.26, "rfbrass", T(s * 2.15, 0, 6.75), sub=3)
    k.box((4.2, 0.3, 0.4), "rfwood", T(0, 0, 6.2)); k.box((4.2, 0.3, 0.3), "rfwood", T(0, 0, 2.55)); k.box((4.0, 0.12, 3.4), "signgreen", T(0, 0.16, 4.35))
    n = len(k.pieces)
    for s in (-1, 1):
        k.box((1.8, 0.1, 3.1), "rfwhite", T(s * 0.96, -0.12, 4.35), bevel=0.04)
        for x in (-0.5, 0.5): k.torus(0.13, 0.03, "rfbrass", T(s * 0.96 + x, -0.1, 5.95) @ R("Y", 90), segs=16)
    tag(k, "cards", n); k.pivots = {"cards": {"at": (0, -0.1, 5.98), "axis": (1, 0, 0)}}
