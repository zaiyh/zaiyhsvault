"""Sky Drill set piece: the giant buried metal face (original design), 26 wide x 22 tall, faces -Y.
The eyes are a separate 'eyeglow' piece (Neon): hide or show them in Studio to make it 'open its eyes'.
Forehead keyhole sized for Riko's drill (gold ring, black hole)."""
from kit import T, R

X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def make(k):
    k.box((26, 10, 20), "redmetal", T(0, 0, 10), bevel=0.9, seg=4)                     # head
    k.box((22, 1.2, 15), "redmetal", T(0, -5.3, 9.5), bevel=0.4)                         # face plate
    for s in (-1, 1):
        k.box((11, 1.6, 2.2), "darkmetal", T(s * 5.8, -6.0, 15.6) @ R(Y, s * 14), bevel=0.3)   # angry brow
        k.box((7.2, 1.0, 3.6), "darkmetal", T(s * 6.2, -5.9, 12), bevel=0.4)                  # eye socket
        k.box((6.0, 0.6, 2.4), "eyeglow", T(s * 6.2, -6.3, 12), bevel=0.25)                   # eye (Neon)
        k.box((4.0, 1.4, 5.5), "redmetal", T(s * 9.2, -5.9, 6.0) @ R(Y, s * -10), bevel=0.4)  # cheek plate
        k.cyl(3.2, 2.2, "metal", T(s * 13.8, 0, 11) @ R(Y, 90), segs=20, bevel=0.2)           # ear disc
        k.cyl(1.6, 2.6, "darkmetal", T(s * 14.4, 0, 11) @ R(Y, 90), segs=16, bevel=0.15)
        k.box((2.2, 6, 7), "redmetal", T(s * 10.5, 1, 22) @ R(Y, s * -25), bevel=0.5)          # head fin
        for z in (3.0, 8.5, 14.0):
            k.nail((s * 12.2, -5.95, z), 0.28)
    k.box((2.6, 1.8, 6.5), "darkmetal", T(0, -6.0, 8.2), bevel=0.4)                     # nose ridge
    k.box((14, 1.0, 4.4), "darkmetal", T(0, -5.9, 3.4), bevel=0.4)                     # mouth
    for i in range(7):
        k.box((0.7, 0.8, 3.6), "metal", T(-5.4 + i * 1.8, -6.4, 3.4), bevel=0.12, seg=2)   # teeth slats
    k.torus(1.0, 0.28, "gold", T(0, -6.0, 18.2) @ R(X, 90))                             # keyhole ring
    k.cyl(0.62, 0.8, "darkmetal", T(0, -5.9, 18.2) @ R(X, 90), segs=16, bevel=0)        # keyhole
