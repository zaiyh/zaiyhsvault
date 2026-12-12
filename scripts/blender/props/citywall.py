"""Sky Drill city defences and sky traffic (zaiyh, 2026-12-11: "a bunch of big walls surrounding the city ... the robot
too" and "cool looking ships in the sky, like big blimps made of metal").
city_wall (60 long, 56 tall battered wall, runs along X, outside = -Y, base at z=0 with 20 of foundation below),
city_wall_tower (round bastion for the joins), city_wall_gate (wall with a 20x36 gateway), city_airship (metal blimp,
about 112 long along X with gondola, fins and engine pods)."""
import math
from kit import T, R
from robosuit import taper


def _face_band(k, z, length):
    d = 18 + (10 - 18) * (z + 20) / 70.0                     # wall depth at height z (battered)
    k.box((length + 0.2, 0.7, 1.4), "darkmetal", T(0, -d / 2 - 0.15, z), bevel=0.0)


def wall(k, length=60.0):
    taper(k, -20, length, 18, 50, length, 10, "steel", bevel=0.2)
    k.box((length, 12, 3), "white", T(0, 0, 51.5), bevel=0.15, seg=1)          # walkway cap
    for x in range(-25, 26, 10):
        k.box((5, 3, 4), "steel", T(x, -4.5, 55), bevel=0.1, seg=1)          # parapet blocks
    for z in (6, 20, 34):
        _face_band(k, z, length)
    k.box((length + 0.2, 0.4, 0.5), "lightline", T(0, -5.7, 47.5), bevel=0.0)  # lit top seam
    for x in (-20, 0, 20):                                                      # buttresses
        taper(k, -20, 5, 6, 44, 4, 2, "darkmetal", T(x, -9.5, 0) @ R("Z", 0), bevel=0.1)
        k.box((0.4, 0.3, 6), "lightline", T(x, -12.6, 8), bevel=0.0)


def tower(k):
    k.cyl(13, 90, "steel", T(0, 0, 25), segs=24, bevel=0.0)                     # -20 .. 70
    for z in (8, 24, 40, 56):
        k.cyl(13.15, 1.4, "darkmetal", T(0, 0, z), segs=24, bevel=0.0)
    k.cyl(15, 3, "white", T(0, 0, 71.5), segs=24, bevel=0.0)
    k.cyl(15.1, 0.6, "lightline", T(0, 0, 70.2), segs=24, bevel=0.0)
    k.cyl(9, 6, "steel", T(0, 0, 76), segs=16, bevel=0.0)
    k.rod((0, 0, 79), (0, 0, 92), 0.5, "steel", segs=6); k.ball(0.9, "lightline", T(0, 0, 92), sub=1)
    for a in range(0, 360, 45):                                                 # slit lights
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        k.box((0.5, 0.5, 8), "lightline", T(ca * 13.1, sa * 13.1, 62) @ R("Z", a), bevel=0.0)


def gate(k):
    for sx in (-1, 1):
        taper(k, -20, 20, 18, 50, 20, 10, "steel", T(sx * 20, 0, 0), bevel=0.2)
        k.box((20, 12, 3), "white", T(sx * 20, 0, 51.5), bevel=0.15, seg=1)
        for z in (6, 20, 34):
            k.box((20.2, 0.7, 1.4), "darkmetal", T(sx * 20, -(18 + (10 - 18) * (z + 20) / 70.0) / 2 - 0.15, z), bevel=0.0)
    k.box((20, 13, 14), "steel", T(0, 0, 43), bevel=0.2, seg=1)                # lintel over the 20 x 36 opening
    k.box((20, 12, 3), "white", T(0, 0, 51.5), bevel=0.15, seg=1)
    k.box((22, 0.5, 0.8), "lightline", T(0, -6.8, 36.4), bevel=0.0)            # lit frame
    for sx in (-1, 1):
        k.box((0.8, 0.5, 36), "lightline", T(sx * 10.6, -7.0, 18), bevel=0.0)
    k.box((14, 0.6, 5), "darkmetal", T(0, -6.9, 43), bevel=0.05)               # emblem plate
    k.cyl(1.6, 0.4, "lightline", T(0, -7.3, 43) @ R("X", 90), segs=6, bevel=0.0)


def airship(k):
    hull = [(0.1, 0), (5, 5), (10, 15), (13, 32), (13.5, 56), (13, 80), (10, 98), (6, 108), (0.1, 112)]
    k.lathe(hull, "steel", T(56, 0, 0) @ R("Y", -90), segs=24, groove=0.03)
    for x in (-36, -14, 8, 30):                                                 # hull ribs
        r = 13.3 if abs(x) < 30 else 12.2
        k.torus(r, 0.45, "darkmetal", T(x, 0, 0) @ R("Y", 90), segs=28)
    for a in (0, 90, 180, 270):                                                 # tail fins
        k.box((16, 0.8, 9), "darkmetal", T(-46, 0, 0) @ R("X", a) @ T(0, 0, 13.5), bevel=0.1)
    k.box((34, 9, 6), "darkmetal", T(2, 0, -15), bevel=0.4)                    # gondola
    k.box((30, 9.2, 1.0), "lightline", T(3, 0, -14.4), bevel=0.0)              # gondola windows
    k.box((8, 0.4, 0.4), "lightline", T(56.5, 0, 0) @ R("Y", 90), bevel=0.0)   # nose light
    for sy in (-1, 1):                                                          # engine pods
        k.rod((-8, sy * 13, -6), (-8, sy * 19, -6), 0.6, "darkmetal", segs=6)
        k.cyl(3.0, 14, "steel", T(-8, sy * 20, -6) @ R("Y", 90), segs=14, bevel=0.0)
        k.cyl(2.3, 0.6, "lightline", T(-15.3, sy * 20, -6) @ R("Y", 90), segs=14, bevel=0.0)
    k.box((60, 0.5, 0.5), "lightline", T(0, -13.6, 2), bevel=0.0)              # side running lights
    k.box((60, 0.5, 0.5), "lightline", T(0, 13.6, 2), bevel=0.0)
