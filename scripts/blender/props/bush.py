"""Low-poly bush, about 5 wide x 3 tall, with a few flower dots."""
import math, random
from kit import T, R


def make(k):
    for x, y, r in ((0, 0, 1.8), (1.5, 0.4, 1.3), (-1.4, -0.3, 1.4), (0.3, 1.2, 1.2)):
        k.rock(r, T(x, y, r * 0.7) @ R("Z", random.uniform(0, 360)), mat="leaf", squash=(1, 1, 0.8))
    for i in range(7):
        a = random.uniform(0, 6.28)
        k.ball(0.18, "eyeglow" if i % 2 else "marble", T(1.7 * math.cos(a), 1.3 * math.sin(a), random.uniform(1.6, 2.4)), sub=1)
