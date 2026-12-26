"""Candles: the glass cover over his own cake (s19). Origin = its foot; lift by moving it."""
import math
from candles_kit import dome  # noqa: F401
from kit import T, R, MAT_DEFS, ROBLOX, _flat
MAT_DEFS["caglass"] = _flat((.6, .7, .76), (.66, .76, .82), 4); ROBLOX["caglass"] = ("Glass", (206, 226, 236))
def make(k):
    k.lathe([(1.46, 0), (1.46, .7)] + [(1.46 * math.cos(math.radians(a)), .7 + 1.1 * math.sin(math.radians(a))) for a in range(10, 90, 10)] + [(.05, 1.8)], "caglass", R("Z", 0), segs=48)
    k.torus(1.46, .03, "platerim", T(0, 0, .03), segs=48); k.cyl(.05, .14, "platerim", T(0, 0, 1.86)); k.ball(.13, "platerim", T(0, 0, 2.0), sub=2)
