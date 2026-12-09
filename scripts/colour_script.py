"""Draw a film's colour script (rows of swatches) as an SVG, from the palette table of an art bible.
usage: python colour_script.py <art-bible.md> <out.svg>
Reads the '## 5.' table: each row's act, beat and its hex codes (`#rrggbb`)."""
import re, sys
from html import escape

md = open(sys.argv[1], encoding="utf-8").read()
sec = md.split("## 5.")[1].split("\n## ")[0]
rows = []
for line in sec.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    hexes = re.findall(r"#[0-9a-fA-F]{6}", line)
    if len(cells) >= 4 and hexes: rows.append((f"Act {cells[0]} · {cells[1]}", hexes))
assert rows, "no palette rows found"
W, RH, LW = 1200, 70, 400
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{RH * len(rows) + 50}" font-family="Arial, sans-serif">',
       f'<rect width="100%" height="100%" fill="#16161a"/>',
       '<text x="16" y="32" fill="#f0e6d0" font-size="22" font-weight="bold">Grandma Blueberry: colour script</text>']
for i, (label, hexes) in enumerate(rows):
    y = 50 + i * RH; sw = (W - LW - 16) / len(hexes)
    out.append(f'<text x="16" y="{y + RH / 2 + 6}" fill="#e8e8e8" font-size="17">{escape(label)}</text>')
    for j, h in enumerate(hexes):
        out.append(f'<rect x="{LW + j * sw:.1f}" y="{y + 6}" width="{sw - 6:.1f}" height="{RH - 12}" rx="6" fill="{h}"/>')
out.append("</svg>")
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(out)); print("wrote", sys.argv[2], len(rows), "rows")
