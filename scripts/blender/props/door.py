"""House kit: plank door, 4.3 x 7.1. Origin at the HINGE edge, bottom, so it swings by rotating about Y in Studio.
Fits wall_door: place at (-2.15, 0, 0.5) relative to the wall."""
from kit import T, R


def make(k):
    Wd, Hd = 4.3, 7.1
    for i in range(5):
        k.box((Wd / 5 - 0.05, 0.22, Hd), "wood", T((i + 0.5) * Wd / 5, 0, Hd / 2), bevel=0.04, seg=2, grain="Z")
    for z in (1.0, Hd - 1.0):                  # back battens and the Z brace
        k.box((Wd - 0.3, 0.16, 0.42), "darkwood", T(Wd / 2, 0.19, z), bevel=0.04, seg=2)
    k.beam((0.35, 0.19, 1.2), (Wd - 0.35, 0.19, Hd - 1.2), 0.38, 0.16, "darkwood", bevel=0.04, seg=2)
    for z in (1.0, Hd - 1.0):                  # iron strap hinges on the front
        k.box((2.6, 0.06, 0.26), "metal", T(1.3, -0.14, z), bevel=0.02, seg=2)
        for x in (0.3, 1.1, 1.9): k.nail((x, -0.18, z), 0.05)
    k.torus(0.22, 0.04, "metal", T(Wd - 0.55, -0.22, 3.6) @ R("X", 90), segs=24)
    k.cyl(0.09, 0.12, "metal", T(Wd - 0.55, -0.17, 3.85) @ R("X", 90), segs=12, bevel=0.01)
