"""Plank crate, 2.6 studs: boards on every side, a frame on the edges, a diagonal brace on the long faces."""
from kit import T, R


def make(k):
    S, B, FR = 2.6, 0.1, 0.2                    # size, board thickness, frame width
    h = S / 2
    for i in range(3):                          # side boards, three per face
        off = (i - 1) * (S - 2 * FR) / 3
        k.box((S - 2 * FR, B, (S - 2 * FR) / 3 - 0.03), "wood", T(0, -h + B / 2, h + off))          # front
        k.box((S - 2 * FR, B, (S - 2 * FR) / 3 - 0.03), "wood", T(0, h - B / 2, h + off))           # back
        k.box((S - 2 * FR, B, (S - 2 * FR) / 3 - 0.03), "wood", T(-h + B / 2, 0, h + off) @ R("Z", 90))
        k.box((S - 2 * FR, B, (S - 2 * FR) / 3 - 0.03), "wood", T(h - B / 2, 0, h + off) @ R("Z", 90))
        k.box((S - 2 * FR, (S - 2 * FR) / 3 - 0.03, B), "wood", T(0, off, S - B / 2))               # lid
    e = h - FR / 2                              # edge frame: the cube's 12 edges
    for a in (-1, 1):
        for b in (-1, 1):
            z = FR / 2 if b < 0 else S - FR / 2
            k.box((S, FR, FR), "darkwood", T(0, a * e, z))                                  # along X
            k.box((S - 2 * FR, FR, FR), "darkwood", T(a * e, 0, z) @ R("Z", 90))            # along Y
            k.box((S - 2 * FR, FR, FR), "darkwood", T(a * e, b * e, h) @ R("Y", 90))        # uprights
    for sy in (-1, 1):                          # diagonal brace on front and back
        k.box(((S - 2 * FR) * 1.38, FR * 0.9, B), "darkwood", T(0, sy * (h + 0.0), h) @ R("Y", 45) @ R("X", 90))
    for sx in (-1, 1):
        for sz in (-1, 1):
            for sy in (-1, 1):
                k.nail((sx * (h - 0.1), sy * (h + 0.01), h + sz * (h - 0.1)), 0.04)
