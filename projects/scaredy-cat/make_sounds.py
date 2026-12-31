"""Sound cues for Scaredy-Cat -> sounds.json (read by scripts/mix_audio.py --sounds). Shot starts come from shots.md through scenes.py, so a changed length moves its sounds.
Only things that are seen. No wasp buzz in sfx/ yet: the wasp is silent."""
import json, sys; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H / "studio")); from scenes import LEN
AT, n = {}, 0
for k, v in LEN.items(): AT[k] = n / 30; n += v
S = [{"type": "bed", "t": 0, "level": -99}]   # no song chosen yet: the bed is off
def hit(k, s, t, g, **kw): S.append({"type": k, "t": round(max(0, AT[s] + t), 3), "gain": g + 8, **kw})
def layer(k, a, b, g): S.append({"type": k, "t": round(AT[a], 3), "gain": g + 8, "dur": round(AT[b] - AT[a], 3)})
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
if __name__ == "__main__": json.dump(sorted(S, key=lambda s: s["t"]), open(H / "sounds.json", "w"), indent=1); print(len(S), "cues", {k: round(AT[k], 2) for k in list(AT)[:9]})
