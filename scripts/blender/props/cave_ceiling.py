"""Cave kit: rock ceiling panel, 24 x 24, faces down, origin at its centre on the ceiling plane, with hanging
rock spikes. Tile every 20 studs."""
import random
from kit import T, R
from cavekit import fbm, lin, jitter


def make(k):
    seed = random.random() * 100
    def p(u, v):
        uu, vv = jitter(u, v, 0.7, seed)
        return (uu, vv, -1.8 * fbm(uu * 0.08, vv * 0.08, seed) - 0.6 * fbm(uu * 0.3, vv * 0.3, seed + 5, 2) - 0.8)
    k.surface(lin(-12, 12, 12), lin(-12, 12, 12), p, "rock", down=True)
    for _ in range(5):
        x, y = random.uniform(-9, 9), random.uniform(-9, 9); L = random.uniform(1.2, 3.8)
        k.cyl(random.uniform(0.45, 0.9), L, "rock", T(x, y, -1.2 - L / 2) @ R("X", 180) @ R("Z", random.uniform(0, 90)),
              segs=random.choice((5, 6)), bevel=0, r2=0.06)
