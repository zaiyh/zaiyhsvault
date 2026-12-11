"""Royal wall banner, 5 wide x 13 tall: gold rod, red cloth with a swallowtail and a gentle wave, gold sun emblem."""
import math
from kit import T, R
from cavekit import lin

X, Y = (1, 0, 0), (0, 1, 0)


def make(k):
    def p(u, v):
        tail = 1.4 * (1 - abs(u) / 2.5) if v < 1.5 else 0                # V notch at the bottom
        return (u, -0.25 * math.sin(u * 1.3 + v * 0.4), max(v, tail))
    k.surface(lin(-2.5, 2.5, 10), lin(0, 12, 12), p, "redcloth", down=False)
    k.surface(lin(-2.5, 2.5, 10), lin(0, 12, 12), lambda u, v: (lambda q: (q[0], q[1] + 0.06, q[2]))(p(u, v)), "redcloth", down=True)
    k.cyl(0.18, 6.2, "gold", T(0, -0.1, 12.2) @ R(Y, 90), segs=12, bevel=0)
    for s in (-1, 1): k.ball(0.32, "gold", T(s * 3.15, -0.1, 12.2), sub=2)
    k.torus(1.1, 0.16, "gold", T(0, -0.45, 7.5) @ R(X, 90))
    k.cyl(0.7, 0.2, "gold", T(0, -0.45, 7.5) @ R(X, 90), segs=16, bevel=0.03)
    for i in range(8):
        a = i * math.pi / 4
        k.box((0.18, 0.12, 0.7), "gold", T(1.6 * math.sin(a), -0.45, 7.5 + 1.6 * math.cos(a)) @ R(Y, -math.degrees(a)), bevel=0)
