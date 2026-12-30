"""Shot mix gate: the size each shot REALLY is on camera vs the paper shot list (zaiyh 2026-12-14: "you didn't show the
scenery and nice set we've built ... the same mistake every single video").

  python scripts/roblox/shot_mix.py <shots.md> <shot_mix.txt> [code.lua ...] [--part]

shot_mix.txt comes from scripts/roblox/shot_mix.luau (frame-height share of the tallest person at each shot's middle).
Sizes from that share (R6 ~5.4 studs; OSCam: full 0.63, waist 1.5, close 2.45):
  W < 0.3 | F 0.3-0.85 | M 0.85-1.0 | C > 1.0 (head fills a quarter of the frame or more; it was 1.9 until 2026-12-30 and called Pie's big faces "waist") | I no person (a paper W with nobody in view stays W)
FAIL when: plan_count.judge() finds a fault not broken on purpose (first wide after shot 3, wide or full < 20%, close > 15%, ...), or any shot is a size larger (closer) than its paper size.
--part (a V1 clip, a slice of the video): only the per-shot paper sizes count; the shares are judged on the whole
video (zaiyh 2026-12-20: Eyes Down V1 is 8 shots with one paper wide).
"""
import re, sys
from pathlib import Path; sys.path.insert(1, str(Path(__file__).resolve().parents[1])); from plan_count import judge
import checklog  # the check ticks its own box in projects/<video>/checks.json

ORDER = "WFMC"   # wider to closer; I sits apart


def size(v, paper):
    if v == 0: return "W" if paper == "W" else "I"
    return "W" if v < 0.3 else "F" if v < 0.85 else "M" if v < 1.0 else "C"


def main(md, mix, *code):
    part = "--part" in code; code = [c for c in code if c != "--part"]
    paper = dict(re.findall(r"^\| ((?:A|s)\d+b?) \|[^|]*\|[^|]*\| (\w) \|", open(md, encoding="utf-8").read(), re.M))
    src = "".join(open(c, encoding="utf-8").read() for c in code)
    rows, tally, closer = [], dict.fromkeys("WFMCI", 0), []
    for line in open(mix, encoding="utf-8").read().splitlines()[1:]:
        c, v, kind = line.split(maxsplit=2)
        if kind.startswith("err"): closer.append(f"{c} CAMERA ERROR {kind[4:]}"); continue
        v = float(v) * 5.4 / 6.2   # shot_mix.luau used 6.2 studs; an R6 is ~5.4
        p = paper.get(c, "?"); m = size(v, p); tally[m] += 1
        i = src.find(f'add("{c} '); body = src[i:i + 600] if i >= 0 else ""
        how = (re.search(r"OSCam\.(\w+)\(", body) or [None, "hand"])[1]
        if p in ORDER and m in ORDER and ORDER.index(m) > ORDER.index(p): closer.append(f"{c} {p}->{m} {v:.2f} {how}")
        rows.append((c, p, m, v, how))
    n = len(rows); pc = {k: round(100 * v / n) for k, v in tally.items()}
    print(f"MIX (measured) W {pc['W']}% F {pc['F']}% M {pc['M']}% C {pc['C']}% I {pc['I']}% of {n}  | Old Souls 25/30/20/10/15")
    faults = [] if part else judge([r[2] for r in rows], open(md, encoding="utf-8").read())   # a rule broken on purpose in shots.md counts here too
    ok = not faults and not closer
    if part: print("PART of the video: shares not judged here (whole video only)")
    print(f"CLOSER THAN PAPER: {len(closer)}"); [print("  " + r) for r in closer]
    print("RESULT", "PASS" if ok else "FAIL")
    checklog.record("shot_mix", ok, f"W{pc['W']} F{pc['F']} M{pc['M']} C{pc['C']} I{pc['I']}, {len(closer)} closer" + (", part" if part else ""), md)
    return 0 if ok else 1


if __name__ == "__main__":
    assert size(0.2, "F") == "W" and size(0.63, "F") == "F" and size(.95, "M") == "M" and size(1.05, "M") == "C" and size(2.4, "C") == "C" and size(0, "W") == "W"
    sys.exit(main(*sys.argv[1:]))
