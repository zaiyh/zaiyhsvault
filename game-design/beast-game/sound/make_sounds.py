"""Beast Train sound set. numpy synthesis layered with CC0 recordings from zaiyhsvault/sfx (licences: sfx/credits.json).
  python make_sounds.py            build everything into out/ and run the checks
  python make_sounds.py BT_Step    build some (the checks still cover all of out/)
Loops are built on a circular buffer: notes, filters and reverb wrap around the end, so there is no seam to hide."""
import sys
from dsp import *
OUT = HERE / "out"

# ---------- the monster ----------
def scream():
    L = 2.5; n = N(L); b = np.zeros((n, 2)); t = T(L)
    f0 = ((0, 170), (.10, 430), (.5, 520), (1.1, 470), (1.6, 330), (2.2, 120), (L, 90))
    v = throat(L, f0, "sc1", ((820, 160, 1), (1500, 220, .9), (2900, 400, .8), (4200, 600, .4)), 58, .5, .05)
    v2 = throat(L, [(a, f * .53) for a, f in f0], "sc2", ((480, 120, 1), (1050, 200, .8), (2400, 400, .5)), 41, .4, .08)
    rough = bp(.55 + .4 * np.sign(np.sin(TAU * 71 * t + 3 * wander(n, "sr", 9))), 0, 900, 1)            # 30-150 Hz roughness is what makes a scream alarming
    w1 = fit(speed(src("woman_scream", 0, 2.2), (.62, .5)), n); w2 = fit(speed(src("woman_scream", .45, 2.2), (.86, .6)), n)
    h = fit(speed(src("horse_whinny", 0, 1.2), (.62, .42)), n); p = fit(speed(src("pig_oink"), .36), n); d = fit(speed(src("door_creak", .55, 2), .62), n)
    y = .75 * v + .55 * v2 + .5 * w1 * rough + .42 * w2 * rough + .4 * h + .45 * p + .16 * d * rough
    y *= env(n, (0, 0), (.035, 1), (.12, .85), (.45, 1), (1.3, .95), (1.75, .6), (2.2, .16), (L, 0))
    put(b, sat(unit(y), 2.6)); put(b, drop(130, 38, .07, 1.2, .35), 0, .6); put(b, bp(sat(speed(src("boom_deep"), .8), 2), 30, 400), 0, .35)
    low = throat(1.6, ((0, 62), (1.6, 34)), "sc3", ((140, 60, 1), (420, 120, .7), (1300, 300, .25)), 21, .3)
    put(b, low * env(len(low), (0, 0), (.5, .9), (1.6, 0)), .85, .6)                                    # ends as a throaty rattle
    b = spec(b, lambda f: 1 + 1.1 * np.exp(-(np.log2(np.maximum(f, 1) / 3000) / .9) ** 2))
    return sat(unit(rev(b, ir(1.5, "cave", 4000), .3)), 1.5)
def jumpscare():
    L = 1.2; n = N(L); b = np.zeros((n, 2)); t = T(L); f = env(n, (0, 1150), (.12, 1500), (.6, 1250), (L, 700))
    v = throat(L, ((0, 520), (.1, 760), (.6, 640), (L, 260)), "js1", ((1100, 220, 1), (2100, 350, 1), (3500, 500, .9)), 83, .6, .05)
    clus = sum(np.sign(np.sin(TAU * np.cumsum(f * r * (1 + .012 * wander(n, ("jc", i), 25))) / SR)) for i, r in enumerate((1, 1.06, 1.414, 1.5, 1.89, 2.12)))
    clus = bp(clus, 700, 9000, 2) / 5 * (.7 + .3 * np.sin(TAU * 27 * t)); body = env(n, (0, 1), (.45, .95), (.8, .5), (L, 0))
    w = fit(speed(src("woman_scream", .05, .5), .8), n) + fit(speed(src("woman_scream", .6, 2.2), (1.15, .8)), n)
    put(b, sat(unit(.9 * v + .7 * w + .5 * fit(speed(src("horse_whinny", .42, 1.1), .9), n)), 3) * body, 0, .8)
    put(b, clus * body, 0, .55, -.5); put(b, np.roll(clus, 331) * body, 0, .55, .5)
    put(b, sat(noise(n, "jn", 200, 14000, 1), 2) * np.exp(-t / .06), 0, 1.0); put(b, drop(160, 34, .05, L, .4), 0, 1.1)
    put(b, sat(src("telescope_clang"), 3), 0, .7, -.3); put(b, sat(src("locker_slam", .01), 3), 0, .7, .3)
    return sat(unit(rev(b, ir(.9, "js", 6000, .004), .22)), 2.6)
def bones(dur, times, k):                                   # dry knuckle / vertebra clicks
    b = np.zeros(N(dur)); r = rng(k)
    for s in times:
        f = r.uniform(420, 980); c = modes(((f, 1), (f * 2.31, .8), (f * 4.07, .6), (f * 6.9, .35)), .09, (k, s), .018, .5)
        c = c + .5 * noise(len(c), (k, s, 1), 1500, 9000, 2) * np.exp(-np.arange(len(c)) / SR / .003)
        i = N(s); c = c[:max(0, len(b) - i)]; b[i:i + len(c)] += c * r.uniform(.35, 1)
    return b
def growl1():
    L = 3.6; n = N(L); b = np.zeros((n, 2))
    v = throat(L, ((0, 40), (.8, 58), (1.7, 66), (2.6, 48), (L, 33)), "g1", ((210, 70, 1), (520, 110, .9), (1150, 220, .5), (2500, 500, .22)), 17, .5, .12)
    u = throat(L, ((0, 80), (1.5, 131), (L, 62)), "g1b", ((330, 90, 1), (780, 160, .7), (1900, 400, .3)), 26, .3, .1)
    e = env(n, (0, 0), (.5, .55), (1.3, 1), (2.0, .95), (2.9, .4), (L, 0)) * (1 + .25 * wander(n, "ge", 5))
    put(b, sat(unit(v + .55 * u), 2.2) * e); put(b, bp(speed(src("pig_oink", 0, .5), .17), 50, 1800, 2), .35, .45); put(b, noise(n, "gs", 28, 75, 3) * e, 0, .2)
    rasp = noise(n, "gr", 900, 5000, 1) * np.clip(v, 0, 1) * e; put(b, unit(rasp), 0, .55)                # air torn by each throat pulse
    b = spec(b, lambda f: (.6 + (f / 110) ** 2) / (1 + (f / 110) ** 2) * (1 + 1.6 / (1 + (1400 / np.maximum(f, 1)) ** 4)))
    return sat(unit(rev(b, ir(1.6, "night", 3500), .25)), 2.8)
def growl2():                                               # curious croak: a rattle that slows down, then a thin questioning whine
    L = 4.2; n = N(L); b = np.zeros((n, 2)); ts, t0, r = [], .08, rng("croak")
    while t0 < 2.5: ts.append(round(t0, 4)); t0 += .030 + .055 * (t0 / 2.5) ** 2 + r.uniform(0, .012)
    cr = formant(bones(L, ts, "crk"), ((380, 120, 1), (900, 200, 1), (2100, 400, .7)), .25)
    for s in ts: put(b, drop(120, 70, .02, .12, .035), s, .16)
    put(b, unit(cr) * env(n, (0, .5), (.8, 1), (2.6, .7), (L, .5)), 0, .9)
    th = throat(2.2, ((0, 44), (1, 52), (2.2, 70)), "g2", ((250, 80, 1), (640, 130, .8), (1700, 350, .3)), 13, .6, .15)
    put(b, sat(th, 2) * env(len(th), (0, 0), (.6, .8), (1.7, 1), (2.2, 0)), 1.5, .55)
    put(b, fade(bp(speed(src("wolf_howl", .4, 2.4), (.62, .95))[:N(2)], 250, 3000, 2), .7, .7), 2.15, .28)
    return sat(unit(rev(b, ir(1.9, "night2", 2500), .3)), 1.8)
def breath():
    L = 4.6; n = N(L); b = np.zeros((n, 2))
    def air(d, k, c, e, flut):
        m = N(d); x = rng(k).standard_normal(m); pos = np.linspace(0, 2, m)
        y = sum(formant(x, [(f * s, 90 + f * .12, g) for f, g in ((520, 1), (1350, .7), (2700, .5))], .01) * np.clip(1 - np.abs(pos - i), 0, 1) for i, s in enumerate(c))
        return unit(y) * env(m, *e) * (1 - flut * .5 * (1 + np.sin(TAU * np.cumsum(24 + 9 * wander(m, (k, 1), 4)) / SR)))
    put(b, air(1.7, "in", (.8, 1.1, 1.5), ((0, 0), (.3, .4), (1.3, .9), (1.6, .5), (1.7, 0)), .55), .05, .7)
    put(b, air(2.3, "ex", (1.15, .85, .6), ((0, 0), (.15, 1), (.9, .7), (2.3, 0)), .35), 2.05)
    th = throat(2.1, ((0, 52), (2.1, 31)), "br", ((170, 60, 1), (430, 110, .7), (1000, 220, .25)), 11, .4, .15)
    put(b, sat(th, 1.8) * env(len(th), (0, 0), (.25, 1), (2.1, 0)), 2.15, .6); put(b, bones(.6, (0, .07, .16, .31), "bb"), 1.75, .12)
    return rev(b, ir(1.3, "night3", 3000), .2)
def step():
    L = .8; n = N(L); b = np.zeros((n, 2)); t = T(L)
    put(b, sat(drop(105, 36, .03, L, .17), 2), 0, .75); put(b, bp(sat(src("thud_pile"), 2), 40, 900, 2), 0, .5)
    put(b, modes(((340, 1), (790, .8), (1480, .55), (2630, .35), (4100, .2)), .25, "st", .04, .5), 0, 1.0)
    put(b, bones(.4, (.045, .078, .125, .17), "claw"), 0, .85)                                            # toe bones landing after the heel
    put(b, noise(n, "grit", 900, 7000, 1) * np.exp(-t / .05), .004, .4); put(b, bp(src("stone_crumble", .02, .5), 500, 0, 2), .05, .7)
    return sat(unit(rev(b, ir(.7, "ground", 2200, .006), .22)), 2)

# ---------- objects ----------
def glass():
    L = 1.0; n = N(L); b = np.zeros((n, 2)); r = rng("glass"); t = T(L)
    put(b, src("crystal_crack"), 0, .75); put(b, noise(n, "gx", 2500, 16000, 1) * np.exp(-t / .018), 0, .8)
    put(b, modes(((620, 1), (1370, .8), (2900, .7)), .15, "gt", .025), 0, .5)
    for i in range(70):                                     # shards: many at once, then single tinkles bouncing
        s = .004 + r.exponential(.13) if i < 52 else r.uniform(.25, .85); f = r.uniform(2200, 7800)
        c = modes(((f, 1), (f * 1.47, .6), (f * 2.09, .4)), .22, i, r.uniform(.015, .06), .7)
        if s < .9: put(b, c, s, r.uniform(.05, .22) * np.exp(-s * 1.3), r.uniform(-.7, .7))
    return rev(b, ir(.6, "yard", 7000), .14)
def door():                                                 # he shoulders a door open: short creak, heavy wooden bang, the room rings (2026-12-18)
    L = 1.6; n = N(L); b = np.zeros((n, 2))
    cr = fit(speed(src("door_creak", .1, .9), .8), N(.45)) * env(N(.45), (0, 0), (.05, 1), (.35, .7), (.45, 0))
    put(b, cr, 0, .45)
    bang = fit(speed(src("locker_slam"), .62), N(1.0)) + .8 * fit(speed(src("book_thud"), .55), N(1.0))
    put(b, bp(sat(unit(bang), 1.6), 60, 7000) * env(N(1.0), (0, 1), (.4, .5), (1.0, 0)), .38, 1.0)
    put(b, drop(95, 42, .05, .9, .3), .38, .3)                                                     # the frame and floor take the weight
    put(b, modes(((118, 1), (243, .7), (391, .5), (655, .3)), 1.0, "dr", .18, .5), .38, .5)       # wooden panel ring
    return sat(unit(rev(b, ir(1.1, "hall", 3500), .35)), 1.4)
def bell(f, dur, k, dec=.35): return modes(((f, 1), (f * 2.0, .25), (f * 3.93, .35), (f * 9.2, .08)), dur, k, dec, .8)
def seedpick():
    L = .62; b = np.zeros((N(L), 2))
    for i, (m, s) in enumerate(((81, 0), (85, .055), (88, .11))): put(b, bell(midi(m), L - s, i, .16), s, .6 + .12 * i, (-.3, .2, 0)[i])
    put(b, drop(700, 420, .01, .08, .02), 0, .5); put(b, bp(src("magic_shimmer", .1, .7), 3000, 0, 2), .02, .18)
    return rev(b, ir(.5, "pick", 8000), .16)
def seedin():
    L = 1.6; b = np.zeros((N(L), 2)); r = rng("seedin")
    put(b, modes(((410, 1), (873, .8), (1290, .6), (2210, .5), (3470, .3)), .6, "iron", .12), 0, .8); put(b, bp(src("cell_door", 0, .6), 120, 5000, 2), 0, .18)
    put(b, drop(120, 48, .03, .5, .13), .02, .7); put(b, sat(speed(src("fire_whoosh"), 1.15), 1.6), .07, .45)
    put(b, noise(N(1.1), "fl", 300, 6000, 1) * env(N(1.1), (0, 0), (.12, .5), (.35, .25), (1.1, 0)), .08, .4)
    for i, m in enumerate((62, 69, 74, 78, 81)): put(b, bell(midi(m), 1.1, ("si", i), .4) * env(N(1.1), (0, 1), (.8, .5), (1.1, 0)), .16 + i * .045, .42, (i - 2) * .25)
    for i in range(22): put(b, noise(N(.012), ("ck", i), 1500, 12000, 1) * np.exp(-T(.012) / .002), r.uniform(.2, 1.3), r.uniform(.1, .35), r.uniform(-.6, .6))
    return rev(b, ir(.8, "stove", 4000), .18)
def whistle():
    L = 3.0; n = N(L); y = np.zeros(n); e = env(n, (0, 0), (.09, .7), (.3, 1), (1.75, .95), (2.1, .25), (2.35, 0))
    gl = env(n, (0, .93), (.14, 1), (1.65, 1), (2.2, .90)) * (1 + .004 * wander(n, "wv", 6))
    for i, f in enumerate((293.7, 349.2, 415.3, 493.9, 587.3)):                                          # five-chime whistle on a lonely diminished chord
        ph = TAU * np.cumsum(f * gl * (1 + .0025 * wander(n, ("w", i), 9))) / SR
        y += (np.sin(ph) + .42 * np.sin(2 * ph + i) + .22 * np.sin(3 * ph + 1) + .08 * np.sin(4 * ph)) * (1, .9, .85, .9, .6)[i]
    y = unit(y) * e + .30 * unit(formant(rng("stm").standard_normal(n), ((1500, 900, 1),), .05)) * e; b = np.zeros((n, 2))
    put(b, bp(sat(unit(y), 1.4), 180, 2600, 2)); put(b, bp(y, 200, 1200, 2), .42, .25, .7)               # the hill answers
    return rev(b, ir(2.6, "valley", 1800, .05), .75, dry=.7)

# ---------- loops ----------
def trainloop():
    L = 8.0; n = N(L); b = np.zeros((n, 2)); t = T(L); cyc = lambda c, p=0: np.sin(TAU * c * t / L + p); r = rng("joint"); k = 0
    for c in (0, 1):
        b[:, c] += noise(n, ("rum", c), 32, 130, 2, True) * .26 * (1 + .2 * cyc(8, c)) + noise(n, ("rol", c), 180, 1500, 1, True) * .13 * (1 + .25 * cyc(16, c))
        b[:, c] += noise(n, ("wind", c), 500, 4200, 1, True) * .075 * (1 + .5 * cyc(3, 2 * c))
    for beat in range(8):                                   # 1 s per rail length; front and rear bogie, two axles each
        for off, g in ((0, 1), (.135, .85), (.5, .7), (.635, .6)):
            k += 1; g *= r.uniform(.85, 1.1); h = modes(((190 * r.uniform(.97, 1.03), 1), (430, .9), (1130, .6), (2350, .4), (3900, .2)), .3, ("j", k), .035, .5)
            put(b, sat(drop(95, 50, .02, .3, .07), 2), beat + off, .45 * g, 0, True); put(b, h, beat + off, .85 * g, .25 if off >= .5 else -.25, True)
            put(b, noise(N(.05), ("jn", k), 900, 7000, 1) * np.exp(-T(.05) / .008), beat + off, .38 * g, 0, True)
    for s, a, p in ((1.3, 2.9, -.6), (5.4, 10.9, .6)): put(b, fade(bp(src("ship_creak", a, a + 1.4), 250, 5000, 2), .1, .2), s, .12, p, True)
    put(b, sum(np.sin(TAU * f * t) * g for f, g in ((1870, 1), (2410, .6), (3120, .3))) * np.clip(cyc(1, -1), 0, 1) ** 6 * .014, 0, 1, .5)
    return sat(unit(rev(lows(b, 140, .55, True), ir(1.3, "tunnel", 2600, .02), .3, True)), 1.5)
def heart():
    b = np.zeros((N(4.0), 2))
    for i in range(5):                                      # 75 bpm
        for off, f, g in ((0, 88, 1), (.27, 112, .72)):
            x = sat(drop(f, f * .5, .035, .3, .07), 2.2) + .8 * noise(N(.3), ("hb", i, off), 110, 500, 2) * np.exp(-T(.3) / .03)
            put(b, fade(x, .004, .03), i * .8 + .05 + off, g, 0, True)
    return rev(bp(b, 35, 900, 2, True), ir(.5, "chest", 600, .004), .2, True)

def tine(m, dur=3.2):                                       # worn music box comb: slightly flat, slightly sour
    t = T(dur); ph = TAU * np.cumsum(midi(m) * (1 - .006 * rng(("tn", m)).uniform(.2, 1.4)) * (1 + .0016 * np.sin(TAU * 4.1 * t + m))) / SR
    y = np.sin(ph) * np.exp(-t / 1.0) + .5 * np.sin(1.007 * ph) * np.exp(-t / .8) + .28 * np.sin(6.27 * ph) * np.exp(-t / .12) + .12 * np.sin(2.005 * ph) * np.exp(-t / .5)
    return fade(y + .3 * noise(len(t), ("tk", m), 2500, 9000, 1) * np.exp(-t / .004), .001, .3)
def piano(m, dur=7.0):
    f = midi(m) * .996; t = T(dur); y = np.zeros(len(t))
    for d in (-.0009, 0, .0013):
        for h in range(1, 26):
            fh = f * (1 + d) * h * np.sqrt(1 + .00035 * h * h)
            if fh < 9000: y += np.sin(TAU * fh * t + h) * np.exp(-t * (.35 + .11 * h)) / h ** 1.25
    return fade(unit(y) + .12 * noise(len(t), ("ham", m), 80, 900, 1) * np.exp(-t / .02), .002, .8)
def suspense():
    L = 64.0; n = N(L); t = T(L); b, wet, far = (np.zeros((n, 2)) for _ in range(3)); cyc = lambda c, p=0: .5 + .5 * np.sin(TAU * c * t / L + p)
    for i, (f, g, c) in enumerate(((36.71, .5, 3), (36.95, .5, 4), (55.0, .38, 5), (73.4, .42, 2), (77.8, .22, 3), (110.2, .20, 5), (146.8, .10, 4), (155.6, .08, 7))):   # D and A under a sour E flat
        y = sum(np.sin(TAU * round(f * h * L) / L * t + i * h) / h ** 1.6 for h in range(1, 7)); put(b, y * (.25 + .75 * cyc(c, i)), 0, g * (.17 if f < 60 else .26), (-1) ** i * .4)
    m, o = N(16), N(8); x = src("dark_drone", 1, 25.5); w = np.sin(np.linspace(0, np.pi / 2, o)); x[:o] = x[:o] * w + x[m:m + o] * w[::-1]   # recording folded into a 16 s circle
    x = bp(np.tile(x[:m], 4), 70, 800, 1, True); b += np.stack([x * (.3 + .7 * cyc(2)), np.roll(x, N(5)) * (.3 + .7 * cyc(2, 2))], 1) * .10
    for c in (0, 1): b[:, c] += noise(n, ("air", c), 300, 2600, 1, True) * .035 * cyc(5, c * 2) ** 2
    for s, mm, g in ((2, 74, .8), (3, 77, .7), (4, 76, .75), (6, 69, .8), (10, 74, .7), (11, 77, .6), (12.5, 80, .75), (16, 79, .6), (17, 75, .7), (19, 74, .6), (22, 68, .6),
                     (34, 74, .8), (35, 77, .7), (36, 76, .7), (38, 81, .65), (39.1, 80, .6), (43, 75, .75), (44, 74, .6), (46, 69, .6), (50, 77, .55), (51.1, 76, .5), (52.4, 75, .5), (54, 74, .6), (58, 68, .5)):
        put(wet, tine(mm), s + rng(s).uniform(-.03, .05), g * .48, rng((s, 1)).uniform(-.5, .5), True)
    for s, mm, g in ((0, 26, .9), (8, 38, .45), (8.02, 39, .35), (16, 25, .8), (28, 32, .5), (32, 26, .9), (40, 45, .4), (40.03, 46, .35), (48, 27, .8), (60, 33, .5), (60.5, 32, .4)):
        put(wet, piano(mm), s, g * .55, -.15, True)
    for s, nm, a, e, r, g, p in ((13, "iron_gate", 0, 1.3, .38, .30, -.8), (25, "door_creak", .5, 2.2, .33, .26, .8), (45, "ship_creak", 2.5, 4.5, .45, .30, .6), (55.5, "iron_gate", 0, 2, .3, .28, -.6), (30.5, "wolf_howl", .3, 2.4, .42, .10, .3)):
        put(far, fade(bp(speed(src(nm, a, e), r), 150, 3200, 2), .3, .5), s, g * 1.2, p, True)
    for s, f, g in ((20, 1174, .05), (36, 1245, .045), (53, 1108, .05)):                                 # glassy bowed swells
        tt = T(7); y = sum(np.sin(TAU * f * r * tt + 2 * np.sin(TAU * .7 * tt + i)) for i, r in enumerate((1, 1.06, 1.5, 2.12))); put(far, y * np.sin(np.pi * tt / 7) ** 3, s, g, (-1) ** s * .5, True)
    for s in (31, 31.45, 63, 63.45): put(wet, fade(drop(70, 40, .04, .5, .12), .004), s, .5, 0, True)     # something steps closer at the end of each half
    return rev(b, ir(2, "room", 3000), .15, True) + rev(wet, ir(3.2, "hall", 4500, .03), .55, True) + rev(far, ir(5, "far", 2200, .08), 1.1, True, .25)

B = .4; D1 = 26                                             # 150 bpm, key of D
def taiko(f, k, dur=.7): return unit(sat(drop(f * 2.1, f, .025, dur, .16), 1.8) + .35 * noise(N(dur), ("tk", k), 150, 2500, 1) * np.exp(-T(dur) / .03))
def clank(k): return unit(modes(((310, 1), (742, .9), (1190, .8), (1930, .7), (3050, .5), (4870, .35)), .5, ("cl", k), .07, .4) + .9 * noise(N(.5), ("cn", k), 700, 9000, 1) * np.exp(-T(.5) / .06))
def chase():
    bars = 24; L = bars * 4 * B; n = N(L); s16 = B / 4; dr, lo, hi = (np.zeros((n, 2)) for _ in range(3)); duck = np.ones(n)
    K1, K2, TM = taiko(48, 1), taiko(58, 2), [taiko(f, f, .45) for f in (82, 98, 124)]; CL = [clank(i) for i in range(3)]
    tick = [noise(N(.05), ("hh", i), 5000, 15000, 1) * np.exp(-T(.05) / (.008 + .006 * i)) for i in range(3)]; r = rng("chase"); hum = lambda: r.uniform(0, .004)
    for bar in range(bars):
        t0 = bar * 4 * B; sec = bar // 8
        for s, g in ((0, 1), (6, .7), (8, .95), (11, .55), (14, .7)) if bar % 2 else ((0, 1), (3, .6), (6, .75), (8, .95), (14, .7)):
            put(dr, K1 if s in (0, 8) else K2, t0 + s * s16, g * .95, 0, True); i = (N(t0 + s * s16) + np.arange(N(.16))) % n; duck[i] = np.minimum(duck[i], np.linspace(.35, 1, len(i)))
        for s in range(16):
            if s % 4 == 2 or sec: put(dr, TM[(s * 5 + bar) % 3], t0 + s * s16 + hum(), (.25, .14, .23, .14)[s % 4] * (1, 1.15, 1.2)[sec], (-.5, 0, .5)[(s + bar) % 3], True)
            put(dr, tick[s % 3], t0 + s * s16 + hum(), (.2, .1, .32, .1)[s % 4] * (.6, 1, 1.1)[sec], .35, True)
        for s in (4, 12): put(dr, CL[(bar + s) % 3], t0 + s * s16, (.5, .75, .85)[sec], -.15, True)
        if bar % 8 == 7:                                    # fill: climbing toms into the next section
            for s in range(8, 16): put(dr, TM[min(2, (s - 8) // 3)], t0 + s * s16, .55 + .05 * (s - 8), (s - 12) * .12, True)
    pat = (0, 0, 12, 0, 1, 0, 0, 12, 0, 0, 13, 0, 1, 0, -1, 0); cache = {}
    def bass(m):
        if m not in cache: cache[m] = unit(sat(bp(saw(midi(m), .13, m, 3, .008, 5000), 0, 1800, 1) + .5 * saw(midi(m), .13, m, 2, .02, 5000) * np.exp(-T(.13) / .02), 2)) * env(N(.13), (0, 0), (.003, 1), (.08, .6), (.13, 0))
        return cache[m]
    def spic(m):
        if -m not in cache: cache[-m] = unit(formant(saw(midi(m), .22, ("sp", m), 5, .012, 9000), ((450, 250, .8), (1100, 500, .8), (2800, 900, .9)), .25)) * env(N(.22), (0, 0), (.008, 1), (.06, .5), (.22, 0))
        return cache[-m]
    for bar in range(bars):
        sec = bar // 8; rt = D1 + (0, 0, 0, 0, 1, 1, -1, -1)[bar % 8]
        for s in range(16):
            tt = bar * 4 * B + s * s16; a = 1 if s % 4 == 0 else .72; put(lo, bass(rt + 12 + pat[s] % 12 - 12 * (pat[s] < 0)), tt, a * .6, 0, True)
            if s % 2 == 0 or sec == 2: put(hi, spic(rt + 36 + pat[s]), tt + hum(), a * (.20, .27, .30)[sec], -.45, True); put(hi, spic(rt + 24 + pat[s]), tt + hum(), a * (.2, .25, .27)[sec], .45, True)
    for sec in range(3):                                    # stabs climb a semitone at a time through each section
        for k in range(4):
            x = np.zeros((N(.5), 2))
            for i, iv in enumerate((0, 6, 11, 13, 18)): x += st(saw(midi(50 + 12 * (sec == 2) + k + sec + iv), .5, ("stab", i), 3, .01, 8000), (i - 2) * .3)
            x = np.stack([formant(x[:, c], ((700, 400, 1), (1700, 700, .9), (3400, 1200, .5)), .3) for c in (0, 1)], 1); x = sat(unit(x), 2) * env(N(.5), (0, 0), (.012, 1), (.12, .6), (.5, 0))[:, None]
            for off, g in ((0, 1), (1.5 * B, .7))[:1 + (sec > 0)]: put(hi, x, (sec * 8 + k * 2 + 1) * 4 * B + off, g * .5, 0, True)
    for sec in (1, 2):                                      # tremolo strings sliding up for eight bars, then a noise lift
        d = 32 * B; m = N(d); tt = T(d); gl = 2 ** (np.linspace(0, 7 if sec == 2 else 5, m) / 12); y = np.zeros((m, 2))
        for i, mm in enumerate((74, 75, 80)):
            for c in (0, 1):
                ph = np.cumsum(midi(mm) * gl * (1 + .003 * np.sin(TAU * 5.5 * tt + i + c))) / SR; y[:, c] += sum(np.sin(TAU * h * ph + c * h) / h for h in range(1, 9))
        y = bp(y, 500, 7000, 1) * (.55 + .45 * np.abs(np.sin(TAU * 6.25 * tt)) ** 2)[:, None] * env(m, (0, 0), (2, .35), (d - .4, 1), (d, 0))[:, None]
        put(hi, unit(y), sec * d, .24, 0, True); put(hi, fade(noise(N(3.2), ("rz", sec), 1200, 11000, 1) * np.linspace(0, 1, N(3.2)) ** 2.5, .01, .02), (sec + 1) * d - 3.2, .22, 0, True)
    mix = rev(sat(lows(dr, 110, .5, True) * .85, 1.2), ir(1.1, "drum", 5000, .008), .16, True) + lows(lo, 130, .5, True) * duck[:, None] * .85 + rev(hi * (.45 + .55 * duck)[:, None], ir(1.4, "str", 6000), .26, True) * 2.0
    mix = spec(mix, lambda f: 1 + 1.3 / (1 + (1500 / np.maximum(f, 1)) ** 2), True)                       # air on metal and strings
    return sat(unit(mix) * 1.3, 1.2)
def spotted():
    L = 3.0; n = N(L); b = np.zeros((n, 2)); t = T(L)
    put(b, taiko(40, "sp", 1.4)); put(b, drop(120, 30, .08, 1.6, .5), 0, .7); put(b, clank("sp"), 0, .6)
    for i, mm in enumerate((62, 63, 68, 74, 75, 81, 86)):   # string shriek: cluster hits, sinks, then climbs into the chase
        bend = 2 ** (env(n, (0, -1), (.06, 0), (.9, -.6), (1.4, -.8), (L, 5)) / 12); ph = np.cumsum(midi(mm) * bend * (1 + .004 * np.sin(TAU * 6 * t + i))) / SR
        y = sum(np.sin(TAU * h * ph + i) / h for h in range(1, 13)) * (.6 + .4 * np.abs(np.sin(TAU * 6.25 * t)))
        put(b, bp(y, 300, 9000, 1) * env(n, (0, 0), (.006, 1), (.35, .6), (1.2, .22), (2.9, .75), (L, .7)), 0, .13, (i - 3) * .25)
    put(b, fade(bp(speed(src("woman_scream", .1, 1.6), .55), 300, 6000, 2), .004, .6), 0, .16)
    put(b, noise(n, "spr", 400, 12000, 1) * env(n, (0, 0), (1.0, 0), (2.97, 1), (L, 0)) ** 2, 0, .42)
    for k in range(1, 5): put(b, taiko(52, "a", .5), L - k * B, .85 - .1 * k)                             # the pulse counts down to the chase downbeat
    for k in range(1, 9): put(b, taiko(90 + 6 * (8 - k), ("b", k), .3), L - k * B / 4, .6 - .05 * k, (-1) ** k * .4)
    return sat(unit(rev(b, ir(1.4, "str", 6000), .22)), 1.8)

ALL = {"BT_Scream": scream, "BT_Jumpscare": jumpscare, "BT_Growl1": growl1, "BT_Growl2": growl2, "BT_Breath": breath, "BT_Step": step, "BT_Glass": glass, "BT_SeedPick": seedpick, "BT_SeedIn": seedin,
       "BT_Whistle": whistle, "BT_TrainLoop": trainloop, "BT_Heart": heart, "BT_Music_Suspense": suspense, "BT_Music_Chase": chase, "BT_Music_Spotted": spotted, "BT_Door": door}
LOOPS = ("BT_TrainLoop", "BT_Heart", "BT_Music_Suspense", "BT_Music_Chase")
MONO = ("BT_Scream", "BT_Growl1", "BT_Growl2", "BT_Breath", "BT_Step", "BT_Glass", "BT_Door")    # played in 3D from the monster / the bottle
def finish(name, x):
    circ = name in LOOPS; x = bp(st(x), 25, 0, 2, circ)
    if name in MONO: x = x.mean(1)
    if not circ: x = fade(x, .0005, .012)
    if name.startswith("BT_Music"):
        for _ in range(4): x = limit(x * 10 ** (((-16 if "Suspense" in name else -14) - lufs(x)) / 20), .89, circ)
    else: x = x / np.abs(x).max() * 10 ** (-3 / 20)
    write(OUT / (name + ".wav"), x, circ)
def check():                                                # numbers for every file; asserts what must never ship wrong
    from spectro import load
    for nm in ALL:
        x = load(OUT / (nm + ".wav")); m = x.mean(1); pk = np.abs(x).max(); P = np.abs(np.fft.rfft(m)) ** 2; f = np.fft.rfftfreq(len(m), 1 / SR)
        bal = [100 * P[(f >= a) & (f < b)].sum() / P.sum() for a, b in ((20, 120), (120, 500), (500, 2000), (2000, 6000), (6000, 24000))]
        s = f"{nm[3:]:15}{len(x) / SR:6.2f}s {x.shape[1]}ch pk{db(pk):5.1f} rms{db(np.sqrt((x ** 2).mean())):6.1f} LUFS{lufs(x):6.1f} onset{np.argmax(np.abs(x).max(1) > pk * .1) / SR * 1000:5.0f}ms bands " + "/".join(f"{v:.0f}" for v in bal)
        assert pk < .95 and abs(m.mean()) < .003, nm
        if nm in LOOPS:
            d = np.abs(np.diff(np.vstack([x, x[:1]]), axis=0)).max(1); w = N(.02); e = lambda i: np.sqrt((np.diff(np.take(m, range(i - w, i + w), mode="wrap"), 3) ** 2).mean())
            ref = [e(i) for i in range(N(.1), len(m) - N(.1), N(.1))]; s += f" | seam jump {d[-1]:.4f} (file max {d[:-1].max():.4f}) hf {e(0):.5f} (file max {max(ref):.5f})"
            assert d[-1] <= d[:-1].max() and e(0) <= 1.1 * max(ref), s
        else: assert np.abs(x[0]).max() < .02 and np.abs(x[-1]).max() < .003, (nm, x[0], x[-1])
        if nm == "BT_Jumpscare": assert np.abs(x[:N(.02)]).max() > .85 * pk, np.abs(x[:N(.02)]).max()
        print(s)
if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for nm in sys.argv[1:] or ALL: NOW[0] = nm; finish(nm, ALL[nm]()); print("built", nm, "<-", ", ".join(sorted(USED.get(nm, ()))) or "pure synthesis", flush=True)
    check()
