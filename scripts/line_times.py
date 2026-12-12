"""Each script line with its word indexes and start/end seconds in the final narration (for the beat table).
usage: python scripts/line_times.py <script.txt> <words.json>"""
import json, sys
W = json.load(open(sys.argv[2], encoding="utf-8"))["words"]
L = [l for l in open(sys.argv[1], encoding="utf-8").read().splitlines() if l.strip()]
k = 0
for n, l in enumerate(L, 1):
    c = len(l.split()); a, b = W[k], W[k + c - 1]
    print(f"{n:2d} w{k:3d}-{k + c - 1:3d} {a['t']:6.2f}-{b['end']:6.2f} {l[:72]}")
    k += c
assert k == len(W), (k, len(W))
print(f"{len(W)} words, speech ends {W[-1]['end']:.2f}s")
