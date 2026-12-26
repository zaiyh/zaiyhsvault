"""Raffle: Mrs. Pike's wicker basket (s8 to s12, s29) with a loaf and three leeks. Origin = the top of the handle, where it hangs on her arm."""
import math
from kit import T, R
from raffle_mats import tag
def make(k):
    Z = -2.05
    k.lathe([(0.62, Z), (0.80, Z + 0.08), (0.95, Z + 0.45), (1.04, Z + 0.86), (0.92, Z + 0.86), (0.82, Z + 0.5), (0.6, Z + 0.2)], "wickerdark", R("Z", 0), segs=36, groove=0.07)
    for i, (r, z) in enumerate(((0.66, 0.03), (0.86, 0.2), (0.93, 0.36), (0.98, 0.52), (1.02, 0.68), (1.06, 0.86))): k.torus(r, 0.075 if i < 5 else 0.11, "wicker", T(0, 0, Z + z), segs=36)
    P = [(1.0 * math.cos(math.radians(a)), 0, Z + 0.86 + 1.19 * math.sin(math.radians(a))) for a in range(0, 181, 15)]
    for a, b in zip(P, P[1:]): k.rod(a, b, 0.075, "wicker"); k.rod((a[0], 0.09, a[2]), (b[0], -0.09, b[2]), 0.045, "wickerdark")
    k.ball(0.5, "slipperfur", T(0, 0, Z + 0.66), sub=3, squash=(1.7, 1.7, 0.3), bumps=0.06)
    k.ball(0.42, "rfloaf", T(-0.2, 0.18, Z + 0.98) @ R("Z", 18), sub=3, squash=(1.55, 0.86, 0.8))
    for i in (-1, 0, 1): k.box((0.1, 0.42, 0.1), "rfloaftop", T(-0.2 + i * 0.32, 0.18 + i * 0.1, Z + 1.255 - abs(i) * 0.045) @ R("Z", 40) @ R("Y", i * 14), bevel=0.02)
    for i, (x, y, t) in enumerate(((0.45, -0.2, 14), (0.62, 0.02, 22), (0.5, 0.26, 10))):
        M = T(x, y, Z + 0.62) @ R("Y", t) @ R("X", (i - 1) * 9)
        k.cyl(0.12, 0.8, "leekwhite", M @ T(0, 0, 0.35)); k.cyl(0.13, 0.5, "leekgreen", M @ T(0, 0, 0.98), r2=0.19)
        for s in (-1, 0, 1): k.box((0.2, 0.05, 0.62), "leekgreen", M @ T(s * 0.1, 0, 1.4) @ R("Y", s * 24), bevel=0.02)
