"""The boy's hand with fingers (Raffle, 2026-12-26), for s2, s3, s8 and s9: R6 hands are blocks and cannot look shut.
Child size (the boy is 0.75 of a grown-up): sleeve 0.75 wide like his arm. Wrist at the origin, fingers point -Y, palm up (+Z).
Moving parts: near (finger halves by the palm), far (finger tips), thumb, thumbtip. Hinge them in Studio with k.pivots.
RAFFLE_POSE=open|hold|fist builds a posed copy for previews; the library copy is always `open`."""
import math, os
from kit import T, R, MAT_DEFS, ROBLOX, _flat
MAT_DEFS["skin"] = _flat((0.8, 0.6, 0.45), (0.85, 0.65, 0.5), 4); ROBLOX["skin"] = ("SmoothPlastic", (246, 205, 170))
MAT_DEFS["anorak"] = _flat((0.03, 0.1, 0.06), (0.04, 0.13, 0.07), 6); ROBLOX["anorak"] = ("Fabric", (34, 74, 52))
MAT_DEFS["anorakdark"] = MAT_DEFS["anorak"]; ROBLOX["anorakdark"] = ("Fabric", (22, 52, 38))
MAT_DEFS["ticket"] = _flat((0.8, 0.3, 0.05), (0.85, 0.35, 0.05), 4); ROBLOX["ticket"] = ("SmoothPlastic", (244, 128, 36))
#            near  far  thumb swing over the palm, thumb tip bend
POSES = {"open": (8, 10, 20, 5), "hold": (3, 4, 142, 4), "fist": (88, 100, 66, 22)}
KN, MIDJ, TB, TL = (0, -0.52, 0.02), 0.27, (0.29, -0.13, 0.05), 0.25    # knuckles, near-half length, thumb base, thumb half length


def make(k):
    pose = os.environ.get("RAFFLE_POSE", "open"); a, b, c, d = POSES[pose]
    def add(part, n0):
        for p in k.pieces[n0:]: p["part"] = part
    k.box((0.75, 0.62, 0.75), "anorak", T(0, 0.42, 0), bevel=0.05)
    k.box((0.81, 0.15, 0.81), "anorakdark", T(0, 0.14, 0), bevel=0.05)                       # cuff
    k.box((0.44, 0.2, 0.24), "skin", T(0, 0.0, 0), bevel=0.05)
    k.box((0.64, 0.50, 0.25), "skin", T(0, -0.28, 0), bevel=0.07, seg=4)
    k.ball(0.17, "skin", T(0.2, -0.17, 0.08), sub=3, squash=(0.8, 1.1, 0.55))                # ball of the thumb
    lens = (0.92, 1.05, 1.0, 0.82)                                                            # index .. little
    for i in range(4):
        x, L = 0.237 - i * 0.158, lens[i]
        M = T(x, KN[1], KN[2]) @ R("X", -a); n = len(k.pieces)
        k.box((0.148, MIDJ * L + 0.06, 0.19), "skin", M @ T(0, -MIDJ * L / 2, 0), bevel=0.055, seg=4); add("near", n)
        N = M @ T(0, -MIDJ * L, 0) @ R("X", -b); n = len(k.pieces)
        k.box((0.142, 0.23 * L + 0.05, 0.175), "skin", N @ T(0, -0.115 * L, 0), bevel=0.06, seg=4); add("far", n)
    M = T(*TB) @ R("Y", -c) @ R("Z", 48); n = len(k.pieces)
    k.box((0.18, TL + 0.08, 0.18), "skin", M @ T(0, -TL / 2, 0), bevel=0.06, seg=4); add("thumb", n)
    N = M @ T(0, -TL, 0) @ R("Z", -d); n = len(k.pieces)
    k.box((0.165, 0.24, 0.165), "skin", N @ T(0, -0.10, 0), bevel=0.065, seg=4); add("thumbtip", n)
    if pose == "hold": k.box((0.62, 0.95, 0.025), "ticket", T(-0.02, -0.80, 0.142) @ R("X", -2), bevel=0.006)   # preview only
    k.pivots = {"near": {"at": KN, "axis": (-1, 0, 0)}, "far": {"at": (0, KN[1] - MIDJ, KN[2]), "axis": (-1, 0, 0)},
                "thumb": {"at": TB, "axis": (0, -1, 0)}, "poses_near_far_thumb_thumbtip": {p: list(v) for p, v in POSES.items()}}
    k.views = [(0.55, -0.9, 0.95), (-0.9, -0.7, 0.5)]
