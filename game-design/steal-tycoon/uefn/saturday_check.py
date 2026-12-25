"""Checks the Saturday maths of monster_lab_game.verse (MeltdownIn, MeltdownWait, BoardText, the ??? step in RunEvent) by copying the formulas:
right day and hour, board texts, exactly one ??? per server, none in a server opened after it. python saturday_check.py"""
from datetime import datetime, timezone, timedelta
from math import floor
import re, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'verse', 'monster_lab_game.verse'), encoding='utf-8').read()
num = lambda n: float(re.search(n + r':float = (-?[\d.]+)', src).group(1)); AT, SECS = num('MeltdownAt'), num('MeltdownSeconds')
assert 'BigAt()<transacts>:float = MeltdownSeconds * 0.5' in src; BIG = SECS * .5
since = lambda e: floor(e - 2 * 86400 - AT) % 604800
on = lambda e: float(since(e)) if since(e) < SECS else -1.0
wait = lambda e: 604800.0 - since(e)
def ms(s): return f'{int(s) // 60}:{int(s) % 60:02}'
def dh(s): d, h, m = int(s) // 86400, int(s) % 86400 // 3600, int(s) % 3600 // 60; return f'{d}d {h}h' if d else f'{h}h {m}m' if h else ms(s)
def board(e): return 'STARTS IN  ' + dh(wait(e)) if on(e) < 0 else '??? IN  ' + ms(BIG - on(e)) if on(e) < BIG else 'ON NOW  ' + ms(SECS - on(e))
def drops(opened):          # a server opened at this second: how many ??? walk the belt before the meltdown is over
    e, n, step = opened, 0, None
    while e < opened + 3 * 3600:
        if on(e) >= 0 and step is None: step = 0 if on(e) < BIG else 2
        if step == 0 and on(e) >= BIG - 60: step = 1
        if step == 1 and on(e) >= BIG: step, n = 2, n + 1
        e += 1.03
    return n
start = datetime(2026, 12, 26, 20, 0, tzinfo=timezone.utc).timestamp(); assert datetime.fromtimestamp(start, timezone.utc).weekday() == 5
assert on(start - 1) < 0 and on(start) == 0 and on(start + SECS - 1) > 0 and on(start + SECS) < 0
assert on(start + 7 * 86400) == 0 and wait(start - 90) == 90
assert [drops(start + d) for d in (-600, 5, BIG - 30, BIG + 5, SECS + 5)] == [1, 1, 1, 0, 0], [drops(start + d) for d in (-600, 5, BIG - 30, BIG + 5, SECS + 5)]
for d in (-2 * 86400, -7200, -90, 60, BIG + 60): print(datetime.fromtimestamp(start + d, timezone(timedelta(hours=-5))).strftime('%a %I:%M %p EST'), '->', board(start + d))
print('ok')
