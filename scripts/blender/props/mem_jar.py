"""Memory jar (Memory Shop): thick glass, wood lid with a brass-ringed marble hole, paper label on the glass. 1.8 studs tall.
In Studio: jarglass = Glass, Transparency about 0.55; the name goes on a SurfaceGui on a thin
invisible part 0.62 x 0.42 standing just in front of the label (the label curves 0.05 studs at its edges).
The marbles are their own props (mem_marbles_few / _some / _full) so one jar mesh serves every jar on the wall."""
import math, random
import bmesh
from kit import T, R

RB, RN, HB = 0.66, 0.48, 1.18                   # body radius, neck radius, height where the shoulder starts
TOP = HB + 0.40                                 # top of the glass
MR = 0.15                                       # marble radius


def jar(k, M=None):
    M = M or T(0, 0, 0)
    prof = [(RB - 0.10, 0.0), (RB - 0.02, 0.04), (RB, 0.12), (RB, HB)]
    for i in range(1, 7):                        # shoulder: a quarter ellipse in to the neck
        a = math.pi / 2 * i / 6
        prof.append((RN + (RB - RN) * math.cos(a), HB + 0.26 * math.sin(a)))
    prof.append((RN, TOP))
    k.lathe(prof, "jarglass", M, segs=36)
    k.torus(RB - 0.03, 0.05, "jarglass", M @ T(0, 0, 0.06), segs=36)           # thick foot
    k.torus(RN + 0.02, 0.045, "jarglass", M @ T(0, 0, TOP), segs=32)           # rolled lip
    k.cyl(RN + 0.10, 0.07, "darkwood", M @ T(0, 0, TOP + 0.035), segs=32, bevel=0.015)          # lid: lower band
    k.cyl(RN + 0.06, 0.13, "wood", M @ T(0, 0, TOP + 0.135), segs=32, bevel=0.03, grain="X")    # lid: top board
    k.torus(0.215, 0.035, "brass", M @ T(0, 0, TOP + 0.205), segs=28)                           # brass ring round the hole
    k.cyl(0.19, 0.014, "black", M @ T(0, 0, TOP + 0.204), segs=24, bevel=0)                     # the hole (a marble is 0.30 across)
    label(k, M)


def label(k, M, half=0.30, z0=0.42, z1=0.84, n=10):
    """Paper label that follows the glass: a thin closed slab (seen from both sides), centred on -Y."""
    bm = bmesh.new(); A = math.asin(half / RB); cols = []
    for i in range(n + 1):
        a = -math.pi / 2 - A + 2 * A * i / n
        cols.append([bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for r in (RB + 0.016, RB - 0.012) for z in (z0, z1)])
    for c0, c1 in zip(cols, cols[1:]):           # each column: outer low, outer high, inner low, inner high
        bm.faces.new((c0[0], c1[0], c1[1], c0[1])); bm.faces.new((c0[3], c1[3], c1[2], c0[2]))
        bm.faces.new((c0[1], c1[1], c1[3], c0[3])); bm.faces.new((c0[2], c1[2], c1[0], c0[0]))
    bm.faces.new((cols[0][0], cols[0][1], cols[0][3], cols[0][2])); bm.faces.new((cols[-1][1], cols[-1][0], cols[-1][2], cols[-1][3]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    k.finish(k._obj("label", bm), "paper", M, bevel=0, smooth=False)


def slots():
    """Marble centres from the floor of the jar up: four layers, then a shoulder ring with room for one more."""
    out = []
    for L in range(4):
        z, rot = 0.27 + 0.25 * L, (math.pi / 7) * (L % 2)
        if L % 2 == 0: out.append((0.0, 0.0, z))
        out += [(0.36 * math.cos(rot + 2 * math.pi * i / 7), 0.36 * math.sin(rot + 2 * math.pi * i / 7), z) for i in range(7)]
    out += [(0.26 * math.cos(2 * math.pi * i / 5 + 0.3), 0.26 * math.sin(2 * math.pi * i / 5 + 0.3), 1.26) for i in range(4)]
    return out


def marbles(k, picks, mats, M=None, seed=3):
    M = M or T(0, 0, 0); rnd = random.Random(seed)
    for i, (x, y, z) in enumerate(picks):
        j = [rnd.uniform(-0.012, 0.012) for _ in range(3)]
        k.ball(MR, mats[i % len(mats)], M @ T(x + j[0], y + j[1], z + abs(j[2])), sub=3)


def make(k):
    jar(k)
