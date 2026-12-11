"""The king's throne on a three-step marble dais. Seat height 4.8 above the floor (dais 2.4 + seat 2.4); faces -Y."""
from kit import T, R

Y = (0, 1, 0)


def make(k):
    for i, (w, d) in enumerate(((16, 12), (13, 9.5), (10, 7))):
        k.box((w, d, 0.8), "marble", T(0, 0.4 * i, 0.4 + 0.8 * i), bevel=0.1)
    k.box((15.4, 0.3, 0.05), "redcloth", T(0, -6.0, 0.81), bevel=0)                    # carpet edge
    b = 2.4
    k.box((6.2, 5.0, 2.0), "gold", T(0, 0.8, b + 1.0), bevel=0.2)                       # seat base
    k.box((5.6, 4.4, 0.6), "redcloth", T(0, 0.6, b + 2.3), bevel=0.25)                  # cushion
    k.box((6.2, 1.0, 9.5), "gold", T(0, 3.2, b + 5.5), bevel=0.25)                      # back
    k.box((4.6, 0.5, 7.0), "redcloth", T(0, 2.6, b + 5.6), bevel=0.2)                   # back cushion
    for s in (-1, 1):
        k.box((0.9, 5.0, 1.0), "gold", T(s * 3.4, 0.8, b + 3.3), bevel=0.2)            # armrest
        k.ball(0.55, "gold", T(s * 3.4, -1.6, b + 3.4), sub=2)
        k.box((0.9, 0.9, 3.2), "gold", T(s * 3.4, -1.6, b + 1.6), bevel=0.15)
        k.box((1.2, 1.2, 3.0), "gold", T(s * 2.6, 3.2, b + 11.2) @ R(Y, s * -12), bevel=0.2)   # crown spikes
        k.ball(0.45, "redcloth", T(s * 2.9, 3.0, b + 12.8), sub=2)
    k.box((1.4, 1.4, 3.8), "gold", T(0, 3.2, b + 11.6), bevel=0.25)
    k.ball(0.6, "redcloth", T(0, 3.0, b + 13.6), sub=2)
