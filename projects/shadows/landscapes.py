"""Establishing shots of the "shadows" locations (no story beats). usage: python3 projects/shadows/landscapes.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "tests.json")))["shots"]["cast"]
LAMPS = [{"pos": [x, -3.2], "yaw": 180} for x in (-42, -24, -6, 12, 30)] + [{"pos": [x, -19.5], "yaw": 0} for x in (-33, -15, 3, 21)]
def lamps(out=None, on=True):
  ls = [dict(l) for l in LAMPS]
  for l in ls:
    if out is not None: l["outAt"] = out
  return {"type": "streetLamps", "lamps": ls, "intensity": 45 if on else 0}
def shot(sid, cam, target, look, fov=55, night=False, vfx=None, actors=None, params=None, lights=None, cine=None):
  s = {"id": sid, "frames": 1, "set": "oldTown", "setParams": {"night": night, **(params or {})}, "look": look, "actors": actors or [],
       "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off", "lights": lights or []}
  if vfx: s["vfx"] = vfx
  if cine: s["cine"] = cine
  return s
DARK = lambda **kw: {"type": "theDark", **kw}
shots = [
  shot("01_town_aerial_day", [10, 46, 42], [-4, 8, -60], "DAY_FAIR", fov=60),
  shot("02_street_day", [14, 6, 22], [-6, 7, -24], "DAY_FAIR", fov=58),
  shot("03_street_dusk_752", [-18, 5, 18], [0, 7, -24], "GOLDEN_HOUR", fov=58, vfx=[lamps()]),
  shot("04_street_night_lamps", [6, 5, 20], [-6, 7, -24], "NIGHT_MOODY", fov=58, night=True, vfx=[lamps()]),
  shot("05_hill_from_town_night", [-4, 30, 30], [0, 20, -150], "NIGHT_MOODY", fov=50, night=True, vfx=[lamps(), DARK(pos=[10, -100], width=80, height=34, depth=20, eyes=14)]),
  shot("06_lamps_out_dark_arrives", [4, 4, 26], [0, 9, -30], "NIGHT_MOODY", fov=60, night=True,
       vfx=[lamps(out=0), DARK(pos=[0, -12], dir=0, width=44, height=34, depth=16, eyes=24)]),
  shot("07_church_low", [-10, 2, 8], [-16, 30, -48], "NIGHT_MOODY", fov=55, night=True, vfx=[lamps()]),
  shot("08_porch_night", [3, 5, 22], [0, 5, -4], "NIGHT_MOODY", fov=50, night=True, params={"porch": True},
       lights=[{"kind": "point", "pos": [2.6, 7.4, -1.8], "color": "#ffc890", "intensity": 35, "distance": 20, "shadow": True}]),
  shot("10_hill_pond_day", [-4, 34, -78], [-22, 0, -122], "DAY_FAIR", fov=58),
  shot("11_hill_forest_day", [30, 14, -92], [6, 18, -170], "DAY_FAIR", fov=58),
  shot("12_meadow_ground_day", [-2, 4, -104], [6, 8, -150], "DAY_FAIR", fov=58),
  shot("09_porch_day", [-6, 5, 22], [0, 5, -4], "DAY_FAIR", fov=50, params={"porch": True}),
]
json.dump({"shots": {"fps": 30, "width": 720, "height": 960, "shots": shots, "cast": cast}, "captions": []}, open(os.path.join(HERE, "landscapes.json"), "w"))
print(len(shots), "shots")
