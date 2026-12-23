"""Do monsters walk home without going through a shop? Same path maths as StartWalk in verse/monster_lab_game.verse.
Run: .venv/Scripts/python.exe uefn/walk_path_check.py   (boxes measured in the level 2026-12-23, cm)"""
SHOPS = [(2522, 3277, 956, 1543), (2585, 3214, -1459, -1041), (4992, 5207, -1346, -1153), (5798, 6401, 950, 1549),
         (5833, 6366, -1430, -1069), (8971, 9628, 1081, 1418), (9045, 9555, -1369, -1130)]
LABS = [(x, s) for s in (-1, 1) for x in (1300, 4500, 7700, 10900)]
LANE, FRONT = 560, 2152
BODY = 150   # half the width of the widest monsters (Giant, ???)


def old(a, lab):
    return [a, (lab[0], lab[1] * FRONT)]


def new(a, lab):
    x, s = lab
    if a[1] * s > 1600:
        return [a, (x, s * FRONT)]
    lx = min(max(a[0], 100), 13000)
    return [a, (lx, s * LANE), (x, s * LANE), (x, s * FRONT)]


def hits(path):
    for (ax, ay), (bx, by) in zip(path, path[1:]):
        for i in range(201):
            x, y = ax + (bx - ax) * i / 200, ay + (by - ay) * i / 200
            if any(x0 - BODY < x < x1 + BODY and y0 - BODY < y < y1 + BODY for x0, x1, y0, y1 in SHOPS):
                return True
    return False


def length(p):
    return sum(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 for a, b in zip(p, p[1:]))


belt = [(x, 0) for x in range(-300, 12900, 100)]
star = [(x, 1750) for x in range(-300, 420, 60)] + [(420, y) for y in range(0, 1751, 50)]
fronts = [(x, s * FRONT) for x, s in LABS]
if __name__ == "__main__":
    for name, starts in (("belt", belt), ("star lane", star), ("another lab's front", fronts)):
        for rule in (old, new):
            runs = [rule(a, l) for a in starts for l in LABS]
            bad = sum(map(hits, runs))
            print(f"{name:20s} {rule.__name__}: {bad}/{len(runs)} walks go through a shop, {sum(map(length, runs)) / len(runs) / 250:.1f} s average")
            assert rule is old or bad == 0
