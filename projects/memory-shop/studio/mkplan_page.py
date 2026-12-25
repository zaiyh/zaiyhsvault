# Turns projects/memory-shop/shots.md into a page that reads on a phone: one card per shot.
# Run from the vault root after plan_count.py --write. Writes "projects/memory-shop/Memory Shop shot plan.html".
import html, re

SRC = "projects/memory-shop/shots.md"
OUT = "projects/memory-shop/Memory Shop shot plan.html"
SIZE = {"W": "Wide", "F": "Full body", "M": "Waist-up", "I": "Detail", "C": "Close-up"}
PARTS = [(1, "The shop counter (the hook)"), (6, "How the town pays"), (13, "Earlier that morning"),
         (17, "Leaving the shop"), (23, "The ride and the dock"), (30, "Home"), (36, "The shed"),
         (52, "Mum, and note forty-one"), (60, "Next morning")]
MINE = {14: "the two handprints", 20: "the name in his own handwriting", 48: "Dad's oilskin",
        60: "another red bike into the window", 63: "the shop bell at the end"}

text = open(SRC, encoding="utf-8").read()
rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.split("\n") if re.match(r"\| s\d+ ", l)]
count = re.search(r"```\n(.*?)\n```", text, re.S).group(1).split("\n")
e = html.escape
t, cards, starts = 0.0, [], dict(PARTS)
for r in rows:
    n, dur = int(r[0][1:]), float(r[2])
    last = f"{dur - 1.5:.2f} s, then 1.5 s of black"
    if n in starts:
        cards.append(f"<h2>{e(starts[n])}</h2>")
    mine = f'<p class="mine">My addition, yours to keep or drop: {e(MINE[n])}</p>' if n in MINE else ""
    cards.append(
        f'<div class="card {r[3]}"><div class="top"><b>{n}</b><span class="chip">{SIZE[r[3]]}</span>'
        f'<span class="t">{t:.1f} s, lasts {last if n == len(rows) else f"{dur:.2f} s"}</span></div>'
        f'<p class="words">{e(r[1])}</p><p>{e(r[6].rstrip("."))}.</p>'
        f'<p class="sub"><i>Around them:</i> {e(r[7].rstrip("."))}.</p>'
        f'<p class="sub"><i>Why this picture:</i> {e(r[8].rstrip("."))}.</p>'
        f'<p class="sub"><i>Where:</i> {e(r[5])}. <i>Camera:</i> {e(r[11].split(", recipe")[0])}.</p>{mine}</div>')
    t += dur
n_by = {k: sum(1 for r in rows if r[3] == k) for k in SIZE}
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Memory Shop shot plan</title><style>
body{{font:17px/1.45 system-ui,Segoe UI,Roboto,sans-serif;margin:0;background:#f4f1ea;color:#1d1b18}}
main{{max-width:720px;margin:0 auto;padding:18px 14px 60px}}
h1{{font-size:26px;margin:6px 0 2px}} h2{{font-size:20px;margin:30px 0 8px;padding-top:10px;border-top:2px solid #1d1b18}}
.lead{{color:#514b42;margin:0 0 14px}} .nums{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:12px 0}}
.nums div{{background:#fff;border-radius:10px;padding:10px 12px}} .nums b{{display:block;font-size:22px}} .nums span{{font-size:14px;color:#514b42}}
.know{{background:#fff;border-radius:10px;padding:4px 14px 8px}} .know li{{margin:8px 0}}
.card{{background:#fff;border-radius:12px;padding:10px 14px 8px;margin:10px 0;border-left:6px solid #999}}
.card.W{{border-color:#2f6f9f}} .card.F{{border-color:#3c8a5a}} .card.M{{border-color:#b7791f}} .card.I{{border-color:#7a5ea8}} .card.C{{border-color:#b03a3a}}
.top{{display:flex;gap:10px;align-items:baseline;font-size:14px;color:#514b42}} .top b{{font-size:18px;color:#1d1b18}}
.chip{{background:#ece7dc;border-radius:20px;padding:1px 10px;color:#1d1b18}} .t{{margin-left:auto}}
.words{{font-size:19px;font-weight:650;margin:6px 0 4px}} p{{margin:4px 0}} .sub{{font-size:15px;color:#514b42}}
.mine{{font-size:15px;background:#fff4c9;border-radius:8px;padding:4px 8px;margin-top:6px}}
</style></head><body><main>
<h1>Memory Shop: the shot plan</h1>
<p class="lead">Every shot of the video on paper, in order, with the words spoken over it. Nothing is built or filmed yet.</p>
<div class="nums">
<div><b>{len(rows)} shots</b><span>0.92 a second of voice (rule: 0.9 or more)</span></div>
<div><b>1.00 s</b><span>middle shot length (rule: 1.3 or less); longest {max(float(r[2]) for r in rows):.2f} s</span></div>
<div><b>{n_by['W']} wide, {n_by['F']} full</b><span>{n_by['M']} waist-up, {n_by['I']} details, {n_by['C']} close-ups</span></div>
<div><b>228 of 228</b><span>words covered, in script order</span></div>
</div>
<h2>Before you say yes</h2>
<ul class="know">
<li><b>One shop, not two.</b> The lady buys her bread at Mr. Dunn's counter (shots 7 to 9). The separate bakery is gone, and her cardigan is white and pale blue so nothing red stands near the bike.</li>
<li><b>The marble drops on the word "Clink." at 3.0 s</b> (shot 4), not inside the first second. The bike, the marble and the jar are all in the first frame.</li>
<li><b>Five picture ideas are mine, not in the script</b> (marked in yellow on shots 14, 20, 48, 60 and 63). Say no to any one and it goes.</li>
<li><b>The shed opens in the dark</b> (shot 37) and its wide view is the reveal on "Red bikes." (shot 38). Every other place opens on a wide view.</li>
<li><b>Twelve shots are under 0.8 s.</b> They sit on the short lines ("No boat.", "By seven,", "At home,").</li>
<li><b>Nothing is built.</b> Sets, cast and look have not been checked in Roblox Studio; clothes and hair were picked from thumbnails.</li>
</ul>
{''.join(cards)}
<h2>The count, as the script printed it</h2>
<pre style="white-space:pre-wrap;font-size:13px;background:#fff;border-radius:10px;padding:10px">{e(chr(10).join(count))}</pre>
<p class="sub">Full table with lens heights, acting beats, faces and reference clips: shots.md in the same folder.</p>
</main></body></html>"""
open(OUT, "w", encoding="utf-8", newline="\n").write(page)
print(len(rows), "shots ->", OUT, f"({len(page) // 1024} KB), ends at {t:.1f} s")
