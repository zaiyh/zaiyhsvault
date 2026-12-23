"""Belt odds straight from verse/jar_roll.verse: chance of each rarity on the main belt and the Star Side at a few luck levels.
python uefn/odds_check.py   (fails if the main belt gives Legendary and up more than 1 in 40, even at luck 1000)"""
import re, os, random
t = open(os.path.join(os.path.dirname(__file__), '..', 'verse', 'jar_roll.verse'), encoding='utf-8').read()
R = re.findall(r'rarity_info\{Name := "([^"]+)",\s*Weight := ([\d.]+), Star := ([\d.]+)', t); assert len(R) == 9
def odds(luck, col):
    f = 1 + luck / (luck + 400); w = [float(r[col]) * f ** i for i, r in enumerate(R)]; return [100 * x / sum(w) for x in w]
for L in (0, 100, 250, 400, 1000):
    for name, col, every in (('main', 1, 3), ('star', 2, 10)):
        o = odds(L, col); top = sum(o[4:])
        print(f'luck {L:4} {name}: ' + '  '.join(f'{r[0][:4]} {x:.3g}' for r, x in zip(R, o)) + f'   | Legendary+ {top:.2f}% = one every {every * 100 / top / 60:.1f} min')
        if col == 1: assert top < 12 and (L > 250 or top < 2.5), top

# Mystery Jar: fixed odds (no luck). A jar should usually pay a bit less than spending the same money on normal monsters, and sometimes far more.
num = lambda k: float(re.search(k + r':float = ([\d.]+)', t)[1]); UP, PRICE = num('JarUp'), num('JarPrice'); W = [float(x) for x in re.search(r'JarTiers:\[\]float = array\{([^}]+)', t)[1].split(',')]; assert len(W) == 9 and abs(sum(W) - 100) < 1e-6
C, I = zip(*[(float(a), float(b)) for a, b in re.findall(r'Cost := ([\d.]+),\s*Income := ([\d.]+)', t)]); assert len(C) == 9
M = [(float(a), float(b)) for a, b in re.findall(r'mutation_info\{Name := "[^"]*",\s*Weight := ([\d.]+),\s*Mult := ([\d.]+)', t)]; mut = sum(a * b for a, b in M) / sum(a for a, _ in M); random.seed(1)
def opened(r):
    while r < 8 and random.random() < UP: r += 1
    return r
for r in range(2, 8):
    n = [0] * 9
    for _ in range(200000): n[opened(r)] += 1
    p = [x / 200000 for x in n]; usual = I[r] * mut / (C[r] * PRICE) / (I[r] / C[r]); mean = sum(a * b for a, b in zip(p, I)) * mut / (C[r] * PRICE) / (I[r] / C[r])
    print(f'{R[r][0]:13} jar {W[r]:4.0f}% of jars, ${C[r] * PRICE:,.0f}: same rarity {100 * p[r]:.1f}%, one up {100 * p[r + 1]:.1f}%, more {100 * sum(p[r + 2:]):.2f}% | money back vs normal monsters: usually x{usual:.2f}, on average x{mean:.2f}'); assert abs(p[r] - (1 - UP)) < .01 and .4 < usual < 1 < mean < 8, (usual, mean)
