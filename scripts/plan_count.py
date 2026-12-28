"""Counts a paper shot plan against the voice (stage 5 "Count it on paper").
usage: python plan_count.py projects/<video>/shots.md projects/<video>/words.json [--write]
Each table row's `words` cell must hold the next words of the script, in order (quotes/punctuation ignored). A shot runs
from its first word to the next shot's first word; the last runs to speech_end + 0.3 s (zaiyh 2026-12-28: cut right when it is over). --write fills `s`.
Reports: words that don't line up, median/max shot, no-face inserts over 1 s, size mix, setups 3 in a row."""
import sys, re, json, statistics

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
