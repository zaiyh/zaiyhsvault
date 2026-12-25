"""Luggage tag on a string loop (Memory Shop's notes): 0.56 wide, 0.95 tall, front faces -Y.
In Studio the writing is a SurfaceGui on the front face; note forty-one is the same mesh at twice the size."""
import bmesh
from kit import T, R

W, H, C, TH = 0.28, 0.95, 0.72, 0.035           # half width, height, where the corners are clipped, thickness
HOLE = 0.83


def tag(k, M=None):
    M = M or T(0, 0, 0)
    bm = bmesh.new()
    f = bm.faces.new([bm.verts.new((x, -TH / 2, z)) for x, z in ((-W, 0), (W, 0), (W, C), (0.13, H), (-0.13, H), (-W, C))])
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, TH, 0), verts=[v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    k.finish(k._obj("tag", bm), "paper", M, bevel=0.006, seg=1, smooth=False)
    k.torus(0.075, 0.022, "leather", M @ T(0, -TH / 2 - 0.004, HOLE) @ R("X", 90), segs=20)     # brown ring round the hole
    k.cyl(0.05, TH + 0.014, "black", M @ T(0, 0, HOLE) @ R("X", 90), segs=16, bevel=0)          # the hole
    k.torus(0.14, 0.014, "twine", M @ T(0, 0, HOLE + 0.14) @ R("Y", 90), segs=28)               # string loop through it


def make(k):
    tag(k)
