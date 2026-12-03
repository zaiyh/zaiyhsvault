"""Outfit pack 2 / style pack 2 / faces pack sheets. usage: python3 projects/wardrobe2/make.py <which> -> projects/wardrobe2/<which>.json
which: outfits | hair | faces | features | anim"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
cast = json.load(open(os.path.join(HERE, "cast.json")))
which = sys.argv[1]
SET = {"set": "fireCourtyard", "look": "GOLDEN_HOUR"}
KEY = {"kind": "spot", "pos": [5, 9, 12], "target": [0, 3.5, 0], "color": "#ffe2c0", "intensity": 260, "angle": 20, "penumbra": 0.7}
def shot(sid, actors, cam, target, fov=40, frames=1, extra_cast=None):
    return {"id": sid, "frames": frames, **SET, "actors": actors, "lights": [KEY],
            "camera": {"fov": fov, "keys": [{"f": 0, "pos": cam, "target": target}]}, "motionBlur": "off"}
shots, c = [], dict(cast)
if which == "outfits":
    for k in cast:
        for view, yaw in (("front", 12), ("back", 160)):
            shots.append(shot(f"{k}_{view}", [{"character": k, "pos": [0, 0], "yaw": yaw, "faces": [{"f": 0, "v": "neutralTalk" if view == "front" else "blank"}], "blink": False}], [0, 3.4, 12.5], [0, 2.7, 0]))
if which == "hair":
    HAIR = [("pixie", "#e8742a", "#f0c8a0"), ("wolfCut", "#6a3a22", "#e8c6a2"), ("locs", "#1a120e", "#6a4030"), ("manBun", "#3a2418", "#d7a07c"),
            ("quiff", "#c9a878", "#f0d2b4"), ("cornrows", "#120c0a", "#4a2c22"), ("sideBraid", "#c97a3a", "#f0c8a0"), ("halfUp", "#1a1414", "#f0d2b4"),
            ("bigCurls", "#2a1810", "#c98f66"), ("crownBraid", "#e3cf7a", "#f0d2b4"), ("flatTop", "#1a1210", "#8a5a3a"), ("sleekLong", "#0e0c10", "#e8c6a2"),
            ("afroPuffs", "#1a120e", "#8a5a3a")]
    for i, (st, col, skin) in enumerate(HAIR):
        k = f"h_{st}"
        c[k] = {"skin": skin, "hair": {"style": st, "color": col}, "outfit": {"torso": {"kind": "tee", "color": "#5a6a8a", "print": "none"}, "legs": {"color": "#2a3040"}},
                "face": {"lashes": i % 2 == 0 and st not in ("manBun", "quiff", "flatTop", "cornrows"), "brows": "soft"}}
        for view, yaw in (("front", 25), ("back", 200)):
            shots.append(shot(f"{st}_{view}", [{"character": k, "pos": [0, 0], "yaw": yaw, "faces": [{"f": 0, "v": "happyArcs" if view == "front" else "blank"}], "blink": False}], [0, 4.75, 6.4], [0, 4.0, 0], fov=34))
if which in ("faces", "features", "anim"):
    from faces_list import NEW, FEATURES, ANIM
    model = {"skin": "#f0c8a0", "hair": {"style": "pixie", "color": "#6a3a22"}, "outfit": {"torso": {"kind": "tee", "color": "#3a6ad8", "print": "none"}, "legs": {"color": "#2a3040"}}}
    def head(sid, ch, face, frames=1, fx=None, talk=None):
        a = {"character": ch, "pos": [0, 0], "yaw": 0, "faces": [{"f": 0, "v": face}], "blink": False}
        if fx: a["faceFx"] = [{"type": fx}]
        return shot(sid, [a], [0, 4.62, 4.4], [0, 4.58, 0], fov=34, frames=frames)
    if which == "faces":
        c["model"] = model
        for e in NEW: shots.append(head(e, "model", e))
    if which == "features":
        for i, (name, f, skin, hair) in enumerate(FEATURES):
            k = f"f{i}"; c[k] = {**model, "skin": skin, "hair": {"style": hair[0], "color": hair[1]}, "face": f}
            for e in ("neutralTalk", "happyArcs", "surprised"): shots.append(head(f"{k}_{e}", k, e))
    if which == "anim":
        c["model"] = {**model, "face": {"lashes": True, "iris": "#3a6a9a"}}
        for name, face, fx in ANIM: shots.append(head(name, "model", face, frames=24, fx=fx))
json.dump({"shots": {"fps": 30, "width": 720 if which != "faces" and which != "features" and which != "anim" else 480, "height": 960 if which in ("outfits",) else (720 if which == "hair" else 480), "shots": shots, "cast": c}, "captions": []},
          open(os.path.join(HERE, f"{which}.json"), "w"))
print(which, len(shots), "shots")
