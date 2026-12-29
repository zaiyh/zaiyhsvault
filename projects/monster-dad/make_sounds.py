"""Sound cues for "My Dad Is The Monster" -> sounds.json (read by scripts/mix_audio.py --sounds). Times follow the staged actions in studio/*.luau.
No risers, transition sounds or dings; there is no roar or growl in sfx/, so the crowd carries the monster's roar."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); F = [0, 57, 97, 145, 179, 210, 247, 286, 306, 338, 393, 413, 435, 458, 488, 504, 531, 562, 593, 621, 660, 698, 736, 759, 783, 821, 850, 875, 906, 928, 950, 989, 1025, 1054, 1105, 1129, 1147, 1171, 1211, 1259, 1297, 1330, 1381]; c = lambda n: F[n - 1] / 30
UP = 8.0; LEAD = {"book_thud": .049, "pop_soft": .025, **{f"step_{i}": .02 for i in range(1, 7)}}; S = []
def hit(k, t, g, **kw): S.append({"type": k, "t": round(max(0, t - LEAD.get(k, 0)), 3), "gain": g + UP, **kw})
def layer(k, a, b, g): S.append({"type": k, "t": round(a, 3), "gain": g + UP, "dur": round(b - a, 3)})
hit("lantern_creak", .28, -14, len=.5, fade=.2); hit("lantern_creak", .82, -14, len=.4, fade=.2); hit("pop", 1.42, -8); hit("book_thud", 1.9, -14)      # two tugs, off, the boy lands
layer("town_crowd", c(4), c(8), -14)
for i, t in enumerate((.136, .536)): hit("thud_pile", c(4) + t, -12, len=.4, fade=.2)                       # it stomps down the square
hit("wood_collapse", c(4) + .64, -10, len=.8, fade=.3); hit("crowd_panic", c(5) + .1, -10, len=.88, fade=.3)   # the stall goes over; it rears up
hit("whoosh_quick", c(6) + .38, -14); hit("boom_deep", c(6) + .5, -8, len=.7, fade=.4)                    # the punch lands
hit("crowd_cheer", c(7) - .1, -8, len=round(c(9) - c(7), 3), fade=.4); hit("money", c(7) + .5, -14)
hit("chomp", c(9) + .1, -9); hit("chomp", c(9) + .4, -14)
for i, t in enumerate((.36, .86)): hit("page_turn", c(10) + t - .1, -17 if i else -15, len=.2, fade=.06); hit("thud_pile", c(10) + t, -19, len=.25, fade=.12)          # two bundles slapped down
# the rest, s11-s42: only things that are seen
hit("wheel_spin", c(11) + .08, -16, len=.4, fade=.2); hit("thud_pile", c(11) + .62, -8, len=.4, fade=.2)          # the skateboard goes, he lands on the cut
hit("spoon_mug", c(12) + .02, -18, len=.3, fade=.15); hit("lantern_creak", c(14) + .15, -16, len=.7, fade=.3)             # the suit turning on its hook
hit("boom_deep", c(15), -5, len=.9, fade=.5); hit("metal_clatter", c(15) + .1, -17, len=.4, fade=.2)
hit("crowd_gasp", c(16) + .15, -16, len=.7, fade=.3)
hit("wood_collapse", c(17) + .12, -9, len=.9, fade=.4); layer("crowd_panic", c(17), c(21), -15); hit("clock_tick", c(18) + .1, -18, len=.3, fade=.1); hit("metal_clatter", c(18) + .42, -9, len=.6, fade=.3)     # the clock folds
for i in range(7): hit(f"step_{i % 6 + 1}", c(19) + .1 + i * .3, -17)
hit("cloth_rip", c(22) + .3, -22, len=.3, fade=.2); hit("thud_pile", c(22) + .62, -15, len=.3, fade=.2)              # the hood drops on
for i in range(4): hit(f"step_{i + 1}", c(23) + .05 + i * .19, -15)
layer("crowd_panic", c(23), c(24), -16); hit("whoosh_quick", c(25) + .2, -15); hit("thud_pile", c(25) + .5, -10, len=.4, fade=.2); hit("plastic_snap", c(25) + .8, -13)          # the head swings down, stops, the jaw shuts
hit("wind_soft", c(26), -20, len=1.8, fade=.8); hit("thud_pile", c(28) + .24, -17, len=.25, fade=.15); hit("thud_pile", c(28) + .62, -14, len=.25, fade=.15)      # two pats
hit("radio_tune", c(29) + .05, -22, len=1.2, fade=.4); hit("lantern_creak", c(31) + .2, -21, len=.9, fade=.4)
hit("forest_birds", c(32), -20, len=1.2, fade=.5); hit("whoosh_quick", c(34) + .68, -15); hit("boom_deep", c(34) + .8, -10, len=.6, fade=.4); hit("money", c(34) + .85, -17); hit("crunch", c(34) + .92, -12)
hit("boom_deep", c(35) + .5, -11, len=.6, fade=.4)
for i in range(6): hit(f"step_{i % 6 + 1}", c(38) + .08 + i * .2, -13)
hit("crowd_cheer", c(39) + .02, -12, len=1.55, fade=.5); hit("page_turn", c(40) + .3, -13, len=.3, fade=.1)
hit("thud_pile", c(41) + .3, -11, len=.4, fade=.2); hit("step_3", c(41) + .62, -14); hit("lantern_creak", c(42) + .1, -18, len=.6, fade=.3); hit("wind_gust", c(42) + .95, -9, len=.7, fade=.25)       # one huff
if __name__ == "__main__": json.dump(sorted(S, key=lambda s: s["t"]), open(os.path.join(HERE, "sounds.json"), "w"), indent=1); print(len(S), "cues")
