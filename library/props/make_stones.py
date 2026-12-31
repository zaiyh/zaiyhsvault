"""Three faceted ballast stones, about 1 stud across, one flat colour a face: library/props/stone_a|b|c/<name>.json, ready for library/mesh/push.py.   make_stones.py"""
import base64, json, math, random, struct; from pathlib import Path
D = Path(__file__).resolve().parent
def ico():
    g = (1 + 5 ** .5) / 2; V = [(-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1)]
    F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    V, C, O = [tuple(c / math.hypot(*v) for c in v) for v in V], {}, []
    def mid(a, b):
        k = (min(a, b), max(a, b))
        if k not in C: m = [(x + y) / 2 for x, y in zip(V[a], V[b])]; C[k] = len(V); V.append(tuple(c / math.hypot(*m) for c in m))
        return C[k]
    for a, b, c in F: x, y, z = mid(a, b), mid(b, c), mid(c, a); O += [(a, x, z), (b, y, x), (c, z, y), (x, y, z)]
    return V, O
for n, seed, sq in ("stone_a", 3, (1, .7, .85)), ("stone_b", 8, (1, .62, .6)), ("stone_c", 14, (.85, .8, 1)):
    r = random.Random(seed); V, F = ico(); cut = [([c / math.hypot(*q) for c in q], r.uniform(.6, .86)) for q in ([r.gauss(0, 1) for _ in range(3)] for _ in range(11))]   # a ball with eleven flat cuts: broken rock
    P = []
    for v in V:
        k = min([1.0] + [d / p for q, d in cut if (p := sum(a * b for a, b in zip(q, v))) > .05]); P.append([.5 * k * a * s for a, s in zip(v, sq)])
    lo, hi = [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]; k = max(b - a for a, b in zip(lo, hi)) / 65535; vb, fb = b"", b""
    for i, f in enumerate(F):
        a, b, c = (P[j] for j in f); u, w = [y - x for x, y in zip(a, b)], [y - x for x, y in zip(a, c)]; m = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]; l = math.hypot(*m) or 1; g = 150 + r.randint(-12, 12)
        for p in (a, b, c): vb += struct.pack("<3H3b3B", *(min(65535, round((x - y) / k)) for x, y in zip(p, lo)), *(round(127 * x / l) for x in m), g, g, min(255, g + 6))
        fb += struct.pack("<3H", 3 * i, 3 * i + 1, 3 * i + 2)
    (D / n).mkdir(exist_ok=True); (D / n / f"{n}.json").write_text(json.dumps({n: [dict(mat="stone", vn=3 * len(F), fn=len(F), k=k, lo=lo, mid=[(a + b) / 2 for a, b in zip(lo, hi)], b64=base64.b64encode(vb + fb).decode())]})); print(n, len(F), "tris")
