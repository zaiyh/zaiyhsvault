"""Engine test stills for "gnomes": gardenLane, summerFair, Flossie (lawnFlamingo + flamingoLeg falling), the gnome crowd,
gnome actors with their gear, new clips and the hose spray.
usage: python projects/gnomes/tests.py -> projects/gnomes/tests.json, then one still per shot:
  npx remotion still src/index.ts Final out/gnt_<n>.png --props=projects/gnomes/tests.json --frame=<n * 10 + 9> --gl=angle"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json")))
DAY = "DAY_FAIR"
def shot(sid, actors, cam, target, fov=50, set_="gardenLane", vfx=None, crowds=None, setParams=None, look=DAY):
    s = {"id": sid, "frames": 10, "set": set_, "look": look, "actors": actors, "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off"}
    if vfx: s["vfx"] = vfx
    if crowds: s["crowds"] = crowds
    if setParams: s["setParams"] = setParams
    return s
A = lambda ch, x, z, yaw=0, face="neutralTalk", **kw: {"character": ch, "pos": [x, z], "yaw": yaw, "faces": [{"f": 0, "v": face}], "blink": False, **kw}
FL = [2.2, -1.5]
FLOSSIE = {"type": "objects", "items": [{"kind": "lawnFlamingo", "pos": [FL[0], 0, FL[1]], "yaw": 160}]}
FALLEN = {"type": "objects", "items": [{"kind": "lawnFlamingo", "text": "broken", "pos": [FL[0], 0.8, FL[1]], "yaw": 160, "tiltKeys": [{"f": 0, "v": 92}]},
                                      {"kind": "flamingoLeg", "pos": [FL[0] + 0.6, 0.1, FL[1] + 0.4], "yaw": 40, "tiltKeys": [{"f": 0, "v": -85}]}]}
G = lambda ch, x, z, yaw=0, face="asleep", **kw: A(ch, x, z, yaw, face, scale=0.45, **kw)
shots = [
    shot("lane_high", [], [0, 26, 40], [0, 0, -4], fov=55, vfx=[FLOSSIE]),
    shot("lane_garden", [A("me", 4.8, -1.0, 15, "proud", clips=[{"clip": "oneLeg", "at": 0}])], [3.5, 4.2, 12], [3.3, 3.0, -1.5], fov=48, vfx=[FLOSSIE]),
    shot("lane_gnomes", [G("parksgnome", -14.4, -1.2, 120, prop="lantern", lantern={"flame": "gold", "light": 3})], [-10, 2.6, 6], [-14, 1.4, -1.2], fov=44, vfx=[FLOSSIE], setParams={"noGnome": ["-1"]}),
    shot("fallen", [], [4.5, 2.4, 4.5], [2.0, 0.8, -1.5], fov=44, vfx=[FALLEN]),
    shot("fair_wide", [], [0, 18, 38], [0, 2, -8], fov=55, set_="summerFair",
         crowds=[{"palette": "gnome", "scale": 0.45, "count": 120, "area": [-14, -12, 14, 14], "facing": 0, "mood": "angry", "seed": 3, "run": True, "walk": 0.5, "walkDir": 0, "bothWays": True}]),
    shot("fair_close", [A("bram", -1.5, 8.5, 20, "mischief", prop="item", item={"kind": "airHorn", "scale": 1.3}, clips=[{"clip": "blowHorn", "at": 0}]),
                        G("bramgnome", 2.0, 9.0, -20, "grittedAngry", prop="item", item={"kind": "gnomeSword"}, clips=[{"clip": "swordRaise", "at": 0}])],
         [0.5, 4.4, 19], [0.2, 3.2, 8.5], fov=48, set_="summerFair",
         crowds=[{"palette": "gnome", "scale": 0.45, "count": 30, "area": [-9, 0, 9, 5], "facing": 0, "mood": "angry", "seed": 5}]),
    shot("fountain", [A("me", 0, 5.6, 0, "determined", lift=[{"f": 0, "y": 1.6}], clips=[{"clip": "oneLegShake", "at": 0}])], [0, 4.6, 17], [0, 4.4, 5.6], fov=46, set_="summerFair", setParams={"tomatoes": 0.7}),
    shot("hose", [A("bramdad", 0, 4, 0, "determined", prop="item", item={"kind": "hoseNozzle"}, clips=[{"clip": "sprayHose", "at": 0}]),
                  G("ozagnome", 5, 9, -150, "mischief", prop="item", item={"kind": "shovel"}, clips=[{"clip": "dig", "at": 0}])],
         [-6, 4, 16], [1, 2.6, 6], fov=50, set_="summerFair", vfx=[{"type": "spray", "from": [-0.3, 4.2, 5.4], "dir": [0, 0.25, 1], "speed": 0.8}]),
]
s0 = 0
for s in shots: s["startAt"] = s0; s0 += s["frames"]
json.dump({"shots": {"fps": 30, "width": 540, "height": 960, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "tests.json"), "w"))
print(len(shots), "test shots")
