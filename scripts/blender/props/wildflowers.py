"""Wildflower patch, about 12 across: low grass tufts with flowers in four colours, for meadows."""
import math, random
from kit import T, R


def make(k):
    random.seed(9)
    for _ in range(34):
        a, rr = random.uniform(0, 2 * math.pi), 6 * math.sqrt(random.random())
        x, y = math.cos(a) * rr, math.sin(a) * rr
        k.rock(random.uniform(0.45, 0.8), T(x, y, 0.25), mat="leaf", squash=(1, 1, 0.6))
        k.ball(random.uniform(0.22, 0.32), random.choice(("pink", "eyeglow", "white", "redcloth", "white")), T(x, y, random.uniform(0.75, 1.0)), sub=1)
