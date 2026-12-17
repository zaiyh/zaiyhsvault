"""Indoor map layout (pure, no editor): corridors + rooms like Lethal Company / Resident Evil (MAP-DESIGN.md, 2026-12-17).
Grid of 4 m units. Main hall (spine, 8 m wide) from the entrance foyer to the far end; three cross corridors full height;
north + south wing corridors joining them (loops); the blocks between are split into 8-16 m rooms with 1-2 doors each and
sometimes a door to the next room; one block is a big hall, one a mini maze. The foyer offers three ways: the main hall, a
dead-end closet and a bricked-up door. Fire exits at the far end and the wing corridors.
layout(nx, ny, rng) -> dict(reg, kind, edges, doors_out, ...); edges[(a, b)] = 'W' wall / 'D' doorway / 'B' bricked / 'O' open
python indoor_layout.py   -> self-check + indoor_layout.png"""
import random
from collections import deque

def layout(NX, NY, R):
    reg = [[None] * NY for _ in range(NX)]; kind = {}; nid = [0]
    def new(k): nid[0] += 1; kind[nid[0]] = k; return nid[0]
    mid = NY // 2
    foyer = new("foyer")
    for i in (0, 1):
        for j in range(mid - 2, mid + 2): reg[i][j] = foyer
    spine = new("corridor")
    for i in range(2, NX):
        for j in (mid - 1, mid): reg[i][j] = spine
    closet = new("room"); brick = new("room")                                        # the foyer's decoys: a dead-end closet, a bricked door
    for i in (0, 1):
        for j in (mid + 2, mid + 3): reg[i][j] = closet
        for j in (mid - 4, mid - 3): reg[i][j] = brick
    CC = [5, NX // 2 + 2, NX - 2]                                                  # cross corridors
    for c in CC:                                                                    # each jogs one unit at the main hall: no 140 m sightline
        r = new("corridor")
        for j in range(NY):
            cc = c if j < mid else min(c + 1, NX - 1) if c != NX - 2 else c - 1
            if reg[cc][j] is None: reg[cc][j] = r
    for row in (1, NY - 2):                                                         # wing corridors: loops between the cross corridors
        r = new("corridor")
        for i in range(CC[0] + 1, CC[-1]):
            if reg[i][row] is None: reg[i][row] = r
    blocks = []                                                                     # the rest: maximal rectangles of empty cells
    for i in range(NX):
        for j in range(NY):
            if reg[i][j] is not None: continue
            w = 1
            while i + w < NX and reg[i + w][j] is None: w += 1
            h = 1
            while j + h < NY and all(reg[i + a][j + h] is None for a in range(w)): h += 1
            b = new("block")
            for a in range(w):
                for c in range(h): reg[i + a][j + c] = b
            blocks.append((b, i, j, w, h))
    big = sorted([b for b in blocks if b[0] not in ()], key=lambda b: -b[3] * b[4])
    hall = big[0][0] if big else None
    mazeb = next((b[0] for b in big[1:] if b[3] >= 3 and b[4] >= 3), None)
    edges = {}
    def carve(b, mw, mh):
        """Cut a mw x mh piece off the block's corner; the rest becomes ordinary room rectangles."""
        _, i0, j0, w, h = b; cw, ch = min(w, mw), min(h, mh)
        rest = [(i0 + cw, j0, w - cw, h), (i0, j0 + ch, cw, h - ch)]
        return (i0, j0, cw, ch), [r for r in rest if r[2] > 0 and r[3] > 0]
    extra = []
    if hall:
        hb = next(b for b in blocks if b[0] == hall); (hi, hj, hw, hh), rest = carve(hb, 5, 5); extra += rest
        for a in range(hb[3]):
            for c in range(hb[4]): reg[hb[1] + a][hb[2] + c] = None
        for a in range(hw):
            for c in range(hh): reg[hi + a][hj + c] = hall
    if mazeb:
        mb = next(b for b in blocks if b[0] == mazeb); (mi, mj, mw, mh), rest = carve(mb, 5, 6); extra += rest
        blocks = [b for b in blocks if b[0] != mazeb] + [(mazeb, mi, mj, mw, mh)]
    blocks = [b for b in blocks if b[0] != hall] + [(new("block"), *r) for r in extra]
    def cells(r): return [(i, j) for i in range(NX) for j in range(NY) if reg[i][j] == r]
    for b, i0, j0, w, h in blocks:
        if b == mazeb:                                                              # mini maze: every cell its own room, carved
            ids = {}
            for a in range(w):
                for c in range(h): ids[(a, c)] = new("maze"); reg[i0 + a][j0 + c] = ids[(a, c)]
            seen, st = {(0, 0)}, [(0, 0)]
            while st:
                c = st[-1]; nb = [(c[0] + dx, c[1] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (c[0] + dx, c[1] + dy) in ids and (c[0] + dx, c[1] + dy) not in seen]
                if not nb: st.pop(); continue
                n = R.choice(nb); seen.add(n); st.append(n)
                p, q = sorted([(i0 + c[0], j0 + c[1]), (i0 + n[0], j0 + n[1])]); edges[(p, q)] = "O"
            continue
        def split(i, j, w, h):
            if (w > 4 or h > 4) or (max(w, h) >= 4 and R.random() < .5):
                if w >= h and w >= 4: k = R.randint(2, w - 2); split(i, j, k, h); split(i + k, j, w - k, h); return
                if h >= 4: k = R.randint(2, h - 2); split(i, j, w, k); split(i, j + k, w, h - k); return
            r = new("room")
            for a in range(w):
                for c in range(h): reg[i + a][j + c] = r
        split(i0, j0, w, h)
    # doors: each room 1-2 doorways to a corridor, sometimes one to the next room; the foyer decoys; then make all reachable
    def bound(r):
        out = {}
        for i, j in cells(r):
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (i + di, j + dj)
                if 0 <= n[0] < NX and 0 <= n[1] < NY and reg[n[0]][n[1]] != r:
                    out.setdefault(reg[n[0]][n[1]], []).append(tuple(sorted([(i, j), n])))
        return out
    for r, k in list(kind.items()):
        if k not in ("room", "hall", "maze") or not cells(r): continue
        B = bound(r)
        if r == closet:                                                             # dead end: its only way in is from the foyer
            edges[R.choice(B[foyer])] = "D"; continue
        cor = [n for n in B if kind.get(n) in ("corridor",)]
        R.shuffle(cor)
        for n in cor[: (2 if k == "hall" else 1 if R.random() < .65 else 2)]: edges[R.choice(B[n])] = "D"
        if k == "maze" and cor: edges[R.choice(B[cor[0]])] = "D"
        rooms = [n for n in B if kind.get(n) in ("room", "hall") and n != closet]
        if rooms and (not cor or R.random() < .35): edges[R.choice(B[R.choice(rooms)])] = "D"
        if r == brick and foyer in B: edges[R.choice(B[foyer])] = "B"
    kind[hall] = "hall" if hall else None
    for r in kind:                                                                  # corridors, spine and foyer open onto each other
        if kind[r] in ("corridor", "foyer"):
            for n, es in bound(r).items():
                if kind.get(n) in ("corridor", "foyer"):
                    for e in es: edges[e] = "O"
    def reach():
        seen, q = {foyer}, deque([foyer])
        while q:
            r = q.popleft()
            for n, es in bound(r).items():
                if n not in seen and any(edges.get(e) in ("D", "O") for e in es): seen.add(n); q.append(n)
        return seen
    for _ in range(200):
        got = reach(); lost = [r for r in kind if r not in got and any(reg[i][j] == r for i in range(NX) for j in range(NY))]
        if not lost: break
        for r in lost:
            B = bound(r); ok = [n for n in B if n in got and n != closet]
            if ok: edges[R.choice(B[R.choice(ok)])] = "D"; break
    for r in [r for r, k in kind.items() if k == "corridor" and r != spine]:      # a door frame across each long corridor half: a partition ahead
        cs = cells(r)
        for half in ([c for c in cs if c[1] < mid - 3], [c for c in cs if c[1] > mid + 2]):
            col = {}
            for c in half: col.setdefault(c[0], []).append(c[1])
            for i, js in col.items():
                if len(js) > 8:
                    j = R.choice(sorted(js)[3:-3]); e = ((i, j), (i, j + 1))
                    if reg[i][j + 1] == r: edges[e] = "D"
    for f, row in ((1 / 3, mid - 1), (2 / 3, mid)):                                # baffles across alternate halves of the main hall: an S-bend, no 64 m view
        i = max(3, round(NX * f)); edges[((i, row), (i + 1, row))] = "W"
    for i in range(NX):                                                             # every other cell pair inside the building
        for j in range(NY):
            for n in ((i + 1, j), (i, j + 1)):
                if n[0] < NX and n[1] < NY:
                    e = ((i, j), n)
                    if reg[i][j] == reg[n[0]][n[1]]: edges.setdefault(e, "O")
                    else: edges.setdefault(e, "W")
    doors_out = {(0, mid - 1, "W"): "main", (NX - 1, mid - 1, "E"): "fire"}          # main entrance + fire exits
    for c in (CC[0], CC[-1]): doors_out[(c, 0, "S")] = "fire"; doors_out[(c, NY - 1, "N")] = "fire"
    # route graph for the beast, in grid units: a node per corridor / foyer / maze cell, one per room, one per doorway; a ring outside
    P, Lk, at = [], [], {}
    def node(u, v): P.append((u, v)); return len(P) - 1
    def link(a, b): Lk.append((a, b))
    for r, k in kind.items():
        cs = cells(r)
        if not cs: continue
        if k in ("room", "hall"):
            n = node(sum(c[0] for c in cs) / len(cs) + .5, sum(c[1] for c in cs) / len(cs) + .5)
            for c in cs: at[c] = n
        else:
            for c in cs: at[c] = node(c[0] + .5, c[1] + .5)
    for (a, b), v in edges.items():
        if v == "O" and at[a] != at[b]: link(at[a], at[b])
        elif v == "D": d = node((a[0] + b[0]) / 2 + .5, (a[1] + b[1]) / 2 + .5); link(at[a], d); link(d, at[b])
    ring = {}
    for name, pts in (("W", [(-1.4, v + .5) for v in range(0, NY, 2)]), ("E", [(NX + .9, v + .5) for v in range(0, NY, 2)]),
                      ("S", [(u + .5, -.6) for u in range(-2, NX + 1, 2)]), ("N", [(u + .5, NY + .6) for u in range(-2, NX + 1, 2)])):
        ring[name] = [node(*p) for p in pts]
        for a, b in zip(ring[name], ring[name][1:]): link(a, b)
    for x, y in (("W", "S"), ("W", "N"), ("E", "S"), ("E", "N")):
        A, B = ring[x], ring[y]; a = A[0] if y == "S" else A[-1]; b = B[0] if x == "W" else B[-1]; link(a, b)
    for (i, j, side) in doors_out:
        off = {"W": (-.6, 0), "E": (.6, 0), "S": (0, -.6), "N": (0, .6)}[side]
        u, v = (0 if side == "W" else NX if side == "E" else i + .5), (-0 if side == "S" else NY if side == "N" else j + .5)
        d = node(u + off[0], v + off[1]); link(d, at[(i, j)])
        link(d, min(ring[side], key=lambda n: (P[n][0] - P[d][0]) ** 2 + (P[n][1] - P[d][1]) ** 2))
    return dict(reg=reg, kind=kind, edges=edges, out=doors_out, foyer=foyer, closet=closet, brick=brick, hall=hall, mazeb=mazeb, NX=NX, NY=NY, nav=(P, Lk))

if __name__ == "__main__":
    from PIL import Image, ImageDraw
    for seed in (19, 17, 23, 1, 2, 3):
        L = layout(18, 35, random.Random(seed)); E = L["edges"]
        reach = {(0, L["NY"] // 2 - 1)}; q = deque(reach)
        while q:
            c = q.popleft()
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (c[0] + d[0], c[1] + d[1])
                if n in reach or not (0 <= n[0] < 18 and 0 <= n[1] < 35): continue
                if E[tuple(sorted([c, n]))] in ("D", "O"): reach.add(n); q.append(n)
        cnt = {k: sum(1 for v in E.values() if v == k) for k in "WDBO"}
        assert len(reach) == 18 * 35, f"seed {seed}: {18 * 35 - len(reach)} cells unreachable"
        P, Lk = L["nav"]; G = {}
        for a, b in Lk: G.setdefault(a, set()).add(b); G.setdefault(b, set()).add(a)
        seen = {0}; q = deque([0])
        while q:
            n = q.popleft()
            for m in G.get(n, ()):
                if m not in seen: seen.add(m); q.append(m)
        assert len(seen) == len(P), f"seed {seed}: route graph split, {len(P) - len(seen)} of {len(P)} nodes cut off"
        print("seed", seed, "rooms", sum(1 for k in L["kind"].values() if k == "room"), "edges", cnt, "all cells reachable, route nodes", len(P), flush=True)
    S = 20; im = Image.new("RGB", (18 * S + 40, 35 * S + 40), "white"); d = ImageDraw.Draw(im); col = {"foyer": (250, 220, 120), "corridor": (200, 200, 200), "hall": (160, 210, 250), "maze": (250, 180, 180), "room": (245, 245, 235)}
    for i in range(18):
        for j in range(35): d.rectangle([20 + i * S, 20 + (34 - j) * S, 20 + (i + 1) * S, 20 + (35 - j) * S], fill=col[L["kind"][L["reg"][i][j]]])
    for (a, b), v in E.items():
        if v == "O": continue
        c = {"W": "black", "D": (0, 170, 0), "B": "red"}[v]
        if a[0] != b[0]: x = 20 + b[0] * S; d.line([x, 20 + (34 - a[1]) * S, x, 20 + (35 - a[1]) * S], fill=c, width=3)
        else: y = 20 + (34 - a[1]) * S; d.line([20 + a[0] * S, y, 20 + (a[0] + 1) * S, y], fill=c, width=3)
    im.save("indoor_layout.png"); print("saved indoor_layout.png")
