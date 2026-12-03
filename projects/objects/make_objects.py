"""Object pack preview: food on a table, each car on the street, bicycles in the park. usage: python3 projects/objects/make_objects.py -> objects.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "..", "wardrobe2", "cast.json")))
def shot(sid, s, look, items, cam, target, fov=45, actors=None, night=False, lights=None):
    d = {"id": sid, "frames": 1, "set": s, "setParams": {"night": night}, "look": look, "actors": actors or [],
         "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off", "vfx": [{"type": "objects", "items": items}]}
    if lights: d["lights"] = lights
    return d
def act(ch, x, z, yaw=0, face="happyArcs", **k): return {"character": ch, "pos": [x, z], "yaw": yaw, "faces": [{"f": 0, "v": face}], "blink": False, **k}
T = 2.85
table = {"kind": "table", "pos": [0, 0, 0], "color2": "#d84a4a"}
F = lambda k, x, z, **o: {"kind": k, "pos": [x, T, z], **o}
shots = []
shots.append(shot("food_1", "livingRoom", "INTERIOR_NEUTRAL", [table, F("pizza", -2.3, -0.7), F("cake", 0, -0.75), F("pancakes", 2.25, -0.7),
    F("donut", -2.5, 0.85), F("burger", -1.25, 0.85), F("fries", 0, 0.85), F("hotdog", 1.25, 0.85, yaw=70), F("apple", 2.5, 0.85)], [0, 5.9, 5.6], [0, 3.0, -0.1], fov=44))
shots.append(shot("food_2", "livingRoom", "INTERIOR_NEUTRAL", [table, F("noodles", -2.2, -0.7), F("sushi", -0.1, -0.7), F("milkshake", 1.6, -0.75), F("iceCream", 2.6, -0.75),
    F("pizzaSlice", -2.5, 0.75, yaw=20), F("cupcake", -1.25, 0.85), F("taco", 0, 0.85, yaw=10), F("sandwich", 1.25, 0.85), F("watermelon", 2.55, 0.8, yaw=-10)], [0, 5.9, 5.6], [0, 3.0, -0.1], fov=44))
shots.append(shot("food_held", "park", "DAY_FAIR", [], [0, 4.4, 10], [0, 3.0, 0], fov=40,
    actors=[act("sundress", -2.3, 0, 20, prop="item", item={"kind": "iceCream", "color": "#9ad8a0"}), act("jerseyPlayer", 2.3, 0, -20, "grin", prop="item", item={"kind": "burger"})]))
CARS = [("sedan", 1, {}), ("hatchback", 0.9, {}), ("sportsCar", 1, {}), ("pickup", 1.05, {}), ("suv", 1.05, {}), ("taxi", 1, {}), ("police", 1, {}),
        ("van", 1.05, {}), ("schoolBus", 1.75, {}), ("iceCreamTruck", 1.15, {})]
for k, d, o in CARS:
    shots.append(shot(f"car_{k}", "cityStreet", "DAY_FAIR", [{"kind": k, "pos": [0, -0.3, -11], "yaw": -35, **o}], [9 * d, 4.2 * d, -11 + 13 * d], [0, 2.0 * d, -11], fov=42))
shots.append(shot("car_police_night", "cityStreet", "NIGHT_MOODY", [{"kind": "police", "pos": [0, -0.3, -9], "yaw": -35, "lights": True},
    {"kind": "taxi", "pos": [0, -0.3, -14.5], "yaw": -90, "lights": True, "keys": [{"f": -60, "pos": [40, -0.3, -14.5]}, {"f": 20, "pos": [-40, -0.3, -14.5]}]}], [8, 4.6, 3], [0, 2.0, -11], fov=46, night=True))
BIKES = [("bike", "bmx"), ("cruiser", "kidsBike"), ("tandem", None), ("tricycle", None)]
for a, b in BIKES:
    items = [{"kind": a, "pos": [-3.0 if b else 0, 0, 0], "yaw": 90}] + ([{"kind": b, "pos": [3.0, 0, 0], "yaw": 90}] if b else [])
    shots.append(shot(f"bikes_{a}", "park", "DAY_FAIR", items, [0, 3.2, 11], [0, 1.9, 0], fov=42, actors=[act("trackStar", 0 if b else 3.6, -3.2, 0)]))
json.dump({"shots": {"fps": 30, "width": 720, "height": 540, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "objects.json"), "w"))
print(len(shots), "shots")
