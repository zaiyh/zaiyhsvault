"""A clinker rowing boat (Memory Shop, Tern Bay): 11 long, 4.4 wide, bow at -Y, waterline at z 0.75, keel at 0.
Lapped planks as real steps, ribs, three thwarts, oars in the locks. Hull paint = `cream` (recoloured in Studio)."""
import math
from kit import T, R

L, B, H = 5.5, 2.2, 1.9


def sect(y):
    """half beam, keel height and gunwale height at y (-L bow .. +L stern)"""
    u = (y + L) / (2 * L)
    b = B * (1 - (1 - min(1, u / 0.55)) ** 2.1) * (1 - 0.32 * max(0, (u - 0.55) / 0.45) ** 1.7)
    return max(b, 0.05), 0.75 * (1 - min(1, u / 0.22)) ** 1.8, H + 0.75 * (1 - min(1, u / 0.5)) ** 2 + 0.22 * max(0, (u - 0.6) / 0.4) ** 2


def hull(y, a, off=0.0):
    """a -1 .. 1 round the section; 0 = keel"""
    b, k, g = sect(y); s = abs(a); x = (b + off) * math.sin(min(1, s * 1.02) * math.pi / 2) ** 0.72 if s else 0
    return (math.copysign(x, a), y, k - off + (g - k + off) * s ** 1.9)


def make(k):
    ys = [-L + 2 * L * i / 48 for i in range(49)]
    for sd in (-1, 1):                                       # six planks a side, each lapped over the one below
        for p in range(6):
            a0, a1 = p / 6, (p + 1) / 6 + 0.012
            f = lambda i, j, o0=0.0: hull(ys[i], sd * (a0 + (a1 - a0) * j / 3), 0.09 * (1 - j / 3) + o0)
            k.surface(range(49), range(4), f, "cream", down=(sd < 0)); k.surface(range(49), range(4), lambda i, j: hull(ys[i], sd * (a0 + (a1 - a0) * j / 3), -0.05), "wood", down=(sd > 0))
        pts = [hull(y, sd) for y in ys]                      # gunwale rail
        for p0, p1 in zip(pts[::3], pts[3::3]): k.rod(p0, p1, 0.10, "darkwood", bevel=0); k.ball(0.10, "darkwood", T(*p1), sub=1)
        for y in (-3.2, -2.0, -0.8, 0.4, 1.6, 2.8, 4.0):     # ribs
            q = [hull(y, sd * a, -0.08) for a in (0.12, 0.4, 0.65, 0.85, 0.99)]
            for p0, p1 in zip(q, q[1:]): k.rod(p0, p1, 0.06, "darkwood", bevel=0)
        x = sect(0.7)[0]; k.cyl(0.05, 0.4, "brass", T(sd * (x + 0.02), 0.7, sect(0.7)[2] + 0.2))
        k.rod((sd * 0.55, -3.4, 1.62), (sd * 0.95, 3.6, 1.62), 0.075, "wood", bevel=0); k.box((0.42, 1.7, 0.07), "wood", T(sd * 0.52, -4.0 + 0.3, 1.62), bevel=0.03)   # oars laid along the thwarts
    b, k0, g = sect(L); k.box((b * 1.72, 0.16, g - k0 - 0.25), "cream", T(0, L - 0.05, (g + k0) / 2 + 0.1), bevel=0.04)     # transom
    k.rod((0, -L - 0.05, 0.75), (0, -L - 0.12, H + 0.95), 0.11, "darkwood", bevel=0.02); k.box((0.16, 2 * L - 2.2, 0.22), "darkwood", T(0, 0.9, 0.0), bevel=0.04)
    for y in (-2.6, 0.2, 3.1): k.box((sect(y)[0] * 1.82, 0.85, 0.12), "wood", T(0, y, 1.42), bevel=0.03)                  # thwarts
    for x in (-0.6, -0.2, 0.2, 0.6): k.box((0.34, 7.4, 0.07), "wood", T(x, 0.6, 0.42), bevel=0.015)                      # bottom boards
    k.torus(0.42, 0.075, "twine", T(0, -3.9, 1.0)); k.torus(0.32, 0.075, "twine", T(0, -3.9, 1.12)); k.torus(0.16, 0.05, "brass", T(0, -L - 0.2, H + 0.4) @ R("Y", 90))
    k.views = [(1.0, -0.8, 0.7)]; k.preview_res = 520
