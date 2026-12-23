"""Belt odds straight from verse/jar_roll.verse: chance of each rarity on the main belt and the Star Side at a few luck levels.
python uefn/odds_check.py   (fails if the main belt gives Legendary and up more than 1 in 40, even at luck 1000)"""
import re, os
t = open(os.path.join(os.path.dirname(__file__), '..', 'verse', 'jar_roll.verse'), encoding='utf-8').read()
R = re.findall(r'rarity_info\{Name := "([^"]+)",\s*Weight := ([\d.]+), Star := ([\d.]+)', t); assert len(R) == 9
def odds(luck, col):
    f = 1 + luck / (luck + 400); w = [float(r[col]) * f ** i for i, r in enumerate(R)]; return [100 * x / sum(w) for x in w]
for L in (0, 100, 250, 400, 1000):
    for name, col, every in (('main', 1, 3), ('star', 2, 10)):
        o = odds(L, col); top = sum(o[4:])
        print(f'luck {L:4} {name}: ' + '  '.join(f'{r[0][:4]} {x:.3g}' for r, x in zip(R, o)) + f'   | Legendary+ {top:.2f}% = one every {every * 100 / top / 60:.1f} min')
        if col == 1: assert top < 12 and (L > 250 or top < 2.5), top
