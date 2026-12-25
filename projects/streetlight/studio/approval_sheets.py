"""The three Wickham approval sheets (brief section 9) from the peek stills -> out/streetlight/send/.
The stills themselves are taken with peek2.py; the camera lines are in notes.md."""
from PIL import Image, ImageDraw, ImageFont
pk = "out/streetlight/peek/"
def font(n):
    try: return ImageFont.truetype("arialbd.ttf", n)
    except Exception: return ImageFont.load_default()
def sheet(out, cells, cols):
    ims = [Image.open(pk + n + ".jpg") for n, _ in cells]
    w, h = ims[0].size; rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (w * cols, h * rows), (14, 14, 18)); f = font(20)
    for i, (im, (n, lab)) in enumerate(zip(ims, cells)):
        c = im.copy(); d = ImageDraw.Draw(c); tw = d.textlength(lab, font=f)
        d.rectangle([0, 0, tw + 16, 30], fill=(0, 0, 0)); d.text((8, 4), lab, fill=(255, 255, 255), font=f)
        sh.paste(c, ((i % cols) * w, (i // cols) * h))
    sh.save("out/streetlight/send/" + out, quality=88); print(out, sh.size)
sheet("Wickham 8 - rows from above.jpg", [("R1_top", "From straight above"), ("R2_up", "Up the street, daytime check"), ("R3_up_night", "Up the street, night")], 3)
sheet("Wickham 9 - rows street views.jpg", [("R4_street", "Bottom of Lamp Street"), ("R5_mid", "Halfway up"), ("R6_h7", "The boy's house, no. 7"), ("R7_row", "Chapel Row"), ("R8_down", "Looking back down")], 5)
