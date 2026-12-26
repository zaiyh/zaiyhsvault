"""Sound cues for "Raffle" -> projects/raffle/sounds.json (read by scripts/mix_audio.py --sounds), from projects/raffle/sounds.md.
Times come from the shot plan (studio/shots.py), so re-timed cuts move the sounds too. First pass, before any picture:
each cue is set again to the real action once its scene is staged. No risers, transition sounds or dings (sfx/usage.md)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "studio"))
import shots
CUTS = shots.times(); c = lambda n: CUTS[n - 1]
LEAD = {"click": .150, "book_thud": .049, "key_lock": .047, "pop_soft": .025, "crunch": .02, **{f"step_{k}": .02 for k in range(1, 7)}}
S = []
def hit(kind, t, gain, **kw): S.append({"type": kind, "t": round(max(0, t - LEAD.get(kind, 0)), 3), "gain": gain, **kw})
def layer(kind, a, b, gain): S.append({"type": kind, "t": round(a, 3), "gain": gain, "dur": round(b - a, 3)})
def steps(gain, *ts):
    for i, t in enumerate(ts): hit(f"step_{(len(S) * 5 + i) % 6 + 1}", t, gain)
# ---- the world under each place
layer("town_crowd", 0, c(5), -6); layer("rain_light", 0, c(5), -10)
layer("wind_soft", c(5), c(7), 2)                                              # the hill: the crowd drops out
layer("town_crowd", c(7), c(10), -6); layer("town_crowd", c(11), c(16), -9); layer("rain_light", c(7), c(16), -10)
layer("sea_rush", c(16), c(19), -10); hit("forest_birds", c(16), -14, **{"from": 19.5, "len": round(c(19) - c(16), 3), "fade": .3})
layer("rain_heavy", c(19), c(24), -4); layer("sea_rush", c(19), c(23), -6)     # that night
layer("waves", c(24), CUTS[-1], -8); layer("wind_soft", c(24), CUTS[-1], 0)
# ---- the raffle
hit("wheel_spin", 0, -8, len=1.1, fade=.3); hit("click", .75, -8)
hit("heartbeat", c(2) + .05, -6); hit("heartbeat", c(2) + 1.0, -6); hit("crunch", c(3) + 1.45, -16)
steps(-8, *(c(5) + .1 + .36 * i for i in range(5))); hit("door_creak", c(5) + 1.2, -14, len=.7, fade=.2)
hit("metal_clatter", c(6) + .95, -7, len=.8, fade=.3); hit("key_lock", c(6) + 1.05, -4)
hit("whoosh_quick", c(8) + .1, -12); hit("pop_soft", c(9) + .7, -8)
hit("scream_woman", c(10), 2, fade=.1); hit("crowd_gasp", c(10) + .12, -10, len=.85, fade=.3)
layer("kids_crying", c(11), c(12), -2); layer("slow_clap", c(11) + .1, c(13), 0)
steps(-12, c(12) + .2, c(12) + .6, c(12) + 1.0, c(12) + 1.4); steps(-10, c(14) + .1, c(14) + .45)
hit("book_thud", c(17) + .3, -8); hit("book_thud", c(17) + .62, -8); steps(-12, c(18) + .1, c(18) + .42)
# ---- the flood
hit("wind_gust", c(19), -10, len=1.4, fade=.5); hit("water_splash", c(20) + .1, -8); hit("splash", c(21) + .15, -6, len=.8, fade=.3)
hit("water_splash", c(22) + .05, -6); hit("water_splash", c(22) + .42, -8); hit("ship_creak", c(23) + .1, -8, len=.9, fade=.2)
hit("book_thud", c(25) + .45, -12); hit("drip", c(28) + .4, -10); hit("drip", c(28) + 1.0, -12)
hit("forest_birds", c(29), -14, **{"from": 19.5, "len": round(c(30) - c(29), 3), "fade": .3})
hit("spoon_mug", c(31) + .35, -14); hit("pop_soft", c(33) + .75, -18)
# ---- one song all the way (zaiyh 2026-12-26). The voice softens towards the end, so the song eases down with it: measured in five
# parts, it stood 3.8 dB under the last lines before this. Slow fades, so nobody hears it move.
for t, level in ((c(13), -2.0), (c(19), -3.5), (c(26), -6.0)): S.append({"type": "bed", "t": round(t, 3), "level": level, "fade": 2.5})
if __name__ == "__main__": json.dump(sorted(S, key=lambda s: s["t"]), open(os.path.join(HERE, "sounds.json"), "w"), indent=1); print(len(S), "cues to", CUTS[-1])
