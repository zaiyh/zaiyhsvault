"""Writes story.json for "pirate" (I BECAME A PIRATE CAPTAIN...). One block per shot, with the word it starts on.
usage (studio folder): python3 projects/pirate/make_story.py && npx tsx scripts/build-video.ts projects/pirate

Built on lab/TEMPLATE.md (Cars v2 + Mirror draft 16): voice at 1.12x (210 wpm), a cut about every 1.5 s, Warrior risers on the
hook and the hype moments, pop-out punches, faces alive, real travel, nobody walks through anything.
Engine pieces added for this video: set pirateShip (hero ship, other ships with keys, Gerstner sea, sails dropping, wheel, splashes),
pirate gear (tricorn, bicorne, straw hat, eyepatch, goggles, flamingo float, parrot, hook, swords), camera sway (the ship's roll),
objects flamingo (grows), telescope, floatingFlag, tricornHat, puddle.
Staging (hero ship at the origin, bow +X, port -Z, main deck y 0): me at (-3, 2.6); Old Gristle at (-7.2, -2.2) facing me;
the crew round the main mast; the wheel on the quarterdeck (helmsman at x -17, lift 3); the navy warship off the port side.
Colour journey: bright morning sea -> hot battle light (the chase) -> golden calm (the hat) -> moody night (six more ships).
"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
REST = json.load(open(os.path.join(HERE, "resting_faces.json")))
fr = lambda i: round(WT[i]["t"] * 30)
shots, TOUCH, CUES = [], {}, []
L = lambda i, j: fr(j) - fr(i)

# ---------------------------------------------------------------- looks
SEA_HAZE = {"fog": {"color": "#cfe2ee", "density": 0.0032}}
BATTLE = {"fog": {"color": "#d8d2c8", "density": 0.004}, "lights": {"hemi": {"sky": "#c8d8f0", "ground": "#6a5a48", "intensity": 1.1},
          "key": {"color": "#ffe0b8", "intensity": 3.2, "from": [0.6, 0.42, 0.62], "shadow": True}}}
GOLD = {"fog": {"color": "#f0c8a0", "density": 0.0034}, "lights": {"hemi": {"sky": "#b8b8e0", "ground": "#6a4a38", "intensity": 1.1},
        "key": {"color": "#ffb878", "intensity": 3.2, "from": [-0.75, 0.3, 0.6], "shadow": True}}}
NIGHT = {"fog": {"color": "#1a2440", "density": 0.006}}
SCENES = {
    "sea":    dict(set="pirateShip", look="DAY_FAIR", lookOverrides=SEA_HAZE),
    "battle": dict(set="pirateShip", look="DAY_SUN", lookOverrides=BATTLE),
    "gold":   dict(set="pirateShip", look="GOLDEN_HOUR", lookOverrides=GOLD),
    "night":  dict(set="pirateShip", look="NIGHT_MOODY", lookOverrides=NIGHT),
}
FACEKEY = lambda x, z, i=110, c="#ffe6c8", y=0: {"kind": "spot", "pos": [x + 2.5, 8.0 + y, z + 8], "target": [x, 4.6 + y, z], "color": c, "intensity": i, "angle": 16, "penumbra": 0.7}

# ---------------------------------------------------------------- people
ME, GR, HELM = (-3.0, 1.4), (-7.4, -1.2), (-15.1, 1.45)
YAW = lambda a, b: math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))
ME_YAW, GR_YAW = YAW(ME, GR), YAW(GR, ME)
CREW = {"crew1": (1.8, -3.6), "crew2": (2.4, 3.8), "crew3": (-1.8, -4.4), "deckhand": (4.0, 2.0), "swordsman": (0.9, 4.3), "cook": (-10.6, 3.4)}
PAIR = {"neutralTalk": "smug", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank",
        "smug": "happyArcs", "dotSmile": "happyArcs", "happyArcs": "dotSmile", "grin": "catSmile", "catSmile": "grin", "cheeky": "smug", "proud": "dotSmile",
        "thinking": "suspicious", "suspicious": "thinking", "determined": "deadpan", "surprised": "shocked", "shocked": "surprised", "awkward": "sweatSmile",
        "sweatSmile": "awkward", "hollowShock": "scream", "scream": "hollowShock", "starstruck": "bigHappy", "mouthSmall": "blank", "angryTalk": "angryFrown",
        "angryFrown": "angryTalk", "fuming": "angryTalk", "dizzy": "disgust", "disgust": "dizzy", "wink": "smug", "stern": "sternTalk", "sternTalk": "stern"}
MOODS = {"calm": ["happyArcs", "dotSmile", "grin", "neutralTalk", "catSmile", "thinking", "smug", "proud"],
         "worried": ["worried", "nervous", "shocked", "surprised", "awkward", "sweatSmile", "suspicious", "hollowShock"],
         "stunned": ["blank", "hollowShock", "mouthSmall", "shocked", "surprised", "deadpan"],
         "cheer": ["bigHappy", "laugh", "starstruck", "proud", "happyArcs", "grin", "catSmile"]}
def FACES_BG(ch, mood, dur=60):
    """the character's own resting face first, then a few faces from the mood (so no two crew wear the same face)"""
    m = MOODS[mood]; i = sum(map(ord, ch)); k = (i * 7 + len(shots) * 3) % len(m); step = 22 + (i * 13) % 19; off = 6 + (i * 11) % 9
    out = [{"f": 0, "v": REST.get(ch, m[k]) if mood == "calm" else m[k]}]
    for n in range(1, 5):
        if off + n * step < dur: out.append({"f": off + n * step, "v": m[(k + n * (2 + i % 3)) % len(m)]})
    return out
def A(ch, x, z, yaw=0, face=None, faces=(), clips=(), path=None, item=None, bg=None, deck=0, **kw):
    a = {"character": ch, "pos": [x, z]}
    if yaw is not None and (not path or kw.pop("keepyaw", False)): a["yaw"] = yaw
    base = ch.replace("bare", "").replace("hat", "").replace("nofloat", "")
    a["faces"] = FACES_BG(base, *bg) if bg else [{"f": 0, "v": face or REST.get(base, "neutralTalk")}] + [{"word": w, "v": v} for w, v in faces]
    if path: a["path"] = [{"f": f, "pos": [px, pz]} for f, px, pz in path]; a["pos"] = [path[0][1], path[0][2]]
    if item: a["prop"] = "item"; a["item"] = item
    if deck: a["lift"] = [{"f": 0, "y": deck}]
    cl = list(clips)
    if cl: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": -w - 1 if w < -1 else 0}) for c, w in cl]
    a.update(kw); return a
def me(face="worried", faces=(), x=ME[0], z=ME[1], yaw=ME_YAW, v="me", **kw): return A(v, x, z, yaw, face, faces, **kw)
def gr(face="smug", faces=(), x=GR[0], z=GR[1], yaw=GR_YAW, v="gristle", **kw): return A(v, x, z, yaw, face, faces, **kw)
def crew(mood="calm", d=60, only=None, look=None, **kw):
    out = []
    for ch, (x, z) in CREW.items():
        if only and ch not in only: continue
        tgt = look or ME; out.append(A(ch, x, z, YAW((x, z), tgt), bg=(mood, d), **kw))
    return out

# ---------------------------------------------------------------- camera
def cam(target, frm, push=0.22, whip=None, shake=None, fov=47, rise=0, hh=0.35, to=None, arc=0, sway=1.2, swayP=150):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.12) if near else push) for i in range(3)]; p1[1] += rise
    if arc:
        dx, dz = p1[0] - t[0], p1[2] - t[2]; c, s = math.cos(math.radians(arc)), math.sin(math.radians(arc))
        p1 = [t[0] + dx * c + dz * s, p1[1], t[2] - dx * s + dz * c]
    elif not to: p1[0] += 0.8 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    p0, p1 = keep_on_deck(p0), keep_on_deck(p1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 5, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    keys.append({"u": 1, "pos": p1, "target": t, "ease": "easeInOutSine" if not whip else "linear"})
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    if hh: c["handheld"] = {"ampDeg": hh}
    if sway: c["sway"] = {"ampDeg": sway, "period": swayP, "phase": len(shots) * 1.3}   # the ship rolls under every shot
    return c
MASTS = [(0, 0, 42), (12, 0, 36), (-16.5, 0, 31)]
def keep_on_deck(p):
    """a camera over the deck stays inside the bulwarks (outside them the shrouds and ratlines fill the frame) and out of the masts"""
    x, y, z = p
    if -14 < x < 16 and abs(z) < 12 and y < 14 and abs(z) > 4.2: z = math.copysign(4.2, z)
    for mx, mz, h in MASTS:
        d = math.hypot(x - mx, z - mz)
        if d < 1.7 and y < h: k = 1.7 / max(d, 1e-3); x, z = mx + (x - mx) * k, mz + (z - mz) * k
    return [x, y, z]
IMPACT = lambda f=0, a=0.6: [{"f0": f, "f1": f + 10, "ampDeg": [a, a], "mode": "alt", "decay": 0.75}]
DOF = lambda t=0, ap=0.002, pulls=None: {"dof": {"target": t, "aperture": ap, **({"pulls": pulls} if pulls else {})}}
def close_on(x, z, facing, dist=7.6, side=1.2, h=4.9, ty=4.7, y=0, **kw):
    a = math.radians(facing); fx, fz = math.sin(a), math.cos(a); sx, sz = fz, -fx
    return cam([x, ty + y, z], [x + fx * dist + sx * side, h + y, z + fz * dist + sz * side], **kw)
def ots(over, at, dist=3.2, h=5.6, ty=4.4, side=1.4, **kw):
    dx, dz = at[0] - over[0], at[1] - over[1]; n = math.hypot(dx, dz); ux, uz = dx / n, dz / n
    return cam([at[0], ty, at[1]], [over[0] - ux * dist + uz * side, h, over[1] - uz * dist - ux * side], **kw)
def OBJ(*items): return {"type": "objects", "items": [dict(i) for i in items]}
SPRAY = lambda: {"type": "motes", "area": [-20, 0.5, -10, 20, 9, 9], "count": 90, "color": "#f2fbff", "size": 0.06}

# ---------------------------------------------------------------- ships and props
NAVY = lambda x=30, z=-75, ry=15, **k: {"style": "navy", "x": x, "z": z, "ry": ry, "scale": 1.15, **k}
MARINES = lambda mood="calm", d=60: [A("navy1", -1.5, -3.2, 10, bg=(mood, d)), A("navy2", 2.8, -2.6, -20, bg=(mood, d)), A("navy3", 6.0, 3.0, 200, bg=(mood, d)), A("sailor", -9.5, 3.0, 120, bg=(mood, d))]
def on_ship(ship, x, z):
    """world position of a spot on another ship's deck (ships are built at the origin, then scaled and turned by ry)"""
    r = math.radians(ship["ry"]); k = ship.get("scale", 1)
    return [ship["x"] + k * (x * math.cos(r) + z * math.sin(r)), ship["z"] + k * (-x * math.sin(r) + z * math.cos(r))]
FLAMINGO = lambda pos, grow=None, scale=1, yaw=0: {"kind": "flamingo", "pos": list(pos), "yaw": yaw, "scale": scale, **({"grow": grow} if grow else {})}
GIANT = (8, 0, 36)            # the giant flamingo, floating off the starboard side (sea at y -3.6)

# ---------------------------------------------------------------- the shot writer
POPS = ["pop_soft_in", "pop_b", "pop_c", "pop_soft"]; WHOOSH = ["whoosh_air", "whoosh_short"]
_k = {"pop": 0, "whoosh": 0}
def nxt(kind):
    lst = POPS if kind == "pop" else WHOOSH; v = lst[_k[kind] % len(lst)]; _k[kind] += 1; return v
def S(id, cue, scene, actors, camera, vfx=(), sfx=(), pop=None, talk=(), touch=None, lights=None, setParams=None, **over):
    for a in actors:
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR: a["faces"].append({"f": 14 + 7 * (len(shots) % 3), "v": PAIR[a["faces"][0]["v"]]})
    if talk and actors: actors[0]["talk"] = list(talk) if talk is not True else True
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    s["setParams"] = {"sea": {"speed": 1.5}, **(setParams or {})}
    s["shadow"] = {"focus": [camera["keys"][-1]["target"][0], 0, camera["keys"][-1]["target"][2]], "extent": 40}
    if lights: s["lights"] = lights
    if vfx: s["vfx"] = list(vfx)
    sx = list(sfx)
    if any(k.get("f") == -1 for k in camera["keys"]): sx.append({"type": nxt("whoosh"), "at": 0})
    if pop is not None: sx.append({"type": nxt("pop"), "word": pop})
    if sx: s["sfx"] = sx
    if "cine" not in over and actors: over["cine"] = DOF(0)
    s.update(over)
    if touch: TOUCH[s["id"]] = [touch] if isinstance(touch[0], str) else touch
    shots.append(s); CUES.append(cue)
    return s
NEXT = [0, 7, 9, 14, 19, 25, 31, 37, 44, 51, 54, 60, 63, 67, 73, 75, 83, 85, 89, 97, 100, 107, 114, 118, 122, 125, 129, 132, 137, 140, 146,
        151, 155, 160, 162, 166, 171, 179, 181, 184, 189, 194, 198, 207, 213, 218, 224, 231, 237, 241, 250]
def D(cue):
    i = NEXT.index(cue); return (fr(NEXT[i + 1]) if i + 1 < len(NEXT) else round(WT[-1]["end"] * 30) + 32) - fr(cue)
EYE = 4.6   # head height of a standing actor on the main deck

# ================================================================ 1. where am I (0-30)
S("hook", 0, "sea", [me("shocked", [(4, "hollowShock")], yaw=-150, clips=[("shrugOut", 2)])] + crew("stunned", D(0), only=["crew3", "cook"], look=ME),
  close_on(*ME, -150, dist=6.8, side=1.2, h=4.6, push=0.14, fov=50, whip=-5), lights=[FACEKEY(*ME)], vfx=[SPRAY()], cine=DOF(0, 0.0018))
S("1715", 7, "sea", [], cam([2, 10, 0], [-58, 30, 70], push=0.16, fov=46, sway=0), setParams={"sea": {"speed": 1.5}, "ships": [NAVY(80, -150, 20)]}, pop=8,
  cine=DOF([2, 10, 0], 0.0004))
S("goggles", 9, "sea", [me("worried", [(12, "nervous")], yaw=-160)], close_on(ME[0], ME[1], -160, dist=5.8, side=0.8, h=5.0, ty=5.0), lights=[FACEKEY(*ME)],
  cine=DOF(0, 0.0028), pop=13)
S("float", 14, "sea", [me("awkward", [(17, "sweatSmile")], yaw=-140, clips=[("shrugOut", 15)])], close_on(*ME, -140, dist=6.2, side=-1.0, h=2.2, ty=2.8, push=0.12, rise=1.6),
  lights=[FACEKEY(*ME)], cine=DOF(0, 0.0022), pop=17)

# the deck tips left, then right: a big roll, the crew stagger
S("tipped", 19, "sea", [me("shocked", [(23, "hollowShock")], yaw=-140, clips=[("braceWind", 20)])] + crew("worried", D(19), clips=[("braceWind", 21)]),
  cam([0, 3, 0], [-11.5, 9.5, 9.5], push=0.15, fov=52, sway=7, swayP=40), cine=DOF([ME[0], 3.5, ME[1]], 0.001),
  setParams={"sea": {"speed": 1.5, "chop": 1.6}})
S("stomach", 25, "sea", [me("dizzy", [(27, "disgust")], yaw=-150, clips=[("cower", 28)])], close_on(ME[0], ME[1], -150, dist=6.6, side=1.0, sway=4, swayP=50),
  lights=[FACEKEY(*ME)], cine=DOF(0, 0.0024), pop=27)

# ================================================================ 2. the warship, the captain (31-72)
WS = NAVY(30, -75, 15)
ACROSS_CREW = [A(c, *pt, YAW(pt, (0, 0)), bg=("calm", 60), scale=1.15) for c, pt in (("navy1", on_ship(WS, -4, -2.5)), ("navy3", on_ship(WS, 3, -2.8)), ("navy2", on_ship(WS, 8, -1.5)))]
S("across", 31, "battle", [me("worried", x=-1.0, z=-4.4, yaw=200)] + ACROSS_CREW, cam([30, 4, -75], [1.2, 6.2, -1.2], push=0.1, fov=34), setParams={"ships": [NAVY(30, -75, 15)]},
  cine=DOF([30, 4, -75], 0.0006))
S("hatches", 37, "battle", [A(c, x, 3.6, 170 + 15 * k, bg=("calm", 70)) for k, (c, x) in enumerate((("navy1", -6.0), ("navy2", 0.9), ("navy3", 5.2), ("sailor", 10.0)))], cam([0, 3, 0], [-30, 2.0, 30], to=[-36, 1.6, 22], fov=40, sway=0.6),
  setParams={"hero": {"style": "navy"}}, cine=DOF([-3, 2, 6], 0.0006), pop=40)
S("staring", 44, "sea", crew("worried", D(44), look=GR) + [gr("smug")], cam([0.5, 3.8, 0.4], [-11.5, 8.8, 3.4], push=0.16, fov=50),
  cine=DOF([-3, 4.5, 0], 0.0012))
S("gristle", 51, "sea", [gr("smug", [(53, "grittedAngry")], yaw=60)], close_on(GR[0], GR[1], 60, dist=7.0, side=-1.0, h=3.4, ty=5.2),
  lights=[FACEKEY(*GR, 130)], cine=DOF(0, 0.0022), pop=52, sfx=[{"type": "pop_c", "word": 53}])
S("staringme", 54, "sea", [gr("suspicious", [(57, "angryFrown")]), me("nervous")], ots(ME, GR, dist=3.0), lights=[FACEKEY(*GR)], cine=DOF([GR[0], EYE, GR[1]], 0.0018))
S("whoareyou", 60, "sea", [gr("angryTalk", [(62, "fuming")], clips=[("pointSide", 60)])], close_on(GR[0], GR[1], GR_YAW, dist=6.4, side=1.0), talk=True,
  lights=[FACEKEY(*GR, 130)], cine=DOF(0, 0.0024))
S("explain", 63, "sea", [me("sweatSmile", [(66, "awkward")], clips=[("shrugOut", 64)]), gr("angryFrown")], close_on(*ME, ME_YAW - 35, dist=6.4, side=0.6), talk=True,
  lights=[FACEKEY(*ME)], cine=DOF([ME[0], EYE, ME[1]], 0.0018))
BOOTS = (GR[0] + 1.0, GR[1] + 0.8)
PUD = {"kind": "puddle", "pos": [BOOTS[0], 0.02, BOOTS[1]], "grow": [{"f": 0, "v": 0.01}, {"f": L(67, 69), "v": 0.01}, {"f": L(67, 69) + 6, "v": 1.0}]}
S("threwup", 67, "sea", [me("disgust", [(68, "dizzy")], x=GR[0] + 1.9, z=GR[1] + 1.6, yaw=GR_YAW + 180), gr("angryFrown", [(70, "hollowShock")])],
  close_on(GR[0] + 1.9, GR[1] + 1.6, GR_YAW + 180 - 50, dist=6.2, side=0.3, h=4.8, ty=4.4, fov=52), vfx=[OBJ(PUD)], cine=DOF([BOOTS[0], 0.6, BOOTS[1]], 0.002),
  sfx=[{"type": "pop_b", "word": 69}])
S("naturally", 73, "sea", [gr("fuming", [(74, "disgust")], x=GR[0], z=GR[1], yaw=GR_YAW)], close_on(GR[0], GR[1], GR_YAW, dist=6.8, side=-1.4),
  vfx=[OBJ({**PUD, "grow": None})], lights=[FACEKEY(*GR, 130)], cine=DOF(0, 0.0022))

# ================================================================ 3. the wheel, the cannonball (75-106)
d = D(75)
S("wheel", 75, "battle", [me("nervous", [(79, "determined")], x=HELM[0], z=HELM[1], yaw=180, deck=3, clips=[("reachForward", 76)])],
  close_on(*HELM, 180, dist=5.6, side=1.0, y=3, ty=4.6, h=5.0), setParams={"ships": [NAVY(40, -70, 25)]},
  lights=[FACEKEY(HELM[0], HELM[1], 120, y=3)], cine=DOF(0, 0.0018))
d = D(83)
S("spun", 83, "battle", [me("hollowShock", [(84, "scream")], x=HELM[0], z=HELM[1], yaw=180, deck=3, clips=[("hangOn", 83)])],
  close_on(*HELM, 180, dist=5.0, side=-1.4, y=3, ty=4.0, h=4.6, fov=50, sway=4, swayP=36), setParams={"wheel": [{"f": 0, "a": 0}, {"f": d, "a": 720}]},
  lights=[FACEKEY(HELM[0], HELM[1], 120, y=3)], cine=DOF([HELM[0] + 1.6, 5.8, 0], 0.002), pop=84)
d = D(85)   # the ship swings: camera high, arcing fast round the ship (the sea turns under it)
S("swung", 85, "battle", [], cam([0, 4, 0], [-40, 26, 40], fov=48, push=0.05, arc=-40, sway=3, swayP=60), setParams={"ships": [NAVY(45, -80, 30)], "sea": {"speed": 4, "chop": 1.4}},
  cine=DOF([0, 4, 0], 0.0005))
d = D(89)
SPL = {"f": L(89, 92) - 2, "x": -6, "z": -24, "size": 1.5}
S("splash", 89, "battle", [A("crew1", -1.0, -4.4, 200, "hollowShock", [(93, "scream")]), me("shocked", x=-5.0, z=-3.8, yaw=190)],
  cam([-6, 3, -24], [3.0, 6.4, 1.8], push=0.14, fov=48), setParams={"ships": [NAVY(25, -78, 20)], "splashes": [SPL]},
  sfx=[{"type": "pop_c", "word": 92}], cine=DOF([-6, 3, -24], 0.0007))
SHOTS_SPLASH = shots[-1]; SHOTS_SPLASH["camera"]["shake"] = IMPACT(L(89, 92), 0.5)
S("gasped", 97, "battle", crew("stunned", D(97), only=["crew1", "crew2", "crew3", "cook"]) + [A("deckhand", *CREW["deckhand"], YAW(CREW["deckhand"], ME), "hollowShock", [(99, "shocked")])],
  close_on(*CREW["crew3"], YAW(CREW["crew3"], ME), dist=6.4, side=1.4, ty=4.6), cine=DOF(0, 0.0016), pop=99)
S("steered", 100, "battle", [A("deckhand", *CREW["deckhand"], YAW(CREW["deckhand"], HELM), "bigHappy", [(103, "laugh")], clips=[("armsUp", 101)])],
  close_on(*CREW["deckhand"], YAW(CREW["deckhand"], HELM), dist=7.0, side=1.0), talk=True, lights=[FACEKEY(*CREW["deckhand"], 120)], cine=DOF(0, 0.0022), pop=106)

# ================================================================ 4. the sail drops, the flamingo grows (107-150)
d = D(107)
ROPE = (1.6, -4.4)
S("leaned", 107, "battle", [me("awkward", [(110, "sweatSmile")], path=[(0, -2.4, -3.0), (d - 8, ROPE[0], ROPE[1])], clips=[("walk", -1), ("braceWind", 110)])],
  cam([0.0, 3.6, -3.6], [-7.0, 5.2, 3.6], push=0.12, fov=48), cine=DOF(0, 0.0016))
d = D(114)
S("saildrop", 114, "battle", [me("shocked", x=ROPE[0], z=ROPE[1], yaw=10)], cam([2, 18, 0], [-8, 2.5, 6.5], push=0.06, fov=56, sway=1.5),
  setParams={"sails": {"drop": L(114, 117) - 4}}, cine=DOF([2, 16, 0], 0.0004), pop=117)
S("wind", 118, "battle", [], cam([0, 16, 0], [60, 14, 55], push=0.1, fov=46, sway=0), setParams={"sea": {"speed": 8, "chop": 1.2}}, cine=DOF([0, 16, 0], 0.0004))
S("shot", 122, "battle", [], cam([20, 3, 0], [42, -2.2, 10], to=[38, -2.0, 9], fov=50, sway=2, swayP=50), setParams={"sea": {"speed": 16, "chop": 1.3}},
  vfx=[{"type": "motes", "area": [20, -3, -8, 50, 3, 12], "count": 150, "color": "#f2fbff", "size": 0.08}], cine=DOF([20, 3, 0], 0.0006))
SHOT_FWD = shots[-1]; SHOT_FWD["camera"]["shake"] = [{"f0": 0, "f1": 40, "ampDeg": [0.25, 0.25], "mode": "random"}]
S("straightat", 125, "battle", [me("hollowShock", [(127, "scream")], x=17.5, z=0.8, yaw=90, deck=2.4)],
  cam([90, 6, 0], [13.0, 3 + 4.6, -1.6], push=0.1, fov=38, sway=2), setParams={"sea": {"speed": 12}, "ships": [NAVY(95, -6, 80)]}, cine=DOF([90, 6, 0], 0.0005))
S("panicked", 129, "battle", [me("scream", [(130, "hollowShock")], x=17.5, z=0.8, yaw=200, deck=2.4, clips=[("castUpBoth", 130)])],
  close_on(17.5, 0.8, 200, dist=6.4, side=1.0, y=2.4, sway=3), lights=[FACEKEY(17.5, 0.8, 120, y=2.4)], cine=DOF(0, 0.0024), pop=130)
BLOW = (-5.6, -1.0)
d = D(132)
MEB = (-1.9, -1.0)    # me blowing it up, beside the main mast, facing aft at the flamingo
FL = lambda a, b, d: OBJ(FLAMINGO((BLOW[0], 0, BLOW[1]), [{"f": 0, "v": a}, {"f": d, "v": b}], yaw=90))
S("blowing", 132, "battle", [me("squeeze", [(135, "determined")], v="menofloat", x=MEB[0], z=MEB[1], yaw=-90, clips=[("reachForward", 133)])],
  cam([-3.2, 3.6, -1.0], [-6.2, 5.0, 3.8], push=0.12, fov=50), vfx=[FL(0.6, 1.2, d)], lights=[FACEKEY(*MEB)], cine=DOF([MEB[0], EYE, MEB[1]], 0.0016), pop=136)
d = D(137)
S("harder", 137, "battle", [me("squeeze", [(139, "fuming")], v="menofloat", x=MEB[0], z=MEB[1], yaw=-90, clips=[("reachForward", -1)])],
  close_on(*MEB, -20, dist=5.6, side=0.4), vfx=[FL(1.2, 1.8, d)], lights=[FACEKEY(*MEB)], cine=DOF(0, 0.0022), pop=139)
d = D(140)
MEB2 = (-1.2, 2.6)
S("biggerme", 140, "battle", [me("hollowShock", [(143, "starstruck")], v="menofloat", x=MEB2[0], z=MEB2[1], yaw=90)]
  + [A(c, x, z, YAW((x, z), BLOW), bg=("stunned", d)) for c, (x, z) in (("crew3", (-1.8, -4.4)), ("swordsman", (0.9, -3.4)))],
  close_on(*MEB2, 90, dist=6.0, side=-1.0, h=3.2, ty=5.0, fov=56), vfx=[OBJ(FLAMINGO((BLOW[0], 0, BLOW[1]), [{"f": 0, "v": 1.8}, {"f": d, "v": 2.6}], yaw=-90))], cine=DOF([BLOW[0], 4, BLOW[1]], 0.001), pop=143)
d = D(146)
S("biggersail", 146, "battle", [], cam([6, 20, 20], [-22, 7, -62], push=0.1, fov=52, sway=0), setParams={"sea": {"speed": 6}},
  vfx=[OBJ(FLAMINGO(GIANT, [{"f": 0, "v": 7}, {"f": d, "v": 15}], yaw=180))], cine=DOF([4, 22, 14], 0.0003), pop=147)

# ================================================================ 5. the navy captain, the monster (151-178)
ADM = (-4.0, -2.0)
NAVYDECK = {"hero": {"style": "navy"}, "ships": [{"style": "pirate", "x": 40, "z": 120, "ry": 200}]}
GIANT_FAR = FLAMINGO((46, 0, 150), scale=15, yaw=0)
S("navycapt", 151, "battle", [A("admiral", *ADM, 5, "suspicious", [(154, "thinking")], item={"kind": "telescope", "scale": 1.2}, clips=[("holdTiny", -1)]),
                              A("sailor", -8.5, -0.6, 15, "surprised", [(153, "blank")])] + MARINES("calm", 45)[:3],
  close_on(*ADM, 5, dist=7.6, side=-1.6, push=0.12), setParams=NAVYDECK, vfx=[OBJ(GIANT_FAR)],
  lights=[FACEKEY(ADM[0], ADM[1] - 12)], cine=DOF(0, 0.0018))
S("telescope", 155, "battle", [A("admiral", *ADM, 15, "suspicious", [(158, "surprised")], item={"kind": "telescope", "scale": 1.2}, clips=[("holdTiny", -1)])],
  close_on(ADM[0], ADM[1], 15, dist=6.2, side=-0.8), setParams=NAVYDECK, lights=[FACEKEY(*ADM, 120)], cine=DOF(0, 0.0024), pop=158)
d = D(160)
TEL = {"kind": "telescope", "scale": 1.2, "pos": [ADM[0] + 0.6, 3.2, ADM[1] + 0.8], "keys": [{"f": 0, "pos": [ADM[0] + 0.6, 3.2, ADM[1] + 0.8]}, {"f": 9, "pos": [ADM[0] + 0.9, 0.12, ADM[1] + 1.3], "yaw": 50}]}
S("dropped", 160, "battle", [A("admiral", *ADM, 15, "hollowShock", [(161, "shocked")])], close_on(*ADM, 15, dist=6.0, side=-0.8, h=3.6, ty=3.4, rise=1.2),
  setParams=NAVYDECK, vfx=[OBJ(TEL)], cine=DOF(0, 0.0018), sfx=[{"type": "pop_b", "at": 9}])
S("monster", 162, "battle", [A("admiral", *ADM, 195, "scream", [(164, "hollowShock")], clips=[("castUpBoth", 162)]), A("sailor", -8.5, -0.6, 160, "scream", clips=[("cower", 163)])] + [dict(m, faces=[{"f": 0, "v": "hollowShock"}, {"f": 9, "v": "scream"}]) for m in MARINES()[:3]],
  close_on(ADM[0], ADM[1], 195, dist=6.4, side=1.0), setParams=NAVYDECK, talk=True, lights=[FACEKEY(ADM[0], ADM[1] + 12)], cine=DOF(0, 0.0024), pop=163)
d = D(166)
def FLEE(d):
    """the warship swings away and sails off bow first: each key's heading points along the way it moves"""
    out, x, z, ry = [], 20.0, -50.0, 15.0
    for k in range(9):
        f = round(d * k / 8); t = k / 8
        out.append({"f": f, "x": round(x, 2), "z": round(z, 2), "ry": round(ry, 1)})
        ry = 15 + 60 * min(1, t * 2.2)                    # turns hard to port first, then holds the new course
        sp = 1.2 + 6.5 * t                                 # and picks up speed
        x += math.cos(math.radians(ry)) * sp; z -= math.sin(math.radians(ry)) * sp
    return out
S("fled", 166, "battle", [], cam([20, 10, -40], [-30, 16, 8], push=0.08, fov=46, sway=1),
  setParams={"ships": [NAVY(20, -50, 15, keys=FLEE(d))], "sea": {"speed": 2}},
  vfx=[OBJ(FLAMINGO(GIANT, scale=15, yaw=200))], cine=DOF([20, 10, -40], 0.0004), pop=168)
S("flagwater", 171, "battle", [], cam([0, -3.5, -18], [7.0, 1.6, -29.0], push=0.12, fov=48, sway=1),
  vfx=[OBJ({"kind": "floatingFlag", "pos": [0, -3.55, -18], "yaw": 20})], cine=DOF([0, -3.5, -18], 0.002), pop=174)

# ================================================================ 6. the hat (179-206)
d = D(179)
S("silence", 179, "gold", crew("stunned", d, look=GR) + [gr("blank", yaw=GR_YAW), me("blank")], cam([-4, 3.4, 0], [-1, 13.5, 13.5], push=0.08, fov=48, sway=0.6, hh=0.15),
  vfx=[OBJ(FLAMINGO((-14, 0, -15), scale=3, yaw=60))], cine=DOF([-4, 4, 0], 0.0008))
S("slowly", 181, "gold", [gr("deadpan", [(183, "thinking")])], close_on(GR[0], GR[1], GR_YAW, dist=6.2, side=-1.0, push=0.08), lights=[FACEKEY(*GR, 130, "#ffd0a0")],
  cine=DOF(0, 0.0026))
HAT = {"kind": "tricornHat", "scale": 0.55}
S("tookoff", 184, "gold", [gr("proud", [(186, "dotSmile")], v="gristlebare", item=HAT, clips=[("handOver", 185)]), me("surprised")], ots(ME, GR, dist=2.8, side=1.2),
  lights=[FACEKEY(*GR, 120, "#ffd0a0")], cine=DOF([GR[0], EYE, GR[1]], 0.0018), pop=187)
S("onmyhead", 189, "gold", [me("starstruck", [(192, "proud")], v="mehat"), gr("dotSmile", v="gristlebare")], close_on(ME[0], ME[1], ME_YAW, dist=6.4, side=1.4),
  lights=[FACEKEY(*ME, 130, "#ffd0a0")], cine=DOF(0, 0.0024), pop=191)
S("forty", 194, "gold", [gr("sternTalk", [(197, "proud")], v="gristlebare")], close_on(GR[0], GR[1], GR_YAW, dist=6.8, side=1.2), talk=True,
  lights=[FACEKEY(*GR, 130, "#ffd0a0")], cine=DOF(0, 0.0024))
S("never", 198, "gold", [gr("grin", [(203, "laugh")], v="gristlebare"), me("proud", v="mehat")] + crew("cheer", D(198), only=["crew1", "crew3"]),
  cam([-5.0, 4.2, 0.2], [-5.5, 5.4, 11.5], push=0.12, fov=50), vfx=[OBJ(FLAMINGO((-14, 0, -15), scale=3, yaw=60))], cine=DOF([-5, 4.5, 0], 0.0012), pop=204)

# ================================================================ 7. nobody listened (207-251)
S("seasick", 207, "gold", [me("awkward", [(211, "sweatSmile"), (214, "dizzy")], v="mehat", clips=[("shrugOut", 208)])], close_on(ME[0], ME[1], ME_YAW + 20, dist=6.6, side=1.0),
  talk=True, lights=[FACEKEY(*ME, 120, "#ffd0a0")], cine=DOF(0, 0.0024))
S("bathtub", 213, "gold", [me("dizzy", [(216, "disgust")], v="mehat"), gr("laugh", v="gristlebare", yaw=GR_YAW)], close_on(*ME, ME_YAW + 35, dist=6.4, side=-0.6, sway=3, swayP=60),
  lights=[FACEKEY(*ME, 120, "#ffd0a0")], cine=DOF([ME[0], EYE, ME[1]], 0.0018), pop=217)
d = D(218)
CHEER = [A(ch, x, z, YAW((x, z), (x + 6, 0)), bg=("cheer", d), clips=[("cheerLoop", 219 + k)]) for k, (ch, (x, z)) in enumerate(CREW.items())]
S("nobody", 218, "gold", CHEER + [me("worried", [(220, "nervous")], v="mehat", yaw=-60)], cam([0, 4.0, 0], [14, 7.8, 8.5], push=0.14, fov=50), cine=DOF([0, 4, 0], 0.001))
d = D(224)
S("painting", 224, "gold", [A("cook", 3.0, 2.2, -30, "wink", [(227, "catSmile")], item={"kind": "paintPot", "scale": 0.8}, clips=[("pointUp", 225)]),
                            A("crew3", 4.6, -0.2, -60, "bigHappy", item={"kind": "paintPot", "scale": 0.8})],
  cam([0, 43, 0], [7.5, 39.5, 8.5], push=0.1, fov=46, sway=1.5), setParams={"flagArt": "flamingo"}, cine=DOF([1.5, 43, 0], 0.001), pop=226)

# ---- night: six more ships
d = D(231)
S("night", 231, "night", [me("blank", [(233, "worried")], v="mehat", x=6.0, z=-4.4, yaw=20)], close_on(6.0, -4.4, 40, dist=7.0, side=-1.0, ty=5.0, h=5.6),
  setParams={"sea": {"speed": 1, "color": "#0e2236"}, "flagArt": "flamingo"}, lights=[FACEKEY(6.0, -4.4, 200, "#a8c0ff")], cine=DOF(0, 0.0022),
  sfx=[{"type": "transition", "at": 0}])
d = D(237)
SIX = [NAVY(-60 + k * 24, -120 - (k % 2) * 25, 10 + k * 4, keys=[{"f": 0, "x": -60 + k * 24, "z": -130 - (k % 2) * 25, "ry": 10 + k * 4}, {"f": d, "x": -60 + k * 24, "z": -112 - (k % 2) * 25, "ry": 10 + k * 4}]) for k in range(6)]
S("sixships", 237, "night", [], cam([0, 8, -120], [8, 9, 8], push=0.06, fov=48, sway=1.2), setParams={"ships": SIX, "sea": {"speed": 1, "color": "#0e2236"}, "flagArt": "flamingo"},
  cine=DOF([0, 8, -120], 0.0004), pop=238)
S("thatshow", 241, "night", [me("worried", [(244, "awkward")], v="mehat", x=6.0, z=-4.4, yaw=20)], close_on(6.0, -4.4, 20, dist=7.0, side=1.0, ty=5.0, h=5.2),
  setParams={"ships": SIX, "sea": {"speed": 1, "color": "#0e2236"}, "flagArt": "flamingo"}, lights=[FACEKEY(6.0, -4.4, 220, "#a8c0ff")], cine=DOF(0, 0.0022), pop=249)
S("became", 250, "night", [me("determined", [(251, "smug")], v="mehat", x=6.0, z=-4.4, yaw=20)], close_on(6.0, -4.4, 20, dist=7.4, side=0.4, ty=5.0, h=5.2, push=0.16),
  setParams={"ships": SIX, "sea": {"speed": 1, "color": "#0e2236"}, "flagArt": "flamingo"}, lights=[FACEKEY(6.0, -4.4, 240, "#a8c0ff")], cine=DOF(0, 0.0026))

# ---------------------------------------------------------------- the template's sound pass (TEMPLATE.md "Sound")
SHOT = {sh["id"].split("_", 1)[1]: sh for sh in shots}
WORLD = {w for w in ("sea_waves", "ship_creak", "seagulls", "cannon_fire", "water_splash", "sail_flap", "sea_rush", "wheel_spin", "balloon_inflate", "vomit", "telescope_clang")}
SFXDIR = os.path.join(HERE, "..", "..", "sfx"); MISSING = set()
def add_sfx(name, *items):   # world sounds wait until they are fetched (sfx_wanted.json); until then they are skipped
    for it in items:
        if it["type"] in WORLD and not os.path.exists(os.path.join(SFXDIR, it["type"] + ".wav")): MISSING.add(it["type"]); continue
        SHOT[name].setdefault("sfx", []).append(it)
def punch(name, word, a=0.35, sound="pop_b"):
    sh = SHOT[name]; f = L(sh["cue"], word)
    sh["camera"].setdefault("shake", []).extend(IMPACT(f, a)); add_sfx(name, {"type": sound, "word": word})
PEAK = json.load(open(os.path.join(HERE, "..", "..", "sfx", "warrior_risers", "peaks.json")))
WR = lambda n, word, gain=6: {"type": f"warrior_risers/riser_{n:02d}", "word": word, "lead": PEAK[f"riser_{n:02d}"]["peak_s"], "gain": gain}
add_sfx("hook", {"type": "warrior_risers/riser_05", "at": 0, "gain": 10},
        WR(10, 84), WR(2, 117, 5), WR(11, 123), WR(8, 143, 5), WR(14, 147), WR(6, 163, 5), WR(13, 168), WR(12, 189, 5), WR(7, 203))
SHOT["hook"]["camera"].setdefault("shake", []).extend(IMPACT(41, 0.3))
# add_sfx("gasped", {"type": "yeah_kid", "word": 101, "gain": -3})   # off until the kid-reaction files are found
# zaiyh's pirate theme (2026-12-05): under the last two lines, from "That night" to the end
add_sfx("night", {"type": "pirate_theme", "at": 0, "dur": 6.9, "gain": 6, "duck": 10})
# world sounds (sfx_wanted.json, fetched only with zaiyh's OK)
for n in ("1715", "across", "staring", "gristle", "silence", "never", "nobody"): add_sfx(n, {"type": "sea_waves", "at": 0, "dur": "shot", "gain": 2})
for n in ("hook", "tipped", "stomach", "wheel", "leaned"): add_sfx(n, {"type": "ship_creak", "at": 0, "dur": "shot", "gain": 0})
add_sfx("hook", {"type": "seagulls", "at": 0, "dur": "shot", "gain": -4}); add_sfx("1715", {"type": "seagulls", "at": 0, "dur": "shot", "gain": -2})
add_sfx("hatches", {"type": "cannon_fire", "word": 41, "gain": -2}); add_sfx("splash", {"type": "cannon_fire", "at": 0, "gain": -4}, {"type": "water_splash", "word": 92, "gain": 2})
add_sfx("saildrop", {"type": "sail_flap", "word": 117, "gain": 2}); add_sfx("wind", {"type": "sail_flap", "at": 0, "gain": -2})
for n in ("wind", "shot", "straightat"): add_sfx(n, {"type": "sea_rush", "at": 0, "dur": "shot", "gain": 4})
add_sfx("spun", {"type": "wheel_spin", "at": 0, "gain": 0})
add_sfx("blowing", {"type": "balloon_inflate", "word": 133, "gain": 0}); add_sfx("harder", {"type": "balloon_inflate", "at": 0, "gain": 2}); add_sfx("biggerme", {"type": "balloon_inflate", "at": 0, "gain": 2})
add_sfx("threwup", {"type": "vomit", "word": 68, "gain": -4})
add_sfx("dropped", {"type": "telescope_clang", "at": 9, "gain": -2})
punch("gristle", 53, 0.3, "pop_c"); punch("monster", 163, 0.45, "pop_c"); punch("biggersail", 150, 0.4, "pop_soft_in"); punch("onmyhead", 193, 0.3, "pop_soft_in")
WANTED = [
 {"name": "sea_waves", "query": "ocean waves boat", "kind": "loop", "min": 8, "max": 300, "avoid": ["music"]},
 {"name": "ship_creak", "query": "wooden ship creaking", "kind": "loop", "min": 4, "max": 300, "avoid": ["music"]},
 {"name": "seagulls", "query": "seagulls", "kind": "loop", "min": 4, "max": 200, "avoid": ["music"]},
 {"name": "cannon_fire", "query": "cannon fire", "kind": "oneshot", "min": 0.5, "max": 15, "keep": 2.5, "avoid": ["sci-fi", "laser", "scifi"]},
 {"name": "water_splash", "query": "big water splash", "kind": "oneshot", "min": 0.4, "max": 10, "keep": 2.0},
 {"name": "sail_flap", "query": "sail flapping wind", "kind": "oneshot", "min": 0.5, "max": 30, "keep": 2.0},
 {"name": "sea_rush", "query": "boat wake water", "kind": "loop", "min": 3, "max": 200, "avoid": ["music", "engine"]},
 {"name": "wheel_spin", "query": "ratchet", "kind": "oneshot", "min": 0.4, "max": 10, "keep": 1.5},
 {"name": "balloon_inflate", "query": "balloon inflating", "kind": "oneshot", "min": 0.5, "max": 15, "keep": 1.4},
 {"name": "vomit", "query": "vomit", "kind": "oneshot", "min": 0.3, "max": 8, "keep": 1.2},
 {"name": "telescope_clang", "query": "metal pipe drop", "kind": "oneshot", "min": 0.2, "max": 6, "keep": 1.0},
]
json.dump(WANTED, open(os.path.join(HERE, "sfx_wanted.json"), "w"), indent=1)

# ---------------------------------------------------------------- write
assert CUES == NEXT, ([c for c in CUES if c not in NEXT], [c for c in NEXT if c not in CUES])
story = {"audio": "audio/pirate.wav", "names": ["Gristle"], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
json.dump(TOUCH, open(os.path.join(HERE, "touch_ok.json"), "w"), indent=1)
print(len(shots), "shots;", "world sounds not fetched yet:", sorted(MISSING))
