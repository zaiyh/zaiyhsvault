"""Checks CodeList in monster_lab_game.verse: 4 digits, none starting with 0, no doubles, every kind handled, and nothing big enough to
skip the early game. python codes_check.py"""
import re, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'verse', 'monster_lab_game.verse'), encoding='utf-8').read()
part = src[src.index('CodeList:[]code_info'):src.index('item_shop_handler := class')]
rows = [(int(n), int(k), int(a or 1)) for n, k, a in re.findall(r'Num := (\d+), Kind := (\d+)(?:, N := (\d+))?', part)]
assert rows and part.count('code_info{') == len(rows)
assert all(1000 <= n <= 9999 for n, _, _ in rows) and len({n for n, _, _ in rows}) == len(rows)
luck = int(re.search(r'RebirthLuck:int = (\d+)', src).group(1))   # the first rebirth: all luck codes together must stay under it
assert all(k in (0, 1, 2, 3) for _, k, _ in rows) and all(a <= {0: 25000, 1: luck, 2: 1, 3: 1}[k] for _, k, a in rows)
assert sum(a for _, k, a in rows if k == 1) < luck
print('ok', rows)
