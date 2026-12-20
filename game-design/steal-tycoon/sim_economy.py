"""Solo pace sim for Monster Lab (no stealing). Prints cash, income and best rarity at 1/5/10/20/30/60 min.
Belt: a roll every SPAWN s, each stays BELT s. Player: buys the best income it can afford; collects the pad every COLLECT s.
Mode 'now' = current game (full shelves block buying). Mode 'replace' = buying with full shelves sells the weakest
monster for SELL_BACK of its cost (only if the new one earns more).
Run: .venv\\Scripts\\python.exe game-design/steal-tycoon/sim_economy.py
"""
import random

RAR = [  # name, weight %, cost, income/s   (keep in step with verse/jar_roll.verse)
    ("Common", 55.0, 25.0, 2.0),
    ("Uncommon", 25.0, 250.0, 8.0),
    ("Rare", 12.0, 2500.0, 40.0),
    ("Epic", 5.0, 25000.0, 250.0),
    ("Legendary", 2.5, 250000.0, 1500.0),
    ("Mythic", 0.45, 2500000.0, 9000.0),
    ("Secret", 0.05, None, 60000.0),
]
MUT = [(83.0, 1.0), (5.0, 2.0), (3.0, 2.5), (3.0, 2.5), (2.0, 3.0), (2.0, 3.0), (1.0, 4.0), (0.5, 5.0), (0.3, 6.0), (0.2, 10.0)]
SPAWN, BELT, SHELVES, START, COLLECT, SELL_BACK = 3.0, 30.0, 8, 500.0, 60.0, 0.5
LUCK_BASE, LUCK_GROWTH, LUCK_SPEND = 100.0, 1.06, 0.25  # luck point L costs BASE*GROWTH^L; player spends up to 25% of cash on luck


def pick(ws):
    t = random.uniform(0, sum(ws))
    for i, w in enumerate(ws):
        t -= w
        if t <= 0:
            return i
    return len(ws) - 1


def run(mode, rar=RAR, minutes=60, seed=1, luck_on=False):
    random.seed(seed)
    cash, pend, shelves, belt, out, luck = START, 0.0, [], [], {}, 0
    marks = {60, 300, 600, 1200, 1800, 2700, 3600}
    for t in range(0, minutes * 60 + 1):
        if t % SPAWN == 0:
            r = pick([x[1] * (1 + luck / 200) ** i for i, x in enumerate(rar)]); m = pick([x[0] for x in MUT])
            name, _, cost, inc = rar[r]
            if cost is not None:
                belt.append((t + BELT, r, cost * MUT[m][1], inc * MUT[m][1]))
        belt = [b for b in belt if b[0] > t]
        pend += sum(s[2] for s in shelves)
        if t % COLLECT == 0:
            cash += pend; pend = 0.0
        for b in sorted(belt, key=lambda b: -b[3]):
            _, r, cost, inc = b
            if cost > cash:
                continue
            if len(shelves) < SHELVES:
                cash -= cost; shelves.append((r, cost, inc)); belt.remove(b); break
            if mode == "replace":
                weak = min(shelves, key=lambda s: s[2])
                if inc > weak[2] * 1.2:
                    shelves.remove(weak); cash += weak[1] * SELL_BACK
                    cash -= cost; shelves.append((r, cost, inc)); belt.remove(b); break
        if luck_on:
            budget = cash * LUCK_SPEND
            while LUCK_BASE * LUCK_GROWTH ** luck <= budget:
                p = LUCK_BASE * LUCK_GROWTH ** luck; cash -= p; budget -= p; luck += 1
        if t in marks:
            best = max((s[0] for s in shelves), default=-1)
            out[t // 60] = (cash, sum(s[2] for s in shelves), rar[best][0] if best >= 0 else "-", luck)
    return out


if __name__ == "__main__":
    for mode, lk in (("now", False), ("replace", False), ("replace", True)):
        print(mode, "+ luck" if lk else "")
        for m, (c, i, b, l) in run(mode, luck_on=lk).items():
            print(f"  {m:>3} min  cash ${c:>14,.0f}  income ${i:>10,.0f}/s  best {b:<9}  luck {l}")
