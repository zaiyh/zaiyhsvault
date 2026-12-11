"""Cave kit: pile of faceted boulders, about 7 wide x 4 tall, for corners and wall feet."""
import random
from kit import T, R


def make(k):
    for r, x, y in ((2.0, 0, 0), (1.5, 2.3, 0.8), (1.3, -2.1, 0.6), (1.0, 0.8, -1.6), (0.8, -1.2, -1.5), (0.6, 3.2, -0.9)):
        k.rock(r, T(x, y, r * 0.7) @ R("Z", random.uniform(0, 360)), squash=(1.2, 1.0, 0.85))
