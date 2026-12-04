"""Writes story.json for "mirror" (v2 script; draft 13 = the faster read, ~50 s, 33 shots). One line per shot, with the word it starts on.
usage (studio folder): python3 projects/mirror/make_story.py && npx tsx scripts/build-video.ts projects/mirror
then the clipping check: npx tsx scripts/collide_check.ts projects/mirror/final.json --allow projects/mirror/touch_ok.json

Places: the hall (livingRoom set with a wall mirror and the stairs), the bathroom (bedroom set with a mirror), the
kitchen (toaster, Grandma's soup), the street on the way to school (oldTown, day: the bus window, the puddle), the
lunch room (classroom set), Grandma's room at night. Reflections are real mirrors (vfx "mirrors"); a reflection that
moves first is a mirrorOnly copy of its owner following 30 frames ahead (lag -30), the owner is inMirror: false.
"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(WT[i]["t"] * 30)
L = lambda i, j: fr(j) - fr(i)      # local frame of word j in a shot starting at word i
shots = []
TOUCH = {}
AHEAD = -30                          # one second ahead

SCENES = {
    "hall":    dict(set="livingRoom", setParams={"wall": "#d8e0c8", "accent": "#8a5a4a", "stairs": True}, look="DAY_FAIR", shadow={"focus": [4, 0, -6], "extent": 22}),
    "bath":    dict(set="bedroom", setParams={"wall": "#cfe6e4", "floor": "#e8e8e2"}, look="DAY_FAIR", shadow={"focus": [0, 0, -6], "extent": 20}),
    "kitchen": dict(set="kitchen", look="DAY_FAIR", setParams={"wall": "#e8d8c0", "wallDark": "#d0bca0", "mortar": "#c8b49a", "tile": "#e8e4dc", "tileDark": "#c8c2b6",
                    "stone": "#b89a7a", "stoneDark": "#8a6a4a", "floorStyle": "planks"},
                    shadow={"focus": [0, 3, -2], "extent": 20}),     # draft 15: a warm home kitchen, not grey brick
    "street":  dict(set="oldTown", setParams={"night": False, "wet": 0.6}, look="DAY_FAIR", shadow={"focus": [0, 0, 0], "extent": 30},
                    lookOverrides={"fog": {"color": "#d8e2ee", "density": 0.006}}),
    "lunch":   dict(set="classroom", setParams={"wall": "#f0e2c8", "accent": "#d88a4a"}, look="DAY_FAIR", shadow={"focus": [0, 0, -4], "extent": 24}),
    "gran":    dict(set="grandmaRoom", setParams={"wall": "#d8c8e0", "floor": "#8a6a5a", "accent": "#c8a0b8"}, look="GOLDEN_HOUR", shadow={"focus": [0, 0, -6], "extent": 20}),
}
PAIR = {"neutralTalk": "smug", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "deadpan": "blank", "blank": "deadpan", "smug": "happyArcs",
        "happyArcs": "dotSmile", "dotSmile": "happyArcs", "shocked": "hollowShock", "hollowShock": "shocked", "determined": "angryFrown", "scream": "hollowShock",
        "proud": "smug", "thinking": "deadpan", "sweatSmile": "nervous", "surprised": "shocked", "gloomy": "worried"}
K = lambda *pairs: [{"f": f, "v": v} for f, v in pairs]

# ---------------------------------------------------------------- actors
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {"character": ch, "pos": [x, z], **({} if yaw is None else {"yaw": yaw}), "faces": [{"f": 0, "v": face}] + [({"word": w, "v": v} if w >= 0 else {"f": -w, "v": v}) for w, v in faces]}
    if clips: a["clips"] = [{"clip": c, "at": w} for c, w in clips]      # clip start is a local frame (was read as a word index when >= 0)
    a.update(kw); return a
def SH(ch, x, z, yaw=0, face="neutralTalk", **kw):
    """a living shadow, standing"""
    sil = kw.pop("sil", {})
    return A(ch, x, z, yaw, face, silhouette=sil, **kw)
def FOLLOW(ch, owner, face="neutralTalk", off=(1.8, -3.4), lag=3, **kw):
    """a standing shadow that stays a step behind its owner (actor index), copying their gestures"""
    return SH(ch, 0, 0, None, face, follow={"actor": owner, "offset": list(off), "lag": lag, "mimic": kw.pop("mimic", False)}, **kw)
def FLAT(ch, owner, face="neutralTalk", stretch=1.7, dir_=None, **kw):
    sil = {"flat": True, "stretch": stretch, **({"flatDir": dir_} if dir_ is not None else {}), **kw.pop("sil", {})}
    return A(ch, 0, 0, None, face, silhouette=sil, follow={"actor": owner, "offset": [0, -0.2]}, **kw)
PAIR = {"neutralTalk": "smug", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "deadpan": "blank", "blank": "deadpan", "smug": "happyArcs",
        "happyArcs": "dotSmile", "dotSmile": "happyArcs", "angryTalk": "angryFrown", "angryFrown": "angryTalk", "shocked": "hollowShock", "hollowShock": "shocked",
        "determined": "angryFrown", "scream": "hollowShock", "proud": "smug", "thinking": "deadpan", "sweatSmile": "nervous", "surprised": "shocked", "gloomy": "worried"}

# ---------------------------------------------------------------- camera
def cam(target, frm, push=0.2, whip=None, shake=None, fov=47, rise=0, roll=None, hh=0.3, to=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.08) if near else push) for i in range(3)]; p1[1] += rise
    if not to: p1[0] += 0.6 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    keys.append({"u": 1, "pos": p1, "target": t, "ease": "linear"})
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    if roll: c["roll"] = roll
    if hh: c["handheld"] = {"ampDeg": hh}
    return c
def med(x, z, side=3.0, dist=12.0, h=4.4, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.4, dist=7.8, h=4.8, ty=4.6, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=6, dist=30, h=8, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def low(x, z, side=2.5, dist=10, h=1.2, ty=6.5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
IMPACT = lambda f=0, a=0.6: [{"f0": f, "f1": f + 10, "ampDeg": [a, a], "mode": "alt", "decay": 0.75}]
RUMBLE = lambda f=0, n=60, a=0.35: [{"f0": f, "f1": f + n, "ampDeg": [0.05, a], "mode": "alt", "bursts": 2}]

def crowd(area, n, facing=0, seed=1, **kw): return {"palette": "town", "count": n, "area": list(area), "facing": facing, "seed": seed, **kw}

# ---------------------------------------------------------------- the shot writer
POPS = ["pop_soft_in", "pop_b", "pop_c", "pop_soft"]; WHOOSH = ["whoosh_air", "whoosh_short"]
_k = {"pop": 0, "whoosh": 0}
def nxt(kind):
    lst = POPS if kind == "pop" else WHOOSH; v = lst[_k[kind] % len(lst)]; _k[kind] += 1; return v

def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sfx=(), pop=None, talk=(), touch=None, lights=None, **over):
    for a in actors:                                   # faces must be alive: a second expression on anyone left on one
        if a.get("mirrorOnly"): continue
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR: a["faces"].append({"f": 14 + 7 * (len(shots) % 3), "v": PAIR[a["faces"][0]["v"]]})
    if talk and actors: actors[0]["talk"] = list(talk) if talk is not True else True
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    if lights is not None: s["lights"] = lights
    if vfx: s["vfx"] = list(vfx)
    if scene == "street" and not crowds and id != "puddle": s["crowds"] = [TOWN(len(shots))]     # draft 15: townspeople behind Dex
    k0 = camera["keys"][0]
    if actors and "pos" in k0 and math.dist(k0["pos"], k0["target"]) < 10.5 and "cine" not in over:   # draft 15: soft background on close shots
        s["cine"] = {"dof": {"target": 0, "aperture": 0.002}}
    if scene == "hall" and id != "athome" and HALL_FRONT not in s.get("vfx", []): s["vfx"] = s.get("vfx", []) + [HALL_FRONT]     # draft 14: dressed front wall
    if crowds: s["crowds"] = list(crowds)
    sx = list(sfx)
    if any(k.get("f") == -1 for k in camera["keys"]): sx.append({"type": nxt("whoosh"), "at": 0})
    if pop is not None: sx.append({"type": nxt("pop"), "word": pop})
    if scene == "street": sx.append({"type": "city_traffic", "at": 0, "dur": "shot", "gain": -20})     # made by scripts/sfx_synth.py
    if scene == "lunch": sx.append({"type": "lunch_room", "at": 0, "dur": "shot", "gain": -22})
    if sx: s["sfx"] = sx
    if "cine" in over: s["cine"] = {**s.get("cine", {}), **over.pop("cine")}
    s.update(over)
    if touch: TOUCH[s["id"]] = touch
    shots.append(s)
    return s

# ---------------------------------------------------------------- props and mirrors
def MIRRORS(*items, backdrop=None):
    v = {"type": "mirrors", "items": list(items)}
    if backdrop: v["backdrops"] = [backdrop]
    return v
def PROPS(*items): return {"type": "props", "items": list(items)}
def OBJ(*items): return {"type": "objects", "items": list(items)}
HALL_BACK = {"pos": [0, 7.5, 12], "size": [40, 15], "color": "#d8e0c8"}     # the room's missing front wall, seen only in mirrors
BATH_BACK = {"pos": [0, 7.5, 12], "size": [40, 15], "color": "#cfe6e4"}
GRAN_BACK = {"pos": [0, 7.5, 12], "size": [40, 15], "color": "#d8c8e0"}
HALL_MIRROR = lambda **kw: {"pos": [9.5, 5.2, -13.7], "size": [4, 6], **kw}
BATH_MIRROR = lambda **kw: {"pos": [14.8, 6.0, -3], "rotY": -90, "size": [3.6, 4.6], "frame": "#e8e8e2", **kw}
GRAN_MIRROR = lambda **kw: {"pos": [14.8, 5.6, -3], "rotY": -90, "size": [3.6, 5.6], "frame": "#8a6a3a", **kw}
HALL_WINDOW = {"pos": [9.5, 4.3, -13.7], "size": [4.6, 5.6], "kind": "window", "tint": "#9aa4b0"}
# draft 14 (zaiyh: "pay more attention to the decals in the background"): the hall's front wall, dressed like the back one
# (striped paper, skirting, three framed pictures). Seen behind Dex when the camera looks toward +z, and in every mirror
# and window in the hall (it sits in front of HALL_BACK, which is then hidden). Not used where the camera stands beyond it.
def _picture(x, y, w, h, frame, art):
    z = 11.5
    items = [{"shape": "box", "pos": [x, y, z], "size": [w, h, 0.16], "color": frame}]
    for (ax, ay, aw, ah, c) in art: items.append({"shape": "box", "pos": [x + ax * w, y + ay * h, z - 0.12], "size": [aw * w, ah * h, 0.06], "color": c})
    return items
_WALL = [{"shape": "box", "pos": [0, 7.5, 11.75], "size": [40, 15, 0.2], "color": "#eef0dc"}]
_WALL += [{"shape": "box", "pos": [x, 7.5, 11.62], "size": [1.1, 15, 0.04], "color": "#f0dcc0"} for x in range(-16, 18, 2)]
_WALL += [{"shape": "box", "pos": [0, 0.4, 11.55], "size": [40, 0.8, 0.2], "color": "#f2ece0"}]
_ART = (_picture(9.5, 8.6, 3.6, 2.6, "#6a4228", [(0, 0.08, 0.86, 0.6, "#9cc4e0"), (0, -0.3, 0.86, 0.22, "#5a9a4a"), (0.22, 0.2, 0.16, 0.2, "#f2d24a")])
        + _picture(4.2, 7.2, 1.8, 2.4, "#8a5a4a", [(0, 0, 0.8, 0.84, "#e8c8a0"), (0, -0.05, 0.4, 0.4, "#c86a4a")])
        + _picture(14.2, 7.4, 2.2, 1.8, "#3a3a44", [(0, 0, 0.84, 0.8, "#d8a0b8"), (-0.15, -0.1, 0.3, 0.4, "#7a5aa0"), (0.18, 0.05, 0.3, 0.5, "#4a7aa0")]))
HALL_FRONT = PROPS(*_WALL, *_ART)
STAIRS = PROPS(*[{"shape": "box", "pos": [10, 0.45 * (k + 1), -2 - 1.4 * k], "size": [4, 0.9 * (k + 1), 1.4], "color": "#8a5a3a"} for k in range(6)],
               {"shape": "box", "pos": [7.85, 3.6, -5.5], "size": [0.2, 0.2, 8.4], "color": "#6a4228", "rotX": -33})
TOASTER = [{"shape": "box", "pos": [6, 1.4, -4], "size": [7, 2.8, 2.6], "color": "#e8e2d4"},
           {"shape": "box", "pos": [6, 3.4, -4.2], "size": [1.8, 1.2, 1.2], "color": "#c8ccd4"}]
F = lambda v: [{"f": 0, "v": v}]
def DEX(x, z, yaw=0, face="neutralTalk", **kw): return A("dex", x, z, yaw, face, **kw)
def REFL(owner, ch="dex", face="neutralTalk", clips=(), lag=AHEAD, faces=()):
    """the owner's reflection, seen only in mirrors, moving `lag` frames ahead (copies the owner's moves and steps)"""
    r = A(ch, 0, 0, None, face, faces=faces, clips=clips, mirrorOnly=True, follow={"actor": owner, "lag": lag, "mimic": True})
    return r
def LIFT(*pairs): return [{"f": f, "y": y} for f, y in pairs]

# risers on the big moments: Warrior SFX risers (sfx/warrior_risers, free to use per the channel owner, each under 6 s).
# lead = the clip's loudest point (peaks.json), so the peak lands on the cue word. They live on shot 1 because it starts
# at frame 0, so "word" here is the global word. (The synthesized riser_* from scripts/sfx_synth.py are the fallback.)
WR = "warrior_risers/"
RISERS = [{"type": WR + "riser_05", "at": 0, "gain": 10},                            # the hook: starts on frame 0, peaks 1.4 s in (draft 14: louder, zaiyh)
          {"type": WR + "riser_04", "word": 59, "lead": 2.09, "gain": 6},            # "But mine followed me." - things change
          {"type": WR + "riser_02", "word": 86, "lead": 0.73, "gain": 6},            # "I ran." - punchy, peaks early
          {"type": WR + "riser_10", "word": 104, "lead": 2.0, "gain": 6},            # "My reflection dove." - big change
          {"type": WR + "riser_15", "word": 118, "lead": 0.61, "gain": 6},           # "I dove too." - the hype peak, hits hard
          {"type": WR + "riser_11", "word": 130, "lead": 0.83, "gain": 5},           # "It was never early." - the reveal (short, so it clears the catch)
          {"type": WR + "riser_13", "word": 159, "lead": 2.67, "gain": 4}]           # "If yours ever waves first..." - softer ending

# ---------------------------------------------------------------- draft 15: the cinematic finish Shadows and the cars video have
# (zaiyh: Mirror looked lower quality). Rooms were lit with DAY_FAIR, an outdoor preset with flat fill and no practicals.
# Now: INTERIOR_SUNBEAM (warm grade, vignette, grain, haze), a sun shaft through a window gobo, a warm lamp, and a rim light
# so the characters separate from the walls; Grandma's room keeps its golden hour with a lamp and rim added.
# INTERIOR_SUNBEAM's finish, brighter and with less vignette (draft 16: the lunch room and the close-ups were a third black).
# lookOverrides replace whole keys, so this is the full post block.
SUNBEAM_POST = {"toneMapping": "agx", "exposure": 1.4, "bloom": {"strength": 0.5, "radius": 0.7, "threshold": 0.8}, "ao": {"radius": 1.3, "intensity": 1.1},
                "grade": {"saturation": 1.08, "contrast": 1.06, "lift": [0.015, 0.01, 0.005], "gain": [1.05, 1.0, 0.93], "gamma": 1.0, "vignette": 0.22,
                          "shadowTint": [0, 0.006, 0.016], "highlightTint": [0.03, 0.015, 0], "grain": 0.02}}
def ROOM_LIGHTS(sun_from, lamp, rim="#ffe8c8", sun=650):
    return [{"kind": "spot", "pos": sun_from, "target": [2, 0, -4], "color": "#ffe6c0", "intensity": sun, "angle": 16, "penumbra": 0.8, "gobo": "window", "shadow": True},
            {"kind": "point", "pos": lamp, "color": "#ffb878", "intensity": 30, "distance": 22},
            {"kind": "rim", "from": [0.4, 0.6, -1], "target": [0, 4, 0], "color": rim, "intensity": 1.2}]
for _sc, _sun, _lamp in (("hall", [-16, 13, 8], [-3, 7, -8]), ("bath", [-14, 12, 6], [-6, 7, -6]), ("kitchen", [-14, 12, 8], [8, 7, -4]),
                        ("lunch", [-16, 12, 6], [6, 8, -6])):
    SCENES[_sc].update(look="INTERIOR_SUNBEAM", lights=ROOM_LIGHTS(_sun, _lamp),
                       lookOverrides={"post": SUNBEAM_POST})     # draft 16: less vignette, brighter (lunch room and close-ups were too dark)
SCENES["gran"]["lights"] = [{"kind": "point", "pos": [4, 6.5, -6], "color": "#ffb070", "intensity": 34, "distance": 22, "flicker": 0.04},
                            {"kind": "rim", "from": [0.5, 0.5, -1], "target": [0, 4, 0], "color": "#ffc890", "intensity": 1.3}]
SCENES["gran"]["lookOverrides"] = {"fog": {"color": "#c88a70", "density": 0.007}}
TOWN = lambda seed: crowd([-14, -20.4, 10, -19.0], 8, facing=90, seed=seed, mood="calm", walk=0.5, walkDir=90, bothWays=True)
# ================================================================ 1. the rule (0-30)
# the rule, shown the normal way: Dex waves first, his reflection copies him a second later ("copies you one second late")
S("rule", 0, "hall", [DEX(8.1, -8.5, 180, "happyArcs", inMirror=False, clips=[("wave", L(0, 2))]), REFL(0, face="happyArcs", lag=30)],
  cam([9.5, 5.2, -13.7], [12.8, 5.6, 0], push=0.1, fov=40, shake=IMPACT(42, 0.3)), vfx=[MIRRORS(HALL_MIRROR(), backdrop=HALL_BACK)], pop=7, sfx=RISERS)     # small shake on the hook riser's peak (draft 14)
S("cover", 10, "hall", [DEX(11.4, -10.2, 200, "determined", clips=[("reachForward", -2)])],
  cam([9, 4.8, -13], [3, 5.2, -2], push=0.12, fov=44), vfx=[MIRRORS(HALL_MIRROR(sheet={"color": "#e8e2d4", "onAt": L(10, 14)}), backdrop=HALL_BACK)])
# it gets out: the angry reflection rushes up to the glass, then a real double bursts out of the mirror into the room
# (it was hidden until then; the reflection is hidden from the same frame, so the mirror is left empty) and Dex jumps.
GX = L(17, 18)
S("getsout", 17, "hall", [DEX(8.1, -8.5, 180, "worried", inMirror=False, faces=[(-GX, "scream")], clips=[("armsUp", GX + 1)],
                              lift=LIFT((0, 0), (GX, 0), (GX + 4, 0.8), (GX + 7, 0.85), (GX + 11, 0)), path=[{"f": GX, "pos": [8.1, -8.5]}, {"f": GX + 11, "pos": [7.6, -7.8]}]),
                          A("dex", 8.1, -8.5, 180, "angryFrown", mirrorOnly=True, clips=[("reachForward", 0)], scale=K((0, 1), (GX - 1, 1), (GX, 0.01)),
                            path=[{"f": 0, "pos": [8.1, -8.5]}, {"f": GX - 8, "pos": [8.3, -9.0]}, {"f": GX, "pos": [9.0, -12.9]}]),
                          A("dex", 9.4, -13.3, 0, "angryFrown", inMirror=False, clips=[("reachForward", GX - 2)], scale=K((0, 0.01), (GX - 1, 0.01), (GX, 1)),
                            lift=LIFT((0, 0), (GX, 0.4), (GX + 3, 0.9), (GX + 7, 0)), path=[{"f": GX, "pos": [9.4, -13.3]}, {"f": GX + 7, "pos": [10.3, -11.2]}])],
  # over Dex's shoulder into the mirror, then a hard cut at the burst to a view from the right that sees Dex jump back on the left and the double lunge out on the right
  {"fov": 50, "handheld": {"ampDeg": 0.3}, "shake": IMPACT(GX, 0.5), "keys": [
      {"f": 0, "pos": [12.2, 5.6, -2.5], "target": [9.5, 5.2, -13.7]}, {"f": GX - 1, "pos": [12.0, 5.55, -3.4], "target": [9.5, 5.2, -13.7], "ease": "linear"},
      {"f": GX, "pos": [14.6, 6.2, -2.6], "target": [8.9, 4.3, -10.4]}, {"u": 1, "pos": [14.9, 6.3, -2.1], "target": [8.9, 4.3, -10.4], "ease": "linear"}]},
  vfx=[MIRRORS(HALL_MIRROR(), backdrop=HALL_BACK)],
  touch=[["dex", "mirrors"], ["dex", "set"]],     # the double bursts out of the mirror on the wall (the plot)
  sfx=[{"type": WR + "riser_03", "at": GX, "lead": 4.79, "gain": 4.5}, {"type": "whoosh_air", "at": GX - 2}, {"type": "glass_shimmer", "at": GX, "gain": -4}])
S("wavedfirst", 22, "bath", [DEX(11, -1.5, 90, "neutralTalk", inMirror=False, faces=[(25, "shocked")]), REFL(0, face="happyArcs", clips=[("wave", L(22, 25) - 4)])],
  cam([14.8, 6.0, -3], [6, 6.2, -7.5], push=0.12, fov=40), vfx=[MIRRORS(BATH_MIRROR(), backdrop=BATH_BACK)], pop=25,
  sfx=[{"type": "whisper_hi", "at": L(22, 26) + 11, "gain": 7, "duck": 9}])     # a whispered "hi" from the glass (placeholder until a recording)
S("dex", 27, "bath", [DEX(-4, -5, 20, "nervous", faces=[(29, "deadpan")], look=[0.02, 0])], close(-4, -5, side=1.2, dist=7.6, h=5.2, ty=4.8, push=0.05), talk=[27, 31])

# ================================================================ 2. covering everything (31-58)
S("everymirror", 31, "bath", [DEX(4, -4, 90, "determined", path=[{"f": 0, "pos": [3, -5]}, {"f": 32, "pos": [12.76, -1.55]}], clips=[("walk", -100), ("reachForward", L(31, 38) - 6)])],     # brisk: there in about a second (2.25 strides, so he stops with his feet together), then reaches as the sheet drops
  wide(10.5, -3, side=-4, dist=17, h=7, ty=5, push=0.12), vfx=[MIRRORS(BATH_MIRROR(sheet={"color": "#9ac8e8", "onAt": L(31, 38)}), backdrop=BATH_BACK)], pop=38)
S("hall", 40, "hall", [DEX(11.4, -10.2, 200, "determined")], cam([9.5, 5, -13.5], [4, 5.6, -2], push=0.1, fov=42),
  vfx=[MIRRORS(HALL_MIRROR(sheet={"color": "#e8a84a", "onAt": 4}), backdrop=HALL_BACK)], pop=41)
S("toaster", 42, "kitchen", [],
  cam([5.2, 3.2, -3.6], [9, 4.6, 6], push=0.06, fov=40), vfx=[PROPS(*TOASTER), MIRRORS({"pos": [6, 3.4, -3.58], "size": [1.6, 1.0], "kind": "lens", "frame": "#9aa0a8",
  "sheet": {"color": "#c84a4a", "onAt": L(42, 44)}})], pop=44)
GRAN_CAM = lambda push: cam([13.2, 5.0, -2], [5, 6.4, 4], push=push, fov=46)        # sees Grandma and her mirror together
S("forty", 45, "gran", [A("grandma", 12.6, -0.5, -50, "deadpan", look=[0.02, 0])], GRAN_CAM(0.12),
  vfx=[MIRRORS(GRAN_MIRROR(sheet={"color": "#d8c89a"}), backdrop=GRAN_BACK)])
S("fortyyears", 50, "gran", [A("grandma", 12.6, -0.5, -50, "deadpan", look=[0.02, 0])], cam([12.6, 4.7, -0.5], [7.4, 5.0, 4.6], push=0.06, fov=44),          # faster cut (draft 13): Grandma's deadpan face
  vfx=[MIRRORS(GRAN_MIRROR(sheet={"color": "#d8c89a"}), backdrop=GRAN_BACK)], pop=51)
S("soup", 53, "kitchen", [A("grandma", -3, -4.6, 0, "dotSmile", clips=[("handOver", 0)], faces=[(56, "smug")], prop="item", item={"kind": "fork", "scale": 1.6})],     # soup, with a fork
  med(-3, -3, side=1.5, dist=10, h=5.0, ty=3.8, push=0.15), vfx=[OBJ({"kind": "kitchenTable", "pos": [-3, 0, -2.2]}),
  OBJ({"kind": "soup", "pos": [-3, 2.64, -2.2], "scale": 1.3})], pop=58)

# ================================================================ 3. it follows me (59-87)
S("followed", 59, "street", [DEX(-2, 1.5, 90, "worried", path=[{"u": 0, "pos": [-4, 1.5]}, {"u": 1, "pos": [1, 1.5]}], clips=[("walk", -100)], look=[-0.03, 0])],
  med(-1.5, 1.5, side=4, dist=11, push=0.15), pop=62)
BUS = OBJ({"kind": "schoolBus", "pos": [3, 0, -9.7], "yaw": 90})
# the bus's own side windows made reflective one by one (2.2 x 1.5, centre height 4.4, every 2.6 along the bus, near side at z -7.09)
BUS_WINDOWS = [{"pos": [x, 4.4, -7.05], "size": [2.2, 1.5], "kind": "window", "frame": "#1a1a1c", "tint": "#9aa6b6"} for x in (4.3, 1.7, -0.9, -3.5, -6.1)]
S("bus", 63, "street", [DEX(-3, -1.5, 90, "worried", inMirror=False, path=[{"u": 0, "pos": [-3, -1.5]}, {"u": 1, "pos": [3, -1.5]}], clips=[("walk", -100)]),
                        REFL(0, face="happyArcs", clips=[("wave", 0)])],
  cam([0, 4.2, -7.2], [-5.5, 4.3, 6], push=0.1, fov=46), vfx=[BUS, MIRRORS(*BUS_WINDOWS)], pop=69, touch=[["mirrors", "schoolBus"]])     # the panes sit on the bus glass on purpose
S("puddle", 70, "street", [DEX(0, 1.2, 0, "worried", inMirror=False, look=[0, 0.05]), REFL(0, face="determined", clips=[("pointSide", 0)])],
  cam([0.2, 1.2, 5.5], [0.4, 3.0, 13.5], push=0.05, fov=56), vfx=[MIRRORS({"pos": [0.2, 0.06, 7], "size": [5, 4], "rotX": -90, "kind": "puddle"})], pop=75)
S("home", 76, "street", [DEX(0, 2, -60, "worried", look=[-0.04, 0])], wide(-6, -6, side=8, dist=20, h=6, ty=5, push=0.15), sfx=[{"type": "whoosh_quick", "word": 76}])
LENS = lambda x: {"pos": [x, 4.57, -5.6], "size": [0.34, 0.26], "kind": "lens", "frame": "#c83a5a"}
S("lunchline", 78, "lunch", [A("lunchlady2", 0, -6.2, 0, "neutralTalk"), DEX(0, 0.2, 180, "worried")],      # faster cut (draft 13): the lunch line from the side
  cam([0, 4.4, -6.2], [2.2, 5.6, 6.5], push=0.12, fov=46), vfx=[PROPS({"shape": "box", "pos": [0, 1.6, -4.2], "size": [9, 3.2, 1.6], "color": "#b8bcc4"})])
S("glasses", 82, "lunch", [A("lunchlady2", 0, -6.2, 0, "neutralTalk"), DEX(0, 0.2, 180, "worried", inMirror=False), REFL(1, face="sobbing", clips=[("cry", 0)])],
  cam([0, 4.6, -5.7], [0.2, 4.8, -2.0], push=0.04, fov=44, hh=0.15), vfx=[PROPS({"shape": "box", "pos": [0, 1.6, -4.2], "size": [9, 3.2, 1.6], "color": "#b8bcc4"}),
  MIRRORS(LENS(-0.25), LENS(0.25))], pop=85, touch=[["lunchlady2", "mirrors"]])
S("ran", 86, "street", [DEX(-6, 2, 90, "determined", path=[{"u": 0, "pos": [-6, 2]}, {"u": 1, "pos": [8, 2]}], clips=[("runLeaning", -100)])],
  cam([2, 4, 2], [-2, 4.6, 14], push=0.1, fov=50, whip=-14))     # the whip adds its own whoosh

# ================================================================ 4. Bea and the dive (88-129)
S("athome", 88, "hall", [DEX(-9, 2, None, "determined", path=[{"u": 0, "pos": [-9, 2]}, {"u": 1, "pos": [-4, -1]}], clips=[("runLeaning", -100)])],   # faster cut (draft 13)
  cam([-5, 4.0, -1], [-15.5, 6.2, 13], push=0.12, fov=50))
BEA_PATH = [(0, 6.07, -7.12), (41, 4.4, -9.6), (53, 2.6, -11.0), (69, 1.5, -11.2)]
def bea_climb(reach=0.55, n=69):
    """lift keys that keep Bea on top of the set's stairs (draft 14 fix: she sank into the steps): step k (top 0.75 k)
    spans x 3-k .. 4-k; she rises onto each step as her hands (reach ahead of her centre) get to its riser"""
    def x_at(f):
        for (f0, x0, _), (f1, x1, _) in zip(BEA_PATH, BEA_PATH[1:]):
            if f <= f1: return x0 + (x1 - x0) * (f - f0) / (f1 - f0)
        return BEA_PATH[-1][1]
    def h(x): return 0.0 if x >= 3 else 0.75 * min(10, math.floor(3 - x) + 1)
    raw = [max(h(x_at(f) - reach), h(x_at(f) + 0.3)) for f in range(n + 1)]
    keys, last = [], None
    for f in range(n + 1):
        y = max(raw[max(0, f - 1):f + 4]) + 0.02        # up a step 3 frames before the hands reach it, never below
        if y != last: keys.append((f, y)); last = y
    if keys[-1][0] != n: keys.append((n, last))
    return LIFT(*keys)
S("bea", 90, "hall", [A("bea", 6.07, -7.12, None, "happyArcs", scale=0.5, clips=[("crawl", -100)],     # crawls to the stairs and up the first two steps
       path=[{"f": f, "pos": [x, z]} for f, x, z in BEA_PATH], lift=bea_climb())],
  cam([-1.5, 3.4, -11], [10.5, 4.4, 2.5], push=0.12, fov=56), pop=93, touch=[["bea", "set"]], sfx=[{"type": WR + "riser_09", "word": 98, "lead": 1.37, "gain": 6}])
S("window", 99, "hall", [DEX(-3, -7.5, None, "worried", inMirror=False, path=[{"u": 0, "pos": [-3, -7.5]}, {"u": 1, "pos": [8.1, -7.5]}], clips=[("runLeaning", -100)])],
  cam([6.5, 5, -12], [12.5, 5.6, 1], push=0.08, fov=50), vfx=[MIRRORS(HALL_WINDOW, backdrop=HALL_BACK)])
S("dove", 104, "hall", [DEX(8.1, -5, 180, "shocked", inMirror=False), REFL(0, face="determined", lag=-1, clips=[("diveCatch", L(104, 106) - 4)])],
  cam([9.5, 3.8, -13.7], [12.8, 5.2, 0], push=0.08, fov=48), vfx=[MIRRORS(HALL_WINDOW, backdrop=HALL_BACK)])
S("armsout", 107, "hall", [DEX(8.1, -5, 180, "shocked", inMirror=False, faces=[(109, "hollowShock")])],      # faster cut (draft 13): his face
  cam([8.1, 4.7, -5], [9.2, 4.9, -11.6], push=0.06, fov=44), pop=110,
  vfx=[HALL_FRONT])
S("rule2", 111, "hall", [DEX(8.1, -8.5, 20, "nervous", look=[0.04, 0])], close(8.1, -8.5, side=-1, dist=7, h=5.2, ty=4.8, push=0.05))
S("didnt", 116, "hall", [DEX(8.1, -8.5, 20, "determined")], close(8.1, -8.5, side=0.5, dist=5.4, h=5.0, ty=4.8, push=0.1),      # faster cut (draft 13)
  sfx=[{"type": "click", "word": 117}])
# Bea's slip (draft 8): she teeters on the sofa back, her feet shoot out, she tips over backwards on a short arc that
# speeds up as it falls (lift keys trace gravity), lands on Dex with a little bounce and settles. FS = the slip frame.
FS = L(118, 124) + 1; FL = FS + 13                                   # slip, landing
BEA_FALL = A("bea", -0.6, -11.2, 0, "shocked", scale=0.5, faces=[(-(FS - 10), "worried"), (-FS, "scream")],
             roll=K((0, 0), (FS - 10, 0), (FS - 8, -9), (FS - 5, 8), (FS - 2, -6), (FS, 0)),
             pitch=K((0, 0), (FS - 10, 0), (FS - 7, 10), (FS - 4, -8), (FS, 0), (FS + 3, -40), (FS + 8, -75), (FL, -55), (FL + 3, -35), (FL + 6, -45)),
             lift=LIFT((0, 3.0), (FS, 3.0), (FS + 3, 3.45), (FS + 5, 3.5), (FS + 7, 3.25), (FS + 9, 2.8), (FS + 11, 2.1), (FL, 1.4), (FL + 2, 1.75), (FL + 4, 1.4)),     # standing on step 4 (top 3.0)
             path=[{"f": FS, "pos": [-0.6, -11.2]}, {"f": FS + 4, "pos": [-0.65, -10.3]}, {"f": FL, "pos": [-0.8, -7.4]}],
             clips=[("armsUp", FS - 10), ("slipFall", FS)])
S("dive", 118, "hall", [DEX(-0.8, -2.2, 180, "determined", path=[{"u": 0, "pos": [-0.8, -2.2]}, {"f": 22, "pos": [-0.8, -3.8]}], clips=[("diveCatch", 0)]), BEA_FALL],
  cam([-0.8, 2.6, -7.2], [10, 5, -1], push=0.08, fov=52, shake=IMPACT(FL, 0.4)), touch=[["dex", "bea"], ["bea", "set"]],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "slip_squeak", "at": FS}, {"type": "whoosh_quick", "at": FS + 4}, {"type": "hit", "at": FL, "gain": -4},
       {"type": "soft_thud", "at": FL}, {"type": "oof_kid", "at": FL + 1, "gain": -3}])
S("caught", 126, "hall", [DEX(-0.8, -3.8, 180, "bigHappy", faces=[(-18, "happyArcs")], clips=[("diveCatch", -30)]), A("bea", -0.8, -7.4, 110, "laugh", scale=0.5, lift=LIFT((0, 1.4)), pitch=K((0, -30), (8, 0)), clips=[("sit", -10)])],     # sits up from the fall, laughing
  cam([-0.8, 2.4, -6.6], [9, 5.2, -1], push=0.05, fov=44), touch=[["dex", "bea"]], pop=129,
  sfx=[{"type": "yeah_kid", "at": 2, "gain": -2}])     # Dex: "Yeah!" (placeholder until a recording)

# ================================================================ 5. the reveal and Grandma (130-165)
S("ahead", 130, "hall", [DEX(8.1, -8.5, 180, "happyArcs", inMirror=False), REFL(0, face="proud")],
  cam([9.5, 5.2, -13.7], [12.8, 5.6, 0], push=0.08, fov=40), vfx=[MIRRORS(HALL_WINDOW, backdrop=HALL_BACK)])
S("ahead2", 134, "hall", [DEX(8.1, -8.5, 180, "happyArcs", inMirror=False), REFL(0, face="proud", faces=[(136, "happyArcs")])],      # faster cut (draft 13)
  cam([9.5, 5.0, -13.7], [11.2, 5.3, -4.5], push=0.1, fov=34), vfx=[MIRRORS(HALL_WINDOW, backdrop=HALL_BACK)], pop=138)
S("sheetoff", 139, "gran", [A("grandma", 12.6, -0.4, 115, "deadpan", clips=[("pullDown", L(139, 142) - 4)])],
  GRAN_CAM(0.1), vfx=[MIRRORS(GRAN_MIRROR(sheet={"color": "#d8c89a", "offAt": L(139, 143)}), backdrop=GRAN_BACK)], pop=147)
S("smiling", 148, "gran", [A("grandma", 11, -1.5, 90, "deadpan", inMirror=False, faces=[(156, "bigHappy")]), REFL(0, ch="grandma", face="deadpan", faces=[(151, "bigHappy")])],
  cam([14.8, 5.6, -3], [6, 5.8, -7.5], push=0.08, fov=40), vfx=[MIRRORS(GRAN_MIRROR(), backdrop=GRAN_BACK)], pop=152)
S("sowasshe", 153, "gran", [A("grandma", 11, -1.5, -30, "deadpan", faces=[(156, "bigHappy")])], close(11, -1.5, side=1, dist=7.2, h=5.4, ty=5.0, push=0.05), pop=157)
S("waveback", 159, "hall", [DEX(8.1, -8.5, 180, "neutralTalk", inMirror=False, faces=[(164, "happyArcs")], clips=[("wave", L(159, 164))]), REFL(0, face="happyArcs", clips=[("wave", L(159, 162) + 30)])],
  cam([9.5, 5.2, -13.7], [12.8, 5.6, 0], push=0.1, fov=40), vfx=[MIRRORS(HALL_MIRROR(), backdrop=HALL_BACK)], pop=164)

# ---------------------------------------------------------------- write
story = {"audio": "audio/mirror.wav", "names": ["Dex", "Bea", "Grandma"], "sfx": [], "endHoldFrames": 24, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
json.dump(TOUCH, open(os.path.join(HERE, "touch_ok.json"), "w"), indent=1)
print(f"wrote story.json: {len(shots)} shots; touching allowed in {len(TOUCH)}")
