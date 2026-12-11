"""Hanging iron lantern with lit glass, 1.6 studs tall. In Studio add a PointLight (warm, about 255,220,180)."""
from kit import T, R


def make(k):
    w, h = 0.6, 0.9                              # glass box width, height; base at z=0.12
    k.box((w + 0.2, w + 0.2, 0.12), "metal", T(0, 0, 0.06), bevel=0.03, seg=2)
    k.box((w, w, h), "glass", T(0, 0, 0.12 + h / 2), bevel=0.0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((0.07, 0.07, h), "metal", T(sx * w / 2, sy * w / 2, 0.12 + h / 2), bevel=0.015, seg=2)
    k.box((w + 0.16, w + 0.16, 0.08), "metal", T(0, 0, 0.12 + h + 0.04), bevel=0.02, seg=2)
    k.cyl(0.5, 0.32, "metal", T(0, 0, 0.12 + h + 0.24) @ R("Z", 45), segs=4, r2=0.12, bevel=0.02)
    k.cyl(0.1, 0.08, "metal", T(0, 0, 0.12 + h + 0.44), segs=12, bevel=0.01)
    k.torus(0.16, 0.03, "metal", T(0, 0, 0.12 + h + 0.62) @ R("X", 90), segs=24)
