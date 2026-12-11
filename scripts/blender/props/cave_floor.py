"""Cave kit: dry packed-earth floor tile, 24 x 24, top at z=0 (bumps stay within 0.15 so props stand flat),
edges dip down to hide seams, a few loose stones. Tile every 20 studs."""
import random
from kit import T, R
from cavekit import fbm, lin, jitter


def make(k):
    seed = random.random() * 100
    def p(u, v):
        uu, vv = jitter(u, v, 0.5, seed)
        edge = max(0, max(abs(u), abs(v)) - 10.5) / 1.5
        return (uu, vv, 0.12 * fbm(uu * 0.25, vv * 0.25, seed) - 0.6 * edge)
    k.surface(lin(-12, 12, 16), lin(-12, 12, 16), p, "ground")
    for _ in range(6):
        x, y = random.uniform(-10, 10), random.uniform(-10, 10)
        k.rock(random.uniform(0.15, 0.35), T(x, y, 0.05) @ R("Z", random.uniform(0, 360)), mat="stone", squash=(1, 0.8, 0.5))
