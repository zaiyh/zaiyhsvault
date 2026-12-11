"""Cave kit: rock wall panel, 22 wide x 28 tall, faces -Y (into the cave), origin bottom centre on the floor.
Place every 17 studs along a wall; rotate 180 for the opposite side. Boulders sit along its foot."""
import random
from kit import T, R
from cavekit import fbm, lin, jitter


def make(k):
    seed = random.random() * 100
    def p(u, v):
        uu, vv = jitter(u, v, 0.6, seed)
        d = 2.2 * fbm(uu * 0.09, vv * 0.09, seed) + 0.7 * fbm(uu * 0.3, vv * 0.3, seed + 3, 2)
        edge = max(0, abs(u) - 8.5) / 2.5                       # curl back at the sides so panel edges never show
        return (uu, -d + 2.5 * edge * edge, vv)
    k.surface(lin(-11, 11, 12), lin(-1, 28, 15), p, "rock")
    for _ in range(4):
        x = random.uniform(-9, 9); r = random.uniform(1.0, 2.2)
        k.rock(r, T(x, -random.uniform(1.0, 2.2), r * 0.45) @ R("Z", random.uniform(0, 360)), squash=(1.3, 1.0, 0.8))
