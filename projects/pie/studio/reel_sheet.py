"""Check sheet of reel frames, all three per shot at true shape: reel_sheet.py <shots...> -> out/pie/reel_check.png"""
import sys
from PIL import Image, ImageDraw
k = sys.argv[1:]; C, w, h = 5, 124, 220; S = Image.new("RGB", (C * (3 * w + 8), -(-len(k) // C) * (h + 4)), "white")
for i, n in enumerate(k):
    for q in range(3): S.paste(Image.open(f"out/pie/reel/{n}_{q}.png").convert("RGB").resize((w - 2, h)), (i % C * (3 * w + 8) + q * w, i // C * (h + 4)))
    ImageDraw.Draw(S).text((i % C * (3 * w + 8) + 3, i // C * (h + 4) + 2), n, fill="white", stroke_width=2, stroke_fill="black")
S.save("out/pie/reel_check.png")
