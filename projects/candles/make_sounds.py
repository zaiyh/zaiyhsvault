"""Sound cues for "Candles" -> projects/candles/sounds.json (read by scripts/mix_audio.py --sounds), from projects/candles/sounds.md.
Cut times come from the words column of shots.md on the real voice, so a re-timed cut moves its sounds. First pass, before any picture:
each cue is set again to the real action once its scene is staged. No risers, transition sounds or dings (sfx/usage.md)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); P = lambda f: os.path.join(HERE, f)
W = json.load(open(P("words.json"), encoding="utf-8"))["words"]; norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("’", "'"))
rows = [l.split("|") for l in open(P("shots.md"), encoding="utf-8") if re.match(r"\| s\d+ \|", l)]; CUTS, k = [], 0
for r in rows:
    CUTS.append(W[k]["t"] if CUTS else 0.0)
    for w in r[2].split():
        if norm(w): assert norm(w) == norm(W[k]["w"]), (r[1], w, W[k]["w"]); k += 1
assert k == len(W), (k, len(W)); CUTS.append(W[-1]["end"] + 1.5); c = lambda n: CUTS[n - 1]
UP = 5.0  # all effects together: first pass sat 27 to 37 dB under the voice, Streetlight (seen by zaiyh) 22 to 27
LEAD = {"click": .150, "book_thud": .049, "pop_soft": .025, **{f"step_{i}": .02 for i in range(1, 7)}}; S = []
def hit(kind, t, gain, **kw): S.append({"type": kind, "t": round(max(0, t - LEAD.get(kind, 0)), 3), "gain": gain + UP, **kw})
def layer(kind, a, b, gain): S.append({"type": kind, "t": round(a, 3), "gain": gain + UP, "dur": round(b - a, 3)})
def steps(gain, *ts):
    for t in ts: hit(f"step_{len(S) * 5 % 6 + 1}", t, gain)   # each step a different sound
# ---- his birthday tea: the chatter dies as they see the one candle
layer("classroom_chatter", 0, c(2) + .25, -8); layer("classroom_chatter", c(2) + .25, c(3), -16); hit("book_thud", .4, -14); hit("crowd_cheer", 0, -15, len=.6, fade=.3)   # they cheer it in: the first half second was almost silent
hit("party_blower", c(2) + .55, -14); steps(-14, c(3) + .4, c(3) + .8)
# ---- the baker's street
layer("town_crowd", c(4), c(8), -8); hit("baby_giggle", c(5) + .15, -10); hit("book_thud", c(7) + .52, -14)   # Gran drops into the chair (c(n) counts rows: there is no s7, so row 7 is s8)
steps(-12, c(10) + .1, c(10) + .36, c(10) + .62, c(11) + .12, c(11) + .36); hit("book_thud", c(11) + .62, -10)   # she hurries off, he runs after, the doors shut on him
hit("door_creak", c(12), -14, len=.5, fade=.2); hit("book_thud", c(12) + .22, -12); steps(-14, c(12) + .5); hit("book_thud", c(13) + .36, -10)   # doors burst open; the big cake lands
layer("clock_soft", c(7), c(12), -18)                                           # the quiet room: a clock, never digital silence
c = lambda n: CUTS[n - 2] if n > 7 else CUTS[n - 1]                             # from here on c(n) is shot sn itself (no s7), staged 2026-12-28
layer("fire", c(13) + .1, c(17) + .6, -12)                                      # 41 flames, until the last one is out
hit("crowd_cheer", c(15), -8, len=round(c(16) + .3 - c(15), 3), fade=.4); hit("party_blower", c(15) + .35, -14)
hit("candles_blow", c(16) + .12, -4)                                            # breath in, then out from 0.4 s into s16
# ---- the kitchen at night: the room goes quiet so the drip and the clock can be heard
layer("clock_soft", c(18), c(28), -8); hit("door_creak", c(18), -14, len=.7, fade=.2); hit("drip", c(18) + .7, -12); hit("drip", c(20) + .3, -14)
steps(-20, c(18) + .3, c(18) + .62); steps(-14, c(20) + .2, c(20) + .55); hit("click", c(19) + .1, -14); hit("page_turn", c(21) + .02, -14); hit("click", c(22) + 1.05, -14)   # glass cover, hop onto the step, ribbon, torch laid down
hit("page_turn", c(23), -14); hit("book_thud", c(23) + .72, -14); hit("drip", c(25) + 1.1, -14)   # box off, box down
hit("page_turn", c(27) + .4, -16)                                               # the tissue; then nothing at all under "one candle. Mine."
# ---- the morning: the family sings, low, then her one breath
hit("forest_birds", c(29), -16, **{"from": 19.5, "len": round(c(34) - c(29), 3), "fade": .4})
hit("family_sing", c(29), -11, len=round(c(31) + .3 - c(29), 3), fade=.5); hit("candles_blow", c(31) + .36, -12, **{"from": .7, "len": .7, "fade": .3})
layer("classroom_chatter", c(33), CUTS[-1], -16); hit("pop_soft", c(35) + .82, -14)   # they clap and talk on; the stub lands
# ---- one song all the way (zaiyh 2026-12-26), eased down with the voice; levels come from studio/mix_parts.py
for t, level in ((CUTS[8], 3.0), (c(15), 1.0), (c(22), -1.5), (c(29), -2.0)): S.append({"type": "bed", "t": round(t, 3), "level": level, "fade": 2.0})
if __name__ == "__main__": json.dump(sorted(S, key=lambda s: s["t"]), open(P("sounds.json"), "w"), indent=1); print(len(S), "cues to", round(CUTS[-1], 2))
