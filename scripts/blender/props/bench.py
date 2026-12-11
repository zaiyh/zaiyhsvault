"""Two-plank bench on trestle legs, seat at 2 studs, 6 studs long."""
from kit import T, R


def make(k):
    L, H = 6.0, 2.0
    for y in (-0.33, 0.33):
        k.box((L, 0.62, 0.18), "wood", T(0, y, H - 0.09))
    for sx in (-1, 1):
        x = sx * (L / 2 - 0.7)
        for sy in (-1, 1):
            k.beam((x, sy * 0.55, 0), (x, sy * 0.3, H - 0.18), 0.22, 0.22, "wood", bevel=0.04)
        k.box((1.0, 0.16, 0.2), "darkwood", T(x, 0, H - 0.28) @ R("Z", 90))
        k.box((0.9, 0.14, 0.16), "darkwood", T(x, 0, 0.5) @ R("Z", 90))
        for y in (-0.33, 0.33): k.nail((x, y, H + 0.005), 0.045)
    k.box((L - 1.4, 0.16, 0.16), "darkwood", T(0, 0, 0.5))
