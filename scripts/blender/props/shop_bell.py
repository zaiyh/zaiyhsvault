"""Shop door bell (Memory Shop, the last shot): a brass bell hung from a curled iron spring on a wood wall plate.
About 0.85 studs across the mouth, 1.65 tall with its bracket. The wall is behind it (+Y); the bell hangs 0.9 out.
In Studio it is one mesh per material: to make it "jump", shake the whole prop about the plate (0, 0, 1.15)."""
import math
from kit import T, R

OUT, TOPZ = 0.9, 1.15                           # how far the spring reaches from the wall; height of its ends


def bell(k, o):
    M = T(*o)
    prof = [(0.355, 0.03), (0.40, 0.0), (0.425, 0.03), (0.405, 0.08), (0.335, 0.19), (0.275, 0.33), (0.245, 0.46),
            (0.205, 0.56), (0.13, 0.63), (0.05, 0.66)]
    k.lathe(prof, "brass", M, segs=32)
    k.torus(0.30, 0.012, "brass", M @ T(0, 0, 0.27), segs=32)                  # a turned line round the waist
    k.cyl(0.345, 0.012, "black", M @ T(0, 0, 0.024), segs=28, bevel=0)         # the dark inside of the mouth
    k.rod((o[0], o[1], o[2] + 0.03), (o[0], o[1], o[2] - 0.03), 0.018, "darkmetal", bevel=0)   # clapper
    k.ball(0.07, "darkmetal", M @ T(0, 0, -0.05), sub=2)
    k.torus(0.06, 0.02, "brass", M @ T(0, 0, 0.70) @ R("Y", 90), segs=20)      # crown loop


def make(k):
    k.box((0.5, 0.08, 0.9), "darkwood", T(0, 0.04, 0.9), bevel=0.02)           # wall plate
    for z in (0.58, 1.22): k.ball(0.035, "darkmetal", T(0, -0.005, z), sub=1)  # its two screws
    n, r = 12, OUT / 2                                                         # the spring: half a turn out from the wall
    pts = [(0, -r + r * math.cos(math.pi * i / n), TOPZ + r * math.sin(math.pi * i / n)) for i in range(n + 1)]
    for a, b in zip(pts, pts[1:]): k.rod(a, b, 0.028, "darkmetal", bevel=0)
    for p in pts[1:-1]: k.ball(0.028, "darkmetal", T(*p), sub=1)               # round the joints of the curve
    k.torus(0.05, 0.02, "darkmetal", T(0, -OUT, TOPZ - 0.04) @ R("Y", 90), segs=16)   # the eye the bell hangs from
    bell(k, (0, -OUT, TOPZ - 0.80))
