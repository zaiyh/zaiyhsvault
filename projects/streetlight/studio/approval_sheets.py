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
sheet("Wickham 1 - from above.jpg", [("A1_overview_night", "Night"), ("A2_overview_day", "Daytime check")], 2)
sheet("Wickham 2 - street views.jpg", [("B1_lane_up", "Up the lane"), ("B2_lane_down", "Down the lane"), ("C_house7", "The boy's house, no. 7"), ("D_alley", "Ash Alley")], 4)
sheet("Wickham 3 - more views.jpg", [("E_between", "Between no. 5 and no. 7"), ("F_day_lane", "Daytime check"), ("G1_market", "Market, bakery shut"), ("G2_works", "Lamplighter's works")], 4)
