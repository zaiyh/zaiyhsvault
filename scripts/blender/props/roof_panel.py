"""House kit: shingled roof panel, 11 wide x 7.4 down the slope, laid flat. Origin at the RIDGE edge centre;
the panel runs toward -Y (the eave). In Studio tilt it about X to the pitch (45 deg matches gable.py)."""
import random
from kit import T, R


def make(k):
    Wr, D = 11.0, 7.4
    k.box((Wr, D, 0.3), "darkwood", T(0, -D / 2, -0.15), bevel=0.05, seg=2)            # deck
    row, sh = 0.95, 0.92
    n = int(D / row)
    for r in range(n):
        y = -D + 0.1 + r * row                 # eave row first, upper rows lap over the lower
        off = (r % 2) * sh / 2
        x = -Wr / 2 - off
        while x < Wr / 2 - 0.1:
            x0, x1 = max(x, -Wr / 2), min(x + sh, Wr / 2)
            if x1 - x0 > 0.25:
                k.box((x1 - x0 - 0.07, row + 0.3, 0.2), random.choice(("darkwood", "darkwood", "wood")),
                      T((x0 + x1) / 2, y + row / 2, 0.1 + r * 0.004) @ R("X", -10) @ R("Z", random.uniform(-2.5, 2.5)),
                      bevel=0.04, seg=1)
            x += sh
    k.box((Wr + 0.2, 0.5, 0.45), "wood", T(0, -0.25, 0.1), bevel=0.06)                  # ridge cap
