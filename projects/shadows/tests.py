"""Engine test stills for "shadows" (living shadows, the Dark, street lamps, the bent-brim hat).
usage: python3 projects/shadows/tests.py -> projects/shadows/tests.json"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = {
  "dex": {"skin": "#c8946a", "hair": {"style": "messy", "color": "#3a2418"},
          "outfit": {"torso": {"kind": "hoodie", "color": "#2f6fb0"}, "legs": {"color": "#3a3f4a", "shoes": "#e8e4da"}}},
  "dad": {"skin": "#c8946a", "hair": {"style": "bentBrimHat", "color": "#6a5a48"},
          "outfit": {"torso": {"kind": "tee", "color": "#7a8a6a"}, "legs": {"color": "#40362c", "shoes": "#2a221c"}}},
}
NIGHT = "NIGHT_MOODY"
WARM = {"kind": "spot", "pos": [3, 10, 8], "target": [0, 3.5, 0], "color": "#ffc890", "intensity": 220, "angle": 24, "penumbra": 0.7}
def shot(sid, actors, cam, target, fov=44, frames=1, set_="cityStreet", look=NIGHT, vfx=None, lights=None, start=0):
  s = {"id": sid, "frames": frames, "set": set_, "look": look, "actors": actors, "lights": lights if lights is not None else [WARM],
       "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off", "startAt": start}
  if vfx: s["vfx"] = vfx
  return s
LAMP = lambda *lamps, **kw: {"type": "streetLamps", "lamps": list(lamps), **kw}
dex = lambda **kw: {"character": "dex", "pos": [0, 0], "yaw": 20, "blink": False, **kw}
shadow = lambda **kw: {"character": "dex", "pos": [0, 0], "blink": False, "silhouette": {}, **kw}
shots = [
  # 1 the hook: Dex under a lamp, his standing shadow cowering behind his heels, peeking out
  shot("hook", [dex(faces=[{"f": 0, "v": "worried"}]),
               shadow(follow={"actor": 0, "offset": [0.9, -2.2]}, clips=[{"clip": "cower", "at": 0}, {"clip": "peek", "at": 0}], faces=[{"f": 0, "v": "shocked"}], look=[-0.02, 0])],
       [5.5, 3.6, 9.5], [0, 3, -0.6], vfx=[LAMP({"pos": [-3.5, 1.5], "yaw": 90})]),
  # 2 flat: a long shadow on the ground behind him, eyes up
  shot("flat", [dex(faces=[{"f": 0, "v": "neutralTalk"}]),
               shadow(follow={"actor": 0}, silhouette={"flat": True, "stretch": 1.8}, clips=[{"clip": "cower", "at": 0}], faces=[{"f": 0, "v": "shocked"}])],
       [4, 11, 6], [0, 0, -3], vfx=[LAMP({"pos": [0, 4.5], "yaw": 180})]),
  # 3 Dad's hat, and Dad's shadow with the same hat holding hands with Dex's shadow
  shot("hats", [{"character": "dad", "pos": [-2.4, 0], "yaw": 15, "faces": [{"f": 0, "v": "neutralTalk"}], "blink": False},
                {"character": "dad", "pos": [1.6, -1], "yaw": -10, "silhouette": {}, "faces": [{"f": 0, "v": "happyArcs"}], "blink": False, "clips": [{"clip": "reachForward", "at": 0}]},
                {"character": "dex", "pos": [4.2, -1], "yaw": -25, "silhouette": {}, "faces": [{"f": 0, "v": "happyArcs"}], "blink": False}],
       [0.8, 4.2, 15], [0.8, 3.2, 0]),
  # 4 the Dark coming down the street, eyes inside, lamps going out
  shot("dark_wide", [dex(pos=[0, 8], yaw=180, faces=[{"f": 0, "v": "shocked"}])],
       [3, 4, 18], [0, 9, -20], fov=50, frames=40, start=30,
       vfx=[{"type": "theDark", "pos": [0, -40], "advance": [{"f": 0, "v": 0}, {"f": 40, "v": 6}], "eyes": 30},
            LAMP({"pos": [-6, 0], "yaw": 90, "outAt": 10}, {"pos": [6, -12], "yaw": -90, "outAt": 0}, {"pos": [-6, -24], "yaw": 90, "outAt": 0})]),
  # 5 it leans down over Dad
  shot("dark_lean", [{"character": "dad", "pos": [0, 0], "yaw": 180, "faces": [{"f": 0, "v": "determined"}], "blink": False}],
       [4, 2.2, 12], [0, 8, -6], fov=55, vfx=[{"type": "theDark", "pos": [0, -14], "lean": 0.8, "eyes": 12}]),
  # 6 it comes apart: runners
  shot("dark_apart", [], [0, 6, 30], [0, 6, -10], fov=55, vfx=[{"type": "theDark", "pos": [0, -16], "apart": 0.45}]),
]
json.dump({"shots": {"fps": 30, "width": 720, "height": 960, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "tests.json"), "w"))
print(len(shots), "shots")

# --- round 2 (2026-12-04): the new oldTown set and hat close-ups
dad = lambda **kw: {"character": "dad", "pos": [0, 0], "blink": False, "faces": [{"f": 0, "v": "neutralTalk"}], **kw}
OT = {"night": True}
shots2 = [
  shot("hat_front", [dad(yaw=0)], [0, 4.7, 6], [0, 4.4, 0], fov=34, set_="oldTown", lights=[WARM]),
  shot("hat_34", [dad(yaw=35)], [0, 5.2, 6], [0, 4.4, 0], fov=34, set_="oldTown", lights=[WARM]),
  shot("hat_side", [dad(yaw=90)], [0, 4.6, 6], [0, 4.4, 0], fov=34, set_="oldTown", lights=[WARM]),
  shot("town_night", [dex(faces=[{"f": 0, "v": "worried"}]), shadow(follow={"actor": 0, "offset": [0.9, -2.2]}, clips=[{"clip": "cower", "at": 0}], faces=[{"f": 0, "v": "shocked"}])],
       [6, 4.5, 16], [0, 6, -10], fov=50, set_="oldTown",
       vfx=[LAMP({"pos": [-6, -3], "yaw": 180}, {"pos": [16, -3], "yaw": 180}, {"pos": [-30, -3], "yaw": 180}, {"pos": [20, -19.5], "yaw": 0})], lights=[]),
  shot("town_day", [dex(faces=[{"f": 0, "v": "neutralTalk"}])], [10, 6, 18], [0, 6, -12], fov=50, set_="oldTown", look="DAY_FAIR", lights=[]),
  shot("porch_night", [dad(yaw=10, pos=[1.5, 1]), dex(pos=[-2, 2], faces=[{"f": 0, "v": "worried"}])], [2, 5, 15], [0, 5, -2], fov=48, set_="oldTown",
       lights=[{"kind": "point", "pos": [2.6, 7.5, 1.4], "color": "#ffc890", "intensity": 40, "distance": 18}]),
]
for s_ in shots2:
  if s_["set"] == "oldTown":
    s_["setParams"] = {"night": s_["look"] != "DAY_FAIR", **({"porch": True} if s_["id"].startswith("porch") else {})}
json.dump({"shots": {"fps": 30, "width": 720, "height": 960, "shots": shots2, "cast": cast}, "captions": []}, open(os.path.join(HERE, "tests2.json"), "w"))
print(len(shots2), "round-2 shots")
