"""Sky Drill ending: the thing looking down from behind the sky (zaiyh's reference picture, 2026-12-11).
A pitch-black rounded head with a glowing white rim, two round white eyes, a jagged white mouth with one tooth,
and a black fist gripping the edge. About 30 wide x 32 tall at build scale (scale up ~15x in Studio). Faces -Y."""
from kit import T, R
from townlib import prism

X, Y = (1, 0, 0), (0, 1, 0)


def make(k):
    # head and its white rim (a slightly larger shell just behind reads as the outline)
    k.ball(12.0, "void", T(0, 0, 16), sub=4, squash=(1.0, 0.7, 1.25))
    k.ball(12.45, "inkwhite", T(0.2, 2.2, 16.2), sub=4, squash=(1.0, 0.7, 1.25))
    # eyes
    for x in (-5.2, 5.4):
        k.ball(3.1, "inkwhite", T(x, -7.6, 19.0), sub=3, squash=(1.0, 0.35, 1.0))
    # jagged mouth with one tooth
    prism(k, [(-4.6, 9.6), (4.2, 10.5), (0.4, 8.7)], 0.5, "inkwhite", T(0, -7.9, 0))
    prism(k, [(-0.4, 9.1), (1.4, 9.1), (0.6, 7.6)], 0.5, "inkwhite", T(0, -7.8, 0))
    # fist gripping the edge, lower left: palm + four curled fingers, each with a white rim behind
    for dx, dz, w, h in ((0, 0, 6.5, 5.5),):
        k.box((w, 4.0, h), "void", T(-12.5 + dx, -5.0, 3.0 + dz) @ R(Y, -20), bevel=1.6, seg=4)
        k.box((w + 0.8, 4.0, h + 0.8), "inkwhite", T(-12.4 + dx, -4.4, 3.0 + dz) @ R(Y, -20), bevel=1.8, seg=4)
    for i in range(4):
        x = -15.2 + i * 1.9
        k.box((1.8, 3.0, 2.6), "void", T(x, -7.2, 5.4 - i * 0.5) @ R(Y, -20) @ R(X, 25), bevel=0.8, seg=3)
        k.box((2.3, 3.0, 3.1), "inkwhite", T(x + 0.05, -6.8, 5.4 - i * 0.5) @ R(Y, -20) @ R(X, 25), bevel=0.95, seg=3)
