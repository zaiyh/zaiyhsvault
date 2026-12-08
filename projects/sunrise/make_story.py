"""Writes story.json for "sunrise" (The Kids Sing The Sun Up). One block per shot, with the word it starts on.
usage (studio folder): python3 projects/sunrise/make_story.py && npx tsx scripts/build-video.ts projects/sunrise

Built on lab/TEMPLATE.md (pig-pet v7/v8 blueprint), scripts/story_kit.py, lab/lessons.md and projects/sunrise/notes.md.
Trial rules for this video (notes.md, stage 1): the sun is the meter (vfx sun: it rises only while the singing lasts and
sinks back when it stops), a still camera by default (push on about 5 beats, shake about 4 times, whips only into
reveals), a climax built on the hero's costly choice (she sings badly, in front of everyone who calls her Rusty).
Places (all new, sets/sunriseTown.ts): choirHill (risers face -z, the sun rises at -z over the far ridge), rooftops
(her roof deck, the chimney at (2.6, -2.8), the hatch at (-3, 1.8), Choir Hill far off at -z), hillLane (street along x,
uphill fronts at z -4.2: keep cameras inside z -4..4).
Colour arc: predawn indigo -> pink dawn (the hook and the rules) -> night (the failed days) -> the dark hill on day three
-> pink -> gold when the sun clears -> a darker gold coda (exposure 0.9, lessons: arc).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from story_kit import Kit, YAW, IMPACT, DOF

# ---------------------------------------------------------------- looks and scenes
STONE = (-9.0, -13.0)                              # the singing stone, moved off the climax camera lines (it blocked 8 board frames at (0, -7))
def H(look, **sp): return dict(set="choirHill", look=look, setParams={"stone": list(STONE), **sp})
def R(look, **sp): return dict(set="rooftops", look=look, setParams=sp)
def LN(look, **sp): return dict(set="hillLane", look=look, setParams=sp)
SCENES = {"hilln": H("PREDAWN", night=True), "hillnc": H("PREDAWN", night=True, crowd=1), "hillp": H("DAWN_PINK"),
          "hillpc": H("DAWN_PINK", crowd=1), "hillg": H("SUNRISE_GOLD"), "hillgc": H("SUNRISE_GOLD", crowd=1),
          "roofn": R("PREDAWN", night=True, hatch="open"), "roofp": R("DAWN_PINK", hatch="open"), "roofl": R("PREDAWN", night=True, hatch="locked"),
          "lanen": LN("PREDAWN", night=True), "lanef": LN("PREDAWN", night=True, frost=True), "lanep": LN("DAWN_PINK")}
CODA = {"exposure": 0.9}                        # lessons (gnomes, arc 61): the golden coda graded darker than the climax

CUES = [0, 3, 10, 14, 16, 19, 22, 29, 35, 43, 47, 53, 59, 65, 70, 73, 79, 81, 87, 92, 99, 104, 107, 113, 118, 121, 126, 131,
        136, 144, 148, 152, 153, 158, 163, 167, 173, 177, 182, 184, 187, 191, 196, 197, 204, 209, 211, 216, 223, 226, 230, 232,
        238, 242, 249, 253, 257, 263, 266, 273, 281, 284, 289, 293, 297, 300, 306, 307, 308, 314, 318, 323, 326, 331, 336, 343,
        345, 346, 349, 352, 356, 361, 362, 363, 364, 369, 373, 377, 383, 386, 391, 398]
REST = {"rusty": "dotSmile", "wren": "smug", "dad": "dotSmile", "dadplugs": "asleep", "mum": "neutralTalk", "mayor": "proud", "baker": "happyArcs",
        "bandsman": "determined", "rooster": "blank"}
k = Kit(HERE, SCENES, CUES, REST, near_push=0.12, end_hold=9)   # render 3 review: end right on the earplugs joke (was 20)
S, A, cam, close_on, ots, D, L, fr = k.S, k.A, k.cam, k.close_on, k.ots, k.D, k.L, k.fr

# ================================================================ places and helpers
def SUN(h, horizon=None, line=None, **kw):
    """the meter: h = number or [(f, v)]; line = the pink band (number or [(f, v)])"""
    # board 2: a "hidden" sun (h 0) showed in the gap under the far hills; hidden now means well below (-1)
    hid = lambda x: -1.0 if x <= 0.02 else x
    kk = lambda v: hid(v) if isinstance(v, (int, float)) else [{"f": f, "v": hid(x)} for f, x in v]
    out = {"type": "sun", "h": kk(h)}
    if horizon is not None: out["horizon"] = horizon
    if line is not None: out["line"] = kk(line)
    out.update(kw); return out
ROOFH, LANEH = 11, 20                            # the hill line seen from the roof and from the lane (sun.ts)

def FK(x, z, facing, i=110, c="#ffe6c8", y=0, side=2.5):
    """a face key from the side the actor faces (story_kit's FACEKEY assumes a face toward +z)"""
    a = math.radians(facing); fx, fz = math.sin(a), math.cos(a)
    return {"kind": "spot", "pos": [x + fx * 8 + fz * side, 8.0 + y, z + fz * 8 - fx * side], "target": [x, 4.6 + y, z], "color": c, "intensity": i, "angle": 16, "penumbra": 0.7}
WARMF = lambda x, z, y=0: {"kind": "point", "pos": [x + 1.0, 3.6 + y, z - 1.2], "color": "#ffb860", "intensity": 7, "distance": 7}   # a lantern beside the face
LANT = dict(prop="lantern", lantern={"flame": "gold", "light": 2.5})

# Choir Hill: three riser rows (z 1.8 / 3.4 / 5.0, lift 0.6 / 1.2 / 1.8), the choir faces -z (yaw 180), the sun at -z
CH = [("choir4", -5.6, 1.8, 0.6), ("wren", 0.0, 1.8, 0.6), ("choir2", 5.6, 1.8, 0.6), ("choir1", -2.8, 3.4, 1.2), ("choir5", 2.8, 3.4, 1.2),
      ("choir3", -5.6, 5.0, 1.8), ("choir6", 0.0, 5.0, 1.8), ("choir7", 5.6, 5.0, 1.8)]
POS = {c: (x, z, l) for c, x, z, l in CH}
SINGF = ["eyesClosedTalk", "happyArcs", "proud", "eyesClosedTalk", "dotSmile", "hopeful", "eyesClosedTalk", "proud"]
def CHOIR(sing=True, faces=None, style="normal", skip=(), only=None, yaw=180, extra=None):
    """the choir on the risers; faces: one face for all, a list per member, or None (singing faces)"""
    out = []
    for i, (c, x, z, l) in enumerate(CH):
        if c in skip or (only and c not in only): continue
        f = faces[i % len(faces)] if isinstance(faces, list) else (faces or SINGF[i])
        kw = dict(face=f, lift=l, **(dict(clips=[("singArms", -1 - (i * 5) % 17)], talk=True, talkStyle=style) if sing else {}))
        kw.update((extra or {}).get(c, {}))
        if not kw.get("talk"): kw.pop("talk", None); kw.pop("talkStyle", None)
        out.append(A(c, x, z, yaw, **kw))
    return out
def CLOSE_CH(c, **kw):
    """a choir close-up: farther back than a plain close-up (sleeves and ruffs filled the frame) and aimed higher"""
    x, z, l = POS[c]; return close_on(x, z, 180, y=l, **{"dist": 9.6, "ty": 5.1, "h": 5.4, **kw})

RU = (-1.2, -3.0); WR = (3.8, -3.0)   # 5 apart: both sing with arms out (spacing_check)                 # the climax: Rusty in front of the choir, Wren steps down beside her
DADH, MUMH, MAYH, BAKH, BANDH = (-7.8, -8.6), (-10.4, -7.6), (-1.6, -12.4), (12.6, -11.4), (11.4, -3.6)   # clear of the lamp post at (-10, -3)
RUC = (-4.2, -8.0)                                 # Rusty in the crowd on day three, before she climbs
def HILLTOWN(mood="worried", seed=11, cheer=0.0, back=True):
    """the whole town on the hill: two side bands facing the sun (and the singing stone), one band behind the risers"""
    m = {"mood": mood, "cheer": cheer} if cheer else {"mood": mood}
    out = [{"palette": "town", "count": 16, "area": [-23, -13, -14, 3], "facing": 150, "seed": seed, **m},
           {"palette": "town", "count": 16, "area": [14, -13, 23, 3], "facing": 210, "seed": seed + 1, **m}]
    if back: out.append({"palette": "town", "count": 22, "area": [-15, 8, 15, 15], "facing": 180, "seed": seed + 2, **m})
    return out
NAMED = lambda f="worried", g=None, sing=False: [A(ch, *p, YAW(p, (0, -9)), f if not g else g.get(ch, f), **({"clips": [("singArms", -1)], "talk": True, "talkStyle": "shout"} if sing else {}))
                                                 for ch, p in (("dad", DADH), ("mum", MUMH), ("mayor", MAYH), ("baker", BAKH))]
BACK = lambda **kw: cam([0, 4.5, -30], [5, 9.5, 24], **{"push": 0.1, "fov": 45, **kw})   # high enough to see over the choir   # from behind the choir, toward the ridge and the sun
RIDGE = lambda **kw: cam([0, 3, -110], [0, 4.0, -24],   # past the singing stone (it filled the first board)
                        **{"push": 0.06, "fov": 26, "hh": 0.25, **kw})   # telephoto on the ridge: the meter alone
FRONT = lambda **kw: cam([0, 5.2, 3.0], [5.0, 5.8, -12.5],   # beside the singing stone
                        **{"push": 0.1, "fov": 50, **kw})   # the choir's faces, the town below behind them

# rooftops: Rusty sings at the chimney; the hatch at (-3, 1.8)
RR = (2.6, 0.4)
ROOF_BACK = lambda **kw: cam([3.0, 4.2, -30], [1.2, 5.4, 9.5], **{"push": 0.04, "fov": 55, **kw})   # board 2: closer put her arm across the lens
ROOF_FACE = lambda **kw: cam([RR[0], 4.7, RR[1]], [RR[0] - 3.9, 4.9, RR[1] - 4.0], **{"push": 0.1, "fov": 46, **kw})   # 3/4 front, clear of the chimney
SIG = lambda at=0, g=0: {"type": "lantern_creak", "at": at, "gain": g}   # Rusty's signature: a rusty-gate creak on her voice reveals

# the lane: the bakery at x -10, doors at -26, -18, -2, 6, 20, 34 (uphill, fronts at z -4.2, doorsteps at z about -3.65)
DADL = (6.0, -2.6)
FEATHERS = lambda pos, at: {"type": "burst", "pos": pos, "at": at, "count": 14, "speed": 0.28, "spread": 0.9, "size": 0.26, "color": "#c8501e", "color2": "#e8a030", "life": 28}
PUFF = lambda pos, at, d=(0, 0.2, -1): {"type": "burst", "pos": pos, "at": at, "count": 10, "speed": 0.25, "dir": list(d), "spread": 0.5, "gravity": 0, "drag": 0.1, "size": 0.3, "color": "#f4f2ee", "shape": "puff", "life": 26}
OBJ = lambda *items: {"type": "objects", "items": list(items)}

# ================================================================ 1. the hook (0-7.4 s): singing, the sun comes up, my voice, the dark week
# "In this town,": frame 0 is the choir mid-song on the hill, faces lit pink, a snap from frame 0
S("town", 0, "hillp", CHOIR(), cam([0, 5.4, 2.5], [2.4, 6.2, -13.5], push=0.12, fov=50), vfx=[SUN([(0, 0.35), (25, 0.6)])], lights=[FK(0, 1.8, 180, y=0.6)])
# "kids sing the sun up every morning.": from behind the choir, the sun climbs over the ridge (the meter, shown at once)
d = D(3)
S("sunup", 3, "hillp", CHOIR(), BACK(), vfx=[SUN([(0, 0.15), (d, 0.85)])])
# "I sing like a": the hero on her roof, belting at the chimney (the odd thing by 3 s, its sound)
S("rusty", 10, "roofp", [A("rusty", *RR, 215, "excited", [(13, "eyesClosedTalk")], clips=[("singArms", -1)], talk=True, talkStyle="shout")], ROOF_FACE(), vfx=[SUN(0.05, ROOFH, line=0.8)],
  lights=[FK(*RR, 215, c="#ffd0d8")], sfx=[SIG()])
# "rusty gate.": a rooster on the parapet flaps off in a burst of feathers
S("gate", 14, "roofp", [A("rooster", 5.4, -3.8, 230, "shocked", clips=[("crow", -1)]), A("rusty", *RR, 200, "eyesClosedTalk", clips=[("singArms", -1)], talk=True, talkStyle="shout")],
  cam([5.4, 2.0, -3.8], [5.6, 3.2, 2.2], push=0.12, fov=50), vfx=[SUN(0.05, ROOFH, line=0.8), FEATHERS([5.4, 2.0, -3.8], 3)], pop=14)
# "And one week,": flash forward: the whole town on the dark hill with lanterns, waiting
S("oneweek", 16, "hillnc", CHOIR(False, "worried") + NAMED(), cam([0, 2, 0], [4, 14, -26], push=0.1, fov=52), crowds=HILLTOWN("worried"), vfx=[SUN(0.0, line=0.15)])
# "because of me,": her guilty face in the crowd, lantern light
S("becauseme", 19, "hillnc", [A("rusty", *RUC, 175, "awkward", [(21, "heartbroken")], **LANT)], close_on(*RUC, 175, push=0.1), lights=[FK(*RUC, 175, i=70, c="#b8c8ff"), WARMF(*RUC)],
  crowds=HILLTOWN("worried")[:1])
# "the sun didn't come up at all.": from behind the town: a black ridge, only the pink line
d = D(22)
S("didnt", 22, "hillnc", CHOIR(False, "worried") + NAMED(), BACK(fov=48), vfx=[SUN([(0, 0.12), (d, 0.0)], line=[(0, 0.3), (d, 0.12)])], crowds=HILLTOWN("worried"))

# ================================================================ 2. the rules (7.4-23.9 s)
# "You see, our sun is lazy.": the ridge alone: the sun peeks, then slumps back (lazy)
d = D(29)
S("lazy", 29, "hillp", [], RIDGE(), vfx=[SUN([(0, 0.05), (round(d * 0.45), 0.3), (d, 0.12)])])
# "At six, the choir sings on the hill,": the choir's faces, the risers, singing
S("atsix", 35, "hilln", CHOIR(), FRONT(), vfx=[SUN(0.05, line=0.4)], lights=[FK(0, 3.0, 180, i=90, y=1.0)])
# "and up it comes.": from behind them, the sun rises
d = D(43)
S("upcomes", 43, "hillp", CHOIR(), BACK(push=0.14), vfx=[SUN([(0, 0.1), (d, 1.0)])])
# "Bakers bake by candle until then.": the bakery window, the baker with a loaf, candles
BAKL = (-9.6, -2.4)   # zaiyh (render 1): at (-7.6, -2.6) his head was inside the hanging BAKERY sign (x -7.7, z -4.1..-1.7, y 4.4..5.6)
ROOL = (-2.6, -1.8)   # zaiyh (render 1): at z -2.9 facing the wall (yaw 160) his beak went into the door at x -2
S("bakers", 47, "lanen", [A("baker", *BAKL, 30, "happyArcs", [(50, "proud")], item={"kind": "loaf"})], cam([-8.6, 3.0, -3.6], [-4.0, 3.4, 3.3], push=0.15, fov=58),
  vfx=[OBJ({"kind": "candle", "pos": [-9.2, 0, -3.4]}, {"kind": "candle", "pos": [-6.4, 0, -3.5]})], lights=[FK(*BAKL, 30, i=80, c="#ffc890")])
# "Roosters wait for the first note.": a rooster on a doorstep, head cocked toward the hill
S("roosters", 53, "lanen", [A("rooster", *ROOL, 50, "suspicious", [(57, "confused")], clips=[("turnHeadLeft", 56)])], cam([ROOL[0], 1.8, ROOL[1]], [0.6, 2.6, 2.6], push=0.12, fov=50),
  lights=[FK(*ROOL, 50, i=50, y=-3)])
# "Nobody here owns an alarm clock.": an alarm clock out with the milk bottles on the step, low and close
# zaiyh (render 1): at x 5.0 a doorstep milk bottle (door 6, bottles at 5.4 / 5.95) stood inside the clock; 3.8 is clear
S("noclock", 59, "lanen", [], cam([3.8, 0.6, -3.3], [5.2, 1.3, -0.4], push=0.2, fov=40), vfx=[OBJ({"kind": "alarmClock", "pos": [3.8, 0.35, -3.4], "yaw": 20})],
  lights=[FK(3.8, -3.4, 20, i=50, y=-3.8)], pop=63)
# "And there's only one rule.": the mayor at the singing stone, finger up, the pink sky behind
S("onerule", 65, "hillp", [A("mayor", 1.4, -4.4, -10, "stern", [(68, "sternTalk")], clips=[("pointUp", 68)])], close_on(1.4, -4.4, -10, push=0.12, side=1.0), vfx=[SUN(0.2)],
  lights=[FK(1.4, -4.4, -10, c="#ffd0c8")])
# "Never stop singing": Wren close, singing hard
S("neverstop", 70, "hillp", CHOIR(only={"wren", "choir1", "choir5"}, faces=["determined"]), CLOSE_CH("wren", push=0.12), vfx=[SUN(0.4)], lights=[FK(0, 1.8, 180, y=0.6)])
# "until the sun clears the hill.": behind them, it clears
d = D(73)
S("clears", 73, "hillp", CHOIR(), BACK(push=0.12), vfx=[SUN([(0, 0.6), (d, 1.08)])])
# "Stop early,": one choir kid stops; the mouth shuts, shocked
S("stopearly", 79, "hillp", CHOIR(only={"choir1", "choir4", "wren"}, faces=["shocked"], extra={"choir1": {"face": "eyesClosedTalk", "faces": [(80, "shocked")], "talk": [79, 79], "clips": [("singArms", -1)]}}),
  CLOSE_CH("choir1", push=0.1, side=-1.2), vfx=[SUN(0.8)], lights=[FK(-2.25, 3.4, 180, y=1.2)])
# "and it sinks right back down.": the sun slides back, the choir's faces fall
d = D(81)
S("sinks", 81, "hillp", CHOIR(False, ["worried", "shocked", "panicked", "nervous"]), BACK(fov=48), vfx=[SUN([(0, 0.85), (d, 0.08)])])

# ================================================================ 3. the weird part, the hero (23.9-36.9 s)
# "But here's the weird part.": the hero, leaning in, whip
S("weird", 87, "roofn", [A("rusty", *RR, 215, "mischief", [(90, "suspicious")])], ROOF_FACE(whip=3), vfx=[SUN(0.0, ROOFH, line=0.6)], lights=[FK(*RR, 215, i=90, c="#c8d0ff")])
# "Every morning, before the choir even starts,": the hill at night, the risers empty, the lamps lit
S("beforechoir", 92, "hilln", [], cam([0, 2.5, 2.5], [-9, 6, -16], push=0.1, fov=52), vfx=[SUN(0.0, line=0.25)])
# "the sky over our": our roof, nobody there, the hatch open, the sky pink behind the chimney
S("skyover", 99, "roofp", [A("rooster", 5.4, -4.6, 160, "confused")], cam([1.5, 3.0, -6], [-4.5, 9.5, 8.5], push=0.08, fov=56), vfx=[SUN(0.08, ROOFH, line=0.9)])
# "is already pink.": the chimney pots against the pink line
S("pink", 104, "roofp", [], cam([2.6, 9.5, -30], [-1.4, 2.4, 4.8], push=0.12, fov=54), vfx=[SUN(0.1, ROOFH, line=1.0)], pop=106)
# "I'm not allowed in the choir.": at the edge of the hill by the oak, watching the choir sing
NA = (-12.5, 5.5)   # zaiyh (render 1): the camera at facing +40 had the oak canopy filling the top of the frame; -40 looks away from it
S("notallowed", 107, "hilln", [A("rusty", *NA, YAW(NA, (0, 3)), "heartbroken", [(110, "pout")])] + CHOIR(faces=["neutralTalk"]), close_on(*NA, YAW(NA, (0, 3)) - 40, push=0.1, side=1.0, ty=4.3),
  vfx=[SUN(0.05, line=0.4)], lights=[FK(*NA, YAW(NA, (0, 3)) - 40, i=90, c="#c8d0ff")])
# "My voice is too loud": flashback, she sings in the front row; the choir cringes
# zaiyh (render 2): at z 0.2 her arms went through Wren on the riser (z 1.8)
S("tooloud", 113, "hillp", [A("rusty", 0, -1.4, 180, "excited", [(116, "eyesClosedTalk")], clips=[("singArms", -1)], talk=True, talkStyle="shout")]
  + CHOIR(False, ["squeeze", "disgust", "dizzy", "squeeze"], skip={"wren"}) + [A("wren", 0, 1.8, 180, "squeeze", lift=0.6, clips=[("cower", 3)])],
  cam([0, 3.9, 0.2], [1.4, 5.0, -13], push=0.1, fov=50), vfx=[SUN(0.2)], lights=[FK(0, -1.4, 180)], sfx=[SIG(0, -6)], pop=117)
# "and too wrong.": Wren close, disgusted
S("toowrong", 118, "hillp", [A("wren", 0, 1.8, 180, "disgust", [(120, "angryFrown")], lift=0.6)] + CHOIR(False, ["squeeze"], only={"choir1", "choir5"}),
  CLOSE_CH("wren", side=-1.2), vfx=[SUN(0.2)], lights=[FK(0, 1.8, 180, y=0.6)])
# "So every morning at five,": the hatch, she climbs out into the dark
lc = L(121, 122)
S("atfive", 121, "roofn", [A("rusty", -3, 2.1, 200, "determined", [(125, "mischief")], clips=[("climbUp", 122)], lift=[(0, -3.0), (lc + 4, -3.0), (lc + 16, 0.3)])],
  cam([-3, 2.8, 1.8], [-0.8, 4.6, -5.2], push=0.1, fov=50), vfx=[SUN(0.0, ROOFH, line=0.5)], lights=[FK(-3, 2.1, 200, i=80, c="#c8d0ff")], touch=["rusty", "set"],
  cine={})   # no depth of field: focused on Rusty while she is still below the deck, the blur tiled the whole frame (stage 6 still)
# "I climb onto our roof": high over the roof, she walks to the chimney
d = D(126)
S("climbroof", 126, "roofn", [A("rusty", 0, 0, None, "determined", clips=[("walk", -1)], path=[(0, -2.4, 3.2), (d, 1.8, 1.0)])], cam([0, 1.5, 0.5], [-5, 7, 8.5], push=0.08, fov=54),
  vfx=[SUN(0.0, ROOFH, line=0.5)], lights=[FK(0, 2, 30, i=120, c="#c8d0ff")])
# "and sing to the chimney.": from behind her, belting at the chimney, Choir Hill far off, the line glows
d = D(131)
S("chimney", 131, "roofp", [A("rusty", *RR, 180, "eyesClosedTalk", clips=[("singArms", -1)], talk=True, talkStyle="shout")], ROOF_BACK(), vfx=[SUN([(0, 0.0), (d, 0.06)], ROOFH, line=[(0, 0.4), (d, 0.85)])],
  sfx=[SIG(4, -4)])

# ================================================================ 4. Wren, the nickname, Dad (36.9-44.4 s)
S("wren", 136, "hillp", CHOIR(only={"wren", "choir1", "choir5", "choir6"}, faces=["eyesClosedTalk", "proud"]), CLOSE_CH("wren", side=1.4, push=0.12), vfx=[SUN(0.6)], lights=[FK(0, 1.8, 180, y=0.6)])
# "Wren calls me Rusty.": in the lane, Wren pointing and laughing (dialogue: close on the speaker)
WL = (-3.0, -0.8)
S("callsme", 144, "lanep", [A("wren", *WL, 70, "smug", [(147, "laugh")], clips=[("pointSide", 146)], talk=True)], close_on(*WL, 70, push=0.12, side=-1.0), lights=[FK(*WL, 70, c="#ffd0d8")], pop=147)
# "Now everyone calls me": the lane, everyone laughing at her
S("everyone", 148, "lanep", [A("choir1", -7.6, 0.2, 100, "laugh"), A("choir4", -2.8, 1.8, 110, "bigHappy"), A("baker", 1.0, 2.8, 80, "laugh")], cam([-2, 4.2, 1.2], [10, 5.0, -1.5], push=0.15, fov=54),
  crowds=[{"palette": "town", "count": 14, "area": [-14, 0.5, 5, 3.6], "facing": 95, "mood": "cheer", "seed": 21, "cheer": 0.2}], lights=[FK(-1, 1, 180, i=70)])
# "Rusty.": her face, embarrassed
RL = (1.0, -1.6)
S("rustyname", 152, "lanep", [A("rusty", *RL, -70, "embarrassed", [(152, "pout")])], close_on(*RL, -70, push=0.12, ty=4.4), lights=[FK(*RL, -70, c="#ffd0d8")])
# "Dad always says one thing.": Dad at his door in pyjamas, a milk bottle, yawning
S("dadsays", 153, "lanep", [A("dad", *DADL, 25, "yawn", [(156, "dotSmile")], item={"kind": "milkBottle"})], cam([DADL[0], 4.0, DADL[1]], [DADL[0] + 2.6, 4.6, 3.4], push=0.15, fov=50),
  lights=[FK(*DADL, 25, c="#ffd0d8")])
# "The sun's a heavy sleeper.": his close-up, said with a wink
S("heavy", 158, "lanep", [A("dad", *DADL, 25, "neutralTalk", [(161, "wink")], item={"kind": "milkBottle"}, talk=True)], close_on(*DADL, 25, push=0.12, dist=6.2), lights=[FK(*DADL, 25, c="#ffd0d8")])

# ================================================================ 5. the complaint, the new rule, the lock (44.4-50.3 s)
S("complained", 163, "lanep", [], cam([-2, 3.0, 2.0], [12, 10.5, -3.8], push=0.12, fov=54),
  # zaiyh (render 2): crowd z up to 3.6 put the back row inside the downhill house fronts (z 4.2)
  crowds=[{"palette": "town", "count": 16, "area": [-12, -0.6, 5, 2.4], "facing": 190, "mood": "angry", "seed": 31}], lights=[FK(0, 2, 180, i=60)])
MYL = (-1.5, -0.4)   # he faces along the street (-x): a camera in front of him stays inside the lane
S("mayorrule", 167, "lanep", [A("mayor", *MYL, -90, "stern", [(171, "smug")], clips=[("pointUp", 170)])], close_on(*MYL, -90, push=0.12, dist=9.0, side=1.6),
  crowds=[{"palette": "town", "count": 8, "area": [6, -2, 14, 2], "facing": -90, "mood": "angry", "seed": 33}], lights=[FK(*MYL, -90, c="#ffd0d8")])
S("nosinging", 173, "lanep", [A("mayor", *MYL, -90, "angryTalk", [(176, "stern")], talk=True)], close_on(*MYL, -90, push=0.12, side=-1.0), lights=[FK(*MYL, -90, c="#ffd0d8")])
# "Mum locked the roof hatch.": the padlock snaps shut, Mum stern
S("locked", 177, "roofl", [A("mum", -3.0, 3.6, 180, "stern", [(180, "smug")], item={"kind": "padlock"})], cam([-3.0, 4.2, 3.4], [-5.6, 5.0, -3.6], push=0.12, fov=50),
  vfx=[SUN(0.0, ROOFH, line=0.5)], lights=[FK(-3.0, 3.6, 180, i=90, c="#c8d0ff")], pop=178)

# ================================================================ 6. the failed days (50.3-64.9 s)
S("sixoclock", 182, "hilln", CHOIR(False, ["hopeful", "proud", "dotSmile"]) + [A("mayor", -6.0, -2.0, 30, "proud")], cam([0, 2.5, 1.5], [10, 7, -18], push=0.08, fov=54),
  vfx=[SUN(0.0, line=0.35)], sfx=[{"type": "transition", "at": 0, "gain": -4}, {"type": "clock_tick", "at": 0, "gain": -6}])
S("sang", 184, "hilln", CHOIR(), FRONT(fov=48), vfx=[SUN(0.0, line=0.35)], lights=[FK(0, 3.0, 180, i=90, y=1.0)])
S("didntmove", 187, "hilln", CHOIR(False, ["confused", "worried", "thinking"]), BACK(), vfx=[SUN(0.0, line=0.35)])
# "Day two, they sang louder.": straining faces, louder
S("daytwo", 191, "hilln", CHOIR(faces=["squeeze", "eyesClosedTalk", "squeeze", "grittedAngry"], style="shout", only={"choir1", "choir5", "wren", "choir4", "choir2"}),
  CLOSE_CH("choir5", dist=10, side=0.4, push=0.1), vfx=[SUN(0.0, line=0.4)], lights=[FK(2.25, 3.4, 180, i=90, y=1.2)])
S("nothing", 196, "hilln", [], RIDGE(hh=0.15), vfx=[SUN(0.0, line=0.4)])
S("pinkline", 197, "hilln", CHOIR(False, ["worried"]), cam([0, 3, -40], [-3, 10, 26], push=0.06, fov=46), vfx=[SUN(0.0, line=0.55)])
# "Wren sang her high part, alone,": she steps forward, eyes closed, the others watch hoping
S("wrenalone", 204, "hilln", [A("wren", 0, -0.6, 180, "eyesClosedTalk", [(208, "hopeful")], clips=[("singArms", -1)], talk=True)] + CHOIR(False, ["hopeful"], skip={"wren"}),
  close_on(0, -0.6, 180, push=0.1, side=1.2), vfx=[SUN(0.0, line=0.5)], lights=[FK(0, -0.6, 180, i=110, c="#c8d0ff")])
# "beautifully.": low angle, the stars over her
S("beautifully", 209, "hilln", [A("wren", 0, -0.6, 180, "eyesClosedTalk", [(210, "touched")], clips=[("singArms", -1)], talk=True)],
  cam([0, 5.4, -0.6], [-1.2, 1.4, -6.2], push=0.08, fov=52), lights=[FK(0, -0.6, 180, i=110, c="#c8d0ff")], vfx=[SUN(0.0, line=0.5)])
d = D(211)
S("thinner", 211, "hilln", [], RIDGE(), vfx=[SUN(0.0, line=[(0, 0.55), (d, 0.15)])])
# "The mayor called in the brass band.": the band on the hill, trumpet and tuba, the mayor pointing them on
S("brass", 216, "hilln", [A("bandsman", 2.2, -3.2, 180, "determined", item={"kind": "bandTrumpet"}, clips=[("playTrumpet", -1)]), A("mayor", -3.6, -2.4, 150, "hopeful", [(221, "proud")], clips=[("pointSide", 220)])],
  cam([0, 3.6, -3], [9.5, 5.0, -10.5], push=0.1, fov=52), vfx=[SUN(0.0, line=0.2), OBJ({"kind": "tuba", "pos": [4.6, 0, -2.6], "yaw": 160})], lights=[FK(0, -3, 180, i=90, c="#c8d0ff")])
# "Trumpets aren't singing.": blasting, cheeks puffed; a puff from the bell
S("trumpets", 223, "hilln", [A("bandsman", 2.2, -3.2, 180, "squeeze", [(225, "dizzy")], item={"kind": "bandTrumpet"}, clips=[("playTrumpet", -1)])], close_on(2.2, -3.2, 180, push=0.1, side=1.6, dist=8.4),
  vfx=[SUN(0.0, line=0.2), PUFF([2.4, 4.6, -5.0], 4)], lights=[FK(2.2, -3.2, 180, c="#c8d0ff")])
S("stayedblack", 226, "hilln", [A("bandsman", 2.2, -3.2, 180, "gloomy", item={"kind": "bandTrumpet"})], cam([0, 3.5, -40], [7.0, 11.0, 9.0], push=0.08, fov=48), vfx=[SUN(0.0, line=0.08)])

# ================================================================ 7. day three, the dark hill, the realisation (64.9-81.3 s)
S("daythree", 230, "lanef", [A("baker", *BAKL, 60, "hopeful", item={"kind": "loaf"})], cam([0, 3, -3], [-14, 6.5, 3.6], push=0.1, fov=56), sfx=[{"type": "transition", "at": 0, "gain": -4}])
S("milk", 232, "lanef", [], cam([-1.5, 0.8, -3.3], [0.4, 2.2, 0.6], push=0.15, fov=44), vfx=[OBJ({"kind": "milkBottleFrozen", "pos": [-1.5, 0.35, -3.3], "yaw": 15})], lights=[FK(-1.5, -3.3, 20, i=50, y=-3.8)], pop=234)
S("gaveup", 238, "lanef", [A("rooster", *ROOL, 50, "gloomy", clips=[("slump", 239)])], cam([ROOL[0], 1.8, ROOL[1]], [0.6, 2.6, 2.6], push=0.08, fov=50), lights=[FK(*ROOL, 50, i=50, y=-3)])
# "The whole town stood on the hill": high and wide, lanterns, faces toward the black ridge
S("wholetown", 242, "hillnc", CHOIR(False, "worried") + NAMED(), cam([0, 1.5, 2], [7, 13, -24], push=0.08, fov=56), crowds=HILLTOWN("worried"), vfx=[SUN(0.0, line=0.12)])
# "in the dark, waiting.": Mum and Dad with a lantern, tired and worried
S("waiting", 249, "hillnc", [A("dad", *DADH, 115, "worried", [(251, "gloomy")], **LANT), A("mum", *MUMH, 115, "nervous", [(252, "worried")])],
  cam([-9.1, 4.6, -8.1], [-1.6, 5.2, -11.4], push=0.1, fov=48), lights=[FK(-9.1, -8.1, 150, i=60, c="#b8c8ff"), WARMF(*DADH)], crowds=HILLTOWN("worried")[:1])
# "That's when I understood.": her face changes, snap
S("understood", 253, "hillnc", [A("rusty", *RUC, 175, "thinking", [(256, "hopeful")], **LANT)], close_on(*RUC, 175, push=0.1, side=-1.2), lights=[FK(*RUC, 175, i=70, c="#b8c8ff"), WARMF(*RUC)],
  crowds=HILLTOWN("worried")[:1])
# "Pretty songs don't wake the sun.": Wren singing softly, nothing
S("pretty", 257, "hilln", CHOIR(only={"wren", "choir1", "choir5"}, faces=["eyesClosedTalk", "hopeful"]), CLOSE_CH("wren", side=-1.4, push=0.1), vfx=[SUN(0.0, line=0.3)], lights=[FK(0, 1.8, 180, i=90, y=0.6, c="#c8d0ff")])
# "Loud ones do.": the roof at five, her face belting, the pink glow on it (the reveal of the weird part)
S("loudones", 263, "roofp", [A("rusty", *RR, 215, "eyesClosedTalk", [(264, "excited")], clips=[("singArms", -1)], talk=True, talkStyle="shout")], ROOF_FACE(push=0.12), vfx=[SUN(0.15, ROOFH, line=1.0)],
  lights=[FK(*RR, 215, c="#ffc0c8")], sfx=[SIG(0, -8)], pop=264)
# "For years, the choir": wide from behind her: at five the sun already halfway over Choir Hill
d = D(266)
S("foryears", 266, "roofp", [A("rusty", *RR, 180, "eyesClosedTalk", clips=[("singArms", -1)], talk=True, talkStyle="shout")], ROOF_BACK(push=0.06, fov=50),
  vfx=[SUN([(0, 0.15), (d, 0.4)], ROOFH, line=1.0)])
# "singing it the rest of the way up.": the callback framing of "and up it comes": the choir at six, the sun from halfway
d = D(273)
S("restofway", 273, "hillp", CHOIR(), BACK(push=0.14), vfx=[SUN([(0, 0.45), (d, 1.0)])])
S("dadright", 281, "hillnc", [A("dad", *DADH, 115, "yawn", [(283, "dotSmile")], **LANT)], close_on(*DADH, 115, push=0.1), lights=[FK(*DADH, 115, i=70, c="#b8c8ff"), WARMF(*DADH)],
  crowds=HILLTOWN("worried")[:1])
S("heavysleeper", 284, "hillnc", [A("rusty", *RUC, 175, "surprised", [(287, "determined")], **LANT)], close_on(*RUC, 175, push=0.1, side=1.2), lights=[FK(*RUC, 175, i=70, c="#b8c8ff"), WARMF(*RUC)],
  crowds=HILLTOWN("worried")[:1])

# ================================================================ 8. the climax (81.3-107.9 s)
# "I climbed the hill.": she walks out of the crowd to the front of the choir
d = D(289)
S("climbed", 289, "hillnc", [A("rusty", 0, 0, None, "determined", clips=[("walk", -1)], path=[(0, *RUC), (d, RU[0], RU[1])])] + CHOIR(False, "suspicious") + NAMED("surprised"),
  cam([-2.6, 4.2, -5.5], [7.5, 5.0, -8.5], to=[7.0, 5.0, -6.5], fov=50, hh=0.4), crowds=HILLTOWN("stunned"), lights=[FK(-2.4, -4, 180, i=90, c="#b8c8ff")])
# "Everyone who called me": everyone watching her, from in front of her
S("everyonew", 293, "hillnc", [A("rusty", *RU, 180, "determined", [(295, "nervous")])] + CHOIR(False, ["suspicious", "blank", "deadpan"]) + NAMED("blank"),
  cam([0, 4.2, -1.0], [-1.0, 4.8, -12.5], push=0.08, fov=52), crowds=HILLTOWN("stunned"), lights=[FK(*RU, 180, i=100, c="#b8c8ff")])
# "Rusty was watching.": Wren, arms crossed in spirit: suspicious
S("wrenwatch", 297, "hillnc", CHOIR(False, ["suspicious"], only={"wren", "choir1", "choir5"}), CLOSE_CH("wren", side=1.2, push=0.08), lights=[FK(0, 1.8, 180, i=90, y=0.6, c="#b8c8ff")])
# "I opened my mouth and sang.": her face, front, the first note (her sound)
S("opened", 300, "hillnc", [A("rusty", *RU, 180, "nervous", [(303, "determined"), (305, "eyesClosedTalk")], clips=[("singArms", 304)], talk=[301, 305], talkStyle="shout")], close_on(*RU, 180, push=0.08, side=-1.0),
  lights=[FK(*RU, 180, i=110, c="#c8d0ff")], vfx=[SUN(0.0, line=0.2)], sfx=[SIG(L(300, 305), -2)])
# "Badly.": the choir kids wince
S("badly", 306, "hillnc", CHOIR(False, ["squeeze", "disgust", "dizzy", "squeeze", "awkward"], only={"choir1", "choir5", "choir4", "wren"}), CLOSE_CH("choir4", dist=9.5, side=1.2, push=0.08),
  lights=[FK(-2.25, 3.4, 180, i=90, y=1.2, c="#c8d0ff")], pop=306)
# "Loudly.": low angle, her whole body in it
S("loudly", 307, "hillnc", [A("rusty", *RU, 180, "excited", clips=[("singArms", -1)], talk=True, talkStyle="shout")], cam([RU[0], 5.0, RU[1]], [RU[0] - 1.0, 1.4, RU[1] - 6.0], push=0.08, fov=54),
  lights=[FK(*RU, 180, i=110, c="#c8d0ff")], vfx=[SUN(0.0, line=0.3)])
# "The sun peeked over the hill.": from behind her, the first sliver (the crowd stunned)
d = D(308)
S("peeked", 308, "hillnc", [A("rusty", *RU, 180, "eyesClosedTalk", clips=[("singArms", -1)], talk=True, talkStyle="shout")] + NAMED("hopeful"), cam([0, 4, -30], [1.2, 5.6, 8.0], push=0.15, fov=46),   # render 3 review: a slow push-in (was 0.1; 0.25 ran up to the crowd)
  vfx=[SUN([(0, 0.0), (d, 0.35)], line=0.6)], crowds=HILLTOWN("stunned"))
# "Then my voice cracked,": her face, the crack
S("cracked", 314, "hillnc", [A("rusty", *RU, 180, "eyesClosedTalk", [(317, "embarrassed")], talk=[314, 316], talkStyle="shout")], close_on(*RU, 180, push=0.08, side=1.2),
  lights=[FK(*RU, 180, i=110, c="#ffc8c0")], vfx=[SUN(0.35, line=0.6)])
# "and it slid back down.": the sun sinks again, the town groans
d = D(318)
S("slid", 318, "hillnc", [A("rusty", *RU, 180, "panicked")] + NAMED("worried"), cam([0, 4, -30], [-1.2, 5.6, 8.0], push=0.12, fov=46),   # render 3 review: a slow push-in (was 0.06; 0.22 ran the camera into her hair: she is on its line)
  vfx=[SUN([(0, 0.35), (d, 0.04)], line=0.5)], crowds=HILLTOWN("worried"))
# "I kept going.": eyes shut, determined, louder
S("keptgoing", 323, "hillnc", [A("rusty", *RU, 180, "determined", [(324, "squeeze")], clips=[("singArms", -1)], talk=True, talkStyle="shout")], close_on(*RU, 180, push=0.12, side=-1.0),
  lights=[FK(*RU, 180, i=110, c="#ffc8c0")], vfx=[SUN(0.05, line=0.6)])
# "Wren looked at the sun.": Wren on the riser, eyes up
S("wrensun", 326, "hillnc", CHOIR(False, ["thinking"], only={"wren", "choir1", "choir5"}, extra={"wren": {"look": [0, 0.35]}}), CLOSE_CH("wren", side=-1.2, push=0.08),
  lights=[FK(0, 1.8, 180, i=90, y=0.6, c="#ffc8c0")], vfx=[SUN(0.08, line=0.7)])
# "Then she looked at me.": her head turns to Rusty
S("wrenme", 331, "hillnc", CHOIR(False, ["thinking"], only={"wren"}, extra={"wren": {"faces": [(334, "touched")], "clips": [("turnHeadRight", 333)]}}),
  CLOSE_CH("wren", side=1.2, push=0.08), lights=[FK(0, 1.8, 180, i=90, y=0.6, c="#ffc8c0")])
# "She stepped up beside me and sang.": a front two-shot, she walks to Rusty's side
d = D(336)
S("stepped", 336, "hillnc", [A("wren", 0, 0, None, "determined", [(342, "eyesClosedTalk")], clips=[("walk", -1)], path=[(0, 4.2, -0.4), (round(d * 0.7), *WR), (d, *WR)]),
                             A("rusty", *RU, 180, "eyesClosedTalk", [(339, "touched")], clips=[("singArms", -1)], talk=True, talkStyle="shout")],
  cam([1.3, 3.2, -3.0], [1.5, 4.6, -19.0], push=0.08, fov=46), lights=[FK(1.2, -3, 180, i=110, c="#ffc8c0")], vfx=[SUN(0.1, line=0.8)])
# "Not pretty.": Wren's close-up, shouting the song
S("notpretty", 343, "hillnc", [A("wren", *WR, 180, "squeeze", [(344, "scream")], clips=[("singArms", -1)], talk=True, talkStyle="shout")], close_on(*WR, 180, push=0.1, side=1.2),
  lights=[FK(*WR, 180, i=110, c="#ffc8c0")], vfx=[SUN(0.15, line=0.9)])
# "Loud.": the two of them from low, singing side by side
S("loud", 345, "hillnc", [A("rusty", *RU, 180, "scream", [(345, "triumphant")], clips=[("singArms", -1)], talk=True, talkStyle="shout"),
                          A("wren", *WR, 180, "scream", clips=[("singArms", -9)], talk=True, talkStyle="shout")],
  cam([1.3, 4.8, -3.0], [0.6, 1.8, -16.5], push=0.08, fov=52), lights=[FK(1.2, -3, 180, i=170, c="#ffc8c0")], vfx=[SUN(0.2, line=1.0)])
# "Then the choir.": the whole choir belting
S("thechoir", 346, "hillpc", CHOIR(faces=["bigHappy", "eyesClosedTalk", "laugh", "scream"], style="shout") + [A("rusty", *RU, 180, "triumphant", clips=[("singArms", -1)], talk=True, talkStyle="shout"),
  ], FRONT(fov=52), vfx=[SUN(0.25)], lights=[FK(0, 3.0, 180, i=80, y=1.0)])
# "Then the bakers.": the baker in the crowd, loaf up, singing
S("bakers2", 349, "hillpc", [A("baker", *BAKH, 210, "eyesClosedTalk", [(350, "scream")], item={"kind": "loaf"}, clips=[("singArms", -1)], talk=True, talkStyle="shout")],
  close_on(*BAKH, 210, push=0.1), crowds=HILLTOWN("sing", seed=41)[1:2], lights=[FK(*BAKH, 210, c="#ffd0c8")], vfx=[SUN(0.3)])
# "Then the whole town,": from behind the town, everyone singing at the ridge, the sun lifting
d = D(352)
S("wholetown2", 352, "hillpc", CHOIR(style="shout") + [A("rusty", *RU, 180, "scream", clips=[("singArms", -1)]), A("wren", *WR, 180, "scream", clips=[("singArms", -9)])] + NAMED("eyesClosedTalk", sing=True),
  cam([0, 3, -30], [3, 9, 24], push=0.1, fov=50), crowds=HILLTOWN("sing", seed=41, cheer=0.5), vfx=[SUN([(0, 0.3), (d, 0.45)])])
# "every terrible voice at once.": the crowd's faces, Mum and Dad singing
S("everyvoice", 356, "hillpc", [A("mum", *MUMH, 115, "excited", clips=[("singArms", -1)], talk=True, talkStyle="shout"), A("dad", *DADH, 115, "triumphant", clips=[("singArms", -7)], talk=True, talkStyle="shout")],
  cam([-9.1, 4.6, -8.1], [-1.6, 5.2, -11.4], push=0.1, fov=52), crowds=HILLTOWN("sing", seed=41, cheer=0.5)[:1], lights=[FK(-9.1, -8.1, 150, i=70, c="#ffd0c8")], vfx=[SUN(0.45)])
# "Up. Up. Up.": three cuts on the sun, each tighter, each higher
S("up1", 361, "hillpc", [], RIDGE(fov=34), vfx=[SUN([(0, 0.48), (D(361), 0.62)])])
S("up2", 362, "hillpc", [A("rusty", *RU, 180, "scream", clips=[("singArms", -1)]), A("wren", *WR, 180, "scream", clips=[("singArms", -9)])], cam([0, 4, -30], [1.3, 5.6, 8.0], push=0.1, fov=46),   # the "peeked" framing (it read on board 3)
  vfx=[SUN([(0, 0.62), (D(362), 0.8)])])
S("up3", 363, "hillpc", [], RIDGE(fov=22), vfx=[SUN([(0, 0.8), (D(363), 0.97)])])
# "The sun cleared the hill.": gold, wide from behind the whole town
S("cleared", 364, "hillgc", CHOIR(False, ["touched", "starstruck", "bigHappy"]) + [A("rusty", *RU, 180, "starstruck"), A("wren", *WR, 180, "starstruck")] + NAMED("starstruck"),
  cam([0, 4, -30], [-4, 11, 24], push=0.12, fov=50), crowds=HILLTOWN("cheer", seed=43), vfx=[SUN([(0, 1.0), (D(364), 1.12)])])
# "Nobody said a word.": the two faces in the gold light
S("noword", 369, "hillgc", [A("rusty", *RU, 180, "touched", [(372, "relieved")]), A("wren", *WR, 180, "starstruck", [(371, "touched")])], cam([1.3, 3.2, -3.0], [1.5, 4.6, -19.0], push=0.08, fov=46, hh=0.2),
  vfx=[SUN(1.15)])
# "Then a rooster crowed.": a rooster on the singing stone's step, crowing at the sun, against the light
S("rooster", 373, "hillg", [A("rooster", STONE[0], STONE[1], 180, "proud", clips=[("crow", 374)], lift=3.6)], cam([STONE[0], 4.6, STONE[1] - 3], [STONE[0] + 4.6, 3.4, STONE[1] + 8.5], push=0.1, fov=46),
  vfx=[SUN(1.2)], lights=[FK(STONE[0], STONE[1], 30, i=60, y=-0.6)], touch=["rooster", "set"])

# ================================================================ 9. the coda (107.9-end): the worst choir in the world, Dad's earplugs
S("nowfive", 377, "hillp", CHOIR(style="shout", faces=["scream", "eyesClosedTalk", "bigHappy"]) + [A("rusty", *RU, 180, "triumphant", [(380, "eyesClosedTalk")], clips=[("singArms", -1)], talk=True, talkStyle="shout")],
  FRONT(fov=52), vfx=[SUN(0.6)], lights=[FK(0, -1.0, 180, i=80, c="#ffd0c8")], cine={**DOF(0), **CODA})
S("itis", 383, "hillp", CHOIR(style="shout", faces=["laugh", "scream", "squeeze"], only={"choir1", "choir5", "choir4", "wren"}), CLOSE_CH("choir5", dist=9.5, side=-1.2, push=0.1, ty=4.6),
  vfx=[SUN(0.7)], lights=[FK(2.25, 3.4, 180, i=80, y=1.2, c="#ffd0c8")], cine={**DOF(0), **CODA})
S("worst", 386, "hillp", [A("rusty", *RU, 180, "triumphant", [(388, "laugh")], clips=[("singArms", -1)], talk=True, talkStyle="shout"), A("wren", *WR, 180, "laugh", clips=[("singArms", -9)], talk=True, talkStyle="shout")],
  cam([1.3, 3.2, -3.0], [1.0, 4.6, -19.0], push=0.1, fov=46), vfx=[SUN(0.75)], lights=[FK(1.2, -3, 180, i=90, c="#ffd0c8")], cine={**DOF(0), **CODA})
d = D(391)
S("neverlate", 391, "hillg", CHOIR(style="shout") + [A("rusty", *RU, 180, "eyesClosedTalk", clips=[("singArms", -1)]), A("wren", *WR, 180, "eyesClosedTalk", clips=[("singArms", -9)])], BACK(push=0.12),
  vfx=[SUN([(0, 1.0), (d, 1.3)])], cine={**CODA})
# "Dad sleeps with earplugs now.": Dad asleep on the hill bench, orange earplugs, the choir bellowing behind him
BENCH = (12.08, 6.88)
S("earplugs", 398, "hillg", [A("dadplugs", *BENCH, -34, "asleep", [(401, "smug")], clips=[("sit", -1)], lift=0)] + CHOIR(style="shout"),
  close_on(*BENCH, -34, push=0.1, dist=8.6, side=1.6, ty=3.6, h=4.2), vfx=[SUN(1.35)], lights=[FK(*BENCH, -34, c="#ffd0b0")], cine={**DOF(0), **CODA}, touch=["dadplugs", "set"])

# ================================================================ energy (trial: a still camera by default; snaps only on about 5 beats, shakes about 4)
k.snap("town", 0, amt=0.15, a=0.3, sound="pop")            # frame 0 already moving (lessons: hook)
k.snap("gate", 15, amt=0.2, a=0.35, sound=None)           # "rusty gate." shake 1
k.snap("understood", 256, amt=0.18, a=0, sound="pop")     # the realisation
k.snap("loudly", 307, amt=0.15, a=0.35, sound=None)       # shake 2
k.snap("cleared", 366, amt=0.12, a=0.4, sound=None)       # shake 3
k.punch("trumpets", 224, 0.3)                              # shake 4
for s_, w_ in (("up1", 361), ("up3", 363)): k.snap(s_, w_, amt=0.12, a=0, sound="pop")
k.add_sfx("up2", {"type": "pop_b", "word": 362})   # no snap: aimed at the horizon, a snap ran the camera into her hair (board 3)
# handheld only (no snap) on everything else: the trial's still camera
for sh in k.shots: sh["camera"]["handheld"] = {"ampDeg": max(0.3, sh["camera"].get("handheld", {}).get("ampDeg", 0))}

# ================================================================ sound and music (stage 6; music = "bed" level changes, as gnomes)
X = k.add_sfx
BED = lambda shot, level, fade, **at: X(shot, {"type": "bed", "level": level, "fade": fade, **(at or {"at": 0})})
WR = "warrior_risers/"   # zaiyh's Warrior risers: lead = the clip's peak (sfx/warrior_risers/peaks.json), so it peaks on the word
# 1. hook: a loud riser from frame 0, then the shock of "because of me" and "didn't come up"
X("town", {"type": WR + "riser_05", "at": 0, "gain": 10})
X("becauseme", {"type": WR + "riser_08", "word": 19, "lead": 1.74, "gain": 6})
X("didnt", {"type": WR + "riser_11", "word": 24, "lead": 0.83, "gain": 5})
# 2. the rules: a lazy yawn, candle-oven crackle, no alarm clock, the one rule, the sun sinking
X("lazy", {"type": "yawn", "word": 34, "gain": -10})
X("upcomes", {"type": "bell_pop", "word": 46, "gain": -6})
X("bakers", {"type": "fire", "at": 0, "dur": "shot", "gain": -16})
X("noclock", {"type": "clock_tick", "at": 0, "gain": -8})
X("neverstop", {"type": WR + "riser_10", "word": 70, "lead": 2.0, "gain": 5})
X("sinks", {"type": "slide_whistle", "word": 83, "gain": -8})
X("weird", {"type": WR + "riser_02", "word": 90, "lead": 0.73, "gain": 3})
# 3-4. the roof at five, the nickname, Dad's line (a quick snore: it returns on "Dad was right" and the earplugs)
X("climbroof", {"type": "whoosh_quick", "at": 0, "gain": -6})
X("everyone", {"type": "kids_laugh", "at": 0, "gain": -10})
X("heavy", {"type": "snore", "word": 160, "gain": -8})
# 5. the complaint, the rule, the padlock
X("complained", {"type": "night_market", "at": 0, "dur": "shot", "gain": -14})   # a murmuring street
X("nosinging", {"type": "click", "word": 174, "gain": -4})
X("locked", {"type": "click", "word": 178, "gain": 0}); X("locked", {"type": "metal_clatter", "word": 178, "lead": 0.63, "gain": -14})
# 6. the failed days: wind on the dark hill; the music drops out on "Nothing." and comes back soft under Wren
for s_ in ("sixoclock", "sang", "didntmove", "daytwo", "nothing", "pinkline", "thinner", "stayedblack", "wholetown", "waiting"):
    X(s_, {"type": "wind_soft", "at": 0, "dur": "shot", "gain": -12})
X("daytwo", {"type": "transition", "at": 0, "gain": -4})
# zaiyh (render 1): the hard cuts to silence on "Nothing." and "The sky stayed black." sounded horrible: soft dips instead
BED("didntmove", -4, 0.6); BED("nothing", -12, 0.8); BED("wrenalone", -8, 1.2); BED("brass", -2, 0.4)
for s_ in ("brass", "trumpets"): X(s_, {"type": "brass_band", "at": 0, "dur": "shot", "gain": -6})
BED("stayedblack", -12, 0.8, word=226)   # the band stops; the music sinks under the dark sky
# 7. day three: the roosters give up, the town waits in the dark; the realisation
BED("daythree", -8, 1.0)
X("gaveup", {"type": "slide_whistle", "word": 240, "gain": -10})
X("understood", {"type": WR + "riser_04", "word": 256, "lead": 2.09, "gain": 5})
X("heavysleeper", {"type": "snore", "word": 287, "gain": -10})
# 8. the climax: dread up the hill, the music cut while she sings alone; it comes back with the town
X("climbed", {"type": "riser_fear", "word": 300, "lead": 7.15, "gain": -8})   # ends on "I opened my mouth"
BED("opened", -99, 0.3)
X("peeked", {"type": "bell_pop", "word": 310, "gain": -4})
X("cracked", {"type": WR + "riser_11", "word": 316, "lead": 0.83, "gain": 6}); X("cracked", {"type": "lantern_creak", "word": 316, "gain": 0})
X("slid", {"type": "slide_whistle", "word": 320, "gain": -6})
X("keptgoing", {"type": "lantern_creak", "word": 325, "gain": -4})
X("notpretty", {"type": WR + "riser_14", "word": 345, "lead": 1.66, "gain": 6})   # peaks on "Loud."
BED("thechoir", -4, 1.0); BED("wholetown2", 0, 0.6)
for s_, g in (("thechoir", -14), ("bakers2", -11), ("wholetown2", -8), ("everyvoice", -6)): X(s_, {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": g})
X("up1", {"type": WR + "riser_03", "word": 365, "lead": 4.79, "gain": 4})   # builds over "Up. Up. Up." and peaks on "cleared"
# the hush: music and crowd out after the sun clears, a breath of wind, then the rooster; the music returns for the coda
BED("noword", -99, 0.2)
for s_ in ("noword", "rooster"): X(s_, {"type": "wind_soft", "at": 0, "dur": "shot", "gain": -12})
BED("nowfive", 0, 0.5)
X("nowfive", {"type": "transition", "at": 0, "gain": -4})
for s_ in ("itis", "worst"): X(s_, {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -12})
X("worst", {"type": "kids_laugh", "at": 0, "gain": -10})
X("earplugs", {"type": "snore", "word": 400, "gain": -4})
# downloaded for sunrise (CC0, zaiyh agreed 2026-12-08): the rooster's crow, frozen milk, a choir layer, the waiting town
X("rooster", {"type": "rooster_crow", "word": 374, "lead": 0.43, "gain": 0})   # the crow clip starts on "a rooster"
X("milk", {"type": "ice_crackle", "word": 234, "lead": 0.21, "gain": -6})      # "froze"
for s_, g in (("sunup", -16), ("atsix", -16), ("upcomes", -14), ("sang", -14), ("daytwo", -11)): X(s_, {"type": "kids_choir", "at": 0, "dur": "shot", "gain": g})
for s_ in ("wholetown", "waiting"): X(s_, {"type": "crowd_murmur", "at": 0, "dur": "shot", "gain": -14})

# zaiyh (storyboard approval, 2026-12-08): brighten the night shots (board 4: mean luma 68 vs the target's 101)
NIGHT_EXPOSURE = 1.5   # PREDAWN's own exposure is 1.15
for sh in k.shots:
    if sh["look"] == "PREDAWN": sh["cine"] = {**sh.get("cine", {}), "exposure": NIGHT_EXPOSURE}

# render 3 review: the Blender hair read as thin dark caps from the video's low angles (Wren's blonde came out brown);
# this video uses the engine's own FlowHair until the Blender hair gets more volume and truer colours
k.write(audio="audio/sunrise.wav", names=["Rusty", "Wren", "Dad", "Mum"], blenderHair=False)
