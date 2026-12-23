"""Do monsters walk home without going through anything? Same path maths as WayTo in verse/monster_lab_game.verse.
Run: .venv/Scripts/python.exe uefn/walk_path_check.py   (boxes measured in the level 2026-12-23, cm; about 10 s)"""
import numpy as np
SHOPS = [(2522, 3277, 956, 1543), (2585, 3214, -1459, -1041), (4992, 5207, -1346, -1153), (5798, 6401, 950, 1549),
         (5833, 6366, -1430, -1069), (8971, 9628, 1081, 1418), (9045, 9555, -1369, -1130)]
TANKS = [(12760, 13740, s * 1850 - 492, s * 1850 + 492) for s in (-1, 1)] + [(-645, 45, 1404, 2096)]      # and the star gate
TRUNKS = [(x - 130, x + 130, y - 130, y + 130) for x, y in ((2760, 2350), (3040, -2350), (5960, 2350), (6240, -2350), (9160, 2350), (9440, -2350))]
PLANTERS = [(x, x + 178, s * 2352 - 76, s * 2352 + 76) for s in (-1, 1) for x in (611, 1811, 3811, 5011, 7011, 8211, 10211, 11411)]
BOX = np.array(SHOPS + TANKS + TRUNKS + PLANTERS, float)
DOORX = (1300, 4500, 7700, 10900)
LABS = [(x, s) for s in (-1, 1) for x in DOORX]
LANE, BACK, FRONT, RAIL = 560, 1750, 2152, 420      # beside the belt, behind the shops, in front of a door, the belt with its rail
BODY = 150   # half the width of the widest monsters (Giant, ???)


def old(a, lab):
    x, s = lab
    if a[1] * s > 1600:
        return [a, (x, s * FRONT)]
    lx = min(max(a[0], 100), 13000)
    return [a, (lx, s * LANE), (x, s * LANE), (x, s * FRONT)]


def new(a, lab):
    x, s = lab
    at = -1 if a[1] < 0 else 1
    home = (x, s * FRONT)
    if abs(a[1]) < RAIL:                                             # bought off the belt: it leaps over the rail
        return [a, (min(max(a[0], 100), 13000), s * LANE), (x, s * LANE), home]
    ax = min(max(a[0], 250), 12500)                                  # out from beside the tanks or the star gate
    if abs(a[1]) > 1250 and at == s:
        return [a, (ax, a[1]), (ax, at * BACK), (x, at * BACK), home]
    if abs(a[1]) > 1250:                                             # behind the shops on the other side: round them by a crosswalk
        cross = min(DOORX, key=lambda d: abs(d - ax))
        return [a, (ax, a[1]), (ax, at * BACK), (cross, at * BACK), (cross, at * LANE), (cross, s * LANE), (x, s * LANE), home]
    return [a, (ax, a[1]), (ax, at * LANE), (ax, s * LANE), (x, s * LANE), home]


def hits(path):
    """True if the walk goes into something. Starting right against a thing is fine as long as it walks away from it."""
    p = np.concatenate([np.linspace(a, b, max(2, int(np.hypot(b[0] - a[0], b[1] - a[1]) / 25))) for a, b in zip(path, path[1:])])
    def inside(m): return (p[:, None, 0] > BOX[:, 0] - m) & (p[:, None, 0] < BOX[:, 1] + m) & (p[:, None, 1] > BOX[:, 2] - m) & (p[:, None, 1] < BOX[:, 3] + m)
    near = inside(BODY)
    left = np.logical_or.accumulate(~near, axis=0)                   # it has been clear of that thing before
    return bool(inside(0).any() or (near & left).any())


def wades(path):
    """True if it walks through the belt's rail anywhere but on a straight leap from lane to lane (or the first leap off the belt)."""
    return any((abs(a[1]) < RAIL or abs(b[1]) < RAIL or a[1] * b[1] < 0) and not (i == 0 and abs(a[1]) < RAIL) and not (a[0] == b[0] and abs(a[1]) == abs(b[1]) == LANE)
               for i, (a, b) in enumerate(zip(path, path[1:])))


def length(p): return sum(np.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(p, p[1:]))
def free(x, y): return not ((x > BOX[:, 0]) & (x < BOX[:, 1]) & (y > BOX[:, 2]) & (y < BOX[:, 3])).any()


STARTS = {
    "bought on the belt": [(x, 0) for x in range(-300, 12900, 100)],
    "star lane": [(x, 1750) for x in range(60, 420, 60)] + [(420, y) for y in range(450, 1751, 50)],
    "another lab's front": [(x, s * FRONT) for x, s in LABS],
    "dropped anywhere": [(x, y) for x in range(-300, 13100, 200) for y in range(-2250, 2251, 100) if abs(y) >= RAIL and free(x, y)],
}
if __name__ == "__main__":
    for name, starts in STARTS.items():
        for rule in (old, new):
            runs = [rule(a, l) for a in starts for l in LABS]
            bad = [r for r in runs if hits(r)]; wet = sum(map(wades, runs))
            print(f"{name:20s} {rule.__name__}: {len(bad)}/{len(runs)} through something, {wet} wade through the belt rail, {sum(map(length, runs)) / len(runs) / 250:.1f} s average", bad[0] if bad and rule is new else "")
            assert rule is old or not (bad or wet)
