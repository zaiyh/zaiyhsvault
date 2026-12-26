"""Candles: Mum's cake box (s12-s23). Origin = middle of the floor, front -Y. Moving parts: lid (lifts off), front (drops open on its foot), bow (goes in s13 and s21)."""
from kit import T, R
from candles_kit import dome  # noqa: F401 (colours)
W, H, t = 3.05, 1.95, .06
def tag(k, part, n0):
    for p in k.pieces[n0:]: p["part"] = part
def make(k):
    h = W / 2
    k.box((W, W, t), "cardbox", T(0, 0, t / 2), bevel=.015); k.box((W, t, H), "cardbox", T(0, h - t / 2, H / 2), bevel=.015)
    for s in (-1, 1): k.box((t, W, H), "cardbox", T(s * (h - t / 2), 0, H / 2), bevel=.015); k.box((t + .02, .12, H), "ribbon", T(s * (h - t / 2), 0, H / 2), bevel=.01)
    n = len(k.pieces); k.box((W - .02, t, H), "cardbox", T(0, -h + t / 2, H / 2), bevel=.015); k.box((1.7, .03, .78), "cardedge", T(0, -h - .02, .92), bevel=.03); k.box((1.6, .035, .68), "cawhite", T(0, -h - .03, .92), bevel=.03); tag(k, "front", n)
    n = len(k.pieces); k.box((W + .16, W + .16, .07), "cardbox", T(0, 0, H + .035), bevel=.02)
    for x, y, a, b in ((0, h + .06, W + .16, .05), (0, -h - .06, W + .16, .05), (h + .06, 0, .05, W + .16), (-h - .06, 0, .05, W + .16)): k.box((a, b, .30), "cardedge", T(x, y, H - .10), bevel=.012)
    tag(k, "lid", n); n = len(k.pieces); k.box((.24, W + .2, .035), "ribbon", T(0, 0, H + .085), bevel=.01); k.box((W + .2, .24, .035), "ribbon", T(0, 0, H + .09), bevel=.01); k.box((.24, .03, 1.0), "ribbon", T(0, -h - .10, H - .42), bevel=.01)
    for s in (-1, 1): k.torus(.26, .075, "ribbon", T(s * .30, 0, H + .27) @ R("X", 90) @ R("Z", 0), segs=28); k.box((.52, .20, .035), "ribbondark", T(s * .34, -.32, H + .12) @ R("Z", s * -38), bevel=.01)
    k.ball(.13, "ribbondark", T(0, 0, H + .20), sub=2); tag(k, "bow", n)
    k.pivots = {"front": {"at": (0, -h + t / 2, 0), "axis": (1, 0, 0)}}
