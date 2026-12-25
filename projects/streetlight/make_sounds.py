"""Sound cues for "Streetlight" -> projects/streetlight/sounds.json (read by scripts/mix_audio.py --sounds).
Every cue sits on something the picture does; times come from the shot starts in studio/V2Shots.lua (CUTS) plus the
beat inside the shot as the shot code has it (studio/v1_body.lua, v2_body.lua), so re-timed cuts move the sounds too.
The production plan's list is all here: lamp pop and fizz, lunchbox clasp, running steps on cobbles, shed door creak,
switch clunks, the dinner chatter cutting to quiet, chair creak, ladder wood knock, morning birds, the last lamp's pop.
No risers, transition sounds or dings (sfx/usage.md). Phone speakers play nothing under ~350 Hz: heartbeat, thud_pile,
coconut_fall and whoosh_quick are left out for that reason.
usage (studio folder): .venv\\Scripts\\python.exe projects/streetlight/make_sounds.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
CUTS = [float(x) for x in re.search(r"local CUTS = \{([^}]*)\}", open(os.path.join(HERE, "studio", "V2Shots.lua"), encoding="utf8").read()).group(1).split(",")]
c = lambda n: CUTS[n - 1]                                   # start of shot n, seconds
# seconds from a file's start to its hit, so the hit (not the file) lands on the frame
LEAD = {"click": 0.150, "book_thud": 0.049, "key_lock": 0.047, "pop_c": 0.027, "pop_soft": 0.025, "pop_soft_in": 0.053,
        "plastic_snap": 0.013, "dog_bark": 0.071, "shovel_dig": 0.021, **{f"step_{k}": 0.02 for k in range(1, 7)}}
S = []; nstep = [0]

def hit(kind, t, gain, **kw): S.append({"type": kind, "t": round(max(0, t - LEAD.get(kind, 0)), 3), "gain": gain, **kw})
def layer(kind, t0, t1, gain): S.append({"type": kind, "t": round(t0, 3), "gain": gain, "dur": round(t1 - t0, 3)})
def steps(gain, *times):                                    # one recorded footstep per footfall, never the same twice running
    for t in times: nstep[0] += 1; hit(f"step_{(nstep[0] * 5) % 6 + 1}", t, gain)
def lamp_out(t0, gain):                                     # die(T, t0) in the shot code: flash for 0.06 s, dark by t0 + 0.2
    layer("electric_crackle", t0 - 0.02, t0 + 0.14, gain + 4)            # the zap of the flash
    hit("plastic_snap", t0 + 0.06, gain); hit("pop_c", t0 + 0.06, gain - 2)   # the pop: a sharp crack over a round body
    hit("hiss", t0 + 0.1, gain - 12, **{"from": 0.2, "len": 0.8, "fade": 0.6})   # the fizz
def clunk(t, gain): hit("build_place", t, gain); hit("click", t, gain - 3)      # a brass lever locking: wooden thunk + click
def swish(t, gain): hit("hiss", t, gain, **{"from": 0.5, "len": 0.28, "fade": 0.14})   # a broom stroke: a short breath of noise

def creak(t, gain, part, length, fade=0.2): hit("ship_creak", t, gain, **{"from": part, "len": length, "fade": fade})   # one creak out of the 14.7 s recording: 0.0 short, 2.7 ratchety, 8.0 steady, 10.9 long and slow

# Levels are set by measurement (phone band, over 350 Hz, next to the voice and the music there): a layer at gain 0 sits
# about 30 dB down while the voice speaks, level with the music; room_tone, wind_soft and lantern_creak are mostly
# under 350 Hz, so a phone plays little of them and they are there for headphones.
# ---- the world under each place (layers loop in step with the clock, so they run on unbroken across cuts)
for a, b in ((c(1), c(8)), (c(11), c(20)), (c(27), c(28)), (c(45), c(46)), (c(49), c(50))):
    layer("room_tone", a, b, -8)                            # the night street: a quiet neighbourhood, light wind
layer("room_tone", c(60), c(64), -6); layer("wind_soft", c(60), c(64), 2)       # the last night is colder
for a, b in ((c(8), c(11)), (c(42), c(43))): layer("clock_tick", a, b, 3)       # the kitchen: a clock, the only sound she lets in
layer("clock_tick", c(58), c(60), -2)
for a, b in ((c(20), c(26)), (c(28), c(42)), (c(43), c(45)), (c(46), c(49)), (c(50), c(57))):
    layer("fire", a, b, -5)                                 # the lamp works: Mr Pike's stove, heard before he is seen
layer("classroom_chatter", c(26), c(27), 10); layer("fire", c(26), c(27), 0)    # number 5 at supper, from inside
layer("classroom_chatter", c(27), c(28), 1)                 # the same supper through the window; it stops dead at the hall
layer("forest_birds", c(57), c(60), 4)                      # sunrise: birds, and no stove

# ---- s1-s7 their lamp
layer("electric_crackle", 0.0, c(2), -4); layer("electric_crackle", c(2), c(3), -1)        # the buzz grows shot by shot
layer("electric_crackle", c(3), c(4), 2); layer("electric_crackle", c(4), c(4) + 0.33, 5)
layer("electric_crackle", c(2) + 0.5, c(2) + 0.7, 4); layer("electric_crackle", c(2) + 1.3, c(2) + 1.72, 6)   # the dips on 'house' and 'dies'
layer("tiny_feet", 0.25, 1.75, -3); hit("kids_laugh", 0.45, -10, len=0.6)                  # the two kids run through the pool
lamp_out(c(4) + 0.33, 0)                                                                    # 'went out': flash at +0.35, dark from +0.45
hit("dog_bark", c(5) - 0.12, -12)                                                           # a dog, once, after 'Pop.'
hit("key_lock", c(5) + 0.3, -6); hit("door_creak", c(5) + 0.34, -12, **{"from": 0.6, "len": 0.5, "fade": 0.2})   # Mum opens the door
steps(-12, c(5) + 0.8)                                                                      # she steps in
# ---- s8-s10 the kitchen
steps(-12, c(8) + 0.13, c(8) + 0.51); hit("book_thud", c(8) + 0.83, -8)                     # she crosses; the lunchbox set down square
hit("book_thud", c(9) + 0.92, -10); hit("click", c(9) + 1.87, -4)                           # both palms flat; the clasp
steps(-12, c(10) + 0.56)                                                                    # he takes one step back
# ---- s11-s13 the baker's widow
hit("lantern_creak", c(11) + 0.03, -6); swish(c(11) + 0.2, -8); swish(c(11) + 0.5, -6); swish(c(12) + 0.15, -6); swish(c(12) + 0.73, -8)
layer("wind_soft", c(13), c(14), 2)
# ---- s14-s19 the run
hit("book_thud", c(14) + 0.02, -4); steps(-2, c(14) + 0.25); steps(-4, c(14) + 0.58)        # the door thrown back; he lands running
steps(-6, c(15) + 0.05, c(15) + 0.38, c(15) + 0.71)                                         # up the middle of the street, 3 a second
steps(-4, c(16) + 0.07); hit("shovel_dig", c(16) + 0.2, -2)                                 # heels dig in
steps(-10, c(17) + 0.17, c(17) + 0.62); hit("build_place", c(17) + 0.75, 0); hit("build_place", c(17) + 1.1, -6)   # the ladder top knocks the lamp arm
creak(c(18) + 0.2, -4, 10.9, 0.6)                                                           # the rail still swaying under his hand
steps(-6, c(19) + 0.02, c(19) + 0.32, c(19) + 0.65)
# ---- s20-s25 the wall of switches
hit("door_creak", c(20) + 0.08, -1, **{"from": 0.55, "len": 1.3, "fade": 0.4})              # the shed door: two fingers, the rest of the way
steps(-10, c(21) + 0.28, c(21) + 0.8)
hit("pop_soft", c(22) + 0.04, -12); hit("pop_soft_in", c(22) + 0.42, -12); hit("pop_soft", c(22) + 0.8, -12)   # plate, plate, plate
hit("pop_c", c(23) + 0.28, -8)                                                              # the finger stops dead on 7
clunk(c(24) + 0.35, 1)                                                                      # CLACK: pushed up
layer("electric_crackle", c(25) + 0.4, c(25) + 0.62, 4); hit("pop_soft_in", c(25) + 0.6, -8); steps(-6, c(25) + 1.06)   # their lamp stutters on; he lands from the jump
# ---- s26-s28 next door's
hit("kids_laugh", c(26) + 0.02, -6, len=0.62); lamp_out(c(27) + 0.3, -3); hit("kids_laugh", c(27) + 0.06, -12, **{"from": 1.55, "len": 0.6})
clunk(c(28) + 0.18, 1); steps(-8, c(28) + 0.68, c(28) + 0.96)                               # pulled back down; two steps back
# ---- s29-s34 Mr Pike
hit("crowd_gasp", c(29) + 0.13, -6); hit("book_thud", c(29) + 1.15, -8)                     # the voice behind him; he backs into the bench
creak(c(30) + 0.06, -8, 0.0, 0.6, 0.15); hit("book_thud", c(31) + 0.72, -10)                # the armchair; the mug set down
steps(-12, c(34) + 0.78, c(34) + 1.05)
# ---- s35-s44 the names, the dust, the pull
hit("pop_soft", c(35) + 0.54, -12); hit("pop_soft_in", c(35) + 1.02, -12)
hit("pop_soft", c(38) + 0.32, -10); layer("wind_soft", c(39), c(40), 2)                     # his eyes catch on it; the draught on the cobweb
hit("pop_soft_in", c(40) + 0.88, -10); hit("pop_soft", c(42) + 0.41, -8)                    # the empty tag holder; her finger taps the lid
creak(c(43) + 0.62, -2, 2.7, 0.5, 0.1); hit("lantern_creak", c(43) + 0.68, -4)              # the old handle gives, grinding
clunk(c(44) + 0.01, 0)                                                                      # 'Click.'
# ---- s45-s56 it stays on; his own goes out; the ladder
layer("electric_crackle", c(45) + 0.2, c(45) + 0.42, 4); hit("pop_soft_in", c(45) + 0.4, -8)
creak(c(47) + 0.5, 0, 8.0, 0.75); creak(c(48) + 0.04, -3, 11.0, 0.6); steps(-8, c(48) + 0.7, c(48) + 1.04)   # the chair creaks behind him; Pike gets up and walks to the glass
lamp_out(c(49) + 0.3, -1)
hit("pop_soft", c(51) + 0.14, -10)                                                          # his hand flat on the pane
hit("build_place", c(53) + 0.16, -2)                                                        # the ladder comes off the wall
hit("book_thud", c(54) + 0.04, -1); hit("build_place", c(54) + 0.42, -6); steps(-8, c(54) + 0.8); creak(c(54) + 0.5, -6, 3.3, 0.5, 0.15)   # it lands in his arms; he staggers
hit("book_thud", c(55) + 0.06, -12); layer("wind_soft", c(56), c(57), 2)                    # the hand on his shoulder; then nobody
# ---- s57-s59 morning
hit("pop_soft", c(58) + 0.4, -10); hit("click", c(58) + 0.82, -4); hit("pop_soft_in", c(59) + 0.4, -10)   # the apple in; the clasp; he takes it
# ---- s60-s65 that night
steps(-8, c(60) + 0.08, c(60) + 0.48, c(60) + 0.88); hit("book_thud", c(60) + 0.4, -6); hit("key_lock", c(60) + 0.52, -8)   # Carter hurries in; a door shut and bolted
layer("electric_crackle", c(61) + 0.35, c(61) + 0.6, 4); lamp_out(c(61) + 0.62, -1)         # the last lamp's pop
creak(c(62) + 0.43, -6, 11.6, 0.5)                                                          # the ladder's weight shifts on his shoulder
steps(-8, c(64) + 0.1, c(64) + 0.52); hit("pop_soft", c(65) + 0.22, -10)                    # he walks straight to it; his hand closes over the plate
clunk(CUTS[-1], 3)                                                                          # the pull lands on the cut to black

S.sort(key=lambda s: s["t"])
banned = {"riser", "riser_fear", "riser_burst", "warrior_risers", "transition", "bell_pop", "magic_shimmer", "pop_b"}
assert not banned & {s["type"] for s in S}
miss = sorted({s["type"] for s in S if not os.path.exists(os.path.join(HERE, "..", "..", "sfx", s["type"] + ".wav"))}); assert not miss, miss
assert all(0 <= s["t"] <= CUTS[-1] + 0.01 for s in S)
json.dump(S, open(os.path.join(HERE, "sounds.json"), "w", encoding="utf8"), indent=0)
one = [s for s in S if not s.get("dur")]; lay = [s for s in S if s.get("dur")]
print(f"{len(S)} cues: {len(one)} one-shots, {len(lay)} layers, {len({s['type'] for s in S})} different sounds")
