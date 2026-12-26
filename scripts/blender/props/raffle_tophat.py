"""Raffle: the raffle man's top hat. Origin = the brim, where it sits on the head."""
from kit import T, R
import raffle_mats  # noqa: F401 (adds the colours)
def make(k):
    k.lathe([(0.98, -0.02), (1.02, 0.04), (0.7, 0.1), (0.66, 0.22), (0.63, 0.9), (0.72, 1.42), (0.7, 1.48), (0.2, 1.5)], "hatblack", R("Z", 0), segs=36); k.cyl(0.665, 0.26, "hatband", T(0, 0, 0.27), segs=36, bevel=0.01); k.box((0.3, 0.06, 0.34), "rfbrass", T(0, -0.67, 0.28), bevel=0.03)
