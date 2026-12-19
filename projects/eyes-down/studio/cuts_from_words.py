"""Cut times for every shot in shots.md: each row's first word, matched in order against words.json (the locked voice).
"(cont.)" rows split their line's words in half. Prints a Lua CUTS table (shot starts + the end) for v1/v2_shots.lua.
usage: python projects/eyes-down/studio/cuts_from_words.py [first_shot] [last_shot]"""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); proj = os.path.dirname(here)
W = json.load(open(os.path.join(proj, "words.json")))
words, end = W["words"], W["speech_end"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
toks = [norm(w["w"]) for w in words]
rows = []
for l in open(os.path.join(proj, "shots.md"), encoding="utf-8"):
    m = re.match(r"\| (s\d+b?) \| ([^|]+) \|", l)
    if m:
        rows.append((m.group(1), re.sub(r"\(L\d+[^)]*\)", "", m.group(2)).strip()))
starts, i = [], 0
for k, (name, txt) in enumerate(rows):
    if txt.startswith("(cont.)"):
        starts.append(None); continue
    first = [norm(x) for x in txt.split()[:3]]
    j = i
    while toks[j:j + len(first)] != first:
        j += 1
    starts.append(j); i = j + 1
t = []
for k, s in enumerate(starts):
    if s is not None:
        t.append(words[s]["t"])
    else:   # half way through the previous row's words
        a = starts[k - 1]; b = next(x for x in starts[k + 1:] if x is not None)
        t.append(words[(a + b) // 2]["t"])
t[0] = 0.0
t.append(round(end + 1.5, 3))   # the last shot holds 1.5 s after the voice
a = sys.argv[1] if len(sys.argv) > 1 else rows[0][0]; b = sys.argv[2] if len(sys.argv) > 2 else rows[-1][0]
ia = [r[0] for r in rows].index(a); ib = [r[0] for r in rows].index(b)
print("-- " + " ".join(rows[k][0] for k in range(ia, ib + 1)))
print("local CUTS = { " + ", ".join(f"{x:.3f}".rstrip("0").rstrip(".") for x in t[ia:ib + 2]) + " }")
assert all(t[k] < t[k + 1] for k in range(len(t) - 1)), "cuts out of order"
