"""Candles: party hat, blower, jelly and rosette, four things in one row for the sheet. The set script takes each by its part name. Origins: hat foot, blower mouthpiece, jelly foot, rosette back."""
import math
import candles_kit  # noqa: F401
from kit import T, R, MAT_DEFS, ROBLOX, _flat
for n, m, c in (("partyred", "SmoothPlastic", (206, 62, 66)), ("partygreen", "SmoothPlastic", (92, 162, 108)), ("jelly", "SmoothPlastic", (214, 66, 92)), ("jellylight", "SmoothPlastic", (238, 122, 138))): MAT_DEFS[n] = _flat(tuple((v / 255) ** 2.2 * .94 for v in c), tuple((v / 255) ** 2.2 for v in c), 5); ROBLOX[n] = (m, c)
def make(k):
    def part(name, x, fn):
        n = len(k.pieces); fn(T(x, 0, 0))
        for p in k.pieces[n:]: p["part"] = name
        k.pivots[name] = {"at": (x, 0, 0), "axis": (1, 0, 0)}
    k.pivots = {}
    def hat(M):
        k.cyl(.42, .95, "partyred", M @ T(0, 0, .475), r2=.02, segs=28, bevel=0)
        for i in range(3): r = .42 * (1 - (.16 + i * .27)); k.torus(r + .01, .03, "cawhite", M @ T(0, 0, .15 + i * .26) @ R("X", 9), segs=28)
        k.ball(.12, "cawhite", M @ T(0, 0, .97), sub=2)
    def blower(M):
        k.cyl(.05, .3, "cawhite", M @ T(0, -.15, .1) @ R("X", 90), segs=14); k.box((.16, .7, .05), "partygreen", M @ T(0, -.62, .1), bevel=.015); k.torus(.10, .035, "partygreen", M @ T(0, -1.0, .19) @ R("Y", 90), segs=20)
        for i in range(3): k.box((.17, .08, .055), "cawhite", M @ T(0, -.42 - i * .2, .1), bevel=.01)
    def jelly(M):
        k.cyl(.62, .05, "plate", M @ T(0, 0, .025), segs=32)
        for z, r, m in ((.05, .5, "jelly"), (.27, .38, "jellylight"), (.46, .24, "jelly")): k.lathe([(r, 0), (r * .98, .1), (r * .84, .2), (.02, .22)], m, M @ T(0, 0, z), segs=20, groove=.1)
    def rosette(M):
        for s in (-1, 1): k.box((.24, .03, .72), "partyred", M @ T(s * .16, -.02, -.52) @ R("Y", s * 12), bevel=.01)
        for i in range(16): a = i * math.pi / 8; k.box((.24, .05, .22), "partyred" if i % 2 else "cawhite", M @ T(.40 * math.cos(a), -.03, .40 * math.sin(a)) @ R("Y", -math.degrees(a)), bevel=.02)
        k.cyl(.36, .07, "cawhite", M @ T(0, -.07, 0) @ R("X", 90), segs=32)
    part("hat", -1.7, hat); part("blower", -.6, blower); part("jelly", .5, jelly); part("rosette", 1.8, lambda M: rosette(M @ T(0, 0, .75)))
