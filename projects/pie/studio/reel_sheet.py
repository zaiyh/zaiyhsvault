"""Contact sheet of reel frames, first and last frame per shot: reel_sheet.py [shots...] -> out/pie/reel_check.png"""
import glob, re, sys
from PIL import Image, ImageDraw
k = sys.argv[1:] or sorted({re.search(r"(s\d+b?)_", f)[1] for f in glob.glob("out/pie/reel/*.png")}, key=lambda x: (int(re.sub(r"\D", "", x)), x)); C, w, h = 9, 220, 196; S = Image.new("RGB", (C * w, -(-len(k) // C) * (h + 2)), "white")
for i, n in enumerate(k):
    for j, q in enumerate((0, 2)): S.paste(Image.open(f"out/pie/reel/{n}_{q}.png").convert("RGB").resize((109, h)), (i % C * w + j * 109, i // C * (h + 2)))
    ImageDraw.Draw(S).text((i % C * w + 3, i // C * (h + 2) + 2), n, fill="white", stroke_width=2, stroke_fill="black")
S.save("out/pie/reel_check.png")
