"""Market stall, 7 wide: wooden counter, four posts, striped red/white awning sloping to the front, goods on top. Front -Y."""
import random
from kit import T, R

X = (1, 0, 0)


def make(k):
    k.box((7, 3, 3.2), "wood", T(0, 0, 1.6), bevel=0.08)
    k.box((7.4, 3.4, 0.3), "darkwood", T(0, 0, 3.35), bevel=0.05)
    for sx in (-1, 1):
        for sy, h in ((-1, 7.2), (1, 8.4)):
            k.box((0.35, 0.35, h), "darkwood", T(sx * 3.4, sy * 1.5, h / 2), bevel=0.04)
    for i in range(7):                                # striped awning
        k.box((1.0, 4.6, 0.2), "redcloth" if i % 2 == 0 else "white", T(-3.0 + i * 1.0, -0.4, 7.9) @ R(X, -15), bevel=0.04, seg=1)
    for i in range(7):                                # scalloped front edge
        k.box((1.0, 0.15, 0.6), "redcloth" if i % 2 == 0 else "white", T(-3.0 + i * 1.0, -2.65, 6.95), bevel=0.04, seg=1)
    for i in range(9):                                # produce: apples, bread, cabbages
        x = -3 + i * 0.75; c = random.choice(("redcloth", "leaf", "plaster2"))
        k.ball(0.32, c, T(x, random.uniform(-0.8, 0.8), 3.75), sub=2)
    k.lathe([(0.6, 0), (0.75, 0.7)], "wood", T(2.2, 0.5, 3.5), segs=14, groove=0.1)
    k.box((1.4, 1.0, 0.8), "wood", T(-2.2, 0.6, 3.9), bevel=0.05)
