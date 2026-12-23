"""One More Second: THE BUTTON. Three interlocking steel rings round a black domed plunger, bare steel back,
a flat screen that folds out from behind. Rigged: ring1-3 spin, button travels 0.12, screen swings on its hinge.
Build: blender -b -P scripts/blender/props/run.py -- library/props --parts oms_button
Stands on its edge for the preview, face toward -Y. About 1.5 studs across (production-plan.md section 2)."""
import math
import bmesh
from mathutils import Vector, Matrix
from kit import T, R

S = 0.9                      # whole device: 1.7 as modelled -> 1.53 studs across
ZC = 0.22                    # ring plane above the plate
TILT = 8.0                   # each ring leans on its radial axis, so it passes over one neighbour and under the other
D, RI, RO, TH = 0.20, 0.52, 0.66, 0.10


def band(k, ri, ro, th, mat, M, segs=56, bevel=0.018):
    """Flat ring with a rectangular section (chunkier than a round tube)."""
    bm = bmesh.new(); prof = [(ri, -th / 2), (ro, -th / 2), (ro, th / 2), (ri, th / 2)]; cols = []
    for i in range(segs):
        a = 2 * math.pi * i / segs
        cols.append([bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for r, z in prof])
    for i in range(segs):
        a, b = cols[i], cols[(i + 1) % segs]
        for j in range(4):
            bm.faces.new((a[j], b[j], b[(j + 1) % 4], a[(j + 1) % 4]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return k.finish(k._obj("band", bm), mat, M, bevel, 2, "X")


def make(k):
    M = T(0, 0, 0.92) @ R("X", 90) @ Matrix.Scale(S, 4)      # local +Z (the face) -> world -Y
    k.pivots = {}; k.views = [(0.55, -1.0, 0.45), (-0.6, 1.0, 0.35), (0.0, -1.0, 0.05)]; k.preview_res = 520

    def tag(part, i0):
        for p in k.pieces[i0:]: p["part"] = part

    # --- body: knurled puck, well for the plunger, ring guides, bare back with three screws ---
    k.lathe([(0.74, -0.20), (0.82, -0.15), (0.84, -0.06), (0.84, 0.0), (0.78, 0.05), (0.0, 0.05)], "gunmetal", M, segs=60, groove=0.022)
    k.lathe([(0.0, -0.215), (0.70, -0.215), (0.74, -0.20)], "ringsteel", M, segs=60)                 # bare steel back
    k.lathe([(0.36, 0.05), (0.36, 0.10), (0.325, 0.10), (0.325, 0.05)], "trim", M, segs=40)          # dark well rim
    for a in (30, 150, 270):
        k.cyl(0.05, 0.02, "chrome", M @ R("Z", a) @ T(0.48, 0, -0.22), segs=12, bevel=0.006)        # back screws
    for a in (90, 210, 330):                                                                         # ring guides at the rim
        G = M @ R("Z", a)
        k.box((0.30, 0.20, 0.12), "trim", G @ T(D + (RI + RO) / 2, 0, 0.10), bevel=0.015, seg=2)

    # --- three rings, each its own part ---
    for n, (a, mat) in enumerate(((90, "ringsteel"), (210, "chrome"), (330, "ringsteel")), 1):
        i0 = len(k.pieces)
        L = R("Z", a) @ T(D, 0, ZC) @ R("X", TILT)                      # ring frame: centre off the middle, leaning
        band(k, RI, RO, TH, mat, M @ L)
        k.cyl(0.038, 0.035, "brass", M @ L @ R("Z", 40) @ T((RI + RO) / 2, 0, TH / 2 + 0.012), segs=12, bevel=0.006)   # one stud: the spin shows
        for b in (160, 280):
            k.box((0.05, 0.11, 0.02), "trim", M @ L @ R("Z", b) @ T((RI + RO) / 2, 0, TH / 2 + 0.006), bevel=0.006, seg=1)
        tag(f"ring{n}", i0)
        k.pivots[f"ring{n}"] = {"at": list(M @ L @ Vector((0, 0, 0))), "axis": list((M @ L).to_3x3() @ Vector((0, 0, 1)) / S)}

    # --- plunger: black dome on a short shaft, 0.12 of travel along the face normal ---
    i0 = len(k.pieces)
    k.lathe([(0.30, 0.0), (0.30, 0.24), (0.285, 0.30), (0.24, 0.35), (0.16, 0.385), (0.07, 0.402), (0.0, 0.405)], "black", M @ T(0, 0, 0.04), segs=40)
    k.lathe([(0.305, 0.0), (0.305, 0.03), (0.30, 0.03)], "chrome", M @ T(0, 0, 0.23), segs=40)        # thin steel lip, shows the travel
    tag("button", i0)
    k.pivots["button"] = {"at": list(M @ Vector((0, 0, 0.04))), "axis": list(M.to_3x3() @ Vector((0, 0, 1)) / S), "travel": round(0.12 * S, 3)}

    # --- screen: 0.95 x 0.7, hinged on the top edge, modelled folded out (standing above the puck) ---
    i0 = len(k.pieces)
    H = Vector((0, 0.84, -0.13))                                                                       # hinge line (local)
    w, h = 0.95 / S, 0.70 / S
    k.box((w, h, 0.07), "gunmetal", M @ T(0, H.y + 0.05 + h / 2, H.z), bevel=0.02, seg=2)
    k.box((w - 0.12, h - 0.12, 0.012), "screenglass", M @ T(0, H.y + 0.05 + h / 2, H.z + 0.037), bevel=0.0)
    for sx in (-1, 1):
        k.cyl(0.045, 0.22, "chrome", M @ T(sx * 0.3, H.y + 0.02, H.z) @ R("Y", 90), segs=14, bevel=0.008)   # hinge knuckles
    tag("screen", i0)
    k.pivots["screen"] = {"at": list(M @ H), "axis": list(M.to_3x3() @ Vector((1, 0, 0)) / S), "folded_deg": 180}
    k.cyl(0.03, 0.9, "chrome", M @ T(0, H.y + 0.02, H.z) @ R("Y", 90), segs=10, bevel=0.0)             # hinge pin (body)
    for sx in (-1, 1):
        k.box((0.12, 0.14, 0.10), "gunmetal", M @ T(sx * 0.5, H.y - 0.03, H.z), bevel=0.015, seg=2)    # hinge ears on the puck
