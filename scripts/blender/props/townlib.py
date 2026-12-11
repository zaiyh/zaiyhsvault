"""Shared builder for the royal-town houses: timber-framed plaster house with a pitched roof, gables, door, windows
with flower boxes and a chimney. Front faces -Y, origin at the bottom centre."""
import math, random
import bmesh
from mathutils import Vector
from kit import T, R

X, Y = (1, 0, 0), (0, 1, 0)


def prism(k, pts, depth, mat, M):
    """Triangle (x, z) points extruded along Y by depth (gable ends)."""
    bm = bmesh.new()
    a = [bm.verts.new((x, -depth / 2, z)) for x, z in pts]; b = [bm.verts.new((x, depth / 2, z)) for x, z in pts]
    bm.faces.new(a[::-1]); bm.faces.new(b)
    for i in range(3):
        j = (i + 1) % 3; bm.faces.new((a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return k.finish(k._obj("gable", bm), mat, M, 0.05, 2, "X")


def house(k, w, d, floors, wall="plaster", roof="rooftile", pitch=38):
    fh = 7.0; H = 1.2 + fh * floors
    k.box((w + 0.8, d + 0.8, 1.2), "stone", T(0, 0, 0.6), bevel=0.12)
    k.box((w, d, fh * floors), wall, T(0, 0, 1.2 + fh * floors / 2), bevel=0.08)
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((0.55, 0.55, fh * floors), "darkwood", T(sx * (w / 2), sy * (d / 2), 1.2 + fh * floors / 2), bevel=0.06)
    for f in range(floors + 1):
        for sy in (-1, 1):
            k.box((w + 0.3, 0.5, 0.5), "darkwood", T(0, sy * (d / 2 + 0.02), 1.2 + f * fh), bevel=0.05)
    for f in range(floors):                          # cross braces on the front, either side of the door/windows
        z0 = 1.2 + f * fh
        for sx in (-1, 1):
            x = sx * (w / 2 - 1.2)
            k.beam((x - 0.9, -d / 2 - 0.05, z0 + 0.3), (x + 0.9, -d / 2 - 0.05, z0 + fh - 0.3), 0.35, 0.35, "darkwood", bevel=0.04)
    # door
    k.box((2.2, 0.35, 4.0), "darkwood", T(0, -d / 2 - 0.12, 3.2), bevel=0.08)
    k.box((2.9, 0.3, 0.5), "darkwood", T(0, -d / 2 - 0.15, 5.4), bevel=0.05)
    k.ball(0.14, "gold", T(0.7, -d / 2 - 0.35, 3.2), sub=1)
    # windows with shutters and flower boxes
    xs = [-w / 2 + 2.6, w / 2 - 2.6]
    for f in range(floors):
        z = 1.2 + f * fh + 4.2
        for x in (xs if f == 0 else xs + [0]):
            k.box((1.8, 0.25, 2.0), "window", T(x, -d / 2 - 0.08, z), bevel=0.05)
            k.box((2.2, 0.3, 0.25), "darkwood", T(x, -d / 2 - 0.12, z + 1.1), bevel=0.04)
            k.box((0.18, 0.3, 2.0), "darkwood", T(x, -d / 2 - 0.12, z), bevel=0.02)
            k.box((2.3, 0.7, 0.5), "darkwood", T(x, -d / 2 - 0.45, z - 1.25), bevel=0.05)
            for i in range(5):
                k.ball(0.32, "leaf", T(x - 0.9 + i * 0.45, -d / 2 - 0.5, z - 0.85), sub=1)
                k.ball(0.15, random.choice(("pink", "eyeglow", "white", "redcloth")), T(x - 0.9 + i * 0.45, -d / 2 - 0.75, z - 0.6), sub=1)
    # roof: two tilted slabs (ridge along X), gable ends, ridge beam, chimney
    a = math.radians(pitch); half = d / 2 + 0.9; L = half / math.cos(a); rise = half * math.tan(a)
    for s in (-1, 1):
        k.box((w + 1.8, L, 0.5), roof, T(0, s * half / 2, H + rise / 2) @ R(X, s * -pitch), bevel=0.1)
    for sx in (-1, 1):
        prism(k, [(-d / 2, H), (d / 2, H), (0, H + (d / 2) * math.tan(a))], 0.6, wall, T(sx * (w / 2 - 0.3), 0, 0) @ R((0, 0, 1), 90))
    k.box((w + 2.0, 0.6, 0.6), "darkwood", T(0, 0, H + rise + 0.1), bevel=0.06)
    k.box((1.6, 1.6, rise + 3.0), "brick", T(w / 2 - 2.2, d / 4, H + (rise + 3.0) / 2 + 0.6), bevel=0.08)
