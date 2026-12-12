"""High-tech street furniture for the Sky Drill city (matches citykit.py: white, steel, glass, cool neon).
city_lamp (slim post with a lit head bar, about 13 tall), city_bench (white slab on steel legs, 6 wide),
city_planter (white box with a tidy tree). Studs, Z up, base at z=0, front = -Y."""
from kit import T, R


def lamp(k):
    k.cyl(0.55, 0.5, "steel", T(0, 0, 0.25), segs=12, bevel=0.0)
    k.cyl(0.18, 12.4, "white", T(0, 0, 6.4), segs=10, bevel=0.0)
    k.box((0.3, 2.6, 0.32), "white", T(0, -1.1, 12.5), bevel=0.06, seg=1)      # arm
    k.box((0.36, 2.2, 0.1), "lightline", T(0, -1.3, 12.3), bevel=0.0)          # light bar
    k.box((0.1, 0.06, 2.0), "lightline", T(0, -0.2, 4.0), bevel=0.0)           # post strip


def bench(k):
    k.box((6.0, 1.4, 0.3), "white", T(0, 0, 1.45), bevel=0.08, seg=1)
    k.box((6.0, 0.25, 1.1), "white", T(0, 0.6, 2.2) @ R("X", -10), bevel=0.06, seg=1)
    for sx in (-2.4, 2.4):
        k.box((0.3, 1.3, 1.3), "steel", T(sx, 0, 0.65), bevel=0.03)
    k.box((5.6, 0.05, 0.06), "lightline", T(0, -0.7, 1.25), bevel=0.0)


def planter(k):
    k.box((4.0, 4.0, 1.4), "white", T(0, 0, 0.7), bevel=0.1, seg=1)
    k.box((3.6, 3.6, 0.2), "dirt", T(0, 0, 1.35), bevel=0.0)
    k.cyl(0.25, 4.0, "bark", T(0, 0, 3.2), segs=8, bevel=0.0)
    k.ball(1.9, "leaf", T(0, 0, 5.8), sub=2, squash=(1, 1, 0.9))
