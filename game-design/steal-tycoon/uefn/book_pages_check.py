"""Self-check of the Monster Book's page maths (TabLook / LookSpecies / LookCode in monster_lab_game.verse) on the real tables of jar_roll.verse.
python uefn/book_pages_check.py"""
import os, re
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'verse', 'jar_roll.verse'), encoding='utf-8').read()
table = lambda name: re.search(name + r':\[\]\w+ = array:\n(.*?)\n\n', t.replace('\r', ''), re.S).group(1).count('_info{')
MUT, TR, TI = table('Mutations'), table('Traits'), table('Titles')
names = len(re.findall(r'"([^"]+)"', re.search(r'MonsterNames:\[\]string = array\{(.*?)\}', t, re.S).group(1)))
pools = [[int(x) for x in p.split(',')] for p in re.findall(r'Pool := array\{([\d, ]+)\}', t)]
frm = int(re.search(r'TitleFrom:int = (\d+)', t).group(1))
TL = MUT + TR - 1; LOOKS = TL + TI - 1; LISTS = -(-TL // 6) + 1
tab = lambda l, s: TL + s if l == LISTS - 1 else l * 6 + s if l * 6 + s < TL else -1
only = [int(x) for x in re.search(r'EventOnly:\[\]int = array\{([\d, ]+)\}', t).group(1).split(',')]   # limited monsters: on every page, needed by none
guest = int(re.search(r'GuestRarity:int = (\d+)', t).group(1))
species = lambda k: [s for r, p in enumerate(pools) if r >= (0 if k < TL else frm) for s in p + (only if r == guest else [])]
code = lambda s, k: s * 100 + k if k < MUT else 1000000 + s * 100 + k - MUT + 1 if k < TL else 2000000 + s * 100 + k - TL + 1
tabs = [tab(l, s) for l in range(LISTS) for s in range(6) if 0 <= tab(l, s) < LOOKS]
codes = [code(s, k) for k in range(LOOKS) for s in species(k)]
assert tabs == list(range(LOOKS)), tabs                       # every page has exactly one tab, in order
assert len(codes) == len(set(codes)), 'two cards share a code'
assert LISTS == 5 and TI - 1 <= 6, 'the screen has 5 tab lists of 6: add one in HypeHUD'
assert sorted([s for p in pools for s in p] + only) == list(range(names)), 'a monster is in no pool or in two, or a limited one is in a pool'
assert sorted(species(0)) == list(range(names)), 'a monster is missing from the pages'
g = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'verse', 'monster_lab_game.verse'), encoding='utf-8').read()
num = lambda n: int(re.search(n + r':int = (\d+)', g).group(1))
bonus = re.search(r'RarityBonus:\[\]int = array\{([\d, ]+)\}', g).group(1).split(',')
assert len(bonus) == len(pools), 'one bonus per rarity'
assert max(codes) < num('PageGoal') and num('PageGoal') + LOOKS < num('RarityGoal'), 'a goal shares a number with a card'
print('ok:', LOOKS, 'pages,', len(codes), 'cards,', len(species(TL)), 'monsters per title page')
