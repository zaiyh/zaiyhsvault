"""Drive tests for video 5. usage: python3 projects/cars/tests.py -> projects/cars/tests.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json")))
KEY = {"kind": "spot", "pos": [5, 9, 12], "target": [0, 3.5, 0], "color": "#ffe2c0", "intensity": 260, "angle": 20, "penumbra": 0.7}
def shot(sid, actors, cam, target, fov=40, frames=1, set_="cityStreet", look="DAY_FAIR", vfx=None, sp=None):
    s = {"id": sid, "frames": frames, "set": set_, "look": look, "actors": actors, "lights": [KEY],
         "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off"}
    if vfx: s["vfx"] = vfx
    if sp: s["setParams"] = sp
    return s
def drv(k, kind, col, path, face="grin", **d):
    return {"character": k, "pos": path[0]["pos"], "path": path, "drive": {"kind": kind, "color": col, **d}, "faces": [{"f": 0, "v": face}], "blink": False}
P = [{"f": 0, "pos": [-2, 0]}, {"f": 30, "pos": [2, 0]}]
shots = [
  shot("shoebox", [drv("me", "kidCar", "#e8403a", P, color2="#f2f2ee", scale=0.45, legs=100)], [4, 3.4, 9], [0, 2.4, 0], frames=30),
  shot("normal34", [drv("dad", "kidTruck", "#3a7ac8", [{"f": 0, "pos": [0, -3]}, {"f": 30, "pos": [0, 3]}], color2="#f2f2ee", scale=1.2,
        cargo=[{"kind": "sofa", "on": "trunk", "scale": 0.8}, {"kind": "floorLamp", "on": "trunk", "pos": [1.6, 0.9, -0.6]}, {"kind": "bags", "on": "hood", "scale": 0.8}])], [10, 6, 12], [0, 3, 0], frames=30),
  shot("dexbus", [drv("dex", "kidRacer", "#7ad83a", [{"f": 0, "pos": [-6, 0]}, {"f": 30, "pos": [6, 0]}], color2="#1a1a1a", len=20, face="cheeky")], [0, 5, 24], [0, 2.5, 0], frames=30),
  shot("bridge_night", [drv("me", "kidCar", "#e8403a", P, color2="#f2f2ee", scale=0.45, legs=100, lights=True)], [6, 5, 16], [0, 3, -4], fov=48, set_="bridge", look="NIGHT_MOODY", sp={"night": True},
       vfx=[{"type": "objects", "items": [{"kind": "kidTruck", "pos": [-14, 0, -8], "yaw": 90, "scale": 2.2, "color": "#3a7ac8", "lights": True, "cargo": [{"kind": "sofa", "on": "trunk"}]}]}]),
  shot("market", [], [0, 6, 22], [0, 4, -10], fov=48, set_="cityStreet", look="NIGHT_MOODY", sp={"night": True, "market": True}),
  shot("doctor", [{"character": "doctor", "pos": [-3, 0], "faces": [{"f": 0, "v": "dotSmile"}]}, {"character": "mayor", "pos": [3, 0], "faces": [{"f": 0, "v": "smile"}]}], [0, 4.5, 11], [0, 3.6, 0], fov=40),
]
json.dump({"shots": {"fps": 30, "width": 720, "height": 960, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "tests.json"), "w"))
print(len(shots), "shots")
