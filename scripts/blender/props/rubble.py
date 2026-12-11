"""Broken-rock rubble spread, about 16 wide, for the quake hole and the drill exit."""
import math, random
from kit import T, R


def make(k):
    for i in range(22):
        a, d = random.uniform(0, 6.28), random.uniform(0, 7.5)
        r = random.uniform(0.5, 1.9) * (1.2 - d / 10)
        k.rock(r, T(d * math.cos(a), d * math.sin(a), r * 0.35) @ R("Z", random.uniform(0, 360)), squash=(1.2, 1.0, 0.7))
