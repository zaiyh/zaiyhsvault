"""The shot cards of a video: the table in projects/<video>/shots.md, one row = one card. Read here only, so every script agrees.
A card is complete when it says what must be seen, how big, the camera move, the allowed props and the reference (R-number, or "own: <why>").
The camera cell starts with the move: push, pull, slide, arc, rise, drop or follow ("push 12% + arc R", "pull 25%, slow")."""
import re
from pathlib import Path
INDEX = Path(__file__).resolve().parent.parent / "library/references/index.md"
MOVES = ("push", "pull", "slide", "arc", "rise", "drop", "follow")
NEED = ("size", "must be seen", "camera", "props", "reference")


def cards(md):
    head, out = None, []
    for l in md.splitlines():
        if not l.startswith("|"): continue
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if c[0].lower() == "shot": head = [x.lower() for x in c]
        elif head and re.match(r"(?:s|A)\d+[a-z]?$", c[0]): out.append(dict(zip(head, c + [""] * (len(head) - len(c)))))
    return out


def moves(card): return [m for m in MOVES if re.search(rf"\b{m}", card.get("camera", "").lower())]


def blanks(cs):
    """what is missing, one line per card"""
    out, idx = [], INDEX.read_text(encoding="utf-8"); good = {b.split()[0] for b in idx.split("\n### ")[1:] if "verdict: rejected" not in b}
    for c in cs:
        gone = [k for k in NEED if not c.get(k)]
        if c.get("camera") and not moves(c): gone.append(f"camera names no move ({', '.join(MOVES)})")
        gone += [f"{r} is no usable reference (a rejected shot, or not in the index)" for r in re.findall(r"\bR\d+\b", c.get("reference", "")) if r not in good]
        if gone: out.append(f"{c['shot']}: {', '.join(gone)}")
    return out


def camera_faults(cs):
    """the camera plan as a whole (zaiyh 2026-12-30: "pullbacks were not enough"; 2026-12-31: "you forget to do some certain zoom")"""
    n = len(cs); M = [moves(c) for c in cs]; pc = lambda f: 100 * sum(map(f, M)) / max(1, n); bad = []
    if pc(lambda m: "pull" in m) < 10: bad.append(f"pull-backs {pc(lambda m: 'pull' in m):.0f}%, at least 10")
    if pc(lambda m: "push" in m) < 25: bad.append(f"zooms in {pc(lambda m: 'push' in m):.0f}%, at least 25")
    side = lambda m: bool({"slide", "arc", "follow"} & set(m))
    if pc(side) < 50: bad.append(f"sideways moves {pc(side):.0f}%, at least 50")
    key = [re.sub(r"[\d.%~]+", "", c.get("camera", "").lower()).strip() for c in cs]
    bad += [f"{cs[i]['shot']} is the third {key[i]!r} in a row" for i in range(2, n) if key[i] and key[i] == key[i - 1] == key[i - 2]]
    return bad


if __name__ == "__main__":
    H = "| shot | words | s | size | set | must be seen | camera | props | reference |\n|---|---|---|---|---|---|---|---|---|\n"
    a = cards(H + "| s1 | a | 1 | W | X | man | pull 20% | can | R14 |\n| s2 | b | 1 | F | X | dog | push 12% + arc R | gate | own: no match |\n| s3 | b | 1 | F | X | dog | zoom | | R1 |")
    assert len(a) == 3 and not blanks(a[:2]) and "props" in blanks(a)[0] and "no move" in blanks(a)[0] and not camera_faults(a[:2]) and "rejected" in blanks([dict(a[0], reference="R51")])[0]
    b = [dict(a[1], shot=f"s{i}") for i in range(9)]; f = camera_faults(b); assert any("pull-backs 0%" in x for x in f) and any("third" in x for x in f); print("ok")
