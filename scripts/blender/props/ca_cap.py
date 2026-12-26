"""Candles: the Baker's flat cap. Origin = middle of its foot, peak -Y."""
from kit import T, R, MAT_DEFS, ROBLOX, _flat
MAT_DEFS["captweed"] = _flat((.17, .16, .15), (.21, .20, .18), 9); ROBLOX["captweed"] = ("Fabric", (118, 114, 106)); MAT_DEFS["capdark"] = _flat((.09, .085, .08), (.11, .1, .09), 9); ROBLOX["capdark"] = ("Fabric", (84, 80, 74))
def make(k):
    k.lathe([(.60, 0), (.66, .08), (.74, .20), (.70, .32), (.50, .41), (.05, .45)], "captweed", R("Z", 0), segs=32); k.torus(.62, .035, "capdark", T(0, 0, .05), segs=32); k.ball(.06, "capdark", T(0, 0, .45), sub=2)
    k.cyl(.52, .07, "capdark", T(0, -.42, .05) @ R("X", 8), segs=28, bevel=.02)
