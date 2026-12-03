"""Test stills for video 4 (helmet, cardigan, windbreaker, riding). usage: python3 projects/bikes/tests.py -> projects/bikes/tests.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json")))
KEY = {"kind": "spot", "pos": [5, 9, 12], "target": [0, 3.5, 0], "color": "#ffe2c0", "intensity": 260, "angle": 20, "penumbra": 0.7}
def shot(sid, actors, cam, target, fov=40, frames=1, set_="cityStreet", look="DAY_FAIR", vfx=None):
    s = {"id": sid, "frames": frames, "set": set_, "look": look, "actors": actors, "lights": [KEY],
         "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off"}
    if vfx: s["vfx"] = vfx
    return s
shots = []
for k in ("me", "grandpa", "jax"):
    shots.append(shot(f"head_{k}", [{"character": k, "pos": [0, 0], "yaw": 15, "faces": [{"f": 0, "v": "happyArcs"}], "blink": False}], [0, 4.7, 6.5], [0, 4.1, 0], fov=34))
ride = lambda k, kind, col, path, **kw: {"character": k, "pos": path[0]["pos"], "path": path, "ride": {"kind": kind, "color": col}, "faces": [{"f": 0, "v": "happyArcs"}], "blink": False, **kw}
P = [{"f": 0, "pos": [-3, 0]}, {"f": 30, "pos": [3, 0]}]
shots.append(shot("ride_side", [ride("me", "bike", "#d8343a", P)], [0, 3.6, 14], [0, 2.8, 0], frames=30))
shots.append(shot("ride_34", [ride("me", "bike", "#d8343a", [{"f": 0, "pos": [0, -3]}, {"f": 30, "pos": [0, 3]}])], [7, 4.5, 9], [0, 3, 0], frames=30))
shots.append(shot("ride_bmx", [ride("jax", "bmx", "#e8742a", P)], [0, 3.6, 14], [0, 2.8, 0], frames=30))
shots.append(shot("ride_cruiser", [ride("grandpa", "cruiser", "#5a9ac8", [{"f": 0, "pos": [0, -3]}, {"f": 30, "pos": [0, 3]}])], [6, 4.2, 10], [0, 3, 0], frames=30))
json.dump({"shots": {"fps": 30, "width": 720, "height": 960, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "tests.json"), "w"))
print(len(shots), "shots")
