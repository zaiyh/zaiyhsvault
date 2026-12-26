"""Raffle: Mrs. Pike's morning mug (s29) and Mum's (s31). Origin = middle of the mug; handle +X."""
import math
from kit import T, R
import raffle_mats  # noqa: F401 (adds the colours)
def make(k):
    k.lathe([(0.27, -0.33), (0.31, -0.28), (0.32, 0.34), (0.27, 0.34), (0.265, 0.1)], "mugwhite", R("Z", 0), segs=28); k.cyl(0.27, 0.03, "tea", T(0, 0, 0.2), bevel=0)
    k.torus(0.322, 0.022, "gasblue", T(0, 0, 0.2), segs=28); k.torus(0.19, 0.055, "mugwhite", T(0.38, 0, 0) @ R("X", 90), segs=24)
