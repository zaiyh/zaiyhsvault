"""Engine test stills for "mirror": mirrors with real reflections, a reflection one second ahead, a sheet over a
mirror, a puddle, Bea crawling, the dive. usage: python3 projects/mirror/tests.py -> projects/mirror/tests.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json")))
DAY = "DAY_FAIR"
def shot(sid, actors, cam, target, fov=44, frames=1, set_="livingRoom", look=DAY, vfx=None, lights=None, start=0, setParams=None):
  s = {"id": sid, "frames": frames, "set": set_, "look": look, "actors": actors, "lights": lights or [],
       "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off", "startAt": start}
  if vfx: s["vfx"] = vfx
  if setParams: s["setParams"] = setParams
  return s
F = lambda v: [{"f": 0, "v": v}]
# Dex stands still (not seen in mirrors); his reflection copies him 30 frames ahead and waves first
def dex_and_reflection(pos, yaw, rclips, dface="neutralTalk", rface="happyArcs", dclips=()):
  return [{"character": "dex", "pos": pos, "yaw": yaw, "blink": False, "inMirror": False, "faces": F(dface), "clips": [{"clip": c, "at": 0} for c in dclips]},
          {"character": "dex", "pos": pos, "blink": False, "mirrorOnly": True, "faces": F(rface), "follow": {"actor": 0, "lag": -30, "mimic": True},
           "clips": [{"clip": c, "at": 0} for c in rclips]}]
HALL = {"type": "mirrors", "items": [{"pos": [6, 5.2, -13.7], "size": [4, 6]}], "backdrops": [{"pos": [0, 7.5, 12], "size": [40, 15], "color": "#e8d8c0"}]}
shots = [
  # 1 hall mirror: Dex looks in, his reflection is already waving
  shot("wave_first", dex_and_reflection([6, -6], 180, ["wave"], dface="shocked"), [9.5, 6.2, 3], [6, 5, -12], start=12, vfx=[HALL]),
  # 2 the same from the side: the mirror on the wall, the reflection inside it, Dex in front
  shot("wave_side", dex_and_reflection([6, -9], 180, ["wave"], dface="shocked"), [-4, 6, -4], [6, 4.5, -12], fov=50, start=12, vfx=[HALL]),
  # 3 covered with a sheet
  shot("sheet", [{"character": "dex", "pos": [2, -7], "yaw": 160, "faces": F("determined"), "blink": False}], [-2, 6, 4], [5, 4.5, -12], start=0,
       vfx=[{"type": "mirrors", "items": [{"pos": [6, 5.2, -13.7], "size": [4, 6], "sheet": {"color": "#e8e2d4"}}]}]),
  # 4 a puddle on the street: the reflection pointing
  shot("puddle", dex_and_reflection([0, 2], 0, ["pointSide"], dface="worried", rface="determined"), [1.5, 5.5, 8.5], [0, 0, 1.5], fov=46, set_="oldTown", start=12,
       vfx=[{"type": "mirrors", "items": [{"pos": [0.6, 0.06, 4.2], "size": [5, 3.4], "rotX": -90, "kind": "puddle"}]}], setParams={"night": False, "wet": 0.3}),
  # 5 the lunch lady's glasses: a big lens close-up with the crying reflection
  shot("crying", dex_and_reflection([0, 2], 0, ["cry"], dface="worried", rface="sobbing"), [0.4, 4.6, 6.2], [0, 4.4, 0], fov=38, set_="oldTown", start=12,
       vfx=[{"type": "mirrors", "items": [{"pos": [0, 4.6, 4.4], "size": [1.6, 1.2], "rotY": 180, "kind": "lens"}]}], setParams={"night": False}),
  # 6 Bea crawling, three lifts to check hands and toes on the floor
  shot("bea", [{"character": "bea", "pos": [-2, 0], "yaw": 90, "scale": 0.5, "faces": F("happyArcs"), "blink": False, "clips": [{"clip": "crawl", "at": 0}]},
               {"character": "bea", "pos": [2, 0], "yaw": 90, "scale": 0.5, "faces": F("happyArcs"), "blink": False, "clips": [{"clip": "crawl", "at": 0}]}],
       [0, 2.2, 8], [0, 1.0, 0], fov=40, start=6),
  # 7 the dive, at three moments
  shot("dive", [{"character": "dex", "pos": [-6, 0], "yaw": 90, "faces": F("determined"), "blink": False, "clips": [{"clip": "diveCatch", "at": 0}]}],
       [0, 4, 16], [-2, 3, 0], fov=44, start=10),
  shot("dive2", [{"character": "dex", "pos": [-6, 0], "yaw": 90, "faces": F("determined"), "blink": False, "clips": [{"clip": "diveCatch", "at": 0}]}],
       [0, 4, 16], [-2, 3, 0], fov=44, start=20),
  # 8 grandma and her reflection smiling first
  shot("grandma", [{"character": "grandma", "pos": [6, -8], "yaw": 180, "blink": False, "inMirror": False, "faces": F("neutralTalk")},
                   {"character": "grandma", "pos": [6, -8], "blink": False, "mirrorOnly": True, "faces": F("bigHappy"), "follow": {"actor": 0, "lag": -30, "mimic": True}}],
       [8.6, 5.8, -1], [6, 5, -12], fov=44, vfx=[HALL], look="INTERIOR_CANDLE", setParams={"night": True}),
]
json.dump({"shots": {"fps": 30, "width": 720, "height": 960, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "tests.json"), "w"))
print(len(shots), "test shots")
