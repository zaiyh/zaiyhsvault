"""One sheet from the grey stills: .venv/Scripts/python.exe projects/pie/studio/grey_sheet.py"""
from PIL import Image, ImageDraw
n = ["s1", "s6", "s10", "s11", "s12", "s13", "s20", "s21", "s35"]; S = Image.new("RGB", (330 * 5, 587 * 2))
for i, x in enumerate(n): S.paste(Image.open(f"out/pie/grey/{x}.png").convert("RGB").resize((330, 587)), (i % 5 * 330, i // 5 * 587)); ImageDraw.Draw(S).text((i % 5 * 330 + 6, i // 5 * 587 + 6), x, fill="black")
S.save("out/pie/grey/sheet.png")
