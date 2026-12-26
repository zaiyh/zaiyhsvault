"""Stage 2 look page: one page per video, from projects/<video>/studio/look.json and the sketches in out/<video>/look/.
usage: python scripts/look_page.py <video>     (from the vault root; needs Chrome for the picture)
Writes projects/<video>/look.md (for reading and searching) and projects/<video>/look.jpg (the page zaiyh sees).
Also prints how far each colour beat is from the one before it (CIELAB): under 12 needs a written reason ("why")."""
import base64, html, io, json, math, os, subprocess, sys, tempfile
from PIL import Image
v = sys.argv[1]; P = f"projects/{v}"; L = json.load(open(f"{P}/studio/look.json", encoding="utf-8")); e = html.escape
def lab(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    X = [sum(m * x for m, x in zip(r, c)) / w for r, w in (((.4124, .3576, .1805), .9505), ((.2126, .7152, .0722), 1), ((.0193, .1192, .9505), 1.089))]; f = [x ** (1 / 3) if x > .008856 else 7.787 * x + 16 / 116 for x in X]
    return 116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])
bad = 0
for a, b in zip(L["strip"], L["strip"][1:]):
    d = math.dist(lab(a["c"][0]), lab(b["c"][0])) * .6 + math.dist(lab(a["c"][1]), lab(b["c"][1])) * .4; ok = d >= 12 or b.get("why"); bad += not ok
    print(f"{a['n']} -> {b['n']}: {d:.0f}{'' if d >= 12 else '  close' + (': ' + b['why'] if b.get('why') else ', NO REASON')}")
def img(name, w):
    im = Image.open(f"out/{v}/look/{name}.png").convert("RGB"); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); b = io.BytesIO(); im.save(b, "JPEG", quality=90); return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
strip = "".join(f'<div class="b"><i style="background:{s["c"][0]};flex:6"></i><i style="background:{s["c"][1]};flex:3"></i><i style="background:{s["c"][2]};flex:1.3"></i><span><b>{e(s["n"])}</b>{e(s["s"])}</span></div>' for s in L["strip"])
mini = "".join(f'<div><i style="background:{s["c"][0]};flex:6"></i><i style="background:{s["c"][1]};flex:3"></i><i style="background:{s["c"][2]};flex:1.3"></i></div>' for s in L["strip"])
sig = "".join(f'<div class="s"><img src="{img(s["img"], 440)}"><h3>{e(s["t"])}</h3><p class="w">“{e(s["words"])}”</p><p>{e(s["say"])}</p></div>' for s in L["signature"])
sets = "".join(f'<div class="set"><h3>{e(s["n"])} <small>{e(s["shots"])}</small></h3><p><b>Whose:</b> {e(s["who"])}</p><p><b>Left behind:</b> {e(s["left"])}</p><p><b>Light:</b> {e(s["light"])}</p><p><b>Landmark:</b> {e(s["mark"])}</p><p><b>Against the last place:</b> {e(s["vs"])}</p><p><b>Person / behind them:</b> {e(s["value"])}</p></div>' for s in L["sets"])
cast = "".join(f"<li><b>{e(c[0])}:</b> {e(c[1])}</li>" for c in L["cast"])
hard = "".join(f'<tr><td><b>{e(h[0])}</b></td><td>{e(h[1])}</td><td><b>{e(h[2])}</b> {e(h[3])}</td><td>{e(h[4])}</td></tr>' for h in L["hard"])
notes = "".join(f"<li>{e(n)}</li>" for n in L["notes"])
page = f"""<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>{e(L['title'])}</title><style>
*{{box-sizing:border-box}} body{{margin:0;background:#f5f2ec;color:#1b1a18;font:25px/1.38 "Segoe UI",sans-serif}} main{{width:1440px;padding:44px 48px 50px}}
h1{{font-size:54px;margin:0;line-height:1.1}} .st{{font-size:36px;line-height:1.3;margin:16px 0 26px;max-width:1300px}} h2{{font-size:34px;margin:40px 0 14px}} h3{{font-size:29px;margin:12px 0 4px}} small{{font-size:22px;font-weight:400;color:#5d574d}} p{{margin:5px 0}}
.strip{{display:flex;gap:6px}} .b{{flex:1;display:flex;flex-direction:column;height:400px}} .b span{{height:124px;font-size:21px;line-height:1.25;padding-top:8px;color:#4c473e}} .b span b{{display:block;color:#1b1a18;font-size:23px}} .mini{{display:flex;gap:2px;width:240px;height:70px}} .mini div{{flex:1;display:flex;flex-direction:column}}
.row{{display:flex;gap:18px;align-items:center;margin-top:12px;font-size:22px;color:#4c473e}} .sig{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}} .sig img{{width:100%;display:block}} .w{{font-weight:600}} .line img{{width:100%;display:block}}
.sets{{display:grid;grid-template-columns:repeat({L.get('cols', 3)},1fr);gap:26px 30px;font-size:23px}} .set{{border-top:4px solid #1b1a18}} ul{{margin:8px 0;padding-left:30px}} li{{margin:6px 0}} .two{{columns:2;column-gap:40px}}
table{{border-collapse:collapse;width:100%;font-size:23px}} td,th{{text-align:left;vertical-align:top;padding:9px 14px 9px 0;border-top:1px solid #bdb5a6}} th{{border:0;font-size:22px;color:#4c473e}} td:first-child{{white-space:nowrap}} .acc{{display:inline-block;width:30px;height:30px;vertical-align:-6px;margin-right:10px;background:{L['accent_hex']}}}
</style><main><h1>{e(L['title'])}</h1><p class="st">{e(L['statement'])}</p>
<h2>Colour, start to end</h2><div class="strip">{strip}</div><div class="row"><div class="mini">{mini}</div><span>The same strip at thumb size</span></div><p style="margin-top:14px"><span class="acc"></span><b>One rule:</b> {e(L['accent'])}</p>
<h2>Three pictures to remember</h2><div class="sig">{sig}</div><p><small>Plain-block sketches. They test the idea, colour and framing. Roblox Studio makes the real pictures.</small></p>
<h2>The places</h2><div class="sets">{sets}</div>
<h2>The cast, readable as black shapes</h2><div class="line"><img src="{img('cast', 1340)}"><img src="{img('shapes', 1340)}"></div><ul class="two">{cast}</ul>
<h2>The hard shots, and how each one is staged</h2><table><tr><th>Shot</th><th>What is hard</th><th>Staging</th><th>Seen working in</th></tr>{hard}</table>
<h2>What the sketches changed or left open</h2><ul>{notes}</ul></main></html>"""
tmp = os.path.join(tempfile.gettempdir(), f"look_{v}"); os.makedirs(tmp, exist_ok=True); h = os.path.join(tmp, "look.html"); png = os.path.join(tmp, "look.png"); open(h, "w", encoding="utf-8").write(page)
chrome = next(p for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe") if os.path.exists(p))
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}\\profile", "--window-size=1440,7000", f"--screenshot={png}", "file:///" + h.replace("\\", "/")], check=True, capture_output=True, timeout=60)
im = Image.open(png).convert("RGB"); px = im.load(); y = im.height - 1
while y > 0 and all(px[x, y] == px[2, im.height - 1] for x in range(0, 1440, 6)): y -= 1
if y >= im.height - 2: sys.exit("page is longer than the screenshot")
im.crop((0, 0, 1440, y + 44)).save(f"{P}/look.jpg", quality=88)
md = [f"# {L['title']}", "", f"Stage 2 page (V2), {L['date']}. On paper only: no Studio work has happened. Built by `scripts/look_page.py` from `studio/look.json`; the picture version is [look.jpg](look.jpg).", "", f"**Look statement:** {L['statement']}", "", f"**Accent rule ({L['accent_hex']}):** {L['accent']}", "", "## Colour strip", "| beat | shots | main | support | accent | note |", "|---|---|---|---|---|---|"]
md += [f"| {s['n']} | {s['s']} | {s['c'][0]} | {s['c'][1]} | {s['c'][2]} | {s.get('why', '')} |" for s in L["strip"]] + ["", "## Three signature images"] + [f"- **{s['t']}** “{s['words']}”: {s['say']}" for s in L["signature"]] + ["", "## Sets"]
for s in L["sets"]: md += [f"### {s['n']} ({s['shots']})", f"- Whose: {s['who']}", f"- Left behind: {s['left']}", f"- Light: {s['light']}", f"- Landmark: {s['mark']}", f"- Against the set before: {s['vs']}", f"- Value plan (person / behind): {s['value']}"]
md += ["", "## Cast"] + [f"- **{c[0]}:** {c[1]}" for c in L["cast"]] + ["", "## Hard list", "| shot | hard | staging | how | reference |", "|---|---|---|---|---|"] + [f"| {' | '.join(h)} |" for h in L["hard"]] + ["", "## Changed or left open by the sketches"] + [f"- {n}" for n in L["notes"]] + [""]
open(f"{P}/look.md", "w", encoding="utf-8", newline="\n").write("\n".join(md)); print("wrote", f"{P}/look.md", f"{P}/look.jpg", Image.open(f"{P}/look.jpg").size, "close beats without a reason:", bad); sys.exit(bool(bad))
