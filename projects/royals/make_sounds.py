"""royals sounds.json from sound_plan.md, timed to the sped-up voice-over through the board's shot timings.
usage: .venv/Scripts/python projects/royals/make_sounds.py   (then mix_audio.py, see notes.md)
Shot numbers are board_shots.SHOTS (1-based). No risers, no transition sound and no dings (bell_pop, magic_shimmer) (zaiyh, 2026-12-10: remove them)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import board_shots as BS

T = BS.timings(); assert T, "words.json missing"
START = {k + 1: t for k, (t, _) in enumerate(T)}
END = {k + 1: t + d for k, (t, d) in enumerate(T)}
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = []

def at(shot, kind, off=0.0, gain=0, **kw):
    OUT.append(dict(t=round(max(0.0, START[shot] + off), 3), type=kind, gain=gain, **kw))
def layer(a, b, kind, gain):
    OUT.append(dict(t=round(START[a], 3), type=kind, dur=round(END[b] - START[a], 3), gain=gain))
WORDS = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
def on(shot, word, kind, gain=0, **kw):
    """a sound right AFTER `word` in that shot ends: a crash on top of a word buries it (zaiyh, 2026-12-10: the crack
    covered "touched it, it" in the hook)"""
    w = next(w for w in WORDS if w["t"] >= START[shot] - 0.05 and w["w"].strip(".,!?\"").lower() == word)
    OUT.append(dict(t=round(w["end"] + 0.15, 3), type=kind, gain=gain, **kw))   # +150 ms: the aligner ends a word a little early (the crack made "cracked" sound like "crashed")
def bed(shot, level, fade=0.3, off=0.0):
    OUT.append(dict(t=round(START[shot] + off, 3), type="bed", level=level, fade=fade))

# ---------------------------------------------------------------- world layers
layer(1, 2, "wind_soft", -26); bed(1, -6, 0.02); bed(4, 0, 1.0)   # hook: music 6 dB down and soft wind so the soft word ends ("Extraordinary.") stay clear (zaiyh 2026-12-10)
layer(6, 9, "school_hall", -20); layer(14, 17, "school_hall", -20)
layer(3, 3, "room_tone", -18); layer(10, 13, "room_tone", -18)
layer(18, 24, "wind_soft", -18); layer(25, 32, "school_hall", -22); layer(34, 39, "school_hall", -22); layer(40, 40, "room_tone", -18)
layer(41, 46, "wind_soft", -18); layer(47, 52, "school_hall", -20); layer(53, 58, "wind_soft", -18)
layer(59, 69, "wind_soft", -18); layer(70, 74, "room_tone", -20)
layer(74, 76, "fire", -12); layer(77, 90, "fire", -10); layer(91, 97, "fire", -12); layer(91, 97, "electric_crackle", -14)
layer(99, 107, "wind_soft", -20)

# ---------------------------------------------------------------- 1-12 the hook and the world
on(4, "cracked", "crystal_crack"); on(4, "cracked", "telescope_clang", -4)
at(7, "pop_soft"); at(8, "click")
at(9, "camera_shutter")
at(10, "whoosh_air"); at(11, "pop_c"); at(12, "pop_soft_in", 0, -4)
# ---------------------------------------------------------------- 13-24 Ren, home
at(14, "pop_b"); at(15, "whoosh_quick"); at(16, "pop_soft"); at(17, "pop_c")
at(20, "pop_soft"); at(24, "heartbeat", 0.1, -2)
# ---------------------------------------------------------------- 25-40 the duel ("Fallen Down" plays on through the fight: zaiyh 2026-12-10, "no need to cut it")
at(25, "whoosh_air"); at(26, "crowd_gasp", 0.2, -4)
at(27, "sword_shing"); at(28, "whoosh_quick")
at(29, "fire_whoosh"); at(29, "thunder", 0.1, -14); at(30, "whoosh_air")
at(31, "telescope_clang"); at(31, "cannon_fire", 0, -4)
at(32, "pop_soft", 0, -6); at(34, "whoosh_quick"); at(35, "sword_shing", 0, -6); at(36, "heartbeat", 0, -4)
bed(37, 0, 0.6); at(40, "pop_b")
# ---------------------------------------------------------------- 41-46 the truth
bed(41, -10, 0.8); at(43, "cough", 0.1, -2)
at(45, "fire_whoosh", 0, -6)
# ---------------------------------------------------------------- 47-58 Lina
bed(47, 0, 1.0); at(48, "pop_soft_in"); at(49, "pop_c"); at(50, "pop_soft"); at(51, "kids_laugh", 0, -10)
at(55, "pop_b"); at(56, "wings_flutter"); at(56, "kids_laugh", 0.2, -8)
at(57, "pop_soft_in"); at(58, "loading_soft", 0, -6)
# ---------------------------------------------------------------- 59-69 the bell tower
at(59, "click"); at(60, "camera_shutter"); at(61, "pop_c"); bed(62, -12, 1.0)
at(63, "wood_collapse"); at(63, "thud_pile", 0.1); at(63, "thunder", 0, -6); bed(63, -99, 0.1)
at(66, "pop_soft", 0, -6); at(68, "click"); at(69, "whoosh_quick")
# ---------------------------------------------------------------- 70-74 hiding; walking home
at(70, "clock_tick", 0, -6); bed(73, -6, 1.0)
# ---------------------------------------------------------------- 74-82 the fire
at(74, "whoosh_air"); bed(75, 0, 0.1);   # the violin track starts here and plays to the end (zaiyh)
at(75, "fire_whoosh"); at(76, "telescope_clang", 0, -4); at(77, "splat")
at(78, "heartbeat"); at(81, "whoosh_air")
# ---------------------------------------------------------------- 83-98 understanding, the rage
at(84, "camera_shutter")
at(85, "pop_soft", 0, -6); at(86, "pop_c", 0, -6); at(87, "pop_soft", 0, -6); at(88, "pop_b", 0, -6)
on(90, "cracked", "crystal_crack"); on(90, "cracked", "telescope_clang", -6)
at(92, "heartbeat"); at(92, "heartbeat", 0.55, -3); at(94, "whoosh_air")
on(95, "split", "crystal_crack"); on(95, "split", "metal_clatter", -4)   # the ring splits on "split", after "ring" is heard
at(96, "cannon_fire"); at(96, "thunder", 0, -4); at(96, "boom_deep", 0, -4)
at(98, "hiss", 0.3, -4)
# ---------------------------------------------------------------- 99-107 the walk, the booms, the last line
for s in (103, 104, 105):
    at(s, "boom_deep"); at(s, "cannon_fire", 0, -8)
at(105, "thunder", 0.1, -6)

OUT.sort(key=lambda s: s["t"])
json.dump(OUT, open(os.path.join(HERE, "sounds.json"), "w"), indent=0)
for s in OUT:   # every recording must exist
    if s["type"] != "bed": assert os.path.exists(os.path.join(ROOT, "sfx", s["type"] + ".wav")), s["type"]
print(f"{len(OUT)} sounds, last at {OUT[-1]['t']:.1f}s")
