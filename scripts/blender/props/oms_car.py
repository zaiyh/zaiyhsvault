"""One More Second: THE CAR. Boxy 1980s sedan, 15 long x 6.4 wide x 5.2 high, dark teal, flat panels, two bright
rectangle lamps a side, black grille, open glass so the driver reads inside (the driver is a Roblox avatar seated in Studio).
Rigged: wheel_fl / wheel_fr / wheel_rl / wheel_rr turn on X; everything else is "body" (pitches 5 degrees at the brakes);
"brake" = tail lamps on their own, so Studio can switch them to Neon when the tyres lock.
Build: blender -b -P scripts/blender/props/run.py -- library/props --parts oms_car
Front faces -Y, ground at 0."""
import math
import bmesh
from mathutils import Vector, Matrix
from kit import T, R

HW = 3.2                                   # half width
WR, WY_F, WY_R = 1.08, -4.55, 4.35         # wheel radius, axle positions
BELT, ROOF = 2.9, 5.2


def prism(k, pts, x0, x1, mat, bevel=0.1, seg=3):
    """Side profile [(y, z), ...] (counter-clockwise seen from +X) pushed across the car from x0 to x1."""
    bm = bmesh.new()
    a = [bm.verts.new((x0, y, z)) for y, z in pts]; b = [bm.verts.new((x1, y, z)) for y, z in pts]
    n = len(pts)
    bm.faces.new(a); bm.faces.new(list(reversed(b)))
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((a[j], a[i], b[i], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return k.finish(k._obj("prism", bm), mat, Matrix(), bevel, seg, "Y")


def quad(k, p, thick, mat, bevel=0.0):
    """Flat pane through four corner points (in order), given a thickness."""
    p = [Vector(v) for v in p]; nrm = (p[1] - p[0]).cross(p[3] - p[0]).normalized() * thick / 2
    bm = bmesh.new()
    a = [bm.verts.new(v + nrm) for v in p]; b = [bm.verts.new(v - nrm) for v in p]
    bm.faces.new(a); bm.faces.new(list(reversed(b)))
    for i in range(4):
        j = (i + 1) % 4; bm.faces.new((a[j], a[i], b[i], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return k.finish(k._obj("quad", bm), mat, Matrix(), bevel, 2, "Y")


def arch(cy, r=1.42, z0=0.72):
    t0 = math.degrees(math.asin((z0 - WR) / r)); out = []
    for i in range(29):                                    # rear lip -> over the top -> front lip (y falling); 28 steps: a smooth edge close up
        t = math.radians(t0 + (180 - 2 * t0) * i / 28)
        out.append((cy + r * math.cos(t), WR + r * math.sin(t)))
    return out


def make(k):
    k.pivots = {}; k.preview_res = 640
    k.views = [(-0.85, -1.0, 0.42), (0.9, 1.0, 0.5), (-1.0, -0.05, 0.12), (0.0, -1.0, 0.18)]

    def tag(part, i0):
        for p in k.pieces[i0:]: p["part"] = part

    # ---------- lower body: one profile with the wheel arches and an open cabin tub ----------
    prof = [(-7.35, 0.95), (-6.2, 0.72)] + list(reversed(arch(WY_F))) + list(reversed(arch(WY_R))) + [(6.3, 0.72), (7.35, 1.0)]
    # the list above runs front -> rear along the bottom; now up the tail, forward over the top
    prof += [(7.4, 2.72), (4.75, BELT), (4.75, 2.2), (-3.35, 2.2), (-3.35, BELT), (-7.25, 2.62)]
    prof = list(reversed(prof))                                                   # counter-clockwise from +X
    prism(k, prof, -HW, HW, "carteal", bevel=0.11)
    for s in (-1, 1):                                                             # door tops close the tub sides
        k.box((0.34, 8.1, 0.78), "carteal", T(s * (HW - 0.17), 0.7, 2.52), bevel=0.06, seg=2, grain="Y")
    k.box((5.7, 8.0, 0.06), "trim", T(0, 0.7, 2.24), bevel=0)                    # cabin floor, dark
    k.box((5.2, 14.0, 0.5), "trim", T(0, 0, 0.75), bevel=0.05, seg=1)            # chassis: no daylight under the car

    # ---------- greenhouse: leaning pillars, roof, glass ----------
    ZT = ROOF - 0.26; XB, XT = HW - 0.14, HW - 0.5                                # pillar feet / heads (tumblehome)
    A0, A1 = -3.2, -1.75; C0, C1 = 4.55, 3.45; BY = 0.85
    for s in (-1, 1):
        k.beam((s * XB, A0, BELT - 0.05), (s * XT, A1, ZT + 0.05), 0.34, 0.26, "carteal", bevel=0.05, seg=2)
        k.beam((s * XB, C0, BELT - 0.05), (s * XT, C1, ZT + 0.05), 0.46, 0.26, "carteal", bevel=0.05, seg=2)
        k.beam((s * XB, BY, BELT - 0.05), (s * XT, BY, ZT + 0.05), 0.30, 0.22, "trim", bevel=0.04, seg=2)
        # side glass: front and rear panes
        for (y0b, y0t, y1b, y1t) in ((A0 + 0.2, A1 + 0.1, BY - 0.1, BY - 0.1), (BY + 0.1, BY + 0.1, C0 - 0.2, C1 - 0.1)):
            quad(k, [(s * XB, y0b, BELT), (s * XB, y1b, BELT), (s * XT, y1t, ZT), (s * XT, y0t, ZT)], 0.05, "carglass")
        k.box((0.1, 5.4, 0.08), "chrome", T(s * (XT + 0.02), (A1 + C1) / 2, ZT + 0.2), bevel=0.02, seg=1, grain="Y")   # rain gutter
    k.box((2 * XT + 0.3, C1 - A1 + 0.5, 0.3), "carteal", T(0, (A1 + C1) / 2, ROOF - 0.15), bevel=0.1, grain="Y")       # roof
    quad(k, [(-XB + 0.1, A0, BELT), (XB - 0.1, A0, BELT), (XT - 0.1, A1, ZT), (-XT + 0.1, A1, ZT)], 0.05, "carglass")  # windshield
    quad(k, [(-XB + 0.1, C0, BELT), (XB - 0.1, C0, BELT), (XT - 0.1, C1, ZT), (-XT + 0.1, C1, ZT)], 0.05, "carglass")  # rear window
    k.box((2 * XB, 0.2, 0.12), "trim", T(0, A0 - 0.05, BELT + 0.02), bevel=0.03, seg=1)                                # windshield rubber
    for s in (-1, 1):                                                                                                    # wipers
        k.beam((s * 0.3 + 0.9, A0 - 0.12, BELT + 0.08), (s * 0.3 - 0.9, A0 + 0.42, BELT + 0.86), 0.06, 0.05, "black", bevel=0.01, seg=1)

    # ---------- inside: dash, wheel, seats (seen through the glass) ----------
    k.box((5.9, 0.9, 0.5), "trim", T(0, A0 + 0.55, 2.62), bevel=0.1)                                                   # dashboard
    k.torus(0.52, 0.07, "black", T(-1.45, A0 + 1.25, 3.0) @ R("X", 62), segs=24)                                       # steering wheel
    k.rod((-1.45, A0 + 0.8, 2.75), (-1.45, A0 + 1.25, 3.0), 0.07, "black", segs=10, bevel=0.0)
    for x in (-1.45, 1.45):
        k.box((2.2, 0.45, 2.0), "seat", T(x, 0.55, 3.05) @ R("X", -9), bevel=0.14)                                    # front seat backs
        k.box((1.0, 0.36, 0.62), "seat", T(x, 0.74, 4.3) @ R("X", -9), bevel=0.14)                                    # head rests
        k.box((2.2, 2.0, 0.4), "seat", T(x, -0.55, 2.42), bevel=0.12)                                                 # cushions
    k.box((5.5, 0.5, 1.9), "seat", T(0, 3.85, 3.0) @ R("X", -12), bevel=0.14)                                          # rear bench back
    k.box((5.5, 1.9, 0.4), "seat", T(0, 2.75, 2.42), bevel=0.12)
    k.box((1.3, 0.1, 0.36), "trim", T(0, A1 + 0.25, ZT - 0.2), bevel=0.04, seg=1)                                      # mirror

    # ---------- nose ----------
    FY = -7.38
    k.box((4.3, 0.16, 0.95), "black", T(0, FY, 1.98), bevel=0.03, seg=1)                                               # grille field
    for i in range(5):
        k.box((4.2, 0.07, 0.06), "chrome", T(0, FY - 0.09, 1.62 + i * 0.18), bevel=0.012, seg=1)
    k.box((4.42, 0.1, 1.07), "chrome", T(0, FY + 0.04, 1.98), bevel=0.03, seg=1)                                       # grille frame
    for s in (-1, 1):
        k.box((0.92, 0.2, 0.74), "chrome", T(s * 2.66, FY, 2.06), bevel=0.05, seg=2)                                   # lamp bezel
        k.box((0.76, 0.12, 0.58), "lamp", T(s * 2.66, FY - 0.08, 2.06), bevel=0.03, seg=1)                             # headlamp
        k.box((0.92, 0.16, 0.26), "amber", T(s * 2.66, FY - 0.01, 1.5), bevel=0.04, seg=1)                             # indicator
    k.box((6.7, 0.5, 0.48), "chrome", T(0, FY - 0.12, 1.02), bevel=0.12)                                               # bumper
    k.box((6.76, 0.1, 0.14), "rubber", T(0, FY - 0.37, 1.02), bevel=0.03, seg=1)
    for s in (-1, 1): k.box((0.3, 0.3, 0.58), "rubber", T(s * 1.7, FY - 0.3, 1.04), bevel=0.06, seg=2)                 # over-riders
    k.box((1.5, 0.06, 0.5), "plate", T(0, FY - 0.4, 1.02), bevel=0.02, seg=1)
    k.box((0.07, 3.75, 0.04), "trim", T(0, -5.3, 2.78) @ R("X", 4.1), bevel=0, grain="Y")                              # bonnet centre crease
    k.box((0.3, 0.1, 0.22), "chrome", T(0, FY + 0.1, 2.76), bevel=0.03, seg=1)                                         # bonnet badge, blank

    # ---------- tail ----------
    RY = 7.42
    i0 = len(k.pieces)
    for s in (-1, 1): k.box((1.5, 0.14, 0.62), "taillight", T(s * 2.3, RY, 2.05), bevel=0.04, seg=1)
    tag("brake", i0)
    for s in (-1, 1):
        k.box((1.62, 0.1, 0.74), "chrome", T(s * 2.3, RY - 0.04, 2.05), bevel=0.04, seg=1)
        k.box((0.4, 0.15, 0.62), "amber", T(s * 1.36, RY, 2.05), bevel=0.03, seg=1)
    k.box((6.7, 0.5, 0.48), "chrome", T(0, RY + 0.1, 1.05), bevel=0.12)
    k.box((6.76, 0.1, 0.14), "rubber", T(0, RY + 0.35, 1.05), bevel=0.03, seg=1)
    k.box((1.5, 0.06, 0.5), "plate", T(0, RY + 0.06, 1.72), bevel=0.02, seg=1)
    k.box((0.36, 0.08, 0.14), "chrome", T(0, RY + 0.05, 2.45), bevel=0.02, seg=1)                                      # boot lock
    k.rod((2.2, 6.6, 0.62), (2.2, 7.75, 0.62), 0.13, "chrome", segs=12, bevel=0.02)                                    # exhaust

    # ---------- sides: seams, handles, trim line, mirrors, fuel cap ----------
    for s in (-1, 1):
        X = s * (HW + 0.005)
        for y in (A0 + 0.15, BY, C0 - 0.35):                                                                           # door seams
            k.box((0.03, 0.06, 1.95), "trim", T(X, y, 1.86), bevel=0)
        k.box((0.03, 7.6, 0.05), "trim", T(X, 0.7, 0.92), bevel=0, grain="Y")                                          # sill seam
        g = math.sqrt(max(1.42 ** 2 - (1.66 - WR) ** 2, 0)) + 0.14          # half the wheel opening at the strip's lower edge, plus a gap
        for y0, y1 in ((-6.8, WY_F - g), (WY_F + g, WY_R - g), (WY_R + g, 6.8)):                                         # trim line, broken at both wheel openings
            if y1 - y0 > 0.2: k.box((0.06, y1 - y0, 0.12), "chrome", T(s * (HW + 0.02), (y0 + y1) / 2, 1.72), bevel=0.02, seg=1, grain="Y")
        for y in (BY - 0.75, C0 - 1.1):
            k.box((0.08, 0.6, 0.14), "chrome", T(s * (HW + 0.03), y, 2.5), bevel=0.03, seg=1, grain="Y")               # handles
        k.box((0.5, 0.34, 0.36), "carteal", T(s * (HW + 0.3), A0 + 0.5, BELT + 0.28), bevel=0.08)                      # mirror
        k.box((0.3, 0.14, 0.1), "trim", T(s * (HW + 0.08), A0 + 0.5, BELT + 0.12), bevel=0.02, seg=1)
    k.cyl(0.2, 0.05, "trim", T(HW + 0.01, 5.6, 2.15) @ R("Y", 90), segs=16, bevel=0.01)                                # fuel cap
    k.rod((-2.6, 4.9, BELT), (-2.75, 5.1, BELT + 1.9), 0.025, "chrome", segs=8, bevel=0)                               # aerial

    # ---------- wheels: tyre, steel wheel, five slots and a centre cap; each its own part ----------
    for name, sx, wy in (("wheel_fl", -1, WY_F), ("wheel_fr", 1, WY_F), ("wheel_rl", -1, WY_R), ("wheel_rr", 1, WY_R)):
        i0 = len(k.pieces); C = Vector((sx * (HW - 0.42), wy, WR)); W = T(*C) @ R("Y", 90 * sx)
        k.lathe([(0.62, -0.42), (0.98, -0.42), (WR, -0.30), (WR, 0.30), (0.98, 0.42), (0.62, 0.42)], "rubber", W, segs=36, bevel=0.03)
        k.lathe([(0.0, 0.30), (0.66, 0.30), (0.70, 0.36), (0.64, 0.45), (0.0, 0.47)], "chrome", W, segs=30)            # outer face
        for i in range(5):
            k.box((0.2, 0.13, 0.05), "black", W @ R("Z", i * 72) @ T(0.46, 0, 0.455), bevel=0.02, seg=1)               # slots: the turn shows
        k.cyl(0.16, 0.1, "trim", W @ T(0, 0, 0.5), segs=16, bevel=0.02)
        tag(name, i0)
        k.pivots[name] = {"at": list(C), "axis": [1, 0, 0], "radius": WR}
