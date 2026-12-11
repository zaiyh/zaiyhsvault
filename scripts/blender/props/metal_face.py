"""Sky Drill set piece: the giant face machine, built to zaiyh's reference picture (2026-12-11).
Red helmet head with a pale dome behind, the round keyhole slot on top (Riko's drill goes in), an angry red V brow over
a cream face, slanted yellow-green eyes ('eyeglow', Neon: switch on when it 'opens its eyes'), red cheek guards to a
pointed chin, and stubby side arms (navy shoulders, grey joints, red fists). About 32 wide x 24 tall; faces -Y."""
from kit import T, R

X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def make(k):
    # pale dome behind the head
    k.ball(7.0, "steel", T(0, 3.0, 13.0), sub=3, squash=(1.0, 0.85, 0.8))
    # keyhole slot on top: red mount, grey ring, dark hole
    k.box((7.5, 3.0, 4.6), "paintred", T(0, -3.2, 18.2), bevel=0.6, seg=4)
    k.cyl(2.5, 1.2, "steel", T(0, -4.9, 18.6) @ R(X, 90), segs=28, bevel=0.2)
    k.torus(2.5, 0.45, "steel", T(0, -5.5, 18.6) @ R(X, 90))
    k.cyl(1.3, 0.6, "darkmetal", T(0, -5.6, 18.6) @ R(X, 90), segs=20, bevel=0)
    # helmet sides and the red V brow
    for s in (-1, 1):
        k.box((3.4, 8.5, 11.0), "paintred", T(s * 8.2, -0.5, 11.0) @ R(Y, s * -6), bevel=0.7, seg=4)
        k.box((8.6, 2.6, 3.0), "paintred", T(s * 4.1, -5.0, 13.8) @ R(Y, s * 18), bevel=0.5, seg=3)
        k.box((3.6, 0.6, 1.3), "eyeglow", T(s * 2.5, -6.1, 11.4) @ R(Y, s * 14), bevel=0.15, seg=2)   # slanted eye
        k.box((4.0, 0.5, 0.55), "cyan", T(s * 2.3, -6.0, 10.2) @ R(Y, s * 8), bevel=0.1, seg=2)
        k.box((3.0, 3.2, 8.5), "paintred", T(s * 4.9, -4.6, 6.0) @ R(Y, s * 24), bevel=0.6, seg=3)   # cheek guard
    # cream face plate, nose, frown, chin
    k.box((8.6, 2.2, 7.0), "cream", T(0, -4.8, 8.8), bevel=0.6, seg=4)
    k.box((4.6, 2.2, 3.2), "cream", T(0, -4.6, 4.4), bevel=0.6, seg=4)
    k.box((1.2, 0.8, 3.0), "cream", T(0, -6.0, 8.6), bevel=0.3, seg=2)
    k.box((2.8, 0.3, 0.28), "darkmetal", T(0, -6.0, 5.6) @ R(Y, 4), bevel=0.05, seg=1)
    k.box((2.6, 2.6, 2.6), "paintred", T(0, -4.2, 2.0) @ R(Y, 45), bevel=0.4, seg=3)
    # stubby arms
    for s in (-1, 1):
        k.box((4.2, 5.0, 4.8), "navy", T(s * 12.4, 0, 15.6), bevel=0.5, seg=3)                   # shoulder block
        k.rod((s * 9.6, 0, 14.0), (s * 12.4, 0, 14.0), 1.5, "steel", bevel=0)
        k.ball(1.7, "steel", T(s * 12.6, 0, 11.4), sub=2)                                         # elbow
        k.rod((s * 12.6, 0, 11.4), (s * 13.2, 0, 7.6), 1.2, "steel", bevel=0)
        k.box((4.4, 4.6, 6.0), "paintred", T(s * 13.4, -0.4, 4.6), bevel=0.6, seg=3)             # fist
        k.box((4.6, 4.8, 1.2), "navy", T(s * 13.4, -0.4, 1.4), bevel=0.3, seg=2)
