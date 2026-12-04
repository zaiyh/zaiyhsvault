"""Motion test for video 5: fluid poses, idle life, crowds that move, leaves, a car that grows, a car that zooms past.
usage: python3 projects/cars/motiontest.py -> projects/cars/motiontest.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json")))
KEY = {"kind": "spot", "pos": [5, 9, 12], "target": [0, 3.5, 0], "color": "#ffe2c0", "intensity": 260, "angle": 20, "penumbra": 0.7}
WARM = {"kind": "spot", "pos": [-6, 8, 10], "target": [0, 3.5, 0], "color": "#ffc890", "intensity": 220, "angle": 24, "penumbra": 0.8}
N = 60
shots = [
 {"id": "grow", "frames": N, "set": "cityStreet", "look": "DAY_FAIR", "lights": [KEY],
  "actors": [{"character": "dad", "pos": [-8, 1], "path": [{"f": 0, "pos": [-8, 1]}, {"f": N, "pos": [4, 1]}],
              "drive": {"kind": "kidTruck", "color": "#3a7ac8", "color2": "#f2f2ee", "scale": [{"f": 0, "v": 1.0}, {"f": 45, "v": 1.7}],
                        "cargo": [{"kind": "bags", "on": "trunk", "scale": 0.8}, {"kind": "tvBox", "on": "hood", "scale": 0.7}]},
              "faces": [{"f": 0, "v": "grin"}, {"f": 30, "v": "starstruck"}]}],
  "crowds": [{"palette": "town", "count": 18, "area": [-34, -24, 34, -20], "facing": 0, "mood": "calm", "seed": 3, "walk": 0.5, "walkDir": 90, "bothWays": True}],
  "vfx": [{"type": "leaves", "area": [-16, 0, -14, 16, 14, 10], "count": 60},
          {"type": "objects", "items": [{"kind": "taxi", "pos": [40, 0, -12], "keys": [{"f": 0, "pos": [40, -12]}, {"f": N, "pos": [-30, -12]}]}]}],
  "camera": {"fov": 46, "keys": [{"f": 0, "pos": [6, 4.5, 20], "target": [-6, 3.8, 0]}, {"f": N, "pos": [14, 7, 22], "target": [3, 5, 0], "ease": "easeInOutSine"}], "handheld": {"ampDeg": 0.35}},
  "cine": {"dof": {"target": 0, "aperture": 0.0007}}},
 {"id": "zoompast", "frames": N, "set": "bridge", "setParams": {"night": True}, "look": "NIGHT_MOODY", "lights": [WARM],
  "actors": [{"character": "me", "pos": [-30, 1], "path": [{"f": 0, "pos": [-30, 1]}, {"f": N, "pos": [26, 1]}],
              "drive": {"kind": "kidCar", "color": "#e8403a", "color2": "#f2f2ee", "scale": 0.45, "legs": 100, "lights": True}, "faces": [{"f": 0, "v": "determined"}]}],
  "vfx": [{"type": "objects", "items": [
            {"kind": "kidTruck", "pos": [-6, 0, -7], "yaw": 90, "scale": 2.3, "color": "#3a7ac8", "lights": True, "cargo": [{"kind": "sofa", "on": "trunk"}]},
            {"kind": "kidRacer", "pos": [14, 0, -8], "yaw": -90, "scale": 2.0, "len": 14, "color": "#7ad83a", "color2": "#1a1a1a", "lights": True}]},
          {"type": "motes", "area": [-14, 0, -20, 14, 12, 12], "count": 160, "color": "#ffd8a0", "size": 0.12}],
  "camera": {"fov": 44, "keys": [{"f": 0, "pos": [4, 2.2, 6.5], "target": [-14, 2.0, 0]}, {"f": 30, "pos": [3.5, 2.3, 6.5], "target": [1, 2.0, 0], "ease": "easeInOutSine"}, {"f": N, "pos": [3, 2.6, 6.5], "target": [18, 2.2, -1], "ease": "easeInOutSine"}], "handheld": {"ampDeg": 0.5}},
  "cine": {"dof": {"target": 0, "aperture": 0.0009}}},
 {"id": "market", "frames": N, "set": "cityStreet", "setParams": {"night": True, "market": True}, "look": "NIGHT_MOODY", "lights": [WARM],
  "actors": [{"character": "grandma", "pos": [-2.5, 2], "yaw": 20, "faces": [{"f": 0, "v": "dotSmile"}, {"f": 24, "v": "proud"}], "clips": [{"clip": "pointUp", "at": 20}], "talk": [[20, 40]]},
             {"character": "me", "pos": [3, 3], "yaw": -25, "faces": [{"f": 0, "v": "neutralTalk"}, {"f": 30, "v": "surprised"}]}],
  "crowds": [{"palette": "town", "count": 22, "area": [-30, -6, 30, -2], "facing": 0, "mood": "happy", "seed": 5, "walk": 0.35, "walkDir": 90, "bothWays": True}],
  "vfx": [{"type": "motes", "area": [-12, 2, -10, 12, 12, 8], "count": 120, "color": "#ffd090", "size": 0.1}],
  "camera": {"fov": 42, "keys": [{"f": 0, "pos": [-2, 4.6, 16], "target": [0, 4, 0]}, {"f": N, "pos": [1.5, 4.4, 12], "target": [0.5, 4.1, 0], "ease": "easeInOutSine"}], "handheld": {"ampDeg": 0.3}},
  "cine": {"dof": {"target": 0, "aperture": 0.0010, "pulls": [{"f": 26, "target": 1}]}}},
]
json.dump({"shots": {"fps": 30, "width": 540, "height": 720, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "motiontest.json"), "w"))
print(len(shots), "shots")
