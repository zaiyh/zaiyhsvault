"""Writes story.json for "sheriff" (I BECAME A WILD WEST SHERIFF...). One block per shot, with the word it starts on.
usage (studio folder): python3 projects/sheriff/make_story.py && npx tsx scripts/build-video.ts projects/sheriff

Built on lab/TEMPLATE.md (Cars v2 + Mirror draft 16): voice at 1.12x (221 wpm, zaiyh wants it as fast as possible), a cut about
every 1.4 s, Warrior risers on the hook and every hype moment, kid reactions, pop-out punches, haze and walking townspeople
outdoors, depth of field on close shots, faces alive, nobody walks through anything.
Engine pieces added for this video: set westTown (both rows, church, corral, tumbleweeds), look WEST_DAY, species horse,
gear cowboyHat / holster / bowler / bonnet, jewelry star, crowd palette "west", objects phone / juiceBox / barrel / barrelLid /
sign / paintPot, objects spin and tilt.
Staging (street along x, the camera side is +z): me at (0.5, 1.2) facing Bart; Bart at (6, -4.6) with the trough right behind
him (set trough at x 6, z -7.4); the sheriff's barrel at (-3.5, 3.6); Bart's horse at (-6, -5.6); the gang at x 12-17.
Colour journey: hot afternoon (the stand-off) -> golden late light (the star) -> cool early morning (three more outlaws).
"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(WT[i]["t"] * 30)
shots, TOUCH, CUES = [], {}, []
L = lambda i, j: fr(j) - fr(i)                      # local frame of word j in a shot starting on word i

# ---------------------------------------------------------------- looks
HAZE = {"fog": {"color": "#e8d2b2", "density": 0.0055}}          # template: outdoor haze about 0.006
GOLD = {"fog": {"color": "#e8b890", "density": 0.0055}, "lights": {"hemi": {"sky": "#a8a8d8", "ground": "#6a4a38", "intensity": 1.15},
        "key": {"color": "#ffb878", "intensity": 3.4, "from": [-0.75, 0.32, 0.58], "shadow": True}}}
MORNING = {"fog": {"color": "#c8d0e0", "density": 0.007}, "lights": {"hemi": {"sky": "#b8c8f0", "ground": "#7a6a5a", "intensity": 1.0},
           "key": {"color": "#ffd8b0", "intensity": 2.6, "from": [0.7, 0.35, 0.55], "shadow": True}}}
SCENES = {
    "town":    dict(set="westTown", look="WEST_DAY", lookOverrides=HAZE),
    "gold":    dict(set="westTown", look="GOLDEN_HOUR", lookOverrides=GOLD),
    "morning": dict(set="westTown", look="WEST_DAY", lookOverrides=MORNING),
}
FACEKEY = lambda x, z, i=110, c="#ffe6c8": {"kind": "spot", "pos": [x + 2.5, 8.0, z + 8], "target": [x, 4.6, z], "color": c, "intensity": i, "angle": 16, "penumbra": 0.7}

# ---------------------------------------------------------------- people
ME, BART, BARREL, HORSE = (0.5, 1.2), (6.0, -4.6), (-5.6, 4.6), (-6.0, -5.6)
YAW = lambda a, b: math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))   # facing from a towards b
ME_YAW, BART_YAW = YAW(ME, BART), YAW(BART, ME)
PAIR = {"neutralTalk": "smug", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank",
        "smug": "happyArcs", "dotSmile": "happyArcs", "happyArcs": "dotSmile", "grin": "catSmile", "catSmile": "grin", "cheeky": "smug", "proud": "dotSmile",
        "thinking": "suspicious", "suspicious": "thinking", "determined": "deadpan", "surprised": "shocked", "shocked": "surprised", "awkward": "sweatSmile",
        "sweatSmile": "awkward", "hollowShock": "scream", "scream": "hollowShock", "starstruck": "bigHappy", "mouthSmall": "blank", "angryTalk": "angryFrown",
        "angryFrown": "angryTalk", "fuming": "angryTalk", "dizzy": "hollowShock", "crying": "sobbing", "sobbing": "crying", "embarrassed": "awkward"}
MOODS = {"calm": ["happyArcs", "dotSmile", "grin", "neutralTalk", "catSmile", "thinking", "smug", "proud", "mouthSmall"],
         "worried": ["worried", "nervous", "shocked", "surprised", "awkward", "sweatSmile", "mouthSmall", "suspicious", "hollowShock"],
         "stunned": ["blank", "hollowShock", "mouthSmall", "shocked", "surprised", "dizzy", "deadpan"],
         "cheer": ["bigHappy", "laugh", "starstruck", "proud", "happyArcs", "grin", "catSmile"]}
def FACES_BG(i, mood, dur=90):
    m = MOODS[mood]; k = (i * 7 + len(shots) * 3) % len(m); step = 22 + (i * 13) % 19; off = (i * 11) % 9
    out = [{"f": 0, "v": m[k]}]
    for n in range(1, 6):
        if off + n * step < dur: out.append({"f": off + n * step, "v": m[(k + n * (2 + i % 3)) % len(m)]})
    return out
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), path=None, item=None, bg=None, board=False, **kw):
    a = {"character": ch, "pos": [x, z]}
    if yaw is not None and (not path or kw.pop("keepyaw", False)): a["yaw"] = yaw
    a["faces"] = FACES_BG(*bg) if bg else [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]
    if path: a["path"] = [{"f": f, "pos": [px, pz]} for f, px, pz in path]; a["pos"] = [path[0][1], path[0][2]]
    if item: a["prop"] = "item"; a["item"] = item
    if board: a["lift"] = [{"f": 0, "y": 0.6}]                    # standing on a boardwalk (0.6 high)
    cl = list(clips)
    if cl: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": -w - 1 if w < -1 else 0}) for c, w in cl]
    a.update(kw); return a
PHONE = {"kind": "phone", "scale": 0.9}
JUICE = {"kind": "juiceBox", "scale": 0.8}
def me(face="worried", faces=(), x=ME[0], z=ME[1], yaw=ME_YAW, star=False, item=None, **kw):
    return A("mestar" if star else "me", x, z, yaw, face, faces, item=item, **kw)
def bart(face="angryFrown", faces=(), x=BART[0], z=BART[1], yaw=BART_YAW, grape=False, **kw):
    return A("bartgrape" if grape else "bart", x, z, yaw, face, faces, **kw)
bartG = lambda *a, **k: bart(*a, grape=True, **k)   # Bart once the grape juice has burst over him
HORSE_A = lambda **kw: A("horse", HORSE[0], HORSE[1], 90, "neutralTalk", **kw)

# ---------------------------------------------------------------- camera (the Cars helpers: push-ins, arcs, whips)
def cam(target, frm, push=0.22, whip=None, shake=None, fov=47, rise=0, hh=0.35, to=None, arc=0):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.12) if near else push) for i in range(3)]; p1[1] += rise
    if arc:
        dx, dz = p1[0] - t[0], p1[2] - t[2]; c, s = math.cos(math.radians(arc)), math.sin(math.radians(arc))
        p1 = [t[0] + dx * c + dz * s, p1[1], t[2] - dx * s + dz * c]
    elif not to: p1[0] += 0.8 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 5, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    keys.append({"u": 1, "pos": p1, "target": t, "ease": "easeInOutSine" if not whip else "linear"})
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    if hh: c["handheld"] = {"ampDeg": hh}
    return c
def toward(p, d, frac):  # a point frac of the way from p towards d
    return [p[0] + (d[0] - p[0]) * frac, p[1] + (d[1] - p[1]) * frac]
IMPACT = lambda f=0, a=0.6: [{"f0": f, "f1": f + 10, "ampDeg": [a, a], "mode": "alt", "decay": 0.75}]
DOF = lambda t=0, ap=0.002, pulls=None: {"dof": {"target": t, "aperture": ap, **({"pulls": pulls} if pulls else {})}}
def close_on(x, z, facing, dist=7.6, side=1.2, h=4.9, ty=4.7, **kw):
    """a close-up from the side the character faces (so we see the face), a little off-axis"""
    a = math.radians(facing); fx, fz = math.sin(a), math.cos(a); sx, sz = fz, -fx
    return cam([x, ty, z], [x + fx * dist + sx * side, h, z + fz * dist + sz * side], **kw)
def ots(over, at, dist=3.2, h=5.6, ty=4.4, side=1.4, **kw):
    """over the shoulder of `over` looking at `at`"""
    dx, dz = at[0] - over[0], at[1] - over[1]; n = math.hypot(dx, dz); ux, uz = dx / n, dz / n
    return cam([at[0], ty, at[1]], [over[0] - ux * dist + uz * side, h, over[1] - uz * dist - ux * side], **kw)

# ---------------------------------------------------------------- background life
def crowd(area, n, facing=0, mood="calm", seed=1, **kw): return {"palette": "west", "count": n, "area": list(area), "facing": facing, "mood": mood, "seed": seed, **kw}
def FAR_WALK(seed=1, mood="calm", n=12): return crowd([-40, -11.15, 40, -11.05], n, 0, mood, seed, walk=0.2, walkDir=90, bothWays=True, lift=0.6)
def NEAR_WALK(seed=1, mood="calm", n=10): return crowd([-40, 11.05, 40, 11.15], n, 180, mood, seed, walk=0.2, walkDir=90, bothWays=True, lift=0.6)
def WATCHERS(seed=1, mood="worried", n=10): return crowd([-30, -11.15, 30, -11.05], n, 0, mood, seed, lift=0.6)   # the town watching from the far boardwalk
def OBJ(*items): return {"type": "objects", "items": [dict(i) for i in items]}
DUST = lambda c="#f2dcb0": {"type": "motes", "area": [-12, 0.5, -10, 12, 9, 9], "count": 120, "color": c, "size": 0.08}
BARREL_OBJ = lambda lid=None: [{"kind": "barrel", "pos": [BARREL[0], 0, BARREL[1]], "color": "#7a4e2c"},
                               lid or {"kind": "barrelLid", "pos": [BARREL[0], 3.2, BARREL[1]], "color": "#6a4226"}]
TOWNFOLK = lambda mood="worried", d=60: [A("townswoman", -1.2, -11.6, 0, bg=(1, mood, d), board=True), A("banker", -19, -11.4, 10, bg=(2, mood, d), board=True),
                                         A("preacher", 9.5, -11.5, -10, bg=(3, mood, d), board=True), A("farmkid", 15.8, -11.2, -20, bg=(4, mood, d), board=True)]
WEEDS = lambda *w: {"tumbleweeds": [{"z": z, "x0": x0, "speed": sp, "size": s} for z, x0, sp, s in w]}

# ---------------------------------------------------------------- the shot writer
POPS = ["pop_soft_in", "pop_b", "pop_c", "pop_soft"]; WHOOSH = ["whoosh_air", "whoosh_short"]
_k = {"pop": 0, "whoosh": 0}
def nxt(kind):
    lst = POPS if kind == "pop" else WHOOSH; v = lst[_k[kind] % len(lst)]; _k[kind] += 1; return v
def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sfx=(), pop=None, talk=(), touch=None, lights=None, setParams=None, **over):
    for a in actors:                                   # faces must be alive: a second expression on anyone left on one
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR: a["faces"].append({"f": 14 + 7 * (len(shots) % 3), "v": PAIR[a["faces"][0]["v"]]})
    if talk and actors: actors[0]["talk"] = list(talk) if talk is not True else True
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    s["setParams"] = {**s.get("setParams", {}), **(setParams or {"tumbleweeds": []})}
    s["shadow"] = {"focus": [camera["keys"][-1]["target"][0], 0, camera["keys"][-1]["target"][2]], "extent": 40}
    if lights: s["lights"] = lights
    if vfx: s["vfx"] = list(vfx)
    if crowds: s["crowds"] = list(crowds)
    sx = list(sfx)
    if any(k.get("f") == -1 for k in camera["keys"]): sx.append({"type": nxt("whoosh"), "at": 0})
    if pop is not None: sx.append({"type": nxt("pop"), "word": pop})
    if sx: s["sfx"] = sx
    if "cine" not in over and actors: over["cine"] = DOF(0)   # focus on the subject in every shot unless told otherwise
    s.update(over)
    if touch: TOUCH[s["id"]] = [touch] if isinstance(touch[0], str) else touch
    shots.append(s); CUES.append(cue)
    return s
NEXT = [0, 8, 10, 15, 19, 23, 27, 34, 37, 42, 47, 53, 57, 61, 63, 68, 73, 79, 82, 85, 88, 94, 97, 102, 104, 108, 113, 118, 121, 125, 132,
        139, 142, 144, 149, 156, 160, 169, 170, 173, 176, 181, 184, 188, 194, 198, 202, 209, 215, 217, 221, 227, 230, 235, 239, 244]
def D(cue):
    i = NEXT.index(cue); return (fr(NEXT[i + 1]) if i + 1 < len(NEXT) else round(WT[-1]["end"] * 30) + 32) - fr(cue)

# ================================================================ 1. where am I (0-26)
d = D(0)   # hook: me spinning round in the middle of the street, phone and juice box in hand, a tumbleweed rolling past
S("hook", 0, "town", [me("shocked", [(5, "hollowShock")], yaw=22, item=JUICE, clips=[("shrugOut", 3)])],
  cam([0.5, 4.6, 1.2], [3.2, 2.2, 7.6], push=0.12, fov=50, whip=-5), crowds=[FAR_WALK(1, "stunned")], setParams=WEEDS((5.8, -14, 0.24, 1.3)),
  vfx=[DUST()], lights=[FACEKEY(0.5, 1.2)], cine=DOF(0, 0.0018))
d = D(8)   # "in 1881": high wide down the whole street, church at the end, a tumbleweed
S("1881", 8, "town", [me("blank", x=0.5, z=1.2, yaw=-90)], cam([-30, 6, 0], [24, 16, 7], push=0.18, fov=50), crowds=[FAR_WALK(48), NEAR_WALK(3)],
  setParams=WEEDS((-2.5, -10, 0.2, 1.4)), pop=9, cine=DOF([-20, 6, 0], 0.0008))
S("phone", 10, "town", [me("worried", [(13, "nervous")], yaw=12, item=PHONE, clips=[("presentPlate", -1)])],
  cam([ME[0] - 0.7, 3.9, ME[1] + 1.4], [ME[0] + 3.4, 4.5, ME[1] + 5.6], push=0.1), crowds=[FAR_WALK(4)], lights=[FACEKEY(0.5, 1.2)], cine=DOF([0.4, 3.4, 2.2], 0.0026), pop=14)
S("juice", 15, "town", [me("awkward", [(17, "sweatSmile")], yaw=-14, item=JUICE, clips=[("presentPlate", -1)])],
  cam([ME[0] - 0.7, 3.9, ME[1] + 1.4], [ME[0] + 3.8, 4.3, ME[1] + 5.6], push=0.1), crowds=[FAR_WALK(5)], lights=[FACEKEY(0.5, 1.2)], cine=DOF([0.4, 3.4, 2.2], 0.0026), pop=17)
d = D(19)  # every window had a face: the townsfolk peeking from the far boardwalk, the camera trucks along them
S("windows", 19, "town", TOWNFOLK("worried", d) + [A("barber", 4.8, -11.5, -5, bg=(5, "worried", d), board=True, clips=[("peek", 20)]), A("shopkeep", -6.2, -11.6, 10, bg=(6, "worried", d), board=True, clips=[("peek", 21)])],
  cam([0, 5.0, -11.5], [-9, 5.6, -2.5], to=[7, 5.6, -2.5], fov=46), cine=DOF([0, 5, -11.5], 0.0012))
S("pressed", 23, "town", [A("townswoman", -1.2, -11.6, 0, "hollowShock", [(25, "shocked")], board=True, clips=[("peek", 24)])],
  close_on(-1.2, -11.6, 0, dist=6.0, side=-1.0, h=5.6, ty=5.4), lights=[FACEKEY(-1.2, -11.6, 90)], cine=DOF(0, 0.0024), pop=23)

# ================================================================ 2. Big Boots Bart (27-60)
d = D(27)  # down the street: Bart stands far off at the end, his horse beside him; push in slow
S("end", 27, "town", [bart("angryFrown", x=-24, z=-1, yaw=90), A("horse", -27.5, -3.5, 90, "neutralTalk"), me("worried", x=2.5, z=1.5, yaw=-90)],
  cam([-24, 4, -1], [7, 4.8, 3.5], push=0.3, fov=40), crowds=[FAR_WALK(7, "worried")], setParams=WEEDS((-5, -40, 0.22, 1.2)), cine=DOF(0, 0.0007))
S("boots", 34, "town", [bart("angryFrown", [(36, "fuming")], x=-24, z=-1, yaw=90, path=[(0, -24, -1), (D(34), -22.5, -1)], clips=[("walk", -1)])],
  cam([-22.5, 2.0, -1], [-15.0, 0.6, 1.2], push=0.05, fov=50, rise=1.6), crowds=[FAR_WALK(8, "worried")], cine=DOF(0, 0.0016), pop=35)
S("meanest", 37, "town", [bart("fuming", [(39, "angryTalk")], x=-22.5, z=-1, yaw=90)],
  close_on(-22.5, -1, 90, dist=7.2, side=-1.2, h=4.2, ty=4.9), lights=[FACEKEY(-22.5, -1, 140)], crowds=[FAR_WALK(9, "worried")], cine=DOF(0, 0.0022))
d = D(42)  # and somehow I was standing right in the middle: high top-down-ish, me tiny on the empty street
S("somehow", 42, "town", [me("blank", [(46, "worried")], yaw=-90)], cam([0.5, 1, 1.2], [3, 22, 8], push=0.2, fov=48),
  crowds=[WATCHERS(10, "worried")], setParams=WEEDS((-3, -18, 0.2, 1.2)))
S("shouldbe", 47, "town", [me("awkward", [(50, "nervous")], x=-8.8, z=-6.5, yaw=180)],     # in front of the SHERIFF office, under its sign
  cam([-8.8, 6.5, -8], [-6.0, 4.2, 4.5], push=0.15, fov=48), crowds=[FAR_WALK(11, "worried", 8)], cine=DOF([-8.8, 4.5, -6.5], 0.0012), pop=50)
S("realsheriff", 53, "town", [], cam([BARREL[0], 2.4, BARREL[1]], [BARREL[0] + 5, 3.5, BARREL[1] + 4.5], push=0.2, whip=4),
  vfx=[OBJ(*BARREL_OBJ())], crowds=[FAR_WALK(12)], cine=DOF([BARREL[0], 2.4, BARREL[1]], 0.0016))
S("barrel", 57, "town", [A("sheriff", BARREL[0], BARREL[1], 30, "nervous", [(59, "sweatSmile")], lift=[{"f": 0, "y": -2.0}, {"f": 6, "y": -1.25}], castShadow=False)],
  cam([BARREL[0], 3.6, BARREL[1]], [BARREL[0] + 2.2, 3.9, BARREL[1] + 5.2], push=0.08),
  vfx=[OBJ(*BARREL_OBJ({"kind": "barrelLid", "pos": [BARREL[0], 3.2, BARREL[1]], "color": "#6a4226", "keys": [{"f": 0, "pos": [BARREL[0], 3.2, BARREL[1]]}, {"f": 6, "pos": [BARREL[0], 4.55, BARREL[1]]}]}))],
  touch=["sheriff", "barrel"], lights=[FACEKEY(BARREL[0], BARREL[1], 120)], cine=DOF(0, 0.0024), pop=60)

# ================================================================ 3. tiptoe, trip, the phone (61-96)
S("naturally", 61, "town", [me("sweatSmile", [(62, "awkward")], clips=[("shrugOut", 61)])], close_on(*ME, ME_YAW, dist=7.4, side=1.4),
  lights=[FACEKEY(*ME)], crowds=[FAR_WALK(13, "worried")], cine=DOF(0, 0.0022))
d = D(63)  # tiptoe away: feet and legs tracking, toward the camera side and left
TIP = [(0, ME[0], ME[1]), (d, ME[0] - 2.4, ME[1] + 1.6)]
TIPYAW = YAW(ME, (ME[0] - 2.4, ME[1] + 1.6))
S("tiptoe", 63, "town", [me("nervous", [(66, "sweatSmile")], path=TIP, clips=[("walk", -1)])], cam([ME[0] - 1.4, 2.2, ME[1] + 1.0], [ME[0] - 6.0, 1.6, ME[1] + 5.4], push=0.12, fov=46),
  crowds=[FAR_WALK(49)], cine=DOF(0, 0.0016))
TRIP = (ME[0] - 2.4, ME[1] + 1.6)
S("tripped", 68, "town", [me("shocked", [(69, "hollowShock")], x=TRIP[0], z=TRIP[1], yaw=TIPYAW, clips=[("slipFall", 69)])],
  cam([TRIP[0], 2.4, TRIP[1]], [TRIP[0] - 3.4, 2.6, TRIP[1] + 5.8], push=0.1, shake=IMPACT(L(68, 70), 0.6)), crowds=[FAR_WALK(15, "worried")],
  sfx=[{"type": "thud_pile", "word": 70, "gain": -8}], cine=DOF(0, 0.0018))
d = D(73)  # the phone slides across the dirt to Bart's boots: a camera at ground level riding with it
BOOTS = (BART[0] - 0.6, BART[1] + 1.4)
PH = {"kind": "phone", "scale": 0.6, "lay": True, "pos": [TRIP[0], 0.06, TRIP[1]],
      "keys": [{"f": 0, "pos": [TRIP[0] + 0.6, 0.06, TRIP[1] - 0.6], "yaw": 40}, {"f": d + L(79, 81) + 6, "pos": [BOOTS[0], 0.06, BOOTS[1]], "yaw": 220}]}
PH_FLAT = dict(PH); PH_FLAT["keys"] = None
def phone_flat(keys=None, pos=None, glow=False):
    it = {"kind": "phone", "scale": 0.6, "lay": True, "pos": [*(pos or [BOOTS[0], 0.06, BOOTS[1]])]}
    if keys: it["keys"] = keys
    return it
S("slid", 73, "town", [bart("angryFrown")],
  {"fov": 50, "keys": [{"u": 0, "pos": [TRIP[0] - 0.4, 1.1, TRIP[1] + 2.6], "target": [TRIP[0] + 0.8, 0.3, TRIP[1] - 0.8]}, {"u": 1, "pos": [BOOTS[0] - 2.2, 1.1, BOOTS[1] + 3.0], "target": [BOOTS[0], 0.4, BOOTS[1]], "ease": "easeInOutSine"}], "handheld": {"ampDeg": 0.5}},
  vfx=[OBJ({**PH, "keys": PH["keys"]}), DUST()], crowds=[FAR_WALK(16, "worried")], sfx=[{"type": "whoosh_quick", "at": 0, "gain": -4}], cine=DOF([BOOTS[0], 0.6, BOOTS[1]], 0.0012))
S("hisboots", 79, "town", [bart("suspicious", [(80, "angryFrown")])],
  cam([BOOTS[0], 0.6, BOOTS[1] + 0.6], [BOOTS[0] - 1.6, 0.7, BOOTS[1] + 4.2], push=0.08, rise=2.8),
  vfx=[OBJ({**PH, "keys": [{"f": -L(73, 79), "pos": PH["keys"][0]["pos"], "yaw": 40}, {"f": L(79, 81) + 6, "pos": [BOOTS[0], 0.06, BOOTS[1]], "yaw": 220}]})],
  crowds=[FAR_WALK(17, "worried")], cine=DOF([BOOTS[0], 0.6, BOOTS[1]], 0.0018), pop=81)
d = D(82)  # alarm: the phone on the dirt lights up and buzzes
BUZZ = lambda n: [{"f": k * 2, "pos": [BOOTS[0] + (0.08 if k % 2 else -0.08), 0.06, BOOTS[1]], "yaw": 220 + (8 if k % 2 else -8)} for k in range(n)]
S("alarm", 82, "town", [], cam([BOOTS[0], 0.4, BOOTS[1]], [BOOTS[0] + 0.8, 1.6, BOOTS[1] + 3.0], push=0.12, fov=44),
  vfx=[OBJ(phone_flat(BUZZ(int(d / 2) + 2)))], cine=DOF([BOOTS[0], 0.4, BOOTS[1]], 0.0026))
S("wentoff", 85, "town", [me("hollowShock", [(86, "scream")], x=TRIP[0], z=TRIP[1], yaw=ME_YAW, clips=[("cower", 85)])], close_on(*TRIP, ME_YAW, dist=7.0, side=-1.2),
  lights=[FACEKEY(*TRIP)], crowds=[FAR_WALK(47, "stunned")], cine=DOF(0, 0.0022))
S("ringtone", 88, "town", [bart("surprised", [(91, "shocked")], look=[0, 0.04])], cam([BART[0], 3.2, BART[1]], [BART[0] - 1.6, 1.4, BART[1] + 6.4], push=0.12),
  vfx=[OBJ(phone_flat(BUZZ(int(D(88) / 2) + 2)))], lights=[FACEKEY(*BART, 140)], crowds=[WATCHERS(19, "stunned")], cine=DOF(0, 0.002))
S("froze", 94, "town", [bart("hollowShock", [(96, "blank")], smooth=0, idle=False)], close_on(*BART, BART_YAW, dist=5.6, side=0.4, h=5.0, ty=4.9, push=0.06, hh=0),
  lights=[FACEKEY(*BART, 150)], crowds=[WATCHERS(20, "stunned")], sfx=[{"type": "click", "word": 96, "gain": -4}], cine=DOF(0, 0.003))

# ================================================================ 4. robot bird (97-112)
d = D(97)
S("tarnation", 97, "town", [bart("angryTalk", [(99, "fuming")], clips=[("pointSide", 98)], talk=[[0, d]], talkStyle="shout")],
  cam([BART[0], 4.8, BART[1]], [BART[0] - 3.0, 1.8, BART[1] + 6.2], push=0.1), lights=[FACEKEY(*BART, 150)], crowds=[WATCHERS(21, "worried")], cine=DOF(0, 0.002))
S("panicked", 102, "town", [me("scream", [(103, "hollowShock")], x=TRIP[0], z=TRIP[1], yaw=ME_YAW)], close_on(*TRIP, ME_YAW, dist=6.8, side=1.0, whip=-6),
  lights=[FACEKEY(*TRIP)], crowds=[FAR_WALK(22, "worried")], cine=DOF(0, 0.0024))
d = D(104)
S("robotbird", 104, "town", [me("sweatSmile", [(106, "grin")], x=TRIP[0], z=TRIP[1], yaw=ME_YAW, clips=[("pointSide", 105)], talk=[[0, d]], talkStyle="nervous"), bart("suspicious", [(107, "thinking")])],
  close_on(*TRIP, ME_YAW, dist=8.0, side=2.2, h=4.8, ty=4.3), lights=[FACEKEY(*TRIP)], crowds=[FAR_WALK(23)], cine=DOF(1, 0.0018), pop=107)
d = D(108)
S("sleep", 108, "town", [me("cheeky", [(111, "smug")], x=TRIP[0], z=TRIP[1], yaw=ME_YAW, talk=[[0, d]]), bart("nervous", [(110, "worried")], faceFx=[{"type": "sweat", "f": 6}])],
  ots(TRIP, BART, dist=4.6, side=2.0, h=6.0), lights=[FACEKEY(*BART, 140)], crowds=[WATCHERS(24, "worried")], cine=DOF(1, 0.0018))

# ================================================================ 5. pistol, juice box, grape (113-148)
S("pistol", 113, "town", [bart("angryFrown", [(114, "grittedAngry")], clips=[("reachForward", 114)])],
  close_on(*BART, BART_YAW, dist=6.0, side=1.4, h=3.4, ty=3.0, fov=42), lights=[FACEKEY(*BART, 150)], crowds=[WATCHERS(25, "stunned")],
  cine=DOF([BART[0] - 1.1, 2.0, BART[1]], 0.0026), sfx=[{"type": "click", "word": 117, "gain": -6}])
d = D(118)
S("immediately", 118, "town", [me("determined", [(120, "grittedAngry")], x=TRIP[0], z=TRIP[1], yaw=ME_YAW, item=JUICE, clips=[("castForward", 121)])],
  close_on(*TRIP, ME_YAW, dist=7.4, side=-1.6, push=0.1), lights=[FACEKEY(*TRIP)], crowds=[FAR_WALK(26, "worried")], cine=DOF(0, 0.002))
d = D(121)  # the throw: the juice box tumbles through the air toward Bart, camera following
HAND = [TRIP[0] + 0.6, 4.2, TRIP[1] - 0.6]; CHEST = [BART[0] - 0.4, 3.3, BART[1] + 0.8]
JB = {"kind": "juiceBox", "scale": 0.8, "spin": 22, "pos": HAND,
      "keys": [{"f": 0, "pos": HAND}, {"f": int(d * 0.5), "pos": [(HAND[0] + CHEST[0]) / 2, 5.4, (HAND[2] + CHEST[2]) / 2]}, {"f": d + 3, "pos": CHEST}]}
S("threw", 121, "town", [me("determined", x=TRIP[0], z=TRIP[1], yaw=ME_YAW, clips=[("castForward", -1)]), bart("shocked")],
  cam([(HAND[0] + CHEST[0]) / 2, 4.4, (HAND[2] + CHEST[2]) / 2], [TRIP[0] - 4.5, 4.6, TRIP[1] + 3.0], to=[BART[0] - 6.5, 4.6, BART[1] + 6.0], fov=48, hh=0.5),
  vfx=[OBJ(JB)], crowds=[FAR_WALK(51, "stunned")], sfx=[{"type": "whoosh_quick", "at": 0}], cine=DOF(0, 0.001))
S("hit", 125, "town", [bart("hollowShock", [(127, "shocked")], clips=[("cower", 127)])],
  close_on(*BART, BART_YAW, dist=9.0, side=-1.6, h=4.4, ty=3.8, push=0.1, shake=IMPACT(L(125, 127), 0.5)),
  vfx=[OBJ({"kind": "juiceBox", "scale": 0.8, "spin": 22, "pos": CHEST, "keys": [{"f": 0, "pos": [CHEST[0] - 1.2, 3.6, CHEST[2] + 1.6]}, {"f": L(125, 127), "pos": CHEST},
                                                                                       {"f": L(125, 127) + 10, "pos": [CHEST[0] - 0.6, 0.2, CHEST[2] + 0.8]}]})],
  lights=[FACEKEY(*BART, 150)], crowds=[WATCHERS(28, "stunned")], cine=DOF(0, 0.002), sfx=[{"type": "splash", "word": 127, "gain": -6}], touch=["bart", "juiceBox"])
d = D(132)  # purple bursts over his shirt
S("burst", 132, "town", [bartG("hollowShock", [(134, "scream")], yaw=0)], cam([BART[0], 3.6, BART[1]], [BART[0] + 0.8, 4.2, BART[1] + 6.8], push=0.08),
  lights=[FACEKEY(BART[0], BART[1], 150)], crowds=[WATCHERS(29, "stunned")], cine=DOF(0, 0.0022))
S("lookeddown", 139, "town", [bartG("shocked", [(140, "hollowShock")], yaw=0, look=[0, 0.05], clips=[("watchStill", 140)])],
  cam([BART[0], 4.2, BART[1]], [BART[0] - 1.0, 6.4, BART[1] + 5.6], push=0.08), lights=[FACEKEY(BART[0], BART[1], 150)], crowds=[WATCHERS(30, "stunned")], cine=DOF(0, 0.0024))
S("screamed", 142, "town", [bartG("scream", yaw=0, clips=[("armsUp", 142)], talk=[[L(142, 143), D(142)]], talkStyle="shout")],
  cam([BART[0], 4.8, BART[1]], [BART[0] + 0.6, 1.4, BART[1] + 5.6], push=0.1, shake=IMPACT(L(142, 143), 0.4)),
  lights=[FACEKEY(BART[0], BART[1], 150)], crowds=[WATCHERS(31, "stunned")], cine=DOF(0, 0.002))
d = D(144)
S("grape", 144, "town", [bartG("crying", [(148, "sobbing")], yaw=0, faceFx=[{"type": "tears", "f": 4}], talk=[[0, d]], talkStyle="shout")] + TOWNFOLK("stunned", d),
  cam([BART[0], 4.4, BART[1]], [BART[0] - 4.0, 5.0, BART[1] + 8.4], push=0.14, arc=-8), lights=[FACEKEY(BART[0], BART[1], 140)], cine=DOF(0, 0.0014))

# ================================================================ 6. the trough, the horse, the gang (149-169)
d = D(149)  # he falls backwards into the trough (the set's trough at x 6, z -7.4): splash
FALL = [(0, BART[0], BART[1]), (int(d * 0.45), BART[0], -6.0), (d, BART[0], -6.2)]
S("trough", 149, "town", [bartG("scream", [(153, "hollowShock")], yaw=0, path=FALL, keepyaw=True, clips=[("lieBack", 152)], lift=[{"f": 0, "y": 0}, {"f": int(d * 0.5), "y": 1.7}, {"f": d, "y": 1.55}])],
  {"fov": 47, "keys": [{"u": 0, "pos": [BART[0] + 5.5, 4.2, BART[1] + 6.0], "target": [BART[0], 3.0, -5.2]}, {"u": 0.45, "pos": [BART[0] + 5.0, 5.0, BART[1] + 5.6], "target": [BART[0], 2.6, -6.0], "ease": "easeInOutSine"},
                         {"u": 1, "pos": [BART[0] + 3.6, 8.2, BART[1] + 5.0], "target": [BART[0], 1.8, -7.0], "ease": "easeInOutSine"}], "shake": IMPACT(L(149, 152), 0.7), "handheld": {"ampDeg": 0.35}}, vfx=[DUST("#cfe8f8")],
  crowds=[crowd([-30, -11.15, 1, -11.05], 6, 0, "stunned", 32, lift=0.6), crowd([12, -11.15, 30, -11.05], 4, 0, "stunned", 33, lift=0.6)], touch=["bart", "set"], sfx=[{"type": "splash", "word": 152, "gain": -2}], cine=DOF(0, 0.0016))
d = D(156)  # the horse bolts away down the street toward the church
HP = [(0, HORSE[0], HORSE[1]), (6, HORSE[0] - 1.5, HORSE[1] + 0.4), (d + 14, HORSE[0] - 40, -3.0)]
S("bolted", 156, "town", [A("horse", HORSE[0], HORSE[1], 90, "hollowShock", [(159, "dizzy")], path=HP, clips=[("runLeaning", -1)])],
  {"fov": 50, "keys": [{"u": 0, "pos": [-2, 4.2, 8.4], "target": [-7.5, 3.8, -5.4]}, {"u": 1, "pos": [-26, 4.2, 8.4], "target": [-36, 3.8, -3.4], "ease": "easeInOutSine"}], "handheld": {"ampDeg": 0.6}},
  crowds=[WATCHERS(33, "stunned")], vfx=[DUST()], cine=DOF(0, 0.0012))
d = D(160)  # the whole gang runs after it, past the camera
GANG = [("gang1", 13, 5.0), ("gang2", 15.5, 0.2), ("gang3", 18, -4.6)]
S("gang", 160, "town", [A(g, x, z, -90, "scream", [(164, "hollowShock")], path=[(0, x, z), (d + 8, x - 34, z)], clips=[("runLeaning", -1)]) for g, x, z in GANG],
  cam([4, 4.2, -0.5], [-6, 3.2, 8.6], to=[-12, 3.6, 8.6], fov=52, hh=0.6), crowds=[WATCHERS(34, "stunned")], vfx=[DUST()], cine=DOF(0, 0.0008))
d = D(169)  # Silence. The empty street, a tumbleweed rolls through (zaiyh asked for moving tumbleweeds)
S("silence", 169, "town", [], cam([0, 3.2, -2], [16, 3.8, 4], push=0.06, fov=46, hh=0.15), setParams=WEEDS((-1.0, -9, 0.28, 1.5)),
  crowds=[WATCHERS(35, "stunned")], sfx=[{"type": "clock_tick", "at": 0, "gain": -6}])

# ================================================================ 7. the barrel, the star (170-201)
S("then", 170, "gold", [me("thinking", [(171, "suspicious")], x=TRIP[0], z=TRIP[1], yaw=YAW(TRIP, BARREL))],
  close_on(*TRIP, YAW(TRIP, BARREL), dist=7.4, side=1.4), lights=[FACEKEY(*TRIP)], vfx=[OBJ(*BARREL_OBJ())], cine=DOF(0, 0.002))
d = D(173)  # the lid lifts, slow
LID = {"kind": "barrelLid", "pos": [BARREL[0], 3.2, BARREL[1]], "color": "#6a4226", "keys": [{"f": 0, "pos": [BARREL[0], 3.2, BARREL[1]]}, {"f": d, "pos": [BARREL[0], 4.9, BARREL[1]]}]}
S("creaked", 173, "gold", [A("sheriff", BARREL[0], BARREL[1], 30, "nervous", lift=[{"f": 0, "y": -2.6}, {"f": d, "y": -1.0}], castShadow=False)],
  cam([BARREL[0], 3.5, BARREL[1]], [BARREL[0] + 1.8, 2.4, BARREL[1] + 5.6], push=0.12), vfx=[OBJ(*BARREL_OBJ(LID))], touch=["sheriff", "barrel"],
  lights=[FACEKEY(BARREL[0], BARREL[1], 120)], cine=DOF(0, 0.0022), sfx=[{"type": "hiss", "at": 2, "gain": -14}])
d = D(176)  # the old sheriff climbs out
S("climbed", 176, "gold", [A("sheriff", BARREL[0], BARREL[1], 30, "proud", [(179, "dotSmile")], lift=[{"f": 0, "y": -1.0}, {"f": int(d * 0.7), "y": 2.4}, {"f": d, "y": 3.2}], castShadow=False, clips=[("armsUp", 176)])],
  cam([BARREL[0], 5.4, BARREL[1]], [BARREL[0] + 6.0, 2.2, BARREL[1] + 7.0], push=0.12, arc=8), vfx=[OBJ(*BARREL_OBJ({"kind": "barrelLid", "pos": [BARREL[0] + 1.8, 0.1, BARREL[1] + 0.6], "color": "#6a4226"}))],
  touch=["sheriff", "barrel"], crowds=[WATCHERS(36, "worried")], cine=DOF(0, 0.0016))
d = D(181)  # he walks over and pins his star on my hoodie
SH_AT = (TRIP[0] - 2.5, TRIP[1] - 1.1)
S("pinned", 181, "gold", [A("sheriff", SH_AT[0], SH_AT[1], YAW(SH_AT, TRIP), "proud", [(183, "dotSmile")], clips=[("reachForward", 182)]),
                          me("surprised", [(183, "shocked")], x=TRIP[0], z=TRIP[1], yaw=YAW(TRIP, SH_AT))],
  cam([(SH_AT[0] + TRIP[0]) / 2, 4.2, (SH_AT[1] + TRIP[1]) / 2], [TRIP[0] - 1.0, 4.6, TRIP[1] + 7.0], push=0.12), touch=["sheriff", "me"],
  crowds=[WATCHERS(37, "worried")], cine=DOF(0, 0.0016))
S("star", 184, "gold", [me("starstruck", [(186, "bigHappy")], star=True, x=TRIP[0], z=TRIP[1], yaw=YAW(TRIP, SH_AT))],
  cam([TRIP[0] + 0.3, 3.6, TRIP[1]], [TRIP[0] + 0.3 + 4.6 * math.sin(math.radians(YAW(TRIP, SH_AT)) + 0.5), 4.4, TRIP[1] + 4.6 * math.cos(math.radians(YAW(TRIP, SH_AT)) + 0.5)], push=0.08),
  lights=[FACEKEY(*TRIP, 130)], cine=DOF(0, 0.003))
d = D(188)
S("kid", 188, "gold", [A("sheriff", SH_AT[0], SH_AT[1], YAW(SH_AT, TRIP), "proud", [(190, "grin")], clips=[("pointSide", 191)], talk=[[0, d]])],
  close_on(*SH_AT, YAW(SH_AT, TRIP), dist=7.2, side=-1.2), lights=[FACEKEY(*SH_AT, 140)], crowds=[WATCHERS(38, "calm")], cine=DOF(0, 0.0022))
d = D(194)  # "a bird and a drink": the phone and the squashed juice box on the dirt, Bart's legs sticking out of the trough behind
S("birddrink", 194, "gold", [], cam([BOOTS[0], 0.5, BOOTS[1]], [BOOTS[0] - 1.8, 1.4, BOOTS[1] + 3.6], push=0.12, fov=44),
  vfx=[OBJ(phone_flat(), {"kind": "juiceBox", "scale": 0.8, "pos": [BOOTS[0] + 0.9, 0, BOOTS[1] + 0.5], "tilt": 90, "yaw": 30})], cine=DOF([BOOTS[0], 0.5, BOOTS[1]], 0.0022))
d = D(198)  # "This town is yours": the whole town pours out and cheers, wide
CHEER_FOLK = [A(c, x, z, y, bg=(i + 10, "cheer", d), board=b, clips=[("armsUp", 199 + i % 3)]) for i, (c, x, z, y, b) in
              enumerate((("townswoman", -1.2, -7.4, 0, False), ("banker", -7.5, -7.2, 10, False), ("preacher", 14.5, -7.2, -10, False), ("farmkid", -9.0, 6.0, 160, False), ("cowboy", 8.0, 6.2, -160, False)))]
S("yours", 198, "gold", [me("bigHappy", star=True, x=TRIP[0], z=TRIP[1], yaw=0), A("sheriff", TRIP[0] - 4.6, TRIP[1] + 0.4, 20, "proud", talk=[[0, L(198, 201) + 8]])] + CHEER_FOLK,
  cam([-0.5, 3.4, -3], [-1.5, 15, 8.5], push=0.18, fov=52), crowds=[crowd([-40, -11.15, 40, -11.05], 18, 0, "cheer", 39, cheer=0.7, lift=0.6), crowd([-30, 11.05, 30, 11.15], 14, 180, "cheer", 40, cheer=0.6, lift=0.6)],
  sfx=[{"type": "crowd_cheer", "word": 199, "gain": -10}], cine=DOF(0, 0.0008))

# ================================================================ 8. coda (202-245)
d = D(202)
S("twelve", 202, "gold", [me("awkward", [(206, "sweatSmile"), (208, "embarrassed")], star=True, x=TRIP[0], z=TRIP[1], yaw=20, clips=[("handUpQuick", 207)], talk=[[0, d]], talkStyle="nervous")],
  close_on(TRIP[0], TRIP[1], 20, dist=7.4, side=1.2), lights=[FACEKEY(*TRIP)], crowds=[crowd([-30, -11.15, 30, -11.05], 14, 0, "cheer", 41, cheer=0.6, lift=0.6)], cine=DOF(0, 0.002))
d = D(209)  # horses make me sneeze: a corral horse noses in, I sneeze, the camera jolts
S("sneeze", 209, "gold", [me("squeeze", [(213, "scream")], star=True, x=TRIP[0], z=TRIP[1], yaw=90, clips=[("cower", 214)]),
                          A("horse", TRIP[0] + 6.6, TRIP[1] - 0.4, -90, "happyArcs", [(212, "dotSmile")])],
  cam([TRIP[0] + 3.0, 4.6, TRIP[1]], [TRIP[0] + 3.4, 5.0, TRIP[1] + 10], push=0.1, shake=IMPACT(L(209, 214), 0.8)), lights=[FACEKEY(*TRIP)],
  crowds=[crowd([-30, -11.15, 30, -11.05], 12, 0, "cheer", 42, cheer=0.5, lift=0.6)], cine=DOF(0, 0.0016))
S("nobody", 215, "gold", [A(c, x, -6.0 + (i % 2) * 1.6, 0, bg=(i + 20, "cheer", D(215)), clips=[("armsUp", 215)]) for i, (c, x) in enumerate((("banker", -8), ("townswoman", -3.6), ("preacher", 0.8), ("cowboy", 5.2), ("farmkid", 9.6)))],
  cam([1, 4.4, -6], [1.5, 4.6, 4.5], push=0.1, fov=52), crowds=[crowd([-30, -11.15, 30, -11.05], 16, 0, "cheer", 43, cheer=0.8, lift=0.6)], cine=DOF(0, 0.0012))
d = D(217)  # they're already painting my name: a sign leaning on the jail front, the prospector with a brush
SIGN = {"kind": "sign", "len": 5.4, "pos": [-1.5, 0.6, -12.55], "text": "SHERIFF: THE KID", "color": "#e8dcc0", "color2": "#2a1a10"}
S("painting", 217, "gold", [A("prospector", -4.0, -10.8, 35, "proud", [(221, "grin")], board=True, clips=[("castForward", 220)], item={"kind": "paintPot", "scale": 0.8})],
  cam([-1.6, 3.2, -12], [-1.4, 4.0, -3.2], push=0.14, fov=50), vfx=[OBJ(SIGN)], cine=DOF(0, 0.0016), lights=[FACEKEY(-4.0, -10.8, 120)])
S("myname", 221, "gold", [], cam([-1.5, 1.6, -12.5], [-1.0, 2.4, -5.4], push=0.1, fov=50), vfx=[OBJ(SIGN)], cine=DOF([-1.5, 1.5, -12.5], 0.0018), pop=222)
d = D(227)  # the next morning: cool light, the street empty, me with my star and a dead phone, a tumbleweed
S("morning", 227, "morning", [me("blank", star=True, x=0.5, z=1.2, yaw=70)], cam([0.5, 4, 1.2], [14, 7, 6], push=0.2, fov=48), setParams=WEEDS((-2, -6, 0.22, 1.2)),
  crowds=[FAR_WALK(45, "calm", 6)], sfx=[{"type": "transition", "at": 0}], cine=DOF(0, 0.0012))
d = D(230)  # three more outlaws ride in from the church end, side by side
RIDERS = [("gang1", -46, -3.4), ("gang2", -50, 1.4), ("gang3", -54, 6.2)]
def rider(g, x, z, d):
    p = [(0, x, z), (d + 10, x + 16, z)]
    return [A(g + "h", x, z, 90, "neutralTalk", path=p, clips=[("walk", -1)]),
            A(g, x, z, 90, "grittedAngry", [(233, "smug")], path=p, clips=[("sit", -1)], lift=[{"f": 0, "y": 3.85}], keepyaw=True)]
S("outlaws", 230, "morning", [a for g, x, z in RIDERS for a in rider(g, x, z, d)],
  cam([-44, 5.4, 1.4], [-25, 9.5, 2.0], push=0.12, fov=46), touch=[["gang1", "gang1h"], ["gang2", "gang2h"], ["gang3", "gang3h"]], crowds=[], cine=DOF(0, 0.0008))
d = D(235)
S("thatshow", 235, "morning", [me("blank", [(237, "worried")], star=True, x=0.5, z=1.2, yaw=12, item={"kind": "deadPhone", "scale": 0.9}, clips=[("presentPlate", -1)])],
  cam([ME[0] - 0.7, 3.9, ME[1] + 1.4], [ME[0] + 3.4, 4.5, ME[1] + 5.6], push=0.1), lights=[FACEKEY(0.5, 1.2)], cine=DOF(0, 0.0022))
S("deadphone", 239, "morning", [me("worried", [(242, "nervous")], star=True, x=0.5, z=1.2, yaw=8, item={"kind": "deadPhone", "scale": 0.9}, clips=[("presentPlate", -1)])],
  cam([ME[0] - 0.75, 3.75, ME[1] + 2.4], [ME[0] + 1.8, 4.6, ME[1] + 4.8], push=0.08, fov=40), lights=[FACEKEY(0.5, 1.2)], cine=DOF([ME[0] - 0.75, 3.75, ME[1] + 2.4], 0.003), pop=243)
S("became", 244, "morning", [me("determined", [(245, "smug")], star=True, x=0.5, z=1.2, yaw=170)], close_on(0.5, 1.2, 170, dist=7.6, side=0.4, push=0.12),
  lights=[FACEKEY(0.5, 1.2, 130)], crowds=[FAR_WALK(46, "calm", 6)], cine=DOF(0, 0.0024))

# ---------------------------------------------------------------- the template's sound pass (TEMPLATE.md "Sound")
SHOT = {sh["id"].split("_", 1)[1]: sh for sh in shots}
def add_sfx(name, *items): SHOT[name].setdefault("sfx", []).extend(items)
def punch(name, word, a=0.35, sound="pop_b"):
    sh = SHOT[name]; f = L(sh["cue"], word)
    sh["camera"].setdefault("shake", []).extend(IMPACT(f, a)); add_sfx(name, {"type": sound, "word": word})
PEAK = json.load(open(os.path.join(HERE, "..", "..", "sfx", "warrior_risers", "peaks.json")))
WR = lambda n, word, gain=6: {"type": f"warrior_risers/riser_{n:02d}", "word": word, "lead": PEAK[f"riser_{n:02d}"]["peak_s"], "gain": gain}
add_sfx("hook", {"type": "warrior_risers/riser_05", "at": 0, "gain": 10},   # hook riser, peak 1.37 s in
        WR(10, 117), WR(2, 121, 5), WR(11, 133), WR(8, 148, 5), WR(14, 159), WR(6, 175, 5), WR(13, 184), WR(12, 201, 5), WR(7, 234), WR(9, 244, 4))
SHOT["hook"]["camera"].setdefault("shake", []).extend(IMPACT(41, 0.3))      # a small shake on the hook riser's peak
# add_sfx("yours", {"type": "yeah_kid", "word": 201, "gain": -2})  # off until the kid-reaction files are found (not in the repo or on the PC)               # the town cheers: "Yeah!"
# add_sfx("star", {"type": "yeah_kid", "word": 186, "gain": -3})  # off until the kid-reaction files are found (not in the repo or on the PC)
# add_sfx("twelve", {"type": "whisper_hi", "word": 203, "gain": 7, "duck": 9})  # off until the kid-reaction files are found (not in the repo or on the PC)  # sheepish
# zaiyh's Western track (2026-12-05, theirs and free to use): 6 s over the face-off, Bart at the end of the street
add_sfx("end", {"type": "west_faceoff", "at": 0, "dur": 6.0, "gain": 8, "duck": 12})
# Wild West world sounds (sfx_wanted.json)
add_sfx("alarm", {"type": "alarm_ring", "at": 0, "gain": -3}); add_sfx("wentoff", {"type": "alarm_ring", "at": 0, "gain": -6}); add_sfx("ringtone", {"type": "alarm_ring", "at": 0, "gain": -8})
add_sfx("hit", {"type": "ricochet", "word": 127, "gain": -6})
add_sfx("bolted", {"type": "horse_whinny", "at": 0, "gain": -2}, {"type": "horse_gallop", "at": 4, "dur": "shot", "gain": 6})
add_sfx("gang", {"type": "horse_gallop", "at": 0, "dur": 1.0, "gain": 0})
add_sfx("sneeze", {"type": "horse_whinny", "word": 212, "gain": -6})
add_sfx("outlaws", {"type": "horse_gallop", "at": 0, "dur": "shot", "gain": 4})
for n in ("1881", "somehow", "silence", "morning"): add_sfx(n, {"type": "desert_wind", "at": 0, "dur": "shot", "gain": 4})
punch("pressed", 24, 0.3, "pop_c"); punch("boots", 35); punch("wentoff", 86, 0.35, "pop_c"); punch("burst", 133, 0.4, "pop_c"); punch("star", 184, 0.3, "pop_soft_in")
# world sounds the library lacks (to fetch at stage 6, with zaiyh's OK): an alarm ringtone, a horse whinny and gallop, desert wind
WANTED = [
 {"name": "alarm_ring", "query": "phone alarm ringtone", "kind": "oneshot", "min": 0.5, "max": 20, "keep": 2.5},           # alarm, wentoff, ringtone
 {"name": "horse_whinny", "query": "horse neigh whinny", "kind": "oneshot", "min": 0.5, "max": 15, "keep": 2.0},           # bolted, sneeze
 {"name": "horse_gallop", "query": "horse gallop", "kind": "loop", "min": 3, "max": 120, "avoid": ["music"]},              # bolted, outlaws
 {"name": "desert_wind", "query": "desert wind", "kind": "loop", "min": 8, "max": 300, "avoid": ["music", "rain"]},        # under the street shots
 {"name": "spurs_jingle", "query": "spurs jingle walking", "kind": "oneshot", "min": 0.3, "max": 15, "keep": 1.5},         # Big Boots Bart walks
 {"name": "ricochet", "query": "bullet ricochet", "kind": "oneshot", "min": 0.2, "max": 8, "keep": 1.2},                    # the juice box hit
]
json.dump(WANTED, open(os.path.join(HERE, "sfx_wanted.json"), "w"), indent=1)

# ---------------------------------------------------------------- write
assert CUES == NEXT, ([c for c in CUES if c not in NEXT], [c for c in NEXT if c not in CUES])
story = {"audio": "audio/sheriff.wav", "names": ["Bart"], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
json.dump(TOUCH, open(os.path.join(HERE, "touch_ok.json"), "w"), indent=1)
print(len(shots), "shots")
