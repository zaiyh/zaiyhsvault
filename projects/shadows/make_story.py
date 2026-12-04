"""Writes story.json for "shadows" (Never Let Your Shadow Go). One line per shot, with the word it starts on.
usage (studio folder): python3 projects/shadows/make_story.py && npx tsx scripts/build-video.ts projects/shadows
then the clipping check: npx tsx scripts/collide_check.ts projects/shadows/final.json --allow projects/shadows/touch_ok.json

Places: the oldTown street (night, morning, dusk), Dex's porch at night, the kitchen at night (the window).
Colour journey: blue night with warm lamps -> bright morning -> golden dusk -> dark night (lamps out, the Dark) -> warm
lamps back on at the end. Touching is allowed only where the script needs it (TOUCH): the Dark swallowing things,
Hollis grabbing Dex's arm, the shadows holding hands, the hug, the dog shadow jumping on.
"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(WT[i]["t"] * 30)
L = lambda i, j: fr(j) - fr(i)      # local frame of word j in a shot starting at word i
shots = []
TOUCH = {}

# ---------------------------------------------------------------- places
NIGHT_FIX = {"fog": {"color": "#1a2640", "density": 0.0045}}
SCENES = {
    "street": dict(set="oldTown", setParams={"night": True}, look="NIGHT_MOODY", lookOverrides=NIGHT_FIX, shadow={"focus": [0, 0, -2], "extent": 30}),
    "dark":   dict(set="oldTown", setParams={"night": True, "wet": 0.7}, look="NIGHT_MOODY", lookOverrides={"fog": {"color": "#101826", "density": 0.005}}, shadow={"focus": [0, 0, -2], "extent": 30}, cine={"exposure": 1.0}),
    "day":    dict(set="oldTown", setParams={"night": False, "wet": 0.2}, look="DAY_FAIR", shadow={"focus": [0, 0, 0], "extent": 30}),
    "dusk":   dict(set="oldTown", setParams={"night": False, "wet": 0.4, "clouds": 4}, look="GOLDEN_HOUR", shadow={"focus": [0, 0, 0], "extent": 30},
                   lookOverrides={"lights": {"hemi": {"sky": "#a8a8d8", "ground": "#6a4a38", "intensity": 1.15}, "key": {"color": "#ffb878", "intensity": 3.4, "from": [-0.75, 0.32, 0.58], "shadow": True}}}),
    "porch":  dict(set="oldTown", setParams={"night": True, "porch": True}, look="NIGHT_MOODY", lookOverrides=NIGHT_FIX, shadow={"focus": [0, 0, -1], "extent": 22}),
    "kitchen": dict(set="kitchen", setParams={"chairs": [{"x": -11.5, "z": -2.4, "yaw": 270}], "table": None, "window": {"z": -5.5, "width": 5, "y0": 6.0, "y1": 9.8, "glow": 0.25, "sky": "#16223c"}},
                    look="INTERIOR_CANDLE", shadow={"focus": [-8, 3, -4], "extent": 20}),
}
LAMP_Z = -3.4
def LAMPS(xs=(-26, -13, 0, 13, 26), out=None, on=None, **kw):
    """street lamps on the near kerb (arms reach over the sidewalk). out/on: {x: frame}"""
    out, on = out or {}, on or {}
    return {"type": "streetLamps", "lamps": [{"pos": [x, LAMP_Z], "yaw": 0, **({"outAt": out[x]} if x in out else {}), **({"onAt": on[x]} if x in on else {})} for x in xs], **kw}
PORCH_LAMP = lambda out=None: {"kind": "point", "pos": [2.6, 5.0, -1.8], "color": "#ffc070", "intensity": 0 if out == 0 else 46, "distance": 22}
FACE = lambda x, z, y=4.6, i=140: {"kind": "spot", "pos": [x + 2, y + 5, z + 9], "target": [x, y, z], "color": "#ffd8b0", "intensity": i, "angle": 16, "penumbra": 0.8}
RIM = {"kind": "rim", "from": [0.3, 0.5, -1], "target": [0, 4, 0], "color": "#9ab8ff", "intensity": 1.4}

def DARK(pos=(0, -40), dir_=0, adv=0, lean=0, apart=0, eyes=24, w=40, h=34, d=16, runners=0, run_range=45):
    v = {"type": "theDark", "pos": list(pos), "dir": dir_, "width": w, "height": h, "depth": d, "eyes": eyes}
    for k, x in (("advance", adv), ("lean", lean), ("apart", apart)):
        if x: v[k] = x
    if runners: v["runners"] = runners; v["runRange"] = run_range
    return v
K = lambda *pairs: [{"f": f, "v": v} for f, v in pairs]

# ---------------------------------------------------------------- actors
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {"character": ch, "pos": [x, z], **({} if yaw is None else {"yaw": yaw}), "faces": [{"f": 0, "v": face}] + [({"word": w, "v": v} if w >= 0 else {"f": -w, "v": v}) for w, v in faces]}
    if clips: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": w}) for c, w in clips]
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
FAR_WALKERS = lambda seed=1, mood="calm", walk=0.5: [crowd([-14, -20.4, 6, -19.0], 8, 90, seed, mood=mood, walk=walk, walkDir=90, bothWays=True)]

# ---------------------------------------------------------------- the shot writer
POPS = ["pop_soft_in", "pop_b", "pop_c", "pop_soft"]; WHOOSH = ["whoosh_air", "whoosh_short"]
_k = {"pop": 0, "whoosh": 0}
def nxt(kind):
    lst = POPS if kind == "pop" else WHOOSH; v = lst[_k[kind] % len(lst)]; _k[kind] += 1; return v
def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sfx=(), pop=None, talk=(), touch=None, lights=None, **over):
    for a in actors:                                   # faces must be alive: a second expression on anyone left on one
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR: a["faces"].append({"f": 14 + 7 * (len(shots) % 3), "v": PAIR[a["faces"][0]["v"]]})
    if talk and actors: actors[0]["talk"] = list(talk) if talk is not True else True
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    if lights is not None: s["lights"] = lights
    elif scene in ("street", "porch", "dark"): s["lights"] = [RIM]
    if vfx: s["vfx"] = list(vfx)
    if crowds: s["crowds"] = list(crowds)
    sx = list(sfx)
    if any(k.get("f") == -1 for k in camera["keys"]): sx.append({"type": nxt("whoosh"), "at": 0})
    if pop is not None: sx.append({"type": nxt("pop"), "word": pop})
    # world sound by rule: crickets under every night exterior, low wind wherever the Dark is on screen
    if scene in ("street", "porch", "dark"): sx.append({"type": "crickets_night", "at": 0, "dur": "shot", "gain": -16})
    if any(v.get("type") == "theDark" for v in vfx): sx.append({"type": "wind_low", "at": 0, "dur": "shot", "gain": -9})
    if sx: s["sfx"] = sx
    if "cine" in over: s["cine"] = {**s.get("cine", {}), **over.pop("cine")}
    s.update(over)
    if touch: TOUCH[s["id"]] = touch
    shots.append(s)
    return s

D_ = 0   # Dex's index in most shots
# ================================================================ 1. the world (0-71)
S("hook", 0, "street", [A("dex", 0, 2, 12, "worried", faces=[(4, "nervous")], look=[0.02, 0]), FOLLOW("dex", 0, "shocked", off=(2.2, -4.6), clips=[("cower", -10), ("peek", 6)])],
  close(0.3, 1.2, side=1.0, dist=9.2, ty=4.2, h=4.6, push=0.06), vfx=[LAMPS()], lights=[FACE(0, 2), RIM], cine={"dof": {"target": 0, "aperture": 0.0018}}, crowds=FAR_WALKERS(1))
S("everyone", 3, "street", [A("odell", -7, 3, 70, "dotSmile", path=[{"u": 0, "pos": [-7, 3]}, {"u": 1, "pos": [-3, 3]}], clips=[("walk", -100)]),
                            SH("odell", 0, 0, None, "happyArcs", follow={"actor": 0, "offset": [1.4, -3.4], "lag": 4, "mimic": True}),
                            A("coach", 8, 3.6, -80, "bigHappy", path=[{"u": 0, "pos": [8, 3.6]}, {"u": 1, "pos": [4.5, 3.6]}], clips=[("walk", -100)]),
                            SH("coach", 0, 0, None, "happyArcs", follow={"actor": 2, "offset": [-1.4, -3.4], "lag": 4, "mimic": True})],
  wide(0, 2, side=2, dist=24, h=6, ty=4.0, push=0.15), vfx=[LAMPS()], crowds=FAR_WALKERS(2), pop=5)
S("letgo", 10, "street", [A("hollis", 2, 3, 20, "smug"), FLAT("hollis", 0, "neutralTalk", stretch=2.2, dir_=200)],
  low(2, 1, side=4, dist=14, h=2.0, ty=3.6, push=0.12), vfx=[LAMPS()])
S("darkeyes", 18, "street", [], cam([4, 14, -150], [2, 4.5, 8], push=0.04, fov=24, hh=0.2), vfx=[LAMPS(), DARK(pos=(4, -150), eyes=30, h=26)],
  sfx=[{"type": "riser_fear", "word": 18}])
S("scared", 22, "street", [A("dex", 0, 2, -10, "deadpan", look=[0.03, 0]), FOLLOW("dex", 0, "shocked", off=(2.2, -4.6), clips=[("cower", -10)], look=[0.0, 0.0])],
  med(0, 0.5, side=-2.5, dist=11, push=0.2), vfx=[LAMPS()], lights=[FACE(0, 2), RIM], pop=27)
S("dex", 29, "street", [A("dex", 0, 2, 8, "neutralTalk", faces=[(31, "smug")]), FOLLOW("dex", 0, "worried", clips=[("peek", -4)])],
  close(0, 2, side=0.8, dist=7.6, push=0.06), vfx=[LAMPS()], lights=[FACE(0, 2), RIM], talk=[29, 32])
S("heels", 33, "street", [A("dex", 0, 2, 0, "deadpan"), FLAT("dex", 0, "shocked", stretch=0.75, dir_=180)],
  cam([0, 1.4, 0.6], [3.4, 2.6, 9.5], push=0.06, fov=44), vfx=[LAMPS()], pop=39)
S("hollis", 40, "street", [A("hollis", -2, 4, 15, "smug", faces=[(45, "proud")]), SH("hollis", 2.6, -0.6, -10, "smug", scale=2.4)],
  low(0, 2, side=1.5, dist=12, h=1.6, ty=8.5, push=0.12), vfx=[LAMPS(xs=(-26, -13, 13, 26))], lights=[FACE(-2, 4), RIM], pop=43)
S("karate", 47, "street", [SH("hollis", -2, -0.5, 90, "angryTalk", sil={"color": "#2a3858"}, scale=2.4, clips=[("karateKick", L(47, 48))])],
  cam([0, 7, 0], [2, 2.2, 24], push=0.1, fov=50, shake=IMPACT(L(47, 48) + 4, 0.5)), vfx=[LAMPS(xs=(-26, -13, 13, 26))], sfx=[{"type": "whoosh_quick", "word": 48}])
S("moth", 49, "street", [A("dex", -3, 2, 15, "deadpan", faces=[(53, "blank")]), SH("dex", 1, 0, 90, "scream", path=[{"word": 51, "pos": [1, 0]}, {"u": 1, "pos": [6.5, 0.5]}], clips=[("runLeaning", -100)])],
  med(0, 1, side=1, dist=13, push=0.18), vfx=[LAMPS(), {"type": "props", "items": [{"size": [0.35, 0.12, 0.25], "pos": [0.6, 5.6, -2.0], "color": "#f2ead8", "glow": 0.6}]}], pop=54)
S("clock", 55, "dusk", [], cam([-16, 24, -48], [-6, 8, 4], push=0.1, fov=26), vfx=[LAMPS(on={x: L(55, 59) + i * 4 for i, x in enumerate((-26, -13, 0, 13, 26))}, intensity=30)],
  sfx=[{"type": "clock_tick", "at": 0}])
S("lampson", 59, "street", [A("odell", -6, 2, 30, "dotSmile"), A("coach", 4, 3, -20, "bigHappy")],
  wide(0, -2, side=-4, dist=26, h=6.5, ty=4.0, push=0.18), vfx=[LAMPS(on={x: i * 3 for i, x in enumerate((-26, -13, 0, 13, 26))})], crowds=FAR_WALKERS(3), pop=62)
S("holdon", 64, "street", [A("dex", 0, 2, 0, "smug"), FLAT("dex", 0, "happyArcs", stretch=1.8, dir_=190)],
  cam([0, 1.0, -0.5], [4, 9.5, 11], push=0.12, fov=44), vfx=[LAMPS()], pop=70)
S("dogwalk", 72, "street", [A("odell", -5, 3, 20, "dotSmile", clips=[("wave", L(72, 75))]),
                            SH("odell", -1, 1.5, 90, "happyArcs", path=[{"u": 0, "pos": [-1, 1.5]}, {"u": 1, "pos": [5, 1.5]}], clips=[("walk", -100)]),
                            A("biscuit", 1.2, 4.8, 90, "happyArcs", path=[{"u": 0, "pos": [1.2, 4.8]}, {"u": 1, "pos": [7.2, 4.8]}], clips=[("walk", -100), ("wag", 0)])],
  med(1, 2.5, side=-1, dist=15, push=0.22), vfx=[LAMPS()], lights=[FACE(-5, 3), RIM], pop=77)

# ================================================================ 2. lamps go out (78-154)
S("monday", 78, "street", [], cam([0, 6.8, LAMP_Z + 1.3], [3.5, 5.0, 6], push=0.1, fov=40), vfx=[LAMPS(out={0: L(78, 86) + 2})],
  sfx=[{"type": "click", "word": 86}, {"type": "transition", "at": 0}])
S("morning", 88, "day", [A("odell", -2.5, 2, 30, "worried", faces=[(95, "shocked")]), A("biscuit", 2.0, 3.5, -60, "neutralTalk", castShadow=False, look=[0, 0.04], faces=[(94, "worried")])],
  med(0, 2.5, side=2, dist=13, push=0.2), crowds=FAR_WALKERS(4), sfx=[{"type": "transition", "at": 0}], pop=95)
S("barking", 97, "day", [A("biscuit", 0, 2, -40, "angryTalk", castShadow=False, clips=[("bark", 0)], look=[0, 0.05])],
  low(0, 2, side=2, dist=6, h=0.8, ty=1.8, push=0.06, fov=44), sfx=[{"type": "pop_b", "word": 99}] + [{"type": "dog_bark", "at": f} for f in (2, 16, 30, 44)])
S("tuesday", 105, "dusk", [], wide(0, -4, side=0, dist=34, h=6, ty=5.5, push=0.12), vfx=[LAMPS(out={-13: L(105, 107) + 2, 0: L(105, 108) + 2, 13: L(105, 109) + 2}, intensity=30)],
  sfx=[{"type": "transition", "at": 0}, {"type": "click", "word": 107}, {"type": "click", "word": 108}, {"type": "click", "word": 109}])
S("pushups", 111, "dusk", [A("coach", -5, 3, 25, "bigHappy", prop="item", item={"kind": "donut"}, clips=[("presentPlate", -20)]),
                           SH("coach", 0.5, 1.5, 90, "determined", clips=[("pushUp", 0)])],
  cam([0, 2.4, 1.5], [0, 3.6, 16], push=0.18, fov=40), pop=119)
S("donuts", 122, "dusk", [A("coach", 0, 2, 10, "eyesClosedTalk", faces=[(124, "bigHappy")], prop="item", item={"kind": "donut"}, clips=[("presentPlate", -20)])],
  close(0, 2, side=-1, dist=7.6, push=0.06), pop=124)
S("notice", 126, "dusk", [A("coach", -3, 2, 20, "laugh", prop="item", item={"kind": "donut"}, clips=[("presentPlate", -20)]), SH("coach", 2.5, 0.5, 90, "happyArcs", clips=[("pushUp", 0)])],
  med(-0.5, 1.5, side=2, dist=13, push=0.2))
S("hollisdid", 131, "street", [SH("hollis", 0, 0, 160, "suspicious", sil={"color": "#2a3858"}, scale=2.4, look=[0.02, -0.02])],
  cam([0, 9.6, 0], [-2.5, 6.8, 11], push=0.05, fov=44), vfx=[LAMPS(xs=(-26, -13, 13, 26))], pop=133)
S("chase", 134, "street", [SH("hollis", 0, -6, 180, "angryTalk", scale=2.4, path=[{"u": 0, "pos": [0, -6]}, {"u": 1, "pos": [0, -16]}], clips=[("runLeaning", -100)])],
  wide(0, -12, side=3, dist=36, h=9, ty=9, push=0.1), vfx=[LAMPS(xs=(-26, 26))], sfx=[{"type": "whoosh_air", "word": 135}])
S("cameback", 140, "street", [SH("hollis", 0, -14, 0, "gloomy", scale=2.4, sil={"blackEye": "L"}, path=[{"u": 0, "pos": [0, -14]}, {"u": 1, "pos": [0, -6]}], clips=[("walk", -100)])],
  wide(0, -8, side=-3, dist=34, h=8, ty=8, push=0.1), vfx=[LAMPS(xs=(-26, 26))], pop=145)
S("blackeye", 147, "street", [SH("hollis", 0, 0, 0, "gloomy", scale=2.4, sil={"blackEye": "L"})],
  cam([0, 10.7, 0], [0, 11.0, 7.5], push=0.04, fov=34, hh=0.2), vfx=[LAMPS(xs=(-26, 26))], pop=152)

# ================================================================ 3. Dad (155-210)
S("porch", 155, "porch", [A("dad", 2.6, 0.4, 0, "deadpan", look=[0, -0.03])],
  wide(1, -1, side=-3, dist=22, h=5, ty=4.5, push=0.15), lights=[PORCH_LAMP(), RIM], sfx=[{"type": "transition", "at": 0}])
S("noshadow", 165, "porch", [A("dad", 2.6, 0.4, 0, "deadpan", castShadow=False), A("dex", -2.6, 0.6, 20, "worried"), FLAT("dex", 1, "worried", stretch=1.2, dir_=200)],
  cam([0, 0.8, 0], [0.5, 2.2, 10], push=0.1, fov=46), lights=[PORCH_LAMP(), RIM], pop=168)
S("storm", 170, "street", [A("dad", 0, 2, 0, "shocked", faces=[(175, "hollowShock")]), SH("dad", 1.5, -1, 180, "scream", path=[{"word": 173, "pos": [1.5, -1]}, {"u": 1, "pos": [3, -14]}], clips=[("runLeaning", -100)])],
  med(0.5, 0, side=2, dist=14, push=0.18, shake=IMPACT(L(170, 175), 0.8)), vfx=[{"type": "rain", "count": 1400, "opacity": 0.3, "width": 0.022}], lights=[FACE(0, 2)],
  cine={"saturation": 0.6, "contrast": 1.2}, sfx=[{"type": "thunder", "word": 175}, {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -4}])
S("hat", 180, "porch", [A("dad", 2.6, 0.4, 35, "deadpan", look=[-0.02, -0.02])],
  close(2.6, 0.4, side=1.2, dist=6.6, h=5.0, ty=4.8, push=0.05), lights=[PORCH_LAMP(), FACE(2.6, 0.4, 4.8, 90), RIM])
S("watching", 192, "porch", [A("dad", 0, 0.4, 180, "deadpan")],
  cam([0, 8, 120], [-1.5, 5.6, -3.5], push=0.04, fov=40), lights=[PORCH_LAMP(), RIM], vfx=[DARK(pos=(0, 160), dir_=180, eyes=10, h=24)])
S("window", 195, "kitchen", [A("dex", -11.0, -2.4, 270, "neutralTalk", silhouette={"color": "#2a3858"}, clips=[("sit", -10), ("watchStill", -10)], look=[-0.02, -0.04])],
  med(-11, -2.4, side=6, dist=10, h=4.6, ty=4.0, push=0.15, fov=44), touch=[["dex", "set"]],
  lights=[{"kind": "spot", "pos": [-20, 9, -5.5], "target": [-10, 1, -2.4], "color": "#6a8ad8", "intensity": 900, "angle": 14, "penumbra": 0.8, "gobo": "window"},
          {"kind": "point", "pos": [4, 6, 2], "color": "#ffb070", "intensity": 60}], sfx=[{"type": "transition", "at": 0}])
S("stare", 203, "kitchen", [A("dex", -11.0, -2.4, 270, "neutralTalk", silhouette={"color": "#2a3858"}, clips=[("sit", -10), ("watchStill", -10)], look=[-0.03, -0.04])],
  close(-11, -2.4, side=4.5, dist=4.5, h=5.0, ty=4.4, push=0.04, fov=40), touch=[["dex", "set"]],
  lights=[{"kind": "spot", "pos": [-20, 9, -5.5], "target": [-10, 1, -2.4], "color": "#6a8ad8", "intensity": 900, "angle": 14, "penumbra": 0.8, "gobo": "window"}, {"kind": "point", "pos": [4, 6, 2], "color": "#ffb070", "intensity": 60}])

# ================================================================ 4. Thursday: the Dark (211-272)
ALL_OUT = L(211, 218)
S("thursday", 211, "street", [], wide(0, -6, side=0, dist=36, h=7, ty=6.5, push=0.12), vfx=[LAMPS(out={x: ALL_OUT for x in (-26, -13, 0, 13, 26)})],
  crowds=FAR_WALKERS(5, mood="worried", walk=0.2), sfx=[{"type": "transition", "at": 0}, {"type": "click", "word": 218}])
S("hill", 221, "dark", [], cam([4, 30, -150], [0, 6, 8], push=0.06, fov=34, shake=RUMBLE(10, 50)),
  vfx=[DARK(pos=(4, -170), adv=K((0, 0), (L(221, 228), 40)), eyes=36, w=56, h=46)], sfx=[{"type": "riser_fear", "at": 0}])
S("church", 228, "dark", [], low(-16, -48, side=6, dist=34, h=2, ty=24, push=0.08, fov=50, shake=RUMBLE(0, 50, 0.3)),
  vfx=[DARK(pos=(-14, -72), eyes=30, w=48, h=44)], touch=[["theDark", "set"]])
S("bakery", 234, "dark", [], cam([-17, 5.5, -25], [-12, 4.5, -6], push=0.1, fov=46, shake=RUMBLE(0, 40, 0.3)),
  vfx=[DARK(pos=(-17, -40), adv=K((0, 0), (L(234, 238) + 8, 16)), eyes=16, w=34, h=28)], sfx=[{"type": "whoosh_air", "word": 235}])
S("busstop", 239, "dark", [], cam([22, 3.5, -1.6], [16, 3.5, 12], push=0.1, fov=46),
  vfx=[DARK(pos=(22, -26), adv=K((0, 0), (L(239, 242) + 10, 24)), eyes=12, w=30, h=26)], sfx=[{"type": "whoosh_short", "word": 241}])
SWALLOW = L(243, 248) + 6
S("swallowpush", 243, "dark", [SH("coach", 1.5, 1.5, 90, "determined", clips=[("pushUp", 0)], scale=K((0, 1), (SWALLOW - 1, 1), (SWALLOW + 4, 0.02))),
                               A("coach", -6, 3, 30, "eyesClosedTalk", prop="item", item={"kind": "donut"}, clips=[("lieBack", -10)])],
  cam([0, 2.5, 1.5], [0, 4.5, 17], push=0.12, fov=44), vfx=[DARK(pos=(4, -22), adv=K((0, 0), (SWALLOW, 16)), eyes=10, w=28, h=22)],
  lights=[FACE(-6, 3, 1.2, 60), RIM], touch=[["coach", "theDark"]])
S("lay", 249, "dark", [A("coach", 2.5, 0, 90, "deadpan", faces=[(252, "blank")], prop="item", item={"kind": "donut"}, clips=[("lieBack", -10)])],
  cam([0.5, 0.6, 0], [3.5, 7.5, 7], push=0.08, fov=40), lights=[FACE(0.5, 0, 0.8, 70)], pop=254)
S("kick", 256, "dark", [SH("hollis", -6, 2, 90, "angryTalk", scale=2.4, sil={"blackEye": "L"}, clips=[("karateKick", L(256, 260))]), A("hollis", -12, 5, 40, "shocked")],
  cam([2, 7, -4], [-2, 5.5, 24], push=0.1, fov=46, shake=IMPACT(L(256, 260) + 4, 0.6)), vfx=[DARK(pos=(10, -18), eyes=14, w=30, h=26)], lights=[FACE(-12, 5), RIM], sfx=[{"type": "whoosh_quick", "word": 260}])
S("gone", 263, "dark", [A("hollis", 0, 2, 20, "hollowShock")], close(0, 2, side=-1, dist=7.4, push=0.05, shake=IMPACT(0, 0.5)), lights=[FACE(0, 2), RIM], sound="hit")
S("grab", 264, "dark", [A("hollis", -2.3, 2, 70, "scream", clips=[("reachForward", L(264, 265))]), A("dex", 2.3, 2, -70, "shocked"), FOLLOW("dex", 1, "shocked", off=(2.2, -4.6), clips=[("cower", -10)])],
  med(0, 2, side=1, dist=15, h=5.0, ty=4.6, push=0.2), lights=[FACE(0, 2), RIM], touch=[["hollis#0", "dex#1"]], pop=265)
S("dontlet", 268, "dark", [A("hollis", 0, 2, 15, "scream", talkStyle="shout")], close(0, 2, side=1, dist=8.4, h=5.6, ty=5.2, push=0.05, shake=IMPACT(0, 0.3)), lights=[FACE(0, 2), RIM], talk=[268, 272])

# ================================================================ 5. the porch (273-355)
PD = (0, 30)    # where the Dark stands in front of the porch (it faces the house: dir 180)
S("rolledup", 273, "porch", [A("dex", -2.6, 0, 0, "shocked"), A("dad", 2.6, 0.4, 0, "determined")],
  wide(0, 4, side=-14, dist=26, h=7, ty=6, push=0.12, shake=RUMBLE(0, 60)), vfx=[DARK(pos=(0, 44), dir_=180, adv=K((0, 0), (L(273, 280), 12)), eyes=20, w=40, h=30)],
  lights=[PORCH_LAMP(), RIM], sfx=[{"type": "transition", "at": 0}])
S("stepped", 281, "porch", [A("dex", -2.6, -1.5, 180, "shocked"), A("dad", 2.0, 0.0, 180, "determined", path=[{"word": 282, "pos": [2.0, 0.0]}, {"u": 1, "pos": [-1.0, 1.0]}], clips=[("walk", -100)])],
  cam([0, 4, 0], [9, 4.5, -4], push=0.12, fov=46), vfx=[DARK(pos=PD, dir_=180, eyes=16)], lights=[PORCH_LAMP(), RIM])
S("noshadow2", 287, "porch", [A("dad", -1.0, 1.0, 180, "determined"), A("dex", -2.6, -1.5, 180, "worried")],
  low(-1.0, 1.0, side=-1.5, dist=-8, h=1.0, ty=6, push=0.06), vfx=[DARK(pos=PD, dir_=180, eyes=22)], lights=[PORCH_LAMP()], pop=289)
S("holdonto", 292, "porch", [A("dad", -1.0, 1.0, 0, "determined", look=[-0.02, 0])], close(-1.0, 1.0, side=-1.2, dist=7.0, push=0.05), lights=[PORCH_LAMP(), FACE(-1.0, 1.0), RIM], talk=[292, 296])
S("pulling", 297, "porch", [A("dex", -2.6, -1.5, 180, "worried", clips=[("braceWind", -4)]), SH("dex", -2.0, 1.2, 180, "determined", clips=[("tugForward", -4)])],
  med(-2.6, 0, side=7, dist=4, h=4.2, ty=3.8, push=0.15), vfx=[DARK(pos=PD, dir_=180, eyes=16)], lights=[PORCH_LAMP(), RIM], touch=[["dex#0", "dex#1"]])
S("toward", 302, "porch", [SH("dex", -2.0, 1.2, 180, "determined", clips=[("tugForward", -4)])],
  cam([-2.0, 4.5, 1.2], [-4.5, 4.6, 6], push=0.04, fov=40), vfx=[DARK(pos=PD, dir_=180, eyes=26)], lights=[PORCH_LAMP()], pop=307)
S("rule", 309, "porch", [A("dex", -2.6, -1.5, 30, "worried", faces=[(314, "thinking")])], close(-2.6, -1.5, side=1, dist=7.2, push=0.05), lights=[PORCH_LAMP(), FACE(-2.6, -1.5), RIM])
S("letgo", 316, "porch", [A("dex", -2.6, -1.5, 180, "determined"), SH("dex", -2.0, 1.2, 180, "happyArcs", clips=[("tugForward", -4)])],
  cam([-2.6, 3, 0], [-9, 4.2, 4], push=0.08, fov=42), vfx=[DARK(pos=PD, dir_=180, eyes=16)], lights=[PORCH_LAMP(), RIM], touch=[["dex#0", "dex#1"]], sfx=[{"type": "pop_soft", "word": 317}])
S("ran", 319, "porch", [SH("dex", -2.0, 1.2, 180, "determined", path=[{"u": 0, "pos": [-2.0, 1.2]}, {"u": 1, "pos": [-1.5, 22]}], clips=[("runLeaning", -100)])],
  cam([-2, 4, 14], [-2, 5.5, -4.0], push=0.04, fov=46), vfx=[DARK(pos=PD, dir_=180, eyes=16)], lights=[PORCH_LAMP()], touch=[["dex", "theDark"], ["dex", "set"]], sfx=[{"type": "whoosh_air", "word": 321}])
S("shouted", 326, "porch", [A("dad", -1.0, 1.0, 10, "scream", talkStyle="shout")], close(-1.0, 1.0, side=1.5, dist=7.2, push=0.05, shake=IMPACT(0, 0.3)), lights=[PORCH_LAMP(), FACE(-1.0, 1.0)], talk=[326, 329])
S("leaned", 330, "porch", [A("dad", -1.0, 1.0, 180, "determined")],
  cam([-1.6, 12, 14], [-3, 2.0, -4.5], push=0.05, fov=55), vfx=[DARK(pos=(0, 22), dir_=180, lean=K((0, 0), (L(330, 333) + 10, 0.8)), eyes=12)], lights=[PORCH_LAMP()])
S("stopped", 336, "porch", [], cam([0, 14, 18], [-1, 5, 3], push=0.03, fov=36, hh=0.1), vfx=[DARK(pos=(0, 22), dir_=180, lean=0.8, eyes=30)], lights=[PORCH_LAMP()], sfx=[{"type": "pop_soft_in", "word": 337}])
OUT = [{"u": 0, "pos": [0, 14]}, {"u": 1, "pos": [0, 8]}]
S("walkedout", 338, "porch", [SH("dex", 0.4, 14, 180, "neutralTalk", sil={"color": "#2a3858"}, path=[{"u": 0, "pos": [2.2, 15]}, {"u": 1, "pos": [2.2, 9]}], clips=[("walk", -100), ("holdHandR", -10)]),
                              SH("dad", -2.2, 15, 180, "neutralTalk", sil={"color": "#2a3858"}, path=[{"u": 0, "pos": [-2.2, 15]}, {"u": 1, "pos": [-2.2, 9]}], clips=[("walk", -100), ("holdHandL", -10)])],
  cam([0, 5, 12], [-1, 4.4, -3.5], push=0.06, fov=36), vfx=[DARK(pos=(0, 24), dir_=180, lean=0.5, eyes=14)], lights=[PORCH_LAMP()], touch=[["dex", "dad"]])
S("myshadow", 342, "porch", [SH("dex", 2.2, 8, 180, "happyArcs", sil={"color": "#2a3858"}, clips=[("holdHandR", -10)])], close(2.2, 8, side=0.5, dist=-7.0, push=0.05), vfx=[DARK(pos=(0, 24), dir_=180, lean=0.5, eyes=10)], lights=[PORCH_LAMP()])
S("hands", 344, "porch", [SH("dex", 2.2, 9, 180, "happyArcs", sil={"color": "#2a3858"}, path=[{"u": 0, "pos": [2.2, 9]}, {"u": 1, "pos": [2.2, 5]}], clips=[("walk", -100), ("holdHandR", -10)]),
                          SH("dad", -2.2, 9, 180, "happyArcs", sil={"color": "#2a3858"}, path=[{"u": 0, "pos": [-2.2, 9]}, {"u": 1, "pos": [-2.2, 5]}], clips=[("walk", -100), ("holdHandL", -10)])],
  cam([0, 3.6, 6], [0.5, 4.0, -6.0], push=0.12, fov=44), vfx=[DARK(pos=(0, 24), dir_=180, lean=0.5, eyes=10)], lights=[PORCH_LAMP()], touch=[["dex", "dad"]], pop=348)
S("brim", 352, "porch", [SH("dad", -2.2, 5, 180, "happyArcs", clips=[("holdHandL", -10)])], close(-2.2, 5, side=-1.2, dist=-6.6, h=5.4, ty=5.2, push=0.04), lights=[PORCH_LAMP()], pop=354)

# ================================================================ 6. the Dark comes apart (356-411)
S("apart", 356, "porch", [SH("dex", 2.2, 5, 180, "happyArcs", clips=[("holdHandR", -10)]), SH("dad", -2.2, 5, 180, "happyArcs", clips=[("holdHandL", -10)])],
  cam([0, 8, 18], [0.5, 4.0, -5.0], push=0.08, fov=50), vfx=[DARK(pos=(0, 26), dir_=180, apart=K((0, 0), (L(356, 361) + 4, 0), (L(356, 361) + 60, 0.9)), runners=80, run_range=50)],
  lights=[PORCH_LAMP()], touch=[["dex", "dad"]], sfx=[{"type": "riser", "word": 360, "lead": 1.0}])
S("running", 362, "dark", [], wide(0, -6, side=2, dist=30, h=9, ty=4, push=0.15), vfx=[DARK(pos=(0, -20), apart=K((0, 0.35), (L(362, 366) + 30, 1.0)), runners=140, run_range=60)],
  touch=[["theDark", "set"]], crowds=FAR_WALKERS(6, mood="stunned", walk=0))
JUMP = L(367, 370)
S("dogjump", 367, "street", [A("biscuit", 2, 2, -30, "worried", faces=[(372, "happyArcs")], clips=[("wag", L(367, 371))]), A("odell", -3.5, 1, 30, "worried", faces=[(372, "bigHappy")]),
                             A("biscuit", 7, 1.5, -90, "happyArcs", silhouette={}, path=[{"u": 0, "pos": [7, 1.5]}, {"f": JUMP + 12, "pos": [2.6, 2]}],
                               lift=[{"f": JUMP, "y": 0}, {"f": JUMP + 6, "y": 1.6}, {"f": JUMP + 12, "y": 0}], scale=K((JUMP + 11, 1), (JUMP + 14, 0.02)))],
  med(1, 2, side=1, dist=12, push=0.2), vfx=[LAMPS(xs=(-13, 13))], lights=[FACE(1, 2), RIM], touch=[["biscuit", "biscuit"]], pop=371)
S("pushback", 375, "street", [SH("coach", 0.5, 1.5, 90, "happyArcs", clips=[("pushUp", 0)]), A("coach", -6, 3, 30, "bigHappy", prop="item", item={"kind": "donut"}, clips=[("lieBack", -10)])],
  cam([-1, 2.0, 2], [0, 4.0, 15], push=0.16, fov=44), vfx=[LAMPS(xs=(-13, 13))], lights=[FACE(-6, 3, 1.2, 60), RIM], pop=379)
S("lasteye", 382, "street", [SH("hollis", 2.5, -4, 0, "smug", scale=2.4, sil={"blackEye": "L"}, path=[{"u": 0, "pos": [2.5, -6]}, {"u": 1, "pos": [2.5, -2]}], clips=[("walk", -100)]),
                             A("hollis", -3.5, 3, 30, "bigHappy")],
  low(0, 0, side=2, dist=15, h=1.6, ty=7.5, push=0.12), vfx=[LAMPS(xs=(-13, 13))], lights=[FACE(-3.5, 3), RIM], pop=388)
S("never", 392, "street", [], wide(0, -6, side=-3, dist=34, h=8, ty=6, push=0.15), vfx=[LAMPS(on={x: 8 + i * 3 for i, x in enumerate((-26, -13, 0, 13, 26))})],
  crowds=FAR_WALKERS(7, walk=0.5), sfx=[{"type": "transition", "at": 0}])
HOME = [SH("odell", -7.5, -2, 0, "happyArcs", path=[{"u": 0, "pos": [-7.5, -12]}, {"u": 1, "pos": [-7.5, -1]}], clips=[("walk", -100)]),
        SH("coach", 8.5, -2, 0, "happyArcs", path=[{"u": 0, "pos": [8.5, -13]}, {"u": 1, "pos": [8.5, -1]}], clips=[("walk", -100)]),
        SH("dad", -3, -8, 0, "happyArcs", path=[{"u": 0, "pos": [-3, -9]}, {"u": 1, "pos": [-3, -2]}], clips=[("walk", -100)]),
        SH("hollis", 4, -9, 0, "happyArcs", path=[{"u": 0, "pos": [4, -13]}, {"u": 1, "pos": [4, -5]}], clips=[("walk", -100)])]
S("findway", 398, "street", HOME, wide(0, -3, side=2, dist=26, h=6, ty=4.5, push=0.15), vfx=[LAMPS()], pop=408)

# ================================================================ 7. the reveal and the coda (412-494)
S("neverscared", 412, "porch", [A("dex", -2.6, -1.0, 0, "smug"), SH("dex", 1.8, -1.6, -10, "proud")], med(-0.4, -1.2, side=1, dist=12, push=0.2), lights=[PORCH_LAMP(), FACE(-2.6, -1), RIM])
S("hiding", 420, "street", [A("dex", 0, 2, 0, "deadpan"), FLAT("dex", 0, "shocked", stretch=0.75, dir_=180)], cam([0, 0.6, 0.6], [2.6, 1.6, 6.5], push=0.06, fov=40), vfx=[LAMPS()],
  cine={"saturation": 0.7}, sfx=[{"type": "transition", "at": 0}])
S("pastme", 428, "street", [A("dex", 0, 2, 0, "deadpan"), FOLLOW("dex", 0, "determined", clips=[("peek", -4)], look=[0.03, -0.02])],
  cam([1, 4.8, -0.6], [-1.6, 5.0, -7.5], push=0.04, fov=42), vfx=[LAMPS()], lights=[RIM], pop=430)
S("climbed", 433, "porch", [A("dad", 0, 0.4, 0, "shocked", faces=[(437, "happyArcs")]),
                            SH("dad", 1.4, 7, 180, "happyArcs", path=[{"u": 0, "pos": [1.4, 7]}, {"word": 436, "pos": [1.0, 1.3]}], clips=[("walk", -100)],
                               scale=K((L(433, 436) + 4, 1), (L(433, 437) + 6, 0.02)))],
  med(0.5, 0.8, side=2, dist=13, push=0.2), lights=[PORCH_LAMP(), FACE(0, 0.4), RIM], touch=[["dad", "dad"]], pop=437)
S("stepout", 440, "porch", [A("dad", 0, 0.4, 0, "happyArcs", path=[{"word": 449, "pos": [0, 0.4]}, {"u": 1, "pos": [0, 8.5]}], clips=[("walk", -100)]), FLAT("dad", 0, "happyArcs", stretch=1.6, dir_=180)],
  wide(0, 3, side=4, dist=22, h=5, ty=4, push=0.15), lights=[PORCH_LAMP(), RIM], sfx=[{"type": "screen_door", "word": 449, "gain": -4}])
S("hug", 456, "porch", [A("dad", -1.1, 1.2, 90, "happyArcs", clips=[("hug", L(456, 458))]), A("dex", 1.1, 1.2, -90, "happyArcs", clips=[("hug", L(456, 458))])],
  close(0, 1.2, side=0.5, dist=8.4, h=4.8, ty=4.4, push=0.05), lights=[PORCH_LAMP(), FACE(0, 1.2), RIM], touch=[["dad", "dex"]], sfx=[{"type": "pop_soft", "word": 462}])
S("twoshadows", 464, "porch", [A("dad", -4.6, 0.0, 15, "dotSmile"), A("dex", 4.6, 0.0, -15, "happyArcs"),
                               SH("dad", -2.2, -1.5, 0, "happyArcs", clips=[("holdHandL", -10)]), SH("dex", 2.2, -1.5, 0, "happyArcs", clips=[("holdHandR", -10)])],
  wide(0, -0.5, side=0, dist=20, h=5, ty=4.2, push=0.16), lights=[PORCH_LAMP(), RIM], touch=[["dad#2", "dex#3"]], pop=470)
S("stillsays", 476, "porch", [A("dad", -1.2, 0.2, 15, "smug", talkStyle="smile"), SH("dad", 4.4, -0.6, -10, "deadpan")],
  med(0.5, 0, side=-1, dist=11, push=0.15), lights=[PORCH_LAMP(), FACE(-1.2, 0.2), RIM], talk=[476, 484])
S("shakes", 485, "porch", [SH("dad", 0, -1.2, 0, "deadpan", clips=[("headShake", L(485, 491))])], close(0, -1.2, side=0.5, dist=7.0, h=5.2, ty=4.8, push=0.05), lights=[PORCH_LAMP()], pop=492)

# ---------------------------------------------------------------- write
story = {"audio": "audio/shadows.wav", "names": ["Dex", "Hollis", "Odell", "Coach", "Brann", "Bell", "Street", "Dark", "Mrs.", "Monday", "Tuesday", "Wednesday", "Thursday"],
         "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
json.dump(TOUCH, open(os.path.join(HERE, "touch_ok.json"), "w"), indent=1)
print(f"wrote story.json: {len(shots)} shots; touching allowed in {len(TOUCH)}")
