"""House kit: gable end, a triangle 10 wide x 5 tall (45 deg roof), sits on top of a 10-wide wall."""
from kit import T
import wallkit


def make(k):
    w, h = wallkit.W, 5.0
    z = 0.0
    while z < h - 0.4:
        z1 = min(z + wallkit.BOARD, h - 0.4)
        L = w * (1 - (z + z1) / 2 / h) - 0.4
        k.box((L, wallkit.THICK, z1 - z - wallkit.GAP), "wood", T(0, 0, (z + z1) / 2), bevel=0.05, seg=2)
        z = z1
    for s in (-1, 1):                          # rafters along the slopes
        k.beam((s * (w / 2 + 0.3), -0.05, -0.3), (0, -0.05, h + 0.3), 0.5, 0.55, "darkwood", bevel=0.06)
