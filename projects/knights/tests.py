"""Engine test stills for "knights": the tournament field, riding (mount), the noodle, lance, trumpet, snack table, pig pen,
mud burst. usage: python3 projects/knights/tests.py -> projects/knights/tests.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json")))
def shot(sid, actors, cam, target, fov=46, start=0, vfx=None, look="DAY_FAIR", setParams=None, crowds=None):
  s = {"id": sid, "frames": 1, "set": "tournament", "look": look, "actors": actors, "lights": [], "startAt": start,
       "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off",
       "lookOverrides": {"fog": {"color": "#d8e6f0", "density": 0.005}}}
  if vfx: s["vfx"] = vfx
  if setParams: s["setParams"] = setParams
  if crowds: s["crowds"] = crowds
  return s
F = lambda v: [{"f": 0, "v": v}]
STANDS = [{"palette": "medieval", "count": 40, "area": [-34, -17.6, -8, -17.2], "facing": 0, "mood": "cheer", "lift": 0.85},
          {"palette": "medieval", "count": 40, "area": [-34, -20.8, -8, -20.4], "facing": 0, "mood": "cheer", "lift": 2.45},
          {"palette": "medieval", "count": 30, "area": [-36, 14.5, 36, 16], "facing": 180, "mood": "cheer"}]
shots = [
  shot("wide", [{"character": "biscuit", "pos": [-22, 2], "yaw": 90, "faces": F("neutralTalk")},
                {"character": "theo", "pos": [-22, 2], "mount": {"actor": 0}, "faces": F("worried"), "prop": "item", "item": {"kind": "poolNoodle"}},
                {"character": "thunder", "pos": [24, -2], "yaw": -90, "faces": F("neutralTalk")},
                {"character": "bruno", "pos": [24, -2], "mount": {"actor": 2}, "faces": F("angryFrown"), "prop": "item", "item": {"kind": "lance", "color": "#b8202a"}}],
       [0, 16, 42], [0, 2, -6], fov=50, crowds=STANDS),
  shot("theo_rides", [{"character": "biscuit", "pos": [-22, 2], "yaw": 60, "faces": F("neutralTalk")},
                      {"character": "theo", "pos": [-22, 2], "mount": {"actor": 0}, "faces": F("worried"), "prop": "item", "item": {"kind": "poolNoodle"},
                       "clips": [{"clip": "handUpQuick", "at": 0}]}], [-14, 5.5, 12], [-22, 4.5, 2], fov=44, start=20),
  shot("bruno_rides", [{"character": "thunder", "pos": [10, -2], "yaw": -70, "faces": F("neutralTalk")},
                       {"character": "brunoshut", "pos": [10, -2], "mount": {"actor": 0}, "faces": F("angryFrown"), "prop": "item", "item": {"kind": "lance", "color": "#b8202a"}}],
       [-4, 6, 10], [10, 7, -2], fov=46),
  shot("snacks_pen", [{"character": "pig", "pos": [-44, 0], "yaw": 40, "faces": F("neutralTalk")}, {"character": "piglet", "pos": [-42, 3], "yaw": -30, "faces": F("neutralTalk")},
                      {"character": "brunomud", "pos": [-43.5, -1.5], "yaw": 90, "faces": F("dizzy"), "roll": 0}],
       [-24, 7, 20], [-36, 2, 3], fov=50, vfx=[{"type": "burst", "pos": [-43, 0.5, -1], "at": -6, "count": 30, "speed": 0.5, "color": "#4a3018"}]),
  shot("royal", [{"character": "king", "pos": [0, -19], "yaw": 0, "lift": [{"f": 0, "y": 3.2}], "faces": F("bigHappy")},
                 {"character": "herald", "pos": [-7, -9], "yaw": 30, "faces": F("neutralTalk"), "prop": "item", "item": {"kind": "trumpet"}},
                 {"character": "theo", "pos": [-3, -9], "yaw": 160, "faces": F("worried"), "prop": "item", "item": {"kind": "swimBag"}}],
       [-2, 6, 6], [0, 5, -16], fov=50, crowds=STANDS),
]
json.dump({"shots": {"fps": 30, "width": 720, "height": 960, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "tests.json"), "w"))
print(len(shots), "test shots")
