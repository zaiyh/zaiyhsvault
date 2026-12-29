"""Sound cues for "My Dad Is The Monster" -> sounds.json (read by scripts/mix_audio.py --sounds). Times follow the staged actions in studio/*.luau.
First clip only (s1-s10) so far. No risers, transition sounds or dings; there is no roar or growl in sfx/, so the crowd carries the monster's roar."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); F = [0, 57, 97, 145, 179, 210, 247, 286, 306, 338, 393]; c = lambda n: F[n - 1] / 30
UP = 8.0; LEAD = {"book_thud": .049, "pop_soft": .025, **{f"step_{i}": .02 for i in range(1, 7)}}; S = []
def hit(k, t, g, **kw): S.append({"type": k, "t": round(max(0, t - LEAD.get(k, 0)), 3), "gain": g + UP, **kw})
def layer(k, a, b, g): S.append({"type": k, "t": round(a, 3), "gain": g + UP, "dur": round(b - a, 3)})
hit("lantern_creak", .28, -14, len=.5, fade=.2); hit("lantern_creak", .82, -14, len=.4, fade=.2); hit("pop", 1.42, -8); hit("book_thud", 1.9, -14)      # two tugs, off, the boy lands
layer("town_crowd", c(4), c(8), -14)
for i, t in enumerate((.136, .536)): hit("thud_pile", c(4) + t, -12, len=.4, fade=.2)                       # it stomps down the square
hit("wood_collapse", c(4) + .64, -10, len=.8, fade=.3); hit("crowd_panic", c(5) + .1, -10, len=.88, fade=.3)   # the stall goes over; it rears up
hit("whoosh_quick", c(6) + .38, -14); hit("boom_deep", c(6) + .5, -8, len=.7, fade=.4)                    # the punch lands
hit("crowd_cheer", c(7) - .1, -8, len=round(c(9) - c(7), 3), fade=.4); hit("money", c(7) + .5, -14)
hit("chomp", c(9) + .12, -9); hit("chomp", c(9) + .4, -14)
for i, t in enumerate((.2, .48, .76, 1.04)): hit("page_turn", c(10) + t - .1, -17 if i else -15, len=.2, fade=.06); hit("thud_pile", c(10) + t, -19, len=.25, fade=.12)          # four bundles slapped down
if __name__ == "__main__": json.dump(sorted(S, key=lambda s: s["t"]), open(os.path.join(HERE, "sounds.json"), "w"), indent=1); print(len(S), "cues")
