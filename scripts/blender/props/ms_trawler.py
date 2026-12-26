"""An inshore trawler (Memory Shop, Tern Bay): 26 long, 9 wide, bow at -Y, waterline at z 2.0. Hull `cream`, recoloured
teal in Studio; white wheelhouse, mast and boom, net drum, rails, fenders, life rings."""
import math
from kit import T, R

L, B, H = 13.0, 4.4, 5.2


def sect(y):
    u = (y + L) / (2 * L)
    b = B * (1 - (1 - min(1, u / 0.42)) ** 2.3) * (1 - 0.18 * max(0, (u - 0.6) / 0.4) ** 2)
    return max(b, 0.08), 1.6 * (1 - min(1, u / 0.2)) ** 1.6 + 0.9 * max(0, (u - 0.75) / 0.25) ** 2, H + 2.4 * (1 - min(1, u / 0.5)) ** 1.7 + 0.35 * max(0, (u - 0.7) / 0.3)


def hull(y, a):
    b, k, g = sect(y); s = abs(a); x = b * math.sin(min(1, s) * math.pi / 2) ** 0.6 if s else 0
    return (math.copysign(x, a), y - (1.0 * s ** 2 if y < -L + 0.01 else 0), k + (g - k) * s ** 1.7)


def make(k):
    ys = [-L + 2 * L * i / 56 for i in range(57)]
    for sd in (-1, 1):
        k.surface(range(57), range(13), lambda i, j: hull(ys[i], sd * j / 12), "cream", down=(sd < 0))
        k.surface(range(57), range(5), lambda i, j: tuple(c * (0.955 if n == 0 else 1) for n, c in enumerate(hull(ys[i], sd * (0.72 + 0.28 * j / 4)))), "flour", down=(sd > 0))
        for lvl, r, mat in ((1.0, 0.17, "darkwood"), (0.86, 0.12, "flour")):
            pts = [hull(y, sd * lvl) for y in ys]
            for p0, p1 in zip(pts[::3], pts[3::3]): k.rod(p0, p1, r, mat, bevel=0); k.ball(r, mat, T(*p1), sub=1)
        for y in (-3.5, 1, 5.5, 9.5):                        # tyre fenders on ropes
            x, _, z = hull(y, sd * 0.88); k.torus(0.62, 0.22, "rubber", T(x + sd * 0.2, y, z - 1.0) @ R("Y", 90), segs=20); k.rod((x + sd * 0.1, y, z + 0.8), (x + sd * 0.2, y, z - 0.4), 0.05, "twine", bevel=0)
        for y0, y1 in ((-12.2, -9.6), (-9.6, -7), (-7, -4.6)):
            a, b_ = hull(y0, sd), hull(y1, sd); up = lambda p, h: (p[0] * 0.96, p[1], p[2] + h)
            for h in (0.8, 1.5): k.rod(up(a, h), up(b_, h), 0.05, "chrome", bevel=0)
            k.rod(up(b_, 0), up(b_, 1.5), 0.06, "chrome", bevel=0)
    b, k0, g = sect(L); k.box((b * 1.86, 0.3, g - k0 - 0.7), "cream", T(0, L - 0.1, (g + k0) / 2 + 0.35), bevel=0.08)
    k.box((7.4, 20.5, 0.2), "wood", T(0, 2.4, 4.1), bevel=0.02); k.box((3.4, 4.4, 0.2), "wood", T(0, -7.0, 5.3), bevel=0.02)
    for x in range(-4, 5): k.box((0.05, 20.3, 0.04), "darkwood", T(x * 0.8, 2.4, 4.21), bevel=0)
    # wheelhouse
    k.box((5.2, 5.6, 4.6), "flour", T(0, -2.0, 6.4), bevel=0.14); k.box((5.9, 6.5, 0.3), "darkwood", T(0, -2.1, 8.85), bevel=0.1); k.box((5.3, 5.7, 0.35), "wood", T(0, -2.0, 6.45), bevel=0.04)
    for x in (-1.7, 0, 1.7): k.box((1.35, 0.12, 1.35), "rubber", T(x, -4.82, 7.55), bevel=0.05)
    for sd in (-1, 1):
        for y in (-3.4, -1.7): k.box((0.12, 1.3, 1.35), "rubber", T(sd * 2.62, y, 7.55), bevel=0.05)
        k.torus(0.62, 0.17, "amber", T(sd * 2.7, 0.0, 6.0) @ R("Y", 90), segs=24)
    k.box((1.6, 0.12, 3.6), "wood", T(0.9, 0.84, 6.0), bevel=0.04)
    k.cyl(0.42, 2.2, "darkwood", T(-1.6, -0.2, 9.9)); k.cyl(0.5, 0.35, "flour", T(-1.6, -0.2, 10.4))
    k.rod((0, 1.6, 4.2), (0, 1.6, 15.5), 0.19, "wood", bevel=0.03); k.rod((0, 1.6, 9.2), (0, 10.6, 11.8), 0.13, "wood", bevel=0.02); k.rod((-1.5, 1.6, 13.0), (1.5, 1.6, 13.0), 0.08, "wood", bevel=0)
    for a, c in (((0, 1.6, 15.3), (0, -12.8, 8.0)), ((0, 1.6, 15.3), (3.4, 12.4, 5.6)), ((0, 1.6, 15.3), (-3.4, 12.4, 5.6)), ((0, 1.6, 15.0), (0, 10.4, 11.7)), ((0, 10.4, 11.7), (0, 10.4, 6.2))): k.rod(a, c, 0.04, "twine", bevel=0)
    k.box((0.5, 0.4, 0.4), "brass", T(0, 1.6, 15.7), bevel=0.08)
    k.cyl(1.15, 4.6, "twine", T(0, 9.6, 5.6) @ R("Y", 90), segs=28); [k.cyl(1.5, 0.16, "darkwood", T(s * 2.4, 9.6, 5.6) @ R("Y", 90), segs=28) for s in (-1, 1)]   # net drum
    for i in range(9): k.torus(1.17, 0.07, "leather", T(-2.0 + i * 0.5, 9.6, 5.6) @ R("Y", 90), segs=24)
    for x, y in ((-2.4, 5.2), (-1.0, 5.0), (-1.7, 6.6)): k.box((1.3, 1.7, 0.8), "amber" if x < -2 else "flour", T(x, y, 4.62), bevel=0.06)
    k.torus(0.7, 0.12, "twine", T(1.9, 5.4, 4.35)); k.torus(0.5, 0.12, "twine", T(1.9, 5.4, 4.5)); k.cyl(0.25, 0.9, "darkwood", T(0, -10.6, 5.9)); k.rod((-0.6, -10.6, 6.1), (0.6, -10.6, 6.1), 0.12, "darkwood")
    k.views = [(1.0, -0.8, 0.55)]; k.preview_res = 560
