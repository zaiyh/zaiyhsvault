"""House kit: three wooden steps with side stringers, 4.4 wide, rises 1.8 studs, for raised doors and porches."""
from kit import T


def make(k):
    Wd, rise, run = 4.4, 0.6, 1.0
    for i in range(3):
        k.box((Wd, run + 0.1, 0.22), "wood", T(0, -i * run, (3 - i) * rise - 0.11), bevel=0.05, seg=2)
        k.box((Wd - 0.4, 0.14, rise - 0.15), "darkwood", T(0, -i * run - run / 2 + 0.1, (3 - i) * rise - rise / 2 - 0.1), bevel=0.03, seg=2)
    for s in (-1, 1):
        k.beam((s * (Wd / 2 + 0.12), -2.6, 0.1), (s * (Wd / 2 + 0.12), 0.4, 1.95), 0.24, 0.5, "darkwood", bevel=0.05)
