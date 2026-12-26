"""Raffle: a winner's suitcase (s5, s12). Origin = the handle, so it hangs from a hand."""
import math
from kit import T, R
import raffle_mats  # noqa: F401 (adds the colours)
def make(k):
    Z = -1.05
    k.box((2.1, 0.72, 1.5), "casebrown", T(0, 0, Z), bevel=0.14, seg=4); k.box((2.13, 0.06, 1.53), "casestrap", T(0, 0, Z), bevel=0.02)
    for s in (-1, 1):
        k.box((0.18, 0.78, 1.56), "casestrap", T(s * 0.6, 0, Z), bevel=0.05); k.box((0.26, 0.06, 0.2), "rfbrass", T(s * 0.6, -0.4, Z + 0.42), bevel=0.02)
        for z in (-1, 1):
            for y in (-1, 1): k.ball(0.17, "casestrap", T(s * 0.95, y * 0.27, Z + z * 0.65), sub=2)
        k.cyl(0.08, 0.16, "rfbrass", T(s * 0.32, 0, Z + 0.8))
    P = [(0.32 * math.cos(math.radians(a)), 0, Z + 0.84 + 0.2 * math.sin(math.radians(a))) for a in range(0, 181, 30)]
    for a, b in zip(P, P[1:]): k.rod(a, b, 0.07, "casestrap", segs=12)
    k.box((0.5, 0.05, 0.34), "signcream", T(-0.05, -0.38, Z - 0.3) @ R("Y", 7), bevel=0.02)
