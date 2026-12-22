"""Re-time a paper shot plan (shots.md) to a words.json, and count it against the stage-5 pacing rules.
usage: python retime_shots.py <shots.md> <words.json> [--write] [--end SECONDS]
The plan's table needs "Words" and "Seconds" columns. Each row's words must follow the script in order, covering every
word once. A row lasts from its first word's onset to the next row's; the last row ends at --end (default: onset of
the final word, the cut-to-black convention of One More Second). Without --write it only prints the counts."""
import sys, json, re, statistics

md, wj = sys.argv[1:3]; write = "--write" in sys.argv
W = json.load(open(wj, encoding="utf-8"))["words"]
end = float(sys.argv[sys.argv.index("--end") + 1]) if "--end" in sys.argv else W[-1]["t"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("’", "").replace("'", ""))
lines = open(md, encoding="utf-8").read().split("\n")
cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
h = next(i for i, l in enumerate(lines) if l.startswith("|") and "words" in [c.lower() for c in cells(l)])
head = [c.lower() for c in cells(lines[h])]; cw, cs = head.index("words"), next(i for i, c in enumerate(head) if c.startswith("seconds") or c == "s")
rows = []; i = h + 2
while i < len(lines) and lines[i].startswith("|"): rows.append(i); i += 1
k, starts = 0, []
for r in rows:
    ws = [w for w in cells(lines[r])[cw].split() if norm(w)]
    assert ws, f"row {cells(lines[r])[0]}: no words"
    for j, w in enumerate(ws):
        assert k + j < len(W) and norm(w) == norm(W[k + j]["w"]), \
            f"row {cells(lines[r])[0]}: '{w}' does not match script word {k + j} '{W[min(k + j, len(W) - 1)]['w']}'"
    starts.append(W[k]["t"]); k += len(ws)
assert k == len(W), f"plan covers {k} of {len(W)} script words"
starts[0] = 0.0                                              # picture starts at frame 0, under the voice's lead-in
durs = [round(b - a, 3) for a, b in zip(starts, starts[1:] + [end])]
for r, d in zip(rows, durs):
    c = cells(lines[r]); c[cs] = f"{d:.3f}"; lines[r] = "| " + " | ".join(c) + " |"
if write: open(md, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
name = lambda r: cells(lines[r])[0]
print(f"{len(rows)} shots, {end:.2f} s of picture: median {statistics.median(durs):.2f} s, min {min(durs):.2f}, max {max(durs):.2f}")
print("under 0.8 s:", ", ".join(f"{name(r)} {d:.2f}" for r, d in zip(rows, durs) if d < 0.8) or "none")
print("over 3 s:", ", ".join(f"{name(r)} {d:.2f}" for r, d in zip(rows, durs) if d > 3) or "none")
if "size" in head:
    sz = [cells(lines[r])[head.index("size")][:1].upper() for r in rows]
    print("size mix:", ", ".join(f"{s} {sz.count(s) * 100 // len(sz)}%" for s in sorted(set(sz))), "(target W 25 / F 30 / M 20 / I 15 / C 10)")
print("written" if write else "not written (add --write)")
