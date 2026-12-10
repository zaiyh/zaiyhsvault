"""Writes story.json for "snow-footprints" (Snow Remembers Every Footprint). One block per shot, with the word it starts on.
usage (studio folder):
  .venv/Scripts/python projects/snow-footprints/make_story.py
  npx tsx scripts/build-video.ts projects/snow-footprints && npx tsx scripts/storyboard.ts projects/snow-footprints
  blender -b -P scripts/blender/storyboard.py -- out/snow-footprints_bboard 25 projects/snow-footprints <set>   (SET_LIGHT=sunrise for the coda)

Blender engine (lessons 2026-12-09). Every actor carries its own Blender spot ("bl": x, y, floor z, look-at x, y, seat), and
shots carry their Blender framing ("bl": cam [pos, aim, lens, fstop], frame, props, crowd, light), read by
scripts/blender/storyboard.py and render_video.py. Coordinates are the set modules' (metres, cameras look toward +y).
The old-engine camera (OC) only sets the board label: close-up / medium / wide, push, whip, shake.

Visual memory (lessons, outside review): every clue gets a plant shot (1-1.5 s, unexplained) and a payoff shot on the SAME
camera. Pairs: letter (FRIDGE_CAM), bread (BREAD_CAM -> RACK_CAM, same offset), coat (FLOUR_CAM), taped boots (TAPED_CAM),
shoe size (FEET_CAM x3), star tread (MYBOOTS_CAM -> STAR_CAM), sled jar (JAR_CAM -> JAR2_CAM, same offset), Lund's dog
(DOG_CAM x2), notes under the till (TILL_CAM x2), hospital (HOSP_CAM x2), Pike at our door (KNOCK_CAM x2).
Colour arc: blue dawn lane -> warm kitchen -> cold noon square -> grey-gold pond -> moonlit 2 a.m. hall -> golden bakery at
night -> cold noon test -> sunrise coda (warmest, last).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from story_kit import Kit, YAW, IMPACT

SCENES = {"lane": dict(set="snow_lane", look="DAY_COOL"), "kitchen": dict(set="snow_home", look="INTERIOR_SUNBEAM"),
          "hall": dict(set="snow_home", look="INTERIOR_CANDLE"), "bakery": dict(set="snow_bakery", look="NIGHT_WARM"),
          "pond": dict(set="snow_pond", look="GOLDEN_HOUR"), "square": dict(set="snow_square", look="DAY_FAIR"),
          "sunrise": dict(set="snow_square", look="GOLDEN_HOUR")}
REST = {"me": "neutralTalk", "mum": "dotSmile", "mum_flour": "dotSmile", "hugo": "smug", "pike": "stern", "hale": "deadpan",
        "lund": "stern", "mayor": "smug"}
k = Kit(HERE, SCENES, [], REST, near_push=0.2, end_hold=75)   # cues are taken from the shots below (k.cues = k.CUES)
A, cam = k.A, k.cam

def P(ch, x, y, look, face, faces=(), pose=None, seat=None, z=0.0, frm=None, style="walk", t=None, seq=None, hold=None,
      loop=None, poses=None, arm=None, follow=False):
    """an actor at a Blender spot (x, y), turned toward `look`; faces [(word, face)]; pose = an r6 pose from frame 0.
    Movement (zaiyh, 2026-12-09: nobody stands still unless talking in a close-up), read by render_video.animate_act:
    frm = where they walk in from (style walk|back|run|crawl|stride|leap, t = [t0, t1] fractions of the shot), or seq = a
    chain [{from, style, t}]; hold = a prop in the hand (storyboard.HELD); loop = a work loop (shovel, knock, tip, ...);
    poses = [(fraction, pose)] changes; arm = {"R": deg} a held arm's angle; follow = the camera travels with them."""
    if (frm or seq) and pose == "walk": pose = None          # travellers start from standing; the gait is animated
    a = A(ch, x, y, YAW((x, y), look), face, faces, [(pose, -1)] if pose else ())
    a["bl"] = [x, y, z, look[0], look[1], seat]
    act = {"from": list(frm) if frm else None, "style": style, "t": list(t) if t else None, "seq": seq, "hold": hold, "loop": loop,
           "poses": [list(p) for p in poses] if poses else None, "arm": arm, "follow": follow or None}
    act = {k_: v for k_, v in act.items() if v}
    if act.keys() - {"style"}: a["bla"] = act
    return a

def OC(frame, push=0.2, whip=None, shake=None):
    """the old-engine camera, only for the board label (close-up / medium / wide) and the renderer's move plan"""
    d = {"close-up": 6.5, "medium": 12.0, "wide": 22.0}[frame]
    return cam([0, 4.7, 0], [0, 4.9, d], push=push, whip=whip, shake=shake)

def SH(id, cue, scene, actors, frame, cam_=None, props=(), crowd=None, talk=False, pop=None, push=0.2, whip=None, shake=None, sfx=(), keep=False):
    bl = {"frame": frame, **({"keep": True} if keep else {})}   # keep: an insert framed on a thing; no face reframing
    if cam_: bl["cam"] = [list(cam_[0]), list(cam_[1]), cam_[2], cam_[3]]
    if props: bl["props"] = list(props)
    if crowd: bl["crowd"] = crowd
    if scene == "sunrise": bl["light"] = "sunrise"
    return k.S(id, cue, scene, actors, OC(frame, push, whip, shake), talk=talk, pop=pop, sfx=sfx, bl=bl)

# ---------------------------------------------------------------- props (storyboard.py build_props)
def BOX(size, at, color, **kw): return {"size": list(size), "at": list(at), "color": color, **kw}
def CYL(r, h, at, color, **kw): return {"kind": "cyl", "r": r, "h": h, "at": list(at), "color": color, **kw}
DOG = lambda x, y, yaw=-90, frm=None: {"kind": "dog", "at": [x, y], "yaw": yaw, **({"from": list(frm)} if frm else {})}
def SHOVEL(hx, hy, hz, dirx, col="#c83a2a"):
    """a shovel held at the hands (hx, hy, hz), blade on the snow 0.5 m ahead along x (dirx = -1 / +1)"""
    bx = hx + dirx * 0.5
    return [BOX((0.04, 0.04, 0.75), ((hx + bx) / 2, hy, hz / 2 + 0.08), "#8a6a44", roll=-dirx * 39), BOX((0.06, 0.4, 0.3), (bx, hy, 0.12), col, roll=-dirx * 60)]
def MAGNIFIER(x, y, z): return [CYL(0.075, 0.02, (x, y, z), "#c8a040", tilt=65), CYL(0.06, 0.022, (x, y, z), "#cfe4ee", tilt=65), BOX((0.03, 0.03, 0.16), (x, y - 0.06, z - 0.12), "#3a2618", tilt=-25)]
def TAPE(x, y0, y1): return [BOX((0.05, abs(y1 - y0), 0.008), (x, (y0 + y1) / 2, 0.02), "#e8c84a"), BOX((0.09, 0.09, 0.06), (x, min(y0, y1) - 0.05, 0.03), "#c83a2a")]

# ---------------------------------------------------------------- places (set module coordinates)
DOOR = (-1.63, -0.9)            # our front door spot (snow_lane: house(0, 3, 6.5 ...) door)
LUND_DOOR = (7.5, -0.9)
LETTER = (-2.38, 1.715, 1.55); JAR = (0.55, 2.38, 1.2); BREAD = (0.1, 0.05, 0.8)
TILL = (38.7, -0.4); NOTE_TOP = (38.75, -0.75, 1.07); RACK = (42.4, 1.6)
LINE_X = -2.1                   # the old metre-long trail beside Pike's chalk line (snow_square LINE + 0.9)

# the cameras that plant a clue and pay it off: (position, aim, lens, f-stop)
FRIDGE_CAM = ((-2.03, 0.615, 1.5), LETTER, 40, 2.8)
BREAD_CAM = ((0.75, -0.95, 1.3), (0.1, 0.05, 0.85), 35, 2.8)
RACK_CAM = ((43.05, 0.6, 1.92), (42.4, 1.6, 1.47), 35, 2.8)          # BREAD_CAM's offset, on the rack's middle loaf
JAR_CAM = ((1.05, 1.45, 1.45), (0.55, 2.38, 1.3), 40, 2.8)
JAR2 = (39.3, -0.6)
JAR2_CAM = ((39.8, -1.53, 1.31), (39.3, -0.6, 1.16), 40, 2.8)        # JAR_CAM's offset, on Hale's counter
FLOUR_CAM = ((5.05, -0.45, 1.42), (6.1, 0.3, 1.22), 35, 2.8)
TAPED_CAM = ((5.2, 0.0, 0.55), (6.0, 0.86, 0.12), 30, 2.0)
MYBOOTS_CAM = ((5.35, -0.15, 0.45), (6.0, 0.36, 0.12), 35, 2.8)
FEET_CAM = ((4.6, 0.62, 0.95), (5.75, 0.62, 0.12), 35, 2.8)
STAR_CAM = ((-1.2, -3.1, 0.5), (-1.63, -2.4, 0.02), 35, 2.8)
DOG_CAM = ((2.4, -6.3, 0.75), (5.0, -3.8, 0.5), 30, 4.0)
TILL_CAM = ((38.3, -2.0, 1.5), (38.75, -0.6, 1.1), 26, 4.0)     # far enough that the note cannot be read until NOTE_CAM
NOTE_CAM = ((38.78, -1.0, 1.32), (38.75, -0.75, 1.07), 50, 2.8)
HOSP_CAM = ((3.0, 7.0, 1.6), (0, 18, 6.0), 22, 8.0)
KNOCK_CAM = ((0.2, -4.0, 1.5), (-1.6, -1.4, 1.2), 24, 2.8)
CLOCK_CAM = ((-0.95, 1.5, 1.95), (-1.2, 2.45, 2.2), 40, 2.8)
HUTCAST_CAM = ((-5.6, 2.3, 1.5), (-7.34, 2.6, 1.33), 35, 2.8)
BACK_CAM = ((-3.5, 7.8, 1.7), (1.8, 3.4, 0.9), 22, 4.0)
FRESH_CAM = ((-6.5, 5.2, 0.5), (-3.0, 6.2, 0.0), 28, 2.8)

ME_PORCH = (-1.3, -1.25)
FEET_MUM, FEET_ME = (5.75, 0.95), (5.75, 0.3)
HALL_ME = (5.5, -0.4)
BENCH_MUM = (5.0, 1.75)
HALL_PIKE, HALL_MUM, HALL_ME2 = (6.1, 0.2), (4.7, 0.75), (4.5, -0.4)
POND_ME, POND_HUGO = (-4.5, -2.6), (-3.4, -3.6)
HALE_BACK = (39.4, 0.35)
TEST_PIKE = (-3.3, -2.6)
CROWD_TEST = [{"n": 9, "area": [-8.5, -9.5, -4.6, 0.5], "look": [LINE_X, -4], "mood": "worried"},
              {"n": 9, "area": [0.6, -9.5, 4.5, 0.5], "look": [LINE_X, -4], "mood": "worried"}]

# ================================================================ 1. the hook and the world (0-30 s)
# frame 0: my face at our door, the boot trail glowing past me down the path toward the bakery
SH("hook", 0, "lane", [P("me", *ME_PORCH, (-0.4, -4.5), "shocked", [(4, "hollowShock")], pose="peek", frm=(-1.4, -0.75), t=(0, 0.55))], "close-up",
   ((-0.85, -3.2, 1.3), (-1.35, -1.25, 1.12), 30, 2.8), shake=IMPACT(0, 0.3), pop=4)
SH("robbed", 4, "bakery", [], "wide", BACK_CAM, whip=-5)
SH("bed", 7, "lane", [P("me", *ME_PORCH, (-0.4, -4.5), "confused", [(10, "sweatSmile")], poses=[(0.3, "shrugOut")])], "medium", pop=10, crowd={"n": 5, "area": [-9, -9.0, 7, -5.8], "pose": "walk", "mood": "calm"})
SH("rule", 13, "lane", [P("me", -1.0, -3.2, (-1.4, -12), "happyArcs", frm=(-0.5, -0.9))], "wide", ((-5.0, -13.5, 5.5), (3.0, 2.0, 2.4), 20, 8.0),
   crowd={"n": 7, "area": [-12, -8.6, 10, -6.6], "pose": "walk", "mood": "calm"})
SH("glow", 20, "bakery", [], "close-up", FRESH_CAM, pop=22)
SH("fade", 24, "lane", [], "medium", ((-2.6, -2.6, 1.3), (14, -3.8, 0.2), 28, 4.0))
SH("nobody", 34, "square", [P("pike", -6.6, 0.6, (-2, -3), "angryFrown", [(38, "stern")], frm=(-7.6, 1.6), t=(0, 0.7))], "medium", ((-2.5, -2.5, 1.6), (-7.5, 1.6, 1.5), 24, 4.0), crowd={"n": 7, "area": [-7, -7, 7, 3], "pose": "mix", "mood": "calm"})
SH("mayor", 40, "square", [P("mayor", 4.2, -0.4, (-10, -6), "smug", [(46, "proud")], frm=(2.6, -1.4), style="back")], "medium",
   ((0.5, -4.6, 1.4), (4.8, 0.6, 1.6), 24, 4.0), crowd={"n": 4, "area": [-2, -9, 9, -5], "pose": "mix", "mood": "cheer"}, pop=47)
SH("dog", 48, "lane", [], "medium", DOG_CAM, props=[DOG(4.0, -4.2, frm=(6.0, -4.2))])                                  # plant: the dog, alone
SH("shovel", 56, "lane", [P("me", -4.5, -4.3, (-7, -4.6), "gloomy", [(59, "determined")], hold="shovel", loop="shovel")], "medium",
   ((-6.6, -6.4, 1.35), (-4.9, -4.3, 0.75), 26, 4.0))   # from the front-left, so the shovel reads
SH("jar", 61, "kitchen", [P("me", 0.0, 1.55, JAR[:2], "happyArcs", [(66, "dotSmile")], hold="coin", loop="drop")], "close-up", JAR_CAM, pop=62)   # plant: the sled jar
SH("boots", 68, "hall", [], "close-up", MYBOOTS_CAM, pop=74)                                          # plant: the star tread, new
SH("onlynew", 76, "hall", [], "close-up", TAPED_CAM)                                                  # plant: Mum's taped boots, beside them
SH("size", 85, "hall", [P("mum", *FEET_MUM, (4, 0.8), "deadpan", [(91, "blank")]), P("me", *FEET_ME, (4, 0.4), "embarrassed", [(91, "pout")])], "close-up", FEET_CAM)   # plant: same size
SH("fromher", 93, "hall", [P("mum", 5.2, 0.95, (5.2, -0.2), "laugh", [(98, "happyArcs")], frm=(6.2, 1.5), t=(0, 0.5), poses=[(0.55, "talkHands")]), P("me", 5.2, -0.2, (5.2, 0.95), "bigHappy", poses=[(0.5, "shrugOut")])],
   "medium", talk=True)
SH("nights", 103, "square", [], "wide", HOSP_CAM)                                                     # plant: the hospital
SH("firstsnow", 109, "lane", [], "wide", ((6.0, -12.0, 7.5), (-2.0, 2.0, 2.0), 20, 8.0), whip=5)
SH("six", 115, "hall", [P("mum_flour", 6.2, 0.0, (4.2, -0.8), "gloomy", [(118, "worried")], frm=(7.4, 0.6), t=(0, 0.85))], "medium", ((4.4, -1.0, 1.4), (6.2, 0.0, 1.15), 28, 2.8))
SH("coat", 120, "hall", [P("mum_flour", 6.1, 0.3, (4.3, -0.6), "awkward", [(122, "nervous"), (125, "sweatSmile")], loop="fidget", poses=[(0.4, "talkHands")])], "close-up", FLOUR_CAM)   # plant: the white dust
SH("bread", 126, "kitchen", [P("mum_flour", -0.25, -0.75, BREAD[:2], "proud", [(129, "happyArcs")], frm=(0.6, -1.6), t=(0, 0.45), poses=[(0.5, "presentPlate")]),
                             P("me", -0.95, 0.0, (0, 0), "excited", seat=0.46)], "close-up", BREAD_CAM, pop=129)   # plant: the loaf
SH("gives", 133, "kitchen", [P("mum_flour", -0.25, -0.75, (-1.5, -2.5), "dotSmile", [(136, "cheeky")], pose="talkHands")], "medium", ((-1.0, -2.2, 1.35), (-0.25, -0.75, 1.15), 30, 2.8), talk=True)
SH("letter", 139, "kitchen", [], "close-up", FRIDGE_CAM)                                              # plant: the letter, face down

# ================================================================ 2. Pike, the trail, the suspect (30-58 s)
SH("knock", 147, "lane", [P("pike", -1.6, -2.1, DOOR, "angryFrown", [(150, "sternTalk")], frm=(-1.0, -4.8), t=(0, 0.6), poses=[(0.65, "reachForward")])], "medium", KNOCK_CAM,
   whip=-6, sfx=[{"type": "pop_b", "word": 150}])
SH("never", 151, "lane", [P("pike", -1.6, -2.1, (-1.0, -6.0), "smug", [(154, "proud")], hold="magnifier", arm={"R": -35}, poses=[(0.4, "talkHands")])], "medium", push=0.12, crowd={"n": 5, "area": [-9, -9.0, 7, -5.8], "pose": "walk", "mood": "calm"})
SH("crawl", 155, "lane", [P("pike", -1.45, -2.8, (-1.63, -4.5), "suspicious", [(162, "thinking")], frm=(-1.5, -1.75, 0.22), style="crawl", hold="magnifier", arm={"R": -129}),
                          P("me", -1.63, -1.2, (-1.45, -2.8), "worried", poses=[(0.45, "peek")])], "medium",
   ((0.4, -5.0, 1.5), (-1.45, -2.8, 0.9), 28, 4.0))
SH("star", 164, "lane", [P("pike", -1.85, -1.24, (-1.27, -2.18), "suspicious", [(166, "smug")], frm=(-2.04, -0.93), style="crawl", hold="magnifier", arm={"R": -129})],
   "close-up", STAR_CAM, talk=False, pop=165, keep=True)   # payoff: the star tread
SH("yourboots", 168, "lane", [P("pike", -1.45, -2.8, ME_PORCH, "sternTalk", pose="pointSide", hold="magnifier+L"), P("me", *ME_PORCH, (-1.45, -2.8), "shocked")],
   "close-up", ((-0.6, -4.3, 1.3), (-1.45, -2.8, 1.2), 30, 2.8), talk=True, shake=IMPACT(4, 0.4), sfx=[{"type": "riser_burst", "word": 169}])
SH("trail", 170, "lane", [], "medium", ((-2.6, -2.6, 1.3), (14, -3.8, 0.2), 28, 4.0))
SH("backdoor", 176, "bakery", [], "wide", BACK_CAM)
SH("outtwo", 181, "lane", [P("pike", -1.45, -2.8, (0.5, -4.5), "smug", [(185, "proud")], pose="talkHands", hold="magnifier+L")], "medium", ((-0.4, -4.3, 1.3), (-1.45, -2.8, 1.2), 30, 2.8), crowd={"n": 5, "area": [-9, -9.0, 7, -5.8], "pose": "walk", "mood": "calm"})
SH("loaves", 188, "bakery", [P("hale", 41.7, 0.9, (40.5, -2.5), "fuming", [(192, "angryTalk")], frm=(42.7, 1.6), t=(0, 0.6), poses=[(0.62, "pointSide")])], "medium", ((41.0, -1.0, 1.45), (41.7, 0.9, 1.2), 30, 2.8))
SH("gone", 191, "bakery", [], "close-up", TILL_CAM)                                                  # plant: a paper corner under the till
SH("knew", 195, "lane", [P("me", *ME_PORCH, (-6, -4), "suspicious", [(198, "angryFrown")])], "wide", pop=196, crowd={"n": 5, "area": [-9, -9.0, 7, -5.8], "pose": "walk", "mood": "calm"})
SH("street", 200, "lane", [P("me", -3.0, -4.3, (-6, -4.6), "smug", [(204, "cheeky")], hold="shovel", loop="shovel"),
                           P("hugo", -1.0, -8.6, (-3.0, -4.3), "angryFrown", [(205, "fuming")], frm=(1.8, -8.8), t=(0, 0.8), hold="shovel", arm={"R": -10})], "medium",
   ((-0.2, -11.5, 2.6), (-2.0, -6.0, 0.9), 24, 4.0))
SH("snowflake", 207, "square", [P("hugo", 2.5, -1.5, (0, 1.6), "mischief", [(211, "laugh")], pose="pointSide")], "medium", talk=True, pop=211, crowd={"n": 7, "area": [-7, -7, 7, 3], "pose": "mix", "mood": "calm"})
SH("everyone", 212, "square", [P("me", 0.5, 1.4, (0, -6), "embarrassed", [(214, "awkward")], frm=(0.7, 3.2))], "medium",
   crowd={"n": 8, "area": [-4, -4.5, 4, -1.2], "look": [0.5, 1.4], "pose": "mix", "mood": "cheer"})
SH("fibber", 216, "square", [P("hugo", 2.5, -1.5, (0, -6), "pout", [(220, "embarrassed")], frm=(3.8, 0.2))], "medium",
   crowd={"n": 8, "area": [-3, -6.5, 6, -3.2], "look": [2.5, -1.5], "pose": "mix", "mood": "cheer"})
SH("moose", 222, "square", [P("hugo", 2.5, -1.5, (0, -6), "proud", [(226, "grin")], pose="talkHands")], "close-up", talk=True, pop=228, crowd={"n": 7, "area": [-7, -7, 7, 3], "pose": "mix", "mood": "calm"})
SH("hisprints", 229, "lane", [], "medium", ((-4.2, -4.6, 0.8), (-2.0, -1.8, 0.1), 28, 4.0))
SH("shook", 238, "lane", [P("pike", -1.45, -2.8, (-3.5, -5.0), "deadpan", [(241, "stern")], loop="headshake", hold="magnifier", arm={"R": -15}), P("me", *ME_PORCH, (-1.45, -2.8), "confused", poses=[(0.5, "shrugOut")])], "medium", ((-0.1, -4.6, 1.4), (-1.45, -2.4, 1.1), 28, 2.8), crowd={"n": 5, "area": [-9, -9.0, 7, -5.8], "pose": "walk", "mood": "calm"})
SH("grey", 243, "lane", [P("pike", -2.9, -1.66, (-2.26, -2.56), "thinking", frm=(-3.11, -1.36), style="crawl", hold="magnifier", arm={"R": -129})],
   "close-up", ((-2.1, -3.5, 0.5), (-2.6, -2.8, 0.02), 35, 2.8), keep=True)
SH("metre", 249, "lane", [P("pike", -0.6, -3.0, (-1.5, -2.9), "suspicious", [(256, "surprised")], pose="peek", frm=(-0.2, -3.0), style="crawl", hold="tape", arm={"R": -110})], "medium",
   ((0.4, -4.6, 1.7), (-1.3, -2.9, 0.3), 26, 4.0), props=TAPE(-1.45, -3.4, -2.4), pop=256)
SH("toolong", 258, "lane", [P("pike", -0.6, -3.0, (-1.3, -1.2), "sternTalk", hold="tape+L")], "medium", talk=True, crowd={"n": 5, "area": [-9, -9.0, 7, -5.8], "pose": "walk", "mood": "calm"})
SH("letgo", 263, "lane", [P("me", -0.4, -3.6, (0.4, -6.4), "relieved", [(265, "happyArcs")], frm=ME_PORCH, follow=True)], "medium",
   ((0.9, -5.6, 1.4), (-0.4, -3.6, 1.1), 28, 2.8), pop=265)

# ================================================================ 3. the tall stranger, the watch (56-79 s)
SH("someone", 267, "hall", [P("me", 5.0, -0.5, (6.0, 0.6), "thinking", [(269, "suspicious")], frm=(4.2, -1.0), t=(0, 0.6))], "close-up",
   ((5.95, -1.1, 1.4), (5.0, -0.5, 1.2), 30, 2.8))   # from in front: the hall is too small for an auto camera
SH("putback", 274, "hall", [], "close-up", MYBOOTS_CAM)
SH("pond", 278, "pond", [P("me", *POND_ME, (-4.5, -6), "gloomy", seat=0.5), P("hugo", -1.0, -4.6, POND_ME, "nervous", frm=(1.6, -6.2))], "wide", whip=6)
SH("window", 284, "pond", [P("hugo", *POND_HUGO, POND_ME, "worried", [(287, "nervous")], pose="talkHands")], "medium", talk=True)
SH("left", 289, "pond", [P("hugo", *POND_HUGO, POND_ME, "nervous", poses=[(0.05, "talkHands"), (0.45, "pointSide")]), P("me", *POND_ME, POND_HUGO, "suspicious", seat=0.5)], "medium", talk=True)
SH("tall", 295, "pond", [P("hugo", *POND_HUGO, POND_ME, "terrified", [(296, "worried")], pose="pointUp")], "close-up", talk=True, pop=295)
SH("believes", 298, "pond", [P("me", *POND_ME, POND_HUGO, "deadpan", [(301, "smug")], seat=0.5)], "medium")
SH("lund", 303, "lane", [P("lund", 7.5, -1.3, (0, -2.5), "stern", [(308, "angryFrown")], frm=(7.5, -0.4), t=(0, 0.6))], "medium", ((5.6, -4.4, 0.7), (7.5, -1.3, 1.3), 24, 4.0),
   sfx=[{"type": "riser_fear", "word": 309}], crowd={"n": 5, "area": [-9, -9.0, 7, -5.8], "pose": "walk", "mood": "calm"})
SH("dog2", 310, "lane", [], "medium", DOG_CAM, props=[DOG(6.4, -4.2, frm=(8.8, -4.2))])                                 # payoff: same framing, past Lund's dark windows
SH("thatnight", 320, "hall", [P("me", *HALL_ME, (6.75, 0.6), "determined", [(328, "smug")], pose="sitFloor", loop="fidget")], "medium",
   ((6.7, 0.35, 1.2), (5.5, -0.4, 0.7), 26, 4.0),   # from in front: the auto medium sat inside the hall wall (black, v2)
   props=[BOX((1.0, 0.04, 0.04), (5.6, -0.8, 0.05), "#8a6a44"), BOX((0.35, 0.4, 0.04), (6.2, -0.8, 0.04), "#c83a2a")])
SH("clock", 330, "hall", [P("me", *HALL_ME, (6.75, 0.6), "blank", [(331, "sleep")], pose="sitFloor", loop="doze")], "close-up", sfx=[{"type": "clock_tick", "word": 330}, {"type": "clock_tick", "word": 332}])
SH("click", 333, "hall", [P("me", *HALL_ME, (5.0, 1.75), "shocked", [(333, "hollowShock")], pose="sitFloor", loop="startle")], "close-up", whip=-5,
   shake=IMPACT(2, 0.4), sfx=[{"type": "click", "word": 333}])
SH("step", 334, "hall", [P("mum", *BENCH_MUM, (5.0, 0.4), "gloomy", [(342, "worried")], pose="reachForward", seat=0.45, loop="pull"),
                         P("me", 3.6, -0.9, BENCH_MUM, "worried", pose="peek", frm=(3.1, -1.3), t=(0, 0.6))], "medium", ((4.4, -0.3, 1.2), (5.0, 1.75, 0.95), 28, 2.8))
SH("split", 345, "hall", [], "close-up", TAPED_CAM, props=[BOX((0.18, 0.02, 0.035), (5.9, 0.8, 0.04), "#d8dce2", yaw=35, tilt=20)])   # payoff: taped boots
SH("mine", 349, "hall", [P("mum", *BENCH_MUM, (5.0, 0.4), "determined", [(352, "hopeful")], pose="reachForward", seat=0.45, loop="pull")], "medium", pop=352)

# ================================================================ 4. following her (73-94 s): the golden bakery at night
SH("followed", 353, "bakery", [P("me", -9.0, 7.6, (-4, 6.2), "nervous", frm=(-10.7, 8.1), follow=True)], "medium", whip=6)
SH("fresh", 357, "bakery", [], "close-up", FRESH_CAM)
SH("sleeping", 364, "bakery", [P("me", -3.0, -6.5, (4, -6.5), "excited", frm=(-5.6, -6.5))], "wide", ((-4.0, -14.0, 2.6), (0, -2.5, 2.8), 22, 8.0))
SH("slipped", 372, "bakery", [P("mum", 1.4, 4.4, (-3, 6.4), "nervous", [(375, "worried")], frm=(2.5, 3.9)), P("me", -2.2, 4.6, (1.4, 4.4), "hollowShock", poses=[(0.4, "peek")])],
   "close-up", ((0.3, 5.0, 1.42), (1.4, 4.4, 1.22), 35, 2.8))                                          # payoff: the same coat, the back step
SH("took", 377, "bakery", [P("mum", 41.7, 1.0, RACK, "relieved", hold="loaves", poses=[(0.1, "reachForward"), (0.65, "presentPlate")])], "close-up", RACK_CAM)   # payoff: the same loaf
SH("note", 380, "bakery", [P("mum", 38.1, -1.15, TILL, "hopeful", pose="reachForward", hold="note", loop="slide")], "close-up",
   ((38.95, -1.35, 1.5), (38.6, -0.7, 1.1), 35, 2.8))
SH("payback", 387, "bakery", [], "close-up", NOTE_CAM, pop=388)
SH("dozens", 391, "bakery", [], "close-up", TILL_CAM, push=0.3,                                        # payoff: the till, notes spilling out
   props=[BOX((0.16, 0.11, 0.004), (38.75 + 0.12 * math.cos(i), -0.85 - 0.04 * (i % 3), 1.075 + 0.003 * i), "#f4ecd8", yaw=20 * i) for i in range(7)])
SH("turned", 397, "kitchen", [P("me", -1.65, 1.35, LETTER[:2], "worried", [(405, "hollowShock")], pose="reachForward", loop="slide")], "close-up", FRIDGE_CAM,   # payoff
   props=[BOX((0.3, 0.008, 0.4), (-2.38, 1.70, 1.55), "#ffffff"), BOX((0.24, 0.006, 0.05), (-2.38, 1.694, 1.71), "#2a5a7a")]
   + [BOX((0.2, 0.006, 0.012), (-2.38, 1.694, 1.62 - 0.05 * i), "#8a8a90") for i in range(4)], shake=IMPACT(8, 0.3))
SH("letgo2", 407, "square", [], "wide", HOSP_CAM, sfx=[{"type": "riser_fear", "word": 408}])           # payoff: the hospital
SH("walking", 415, "bakery", [P("mum", -3.0, -5.8, (6, -5.8), "hopeful", frm=(-5.4, -5.8), follow=True)], "medium", ((-6.0, -10.0, 1.6), (-3.0, -5.8, 1.2), 28, 4.0))
SH("show", 423, "bakery", [], "wide", ((-7.0, 10.5, 3.8), (0, 5.5, 0), 24, 8.0))

# ================================================================ 5. Pike comes back, the deadline (94-105 s)
SH("friday", 430, "lane", [P("pike", -1.6, -2.1, DOOR, "angryFrown", frm=(-1.0, -4.8), t=(0, 0.6), poses=[(0.65, "reachForward")])], "medium", KNOCK_CAM, whip=6,   # callback: Pike at our door
   sfx=[{"type": "pop_b", "word": 433}])
SH("grownup", 435, "hall", [P("pike", *HALL_PIKE, HALL_MUM, "sternTalk", [(437, "suspicious")], frm=(7.4, 0.6), t=(0, 0.55))], "medium",
   ((4.3, -0.9, 1.45), (6.1, 0.2, 1.2), 28, 2.8), talk=True)
SH("whoever", 441, "hall", [P("pike", *HALL_PIKE, HALL_MUM, "sternTalk", pose="pointSide"), P("mum", *HALL_MUM, HALL_PIKE, "nervous")], "medium", talk=True)
SH("feet", 448, "hall", [P("mum", *FEET_MUM, (4, 0.8), "nervous"), P("pike", 6.5, 0.0, FEET_MUM, "suspicious", poses=[(0.3, "peek")])], "close-up", FEET_CAM)   # payoff 1
SH("sunday", 453, "hall", [P("pike", *HALL_PIKE, HALL_MUM, "smug", [(456, "stern")], pose="pointUp")], "close-up", talk=True)
SH("measure", 457, "hall", [P("mum", *HALL_MUM, HALL_PIKE, "terrified", [(460, "panicked")], loop="startle")], "close-up", pop=460, sfx=[{"type": "riser_fear", "word": 461}])
SH("coldhouse", 463, "square", [], "close-up", HUTCAST_CAM)
SH("kids", 471, "square", [], "wide", ((-2.0, -11.5, 6.5), (0, 6.0, 2.5), 18, 8.0),
   crowd={"n": 8, "area": [-6, -6, 6, 0], "pose": "stand", "hold": "shovel", "mood": "worried"})
SH("nosleep", 476, "hall", [P("me", *HALL_ME, (6.75, 0.6), "gloomy", [(478, "heartbroken")], pose="sitFloor", loop="fidget")], "close-up", ((6.4, 0.1, 1.05), (5.5, -0.4, 0.8), 30, 2.8))

# ================================================================ 6. the stride test (105-121 s)
SH("town", 479, "square", [P("pike", -3.6, -1.8, (LINE_X, -7.5), "smug", frm=(-5.0, -0.6)), P("me", LINE_X, -7.8, (LINE_X, 0), "determined", frm=(LINE_X - 0.4, -9.6))], "wide",
   ((-2.0, -13.5, 2.6), (-2.0, -3.0, 1.0), 24, 6.0), crowd=CROWD_TEST, whip=-6)
SH("line", 487, "square", [P("pike", -3.6, -1.8, (-3.0, -4.0), "thinking", [(492, "stern")], pose="peek", frm=(-3.3, -3.0), style="back")], "medium",
   ((-0.6, -6.0, 1.5), (-3.4, -2.2, 0.6), 26, 4.0))
SH("walk", 494, "square", [P("pike", -3.6, -1.8, (LINE_X, -7.8), "sternTalk", pose="pointSide")], "medium", talk=True, shake=IMPACT(3, 0.35), pop=494)
SH("bricks", 495, "square", [P("me", LINE_X, -7.8, (LINE_X, 0), "determined", [(501, "squeeze")], pose="presentPlate", loop="slide")], "medium",
   props=[BOX((0.24, 0.12, 0.08), (LINE_X, -8.08, 0.86), "#a04a30"), BOX((0.24, 0.12, 0.08), (LINE_X + 0.02, -8.08, 0.95), "#b05a3a")])
SH("heavy", 502, "square", [P("mum", -6.2, -7.0, (LINE_X, -7.5), "holdingTears", [(505, "heartbroken")])], "close-up",
   crowd=[{"n": 6, "area": [-8.5, -9.5, -5.6, -3], "look": [LINE_X, -4], "mood": "worried"}])
# zaiyh: "animate the step leap scene": one shot over "Step. Leap. Step. Leap." (1.5 s) instead of three frozen poses
SH("stepleap", 506, "square", [P("me", LINE_X, -3.8, (LINE_X, 0), "squeeze", [(507, "triumphant"), (508, "determined"), (509, "triumphant")], follow=True,
   seq=[{"from": [LINE_X, -7.8], "style": "stride", "t": [0.0, 0.2]}, {"from": [LINE_X, -6.8], "style": "leap", "t": [0.24, 0.46]},
        {"from": [LINE_X, -5.8], "style": "stride", "t": [0.5, 0.68]}, {"from": [LINE_X, -4.8], "style": "leap", "t": [0.72, 0.95]}])],
   "medium", ((1.4, -4.4, 1.1), (LINE_X, -3.8, 0.8), 26, 4.0), crowd=CROWD_TEST,
   sfx=[{"type": "pop_c", "word": 506}, {"type": "whoosh_short", "word": 507}, {"type": "pop_c", "word": 508}, {"type": "whoosh_short", "word": 509}])
SH("knees", 510, "square", [P("me", LINE_X, -3.8, (LINE_X, 0), "terrified", [(512, "squeeze")], loop="tremble")], "close-up")
SH("deep", 513, "square", [], "close-up", ((-1.75, -2.95, 0.35), (LINE_X, -2.4, 0.0), 40, 2.8))
SH("tape", 518, "square", [P("pike", *TEST_PIKE, (LINE_X, -2.9), "suspicious", pose="peek", frm=(-3.3, -3.3), style="crawl", hold="tape", arm={"R": -110}), P("me", LINE_X, -1.6, (LINE_X, -2.9), "nervous", loop="fidget")], "medium",
   ((0.3, -5.2, 2.2), (-2.4, -2.7, 0.4), 26, 4.0), props=TAPE(-2.35, -3.4, -2.4))
SH("exactly", 525, "square", [], "close-up", ((-1.75, -3.55, 0.55), (-2.35, -2.9, 0.02), 40, 2.8), props=TAPE(-2.35, -3.4, -2.4),
   shake=IMPACT(6, 0.35), sfx=[{"type": "riser_burst", "word": 527}])
SH("soitwas", 528, "square", [P("pike", *TEST_PIKE, (LINE_X, -1.6), "smug", [(531, "stern")])], "medium", talk=True)
SH("yes", 532, "square", [P("me", LINE_X, -1.6, TEST_PIKE, "determined", [(532, "holdingTears")])], "close-up", push=0.08)
SH("hugo", 533, "square", [P("hugo", 1.5, -5.6, (LINE_X, -3.0), "angryTalk", [(537, "fuming")], pose="pointUp")], "medium", talk=True,
   crowd=[{"n": 5, "area": [0.6, -9.5, 4.5, -6.6], "look": [LINE_X, -4], "mood": "stunned"}])
SH("fibber2", 540, "square", [P("hugo", 1.5, -5.6, (-2, -10), "pout", [(543, "heartbroken")], frm=(2.6, -4.6))], "medium",
   ((-0.6, -8.3, 1.5), (1.5, -5.6, 1.0), 28, 4.0),   # in front of him; the jeering crowd behind him, never in the lens (v2)
   crowd=[{"n": 8, "area": [-0.5, -4.6, 5.0, -2.0], "look": [1.5, -5.6], "pose": "mix", "mood": "cheer"}])

# ================================================================ 7. paying back, the coda at sunrise (121-135 s)
SH("tipped", 545, "bakery", [P("me", 38.8, -1.3, JAR2, "determined", [(549, "relieved")], hold="jar", loop="tip")], "close-up", JAR2_CAM,   # payoff: the jar
   props=[CYL(0.03, 0.008, (JAR2[0] - 0.2 + 0.07 * i, JAR2[1] - 0.12 + 0.05 * (i % 3), 1.066), "#e0b848") for i in range(9)],
   sfx=[{"type": "money", "word": 546}])
SH("coin", 555, "bakery", [P("hale", *HALE_BACK, (38.8, -1.3), "touched", [(558, "relieved")], poses=[(0.4, "presentPlate")])], "close-up", ((39.0, -1.25, 1.5), (39.4, 0.35, 1.3), 30, 2.8))
SH("now", 560, "sunrise", [P("me", -0.5, -2.5, (3, -2.5), "determined", [(564, "dotSmile")], hold="shovel", loop="shovel")], "wide",
   ((-6.0, -10.0, 3.2), (0, 0, 1.0), 22, 6.0), whip=6,
   crowd={"n": 4, "area": [-7, -6, 6, 1], "pose": "stand", "hold": "shovel", "mood": "calm"})
SH("firstday", 567, "sunrise", [P("hugo", 2.6, -3.4, (-0.5, -2.5), "deadpan", [(575, "awkward")], frm=(5.4, -4.0), t=(0, 0.75), hold="shovel", arm={"R": -12}),
                                P("me", -0.5, -2.5, (2.6, -3.4), "surprised", hold="shovel", loop="shovel")], "medium")
SH("noword", 578, "sunrise", [P("me", -0.5, -2.5, (-0.5, -6), "deadpan", [(581, "dotSmile")], hold="shovel", loop="shovel"),
                              P("hugo", 0.6, -2.6, (0.6, -6), "deadpan", [(581, "dotSmile")], hold="shovel", loop="shovel")], "medium",
   ((0.05, -6.0, 1.3), (0.05, -2.5, 0.95), 26, 4.0))
SH("neither", 583, "sunrise", [P("me", -0.5, -2.5, (0.6, -2.6), "smug", [(585, "happyArcs")], hold="shovel", loop="shovel")], "medium", pop=585)
SH("stillwears", 586, "hall", [P("mum", *FEET_MUM, (4, 0.8), "dotSmile"), P("me", *FEET_ME, (4, 0.4), "happyArcs")], "close-up", FEET_CAM)   # payoff 2: the same mat
SH("samesize", 591, "sunrise", [P("mum", -1.6, -3.6, (-0.5, -2.5), "happyArcs", [(593, "touched")])], "medium")
SH("last", 594, "sunrise", [P("me", -0.5, -2.5, (-0.5, -8), "touched", [(600, "dotSmile")], frm=(-0.5, 1.2), t=(0, 0.7), follow=True),
                            P("mum", -1.4, -2.6, (-1.4, -8), "happyArcs", frm=(-1.4, 1.1), t=(0, 0.7))], "medium",
   ((-0.95, -6.2, 1.45), (-0.95, -2.5, 1.1), 30, 2.8), push=0.08)

k.cues = list(k.CUES)
k.energy(skip={s["id"].split("_", 1)[1] for s in k.shots if s["bl"]["frame"] == "wide"})
k.write(audio="audio/snow-footprints.wav", names=["Pike", "Hugo", "Hale", "Lund", "Mum"])
# zaiyh (v2): no dings or risers, let the story speak; keep the world's own sounds (clock, click, coins) and the whip whooshes
import json as _j; _p = os.path.join(HERE, "story.json"); _s = _j.load(open(_p, encoding="utf8"))
_s["sfxDrop"] = ["pop_b", "pop_c", "pop_soft", "pop_soft_in", "riser_fear", "riser_burst"]; _j.dump(_s, open(_p, "w", encoding="utf8"), indent=1)

# the beat table's plant / payoff pairs (lessons: visual memory), checked: each pair must share one camera
PAIRS = [("letter", "turned"), ("bread", "took"), ("jar", "tipped"), ("onlynew", "split"), ("size", "feet"), ("size", "stillwears"),
         ("boots", "star"), ("dog", "dog2"), ("gone", "dozens"), ("nights", "letgo2"), ("knock", "friday"), ("coat", "slipped")]
for a, b in PAIRS:
    ca, cb = k.SHOT[a]["bl"].get("cam"), k.SHOT[b]["bl"].get("cam")
    print(f"pair {a:9s} -> {b:10s} {k.SHOT[a]['id']} -> {k.SHOT[b]['id']}", "same camera" if ca == cb else "matched offset" if ca and cb and ca[2:] == cb[2:] else "CHECK")
