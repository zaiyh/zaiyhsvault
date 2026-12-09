"""Calm faces from Roblox Face Kit 2 (zaiyh, liars-blue: the old decals read "too goofy for the story").
Face Kit 2's textures are single parts on the standard Roblox face layout: a pair of eyes OR a mouth (<Name>2_diff.png).
Each story face = one eyes part over one mouth part, written as assets/roblox/faces/kit2/<story face>.png; r6.face_decal
uses these for everyone except the mayor, who keeps the comic decals (zaiyh: "those are awesome").
  python scripts/roblox/make_kit_faces.py [<Face Kit 2 folder, to refresh assets/roblox/faces/kit2/parts>]"""
import os, shutil, sys
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "assets", "roblox", "faces", "kit2"); PARTS = os.path.join(OUT, "parts")

FACES = {   # story face name: (eyes, mouth), Face Kit 2 part names without "_diff.png"
    "neutralTalk": ("Dot4", "Neutral2"), "smug": ("Gru2", "Mean2"), "eyesClosedTalk": ("Closed2", "Happy52"),
    "proud": ("Ohwow2", "Happy52"), "grin": ("Dot4", "Happy32"), "embarrassed": ("Woah2", "Wiggly2"),
    "laugh": ("Hehe2", "D2"), "mischief": ("Wink2", "Mean2"), "happyArcs": ("Ohwow2", "Happy32"),
    "starstruck": ("Heart2", "Happy32"), "deadpan": ("Gru2", "Neutral32"), "determined": ("Angry2", "Neutral22"),
    "surprised": ("Normal2", "Ohmygod2"), "confused": ("Geo2", "Shrug2"), "heartbroken": ("Sorry2", "Sad22"),
    "cheeky": ("Wink2", "Happy52"), "bigHappy": ("Hehe2", "Happy32"), "awkward": ("Small2", "Wiggly2"),
    "blank": ("Small2", "Neutral2"), "dotSmile": ("Small2", "Happy52"), "sweatSmile": ("Sorry2", "Happy42"),
    "worried": ("Sorry2", "Sad2"), "hopeful": ("Normal2", "Happy52"), "excited": ("Normal2", "D22"),
    "squeeze": ("Regret2", "Neutral22"), "panicked": ("Dilated2", "Aaaaa2"), "terrified": ("Woah2", "Chub2"),
    "shocked": ("Small2", "Ohmygod2"), "mouthSmall": ("Dot4", "D4"), "gloomy": ("Tired2", "Sad22"),
    "angryFrown": ("Angry2", "Sad22"), "suspicious": ("Gru2", "Shrug2"), "thinking": ("Woop2", "Neutral2"),
    "triumphant": ("Ohwow2", "Teeth2"), "nervous": ("Sorry2", "Wiggly2"), "hollowShock": ("Small2", "D4"),
    "inLove": ("Heart2", "Happy52"), "sternTalk": ("Angry2", "Neutral22"), "stern": ("Angry2", "Neutral2"),
    "wink": ("Wink2", "Happy32"), "pout": ("Dot4", "Sad2"), "touched": ("Sorry2", "Happy52"),
    "holdingTears": ("Woah2", "Sad22"), "angryTalk": ("Bocchi2", "Chub2"), "fuming": ("Bocchi2", "Gruuuu2"),
    "relieved": ("Yup2", "Happy52"), "sleep": ("Closed2", "Neutral2"),
}

def main(kit=None):
    os.makedirs(PARTS, exist_ok=True)
    used = sorted({p for pair in FACES.values() for p in pair})
    if kit:   # copy only the parts the faces use into the vault (small PNGs), so the build does not depend on Documents
        for p in used: shutil.copyfile(os.path.join(kit, p + "_diff.png"), os.path.join(PARTS, p + ".png"))
    for name, (eyes, mouth) in FACES.items():
        # parts share one face layout at different resolutions (128/224/256): scale to 256 and stack without moving
        a, b = (Image.open(os.path.join(PARTS, p + ".png")).convert("RGBA").resize((256, 256), Image.LANCZOS) for p in (eyes, mouth))
        # eyes 14 px lower: this cast's fringes (the narrator's, Grandma's) hid the kit's eye line
        Image.alpha_composite(b, a.transform(a.size, Image.AFFINE, (1, 0, 0, 0, 1, -14))).save(os.path.join(OUT, name + ".png"))
    print(len(FACES), "faces from", len(used), "parts ->", OUT)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
