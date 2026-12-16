"""Theo's angry face for the last shot of Shield Summon ("Yes.": angry, determined eyes; notes.md) + talk frames.
His anime face isn't a round-eyed line face, so emotion_faces.py can't find its eyes: this paints on Theo.png directly
(boxes measured on the 700 px texture). usage: python scripts/roblox/theo_angry.py -> assets/roblox/talkfaces/shield/Theo_angry*.png"""
import os
import numpy as np
from PIL import Image, ImageDraw
D = "assets/roblox/talkfaces/shield"
K = 4
base = Image.open(os.path.join(D, "Theo.png")).convert("RGBA")
W, H = base.size
skin = (233, 183, 147, 255)   # painted over his own brows/lids; the decal sits on the head's skin colour


def draw(mouth):
    im = base.resize((W * K, H * K), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    S = lambda pts: [(x * K, y * K) for x, y in pts]
    for sg in (1, -1):   # left eye (sg 1), right eye mirrored about x 350
        X = lambda x: x if sg == 1 else 700 - x
        # glaring upper lid: skin over the top of the eye, lower at the inner corner, then a heavy lid line
        d.polygon(S([(X(60), 150), (X(330), 150), (X(330), 312), (X(70), 268)]), fill=skin)   # covers his own brows too
        d.line(S([(X(78), 268), (X(200), 286), (X(310), 310)]), fill=(15, 10, 10, 255), width=11 * K, joint="curve")
        # brows: thick, dropping hard to the inner end
        d.polygon(S([(X(96), 180), (X(318), 270), (X(310), 290), (X(100), 200)]), fill=(15, 10, 10, 255))
    # mouth: clear his, then a scowl (0) or gritted, open (1, 2)
    d.rectangle(S([(270, 455), (430, 495)]), fill=skin)
    if mouth == 0:
        d.line(S([(282, 482), (310, 472), (390, 472), (418, 482)]), fill=(90, 40, 30, 255), width=5 * K, joint="curve")
    else:
        h = 10 if mouth == 1 else 20
        box = [(292, 470 - h / 2), (408, 470 + h / 2)]
        d.rounded_rectangle(S(box), radius=6 * K, fill=(60, 20, 20, 255))
        d.rectangle(S([(298, 470 - h / 2 + 2), (402, 470 - h / 2 + 2 + max(3, h * 0.35))]), fill=(245, 240, 235, 255))
    return im.resize((W, H), Image.LANCZOS)


draw(0).save(os.path.join(D, "Theo_angry.png"))
for i in range(3): draw(i).save(os.path.join(D, f"Theo_angry_talk_{i}.png"))
print("wrote Theo_angry + 3 talk frames")
