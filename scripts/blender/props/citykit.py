"""High-tech city kit for Sky Drill (zaiyh's reference projects/sky-drill/ref_city.jpg, 2026-12-11): a dense grid of
pale grey/white high-rises with glass window bands, and one central spire topped by a saucer and dome.
Pieces are exported as city_tower_a..e and city_spire (thin modules import from here). Studs, Z up, base at z=0."""
import math
from kit import T, R


def bands(k, w, d, z0, z1, step=3.2, mat="window"):
    z = z0 + 1.6
    while z < z1 - 1.0:
        k.box((w + 0.12, d + 0.12, 1.1), mat, T(0, 0, z), bevel=0.0); z += step


def block(k, w, d, z0, h, mat="white"):
    k.box((w, d, h), mat, T(0, 0, z0 + h / 2), bevel=0.15, seg=1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((0.9, 0.9, h + 0.2), "steel", T(sx * (w / 2 - 0.3), sy * (d / 2 - 0.3), z0 + h / 2), bevel=0.0)
    bands(k, w, d, z0, z0 + h)


def roof(k, w, d, z, mast=0.0):
    k.box((w + 0.6, d + 0.6, 0.6), "steel", T(0, 0, z + 0.3), bevel=0.05, seg=1)
    k.box((w * 0.4, d * 0.35, 1.6), "white", T(w * 0.15, -d * 0.12, z + 1.4), bevel=0.08, seg=1)   # plant room
    k.box((w * 0.2, d * 0.2, 1.0), "steel", T(-w * 0.25, d * 0.2, z + 1.1), bevel=0.05, seg=1)
    if mast:
        k.rod((-w * 0.2, -d * 0.2, z + 0.6), (-w * 0.2, -d * 0.2, z + mast), 0.18, "steel", segs=6)
        k.ball(0.35, "lightline", T(-w * 0.2, -d * 0.2, z + mast), sub=1)


def tower_a(k):   # slender high-rise
    block(k, 12, 12, 0, 70); roof(k, 12, 12, 70, mast=10)


def tower_b(k):   # broad mid-rise
    block(k, 20, 16, 0, 38); roof(k, 20, 16, 38)


def tower_c(k):   # stepped tower, two setbacks
    block(k, 18, 18, 0, 40); block(k, 13, 13, 40, 24); block(k, 8, 8, 64, 18); roof(k, 8, 8, 82, mast=12)


def tower_d(k):   # round tower
    k.cyl(7, 58, "white", T(0, 0, 29), segs=20, bevel=0.0)
    z = 2.0
    while z < 56:
        k.cyl(7.08, 1.1, "window", T(0, 0, z), segs=20, bevel=0.0); z += 3.2
    k.cyl(7.6, 0.8, "steel", T(0, 0, 58.4), segs=20, bevel=0.0)
    k.cyl(4.5, 3.0, "white", T(0, 0, 60.3), segs=16, bevel=0.0)
    k.rod((0, 0, 61.8), (0, 0, 70), 0.2, "steel", segs=6); k.ball(0.35, "lightline", T(0, 0, 70), sub=1)


def tower_e(k):   # low wide block with a podium
    block(k, 24, 18, 0, 8, mat="steel"); block(k, 20, 15, 8, 16); roof(k, 20, 15, 24)


def spire(k):     # central tower: podium, shaft, neck, saucer and dome
    k.lathe([(34, 0), (34, 3), (28, 4), (28, 9), (22, 10), (22, 16)], "white", T(0, 0, 0), segs=36)
    k.lathe([(22.2, 0), (22.2, 1.2)], "window", T(0, 0, 12), segs=36)
    k.lathe([(28.2, 0), (28.2, 1.2)], "window", T(0, 0, 6), segs=36)
    k.cyl(12, 104, "white", T(0, 0, 68), segs=28, bevel=0.0)                   # shaft
    z = 20.0
    while z < 118:
        k.cyl(12.08, 1.2, "window", T(0, 0, z), segs=28, bevel=0.0); z += 3.4
    for a in range(0, 360, 60):                                                # buttress fins
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        k.box((1.6, 6.0, 100), "steel", T(ca * 13, sa * 13, 66) @ R("Z", a + 90), bevel=0.0)
    k.lathe([(12, 0), (9, 6), (9, 12)], "steel", T(0, 0, 120), segs=28)        # neck
    k.lathe([(9, 0), (26, 4), (44, 9), (46, 11), (44, 13), (30, 16), (18, 18)], "white", T(0, 0, 130), segs=48)  # saucer
    k.lathe([(46.1, 0), (46.1, 1.2)], "lightline", T(0, 0, 140.4), segs=48)     # rim light
    k.lathe([(44.3, 0), (40, 1.6)], "window", T(0, 0, 142.2), segs=48)          # window ring
    k.lathe([(18, 0), (16, 5), (11, 9), (5, 11), (0.1, 11.6)], "window", T(0, 0, 148), segs=36)   # glass dome
    k.rod((0, 0, 159), (0, 0, 172), 0.5, "steel", segs=8); k.ball(0.9, "lightline", T(0, 0, 172), sub=1)
