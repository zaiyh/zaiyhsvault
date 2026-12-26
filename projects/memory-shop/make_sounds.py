"""Sound cues for "Memory Shop" -> projects/memory-shop/sounds.json (read by scripts/mix_audio.py --sounds).
Every cue sits on something the picture does; times are the shot starts in studio/AllShots.lua (CUTS) plus the beat inside
the shot. No risers, transition sounds or dings (sfx/usage.md); the only bells are the bike's and the shop door's, both seen.
usage (studio folder): .venv\\Scripts\\python.exe projects/memory-shop/make_sounds.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
CUTS = [float(x) for x in re.search(r"CUTS = 30, \{ (.*?) \}", open(os.path.join(HERE, "studio", "AllShots.lua"), encoding="utf8").read()).group(1).split(",")]
END = 68.35                                                   # s63 cuts to black here
c = lambda n: CUTS[n - 1] if n <= 63 else END
LEAD = {"click": 0.150, "book_thud": 0.049, "key_lock": 0.047, "pop_c": 0.027, "pop_soft": 0.025, "pop_soft_in": 0.053, **{f"step_{k}": 0.02 for k in range(1, 7)}}
S = []; nstep = [0]
def hit(kind, t, gain, **kw): S.append({"type": kind, "t": round(max(0, t - LEAD.get(kind, 0)), 3), "gain": gain, **kw})
def layer(kind, a, b, gain): S.append({"type": kind, "t": round(c(a), 3), "gain": gain, "dur": round(c(b) - c(a), 3)})
def steps(gain, *times):
    for t in times: nstep[0] += 1; hit(f"step_{(nstep[0] * 5) % 6 + 1}", t, gain)
def creak(t, gain, part, length, fade=0.2): hit("ship_creak", t, gain, **{"from": part, "len": length, "fade": fade})
def wheel(t, gain, length): hit("wheel_spin", t, gain, len=length, fade=0.15)

# ---- the world under each place, one level each
for a, b in ((1, 10), (12, 13), (17, 23), (62, 64)): layer("room_tone", a, b, -8); layer("clock_soft", a, b, -10)   # the shop
for a, b in ((10, 12), (13, 17)): layer("town_crowd", a, b, -14); layer("sea_waves", a, b, -14)                    # the street
layer("sea_waves", 23, 25, -8); layer("sea_waves", 25, 30, -4); layer("wind_soft", 25, 30, 0)                          # the ride, the pier
layer("fire", 30, 33, -8); layer("fire", 34, 36, -8); layer("clock_soft", 34, 36, -8)                                  # the kitchen range
layer("wind_soft", 33, 34, 0); layer("wind_soft", 36, 37, 0); layer("room_tone", 37, 60, -4)                           # garden, shed
layer("sea_waves", 60, 62, -10)
# ---- s1-s5 the sale
hit("pop_soft", c(1) + 0.3, -12); hit("book_thud", c(1) + 0.6, -12); wheel(c(3) + 0.1, -12, 0.6)
hit("pop_c", c(4) + 0.12, -4); hit("pop_soft", c(4) + 0.24, -10)                                                     # 'Clink.'
# ---- s6-s12 the queue, the lady
steps(-10, c(6) + 0.1, c(6) + 0.45); wheel(c(6) + 0.1, -12, 0.6)
hit("pop_soft", c(8) + 0.75, -10); hit("pop_c", c(9) + 0.62, -6)
steps(-8, c(10) + 0.1, c(10) + 0.5, c(10) + 0.9, c(10) + 1.3); creak(c(10) + 0.1, -10, 0.0, 0.5)
hit("book_thud", c(12) + 0.2, -10); hit("book_thud", c(12) + 0.5, -10); hit("click", c(12) + 0.95, -12)
# ---- s13-s16 that morning
hit("book_thud", c(13) + 0.1, -10); hit("pop_soft", c(14) + 0.35, -10); hit("seagulls", c(15) + 0.1, -14, len=1.2, fade=0.4)
steps(-8, c(16) + 0.1, c(16) + 0.4); hit("door_creak", c(16) + 0.6, -10, **{"from": 0.6, "len": 0.4, "fade": 0.15})
# ---- s17-s22 the jar
wheel(c(17) + 0.05, -10, 0.9); steps(-10, c(17) + 0.2, c(17) + 0.65); steps(-10, c(19) + 0.2, c(19) + 0.6)
hit("build_place", c(20) + 0.45, -6); steps(-12, c(21) + 0.3); wheel(c(22) + 0.9, -10, 0.5)
# ---- s23-s29 the ride, the pier
wheel(c(23), -4, 0.85); hit("whoosh_air", c(24) + 0.5, -12, len=0.5, fade=0.2); wheel(c(24), -4, 0.8); hit("bike_bell", c(24) + 0.2, -14, len=0.5, fade=0.2)
hit("seagulls", c(25) + 0.1, -12, len=1.4, fade=0.4); hit("book_thud", c(26) + 0.45, -4); creak(c(27) + 0.1, -6, 8.0, 0.6)
creak(c(28) + 0.15, -8, 0.0, 0.5); creak(c(29) + 0.3, -10, 10.9, 0.5)
# ---- s30-s36 home
steps(-8, c(30) + 0.15, c(30) + 0.5); wheel(c(30) + 0.1, -10, 0.6); hit("pan_sizzle", c(30), -14, len=round(c(32) - c(30), 2), fade=0.3)
creak(c(34) + 0.3, -6, 3.3, 0.5); hit("book_thud", c(34) + 0.95, -10); hit("key_lock", c(36) + 0.7, -4)
# ---- s37-s50 the shed
hit("door_creak", c(37) + 0.02, 0, **{"from": 0.55, "len": 0.85, "fade": 0.2}); hit("click", c(38) + 0.2, 0)          # 'Creak.', then the cord
steps(-6, c(39) + 0.15, c(39) + 0.5); hit("bike_bell", c(40) + 0.1, -12, len=0.3, fade=0.12); hit("bike_bell", c(40) + 0.36, -12, len=0.22, fade=0.1)
steps(-10, c(41) + 0.3); hit("page_turn", c(42) + 0.2, -8, len=0.4, fade=0.15)
for k in range(5): hit("page_turn", c(43) + 0.25 + 0.27 * k, -8, len=0.25, fade=0.1)
steps(-6, *[c(43) + 0.3 + 0.3 * k for k in range(4)])
hit("page_turn", c(46) + 0.1, -14, len=0.3, fade=0.1); hit("thud_pile", c(47) + 0.7, -6); hit("book_thud", c(47) + 0.72, -6); wheel(c(47) + 0.3, -12, 0.7)
for k in range(3): hit("page_turn", c(50) + 0.08 + 0.24 * k, -8, len=0.22, fade=0.1)
# ---- s52-s59 Mum, note forty-one
steps(-8, c(52) + 0.08, c(52) + 0.4); hit("book_thud", c(52) + 0.75, -10); creak(c(55) + 0.2, -6, 0.0, 0.5)
hit("marker_write", c(56) + 0.02, -8, len=0.35, fade=0.05); hit("pop_c", c(56) + 0.4, -8); hit("page_turn", c(57) + 0.5, -10, len=0.4, fade=0.15)
steps(-10, c(58) + 0.2); hit("page_turn", c(59) + 0.6, -12, len=0.4, fade=0.15)
# ---- s60-s63 dawn
hit("seagulls", c(60) + 0.1, -14, len=1.4, fade=0.5); hit("book_thud", c(60) + 0.78, -8); hit("click", c(61) + 0.5, -10)
steps(-10, c(62) + 0.35, c(62) + 0.75); hit("build_place", c(62) + 1.25, -4)
hit("door_creak", c(63) + 0.3, -10, **{"from": 0.6, "len": 0.35, "fade": 0.1}); hit("bike_bell", c(63) + 0.38, -12, len=0.28, fade=0.08)  # the door bell, then black

S.sort(key=lambda s: s["t"])
banned = {"riser", "riser_fear", "riser_burst", "warrior_risers", "transition", "bell_pop", "magic_shimmer", "pop_b", "electric_crackle", "clock_tick", "plastic_snap"}
assert not banned & {s["type"] for s in S}
miss = sorted({s["type"] for s in S if not os.path.exists(os.path.join(HERE, "..", "..", "sfx", s["type"] + ".wav"))}); assert not miss, miss
late = [s for s in S if s["t"] + s.get("dur", s.get("len", 0)) > END + 0.35]; assert not late, late
json.dump(S, open(os.path.join(HERE, "sounds.json"), "w", encoding="utf8"), indent=0)
print(f"{len(S)} cues, {len([s for s in S if s.get('dur')])} layers, {len({s['type'] for s in S})} different sounds")
