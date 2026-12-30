"""All 36 shots in order with their spoken lines -> renders/pie/Pie storyboard 1.jpg and 2.jpg. Uses the approved clip's frames (out/pie/v2h) for s1-s12 and take.py's sheets sb1, sb2 for the rest."""
import re, subprocess, sys; from pathlib import Path; from PIL import Image, ImageDraw, ImageFont
V = Path(__file__).resolve().parents[3]; raw, gr = V / "out/pie/sbraw", V / "out/pie/sbgr"; raw.mkdir(exist_ok=True, parents=True)
order = [f"s{i}" for i in range(13, 30)] + ["s29b"] + [f"s{i}" for i in range(30, 36)]; cells = []
for n, w, h in (("sb1", 300, 533), ("sb2", 400, 711)):
    im = Image.open(V / f"out/pie/look/{n}.jpg"); cells += [im.crop((x * w, y * h, x * w + w, y * h + h)) for y in range(im.height // h) for x in range(im.width // w)]
for i, c in enumerate(cells[:24]): c.save(raw / f"{i:04d}.jpg", quality=95)
subprocess.run([sys.executable, str(V / "projects/pie/studio/grade_clip.py"), str(raw), str(gr), "--soft", "2-5,7-8,10-17"], check=True)
cut = [int(l.split()[1]) for l in (V / "out/pie/v1_cuts.txt").read_text().splitlines() if l.strip()] + [386]
F = {f"s{i+1}": V / f"out/pie/v2h/{(cut[i] + cut[i+1]) // 2:04d}.jpg" for i in range(12)} | {n: next(gr.glob(f"{i:04d}.*")) for i, n in enumerate(order)}
line = {m[0]: m[1].strip() for m in re.findall(r"^\| (s\d+b?) \| (.*?) \|", (V / "projects/pie/shots.md").read_text(encoding="utf8"), re.M)}
f1, f2 = (ImageFont.truetype("arialbd.ttf", k) for k in (24, 19)); names = [f"s{i}" for i in range(1, 13)] + order
for pg in (0, 1):
    S = Image.new("RGB", (6 * 330 + 20, 3 * 690 + 20), (18, 18, 22)); d = ImageDraw.Draw(S)
    for k, n in enumerate(names[pg * 18:pg * 18 + 18]):
        x, y = 20 + k % 6 * 330, 20 + k // 6 * 690; im = Image.open(F[n]).convert("RGB"); S.paste(im.resize((310, 551), Image.LANCZOS), (x, y)); num = names.index(n) + 1; ok = num <= 12
        d.text((x, y + 556), f"{num}" + ("  approved" if ok else ""), font=f1, fill=(120, 220, 140) if ok else (255, 214, 120)); ln, yy = "", y + 586
        for wd in line.get(n, "").split() + [None]:
            if wd is None or d.textlength(ln + " " + wd, font=f2) > 305: d.text((x, yy), ln.strip(), font=f2, fill=(235, 235, 235)); yy += 24; ln = ""
            ln += " " + (wd or "")
    S.save(V / f"renders/pie/Pie storyboard {pg + 1}.jpg", quality=90)
