"""Candles: the paper bag of burnt stubs (s35-s36), its top open. Origin = middle of its foot; front -Y. Four stubs show over the rim (fixed)."""
import candles_kit as c
from kit import T, R, MAT_DEFS, ROBLOX, _flat
MAT_DEFS["bagpaper"] = _flat((.52, .36, .22), (.56, .40, .25), 5); ROBLOX["bagpaper"] = ("SmoothPlastic", (198, 164, 120)); MAT_DEFS["bagdark"] = _flat((.30, .2, .12), (.33, .22, .13), 5); ROBLOX["bagdark"] = ("SmoothPlastic", (154, 122, 84))
def make(k):
    for x, y, a, b in ((0, -.19, .62, .03), (0, .19, .62, .03), (.30, 0, .03, .40), (-.30, 0, .03, .40)): k.box((a, b, .78), "bagpaper", T(x, y, .39), bevel=.008); k.box((a + .03, b + .02, .07), "bagdark", T(x, y, .75), bevel=.008)
    k.box((.6, .38, .03), "bagpaper", T(0, 0, .015), bevel=.005); k.box((.56, .34, .02), "bagdark", T(0, 0, .60), bevel=0)
    for x, y, a in ((-.19, -.06, -14), (-.05, .06, 6), (.08, -.05, -4), (.20, .05, 16)):
        M = T(x, y, .60) @ R("Y", a); k.cyl(.055, .28, "cayellow", M @ T(0, 0, .14), segs=16, bevel=.012); k.torus(.056, .011, "cayellowdark", M @ T(0, 0, .16) @ R("X", 22), segs=16); k.cyl(.012, .08, "wickburnt", M @ T(0, 0, .31), bevel=0)
