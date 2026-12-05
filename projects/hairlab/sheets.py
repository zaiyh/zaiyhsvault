"""Hair pack 3 test sheets: each style front, three-quarter and back, in daylight.
usage: python3 projects/hairlab/sheets.py [girls|boys] -> projects/hairlab/sheets_<set>.json"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
which = sys.argv[1] if len(sys.argv) > 1 else "girls"
GIRLS = ["wavyLayers", "sideSwept", "curlyBun", "crimpLong", "softBob", "bangsLong"]
BOYS = ["twists", "animeMessy", "wolfMullet", "spikyAnime", "slickSoft", "middleWavy", "emoFringe"]
styles = GIRLS if which == "girls" else BOYS
skins = ["#8a5a3c", "#6b4430", "#a06a48", "#5a3826", "#c8946a", "#7a4e34", "#9a6444"]
tops = ["#e85a8a", "#6a4ab0", "#2f9a8a", "#e8a040", "#3a6ad0", "#d04a4a", "#4a8a3a"]
cast = {}
for i, s in enumerate(styles):
  cast[s] = {"skin": skins[i % len(skins)], "hair": {"style": s, "color": "#120e0d"},
             "outfit": {"torso": {"kind": "tee", "color": tops[i % len(tops)]}, "sleeves": {"color": tops[i % len(tops)], "length": 0.3},
                        "legs": {"color": "#3a3f4a", "style": "jeans", "shoes": "#f2efe8", "shoeStyle": "sneaker"}},
             "face": {"lashes": which == "girls", "brows": "soft"}}
def A(ch, x, z=0, yaw=0, face="neutralTalk"):
  return {"character": ch, "pos": [x, z], "yaw": yaw, "blink": False, "faces": [{"f": 0, "v": face}]}
def shot(sid, actors, cam, target, fov=30):
  return {"id": sid, "frames": 1, "set": "oldTown", "setParams": {"night": False}, "look": "DAY_FAIR", "actors": actors, "lights": [],
          "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off", "startAt": 0}
shots = []
for s in styles:  # one still per style: front, three-quarter, back, side by side
  acts = [A(s, -4.4, 10, 0, "happyArcs" if which == "girls" else "neutralTalk"), A(s, 0, 10, -40), A(s, 4.4, 10, 180)]
  shots.append(shot(s, acts, [0, 5.4, 26], [0, 4.6, 10], fov=30))
json.dump({"shots": {"fps": 30, "width": 1200, "height": 720, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, f"sheets_{which}.json"), "w"))
print(len(shots), "stills")
