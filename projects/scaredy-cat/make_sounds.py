"""Sound cues for Scaredy-Cat -> sounds.json (read by scripts/mix_audio.py --sounds). Shot starts come from shots.md through scenes.py, so a changed length moves its sounds.
Only things that are seen. wasp_buzz is made here (scripts/sfx_synth.py); zaiyh's own file takes its place when it comes."""
import json, sys; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H / "studio")); from scenes import LEN
AT, n = {}, 0
for k, v in LEN.items(): AT[k] = n / 30; n += v
# the song, when draft.py is given one: under the jokes at full, lower at night, gone on "Nothing.", back when he leans in, up on her laugh. Without a song the bed is off
BED = [("s1", 0, .02), ("s43", -2, 1.5), ("s57", -3.2, 1.5), ("s80", -99, .3), ("s82", -7, 2.5), ("s90", -3, 1.2), ("s92", 0, .8)] if "--song" in sys.argv else [("s1", -99, .02)]
S = [{"type": "bed", "t": round(AT[k], 3), "level": g, "fade": f} for k, g, f in BED]
up = lambda g: g + (14 if g < -14 else 11)   # 2027-01-01: measured 6 to 9 dB under the effects of Candles and Raffle, so nobody would have heard them
def hit(k, s, t, g, **kw): S.append({"type": k, "t": round(max(0, AT[s] + t), 3), "gain": up(g), **kw})
def steps(s, v, k, ph, g):   # one step sound on every landing of sprint() in studio/acting.luau: same numbers, so ear and eye agree (footsteps_hall.wav is silent for its first 7 s)
    D, m = max(2.3 * k, v / 4.3), 1
    while (t := (m * D - .8 * k - ph * D) / v) < LEN[s] / 30:
        if t > 0: hit(f"step_{m % 6 + 1}", s, t, g)
        m += 1
def layer(k, a, b, g): S.append({"type": k, "t": round(AT[a], 3), "gain": up(g), "dur": round(AT[b] - AT[a], 3)})
layer("forest_birds", "s1", "s12", -24); layer("waves", "s12", "s13", -20); layer("forest_birds", "s13", "s14", -24)
hit("dog_bark", "s2", .38, -9); hit("whoosh_quick", "s2", .42, -18); hit("papers_throw", "s2", .5, -15, len=.7, fade=.3)
hit("crystal_crack", "s3", .05, -13, len=.75, fade=.25)                                  # frost runs up him
hit("squeak_toy", "s4", .42, -20, len=.3, fade=.1); hit("crystal_crack", "s4", .95, -12, len=.6, fade=.3); hit("kids_laugh", "s4", 1.0, -17, len=.9, fade=.4)      # hat on the dog, the ice bursts, they laugh
hit("hose_spray", "s5", 0, -23, len=.9, fade=.2)
hit("crystal_crack", "s6", 0, -24, len=.4, fade=.2)
hit("wings_flutter", "s7", .18, -17, len=.4, fade=.15)
hit("group_laugh_mock", "s8", 0, -17, len=1.05, fade=.15); hit("splat", "s8", 1.55, -15)       # all being silly, then the fish slides off
hit("hose_spray", "s6", 0, -25, len=.8, fade=.2)                                             # the sprinkler
hit("door_creak", "s9", 0, -24, len=.4, fade=.15); hit("sail_flap", "s9", .5, -15, len=.6, fade=.2); hit("yay", "s9", .72, -19, len=.9, fade=.3); hit("sail_flap", "s9", .95, -21, len=.5, fade=.2)   # capes swing on, the child cheers
hit("dog_bark", "s10", .02, -12); hit("puppy_yip", "s10", .62, -18, len=.5, fade=.2)          # it jumps up, then gives in
hit("splash", "s12", 0, -13, len=1.1, fade=.3)
hit("snore", "s13", .12, -14, len=1.5, fade=.2)
# --- s14 on, for the draft. Only what is seen; nobody has heard it yet
layer("engine_idle", "s14", "s17", -25); hit("metal_clatter", "s14", .1, -24, len=.4, fade=.2); hit("sail_flap", "s15", .9, -17, len=.6, fade=.2); hit("wings_flutter", "s15", .7, -20, len=.5, fade=.2)
layer("forest_birds", "s17", "s19", -26); hit("crystal_crack", "s18", .3, -18, len=.6, fade=.3)
hit("key_lock", "s19", .5, -17, len=.4, fade=.15); hit("door_creak", "s19", .9, -17, len=.8, fade=.3)
hit("group_laugh_mock", "s20", 0, -17, len=1.1, fade=.15)
hit("party_blower", "s21", .05, -18, len=.7, fade=.2); hit("crowd_cheer", "s21", .1, -18, len=1.7, fade=.3); hit("pop", "s21", .5, -18); hit("pop_b", "s21", .8, -18)
for x in (.14, .42, .7, .98): hit("soft_thud", "s22", x, -10, len=.3, fade=.1)
hit("tiny_feet", "s23", 0, -18, len=.5, fade=.1)
hit("tiny_feet", "s24", .1, -18, len=.5, fade=.1); hit("book_thud", "s24", .62, -13, len=.3, fade=.1); hit("soft_thud", "s24", 1.05, -12)
layer("forest_birds", "s25", "s33", -25); hit("wings_flutter", "s25", .5, -18, len=.7, fade=.3); hit("metal_clatter", "s26", 0, -24, len=.55, fade=.1)
hit("school_chime", "s27", .1, -26, len=1.6, fade=.6)
hit("crowd_laugh", "s29", .05, -14, len=1.7, fade=.2); hit("kids_laugh", "s30", .5, -20, len=1.1, fade=.3); hit("group_laugh_mock", "s31", 0, -17, len=1.75, fade=.2); hit("crowd_laugh", "s32", 0, -21, len=.85, fade=.4)
layer("wind_soft", "s33", "s43", -24); hit("lantern_creak", "s35", .8, -16, len=.9, fade=.3); hit("sail_flap", "s36", .2, -18, len=.5, fade=.2); hit("wings_flutter", "s40", .5, -18, len=.8, fade=.3); hit("lantern_creak", "s42", .1, -20, len=.9, fade=.3)
layer("clock_soft", "s43", "s49", -25); hit("click", "s43", .1, -22); hit("sword_shing", "s44", 1.3, -25, len=.4, fade=.2); hit("crystal_crack", "s50", .1, -18, len=1.2, fade=.4)
layer("wind_gust", "s49", "s51", -27); hit("sail_flap", "s51", 1.3, -17, len=.7, fade=.2); hit("sail_flap", "s53", .5, -15, len=.7, fade=.2); hit("baby_giggle", "s55", .1, -16, len=.95, fade=.2); hit("crystal_crack", "s55", .2, -16, len=.6, fade=.3)
steps("s56", 12.8, .8, .4, -19); hit("door_knock", "s56", .85, -14, len=.25, fade=.1); layer("wind_soft", "s57", "s61", -26); hit("steam_train", "s60", 0, -31, len=1.17, fade=.2); hit("spoon_mug", "s60", .45, -23, len=.5, fade=.2)
steps("s61", 12.8, .8, .3, -19); steps("s62", 12.8, .8, .3, -17)
layer("waves", "s63", "s64", -21); hit("splash", "s63", .15, -16, len=.9, fade=.3); hit("crystal_crack", "s63", .35, -17, len=.6, fade=.3); layer("forest_birds", "s64", "s65", -25)
for x in (.36, .62, .88): hit("soft_thud", "s65", x, -12, len=.25, fade=.1)
hit("kids_laugh", "s65", .1, -22, len=1.0, fade=.3)
steps("s66", 12.8, .8, .3, -17); hit("stone_crumble", "s67", .35, -16, len=.9, fade=.3); hit("coat_zip", "s68", .3, -26, len=.4, fade=.2); hit("soft_thud", "s69", .98, -14)
layer("wind_soft", "s70", "s81", -24); hit("tire_skid", "s70", 0, -29, len=.4, fade=.2); hit("stone_crumble", "s71", 0, -20, len=1.5, fade=.3); hit("steam_train", "s71", 0, -26, len=1.6, fade=.3); steps("s72", 11.5, .8, .3, -18)
# the bridge, as sent
hit("sail_flap", "s76", .25, -15, len=.6, fade=.2); hit("steam_whistle", "s78", .15, -27, len=1.3, fade=.3); hit("crowd_laugh", "s81", 0, -15, len=2.0, fade=.15); hit("group_laugh_mock", "s81", .1, -19, len=1.9, fade=.15)
layer("wind_soft", "s82", "s87", -24); hit("steam_train", "s82", 0, -19, len=9.1, fade=.3); hit("steam_whistle", "s83", 0, -14, len=1.3, fade=.3); hit("crystal_crack", "s85b", .5, -13, len=.9, fade=.3)
for k, x in (("s88", .36), ("s89", .27), ("s89", 1.01), ("s89", 1.75)): hit("book_thud", k, x, -17, len=.25, fade=.1)
hit("steam_train", "s90", 0, -22, len=6.6, fade=.3); hit("crystal_crack", "s91", .2, -19, len=.4, fade=.2); hit("crystal_crack", "s92", .34, -11, len=.9, fade=.3); hit("kids_laugh", "s92", .5, -16, len=1.3, fade=.3); hit("soft_thud", "s93", .48, -18)
steps("s94", 15.4, .97, 0, -17); steps("s95", 15.4, .97, 0, -19); steps("s96", 15.4, .97, .7, -19); hit("steam_train", "s94", 0, -17, len=8.8, fade=.3); hit("steam_whistle", "s95", .9, -19, len=1.3, fade=.3); hit("crystal_crack", "s97", .26, -16, len=.6, fade=.3); hit("papers_throw", "s98", .05, -12, len=1.0, fade=.3); hit("kids_laugh", "s99", 0, -17, len=1.05, fade=.2)
layer("wasp_buzz", "s5", "s9", -27); layer("wasp_buzz", "s100", "s101", -25); hit("wasp_buzz", "s101", 0, -23, len=.95, fade=.5); layer("forest_birds", "s100", "s106", -24); hit("book_thud", "s100", 1.22, -12, len=.3, fade=.1); hit("crystal_crack", "s101", 0, -18, len=.5, fade=.3); hit("splat", "s101", .5, -19, len=.3, fade=.1); hit("sail_flap", "s102", .2, -19, len=.6, fade=.2)
hit("soft_thud", "s103", .6, -15); layer("engine_idle", "s104", "s106", -24); steps("s104", 11.5, .8, .2, -22); hit("sail_flap", "s104", .2, -18, len=.8, fade=.2); hit("car_horn", "s104", .9, -25, len=.4, fade=.1); hit("sail_flap", "s105", .1, -20, len=.7, fade=.2); hit("forest_birds", "s106", 0, -22, len=1.4, fade=.1); hit("sail_flap", "s106", .2, -26, len=.5, fade=.2)
from pathlib import Path as _P
assert not (m := [s["type"] for s in S if s["type"] != "bed" and not (H.parents[1] / "sfx" / (s["type"] + ".wav")).exists()]), m   # a name with no file would be silent
if __name__ == "__main__": json.dump(sorted(S, key=lambda s: s["t"]), open(H / "sounds.json", "w"), indent=1); print(len(S), "cues", {k: round(AT[k], 2) for k in list(AT)[:9]})
