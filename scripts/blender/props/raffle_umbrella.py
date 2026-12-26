"""Raffle: a town umbrella (s1 to s13). Origin = the grip; eight panels with ribs, a hooked handle."""
import math
from kit import T, R
import raffle_mats  # noqa: F401 (adds the colours)
def make(k):
    top, rad = 4.1, 2.5; pt = lambda i, f: (rad * f * math.cos(math.pi * i / 4), rad * f * math.sin(math.pi * i / 4), top - 1.15 * f ** 2)
    for i in range(8):
        def fn(u, v, i=i):
            a, b = pt(i, max(v, 0.02)), pt(i + 1, max(v, 0.02)); s = 0.16 * v * math.sin(math.pi * u); q = [a[j] + (b[j] - a[j]) * u for j in range(3)]; return (q[0], q[1], q[2] + s)
        us, vs = [j / 5 for j in range(6)], [j / 6 for j in range(7)]; mat = "canopy" if i % 2 else "canopydark"
        k.surface(us, vs, fn, mat); k.surface(us, vs, lambda u, v, f=fn: (lambda q: (q[0], q[1], q[2] - 0.03))(f(u, v)), mat, down=True)
        P = [pt(i, f / 5) for f in range(6)]
        for a, b in zip(P, P[1:]): k.rod((a[0], a[1], a[2] - 0.05), (b[0], b[1], b[2] - 0.05), 0.03, "tin", segs=8)
        k.ball(0.06, "tin", T(*P[-1]), sub=1)
    k.rod((0, 0, -0.5), (0, 0, top + 0.35), 0.06, "tin", segs=12); k.cyl(0.05, 0.3, "rubberblack", T(0, 0, top + 0.3), r2=0.02); k.cyl(0.11, 0.8, "rfwooddark", T(0, 0, -0.3))
    P = [(0.22 - 0.22 * math.cos(math.radians(a)), 0, -0.7 - 0.24 * math.sin(math.radians(a))) for a in range(0, 181, 30)]
    for a, b in zip(P, P[1:]): k.rod(a, b, 0.1, "rfwooddark", segs=12)
