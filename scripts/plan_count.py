"""Counts a paper shot plan against the voice (stage 5 "Count it on paper").
usage: python plan_count.py projects/<video>/shots.md projects/<video>/words.json [--write]
Each table row's `words` cell must hold the next words of the script, in order (quotes/punctuation ignored). A shot runs
from its first word to the next shot's first word; the last runs to speech_end + 0.3 s (zaiyh 2026-12-28: cut right when it is over). --write fills `s`.
Reports: words that don't line up, median/max shot, no-face inserts over 1 s, size mix, setups 3 in a row.
RESULT FAIL when the world is not shown (zaiyh 2026-12-30: "great close-ups and great wides"): see world() below. Bands around Old Souls, not his exact numbers."""
import sys, re, json, statistics


def world(z):
    """z = shot sizes in order. What is wrong with the balance of place and faces; used on paper here and on the real cameras by shot_mix.py."""
    n = len(z); pc = lambda c: 100 * z.count(c) / n; first = z.index("W") + 1 if "W" in z else None; bad = []
    if not first or first > 3: bad.append(f"first wide is shot {first}, must be 1, 2 or 3")
    if pc("W") < 20: bad.append(f"wides {pc('W'):.0f}%, at least 20")
    if pc("F") < 20: bad.append(f"full bodies {pc('F'):.0f}%, at least 20")
    if pc("C") > 15: bad.append(f"close-ups {pc('C'):.0f}%, at most 15")
    if "CCC" in "".join(z): bad.append("three close-ups in a row")
    gap = max(len(g) for g in "".join(z).split("W"))
    if gap > 9: bad.append(f"{gap} shots in a row without a wide, at most 9")
    return bad


KEYS = {"first wide": "first-wide", "wides": "wides", "full bodies": "full", "close-ups": "close", "three close": "close-row", "shots in a row without": "gap"}


def cards_ok(md):
    """a plan with cards (a camera column): every card filled in, and the zooms, pull-backs and slides are there. Older plans have no such column and pass."""
    import cards as C
    cs = C.cards(md)
    if not cs or "camera" not in cs[0]: print("  CARDS: no camera, props and reference columns. A new video needs them (workflow/MASTER.md)"); return []
    bad = C.blanks(cs) + C.camera_faults(cs); [print("  CARD:", b) for b in bad[:30]]; return bad


def judge(z, md):
    """Rules can be broken when the story needs it (zaiyh 2026-12-30: "sometimes they can be broken if needed"). In shots.md, one line per broken rule:
    BREAK <key>: <what the story gains, naming the shots>      keys: first-wide wides full close close-row gap
    At most two a video, a real reason each (8 words or more, with a shot code). Every one is shown to zaiyh with the storyboard. Returns the faults that still stop."""
    why = {k: r.strip() for k, r in re.findall(r"^BREAK ([\w-]+):(.*)$", md, re.M)}; left, used = [], []
    for f in world(z):
        key = next(v for k, v in KEYS.items() if k in f); r = why.get(key, "")
        if len(r.split()) >= 8 and re.search(r"\bs\d+", r) and len(used) < 2: used.append(key); print(f"  BROKEN ON PURPOSE, tell zaiyh with the storyboard: {f}. Why: {r}")
        else: left.append(f); print(f"  WORLD: {f}   (fix it, or BREAK {key}: <reason>)")
    return left


if __name__ == "__main__":
    plan, wj = sys.argv[1:3]; write = "--write" in sys.argv
    J = json.load(open(wj, encoding="utf-8")); W = J["words"]
    norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))
    lines = open(plan, encoding="utf-8").read().split("\n")
    rows = [i for i, l in enumerate(lines) if re.match(r"\|\s*s\d+[a-z]?\s*\|", l)]
    k, starts, bad = 0, [], []
    for i in rows:
        cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
        toks = [norm(t) for t in cells[1].split() if norm(t)]
        starts.append(k)
        for t in toks:
            if k >= len(W) or norm(W[k]["w"]) != t: bad.append((cells[0], t, W[k]["w"] if k < len(W) else "END")); break
            k += 1
    if k != len(W): bad.append(("end", f"{k} of {len(W)} words covered", ""))
    if bad: print("WORDS DON'T LINE UP:", bad[:5]); sys.exit(1)
    end = J["speech_end"] + 0.3
    secs = [round((W[starts[j + 1]]["t"] if j + 1 < len(starts) else end) - (W[starts[j]]["t"] if j else 0.0), 2) for j in range(len(rows))]
    sizes, sets = [], []
    for i, s in zip(rows, secs):
        cells = lines[i].strip().strip("|").split("|"); cells[2] = f" {s} "; sizes.append(cells[3].strip())
        sets.append((cells[3].strip(), cells[4].strip(), cells[5].strip()))
        lines[i] = "|" + "|".join(cells) + "|"
    if write: open(plan, "w", encoding="utf-8").write("\n".join(lines))
    n = len(secs); mix = {z: round(100 * sizes.count(z) / n) for z in "WFMIC"}
    long_i = [(lines[i].split("|")[1].strip(), s) for i, s, z in zip(rows, secs, sizes) if z == "I" and s > 1.0]
    over3 = [(lines[i].split("|")[1].strip(), s) for i, s in zip(rows, secs) if s > 3.0]
    rep = [lines[rows[j]].split("|")[1].strip() for j in range(2, n) if sets[j] == sets[j - 1] == sets[j - 2]]
    print(f"{n} shots, {sum(secs):.1f} s; median {statistics.median(secs):.2f} s (<= 1.3), longest {max(secs):.2f} s (<= 3)")
    print(f"mix % W {mix['W']} / F {mix['F']} / M {mix['M']} / I {mix['I']} / C {mix['C']}  (target ~25/30/20/15/10)")
    print("over 3 s:", over3 or "none"); print("no-face inserts over 1 s:", long_i or "none"); print("same setup 3 in a row:", rep or "none")
    pulls = [lines[i].split("|")[1].strip() for i in rows if re.search(r"\bpull", lines[i], re.I)]; place = [re.sub(r"^\[|[\s\]].*", "", x[1]) for x in sets]; top = max(set(place), key=place.count)
    print(f"pull-backs {len(pulls)} of {n} (aim for 1 in 10 or more, on reveals); busiest place {top}: {place.count(top)} of {n} shots (aim for a third or less: move every shot whose line does not need that set, stage 3 step 2)")
    faults = judge(sizes, "\n".join(lines)) + cards_ok("\n".join(lines)); print("RESULT", "FAIL" if faults else "PASS"); sys.exit(1 if faults else 0)
