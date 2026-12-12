"""Robot suit for R6 citizens (zaiyh, 2026-12-11: "make the robot suits in blender and put them over the dummies").
One piece per R6 part, each centred on that part's centre at scale 1 (Head ~1.25 cube, Torso 2x2x1, Arm/Leg 1x2x1),
front = -Y. Materials: steel shell, navy joints, cyan neon lights, 'paintred' accent (recoloured per robot in Studio).
Pieces are exported as robot_head / robot_torso / robot_arm / robot_leg (thin modules below import from here)."""
from kit import T, R


def head(k):
    k.box((1.46, 1.42, 1.36), "steel", T(0, 0, 0), bevel=0.12)
    k.box((1.14, 0.12, 0.4), "void", T(0, -0.68, 0.1), bevel=0.05)            # visor recess
    k.box((0.95, 0.08, 0.16), "cyan", T(0, -0.74, 0.1), bevel=0.03)           # eye strip
    for i in range(4):                                                         # mouth grille
        k.box((0.08, 0.06, 0.26), "navy", T(-0.27 + i * 0.18, -0.72, -0.38), bevel=0.01)
    for sx in (-1, 1):                                                         # ear discs
        k.cyl(0.28, 0.14, "paintred", T(sx * 0.76, 0, 0.02) @ R("Y", 90), segs=16)
        k.cyl(0.12, 0.18, "cyan", T(sx * 0.78, 0, 0.02) @ R("Y", 90), segs=12)
    k.box((0.3, 1.0, 0.1), "paintred", T(0, 0.1, 0.72), bevel=0.03)            # crest
    k.rod((0.36, 0.2, 0.7), (0.5, 0.25, 1.22), 0.035, "steel", segs=6)
    k.ball(0.08, "eyeglow", T(0.5, 0.25, 1.26), sub=1)


def torso(k):
    k.box((2.16, 1.14, 2.08), "steel", T(0, 0, 0.02), bevel=0.1)
    k.box((1.5, 0.08, 1.0), "paintred", T(0, -0.6, 0.38), bevel=0.04)          # chest plate
    k.cyl(0.26, 0.1, "navy", T(0, -0.66, 0.38) @ R("X", 90), segs=20)
    k.cyl(0.17, 0.12, "cyan", T(0, -0.68, 0.38) @ R("X", 90), segs=20)          # power core
    for i in range(3):                                                         # ab vents
        k.box((0.9, 0.06, 0.08), "navy", T(0, -0.59, -0.2 - i * 0.17), bevel=0.01)
    k.box((2.22, 1.2, 0.26), "navy", T(0, 0, -0.86), bevel=0.04)               # belt
    k.box((0.36, 0.06, 0.18), "eyeglow", T(0, -0.62, -0.86), bevel=0.02)        # buckle light
    k.box((1.3, 0.34, 1.2), "navy", T(0, 0.72, 0.25), bevel=0.06)              # back pack
    for sx in (-1, 1):
        k.cyl(0.13, 0.5, "steel", T(sx * 0.36, 0.95, 0.35), segs=10)           # exhaust pipes
        k.cyl(0.09, 0.06, "cyan", T(sx * 0.36, 0.95, 0.62), segs=10)
    k.box((1.0, 1.18, 0.14), "navy", T(0, 0, 1.03), bevel=0.03)                # collar


def arm(k):
    k.box((1.3, 1.26, 0.72), "paintred", T(0, 0, 0.72), bevel=0.12)            # shoulder pad
    k.box((1.1, 1.1, 0.75), "steel", T(0, 0, 0.05), bevel=0.06)
    k.box((1.04, 1.04, 0.16), "navy", T(0, 0, -0.38), bevel=0.02)              # elbow joint
    k.box((1.14, 1.14, 0.56), "steel", T(0, 0, -0.72), bevel=0.06)             # forearm
    k.box((0.08, 0.5, 0.1), "cyan", T(-0.58, 0, -0.7), bevel=0.01)             # outer light
    k.box((0.08, 0.5, 0.1), "cyan", T(0.58, 0, -0.7), bevel=0.01)


def leg(k):
    k.box((1.1, 1.1, 0.86), "steel", T(0, 0, 0.55), bevel=0.06)               # thigh
    k.box((1.04, 1.04, 0.16), "navy", T(0, 0, 0.04), bevel=0.02)               # knee joint
    k.box((0.5, 0.1, 0.34), "paintred", T(0, -0.56, 0.04), bevel=0.04)          # knee cap
    k.box((1.12, 1.12, 0.6), "steel", T(0, 0, -0.38), bevel=0.06)              # shin
    k.box((1.2, 1.42, 0.36), "paintred", T(0, -0.1, -0.84), bevel=0.08)        # boot
    k.box((1.22, 0.1, 0.08), "cyan", T(0, -0.82, -0.82), bevel=0.01)           # toe light
