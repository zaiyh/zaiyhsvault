"""The red bike (Memory Shop, 2026-12-25): a child's bike, 4.6 studs long, 3.35 to the grips. Front faces -Y, ground at 0.
Moving parts for Studio: wheelF, wheelR, crank (turn about X), steer (fork, bars, bell; turns about the head tube).
The front wheel turns with `steer` too: in Studio parent wheelF's motion to it."""
import math
from kit import T, R

RW, YF, YR = 0.92, -1.36, 1.30                                      # wheel radius to the tyre's outside, axle positions


def tag(k, n0, part):
    for p in k.pieces[n0:]: p["part"] = part


def wheel(k, y, part):
    n0 = len(k.pieces); M = T(0, y, RW) @ R("Y", 90)
    k.torus(RW - 0.095, 0.095, "rubber", M, segs=48)
    k.torus(RW - 0.20, 0.045, "chrome", M, segs=48)
    k.cyl(0.10, 0.26, "chrome", M, segs=18, bevel=0.015)
    for s in (-1, 1): k.cyl(0.15, 0.03, "chrome", M @ T(0, 0, s * 0.09), segs=18, bevel=0.008)
    for i in range(18):                                              # crossed spokes, alternating sides of the hub
        a = 2 * math.pi * i / 18; b = a + (0.5 if i % 4 < 2 else -0.5); s = 0.09 if i % 2 else -0.09
        k.rod((s, y + 0.13 * math.cos(b), RW + 0.13 * math.sin(b)), (0, y + (RW - 0.21) * math.cos(a), RW + (RW - 0.21) * math.sin(a)), 0.0105, "chrome", bevel=0)
    k.box((0.02, 0.16, 0.055), "amber", T(0.03, y + 0.45, RW + 0.02), bevel=0.008)   # reflector: shows the turning
    tag(k, n0, part)


def tube(k, a, b, r=0.075, mat="paintred"): k.rod(a, b, r, mat, bevel=0); [k.ball(r, mat, T(*p), sub=2) for p in (a, b)]


def make(k):
    bb, seat, headT, headB = (0, 0.18, 0.80), (0, 0.62, 2.12), (0, -0.90, 2.28), (0, -1.00, 1.92)
    tube(k, bb, seat); tube(k, headT, (0, 0.55, 1.93)); tube(k, headB, bb, 0.085)
    for s in (-1, 1):                                                # stays round the back wheel
        tube(k, (s * 0.05, 0.28, 0.80), (s * 0.17, YR, RW), 0.042); tube(k, (s * 0.05, 0.57, 1.93), (s * 0.17, YR, RW), 0.036)
        k.cyl(0.075, 0.05, "chrome", T(s * 0.20, YR, RW) @ R("Y", 90), segs=6, bevel=0.01)
    k.rod(headB, headT, 0.115, "paintred", bevel=0.02)
    k.box((0.02, 0.16, 0.20), "cream", T(0, -1.075, 2.08) @ R("X", 15) @ R("Z", 90), bevel=0.01)   # head badge
    k.rod(seat, (0, 0.72, 2.42), 0.045, "chrome", bevel=0)           # seat post and saddle
    k.box((0.24, 0.62, 0.13), "leather", T(0, 0.52, 2.50), bevel=0.06); k.box((0.62, 0.42, 0.17), "leather", T(0, 0.86, 2.53), bevel=0.08)
    for s in (-1, 1): k.cyl(0.05, 0.16, "chrome", T(s * 0.17, 0.90, 2.38), segs=12, bevel=0.01)
    for y, a0, a1, r in ((YR, -8, 172, RW + 0.10),):                 # back mudguard
        for i in range(14):
            a = math.radians(a0 + (a1 - a0) * i / 14); b = math.radians(a0 + (a1 - a0) * (i + 1) / 14); m = (a + b) / 2
            k.box((0.27, r * (b - a) * 1.12, 0.03), "paintred", T(0, y + r * math.cos(m), RW + r * math.sin(m)) @ R("X", math.degrees(m) - 90), bevel=0.01)
    k.box((0.05, 1.12, 0.20), "cream", T(0.20, 0.74, 0.86) @ R("X", 6), bevel=0.05); k.cyl(0.27, 0.05, "cream", T(0.20, 0.18, 0.80) @ R("Y", 90), segs=28, bevel=0.015)   # chain guard
    k.rod((-0.14, 0.45, 0.72), (-0.42, 0.62, 0.05), 0.03, "chrome", bevel=0)   # side stand
    # steer: fork, front mudguard, stem, bars, grips, bell
    n0 = len(k.pieces)
    for s in (-1, 1): tube(k, (s * 0.15, -1.03, 1.86), (s * 0.15, YF, RW), 0.045, "paintred"); k.cyl(0.075, 0.05, "chrome", T(s * 0.19, YF, RW) @ R("Y", 90), segs=6, bevel=0.01)
    k.box((0.38, 0.14, 0.12), "paintred", T(0, -1.03, 1.88) @ R("X", 15), bevel=0.04)
    for i in range(9):
        a = math.radians(48 + 118 * i / 9); b = math.radians(48 + 118 * (i + 1) / 9); m = (a + b) / 2; r = RW + 0.09
        k.box((0.25, r * (b - a) * 1.12, 0.03), "paintred", T(0, YF + r * math.cos(m), RW + r * math.sin(m)) @ R("X", math.degrees(m) - 90), bevel=0.01)
    k.rod(headT, (0, -0.84, 2.62), 0.05, "chrome", bevel=0); k.cyl(0.085, 0.10, "chrome", T(0, -0.84, 2.62) @ R("Y", 90), segs=16, bevel=0.02)
    for s in (-1, 1):
        pts = [(0, -0.84, 2.62), (s * 0.30, -0.86, 2.70), (s * 0.55, -0.74, 3.02), (s * 0.78, -0.42, 3.08)]
        for a, b in zip(pts, pts[1:]): tube(k, a, b, 0.042, "chrome")
        k.rod((s * 0.70, -0.53, 3.06), (s * 0.87, -0.22, 3.10), 0.068, "rubber", bevel=0.02)
        k.rod((s * 0.60, -0.76, 2.98), (s * 0.84, -0.46, 2.94), 0.018, "chrome", bevel=0)     # brake lever
    k.lathe([(0.15, 0), (0.155, 0.03), (0.13, 0.10), (0.07, 0.145), (0.02, 0.155)], "brass", T(0.36, -0.84, 2.80), segs=24)
    k.cyl(0.16, 0.14, "chrome", T(0, -1.10, 2.48) @ R("X", 90), segs=24, bevel=0.03); k.cyl(0.13, 0.02, "cream", T(0, -1.18, 2.48) @ R("X", 90), segs=24, bevel=0.005)   # lamp
    tag(k, n0, "steer")
    n0 = len(k.pieces)                                               # crank and pedals
    k.cyl(0.21, 0.03, "chrome", T(0.155, *bb[1:]) @ R("Y", 90), segs=28, bevel=0.008); k.cyl(0.06, 0.52, "chrome", T(*bb) @ R("Y", 90), segs=14, bevel=0.01)
    for s in (-1, 1):
        k.rod((s * 0.27, bb[1], bb[2]), (s * 0.29, bb[1], bb[2] - s * 0.40), 0.035, "chrome", bevel=0)
        k.box((0.28, 0.24, 0.075), "rubber", T(s * 0.45, bb[1], bb[2] - s * 0.40), bevel=0.02)
    tag(k, n0, "crank")
    wheel(k, YF, "wheelF"); wheel(k, YR, "wheelR")
    X = (1, 0, 0)
    k.pivots = {"wheelF": {"at": (0, YF, RW), "axis": X}, "wheelR": {"at": (0, YR, RW), "axis": X}, "crank": {"at": bb, "axis": X},
                "steer": {"at": headB, "axis": (0, 0.27, 0.96)}}
    k.views = [(1.0, -0.55, 0.28), (0.45, -1.0, 0.45)]; k.preview_res = 520
