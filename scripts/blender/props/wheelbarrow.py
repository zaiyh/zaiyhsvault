"""Wooden wheelbarrow with a dirt heap and a shovel. +Y is the wheel end. Build: run.py -- library/props wheelbarrow"""
import math, random
from mathutils import Vector, Matrix
from kit import T, R


def make(k):
    F = 1.19                                    # top of the tray floor
    H0, H1 = Vector((0, 2.2, 0.62)), Vector((0, -3.3, 1.5))

    def hp(s, y, drop=0.0):                     # point on the handle line
        t = (H0.y - y) / (H0.y - H1.y)
        return Vector((s * (0.75 + 0.03 * t), y, H0.z + (H1.z - H0.z) * t - drop))

    for x in (-0.8, 0.0, 0.8):
        k.box((2.9, 0.78, 0.12), "wood", T(x, 0.05, F - 0.06) @ R("Z", 90))
    TS = 14
    for s in (-1, 1):
        for zc in (0.19, 0.56):
            L = 3.0 + zc * 0.5
            M = T(s * (1.26 + zc * math.tan(math.radians(TS))), 0.05, F + zc) @ R("Y", s * TS) @ R("Z", 90)
            k.box((L, 0.12, 0.36), "wood", M)
            for e in (-1, 1): k.nail(M @ Vector((e * (L / 2 - 0.22), -s * 0.07, 0)))
    for t, ang in ((1, 28), (-1, 12)):
        for zc in (0.19, 0.56):
            M = T(0, t * (1.5 + zc * math.tan(math.radians(ang))) + 0.05, F + zc) @ R("X", -t * ang)
            k.box((2.6 + zc * 0.5, 0.12, 0.36), "wood", M)
            for e in (-1, 1): k.nail(M @ Vector((e * (1.1 + zc * 0.2), t * 0.07, 0)))
    for s in (-1, 1):
        for t in (-1, 1):
            k.box((0.08, 0.34, 0.8), "metal", T(s * 1.4, t * 1.58 + 0.05, F + 0.38) @ R("Z", s * t * 45), bevel=0.02, seg=2)
        k.box((3.3, 0.05, 0.1), "metal", T(s * (1.26 + 0.74 * math.tan(math.radians(TS))), 0.05, F + 0.74) @ R("Y", s * TS) @ R("Z", 90), bevel=0.02, seg=2)
        k.beam(hp(s, H0.y), hp(s, H1.y), 0.2, 0.2, "wood")
        k.rod(hp(s, -2.6), hp(s, -3.36), 0.13, "leather", bevel=0.04)
        k.beam((s * 0.86, -1.62, 0.0), hp(s, -1.45, 0.09), 0.17, 0.17, "wood", bevel=0.035)
        k.beam((s * 0.81, -1.54, 0.5), hp(s, -0.45, 0.07), 0.1, 0.1, "wood", bevel=0.025, seg=2)
        k.box((0.24, 0.24, 0.08), "metal", T(s * 0.86, -1.62, 0.04), bevel=0.02, seg=2)

    C = Vector((0, 2.1, 0.55)); W = T(*C) @ R("Y", 90)
    k.cyl(0.47, 0.18, "wood", W, segs=32, grain="X")
    k.torus(0.5, 0.065, "metal", W)
    k.cyl(0.14, 0.32, "metal", W, segs=16, bevel=0.02)
    k.rod((-0.82, C.y, C.z), (0.82, C.y, C.z), 0.05, "metal", bevel=0.01)
    for a in range(4):
        th = math.radians(a * 90 + 45)
        for sx in (-1, 1): k.nail((sx * 0.1, C.y + 0.3 * math.cos(th), C.z + 0.3 * math.sin(th)))

    k.ball(1.0, "dirt", T(0, 0.05, F + 0.33), sub=4, squash=(1.12, 1.38, 0.42), bumps=0.09)
    for _ in range(7):
        x, y = random.uniform(-0.75, 0.75), random.uniform(-0.95, 0.95)
        z = F + 0.33 + 0.42 * math.sqrt(max(0, 1 - (x / 1.12) ** 2 - (y / 1.38) ** 2))
        k.ball(random.uniform(0.07, 0.13), "stone", T(x, y, z) @ R("Z", random.uniform(0, 90)), sub=1, squash=(1, 0.8, 0.6), bumps=0.2)

    p0, p1 = Vector((0.4, -0.15, F + 0.55)), Vector((0.78, -1.75, 3.25))
    k.rod(p0, p1, 0.055, "wood", bevel=0.015)
    rot = k.frame(p0, p1)[0].to_3x3().to_4x4(); d = (p1 - p0).normalized()
    k.box((0.62, 0.48, 0.05), "metal", Matrix.Translation(p0 - d * 0.28) @ rot, bevel=0.02, seg=2)
    k.box((0.1, 0.38, 0.1), "wood", Matrix.Translation(p1) @ rot, bevel=0.03)
