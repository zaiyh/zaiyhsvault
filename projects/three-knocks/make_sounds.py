"""Sound cues for Three Knocks -> sounds.json (read by scripts/mix_audio.py --sounds). Shot starts come from scenes.py, so a changed length moves its sounds.
Only things that are seen; the knocks sit on the frames where the door moves (times from studio/rough6.luau). No song yet: the bed is off."""
import json, sys; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H / "studio")); from scenes import LEN
AT, n = {}, 0
for k, v in LEN.items(): AT[k] = n / 30; n += v
S = [{"type": "bed", "t": 0, "level": -99}]
def hit(k, s, t, g, **kw): S.append({"type": k, "t": round(max(0, AT[s] + t), 3), "gain": g + 8, **kw})
def layer(k, a, b, g): S.append({"type": k, "t": round(AT[a], 3), "gain": g + 8, "dur": round(AT[b] - AT[a], 3)})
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
if __name__ == "__main__": json.dump(sorted(S, key=lambda s: s["t"]), open(H / "sounds.json", "w"), indent=1); print(len(S), "cues", {k: round(AT[k], 2) for k in list(AT)[:11]})
