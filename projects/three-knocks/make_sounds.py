"""Sound cues for Three Knocks -> sounds.json (read by scripts/mix_audio.py --sounds). Shot starts come from scenes.py, so a changed length moves its sounds.
Only things that are seen; the knocks sit on the frames where the door moves (times from movement.md; they count from the start of each shot). Song: the upbeat One More Second song (zaiyh, 2027-01-01), put in by mix_audio.py --music, see song.md."""
import json, sys; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H / "studio")); from scenes import LEN
AT, n = {}, 0
for k, v in LEN.items(): AT[k] = n / 30; n += v
S = []
# zaiyh, 2027-01-01, on the draft: "get rid of the background sounds that you added for the video. No need. Only keep the sound effects that correlate with the story."
# So: no layers at all (rain, clock), no wind, steps, drips, lamp clicks, floor creaks or small body noises. Kept: knocks, doors, mail slot, lock, and what the narrator says happens.
OUT = {"s2": "soft_thud", "s4": "chain_rattle", "s7": "lantern_creak", "s9": "pop_soft", "s11": "spoon_mug", "s12": "lantern_creak", "s17": "book_thud", "s18": "soft_thud", "s25": "camera_shutter", "s26": "till_beep",
       "s28": "lantern_creak", "s31": "wind_gust", "s32": "soft_thud", "s33": "soft_thud", "s39": "click", "s42": "click", "s48": "soft_thud", "s51": "click", "s54": "lantern_creak", "s55": "page_turn gulp",
       "s59": "soft_thud", "s61": "book_thud", "s63": "splat", "s65": "soft_thud"}
def out(k, s, t): return k.startswith("step_") or k == "drip" or k in OUT.get(s, "").split() or (s == "s64" and t > .5)
def hit(k, s, t, g, **kw): None if out(k, s, t) else S.append({"type": k, "t": round(max(0, AT[s] + t), 3), "gain": g + 8, **kw})
def layer(k, a, b, g): pass
layer("rain_light", "s1", "s3", -16); layer("rain_light", "s3", "s5", -26); layer("rain_light", "s5", "s6", -18); layer("rain_light", "s10", "s11", -26)
for t, g in ((.22, -3), (.52, -2), (.82, 1)): hit("door_knock", "s2", t, g)                       # exactly three
hit("door_creak", "s2", 1.15, -22, len=.4, fade=.15); hit("soft_thud", "s2", 1.72, -5)               # the child hits her legs
for t, g in ((.20, 0), (.62, 3)): hit("door_knock", "s3", t, g); hit("chain_rattle", "s3", t + .03, g - 15)   # exactly two
hit("chain_rattle", "s4", .04, -24, len=.35, fade=.15)
hit("door_creak", "s5", 0, -16, len=.7, fade=.25)
hit("door_creak", "s6", 0, -19, len=.6, fade=.25); hit("papers_throw", "s6", .35, -14, len=.9, fade=.3)
hit("lantern_creak", "s7", .1, -10, len=.9, fade=.2)
hit("papers_throw", "s8", .42, -12, len=.4, fade=.15); hit("book_thud", "s8", .84, -4)                 # the stack lands in the bin
hit("pop_soft", "s9", .98, -22, len=.1, fade=.05)                                                      # the pencil, last frames
for t, g in ((.35, 0), (.75, 3)): hit("door_knock", "s10", t, g)                                     # exactly two
# s11-s24: the voice at supper, wild June
def knocks(s, T, g, up=1.5, **kw):
    for i, t in enumerate(T): hit("door_knock", s, t, g + up * i, **kw)
def steps(s, T, g):
    for i, t in enumerate(T): hit(f"step_{i % 6 + 1}", s, t, g)
hit("spoon_mug", "s11", 1.333, -14, len=.3, fade=.15)
for t, g in ((.033, -12), (.233, -13), (.567, -10)): hit("lantern_creak", "s12", t, g, len=.16, fade=.08); hit("door_knock", "s12", t, g - 2)
layer("rain_light", "s12", "s13", -18)
hit("wood_collapse", "s15", 0, -6, len=1.0, fade=.4); hit("thud_pile", "s15", .733, -9)
hit("paper_rip", "s16", .367, -16, len=.5, fade=.2)
hit("book_thud", "s17", .267, -9)
hit("soft_thud", "s18", .9, -9)
knocks("s19", (.2, .433, .667), -7); knocks("s19", (1.2, 1.433, 1.667), -5)
layer("rain_heavy", "s20", "s23", -16); hit("thunder", "s20", .05, -7, len=1.9, fade=.9); hit("door_creak", "s20", .433, -18, len=.17, fade=.05); hit("book_thud", "s20", .6, -6)
hit("whoosh_air", "s21", .36, -16, len=.5, fade=.25)
hit("splash", "s22", .6, -12, len=.6, fade=.3)
knocks("s23", (.133, .5, .867), 0)                                                                    # exactly three: the copy
hit("door_creak", "s24", 0, -17, len=.25, fade=.1); layer("rain_heavy", "s24", "s25", -22)
# s25-s42: perfect June, the crown
hit("camera_shutter", "s25", .567, -9)
hit("till_beep", "s26", .333, -20)                                                                      # the box passes the reader
hit("snore", "s27", 0, -16, len=.97, fade=.2)
hit("lantern_creak", "s28", .8, -20, len=.4, fade=.2)
steps("s29", (.2, .333, .467, .6, .733, .867, 1.0, 1.133), -19)
knocks("s30", (.1, .667), -4); layer("rain_light", "s30", "s31", -14)                                  # exactly two: the real one
hit("lantern_creak", "s31", .067, -16, len=.25, fade=.12); hit("wind_gust", "s31", .3, -22, len=1.1, fade=.5); hit("book_thud", "s31", 1.5, -16)
for t in (.133, .5): hit("soft_thud", "s32", t, -12)
hit("soft_thud", "s33", .667, -14)
for t, g in ((.1, -15), (.5, -13), (.95, -11)): hit("soft_thud", "s34", t, g); hit("page_turn", "s34", t, g - 3, len=.3, fade=.15)   # three shoves, wet card on brass
hit("lantern_creak", "s34", 1.5, -12, len=.2, fade=.1); hit("drip", "s34", 1.7, -16)
hit("water_splash", "s35", 0, -18, len=.7, fade=.4)
hit("metal_clatter", "s36", .1, -22, len=.35, fade=.2)
hit("drip", "s38", .633, -10)                                                                         # s37 stays silent on purpose
hit("click", "s39", .133, -18); knocks("s39", (.633, 1.0), -7); knocks("s41", (.5, .833), -7)
for t in (.5, .967): hit("click", "s42", t, -20)
# s43-s60: the test, the sister outside, the thing in the chair
knocks("s43", (.7, 1.5), 0); knocks("s46", (.5, .967, 1.433), 0, 2)                                   # two, then three
for d, g in ((0, 0), (.02, -3), (.045, -5)): knocks("s47", tuple(x + d for x in (.5, .967, 1.433)), g, 1)
knocks("s48", (.233, .533), -9); knocks("s48", (.933, 1.233), -9); hit("soft_thud", "s48", 1.467, -18)
layer("rain_light", "s49", "s52", -14)
hit("click", "s51", .533, -18)
hit("chair_scrape", "s52", .1, -10, len=.62, fade=.12)
hit("step_2", "s53", .333, -12); hit("lantern_creak", "s54", .467, -17, len=.4, fade=.2)
hit("page_turn", "s55", .367, -16, len=.25, fade=.12); hit("gulp", "s55", .6, -12)
hit("papers_throw", "s56", .1, -20, len=.3, fade=.15)
layer("clock_soft", "s57", "s58", -16)
hit("door_creak", "s59", 0, -15, len=.55, fade=.2); steps("s59", (.267, .4, .533, .667), -18); hit("soft_thud", "s59", .567, -14)
layer("rain_light", "s59", "s60", -18); layer("rain_light", "s60", "s60b", -15); layer("rain_light", "s60b", "s62", -12)
# s61-s71: the ending
steps("s61", (.133, .3, .467), -10); hit("book_thud", "s61", .233, -16)
hit("chair_scrape", "s62", .1, -16, len=.2, fade=.04); hit("locker_slam", "s62", .3, -4, len=.7, fade=.3); hit("click", "s62", .6, -14)
hit("drip", "s63", .167, -16); hit("splat", "s63", .467, -18, len=.3, fade=.15); hit("drip", "s63", 1.133, -17)
hit("soft_thud", "s64", .3, -5)
for t in (.533, .733, .933): hit("soft_thud", "s64", t, -15)
hit("soft_thud", "s65", .333, -14); knocks("s65", (.667, .933), -13); hit("drip", "s66", .667, -18)
hit("bell_pop", "s67", .667, -20, len=.6, fade=.3)
knocks("s68", (.95, 1.4), -7); knocks("s69", (.367, .733), -7)
for t, g in ((.367, 1), (.833, 2.5), (1.3, 4)): hit("door_knock", "s70", t, g); hit("chain_rattle", "s70", t + .03, g - 14)
hit("lantern_creak", "s71", .067, -10, len=.45, fade=.2)
# The song keeps one level all the way (zaiyh, 2027-01-01: "when the knock happens, sometimes it cuts off the music and turns it down"). So no dips: a knock that has to be heard is louder
# itself ("front": not turned down under the voice). LIFT: dB more per shot, measured with studio/knock_check.py: story knocks about 7 dB over the song on a phone, small ones about 4.
LIFT = {"s2": 3.7, "s3": 6.0, "s10": -1.5, "s12": 14, "s19": 2.2, "s23": 3.9, "s30": 0.5, "s39": 9.0, "s41": -1.5, "s43": 1.5, "s46": -1.7, "s47": 6.9, "s48": 1.9, "s65": 3.0, "s68": -0.5, "s69": -1.5, "s70": -3}; ORDER = list(AT.items())
for c in S:
    if c["type"] == "door_knock": c["gain"] += 3 + LIFT.get([n for n, t in ORDER if t <= c["t"] + 1e-6][-1], 0); c["front"] = True
if __name__ == "__main__": json.dump(sorted(S, key=lambda s: s["t"]), open(H / "sounds.json", "w"), indent=1); print(len(S), "cues", {k: round(AT[k], 2) for k in list(AT)[:11]})
