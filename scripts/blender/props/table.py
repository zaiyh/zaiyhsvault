"""Plank table, 6 x 3.4 studs top at 3 studs (a seated R6 eats at it): four boards, legs, aprons, stretcher."""
from kit import T, R


def make(k):
    L, W, H = 6.0, 3.4, 3.0
    for i in range(4):
        k.box((L, W / 4 - 0.04, 0.2), "wood", T(0, (i - 1.5) * W / 4, H - 0.1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((H - 0.2, 0.3, 0.3), "wood", T(sx * (L / 2 - 0.45), sy * (W / 2 - 0.35), (H - 0.2) / 2) @ R("Y", 90), bevel=0.05)
        k.box((W - 1.0, 0.16, 0.36), "darkwood", T(sx * (L / 2 - 0.45), 0, H - 0.4) @ R("Z", 90))
    for sy in (-1, 1):
        k.box((L - 1.2, 0.16, 0.36), "darkwood", T(0, sy * (W / 2 - 0.35), H - 0.4))
    k.box((L - 1.2, 0.2, 0.2), "darkwood", T(0, 0, 0.6))
    for sx in (-1, 1):
        k.box((W - 0.9, 0.2, 0.2), "darkwood", T(sx * (L / 2 - 0.45), 0, 0.6) @ R("Z", 90))
        for sy in (-1, 1):
            k.nail((sx * (L / 2 - 0.45), sy * (W / 2 - 0.35), H + 0.005), 0.05)
