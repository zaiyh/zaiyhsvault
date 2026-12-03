import json, sys
sys.path.insert(0, 'projects/sit-test')
from furniture import chair, throne, chandelier
HALL = {"table": None, "chairs": [], "floorStyle": "flagstone", "tileBand": None, "stoneBand": None,
        "wall": "#9a9286", "wallDark": "#7e776c", "mortar": "#5a544c", "brickRows": 10, "brickRepeat": 7,
        "ceiling": "#8a8276", "beams": {"spacing": 6, "color": "#5a3c24", "depth": 0.9},
        "window": {"glow": 0.9}}
items = throne(0, -4, owner="king") + chair(6.5, -4, yaw=-15, owner="tasterHat") \
      + chandelier(-5, -2) + chandelier(5, -2) + chandelier(0, 5)
actors = [
 {"character": "king", "pos": [0, -4], "yaw": 0, "clips": [{"clip": "sit", "at": 0}], "faces": [{"f": 0, "v": "happyArcs"}]},
 {"character": "tasterHat", "pos": [6.5, -4], "yaw": -15, "clips": [{"clip": "sitLap", "at": 0}], "faces": [{"f": 0, "v": "bigHappy"}]},
 {"character": "guard", "pos": [-7, -4.5], "yaw": 10, "faces": [{"f": 0, "v": "neutralTalk"}]},
 {"character": "nephew", "pos": [-4.6, 1.5], "yaw": 30, "faces": [{"f": 0, "v": "smug"}]},
]
def shot(i, cue, cam):
    return {"id": i, "cue": cue, "set": "kitchen", "look": "INTERIOR_NEUTRAL", "setParams": HALL, "actors": actors,
            "vfx": [{"type": "props", "items": items}], "camera": {"fov": 47, "keys": cam},
            "shadow": {"focus": [0, 0, -3], "extent": 24}}
s = {"audio": "audio/x.wav", "names": [], "sfx": [], "shots": [
  shot("wide", 0, [{"u": 0, "pos": [0, 7, 25], "target": [0, 4, -4]}, {"u": 1, "pos": [0, 6.8, 24], "target": [0, 4, -4]}]),
  shot("close", 8, [{"u": 0, "pos": [2.5, 5.2, 5.5], "target": [0, 4.2, -4]}, {"u": 1, "pos": [2.5, 5.2, 5.2], "target": [0, 4.2, -4]}]),
  shot("side", 16, [{"u": 0, "pos": [16, 6, 8], "target": [2, 3, -3]}, {"u": 1, "pos": [16, 6, 8], "target": [2, 3, -3]}])]}
json.dump(s, open('projects/sit-test/story.json', 'w'), indent=1)
