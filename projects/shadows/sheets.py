"""Character sheets for "shadows" in the real set: day and night line-ups, every living shadow, and the new actions.
usage: python3 projects/shadows/sheets.py -> projects/shadows/sheets.json (wide stills, one frame per shot)"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json")))
W, H = 1600, 900
def shot(sid, actors, cam, target, fov=30, night=True, porch=False, vfx=None, lights=None, start=0, frames=1):
  s = {"id": sid, "frames": frames, "set": "oldTown", "setParams": {"night": night, **({"porch": True} if porch else {})},
       "look": "NIGHT_MOODY" if night else "DAY_FAIR", "actors": actors, "lights": lights or [],
       "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off", "startAt": start}
  if vfx: s["vfx"] = vfx
  return s
def A(ch, x, z=0, yaw=0, face="neutralTalk", **kw):
  return {"character": ch, "pos": [x, z], "yaw": yaw, "blink": False, "faces": [{"f": 0, "v": face}], **kw}
LAMPS = {"type": "streetLamps", "lamps": [{"pos": [-13, -3], "yaw": 180}, {"pos": [0, -3], "yaw": 180}, {"pos": [13, -3], "yaw": 180}]}
KEY = {"kind": "spot", "pos": [0, 14, 22], "target": [0, 3, 0], "color": "#ffd8b0", "intensity": 260, "angle": 30, "penumbra": 0.8}
row = [("dex", -11.5, "neutralTalk"), ("dad", -6.5, "neutralTalk"), ("hollis", -1.5, "smug"), ("coach", 3.5, "bigHappy"), ("odell", 8.5, "neutralTalk"), ("biscuit", 12.2, "neutralTalk")]
line = [A(c, x, 10, 0 if c != "biscuit" else -25, f, **({"clips": [{"clip": "wag", "at": 0}]} if c == "biscuit" else {})) for c, x, f in row]
shots = [
  shot("lineup_day", line, [0.5, 5.0, 37], [0.5, 3.0, 10], fov=34, night=False),
  shot("lineup_night", line, [0.5, 5.0, 37], [0.5, 3.0, 10], fov=34, vfx=[LAMPS], lights=[KEY]),
]
# every living shadow beside its owner, 4.6 studs apart so they never touch
fam = [A("dex", -13, 11, 10, "worried"), A("dex", -8.4, 11, -10, "shocked", silhouette={}, clips=[{"clip": "cower", "at": 0}]),
       A("dad", -3.0, 11, 10, "neutralTalk"), A("dad", 1.6, 11, -10, "happyArcs", silhouette={}),
       A("hollis", 6.5, 11, 10, "smug"), A("hollis", 12.5, 11.5, -10, "smug", silhouette={"blackEye": "L"}, scale=2.4)]
shots.append(shot("shadows_family", fam, [-0.5, 7.0, 46], [-0.5, 6.4, 10], fov=36, vfx=[LAMPS], lights=[KEY]))
town = [A("coach", -11, 11, 10, "bigHappy"), A("coach", -6.4, 11, -10, "determined", silhouette={}),
        A("odell", -1.5, 11, 10, "neutralTalk"), A("odell", 3.1, 11, -10, "happyArcs", silhouette={}),
        A("biscuit", 7.6, 12, 20, "happyArcs", clips=[{"clip": "wag", "at": 0}]), A("biscuit", 11.2, 12, -20, "happyArcs", silhouette={}, clips=[{"clip": "wag", "at": 0}])]
shots.append(shot("shadows_town", town, [0, 5.0, 37], [0, 3.2, 10], fov=36, vfx=[LAMPS], lights=[KEY]))
# Hollis's shadow close up: the black eye (very hard to see on a shadow)
shots.append(shot("blackeye", [A("hollis", 0, 0, 0, "smug", silhouette={"blackEye": "L"}, scale=2.4)], [0, 11.0, 7.5], [0, 10.7, 0], fov=34, vfx=[LAMPS], lights=[KEY]))
# Coach eating a donut while his shadow does the push-ups (top and bottom of the push-up)
for k, f in (("up", 0), ("down", 18)):
  shots.append(shot("pushups_" + k, [A("coach", -5, 1, 25, "bigHappy", prop="item", item={"kind": "donut"}, clips=[{"clip": "presentPlate", "at": -20}]),
                                     A("coach", 0.5, 0, 90, "determined", silhouette={}, clips=[{"clip": "pushUp", "at": 0}])],
                     [0, 4.0, 17], [0, 2.4, 0], fov=36, vfx=[LAMPS], lights=[KEY], start=f))
# Coach left lying there holding a donut; Hollis's tall shadow kicks
shots.append(shot("coach_lies", [A("coach", 2.5, 0, 90, "deadpan", prop="item", item={"kind": "donut"}, clips=[{"clip": "lieBack", "at": 0}])], [3.5, 7.5, 7], [0.5, 0.6, 0], fov=40, vfx=[LAMPS], lights=[KEY]))
shots.append(shot("kick", [A("hollis", -2, 0, 90, "angryTalk", silhouette={"blackEye": "L"}, scale=2.4, clips=[{"clip": "karateKick", "at": 0}])], [1, 5.0, 26], [1.5, 6.0, 0], fov=40, vfx=[LAMPS], lights=[KEY], start=8))
# two shadows holding hands (Dad's shadow in the hat and Dex's shadow)
shots.append(shot("hands", [A("dad", -1.2, 0, 0, "happyArcs", silhouette={}, clips=[{"clip": "holdHandL", "at": 0}]),
                            A("dex", 3.2, 0, 0, "happyArcs", silhouette={}, clips=[{"clip": "holdHandR", "at": 0}])], [1, 4.2, 15], [1, 3.4, 0], fov=36, vfx=[LAMPS], lights=[KEY], start=6))
# morning: Mrs. Odell's dog has no shadow and barks at the ground
shots.append(shot("noshadow_dog", [A("odell", -2.5, 0, 30, "worried"), A("biscuit", 2.0, 1.5, -60, "angryTalk", castShadow=False, clips=[{"clip": "bark", "at": 0}], look=[0, 0.04])],
                  [3, 4.5, 14], [0, 2.2, 0], fov=36, night=False, start=2))
json.dump({"shots": {"fps": 30, "width": W, "height": H, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "sheets.json"), "w"))
print(len(shots), "sheet stills")
