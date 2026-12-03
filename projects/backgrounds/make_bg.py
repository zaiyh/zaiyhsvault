"""Background pack preview: each new set with two actors, day and night. usage: python3 projects/backgrounds/make_bg.py -> bg.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "..", "wardrobe2", "cast.json")))
INTERIOR = {"classroom", "bedroom", "livingRoom", "library"}
SETS = [("classroom", False), ("bedroom", False), ("livingRoom", False), ("library", False), ("forestPath", False), ("beach", False), ("cityStreet", False), ("park", False),
        ("bedroom", True), ("livingRoom", True), ("library", True), ("cityStreet", True), ("park", True)]
PAIR = [("streetBomber", "sundress"), ("schoolBlazer", "jerseyPlayer"), ("dapper", "labScientist"), ("adventurer", "chef"), ("trackStar", "ranchDenim")]
shots = []
for i, (s, night) in enumerate(SETS):
    a, b = PAIR[i % len(PAIR)]
    look = ("INTERIOR_CANDLE" if night else "INTERIOR_NEUTRAL") if s in INTERIOR else ("NIGHT_MOODY" if night else "DAY_FAIR")
    cam = [0, 7.5, 24] if s in INTERIOR else [0, 8, 26]
    shots.append({"id": f"{s}_{'night' if night else 'day'}", "frames": 1, "set": s, "setParams": {"night": night}, "look": look,
                  "actors": [{"character": a, "pos": [-2.6, 0], "yaw": 20, "faces": [{"f": 0, "v": "happyArcs"}], "blink": False},
                             {"character": b, "pos": [2.6, 0], "yaw": -20, "faces": [{"f": 0, "v": "grin"}], "blink": False}],
                  "camera": {"fov": 50, "keys": [{"f": 0, "pos": cam, "target": [0, 5.5, -6]}]}, "motionBlur": "off"})
json.dump({"shots": {"fps": 30, "width": 540, "height": 720, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "bg.json"), "w"))
print(len(shots), "shots")
