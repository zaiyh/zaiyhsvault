"""royals sounds.json from sound_plan.md, timed to the sped-up voice-over through the board's shot timings.
usage: .venv/Scripts/python projects/royals/make_sounds.py   (then mix_audio.py, see notes.md)
Shot numbers are board_shots.SHOTS (1-based). Risers are placed so they END (peak) on the shot they lead into."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import board_shots as BS

T = BS.timings(); assert T, "words.json missing"
START = {k + 1: t for k, (t, _) in enumerate(T)}
END = {k + 1: t + d for k, (t, d) in enumerate(T)}
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
RISER_PEAK = {f"warrior_risers/{k}": v["peak_s"] for k, v in json.load(open(os.path.join(ROOT, "sfx", "warrior_risers", "peaks.json"))).items()}
RISER_PEAK.update({"riser": 1.84, "riser_fear": 7.15, "riser_burst": 2.2})
OUT = []

def at(shot, kind, off=0.0, gain=0, **kw):
    OUT.append(dict(t=round(max(0.0, START[shot] + off), 3), type=kind, gain=gain, **kw))
def layer(a, b, kind, gain):
    OUT.append(dict(t=round(START[a], 3), type=kind, dur=round(END[b] - START[a], 3), gain=gain))
def rise(into, kind, gain=0):
    """a riser that peaks on the first frame of shot `into`"""
    OUT.append(dict(t=round(max(0.0, START[into] - RISER_PEAK[kind]), 3), type=kind, gain=gain))
def bed(shot, level, fade=0.3, off=0.0):
    OUT.append(dict(t=round(START[shot] + off, 3), type="bed", level=level, fade=fade))

# ---------------------------------------------------------------- world layers
layer(1, 2, "wind_soft", -18); layer(6, 9, "school_hall", -20); layer(14, 17, "school_hall", -20)
layer(3, 3, "room_tone", -18); layer(10, 13, "room_tone", -18)
layer(18, 24, "wind_soft", -18); layer(25, 32, "school_hall", -22); layer(34, 39, "school_hall", -22); layer(40, 40, "room_tone", -18)
layer(41, 46, "wind_soft", -18); layer(47, 52, "school_hall", -20); layer(53, 58, "wind_soft", -18)
layer(59, 69, "wind_soft", -18); layer(70, 74, "room_tone", -20)
layer(74, 76, "fire", -12); layer(77, 90, "fire", -10); layer(91, 97, "fire", -12); layer(91, 97, "electric_crackle", -14)
layer(99, 107, "wind_soft", -20)

# ---------------------------------------------------------------- 1-12 the hook and the world
rise(4, "riser", -2); at(4, "crystal_crack", 0.1); at(4, "telescope_clang", 0.1, -4)
at(5, "magic_shimmer", 0, -6); at(6, "transition"); at(7, "pop_soft"); at(8, "click")
rise(9, "warrior_risers/riser_05"); at(9, "camera_shutter")
at(10, "whoosh_air"); at(11, "pop_c"); rise(13, "riser_fear", -4); at(12, "pop_soft_in", 0, -4)
# ---------------------------------------------------------------- 13-24 Ren, home
at(13, "transition"); at(14, "pop_b"); at(15, "whoosh_quick"); at(16, "pop_soft"); at(17, "pop_c")
at(18, "transition"); at(20, "pop_soft"); at(21, "bell_pop", 0, -4); at(24, "heartbeat", 0.1, -2)
# ---------------------------------------------------------------- 25-40 the duel (bed out on the insult, silence on "Nobody clapped")
at(25, "whoosh_air"); bed(26, -99, 0.15); at(26, "crowd_gasp", 0.2, -4)
at(27, "sword_shing"); at(28, "whoosh_quick"); rise(29, "warrior_risers/riser_09")
at(29, "fire_whoosh"); at(29, "thunder", 0.1, -14); at(30, "whoosh_air"); at(30, "magic_shimmer", 0.2, -8)
rise(31, "warrior_risers/riser_14"); at(31, "telescope_clang"); at(31, "cannon_fire", 0, -4)
at(32, "pop_soft", 0, -6); at(34, "whoosh_quick"); at(35, "sword_shing", 0, -6); at(36, "heartbeat", 0, -4)
bed(37, 0, 0.6); rise(39, "riser_burst", -2); at(40, "pop_b")
# ---------------------------------------------------------------- 41-46 the truth
at(41, "transition"); bed(41, -10, 0.8); at(43, "cough", 0.1, -2)
rise(46, "riser_fear", -4); at(45, "fire_whoosh", 0, -6)
# ---------------------------------------------------------------- 47-58 Lina
bed(47, 0, 1.0); at(47, "bell_pop"); at(48, "pop_soft_in"); at(49, "pop_c"); at(50, "pop_soft"); at(51, "kids_laugh", 0, -10)
at(53, "transition"); at(54, "magic_shimmer"); at(55, "pop_b"); at(56, "wings_flutter"); at(56, "kids_laugh", 0.2, -8)
at(57, "pop_soft_in"); at(58, "loading_soft", 0, -6)
# ---------------------------------------------------------------- 59-69 the bell tower
at(59, "click"); at(60, "camera_shutter"); at(61, "pop_c"); rise(63, "riser_fear", -2); bed(62, -12, 1.0)
at(63, "wood_collapse"); at(63, "thud_pile", 0.1); at(63, "thunder", 0, -6); bed(63, -99, 0.1)
at(66, "pop_soft", 0, -6); at(67, "magic_shimmer", 0, -6); at(68, "click"); at(69, "whoosh_quick")
# ---------------------------------------------------------------- 70-74 hiding; walking home
at(70, "clock_tick", 0, -6); bed(73, -6, 1.0); at(73, "transition")
# ---------------------------------------------------------------- 74-82 the fire
at(74, "whoosh_air"); bed(75, -14, 0.5); at(75, "fire_whoosh"); at(76, "telescope_clang", 0, -4); at(77, "splat")
at(78, "heartbeat"); at(79, "magic_shimmer"); rise(82, "riser_fear", -4); at(81, "whoosh_air")
# ---------------------------------------------------------------- 83-98 understanding, the rage
bed(84, -99, 0.1); at(84, "camera_shutter"); rise(90, "warrior_risers/riser_07")
at(85, "pop_soft", 0, -6); at(86, "pop_c", 0, -6); at(87, "pop_soft", 0, -6); at(88, "pop_b", 0, -6)
at(90, "crystal_crack"); at(90, "telescope_clang", 0, -6)
at(92, "heartbeat"); at(92, "heartbeat", 0.55, -3); at(94, "whoosh_air")
at(95, "crystal_crack"); at(95, "metal_clatter", 0.05, -4); rise(96, "riser_burst")
at(96, "cannon_fire"); at(96, "thunder", 0, -4); at(96, "boom_deep", 0, -4)
at(97, "magic_shimmer"); at(97, "magic_shimmer", 0.45, -3); at(97, "magic_shimmer", 0.9, -1)
at(98, "hiss", 0.3, -4)
# ---------------------------------------------------------------- 99-107 the walk, the booms, the last line
bed(99, -4, 2.0); at(99, "transition")
for s in (103, 104, 105):
    rise(s, "warrior_risers/riser_11", -2); at(s, "boom_deep"); at(s, "cannon_fire", 0, -8)
at(105, "thunder", 0.1, -6); bed(106, 0, 1.0); at(107, "magic_shimmer", 0.2, -6)

OUT.sort(key=lambda s: s["t"])
json.dump(OUT, open(os.path.join(HERE, "sounds.json"), "w"), indent=0)
for s in OUT:   # every recording must exist
    if s["type"] != "bed": assert os.path.exists(os.path.join(ROOT, "sfx", s["type"] + ".wav")), s["type"]
print(f"{len(OUT)} sounds, last at {OUT[-1]['t']:.1f}s")
