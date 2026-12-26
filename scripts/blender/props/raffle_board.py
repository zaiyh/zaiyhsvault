"""Raffle: the estate agent's board (s16, s17). SOLD over RIVER VIEW! (SurfaceGuis in Studio). `plate` swings on one nail."""
from kit import T, R
from raffle_mats import tag
def make(k):
    k.box((0.42, 0.42, 7.2), "rfwhite", T(-1.9, 0, 3.6), bevel=0.05); k.cyl(0.36, 0.4, "rfwhite", T(-1.9, 0, 7.4), r2=0.02, segs=4)
    k.box((3.9, 0.26, 0.26), "rfwhite", T(-0.1, 0, 6.5)); k.beam((-1.8, 0, 5.5), (-0.9, 0, 6.4), 0.16, 0.16, "rfwhite")
    k.box((0.9, 0.9, 0.3), "dirt", T(-1.9, 0, 0.1), bevel=0.12)
    n = len(k.pieces)
    k.box((3.3, 0.14, 1.35), "signred", T(0.05, 0, 5.35), bevel=0.05); k.box((3.3, 0.14, 0.95), "signcream", T(0.05, 0, 4.17), bevel=0.05)
    for z, h in ((5.35, 1.45), (4.17, 1.05)): k.box((3.44, 0.08, h), "signgreen", T(0.05, 0, z), bevel=0.04)
    for s in (-1, 1): k.rod((s * 1.3, 0, 6.0), (s * 1.3, 0, 6.42), 0.04, "ironlight", segs=8)
    k.ball(0.09, "ironlight", T(-1.3, -0.14, 6.45)); tag(k, "plate", n)
    k.pivots = {"plate": {"at": (-1.3, 0, 6.42), "axis": (0, 1, 0)}}
