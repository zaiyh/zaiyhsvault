"""Raffle: the slipper that floats in under the kitchen door (s20 to s22). Toe -Y."""
from kit import T, R
import raffle_mats  # noqa: F401 (adds the colours)
def make(k):
    k.ball(0.5, "rfwooddark", T(0, 0, 0.09), sub=3, squash=(0.62, 1.25, 0.16)); k.ball(0.5, "slipperfur", T(0, 0.02, 0.17), sub=3, squash=(0.55, 1.15, 0.13))
    k.ball(0.5, "slipper", T(0, -0.24, 0.2), sub=3, squash=(0.68, 0.82, 0.52)); k.torus(0.27, 0.075, "slipperfur", T(0, 0.08, 0.37) @ R("X", -24), segs=24); k.ball(0.14, "slipperfur", T(0, -0.34, 0.47), sub=2, bumps=0.05)
