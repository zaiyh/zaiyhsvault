"""Read pacing.json, print pacing rules: overall, hook (0-3 s, 0-10 s), cut placement vs words, holds."""
import json, sys
import numpy as np

R = json.load(open(sys.argv[1]))
END = ".!?"


def stats(x):
    x = np.array(x)
    return f"n={len(x)} min {x.min():.2f} p10 {np.percentile(x,10):.2f} p25 {np.percentile(x,25):.2f} med {np.median(x):.2f} p75 {np.percentile(x,75):.2f} max {x.max():.2f}"


for v, r in R.items():
    name = v.replace("\\", "/").split("/")[-1]
    c = r["cuts"] + [r["dur"]]
    shots = [(c[i], c[i + 1]) for i in range(len(c) - 1)]
    L = [b - a for a, b in shots]
    W = r["words"]
    print(f"\n===== {name}  {r['dur']:.1f}s  {len(shots)} shots  {len(W)} words  {len(W)/r['dur']*60:.0f} wpm")
    print("all shots:", stats(L))
    n = len(shots); third = r["dur"] / 3
    for lab, lo, hi in [("0-3s", 0, 3), ("3-10s", 3, 10), ("10s-1/3", 10, third), ("mid third", third, 2 * third), ("last third", 2 * third, r["dur"]), ("last 15%", .85 * r["dur"], r["dur"])]:
        s = [b - a for a, b in shots if lo <= (a + b) / 2 < hi]
        if s: print(f"  {lab:10s}", stats(s))
    # hook: every shot in first 12 s with the words under it
    print("  HOOK shot by shot:")
    for a, b in shots:
        if a >= 12: break
        ws = " ".join(w for s, e, w in W if a <= (s + e) / 2 < b)
        print(f"    {a:5.2f}-{b:5.2f} ({b-a:.2f}s)  {ws}")
    print("  first word at", f"{W[0][0]:.2f}s" if W else "-")
    # where do cuts fall relative to words
    mid_word = on_start = at_sent = at_pause = mid_sent = 0
    starts = [s for s, e, w in W]
    for t in r["cuts"][1:]:
        inside = any(s + 0.05 < t < e - 0.05 for s, e, w in W)
        prev = [x for x in W if x[1] <= t + 0.05]
        nxt = [x for x in W if x[0] >= t - 0.05]
        gap = (nxt[0][0] - prev[-1][1]) if prev and nxt else 9
        if inside: mid_word += 1
        elif prev and prev[-1][2][-1:] in END: at_sent += 1
        elif gap > 0.25: at_pause += 1
        else: mid_sent += 1
        if nxt and abs(nxt[0][0] - t) < 0.12: on_start += 1
    k = len(r["cuts"]) - 1
    print(f"  cuts: inside a word {mid_word/k:.0%}, after a sentence end {at_sent/k:.0%}, at a pause {at_pause/k:.0%}, between words mid-sentence {mid_sent/k:.0%}; within 0.12s of a word start {on_start/k:.0%}")
    # shots per sentence and words per shot
    sent, cur = [], []
    for x in W:
        cur.append(x)
        if x[2][-1:] in END: sent.append(cur); cur = []
    per = [sum(1 for a, b in shots if s[0][0] - .05 <= a < s[-1][1]) + 1 for s in sent]
    print(f"  sentences {len(sent)}, shots per sentence: med {np.median(per):.1f} mean {np.mean(per):.1f}; words per shot med {np.median([sum(1 for s,e,w in W if a<=(s+e)/2<b) for a,b in shots]):.1f}")
    # long holds: what is under them
    print("  holds >= 2.0 s:")
    for a, b in shots:
        if b - a >= 2.0:
            ws = " ".join(w for s, e, w in W if a <= (s + e) / 2 < b)
            print(f"    {a:6.2f} {b-a:.2f}s  {ws[:90]}")
    # runs of quick shots
    q = [b - a < 0.6 for a, b in shots]
    runs, cur = [], 0
    for x in q:
        cur = cur + 1 if x else 0
        runs.append(cur)
    print(f"  shots under 0.6s: {sum(q)} ({sum(q)/n:.0%}); longest run of them: {max(runs)}")
