"""Robot suit for R6 citizens, v2 (zaiyh, 2026-12-11: v1 "looks too childish, make them look better").
Tapered gunmetal armour over a dark steel frame, a narrow glowing eye slit, exposed joints and pistons, panel lines,
and a thin muted 'paintred' accent recoloured per robot in Studio. One piece per R6 part, centred on that part's centre
at scale 1 (Head ~1.25 cube, Torso 2x2x1, Arm/Leg 1x2x1), front = -Y. Each make() prints its bbox centre, which Studio
needs to line the piece up with its part (see notes)."""
import bmesh
from mathutils import Vector
from kit import T, R


def taper(k, z0, w0, d0, z1, w1, d1, mat, M=None, y=0.0, bevel=0.03):
    """Frustum from a w0 x d0 rectangle at z0 to w1 x d1 at z1 (centred on x=0, y)."""
    bm = bmesh.new()
    lo = [bm.verts.new((sx * w0 / 2, y + sy * d0 / 2, z0)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    hi = [bm.verts.new((sx * w1 / 2, y + sy * d1 / 2, z1)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    bm.faces.new(lo[::-1]); bm.faces.new(hi)
    for i in range(4):
        j = (i + 1) % 4; bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    return k.finish(k._obj("taper", bm), mat, M if M is not None else T(0, 0, 0), bevel, 2)


def report(k, name):
    lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3)
    for ob in k.sc.objects:
        if ob.type != "MESH": continue
        for c in ob.bound_box:
            w = ob.matrix_world @ Vector(c); lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    c = (lo + hi) / 2
    print(f"[suit] {name} centre x {c.x:.3f} y {c.y:.3f} z {c.z:.3f}")


def head(k):
    taper(k, -0.2, 1.36, 1.38, 0.68, 1.18, 1.22, "gunmetal")                    # cranium
    taper(k, -0.72, 0.92, 1.0, -0.2, 1.3, 1.3, "darkmetal", y=-0.03)            # jaw / faceplate
    k.box((1.44, 0.3, 0.14), "gunmetal", T(0, -0.62, 0.2) @ R("X", -12), bevel=0.03)   # brow
    k.box((1.08, 0.1, 0.2), "void", T(0, -0.67, 0.01), bevel=0.02)             # visor recess
    k.box((0.86, 0.06, 0.06), "lightline", T(0, -0.71, 0.01), bevel=0.0)        # eye slit
    for i in range(5):                                                         # mouth vents
        k.box((0.05, 0.06, 0.26), "void", T(-0.2 + i * 0.1, -0.53, -0.44), bevel=0.0)
    for sx in (-1, 1):
        k.box((0.08, 0.72, 0.1), "paintred", T(sx * 0.69, 0, 0.1), bevel=0.01)  # side stripe
        k.cyl(0.2, 0.1, "darkmetal", T(sx * 0.7, 0.12, -0.2) @ R("Y", 90), segs=6, bevel=0.01)  # audio bolt
        k.rod((sx * 0.26, 0.15, -0.7), (sx * 0.3, 0.15, -0.95), 0.05, "metal", segs=6)          # neck pistons
    k.box((0.08, 1.0, 0.16), "darkmetal", T(0, 0.05, 0.75), bevel=0.02)        # crest fin
    report(k, "head")


def torso(k):
    taper(k, -0.3, 1.72, 0.98, 1.0, 2.18, 1.14, "gunmetal")                     # chest
    k.box((1.5, 0.88, 0.62), "metal", T(0, 0, -0.62), bevel=0.02)               # spine core
    for i in range(3):                                                         # ab plates
        k.box((1.62, 0.96, 0.15), "darkmetal", T(0, -0.02, -0.4 - i * 0.2), bevel=0.02)
    k.box((2.02, 1.08, 0.2), "darkmetal", T(0, 0, -0.93), bevel=0.03)           # pelvis
    for sx in (-1, 1):
        k.box((0.82, 0.12, 0.62), "darkmetal", T(sx * 0.47, -0.58, 0.55) @ R("Z", sx * 6) @ R("X", -6), bevel=0.02)  # pecs
        k.box((0.07, 0.06, 0.7), "paintred", T(sx * 0.96, -0.56, 0.5), bevel=0.0)   # accent line
        k.box((0.02, 0.04, 1.1), "void", T(sx * 0.2, -0.6, 0.35), bevel=0.0)         # panel seam
    k.cyl(0.24, 0.1, "darkmetal", T(0, -0.66, 0.2) @ R("X", 90), segs=6, bevel=0.01)
    k.cyl(0.14, 0.12, "lightline", T(0, -0.69, 0.2) @ R("X", 90), segs=6, bevel=0.0)  # reactor
    taper(k, -0.2, 1.0, 0.3, 0.9, 1.3, 0.36, "darkmetal", y=0.72)              # back unit
    for i in range(3):
        k.box((0.8, 0.04, 0.05), "lightline", T(0, 0.92, 0.1 + i * 0.22), bevel=0.0)  # back vents
    for sx in (-1, 1):
        k.rod((sx * 0.55, 0.75, 0.9), (sx * 0.85, 0.5, 1.05), 0.06, "metal", segs=6)  # shoulder pistons
    k.box((1.1, 1.0, 0.12), "darkmetal", T(0, 0, 1.05), bevel=0.02)             # collar
    report(k, "torso")


def arm(k):
    taper(k, 0.42, 1.34, 1.3, 1.06, 1.08, 1.08, "gunmetal")                     # pauldron
    k.box((1.36, 1.32, 0.07), "paintred", T(0, 0, 0.47), bevel=0.0)             # pauldron trim
    k.box((0.84, 0.84, 0.62), "darkmetal", T(0, 0, 0.12), bevel=0.02)           # upper arm
    k.rod((0, -0.45, 0.35), (0, -0.45, -0.15), 0.05, "metal", segs=6)          # bicep piston
    k.cyl(0.36, 1.0, "metal", T(0, 0, -0.26) @ R("Y", 90), segs=10, bevel=0.01) # elbow
    taper(k, -0.96, 1.02, 1.02, -0.36, 1.12, 1.12, "gunmetal")                  # forearm
    for sx in (-1, 1):
        k.box((0.04, 0.55, 0.05), "lightline", T(sx * 0.56, 0, -0.62), bevel=0.0)
    report(k, "arm")


def leg(k):
    k.box((1.0, 0.98, 0.14), "darkmetal", T(0, 0, 0.92), bevel=0.02)           # hip joint
    taper(k, 0.14, 1.0, 1.0, 0.86, 1.1, 1.1, "gunmetal")                        # thigh
    k.cyl(0.34, 0.98, "metal", T(0, 0, 0.02) @ R("Y", 90), segs=10, bevel=0.01) # knee
    k.box((0.58, 0.14, 0.5), "paintred", T(0, -0.55, 0.06) @ R("X", -10), bevel=0.02)  # knee guard
    taper(k, -0.66, 0.9, 0.95, -0.06, 1.08, 1.08, "gunmetal")                   # shin
    k.rod((0, 0.48, -0.1), (0, 0.44, -0.62), 0.05, "metal", segs=6)            # calf piston
    taper(k, -0.98, 1.14, 1.46, -0.66, 0.98, 1.04, "darkmetal", y=-0.12)       # boot
    k.box((1.16, 1.48, 0.05), "void", T(0, -0.12, -0.98), bevel=0.0)           # sole
    report(k, "leg")
