"""Town gatehouse, 30 wide: two square towers, an arched passage 10 wide x 13 tall, a raised portcullis,
battlements, banners, a name-sign board over the arch. Front faces -Y; the road passes along Y through the arch."""
import math
from kit import T, R

X, Y = (1, 0, 0), (0, 1, 0)


def make(k):
    for sx in (-1, 1):
        k.box((9, 9, 22), "stone", T(sx * 10.5, 0, 11), bevel=0.15)
        k.box((9.6, 9.6, 1.2), "stone", T(sx * 10.5, 0, 0.6), bevel=0.12)
        k.box((10, 10, 0.8), "stone", T(sx * 10.5, 0, 22.2), bevel=0.1)
        for i in range(3):
            for sy in (-1, 1):
                k.box((2.2, 1.0, 2.2), "stone", T(sx * 10.5 - 3.4 + i * 3.4, sy * 4.6, 23.6), bevel=0.1)
        for z in (9, 15):
            k.box((0.7, 0.3, 2.4), "window", T(sx * 10.5, -4.6, z), bevel=0.03)
    k.box((12, 9, 8), "stone", T(0, 0, 18), bevel=0.15)                        # bridge over the arch
    for i in range(12):                                                         # arch voussoirs
        a = math.pi * (i + 0.5) / 12
        k.box((1.4, 9.2, 1.0), "stone", T(-5.6 * math.cos(a), 0, 8.5 + 5.6 * math.sin(a) * 0.8) @ R(Y, math.degrees(a) - 90), bevel=0.08)
    for i in range(6):                                                          # raised portcullis
        k.box((0.3, 0.3, 4), "darkmetal", T(-4 + i * 1.6, -3.5, 12.5), bevel=0)
    k.box((10, 0.3, 0.3), "darkmetal", T(0, -3.5, 11), bevel=0)
    k.box((9, 0.4, 2.4), "darkwood", T(0, -4.7, 19.2), bevel=0.08)            # sign board (add text in Studio)
    for i in range(6):
        k.box((2.6, 1.0, 2.2), "stone", T(-5 + i * 2, -4.1, 22.6), bevel=0.1)
