"""Raffle: the hill gate (s5, s6, s28). Two stone posts, one iron leaf 7 wide and 9 tall that shuts by itself on a counterweight,
a bar every 1.2 studs, bottom rail 1 up (the flood stops there). Blank plates: the words are SurfaceGuis in Studio."""
from kit import T, R
from raffle_mats import tag
def make(k):
    for s in (-1, 1):
        k.box((1.7, 1.7, 0.8), "poststone", T(s * 4.5, 0, 0.4), bevel=0.08)
        for i in range(5): k.box((1.44 - (i % 2) * 0.07, 1.44 - (i % 2) * 0.07, 1.62), "poststone", T(s * 4.5, 0, 1.6 + i * 1.62), bevel=0.09)
        k.box((1.9, 1.9, 0.4), "postcap", T(s * 4.5, 0, 9.1), bevel=0.1); k.ball(0.62, "postcap", T(s * 4.5, 0, 9.85), sub=3)
    k.box((1.3, 0.12, 1.15), "signcream", T(-4.5, -0.8, 5.0), bevel=0.05); k.box((1.42, 0.08, 1.27), "signgreen", T(-4.5, -0.75, 5.0), bevel=0.05)
    k.box((0.3, 0.5, 0.5), "ironlight", T(3.68, 0, 4.4))
    n = len(k.pieces); H = 9.0
    k.box((0.24, 0.24, H - 0.3), "iron", T(-3.55, 0, H / 2)); k.box((0.24, 0.24, H - 0.3), "iron", T(3.45, 0, H / 2))
    for z, h in ((1.0, 0.26), (4.4, 0.2), (7.9, 0.26)): k.box((7.1, 0.2, h), "iron", T(-0.05, 0, z))
    for i in range(1, 6):
        x = -3.55 + i * 1.167; k.rod((x, 0, 0.55), (x, 0, 8.7), 0.085, "iron", segs=12); k.cyl(0.15, 0.5, "iron", T(x, 0, 8.95), r2=0.01, segs=10); k.ball(0.13, "ironlight", T(x, 0, 8.68), sub=2)
        k.torus(0.3, 0.05, "iron", T(x + 0.58, 0, 8.32) @ R("X", 90), segs=20)
    k.rod((-3.4, 0, 1.1), (3.4, 0, 4.3), 0.07, "iron", segs=10)
    k.box((0.7, 0.3, 0.4), "ironlight", T(3.2, 0, 4.4)); k.rod((3.3, 0, 4.4), (3.75, 0, 4.4), 0.09, "ironlight")
    for z in (1.6, 7.3): k.cyl(0.2, 0.5, "ironlight", T(-3.62, 0, z))
    tag(k, "leaf", n); n = len(k.pieces)
    k.box((2.7, 0.12, 1.05), "signcream", T(1.75, -0.24, 5.25), bevel=0.05); k.box((2.84, 0.08, 1.19), "signred", T(1.75, -0.18, 5.25), bevel=0.05)
    for s in (-1, 1): k.rod((1.75 + s * 1.05, -0.2, 5.8), (1.75 + s * 1.05, -0.08, 6.35), 0.035, "ironlight", segs=8)
    tag(k, "sign", n)
    k.pivots = {"leaf": {"at": (-3.62, 0, 0), "axis": (0, 0, 1)}, "sign": {"at": (1.75, -0.1, 6.35), "axis": (1, 0, 0)}}
