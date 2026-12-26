"""Turns a paper shot plan (projects/<video>/shots.md) into a page that reads on a phone: one card per shot.
usage: python plan_page.py <video>      (run from the vault root, after plan_count.py --write)
Reads projects/<video>/studio/page.json:
  {"title": "Raffle", "out": "Raffle shot plan.html", "lead": "...", "words": 121,
   "parts": [[1, "The square (the hook)"], ...],      first shot of each part and its heading
   "mine": {"6": "a kid at school tells him the rule"},  picture ideas that are not in the script
   "know": ["<b>...</b> ...", ...]}                    the "before you say yes" list (HTML allowed)
The generic form of projects/memory-shop/studio/mkplan_page.py (2026-12-25)."""
import html, json, re, statistics, sys

video = sys.argv[1]; P = f"projects/{video}"
cfg = json.load(open(f"{P}/studio/page.json", encoding="utf-8"))
SIZE = {"W": "Wide", "F": "Full body", "M": "Waist-up", "I": "Detail", "C": "Close-up"}
text = open(f"{P}/shots.md", encoding="utf-8").read()
rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.split("\n") if re.match(r"\| s\d+ ", l)]
count = re.search(r"```\n(.*?)\n```", text, re.S).group(1).split("\n")
voice = json.load(open(f"{P}/words.json", encoding="utf-8"))["speech_end"]
e = html.escape
BLACK = cfg.get("black", 1.5)   # seconds of black at the very end, inside the last shot's seconds
t, cards, starts, mine_of = 0.0, [], {int(a): b for a, b in cfg["parts"]}, {int(k): v for k, v in cfg.get("mine", {}).items()}
for r in rows:
    n, dur = int(r[0][1:]), float(r[2])
    last = f"{dur - BLACK:.2f} s, then {BLACK} s of black"
    if n in starts: cards.append(f"<h2>{e(starts[n])}</h2>")
    mine = f'<p class="mine">My addition, yours to keep or drop: {e(mine_of[n])}</p>' if n in mine_of else ""
    cards.append(
        f'<div class="card {r[3]}"><div class="top"><b>{n}</b><span class="chip">{SIZE[r[3]]}</span>'
        f'<span class="t">{t:.1f} s, lasts {last if n == len(rows) else f"{dur:.2f} s"}</span></div>'
        f'<p class="words">{e(r[1])}</p><p>{e(r[6].rstrip("."))}.</p>'
        f'<p class="sub"><i>Around them:</i> {e(r[7].rstrip("."))}.</p>'
        f'<p class="sub"><i>Why this picture:</i> {e(r[8].rstrip("."))}.</p>'
        f'<p class="sub"><i>Where:</i> {e(r[5])}. <i>Camera:</i> {e(r[11].split(", recipe")[0])}.</p>{mine}</div>')
    t += dur
n_by = {k: sum(1 for r in rows if r[3] == k) for k in SIZE}
secs = [float(r[2]) for r in rows]
know = "".join(f"<li>{k}</li>" for k in cfg["know"])
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(cfg['title'])} shot plan</title><style>
body{{font:17px/1.45 system-ui,Segoe UI,Roboto,sans-serif;margin:0;background:#f4f1ea;color:#1d1b18}}
main{{max-width:720px;margin:0 auto;padding:18px 14px 60px}}
h1{{font-size:26px;margin:6px 0 2px}} h2{{font-size:20px;margin:30px 0 8px;padding-top:10px;border-top:2px solid #1d1b18}}
.lead{{color:#514b42;margin:0 0 14px}} .nums{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:12px 0}}
.nums div{{background:#fff;border-radius:10px;padding:10px 12px}} .nums b{{display:block;font-size:22px}} .nums span{{font-size:14px;color:#514b42}}
.know{{background:#fff;border-radius:10px;padding:4px 14px 8px 30px}} .know li{{margin:8px 0}}
.card{{background:#fff;border-radius:12px;padding:10px 14px 8px;margin:10px 0;border-left:6px solid #999}}
.card.W{{border-color:#2f6f9f}} .card.F{{border-color:#3c8a5a}} .card.M{{border-color:#b7791f}} .card.I{{border-color:#7a5ea8}} .card.C{{border-color:#b03a3a}}
.top{{display:flex;gap:10px;align-items:baseline;font-size:14px;color:#514b42}} .top b{{font-size:18px;color:#1d1b18}}
.chip{{background:#ece7dc;border-radius:20px;padding:1px 10px;color:#1d1b18}} .t{{margin-left:auto}}
.words{{font-size:19px;font-weight:650;margin:6px 0 4px}} p{{margin:4px 0}} .sub{{font-size:15px;color:#514b42}}
.mine{{font-size:15px;background:#fff4c9;border-radius:8px;padding:4px 8px;margin-top:6px}}
</style></head><body><main>
<h1>{e(cfg['title'])}: the shot plan</h1>
<p class="lead">{e(cfg['lead'])}</p>
<div class="nums">
<div><b>{len(rows)} shots</b><span>{len(rows) / voice:.2f} a second of voice (rule: 0.9 or more)</span></div>
<div><b>{statistics.median(secs):.2f} s</b><span>middle shot length (rule: 1.3 or less); longest {max(secs[:-1] + [secs[-1] - BLACK]):.2f} s</span></div>
<div><b>{n_by['W']} wide, {n_by['F']} full</b><span>{n_by['M']} waist-up, {n_by['I']} details, {n_by['C']} close-ups</span></div>
<div><b>{cfg['words']} of {cfg['words']}</b><span>words covered, in script order</span></div>
</div>
<h2>Before you say yes</h2>
<ul class="know">{know}</ul>
{''.join(cards)}
<h2>The count, as the script printed it</h2>
<pre style="white-space:pre-wrap;font-size:13px;background:#fff;border-radius:10px;padding:10px">{e(chr(10).join(count))}</pre>
<p class="sub">Full table with lens heights, acting beats, faces and reference clips: shots.md in the same folder.</p>
</main></body></html>"""
out = f"{P}/{cfg['out']}"
open(out, "w", encoding="utf-8", newline="\n").write(page)
print(len(rows), "shots ->", out, f"({len(page) // 1024} KB), ends at {t:.1f} s")
